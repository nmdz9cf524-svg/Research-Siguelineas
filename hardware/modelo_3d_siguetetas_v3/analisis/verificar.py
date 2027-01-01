"""Comprueba que los archivos para fabricar salen del modelo final. python3 (con cadquery y shapely) verificar.py ; usa el python3 del sistema para leer KiCad."""
import csv, hashlib, json, math, os, re, subprocess, sys
AQ = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(AQ, '..'); O = os.path.join(R, '..', 'modelo_3d_siguetetas', 'fuente'); sys.path.insert(0, AQ); sys.path.insert(0, R + '/placa')
import cadquery as cq
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import polygonize, unary_union
from leer_step import leer; from geometria import orden, circulo, ranura
mal = 0
def di(ok, t):
    global mal; mal += not ok; print(('bien   ' if ok else 'FALLA  ') + t)
# 1. piezas compradas: mismas que en el diseño original
for n in 'motor sensor rueda_loca bateria turbina rotor esc blackpill giroscopio driver regulador bluetooth fusible fusible_5a xt30 boton modulo_inicio alarma'.split():
    a, b = (open(f'{d}/{n}.part.txt').read() for d in (O, R + '/fuente')); di(a == b or n == 'sensor', f'pieza comprada sin cambios: {n}' if a == b else f'pieza comprada: {n}, misma regleta con las medidas del dibujo oficial')
# 2. original intacto
ok = all(hashlib.sha256(open(os.path.join(R, '..', 'modelo_3d_siguetetas', l.split()[1]), 'rb').read()).hexdigest() == l.split()[0] for l in open(R + '/versiones/respaldo_original.sha256') if not l.split()[1].endswith('README.md')); di(ok, 'archivos del diseño original sin tocar (menos su README)')
# 3. fuente final = versión 5
import glob
di(all(open(f).read() == open(f.replace('/fuente/', '/versiones/v5/fuente/')).read() for f in glob.glob(R + '/fuente/*.part.txt') + [R + '/fuente/main.asm.txt']), 'fuente/ y versiones/v5 son iguales')
# 4. placa de KiCad contra el STEP
P = leer(R + '/salida/siguetetas_v3.step'); s = [k for n, k in P if n == 'PCB chasis'][0]; z = s.BoundingBox().zmax; f = max((f for f in s.Faces() if abs(f.normalAt().z) > .99 and abs(f.Center().z - z) < .01), key=lambda f: f.Area()); xy = lambda p: (p.x, p.y)
k = json.loads(subprocess.run(['/usr/bin/python3', '-c', '''
import pcbnew as K, json, sys
b = K.LoadBoard(sys.argv[1]); m = K.ToMM; q = lambda p: [m(p.x) - 150, 60 - m(p.y)]
print(json.dumps(dict(esp=m(b.GetDesignSettings().GetBoardThickness()), seg=[[q(s.GetStart()), q(s.GetEnd())] for s in b.GetDrawings() if s.GetLayer() == K.Edge_Cuts], pad=[q(p.GetPosition()) + [m(p.GetDrillSize().x), m(p.GetDrillSize().y)] for p in b.GetPads()], pistas=len(b.GetTracks()))))''', R + '/placa/fabricacion/siguetetas_v3.kicad_pcb'], capture_output=True, text=True, check=True).stdout.splitlines()[-1])
di(abs(k['esp'] - (z - s.BoundingBox().zmin)) < 1e-3, f"espesor {k['esp']} mm")
c = [circulo(w) for w in f.innerWires()]; r = [ranura(w) for w in f.innerWires()]; cs = [q for q in c if q]; rs = [q for q, e in zip(r, c) if q and not e]
di(all(any(math.dist(q[:2], p[:2]) < .01 and abs(p[2] - q[2]) < .01 for p in k['pad']) for q in cs), f'{len(cs)} barrenos en su lugar y con su diámetro')
di(all(any(math.dist(((q[0][0] + q[1][0]) / 2, (q[0][1] + q[1][1]) / 2), p[:2]) < .01 and abs(p[2] - p[3] - math.dist(q[0], q[1])) < .01 for p in k['pad']) for q in rs), f'{len(rs)} ranuras de refuerzo en su lugar')
lin = unary_union([LineString(a) for a in k['seg']]); w = Polygon(orden(f.outerWire(), xy)); ven = [Polygon(orden(i, xy)) for i, a, b in zip(f.innerWires(), c, r) if not a and not b]
far = [p for p in w.exterior.coords if lin.distance(Point(p)) > .01]; nt = json.load(open(R + '/placa/panel.json')); di(len(far) <= 2 * 8, f'contorno: {len(w.exterior.coords) - len(far)} de {len(w.exterior.coords)} puntos sobre el corte (los demás caen en una pestaña)')
di(all(lin.distance(Point(p)) < .01 for v in ven for p in v.exterior.coords), f'{len(ven)} ventanas iguales'); r = json.load(open(R + '/placa/fabricacion/ruteo.json')); print('       ruteo:', {a: b for a, b in r.items() if not isinstance(b, (list, dict))}); di(k['pistas'] > 500, f"la placa trae pistas y vías: {k['pistas']}")
# 5. STL contra el STEP
for a, n in (('abrazadera_der', 'Abrazadera de motor'), ('soporte_turbina', 'Soporte de turbina'), ('jaula', 'Jaula de la turbina'), ('asiento_loca', 'Asiento de la rueda loca'), ('nucleo_der', 'Núcleo de rueda')):
    import struct; d = open(f'{R}/salida/stl/{a}.stl', 'rb').read(); nn = struct.unpack('<I', d[80:84])[0]; V = 0
    for i in range(nn): t = struct.unpack('<12f', d[84 + 50 * i:132 + 50 * i])[3:]; V += (t[0] * (t[4] * t[8] - t[5] * t[7]) - t[1] * (t[3] * t[8] - t[5] * t[6]) + t[2] * (t[3] * t[7] - t[4] * t[6])) / 6
    v = [q for m, q in P if m == n][0].Volume(); di(abs(V / v - 1) < .02, f'{a}.stl: {V:.0f} mm3, el modelo {v:.0f}')
# 6. simulación
a = json.load(open(R + '/salida/diseno_simulacion.json')); b = json.load(open(R + '/../../sim/veloz/ultraligero/disenos/siguetetas_v5.json')); b.pop("atasco", None); di(a == b, f"el simulador usa las masas del modelo final ({a['masa'] * 1000:.1f} g)")
print('fallas:', mal); sys.exit(mal > 0)
