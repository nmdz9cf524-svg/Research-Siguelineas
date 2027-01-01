"""Elementos finitos con Gmsh + CalculiX. resistencia.py caso ... ; casos: nariz marco_nariz marco_rueda atras jaula dedo modos
Cuerpos pegados entre sí (tubos y motores con adhesivo/tornillo). Lineal, estático. Resistencias SUPUESTAS de impresión: ABS 30 MPa, PETG 40 MPa en el plano de capa."""
import os, re, subprocess, sys, tempfile
import numpy as np, cadquery as cq
from siguetetas_ul import *
E_ = dict(ABS=2000., PETG=1900., carbono=70000., acero=200000., FR4=20000., goma=5000.)
S_ = dict(ABS=30., PETG=40., carbono=500., acero=1e9, FR4=1e9, goma=1e9)
def correr(cuerpos, fijos, cargas, h, nombre, modos=0, libre=None):
    """libre: [(caja, gramos)] masas añadidas; el robot no se sujeta de nada y su inercia equilibra el golpe. cuerpos: [(nombre, sólido, material, densidad g/cm3)], fijos/cargas: cajas (x0,x1,y0,y1,z0,z1[,cuerpo]); carga=(caja, (Fx,Fy,Fz))"""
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
    gmsh.model.mesh.generate(3); gmsh.model.mesh.optimize('', True)
    nt, xc, _ = gmsh.model.mesh.getNodes(); X = dict(zip(nt.astype(int), xc.reshape(-1, 3))); el = {}; 
    for t, n in due.items():
        ty, et, en = gmsh.model.mesh.getElements(3, t)
        for a, e, c in zip(ty, et, en):
            if a == 11: el.setdefault(n, []).extend((int(i), q) for i, q in zip(e, c.reshape(-1, 10).astype(int)))
    def vol(c): a = X[c[0]]; return np.dot(np.cross(X[c[1]] - a, X[c[2]] - a), X[c[3]] - a) / 6
    n0 = sum(map(len, el.values())); el = {n: [(i, c) for i, c in q if vol(c) > 1e-5] for n, q in el.items()}; n1 = sum(map(len, el.values()))
    if n1 < n0: print(f'   ({n0 - n1} tetraedros aplastados de {n0} descartados)')
    gmsh.finalize(); usados = sorted({int(v) for q in el.values() for _, c in q for v in c}); nodos = {n: {int(v) for _, c in q for v in c} for n, q in el.items()}
    def caja(b):
        if callable(b): return [n for n in usados if b(*X[n])]
        u = nodos[b[6]] if len(b) > 6 else usados; return [n for n in u if all(b[2 * i] - 1e-6 <= X[n][i] <= b[2 * i + 1] + 1e-6 for i in range(3))]
    o = ['*NODE, NSET=TODOS'] + [f'{n},' + ','.join(f'{v:.5f}' for v in X[n]) for n in usados]
    for n, q in el.items():
        o += [f'*ELEMENT, TYPE=C3D10, ELSET=E_{n}'] + [f'{i},' + ','.join(map(str, [*c[:8], c[9], c[8]])) for i, c in q]
    for n, s, m, r in cuerpos: o += [f'*MATERIAL, NAME=M_{n}', '*ELASTIC', f'{E_[m]},.36', '*DENSITY', f'{r * 1e-9:.4e}', f'*SOLID SECTION, ELSET=E_{n}, MATERIAL=M_{n}']
    fx = sorted({n for b in fijos for n in caja(b)})
    if libre is not None and not modos:      # seis apoyos mínimos: solo quitan el movimiento de cuerpo rígido, su reacción es cero
        q = nodos[cuerpos[0][0]]; A = min(q, key=lambda n: X[n][1]); C = max(q, key=lambda n: X[n][1]); D = max(q, key=lambda n: X[n][0])
        o += ['*BOUNDARY', f'{A},1,3', f'{C},1', f'{C},3', f'{D},3']; fx = [A, C, D]
    elif fx: o += ['*NSET, NSET=FIJO'] + [f'{n},' for n in fx] + ['*BOUNDARY', 'FIJO,1,3']
    if modos: o += ['*STEP', '*FREQUENCY', str(modos + 6), '*END STEP']
    else:
        o += ['*STEP', '*STATIC, SOLVER=SPOOLES', '*CLOAD']
        for b, F in cargas:
            q = caja(b); assert q, b; o += [f'{n},{i + 1},{F[i] / len(q):.6e}' for n in q for i in range(3) if F[i]]
        if libre is not None:
            num = {n: i for i, n in enumerate(usados)}; M = np.zeros(len(usados)); Y = np.array([X[n] for n in usados]); F = np.zeros((len(usados), 3)); den = {a[0]: a[3] for a in cuerpos}
            for n, q in el.items():
                for _, c in q:
                    for k in c[:4]: M[num[k]] += vol(c) * den[n] / 4000
            for b, g in libre:
                q = caja(b); assert q, b
                for k in q: M[num[k]] += g / len(q)
            for b, f in cargas:
                q = caja(b)
                for k in q: F[num[k]] += np.array(f) / len(q)
            c0 = (M[:, None] * Y).sum(0) / M.sum(); d_ = Y - c0; I = np.einsum('i,ij,ij->', M, d_, d_) * np.eye(3) - np.einsum('i,ij,ik->jk', M, d_, d_)
            a = F.sum(0) / M.sum(); al = np.linalg.solve(I, np.cross(d_, F).sum(0)); D = -M[:, None] * (a + np.cross(al, d_))
            print(f'   masa del modelo {M.sum():.1f} g, centro x = {c0[0]:.1f} mm; aceleración {np.linalg.norm(a) * 1e3 / 9.81:.0f} g')
            o += [f'{n},{i + 1},{D[num[n], i]:.6e}' for n in usados for i in range(3) if D[num[n], i]]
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
        if not q: continue
        q.sort(); p = q[int(.999 * len(q))]; mx = q[-1]; res[n] = (mx[0], p[0], S_[m] / mx[0], S_[m] / p[0], X[mx[1]].round(1).tolist(), '')
    for n, s, m, rr in cuerpos:      # dónde están los nodos que pasan de la mitad de la resistencia
        if n not in res or res[n][2] > 2: continue
        q = np.array([X[k] for k in nodos[n] if k not in cer and np.sqrt(.5 * ((SS[k][0] - SS[k][1])**2 + (SS[k][1] - SS[k][2])**2 + (SS[k][2] - SS[k][0])**2) + 3 * sum(v * v for v in SS[k][3:6])) > S_[m] / 2])
        g = {}
        for v in q: g.setdefault(tuple((v // 6 * 6).astype(int)), []).append(1)
        res[n] = (*res[n][:5], f'; {len(q)}/{len(nodos[n])} nodos con margen < 2, por cubos de 6 mm: ' + str({a: len(b) for a, b in sorted(g.items(), key=lambda a: -len(a[1]))[:7]}))
    um = max(U.items(), key=lambda a: np.linalg.norm(a[1]))
    print(f'{nombre}: {len(usados)} nodos; desplazamiento máx {np.linalg.norm(um[1]):.3f} mm')
    for n, a in res.items(): print(f'   {n:16s} von Mises máx {a[0]:6.1f} MPa (99.9 %: {a[1]:5.1f})  margen {a[2]:.2f} ({a[3]:.2f})  en {a[4]}{a[5]}', flush=True)
    return res

def marco(r, placa=True):
    """viga + motores + tubos + puente + regleta; las ruedas como bloques con su masa"""
    P = r.P; c = []
    for l in ('izq', 'der'):
        q = 1 if l == 'izq' else -1; yf = r.yf; mx, mz, ml = r.p['mx'] / 2, r.p['mz'] / 2, r.p['ml']; gx, gz = mx + .15, mz + .15
        m = B(-gx, gx, yf - 11, yf - .99, 10 - gz, 10 + gz).union(B(-3, 3, yf - 1.1, yf + 1, 7, 13))      # el motor toca donde lo aprieta el tornillo
        m = m.union(B(-mx, mx, yf - ml, yf - 10.9, 10 - mz, 10 + mz)).union(B(-5, 5, yf + .9, yf + 42, 5, 15)); m = m if q > 0 else espejo(m)
        c.append(('mot_' + l, m.cut(cq.Workplane(obj=P['viga']['s'])), 'acero', (r.p['mg'] + 14.4) * 1000 / m.val().Volume()))
    for l in ('izq', 'der'): c.append(('tubo_' + l, P['tubo_' + l]['s'], 'carbono', 1.6))
    c = [('viga', P['viga']['s'], 'PETG', 1.27)] + c
    if placa:      # placa con la masa de lo que carga, unida por los dos tornillos y los cuatro cinchos
        g = sum(q['g'] for n, q in P.items() if q['grupo'] in ('placa', 'electrónica', 'turbina', 'turbina: soporte y jaula') and n != 'xt30'); c.append(('placa', P['pcb']['s'], 'FR4', g * 1000 / P['pcb']['s'].Volume()))
        for x in (57.5, 87):
            for q in (1, -1): c.append((f'cincho{x:.0f}{"i" if q > 0 else "d"}', B(x - 1.25, x + 1.25, q * r.p['ty'] - 1, q * r.p['ty'] + 1, r.zt, r.tz - 1.7).val(), 'FR4', 1.))
    c += [(f'arandela{i}', CZ(r.p['sensor'] - 9.3, u, r.zs + 1.6, r.zs + 1.7, 5.5).val(), 'FR4', 1.) for i, u in enumerate((9.95, -9.95))]
    c += [('regleta', P['regleta']['s'], 'FR4', 8000 / P['regleta']['s'].Volume()), ('puente', P['puente']['s'], 'PETG', 1.27)]
    return c

if __name__ == '__main__':
    cual = os.environ.get('MOTOR', 'hpcb'); r = cargar(cual); P = r.P; xs = r.p['sensor']; z = r.zt; zj = z + r.p['sube'] + 1.6; ft = r.p['ft']; yf = r.yf
    # el tubo impreso lleva pegamento: se rellena la holgura de 0.05 mm
    def pegado(s, x0, x1): 
        for q in (1, -1): s = cq.Workplane(obj=s).union(CX(q * r.p['ty'], r.tz, x0, x1, 4.2).cut(CX(q * r.p['ty'], r.tz, x0, x1, 4))).val()
        return s
    gx = r.p['mx'] / 2 + 1.15
    for caso in sys.argv[1:]:
        if caso == 'nariz':      # 20 N atrás y 20 N arriba en el pie del patín; fijo donde entran los tubos
            s = pegado(P['puente']['s'], xs - 18.3, xs - 1); t = [(f'tubo{i}', P[f'tubo_{l}']['s'].intersect(B(xs - 40, 300, -99, 99, 0, 99).val()), 'carbono', 1.6) for i, l in enumerate(('izq', 'der'))]
            correr([('puente', s, 'PETG', 1.27)] + t, [(xs - 40.1, xs - 39.9, -99, 99, 0, 99)], [((xs + 7.5, xs + 7.7, -9, 9, 0, 12), (-20, 0, 0)), ((xs + 2, xs + 8, -9, 9, 0, .9), (0, 0, 20))], float(os.environ.get('H', 1.6)), 'puente solo, golpe en la nariz')
        elif caso in ('marco_nariz', 'marco_rueda', 'modos', 'rigidez'):
            c = marco(r); c[0] = ('viga', pegado(c[0][1], -gx, r.boca).intersect(B(-99, 99, -999, 999, 0, 99).val()), 'PETG', 1.27); c[-1] = ('puente', pegado(c[-1][1], xs - 18.3, xs - 1), 'PETG', 1.27)
            rue = [(-5, 5, yf + 20, yf + 42, 5, 15, 'mot_izq'), (-5, 5, -yf - 42, -yf - 20, 5, 15, 'mot_der')]; bat = [((-10, 10, -22, 22, 5.9, 6.1, 'viga'), 22.5)]; pie = (xs + 2.8, xs + 7.7, -9, 9, 0, .9, 'puente')
            if caso == 'marco_nariz': correr(c, [], [((xs + 7.5, xs + 7.7, -9, 9, 0, 12, 'puente'), (-20, 0, 0)), (pie, (0, 0, 20))], 2.2, 'golpe en la nariz, robot suelto', libre=bat)
            elif caso == 'marco_rueda': correr(c, [], [(rue[0], (-20, 0, 10))], 2.2, 'golpe en una rueda, robot suelto', libre=bat)
            elif caso == 'rigidez': correr(c, [pie, (-12, 12, -8, 8, 0, 99, 'viga')], [(rue[0], (0, 0, 2.)), (rue[1], (0, 0, 2.))], 2.2, 'carga normal de 2 N por rueda')
            else: print('modos (Hz):', [round(f, 1) for f in correr(c, [], [], 2.5, 'modos', 12)])
        elif caso == 'atras': correr([('viga', P['viga']['s'], 'PETG', 1.27)], [(-9, 9, yf - 12, yf, 0, 30), (-9, 9, -yf, -yf + 12, 0, 30)], [((-12.06, -12.04, -8, 8, 8, 12), (20, 0, 0))], 2., 'golpe por atrás')
        elif caso == 'jaula': correr([('jaula', cq.Workplane(obj=P['jaula']['s']).intersect(B(-99, 99, q * 50 - 50, q * 50, -99, 99)).val(), 'ABS', 1.05) for q in (0, 1)], [(-99, 99, -99, 99, zj - .01, zj + .01)], [((-99, 99, -99, 99, 61.39, 61.41), (0, 20, -20))], 1.3, 'golpe en la jaula')
        elif caso == 'dedo': correr([('soporte', P['soporte_turbina']['s'], 'PETG', 1.27)], [lambda x, y, c: abs(c - z) < .01 and np.hypot(x - ft, y) > 18.2], [((ft - 6, ft + 6, -6, 6, z - 3.21, z - 3.19), (0, 0, 30))], 1.2, 'dedo de 30 N en la rejilla')
