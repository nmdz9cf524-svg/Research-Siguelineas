"""Imágenes del diseño nuevo y comparación a la misma escala con el STEP anterior. xvfb-run -a python imagenes.py carpeta"""
import sys, cadquery as cq
from siguetetas_ul import cargar
from render import foto
D = sys.argv[1] + '/'; r = cargar('hpcb'); N = [(q['s'], q['color'], 1.) for q in r.P.values()]
import re, tempfile      # el STEP anterior repite nombres de pieza: se numeran en una copia temporal
num = [0]
def uno(m): num[0] += 1; return f"PRODUCT('p{num[0]}'"
t = tempfile.mktemp(suffix='.step'); open(t, 'w').write(re.sub(r"\bPRODUCT\('[^']*'(\s*,\s*'[^']*')?", lambda m: uno(m) + (f",'p{num[0]}'" if m[1] else ''), re.sub(r"(NEXT_ASSEMBLY_USAGE_OCCURRENCE\('([^']*)'\s*,\s*)'[^']*'", r"\1'u\2'", open('../modelo_3d_siguetetas/siguetetas.step', errors='ignore').read())))
v = cq.Assembly.load(t)
V = [(cq.Workplane(obj=o.moved(l)).rotate((0, 0, 0), (0, 0, 1), 90).val(), c.toTuple()[:3] if c else (.6, .6, .6), 1.) for o, n, l, c in v]; print(len(V), 'sólidos del anterior')
iso = ((.8, -.7, .7), (75, 0, 20)); ar = ((0, 0, 1), (75, 0, 0), (1, 0, 0)); la = ((0, -1, 0), (75, 0, 30))
foto(N, D + 'siguetetas_ul.png', *iso, escala=90); foto(N, D + 'por_abajo.png', (.4, -.5, -.9), (80, 0, 10), escala=100); foto(N, D + 'por_atras.png', (-.8, -.6, .5), (60, 0, 20), escala=95)
foto([(q['s'], q['color'], 1.) for n, q in r.P.items() if n in ('viga', 'pcb', 'tubo_izq', 'tubo_der', 'puente', 'soporte_turbina')], D + 'estructura.png', (.5, -.6, .9), (80, 0, 10), escala=90)
for n, P in (('nuevo', N), ('anterior', V)):
    for k, c in (('iso', iso), ('arriba', ar), ('lado', la)): foto(P, f'{D}c_{n}_{k}.png', *c, escala=125 if k != 'lado' else 75, tam=(1100, 1000) if k != 'lado' else (1700, 560))
from PIL import Image, ImageDraw, ImageFont
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 34); I = Image.new('RGB', (2240, 2100), (247, 247, 245)); d = ImageDraw.Draw(I)
m = r.masa()['masa']
for i, (n, t) in enumerate((('anterior', 'Anterior: 250 g en CAD'), ('nuevo', f'Ultraligero: {m:.0f} g en CAD'))):
    x = 10 + i * 1120; d.text((x + 30, 20), t, font=F, fill=(30, 30, 30)); I.paste(Image.open(f'{D}c_{n}_iso.png').resize((1100, 1000)), (x, 70)); I.paste(Image.open(f'{D}c_{n}_arriba.png').resize((1100, 1000)), (x, 1080))
d.text((40, 2050), 'Misma escala en las cuatro vistas.', font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 26), fill=(90, 90, 90)); I.save(D + 'comparacion.png')
import os
for n in ('nuevo', 'anterior'):
    for k in ('iso', 'arriba', 'lado'): os.remove(f'{D}c_{n}_{k}.png')
