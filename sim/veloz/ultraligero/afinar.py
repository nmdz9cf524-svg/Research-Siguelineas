"""afinar.py diseno.json segundos semilla inicio.json salida.json : reajusta el control (CMA-ES) para un diseño."""
import json, sys, time
from modelo import *
import numpy as np, cma
dj, seg, sem, ini, sal = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), json.load(open(sys.argv[4])), os.path.abspath(sys.argv[5])
R, P, par = preparar(json.load(open(dj)))
N = "ce t_k t_h cd v_h a_lat a_acel a_freno v_max kv filtro wg vg2 vb2 rp ke kde kw kg kq ka t_g".split()
TOPE = dict(v_max=3.6, v_h=3.6, a_lat=60, a_acel=100, a_freno=150, kv=20, kg=1., wg=25, rp=1.)
def dic(z):
    p = dict(ini)
    for n, v in zip(N, z): p[n] = float(min(max(ini[n], 1e-4) * np.exp(v), TOPE.get(n, 1e9)))
    return p
def ev(z, g, n=8):
    p = dic(z); o = []
    for k, (q, l, L) in enumerate(P):
        for j in range(n):
            r = vuelta(R, l, p, par, 10**6 * (sem + 1) + 1000 * g + 50 * k + j, j & 1)
            o.append(r.tiempo if r.completo else 16 + 30 * (1 - .5 * max(0, r.avance)))
    return np.mean(o)
es = cma.CMAEvolutionStrategy([0] * len(N), float(os.environ.get('SIG', .25)), dict(popsize=14, verbose=-9, seed=sem)); t0 = time.time(); g = 0
while time.time() - t0 < seg:
    z = es.ask(); es.tell(z, [ev(x, g) for x in z]); g += 1
# se elige entre la media final y el inicio con semillas aparte
c = [(ev(x, 10**5, 40), i) for i, x in enumerate((es.mean, [0] * len(N)))]; b = min(c)[1]
json.dump(dic([es.mean, [0] * len(N)][b]), open(sal, 'w'), indent=1); print(sys.argv[5], 'gen', g, [round(float(a), 2) for a, _ in c], flush=True)
