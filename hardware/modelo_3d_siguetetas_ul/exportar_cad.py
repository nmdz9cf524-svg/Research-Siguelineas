"""exportar_cad.py hpcb|profast carpeta : STEP del ensamble, un STL por pieza impresa, DXF de la placa y tabla de masas (CSV y JSON)."""
import csv, json, os, sys
import cadquery as cq
from siguetetas_ul import cargar
cual, D = sys.argv[1], sys.argv[2]; r = cargar(cual); os.makedirs(D + '/stl', exist_ok=True)
a = r.ensamble(); a.export(f'{D}/siguetetas_ul_{cual}.step')
# STL en la posición de impresión: cada pieza apoyada en z = 0
giro = dict(viga=180, puente=180, jaula=180, soporte_turbina=180)
for n, g in giro.items():
    w = cq.Workplane(obj=r.P[n]['s']).rotate((0, 0, 0), (1, 0, 0), g); b = w.val().BoundingBox(); w = w.translate((-b.center.x, -b.center.y, -b.zmin))
    if cual == 'hpcb' or n == 'viga': cq.exporters.export(w, f"{D}/stl/{n}{'_profast' if cual != 'hpcb' else ''}.stl", tolerance=.03, angularTolerance=.15)
if cual == 'hpcb':
    cq.exporters.export(cq.Workplane(obj=r.P['pcb']['s']).faces('<Z').wires().toPending() if 0 else cq.Workplane(obj=r.P['pcb']['s']).section(r.p['zp'] + .3), f'{D}/placa_0.6mm.dxf')
T = []
for n, q in r.P.items():
    c = q['s'].Center(); T.append(dict(pieza=n, grupo=q['grupo'], material=q['mat'], masa_g=round(q['g'], 3), origen='ficha o estimada' if q['medida'] else 'volumen CAD x densidad', volumen_mm3=round(q['s'].Volume(), 1), x_mm=round(c.x, 2), y_mm=round(c.y, 2), z_mm=round(c.z, 2)))
with open(f'{D}/masas_{cual}.csv', 'w', newline='') as f: w = csv.DictWriter(f, T[0]); w.writeheader(); w.writerows(T)
b = a.toCompound().BoundingBox(); R = dict(variante=cual, piezas=len(T), grupos_g={k: round(v, 2) for k, v in r.grupos().items()}, sin_cables={k: round(v, 7) for k, v in r.masa().items()}, con_8g_de_cables={k: round(v, 7) for k, v in r.masa(8).items()},
    caja_mm=[round(v, 1) for v in (b.xlen, b.ylen, b.zlen)], choques=r.choques(), invalidos=[n for n, q in r.P.items() if not q['s'].isValid()])
json.dump(R, open(f'{D}/resumen_{cual}.json', 'w'), indent=1, ensure_ascii=False); print(json.dumps(R, indent=1, ensure_ascii=False))
v = cq.importers.importStep(f'{D}/siguetetas_ul_{cual}.step'); print('STEP releído:', len(v.solids().vals()), 'sólidos; volumen', round(sum(s.Volume() for s in v.solids().vals()), 1), 'contra', round(sum(q['s'].Volume() for q in r.P.values()), 1))
