"""donde.py diseno ajustes.json : tiempo por tramo de 50 cm, medido contra la cota de limite.py (correrlo antes).
Ojo: el primer tramo sale 0.1 a 0.15 s largo porque el eje arranca 18 cm atrás de la salida; no es pérdida real."""
import sys
from modelo import *
import numpy as np
n = sys.argv[1]; p = json.load(open(sys.argv[2])); R, P, par = preparar(json.load(open(f'{AQ}/disenos/{n}.json'))); I = np.load(f'/tmp/limite_{n}.npy'); q, X, Y, v, k = I.T; T = []
for i in range(30):
    r = R.variado(i, par, 'ul'); r.volt = V_CENTRAL; z, t = R.correr(P[0][1], p, 3, None, r, i + 1, traza=True)
    if not z.completo: continue
    j = 0; s = []
    for a in t:
        w = slice(max(0, j - 5), j + 40); j = max(0, j - 5) + int(np.argmin(np.hypot(X[w] - a[0], Y[w] - a[1]))); s.append(q[j])
    T.append(np.interp(np.arange(0, q[-1], .5), np.maximum.accumulate(s) + np.arange(len(s)) * 1e-9, np.arange(len(s)) * .01))
T = np.mean(T, 0); J = np.interp(np.arange(0, q[-1], .5), q, np.cumsum(.005 / np.maximum(v, .05)))
for i in range(len(T) - 1):
    m = (q >= i * .5) & (q < i * .5 + .5); print(f'{i*.5:5.1f} m  real {T[i+1]-T[i]:.3f}  ideal {J[i+1]-J[i]:.3f}  pierde {T[i+1]-T[i]-J[i+1]+J[i]:+.3f}  curva máx {abs(k[m]).max():.1f} 1/m')
