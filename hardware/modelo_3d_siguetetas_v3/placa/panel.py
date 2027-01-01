"""Une placa y refuerzos en un solo panel con pestañas que se rompen a mano. panel.py geometria.json panel.json"""
import json, math, sys
from shapely.geometry import Polygon, box, Point
from shapely.affinity import rotate, translate
from shapely.ops import unary_union
g = json.load(open(sys.argv[1])); placa = Polygon(g['contorno']); assert placa.is_valid
rf = [Polygon(r) for r in g['refuerzos']]; rf = [translate(r, -r.centroid.x, -r.bounds[1]) for r in rf]; rf.sort(key=lambda r: r.bounds[0] - r.bounds[2])
GAP = 2.4; todo = [placa]; pest = []; mord = []; pos = []
def pone(r, ang, x, y, tabs):
    """r queda acostado (ang) con su centro en x, y; tabs: lista de cajas que lo unen"""
    q = translate(rotate(r, ang, origin=(0, 0)), x, y); assert q.distance(unary_union(todo)) > 1.5, (x, y, q.distance(unary_union(todo))); todo.append(q); pos.append([x, y, ang]); return q
# los cinco van parados junto a los brazos, dentro del rectángulo que ya ocupa la placa: no agrandan el pedido
cols = []; 
x0 = 43.5
q1 = pone(rf[0], -90, x0, -121.9, 0); q2 = pone(rf[1], -90, x0 + 9.2, -118, 0); q3 = pone(rf[2], -90, x0 + 18.4, -108, 0)
q4 = pone(rf[3], -90, -39.5, -100.0, 0); q5 = pone(rf[4], -90, -48.7, -98, 0)
def une(a, b, y, w=3.0):
    """pestaña horizontal de ancho w entre las piezas a y b a la altura y, con barrenitos del lado de la pieza chica"""
    f = box(-80, y - w / 2, 80, y + w / 2); A, B = a.intersection(f), b.intersection(f); izq, der = (A, B) if A.bounds[2] <= B.bounds[0] + 20 and A.centroid.x < B.centroid.x else (B, A)
    x1, x2 = izq.bounds[2], der.bounds[0]; assert 1 < x2 - x1 < 30, (x1, x2); pest.append(box(x1 - .3, y - w / 2, x2 + .3, y + w / 2)); chica = b
    xs = (x2 - .25) if der.centroid.x == B.centroid.x else (x1 + .25)
    for k in (-1.2, -.4, .4, 1.2): mord.append([round(xs, 3), round(y + k, 3), .5])
import itertools
def brazo(s, y):  # pedazo derecho o izquierdo de la placa a esa altura
    f = placa.intersection(box(0 if s > 0 else -80, y - 1.5, 80 if s > 0 else 0, y + 1.5)); return max(getattr(f, 'geoms', [f]), key=lambda p: s * p.centroid.x)
for y in (-85., -150.): une(brazo(1, y), q1, y)
for y in (-85., -145.): une(q1, q2, y)
for y in (-85., -125.): une(q2, q3, y)
for y in (-82., -118.): une(brazo(-1, y), q4, y)
for y in (-90., -108.): une(q4, q5, y)
u = unary_union(todo + pest); assert u.geom_type == 'Polygon', u.geom_type
ven = [list(r.coords)[:-1] for r in u.interiors]
json.dump(dict(contorno=list(u.exterior.coords)[:-1], huecos=ven, mordidas=mord, refuerzos=[list(q.exterior.coords)[:-1] for q in todo[1:]], caja=u.bounds), open(sys.argv[2], 'w')); print('panel', [round(v, 1) for v in u.bounds], 'huecos', len(ven), 'placa', [round(v, 1) for v in placa.bounds])
