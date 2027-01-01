"""afinar_rectas.py diseno.json segundos semilla inicio.json salida.json : como afinar.py, pero en 4 procesos, con el impulso en recta (v_r d_r g_r e_r),
el giro en seco (vg) y topes más altos en a_lat y a_freno. RECTA=0 deja fuera el impulso. VUELTAS: vueltas por evaluación."""
import json, sys, time
from multiprocessing import Pool
from modelo import *
import numpy as np, cma
dj, seg, sem, ini, sal = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), json.load(open(sys.argv[4])), os.path.abspath(sys.argv[5])
R, P, par = preparar(json.load(open(dj))); nv = int(os.environ.get('VUELTAS', 16))
N = "ce t_k t_h cd v_h a_lat a_acel a_freno v_max kv filtro wg vg2 vb2 vb ke kde kw kg kq ka t_g".split()
if os.environ.get('RECTA', '1') == '1':
    N += "v_r d_r g_r e_r".split()
    if ini["v_r"] < ini["v_max"]: ini.update(v_r=ini["v_max"] * 1.1, d_r=.15, g_r=5., e_r=6.)   # ojo: así el inicio ya trae el impulso; no es el ajuste original
if 'KX' in os.environ: N.append('kx'); ini['kx'] = ini.get('kx') or float(os.environ['KX'])   # salida de curva con signo
TOPE = dict(kx=1., v_max=3.6, v_h=3.6, v_r=3.6, a_lat=150, a_acel=200, a_freno=400, kv=40, kg=1., wg=25, g_r=40, e_r=20)
def dic(z):
    p = dict(ini)
    for n, v in zip(N, z): p[n] = float(min(max(ini[n], 1e-4) * np.exp(v), TOPE.get(n, 1e9)))
    return p
def una(a):
    z, s, j = a; r = vuelta(R, P[0][1], dic(z), par, s, j & 1)
    return r.tiempo if r.completo else 16 + 30 * (1 - .5 * max(0, r.avance))
if __name__ == '__main__':
    es = cma.CMAEvolutionStrategy([0] * len(N), float(os.environ.get('SIG', .15)), dict(popsize=16, verbose=-9, seed=sem)); t0 = time.time(); g = 0
    with Pool(4) as pool:
        def ev(Z, s0, n): return np.array(pool.map(una, [(z, s0 + j, j) for z in Z for j in range(n)], 8)).reshape(len(Z), n).mean(1)
        while time.time() - t0 < seg:
            Z = es.ask(); es.tell(Z, list(ev(Z, 10**7 * (sem + 1) + 1000 * g, nv))); g += 1
        c = ev([es.mean, es.best.x, [0] * len(N)], 5 * 10**8, 200)
    b = int(np.argmin(c)); json.dump(dic([es.mean, es.best.x, [0] * len(N)][b]), open(sal, 'w'), indent=1); print(os.path.basename(sal), 'gen', g, c.round(3), flush=True)
