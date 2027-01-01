"""barrido_freno.py diseno.json ajustes.json : rejilla de la zona donde el programa sí frena en las curvas (a_lat bajo, v_max alto, kx)."""
import itertools, sys
from multiprocessing import Pool
from modelo import *
import numpy as np
d, b = (json.load(open(a)) for a in sys.argv[1:3]); R, P, par = preparar(d)
def una(c):
    r = [vuelta(R, P[0][1], b | c, par, 300 + i, i & 1) for i in range(16)]; return np.mean([z.tiempo if z.completo else 16 + 30 * (1 - .5 * max(0, z.avance)) for z in r]), sum(z.completo for z in r)
if __name__ == '__main__':
    L = [dict(a_lat=a, v_max=v, kx=k, ce=c, cd=q, t_k=t) for a, v, k, c, q, t in itertools.product((10, 14, 20, 28), (2.04, 2.3, 2.7), (0, .7), (.06, .16), (.01, .035), (.01, .05))]
    with Pool(4) as p: o = p.map(una, [{}] + L, 2)
    print('base', o[0])
    for i in np.argsort([x[0] for x in o[1:]])[:14]: print(np.round(o[i + 1], 3), L[i])
