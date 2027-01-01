"""Saca del STEP del CAD el contorno, los barrenos, las ranuras y las ventanas de la placa y de sus refuerzos. geometria.py robot.step geometria.json
Así la placa de KiCad y el modelo 3D son siempre la misma revisión. Coordenadas del CAD en mm: x a la derecha, y hacia atrás, eje de las ruedas en y = 0."""
import json, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'analisis'))
from leer_step import leer
def cqw(w):
    from OCP.BRepTools import BRepTools_WireExplorer
    import cadquery as cq
    x = BRepTools_WireExplorer(w.wrapped); q = []
    while x.More(): q.append(cq.Edge(x.Current())); x.Next()
    # la primera arista debe salir hacia la segunda
    return q
def orden(w, f):
    q = cqw(w); pts = []
    def muestra(e):
        n = 1 if e.geomType() == 'LINE' else max(8, int(e.Length() / .2)); return [f(e.positionAt(i / n)) for i in range(n + 1)]
    m = [muestra(e) for e in q]
    if len(m) == 1: return m[0][:-1]
    if min(math.dist(m[0][0], m[1][0]), math.dist(m[0][0], m[1][-1])) < min(math.dist(m[0][-1], m[1][0]), math.dist(m[0][-1], m[1][-1])): m[0].reverse()
    pts = m[0]
    for p in m[1:]:
        if math.dist(pts[-1], p[0]) > math.dist(pts[-1], p[-1]): p.reverse()
        assert math.dist(pts[-1], p[0]) < .02; pts += p[1:]
    return pts[:-1]
def circulo(w):
    e = w.Edges()
    if all(a.geomType() == 'CIRCLE' for a in e) and len({round(a.radius(), 3) for a in e}) == 1:
        c = e[0].arcCenter(); 
        if all(math.dist(a.arcCenter().toTuple(), c.toTuple()) < .01 for a in e): return [round(c.x, 4), round(c.y, 4), round(2 * e[0].radius(), 3)]
def ranura(w):
    c = [a for a in w.Edges() if a.geomType() == 'CIRCLE']
    if len(w.Edges()) >= 4 and c and all(abs(a.radius() - .5) < .01 for a in c):
        q = {(round(a.arcCenter().x, 3), round(a.arcCenter().y, 3)) for a in c}
        if len(q) == 2: return [list(p) for p in sorted(q)] + [1.0]
if __name__ == '__main__':
    o = dict(refuerzos=[]); 
    for n, s in leer(sys.argv[1]):
        if n == 'PCB chasis':
            z = s.BoundingBox().zmax; f = max((f for f in s.Faces() if abs(f.normalAt().z) > .99 and abs(f.Center().z - z) < .01), key=lambda f: f.Area()); xy = lambda p: (p.x, p.y)
            o.update(espesor=round(z - s.BoundingBox().zmin, 3), area=f.Area(), volumen=s.Volume(), contorno=orden(f.outerWire(), xy), barrenos=[], ranuras=[], ventanas=[])
            for w in f.innerWires():
                c, r = circulo(w), ranura(w)
                if c: o['barrenos'].append(c)
                elif r: o['ranuras'].append(r)
                else: o['ventanas'].append(orden(w, xy))
        elif n == 'Refuerzo de PCB':
            f = max(s.Faces(), key=lambda f: f.Area()); nn = f.normalAt(); u = (-nn.y, nn.x); c = f.Center(); o['refuerzos'].append(orden(f.outerWire(), lambda p: ((p.x - c.x) * u[0] + (p.y - c.y) * u[1], p.z)))
    json.dump(o, open(sys.argv[2], 'w')); print({k: (len(v) if isinstance(v, list) else v) for k, v in o.items()})
