"""limite.py diseno... : cota ideal por la línea, con motor, rotor, agarre e inercia de giro. Las llantas dan lo que pueden; sin retrasos ni errores.
No es un mínimo absoluto: el robot puede recortar curvas."""
import json, sys
from modelo import *
import numpy as np
sys.path.insert(0, SIM); import pista  # guarda el perfil en /tmp/limite_*.npy
pts = np.array(pista.reto(150)[0] if isinstance(pista.reto(150), tuple) else pista.reto(150), float)
for n in sys.argv[1:]:
    d = json.load(open(f'{AQ}/disenos/{n}.json')); d = d | {} ; m = MOTORES[d['motor']]; J = d.get('J', m['J']); r = d.get('radio', .01); V = V_CENTRAL / 6; M, I, b = d['masa'], d['inercia'], d['via'] / 2
    F = EMPUJE84 * (V_CENTRAL / 8.4) ** 2; N = M * G + F; nl = (M * G * d['com'] + F * d['com_turbina']) / d['loca']; mu = d['mu']; A = mu * (N - nl)
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]; q = np.arange(0, s[-1], .005); X, Y = np.interp(q, s, pts[:, 0]), np.interp(q, s, pts[:, 1])
    th = np.unwrap(np.arctan2(np.gradient(Y), np.gradient(X))); w = np.ones(13) / 13; th = np.convolve(np.pad(th, 6, 'edge'), w, 'valid'); k = np.gradient(th, q); dk = np.gradient(k, q)
    def lim(v, i, sg):
        """aceleración máxima a lo largo de la línea, a velocidad v, hacia adelante (sg=1) o frenando (-1)"""
        mot = lambda o, s_: (V * s_ - o / m['w6']) * m['par'] - m['roce'] * np.sign(o)
        lo, hi = 0., 60.
        for _ in range(18):
            a = .5 * (lo + hi); al = k[i] * a * sg + dk[i] * v * v; ok = True; fx = []
            for s_ in (-1, 1):
                ar = a * sg + s_ * b * al; f = (M * a * sg + s_ * I * al / b) / 2; o = v * (1 + s_ * b * k[i]) / r; T = f * r + J * ar / r
                ok &= mot(o, -1) <= T <= mot(o, 1); fx.append(f)
            ok &= sum(np.hypot(f, M * v * v * abs(k[i]) / 2) <= A / 2 for f in fx) == 2
            lo, hi = (a, hi) if ok else (lo, a)
        return lo if lo > 1e-3 else -1
    vc = np.minimum(3.3, np.sqrt(A / M / np.maximum(np.abs(k), 1e-3))); v = vc.copy(); v[0] = .01
    for _ in range(2):
        for i in range(1, len(v)):
            a = lim(v[i - 1], i - 1, 1); v[i] = min(v[i], np.sqrt(max(1e-4, v[i - 1] ** 2 + 2 * .005 * (a if a > 0 else -2))))
        for i in range(len(v) - 2, -1, -1):
            a = lim(v[i + 1], i, -1); v[i] = min(v[i], np.sqrt(v[i + 1] ** 2 + 2 * .005 * max(a, 1)))
        v[0] = .05
    np.save(f'/tmp/limite_{n}.npy', np.c_[q, X, Y, v, k])
    print(f'{n}: {np.sum(.005 / np.maximum(v, .05)):.2f} s; vmax {v.max():.2f}; solo agarre {np.sum(.005 / vc):.2f} s; agarre {A / M:.1f} m/s2', flush=True)
