"""trazo.py diseno ajustes.json : velocidad media y máxima en rectas y curvas de la mediana de 20 vueltas normales, y dibujo comparativo si se dan varios pares."""
import json, sys
from modelo import *
import numpy as np
F = [os.path.abspath(a) for a in sys.argv[2::2]]; T = []
for n, a in zip(sys.argv[1::2], F):
    d = json.load(open(f'{AQ}/disenos/{n}.json')); p = json.load(open(a)); R, P, par = preparar(d); q, l, L = P[0]; o = []
    for i in range(20):
        r = R.variado(i, par, 'ul'); r.volt = V_CENTRAL; o.append((*R.correr(l, p, 3, None, r, i + 1, traza=True),))
    o = sorted([z for z in o if z[0].completo], key=lambda z: z[0].tiempo); r, t = o[len(o) // 2]; w = np.abs(np.gradient(np.unwrap(t[:, 2]), .01)); v = t[:, 3]; k = w / np.maximum(v, .2); recta = k < 1.5; dist = np.hypot(*np.diff(t[:, :2], axis=0).T).sum()
    print(f'{n}: {r.tiempo:.2f} s; el eje recorre {dist:.2f} m; media {dist / r.tiempo:.2f} m/s; en tramos casi rectos {v[recta].mean():.2f} (máx {v[recta].max():.2f}); en curvas {v[~recta].mean():.2f}; aceleración lateral p95 {np.percentile(v * w, 95):.1f} m/s2', flush=True); T.append((n, r.tiempo, t))
try: import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
except ImportError: sys.exit()
NOM = dict(anterior='Original', ul='Ultraligero', siguetetas_v3='V4', siguetetas_v5='V5: turbina sobre el eje'); f, e = plt.subplots(1, len(T), figsize=(6.2 * len(T), 5), constrained_layout=True, squeeze=False)
for x, (n, s, t) in zip(e[0], T): c = x.scatter(t[:, 0], t[:, 1], c=t[:, 3], s=6, cmap='viridis', vmin=0, vmax=2); x.set_aspect('equal'); x.axis('off'); x.set_title(f'{NOM.get(n, n)}: {s:.2f} s (simulado)')
f.colorbar(c, ax=e[0], label='m/s', shrink=.8); f.savefig(f"{AQ}/resultados/{os.environ.get('SALIDA', 'vuelta')}.png", dpi=130)
