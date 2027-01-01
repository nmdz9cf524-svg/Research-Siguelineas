"""Elementos finitos con Gmsh + CalculiX. resistencia.py caso ... ; casos: nariz marco_nariz marco_rueda atras jaula dedo modos
Cuerpos pegados entre sí (tubos y motores con adhesivo/tornillo). Lineal, estático. Resistencias SUPUESTAS de impresión: ABS 30 MPa, PETG 40 MPa en el plano de capa."""
import os, re, subprocess, sys, tempfile
import numpy as np, cadquery as cq
from siguetetas_ul import *
E_ = dict(ABS=2000., PETG=1900., carbono=70000., acero=200000., FR4=20000., goma=5000.)
S_ = dict(ABS=30., PETG=40., carbono=500., acero=1e9, FR4=1e9, goma=1e9)
def correr(cuerpos, fijos, cargas, h, nombre, modos=0):
    """cuerpos: [(nombre, sólido, material, densidad g/cm3)], fijos/cargas: cajas (x0,x1,y0,y1,z0,z1[,cuerpo]); carga=(caja, (Fx,Fy,Fz))"""
    import gmsh
    d = tempfile.mkdtemp(); gmsh.initialize(); gmsh.option.setNumber('General.Terminal', 0); gmsh.option.setNumber('General.NumThreads', 4)
    ids = []
    for i, (n, s, m, r) in enumerate(cuerpos):
        f = f'{d}/{i}.brep'; (s.val() if isinstance(s, cq.Workplane) else s).exportBrep(f); ids.append([t for t in gmsh.model.occ.importShapes(f) if t[0] == 3])
    todos = [t for q in ids for t in q]; mapa = [[t] for t in todos]
    if len(todos) > 1: _, mapa = gmsh.model.occ.fragment(todos[:1], todos[1:])
    gmsh.model.occ.synchronize(); k = 0; due = {}
    for (n, s, m, r), q in zip(cuerpos, ids):
        for _ in q:
            for t in mapa[k]: due.setdefault(t[1], n)      # donde se enciman gana el primero
            k += 1
    for n in {v for v in due.values()}: gmsh.model.setPhysicalName(3, gmsh.model.addPhysicalGroup(3, [t for t in due if due[t] == n]), n)
    gmsh.option.setNumber('Mesh.MeshSizeMax', h); gmsh.option.setNumber('Mesh.MeshSizeMin', h * .35); gmsh.option.setNumber('Mesh.MeshSizeFromCurvature', 8)
    gmsh.option.setNumber('Mesh.ElementOrder', 2); gmsh.option.setNumber('Mesh.SecondOrderLinear', 1); gmsh.option.setNumber('Mesh.Algorithm3D', 10 if h < 3 else 1)
    gmsh.model.mesh.generate(3)
    nt, xc, _ = gmsh.model.mesh.getNodes(); X = dict(zip(nt.astype(int), xc.reshape(-1, 3))); el = {}; 
    for t, n in due.items():
        ty, et, en = gmsh.model.mesh.getElements(3, t)
        for a, e, c in zip(ty, et, en):
            if a == 11: el.setdefault(n, []).extend((int(i), q) for i, q in zip(e, c.reshape(-1, 10).astype(int)))
    gmsh.finalize(); usados = sorted({int(v) for q in el.values() for _, c in q for v in c}); nodos = {n: {int(v) for _, c in q for v in c} for n, q in el.items()}
    def caja(b):
        if callable(b): return [n for n in usados if b(*X[n])]
        u = nodos[b[6]] if len(b) > 6 else usados; return [n for n in u if all(b[2 * i] - 1e-6 <= X[n][i] <= b[2 * i + 1] + 1e-6 for i in range(3))]
    o = ['*NODE, NSET=TODOS'] + [f'{n},' + ','.join(f'{v:.5f}' for v in X[n]) for n in usados]
    for n, q in el.items():
        o += [f'*ELEMENT, TYPE=C3D10, ELSET=E_{n}'] + [f'{i},' + ','.join(map(str, [*c[:8], c[9], c[8]])) for i, c in q]
    for n, s, m, r in cuerpos: o += [f'*MATERIAL, NAME=M_{n}', '*ELASTIC', f'{E_[m]},.36', '*DENSITY', f'{r * 1e-9:.4e}', f'*SOLID SECTION, ELSET=E_{n}, MATERIAL=M_{n}']
    fx = sorted({n for b in fijos for n in caja(b)})
    if fx: o += ['*NSET, NSET=FIJO'] + [f'{n},' for n in fx] + ['*BOUNDARY', 'FIJO,1,3']
    if modos: o += ['*STEP', '*FREQUENCY', str(modos + 6), '*END STEP']
    else:
        o += ['*STEP', '*STATIC, SOLVER=SPOOLES', '*CLOAD']
        for b, F in cargas:
            q = caja(b); assert q, b; o += [f'{n},{i + 1},{F[i] / len(q):.6e}' for n in q for i in range(3) if F[i]]
        o += ['*NODE FILE', 'U', '*EL FILE', 'S', '*END STEP']
    open(f'{d}/a.inp', 'w').write('\n'.join(o) + '\n')
    r = subprocess.run(['ccx', '-i', 'a'], cwd=d, capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS='2'))
    if modos:
        t = open(f'{d}/a.dat').read(); v = re.findall(r'^\s+\d+\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s*$', t, re.M); return [float(a[2]) for a in v[:modos + 6]]
    assert os.path.exists(f'{d}/a.frd') and 'DISP' in open(f'{d}/a.frd').read(), r.stdout[-1500:]
    U, SS, modo = {}, {}, ''
    for l in open(f'{d}/a.frd'):
        if l.startswith(' -4'): modo = l.split()[1]
        elif l.startswith(' -1') and modo in ('DISP', 'STRESS'):
            n = int(l[3:13]); v = [float(l[13 + 12 * i:25 + 12 * i]) for i in range((len(l.rstrip()) - 13) // 12)]; (U if modo == 'DISP' else SS)[n] = v
    res = {}
    cer = set()
    for b, _ in cargas: cer |= set(caja(b))
    cer |= set(fx)
    for n, s, m, rr in cuerpos:
        if S_[m] > 1e8: continue
        q = [(np.sqrt(.5 * ((a[0] - a[1])**2 + (a[1] - a[2])**2 + (a[2] - a[0])**2) + 3 * (a[3]**2 + a[4]**2 + a[5]**2)), k) for k in nodos[n] if k not in cer for a in [SS[k]]]
        q.sort(); p = q[int(.999 * len(q))]; mx = q[-1]; res[n] = (mx[0], p[0], S_[m] / mx[0], S_[m] / p[0], X[mx[1]].round(1).tolist())
    um = max(U.items(), key=lambda a: np.linalg.norm(a[1]))
    print(f'{nombre}: {len(usados)} nodos; desplazamiento máx {np.linalg.norm(um[1]):.3f} mm')
    for n, a in res.items(): print(f'   {n:16s} von Mises máx {a[0]:6.1f} MPa (99.9 %: {a[1]:5.1f})  margen {a[2]:.2f} ({a[3]:.2f})  en {a[4]}', flush=True)
    return res

def marco(r, peso=False):
    """viga + motores + tubos + puente + regleta; las ruedas como bloques con su masa"""
    P = r.P; c = []
    for l in ('izq', 'der'):
        q = 1 if l == 'izq' else -1; yf = r.yf; mx, mz, ml = r.p['mx'] / 2, r.p['mz'] / 2, r.p['ml']; gx, gz = mx + .15, mz + .15
        m = B(-gx, gx, yf - 11, yf - .99, 10 - gz, 10 + gz).union(B(-3, 3, yf - 1.1, yf + 1, 7, 13))      # el motor toca donde lo aprieta el tornillo
        m = m.union(B(-mx, mx, yf - ml, yf - 10.9, 10 - mz, 10 + mz)).union(B(-5, 5, yf + .9, yf + 42, 5, 15)); m = m if q > 0 else espejo(m)
        c.append(('mot_' + l, m.cut(cq.Workplane(obj=P['viga']['s'])), 'acero', (r.p['mg'] + 14.4) * 1000 / m.val().Volume()))
    for l in ('izq', 'der'): c.append(('tubo_' + l, P['tubo_' + l]['s'], 'carbono', 1.6))
    c = [('viga', P['viga']['s'], 'ABS', 1.05)] + c
    c += [('puente', P['puente']['s'], 'ABS', 1.05)]
    return c

if __name__ == '__main__':
    cual = os.environ.get('MOTOR', 'hpcb'); r = Robot(cual); P = r.P; xs = r.p['sensor']; z = r.zt; zj = z + r.p['sube'] + 1.6; ft = r.p['ft']; yf = r.yf
    # el tubo impreso lleva pegamento: se rellena la holgura de 0.05 mm
    def pegado(s, x0, x1): 
        for q in (1, -1): s = cq.Workplane(obj=s).union(CX(q * r.p['ty'], r.tz, x0, x1, 4.2).cut(CX(q * r.p['ty'], r.tz, x0, x1, 4))).val()
        return s
    gx = r.p['mx'] / 2 + 1.15
    for caso in sys.argv[1:]:
        if caso == 'nariz':      # 20 N atrás y 20 N arriba en el pie del patín; fijo donde entran los tubos
            s = pegado(P['puente']['s'], xs - 16.3, xs - 1); t = [(f'tubo{i}', P[f'tubo_{l}']['s'].intersect(B(xs - 40, 300, -99, 99, 0, 99).val()), 'carbono', 1.6) for i, l in enumerate(('izq', 'der'))]
            correr([('puente', s, 'ABS', 1.05)] + t, [(xs - 40.1, xs - 39.9, -99, 99, 0, 99)], [((xs + 7.5, xs + 7.7, -9, 9, 0, 12), (-20, 0, 0)), ((xs + 2, xs + 8, -9, 9, 0, .9), (0, 0, 20))], 1.6, 'golpe en la nariz')
        elif caso in ('marco_nariz', 'marco_rueda', 'modos', 'rigidez'):
            c = marco(r); c[0] = ('viga', pegado(c[0][1], -gx, gx + 5.5).intersect(B(-99, 99, -999, 999, 0, 99).val()), 'ABS', 1.05); c[-1] = ('puente', pegado(c[-1][1], xs - 16.3, xs - 1), 'ABS', 1.05)
            rue = [(-5, 5, q * 1. if q > 0 else -yf - 43, yf + 43 if q > 0 else -1., 5, 15, n) for q, n in ((1, 'mot_izq'), (-1, 'mot_der'))]
            rue = [(-5, 5, yf + 20, yf + 42, 5, 15, 'mot_izq'), (-5, 5, -yf - 42, -yf - 20, 5, 15, 'mot_der')]
            if caso == 'marco_nariz':   # el robot va suelto: la nariz se acelera y su propia masa (11 g) resta parte del golpe
                m = r.masa(8); M, I = m['masa'] / 1000, .00045; L = .187 - m['x'] / 1000; a = 20 / M + 20 * L / I * (.178 - m['x'] / 1000); F = 20 - .0115 * a
                print(f'fuerza vertical que llega al marco: {F:.1f} N de 20 (aceleración de la nariz {a:.0f} m/s2)'); correr(c, rue, [((xs + 2, xs + 8, -9, 9, 0, 12, 'puente'), (-20, 0, F))], 2.2, 'golpe en la nariz, marco completo')
            elif caso == 'marco_rueda': correr(c, [rue[1], (xs - 20, xs + 9, -99, 99, 0, 99, 'puente')], [(rue[0], (-20, 0, 10))], 2.2, 'golpe en una rueda')
            elif caso == 'rigidez': correr(c, [(xs + 2, xs + 8, -9, 9, 0, .9, 'puente'), (-12, 12, -8, 8, 0, 99, 'viga')], [(rue[0], (0, 0, 2.)), (rue[1], (0, 0, 2.))], 2.2, 'carga normal de 2 N por rueda')
            else:
                c.append(('reg', P['regleta']['s'], 'FR4', 8000 / P['regleta']['s'].Volume())); print('modos (Hz):', [round(f, 1) for f in correr(c, [], [], 2.5, 'modos', 6)])
        elif caso == 'atras': correr([('viga', P['viga']['s'], 'ABS', 1.05)], [(-9, 9, yf - 12, yf, 0, 30), (-9, 9, -yf, -yf + 12, 0, 30)], [((-11.66, -11.64, -8, 8, 8, 12), (20, 0, 0))], 2., 'golpe por atrás')
        elif caso == 'jaula': correr([('jaula', P['jaula']['s'], 'ABS', 1.05)], [(-99, 99, -99, 99, zj - .01, zj + .01)], [((-99, 99, -99, 99, 61.39, 61.41), (0, 20, -20))], 1.3, 'golpe en la jaula')
        elif caso == 'dedo': correr([('soporte', P['soporte_turbina']['s'], 'PETG', 1.27)], [lambda x, y, c: abs(c - z) < .01 and np.hypot(x - ft, y) > 18.2], [((ft - 6, ft + 6, -6, 6, z - 3.21, z - 3.19), (0, 0, 30))], 1.2, 'dedo de 30 N en la rejilla')
