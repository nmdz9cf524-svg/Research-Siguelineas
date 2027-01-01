"""afinar_robusto.py diseno.json segundos semilla inicio.json salida.json : ajusta con los supuestos sin medir variando a la vez (agarre, rotor, voltaje, succión, par, peso).
Con segundos=0 solo examina inicio.json en cada escenario, VUELTAS por escenario."""
import json, sys, time
from multiprocessing import Pool
from modelo import *
import numpy as np, cma
dj, seg, sem, ini, sal = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), json.load(open(sys.argv[4])), os.path.abspath(sys.argv[5]); D = json.load(open(dj))
# nombre: (cambios del robot real, rotor real, cambio de voltaje)
E = {'base': ({}, 0, 0), 'agarre 0.7': (dict(mu=.7), 0, 0), 'agarre 0.8': (dict(mu=.8), 0, 0), 'agarre 1.1': (dict(mu=1.1), 0, 0), 'rotor 2.5e-6': ({}, 2.5e-6, 0), 'rotor 7e-6': ({}, 7e-6, 0),
     '7.2 V': ({}, 0, -.4), '8.0 V': ({}, 0, .4), 'succion -30 %': (dict(f_empuje=.7), 0, 0), 'par -20 %': (dict(f_par=.8), 0, 0), '+10 g': (dict(masa=D['masa'] + .01), 0, 0), 'bola con roce .15': (dict(mu_loca=.15), 0, 0)}
B = {}
for n, (dx, jr, dv) in E.items():
    os.environ['DX'] = json.dumps(dx); R, P, par = preparar(D, extra=f'-UJ_RUEDA -DJ_RUEDA={jr}' if jr else ''); B[n] = (P, par, dict(R.CUERPOS['ul']), dv)
os.environ.pop('DX')
K = list(E); N = "ce cd v_h a_lat v_max kv filtro wg vg2 vb2 vb ke kde kw kg kq ka t_h".split(); TOPE = dict(v_max=3.6, v_h=3.6, a_lat=150, kv=40, kg=1., wg=25)
def dic(z):
    p = dict(ini)
    for n, v in zip(N, z): p[n] = float(min(max(ini[n], 1e-4) * np.exp(v), TOPE.get(n, 1e9)))
    return p
def una(a):
    z, n, s, malo = a; P, par, c, dv = B[n]; R.CUERPOS['ul'] = c; r = vuelta(R, P[0][1], dic(z), par, s, malo, dv); return (r.tiempo if r.completo else 16 + 30 * (1 - .5 * max(0, r.avance))), r.completo, r.tiempo
if __name__ == '__main__':
    t0 = time.time(); g = 0; nv = int(os.environ.get('VUELTAS', 3))
    with Pool(4) as pool:
        if seg:
            es = cma.CMAEvolutionStrategy([0] * len(N), float(os.environ.get('SIG', .12)), dict(popsize=16, verbose=-9, seed=sem))
            while time.time() - t0 < seg:
                Z = es.ask(); o = pool.map(una, [(z, n, 10**7 * (sem + 1) + 1000 * g + 7 * j + i, (i + j + g) & 1) for z in Z for j, n in enumerate(K) for i in range(nv)], 12)
                es.tell(Z, list(np.array([x[0] for x in o]).reshape(len(Z), -1).mean(1))); g += 1
            json.dump(dic(es.mean), open(sal, 'w'), indent=1); print(os.path.basename(sal), 'gen', g); ini = dic(es.mean)
        else:
            z = [0] * len(N); tot = 0
            for m in (0, 1):
                o = pool.map(una, [(z, n, 4 * 10**8 + i, m) for n in K for i in range(nv)], 8)
                for j, n in enumerate(K): w = o[j * nv:(j + 1) * nv]; c = sum(x[1] for x in w); tot += nv - c; print('malo  ' if m else 'normal', f'{n:18s}', f'{np.mean([x[2] for x in w if x[1]]):.2f} s  {c}/{nv}')
            print('media', round(float(np.mean([x[0] for x in o])), 3), 'no terminadas', tot, 'de', 2 * nv * len(K))
