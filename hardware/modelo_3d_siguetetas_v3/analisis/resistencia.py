"""Elementos finitos (Gmsh + CalculiX) sobre el STEP exportado del CAD.
Uso: resistencia.py robot.step caso ...   casos: nariz bola rueda atras carga jaula dedo nucleo eje modos
Ejes del CAD: x a la derecha, y hacia atrás (la nariz está en y negativa), z arriba. mm, N, MPa.
Lineal, estático y con cuerpos unidos solo donde hay tornillo o apoyo. En los golpes el robot está suelto: su inercia equilibra la fuerza.
SUPUESTO (no medido): FR4 20 GPa y 345 MPa (mínimo a flexión de la norma IPC-4101); PETG impreso 1.9 GPa y 40 MPa; ABS 2.0 GPa y 30 MPa; PLA 2.6 GPa y 45 MPa."""
import json, os, re, subprocess, sys, tempfile
import numpy as np, cadquery as cq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from leer_step import leer
E_ = dict(ABS=2000., PETG=1900., PLA=2600., acero=200000., FR4=20000.)
S_ = dict(ABS=30., PETG=40., PLA=45., acero=1e9, FR4=345.)
def B(x0, x1, y0, y1, z0, z1): return cq.Workplane('XY').box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))
def C(x, y, z0, z1, d): return cq.Workplane('XY').circle(d / 2).extrude(z1 - z0).translate((x, y, z0))
def guarda(nombre, X, el, U, SS):
    """malla y resultado para dibujarlos (vista.py)"""
    if not os.environ.get('VISTA'): return
    ids = sorted({int(v) for q in el.values() for _, c in q for v in c[:4]}); k = {n: i for i, n in enumerate(ids)}
    vm = np.array([np.sqrt(.5 * ((a[0] - a[1])**2 + (a[1] - a[2])**2 + (a[2] - a[0])**2) + 3 * (a[3]**2 + a[4]**2 + a[5]**2)) if (a := SS.get(n)) else 0. for n in ids])
    np.savez_compressed(os.environ['VISTA'] + '_' + nombre, X=np.array([X[n] for n in ids]), U=np.array([U[n] for n in ids]), vm=vm, **{'t_' + n: np.array([[k[int(v)] for v in c[:4]] for _, c in q]) for n, q in el.items()})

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
    gmsh.option.setNumber('Mesh.ElementOrder', 2); gmsh.option.setNumber('Mesh.SecondOrderLinear', 1); gmsh.option.setNumber('Mesh.Algorithm3D', int(os.environ.get('ALG', 1)))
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
    if modos and libre:      # masas añadidas (batería, turbina, tarjetas, cables) como masas puntuales repartidas
        ne = 10**7
        for i, (b, g) in enumerate(libre):
            q = caja(b); assert q, b; o.append(f'*ELEMENT, TYPE=MASS, ELSET=LIB{i}'); o += [f'{ne + j},{n}' for j, n in enumerate(q)]; ne += len(q)
            o += [f'*MASS, ELSET=LIB{i}', f'{g / len(q) * 1e-6:.6e}']
    if modos: o += ['*STEP', '*FREQUENCY', str(modos + 6), '*NODE FILE', 'U', '*END STEP']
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
        # forma de cada modo: cuánto se mueven la nariz, las puntas de las ruedas y lo alto del soporte (1 = el punto que más se mueve)
        fo, ac = [], None
        for l in open(f'{d}/a.frd'):
            if l.startswith(' -4') and 'DISP' in l: ac = {}; fo.append(ac)
            elif l.startswith(' -1') and ac is not None: ac[int(l[3:13])] = [float(l[13 + 12 * i:25 + 12 * i]) for i in range(3)]
        pt = dict(nariz=(0, -185, 6), rueda_der=(115, 0, 10), rueda_izq=(-115, 0, 10), atras=(0, 14, 6), centro=(0, -12, 6), turbina=(0, -54, 15), esquina=(-60, -45, 6), sensor=(69, -151, 5))
        for i, ac in enumerate(fo[6:]):
            if i < 3: guarda(f'modo{i + 1}', X, el, ac, {})
            m = max(np.linalg.norm(v) for v in ac.values()); print(f'   modo {i + 1}:', {k: (np.array(ac[min(ac, key=lambda n: np.linalg.norm(X[n] - q))]) / m).round(2).tolist() for k, q in pt.items()})
        t = open(f'{d}/a.dat').read(); v = re.findall(r'^\s+\d+\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s*$', t, re.M); return [float(a[2]) for a in v[:modos + 6]]
    assert os.path.exists(f'{d}/a.frd') and 'DISP' in open(f'{d}/a.frd').read(), r.stdout[-1500:]
    U, SS, modo = {}, {}, ''
    for l in open(f'{d}/a.frd'):
        if l.startswith(' -4'): modo = l.split()[1]
        elif l.startswith(' -1') and modo in ('DISP', 'STRESS'):
            n = int(l[3:13]); v = [float(l[13 + 12 * i:25 + 12 * i]) for i in range((len(l.rstrip()) - 13) // 12)]; (U if modo == 'DISP' else SS)[n] = v
    guarda(os.environ.get('CASO', nombre.split()[-1]), X, el, U, SS); res = {}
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


def sol(w): return w.val() if isinstance(w, cq.Workplane) else w
class Robot:
    def __init__(s, ruta):
        s.todo = leer(ruta); s.chasis = s.uno('PCB chasis'); b = s.chasis.BoundingBox(); s.z0, s.z1, s.ny = b.zmin, b.zmax, b.ymin; s.yb = b.ymax
    def uno(s, n, lado=0):
        for m, k in s.todo:
            if m == n and (not lado or k.Center().x * lado > 0): return k
        raise KeyError(n)
    def centro(s, n, lado=0): return s.uno(n, lado).Center()
    def tornillos(s, zona):
        return [k.Center() for m, k in s.todo if m.startswith('Tornillo M2') and zona(k.Center())]
    def marco(s):
        """placa + motores como bloques + abrazaderas + soporte + rueda loca + regleta"""
        c = [('chasis', s.chasis, 'FR4', 2.16)]; z1 = s.z1
        for m, k in s.todo:
            if m == 'Refuerzo de PCB': c.append((f'refuerzo{len(c)}', k, 'FR4', 1.85))      # soldado: unido por el canto
        for l, q in (('der', 1), ('izq', -1)):
            a = cq.Workplane(obj=s.uno('Abrazadera de motor', q)); t = [k for k in s.tornillos(lambda p: p.x * q > 33 and abs(p.y) > 9 and abs(p.y) < 16)]; bb = s.uno('Abrazadera de motor', q).BoundingBox()
            hueco = B(bb.xmin - 1, bb.xmax + 1, bb.ymin - 1, bb.ymax + 1, z1, z1 + .05)
            for k in t: hueco = hueco.cut(C(k.x, k.y, z1 - 1, z1 + 1, 6))
            hueco = hueco.cut(B(*sorted((q * 30, q * 42)), -20, 20, z1 - 1, z1 + 1))      # la barra de adentro empuja contra la placa; la de afuera solo cuelga de sus tornillos
            c.append(('abraz_' + l, sol(a.cut(hueco)), 'PETG', 1.27))
            p = [k for k in s.tornillos(lambda p: p.x * q > 33 and abs(p.y) < 3)][0]
            m = B(32.1, 72.5, -7.5, 7.5, 2.5, 17.5)
            for x0, x1 in ((34, 38), (62, 68)): m = m.union(B(x0, x1, -4, 4, 2.35, 2.6)).union(B(x0, x1, -7.65, 7.65, 8, 12))
            m = m.union(C(abs(p.x), 0, 17.4, 19.5, 2)).union(B(72.4, 115, -4, 4, 6, 14))
            g = 28 + sum(k.Volume() * r / 1000 for n, k in s.todo if k.Center().x * q > 73 for r in [{'Núcleo de rueda': 1.27, 'Espuma de rueda': .24, 'Piel de silicón': 1.07}.get(n, 0)])
            if q < 0: m = m.mirror('YZ')
            m = m.cut(a.cut(hueco)); c.append(('motor_' + l, sol(m), 'acero', g * 1000 / sol(m).Volume()))
        c.append(('soporte', s.uno('Soporte de turbina'), 'PETG', 1.27))
        for m, k in s.todo:
            if m == 'Asiento de la rueda loca': c.append(('asiento_loca', k, 'PETG', 1.27))
        b = s.uno('Rueda loca de bola'); c.append(('bola', b, 'acero', 5000 / b.Volume()))
        g = cq.Workplane(obj=s.uno('Regleta JSumo XLINE 16 V2')); h = B(-99, 99, s.ny - 9, s.ny + 29, s.z0 - .05, s.z0)
        for k in s.tornillos(lambda p: p.y < s.ny + 20): h = h.cut(C(k.x, k.y, 0, 9, 5))
        # la regleta va atornillada, con sus ocho pines soldados y con dos gotas de adhesivo bajo los triángulos de la nariz
        h = h.cut(B(-9.6, 9.6, s.ny + 21.05, s.ny + 22.65, 0, 9))
        for q in (1, -1): h = h.cut(C(q * 12.5, s.ny + 6.8, 0, 9, 4))
        g = g.cut(h); gg = max(g.val().Solids(), key=lambda k: k.Volume()); c.append(('regleta', gg, 'FR4', 8000 / gg.Volume()))
        z = (s.z0 - .01, s.z1 + .01, 'chasis'); lib = []
        def masa(n, g, lado=0, m=1.5):
            b = s.uno(n, lado).BoundingBox(); lib.append(((b.xmin - m, b.xmax + m, b.ymin - m, b.ymax + m, *z), g))
        masa('Batería LiPo 2S 400 mAh', 21 + .3); masa('Conector XT30 acoplado', 1.5, m=3); masa('Fusible principal de 20 A', 5); masa('Fusible de 5 A', 3); masa('STM32 Black Pill', 8); masa('ESC 35 A', 7.9); masa('Regulador 5 V', 3)
        masa('Bluetooth HC-05', 4); masa('Módulo de inicio infrarrojo', 2); masa('Botón de arranque', .4, m=3)
        for m, k in s.todo:
            if m == 'Driver DRV8874': b = k.BoundingBox(); lib.append(((b.xmin - 1.5, b.xmax + 1.5, b.ymin - 1.5, b.ymax + 1.5, *z), .9))
        lib.append(((-70, 70, -77, 15, *z), float(os.environ.get('CABLES', 8)) + 1.6))      # cables supuestos y faldón
        f = s.uno('Soporte de turbina').BoundingBox(); lib.append(((-99, 99, -99, 99, f.zmax - 2, f.zmax + .1, 'soporte'), 21.8 + 5.5)); return c, lib

if __name__ == '__main__':
    r = Robot(sys.argv[1]); H = float(os.environ.get('H', 2.2)); sal = {}
    for caso in sys.argv[2:]:
        os.environ['CASO'] = caso
        if caso in ('nariz', 'bola', 'rueda', 'atras', 'carga', 'modos'):
            c, lib = r.marco(); cb = r.centro('Rueda loca de bola')
            rue = [(q * 115 - .1 - (40 if q > 0 else 0), q * 115 + .1 + (40 if q < 0 else 0), -5, 5, 5, 15, n) for q, n in ((1, 'motor_der'), (-1, 'motor_izq'))]; bola = (-9, 9, cb.y - 9, cb.y + 9, -1, 2, 'bola')
            if caso == 'nariz': sal[caso] = correr(c, [], [((-99, 99, r.ny - .01, r.ny + .01, 0, 99, 'chasis'), (0, 20, 0))], H, 'golpe de 20 N en la nariz', libre=lib)
            elif caso == 'bola': sal[caso] = correr(c, [], [(bola, (0, 0, 20))], H, 'golpe de 20 N hacia arriba en la rueda loca', libre=lib)
            elif caso == 'rueda': sal[caso] = correr(c, [], [(rue[0], (0, 20, 10))], H, 'golpe de 20 N en una rueda (y 10 N hacia arriba)', libre=lib)
            elif caso == 'atras': sal[caso] = correr(c, [], [((-99, 99, r.yb - .01, r.yb + .01, 0, 99, 'chasis'), (0, -20, 0))], H, 'golpe de 20 N por atrás', libre=lib)
            elif caso == 'carga':
                # la turbina jala 2.5 N hacia abajo; apoyan la bola y las ruedas
                f = r.centro('Soporte de turbina'); sal[caso] = correr(c, [bola, *rue], [((-99, 99, -99, 99, r.z1 + 5, r.z1 + 9, 'soporte'), (0, 0, -2.5))], H, 'succión de 2.5 N con el robot apoyado')
            else: sal[caso] = [round(f, 1) for f in correr(c, [], [], H, 'modos', 8, libre=lib)]; print('modos (Hz):', sal[caso], flush=True)
        elif caso == 'jaula':
            k = r.uno('Jaula de la turbina'); b = k.BoundingBox(); zj = b.zmin; cx, cy = k.Center().x, k.Center().y; w = cq.Workplane(obj=k)
            sal[caso] = correr([(f'jaula{i}', sol(w.intersect(B(q * 50 - 50, q * 50, -99, 99, 0, 99))), 'ABS', 1.05) for i, q in enumerate((0, 1))], [lambda x, y, z: abs(z - zj) < .01], [((-99, 99, -99, 99, b.zmax - .01, b.zmax + .01), (0, 20, -20))], 1.3, 'golpe de 20 N en la jaula')
        elif caso == 'dedo':
            k = r.uno('Soporte de turbina'); b = k.BoundingBox(); cy = k.Center().y; cy = (b.ymin + b.ymax) / 2
            sal[caso] = correr([('soporte', k, 'PETG', 1.27)], [lambda x, y, z: abs(z - r.z1) < .01 and np.hypot(x, y - cy) > 18], [((-6, 6, cy - 6, cy + 6, b.zmin - .01, b.zmin + .01), (0, 0, 30))], 1.2, 'dedo de 30 N en la rejilla')
        elif caso in ('nucleo', 'eje'):
            k = r.uno('Núcleo de rueda', 1); b = k.BoundingBox(); R = (b.ymax - b.ymin) / 2; eje = lambda x, y, z: x < b.xmin + 7.01 and abs(np.hypot(y, z - 10) - 1.5) < .02
            # nucleo: 20 N repartidos en la mitad de afuera del tambor; la capa blanda los reparte en un arco de 60 grados
            car = lambda x, y, z: x > b.xmin + 20 and abs(np.hypot(y, z - 10) - R) < .02 and z - 10 < -R * .866
            sal[caso] = correr([('nucleo', k, 'PLA', 1.24)], [eje], [(car, (0, 0, 20))], 1.0, 'golpe de 20 N en la mitad de afuera de la rueda')
    if os.environ.get('SALIDA'): json.dump({k: v if isinstance(v, list) else {n: dict(mises=a[0], p999=a[1], margen=a[2], margen999=a[3], en=a[4]) for n, a in v.items()} for k, v in sal.items()}, open(os.environ['SALIDA'], 'w'), indent=1, default=float)
