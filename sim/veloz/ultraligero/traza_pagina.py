"""traza_pagina.py diseno.json ajustes.json tablas.json : la vuelta mediana de 41 normales, en el marco de la pista de la pestaña Try it (giro fijo de -3.3338 rad)."""
import sys
from modelo import *
import numpy as np
d, p = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])); sal = os.path.abspath(sys.argv[3]); R, P, par = preparar(d); q, l, L = P[0]; o = []
for i in range(41):
    r = R.variado(900 + i, par, 'ul'); r.volt = V_CENTRAL; o.append(R.correr(l, p, 3, None, r, i + 1, traza=True))
o = sorted([z for z in o if z[0].completo], key=lambda z: z[0].tiempo); r, t = o[len(o) // 2]; n = int(round(r.tiempo / .01)); t = t[:n + 1]
g = -1.763 - np.pi / 2; c, s = np.cos(g), np.sin(g); x, y = t[:, 0] - 1.4, t[:, 1] - .455; X, Y = (c * x - s * y) * 1000, (s * x + c * y) * 1000; H = np.unwrap(t[:, 2]) + g; W = np.gradient(H, .01); W = np.convolve(np.pad(W, 2, 'edge'), np.ones(5) / 5, 'valid')
k = slice(None, None, 3); T = .01 * (len(X[k]) - 1) * 3; eje = [0, round(T, 3)]
json.dump({a: dict(axes=[eje], values=[float(f'{v:.5g}') for v in b[k]], units=['time (s)', u]) for a, b, u in (('X', X, 'length (mm)'), ('Y', Y, 'length (mm)'), ('H', H, None), ('V', t[:, 3] * 1000, 'speed (mm/s)'), ('W', W, None))}, open(sal, 'w'))
print(f'{r.tiempo:.2f} s, tabla hasta {T:.2f} s, {len(X[k])} puntos, vmax {t[:, 3].max():.2f} m/s, recorrido {np.hypot(np.diff(X), np.diff(Y)).sum() / 1000:.2f} m, pista {L:.4f} m')
