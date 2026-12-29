"""Busca ajustes para el modo GIRO con CMA-ES (pip install cma).
Uso: DEFS=... VOLT=7.2 python3 afinar.py inicio.json salida.json segundos pista1 pista2 ...
Cada prueba suma vueltas normales y de mal día con robots distintos; salirse cuesta mucho más que ir lento."""
import json
import os
import sys
import time
from multiprocessing import Pool
import cma
import numpy as np
import robot as R

NOMBRES = "ke kde kw ce t_k t_h cd v_h a_lat a_acel a_freno v_max kv filtro kg kq ka t_g wg vg vb v_r d_r g_r e_r rp v_at x_g vb2 vg2 vf".split()
BASE = dict(ke=.45, kde=.022, kw=.55, ce=.35, t_k=.02, t_h=.05, cd=.007, v_h=1.5, a_lat=15, a_acel=20, a_freno=30, v_max=1.6,
            kv=5, filtro=.0026, kg=.2, kq=.3, ka=.002, t_g=.02, wg=14, vg=.6, vb=.7, v_r=2.0, d_r=.12, g_r=5, e_r=6, rp=.3, v_at=1.2, x_g=.04, vb2=1.2, vg2=.7, vf=1.0)
TOPE = dict(v_max=3.4, a_lat=40, a_acel=60, a_freno=120, kv=15, kg=1.0, kq=8, ka=.05, v_h=3, vf=3, v_r=3.6, g_r=30, rp=1, wg=30)
PISTAS = sys.argv[4:]
CUERPO = os.environ.get("CUERPO", "veloz")
FALLA = float(os.environ.get("FALLA", 60))
LIBS = {}


def uno(a):
    p, c, tipo, i = a
    if c not in LIBS:
        LIBS[c] = R.cargar(int(c) if c.isdigit() else c)
    lib, L = LIBS[c]
    r = R.correr(lib, p, 3, None, (R.duro if tipo else R.variado)(i, float(os.environ.get("PAR", .0167)), CUERPO), i % 9973 + 1)
    return r.tiempo * 20 / L if r.completo else 20 + FALLA * (1 - .5 * r.avance)


def dic(z, fijo):
    p = dict(fijo)
    for n, v in zip(NOMBRES, z):
        p[n] = float(min(BASE[n] * np.exp(v), TOPE.get(n, 1e9)))
    p['vg'] = float(p['vg'] - .6)              # puede ir en reversa mientras gira
    return p


if __name__ == "__main__":
    ini, sal, seg = json.load(open(sys.argv[1])), sys.argv[2], float(sys.argv[3])
    x0 = [np.log(max((ini['vg'] + .6 if n == 'vg' and 'vg' in ini else ini.get(n)) or BASE[n], BASE[n] * 1e-2) / BASE[n]) for n in NOMBRES]
    fijo = dict(ini)
    es = cma.CMAEvolutionStrategy(x0, float(os.environ.get("SIGMA", .25)), dict(popsize=20, verbose=-9, seed=int(os.environ.get("SEM", 1))))
    t0 = time.time(); g = 0
    M = int(os.environ.get("VUELTAS", 3))
    with Pool(int(os.environ.get("HILOS", 4))) as pool:
        while time.time() - t0 < seg:
            zs = es.ask()
            K = int(os.environ.get('LOTE', 0)); sorteo = np.random.default_rng(g)   # LOTE: pistas distintas en cada ronda
            usa = [PISTAS[0]] + list(sorteo.choice(PISTAS[1:], K - 1, replace=False)) if K else PISTAS
            casos = [(c, t, 100000 * g + 97 * k + j) for k, c in enumerate(usa) for t in (0, 1) for j in range(M)]
            tr = pool.map(uno, [(dic(z, fijo), *c) for z in zs for c in casos], chunksize=len(casos))
            f = np.array(tr).reshape(len(zs), len(usa), 2, M)
            es.tell(zs, list(f.mean((1, 2, 3)) + .3 * f.max(3).mean((1, 2))))
            g += 1
            if g % 5 == 0:
                print(g, round(time.time() - t0), "mejor", round(min(es.fit.fit), 2), "fallas", round(float((f > 35).mean()), 3), "sigma", round(es.sigma, 3), flush=True)
                json.dump(dic(es.mean, fijo), open(sal, "w"), indent=1)
    p = dic(es.mean, fijo); json.dump(p, open(sal, "w"), indent=1)
    print({n: round(p[n], 4) for n in NOMBRES})
