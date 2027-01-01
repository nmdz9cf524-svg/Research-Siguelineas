"""Busca las pistas en una cuadrícula de 0.1 mm y dos capas. trazador.py entrada.json salida.json  (lo llama rutear.py)
Cada red se une pad por pad por el camino más corto que respeta la separación; si una no cabe, pasa al principio y se empieza de nuevo."""
import json, math, sys, time
import numpy as np
from PIL import Image, ImageDraw
from skimage.graph import MCP_Geometric
D = json.load(open(sys.argv[1])); P = 10; X0, Y0, X1, Y1 = D['caja']; W, H = int((X1 - X0) * P) + 1, int((Y1 - Y0) * P) + 1
SEP, BORDE, VIA = .265, .3, .6      # separación y borde (0.2 y 0.25 más medio paso de cuadrícula), vía
G = lambda x, y: ((x - X0) * P, (y - Y0) * P); INF = 1e9
def lienzo(): im = Image.new('L', (W, H), 0); return im, ImageDraw.Draw(im)
def capsula(d, a, b, r, v=255):
    (x0, y0), (x1, y1) = G(*a), G(*b); r *= P; L = math.hypot(x1 - x0, y1 - y0); d.ellipse((x0 - r, y0 - r, x0 + r, y0 + r), fill=v); d.ellipse((x1 - r, y1 - r, x1 + r, y1 + r), fill=v)
    if L > 1e-6: u, w = -(y1 - y0) / L * r, (x1 - x0) / L * r; d.polygon([(x0 + u, y0 + w), (x1 + u, y1 + w), (x1 - u, y1 - w), (x0 - u, y0 - w)], fill=v)
def borde(h):
    """todo lo que está a menos de h del borde, más lo de afuera"""
    im, d = lienzo(); im.paste(255, (0, 0, W, H)); d.polygon([G(*q) for q in D['contorno']], fill=0)
    for v in D['huecos']: d.polygon([G(*q) for q in v], fill=255)
    for v in [D['contorno'], *D['huecos']]:
        for a, b in zip(v, v[1:] + v[:1]): capsula(d, a, b, h)
    for x, y, q in D['barrenos']: capsula(d, (x, y), (x, y), q / 2 + h)
    return np.array(im) > 0
cb = {}
def bloqueo(red, w, capa, fijas):
    k = round(w, 3)
    if k not in cb: cb[k] = borde(BORDE + w / 2)
    im, d = lienzo()
    for a, b, r, c, n in fijas:
        if n != red and (c == capa or c == 2): capsula(d, a, b, r + SEP + w / 2)
    if capa == 0:
        for q in D['prohibido']: d.polygon([G(*p) for p in q], fill=255); [capsula(d, a, b, w / 2 + .2) for a, b in zip(q, q[1:] + q[:1])]
    return (np.array(im) > 0) | cb[k]
def punto(x, y): return int(round((y - Y0) * P)), int(round((x - X0) * P))
def une(red, w, fijas, cB):
    pads = [f for f in fijas if f[4] == red]; comp = []      # grupos ya unidos
    def toca(f, g): return (f[3] == g[3] or 2 in (f[3], g[3])) and min(math.dist(a, b) for a in f[:2] for b in g[:2]) < .05
    for f in pads:
        j = [c for c in comp if any(toca(f, g) for g in c)]; comp = [c for c in comp if c not in j] + [[f] + [g for c in j for g in c]]
    comp = [c for c in comp if any(X0 < p[0] < X1 and Y0 < p[1] < Y1 for f in c for p in f[:2])]
    if len(comp) < 2: return []
    ob = [bloqueo(red, w, c, fijas) for c in (0, 1)]; bv = bloqueo(red, VIA, 0, fijas) | bloqueo(red, VIA, 1, fijas); nuevas = []
    C = np.stack([np.where(ob[0], INF, 1.), np.where(bv, INF, 30.), np.where(ob[1], INF, cB)])
    def celdas(c):
        o = []
        for a, b, r, l, n in c:
            for p in ((a, b) if a != b else (a,)):
                i, j = punto(*p)
                if 0 <= i < H and 0 <= j < W: o += [(k, i, j) for k in ((0, 2) if l == 2 else (0,) if l == 0 else (2,))]
        return [q for q in set(o) if C[q] < INF]
    while len(comp) > 1:
        comp.sort(key=len, reverse=True); ini = celdas(comp[0]); fines = {q: i for i, c in enumerate(comp[1:], 1) for q in celdas(c)}
        if not ini or not fines: return None
        m = MCP_Geometric(C, offsets=[(0, a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b] + [(1, 0, 0), (-1, 0, 0)]); cu, _ = m.find_costs(ini, list(fines), find_all_ends=False)
        q = min(fines, key=lambda z: cu[z])
        if not cu[q] < 1e7: return None
        t = m.traceback(q); i = fines[q]; seg = []; k = 0
        mmp = lambda z: (round(X0 + z[2] / P, 3), round(Y0 + z[1] / P, 3))
        while k < len(t) - 1:      # junta los pasos en línea
            d = tuple(np.subtract(t[k + 1], t[k])); e = k + 1
            while e < len(t) - 1 and tuple(np.subtract(t[e + 1], t[e])) == d: e += 1
            if d[0]: 
                if t[k][0] in (0, 2) and t[e][0] in (0, 2): seg.append((mmp(t[k]), mmp(t[k]), VIA / 2, 2, red))
            else:
                if t[k][0] == 1: return None
                seg.append((mmp(t[k]), mmp(t[e]), w / 2, 0 if t[k][0] == 0 else 1, red))
            k = e
        c = comp.pop(i); comp[0] = comp[0] + c + seg; nuevas += seg
        for z in t: C[tuple(z)] = min(C[tuple(z)], .05) if z[0] != 1 else C[tuple(z)]      # lo ya trazado sale casi gratis: así se ramifica
        # el trazo entero vale como punto de partida
        comp[0] += [(mmp(z), mmp(z), 0, 0 if z[0] == 0 else 1, red) for z in t if z[0] != 1]
    return nuevas
fijas = [(tuple(a), tuple(b), r, c, n) for a, b, r, c, n in D['cobre']]; orden = [n for n in D.get('orden', []) if n in D['redes']]; orden += [n for n in D['redes'] if n not in orden]; t0 = time.time(); mejor = (99, None)
for intento in range(40):
    cob = list(fijas); res = []; mal = None
    for n in orden:
        s = une(n, D['redes'][n], cob, 1.0 if n == 'GND' else 2.2)
        if s is None: mal = n; break
        cob += s; res += s
    if mal is None: break
    print('no cupo', mal, 'tras', orden.index(mal), 'redes', round(time.time() - t0), 's', flush=True); orden.remove(mal); orden.insert(0, mal)
    if time.time() - t0 > 240: break
json.dump(dict(ok=mal is None, trazos=res, orden=orden), open(sys.argv[2], 'w')); print('listo' if mal is None else 'INCOMPLETO', len(res), 'tramos', round(time.time() - t0), 's')
