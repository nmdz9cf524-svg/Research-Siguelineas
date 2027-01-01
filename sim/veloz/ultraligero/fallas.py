"""fallas.py diseno ajustes.json vueltas : dónde y por qué no termina con el par del motor -20 %. motivo 1: perdió la línea; 2: el programa se detuvo."""
import sys
from multiprocessing import Pool
os_ = __import__('os'); os_.environ['DX'] = '{"f_par":0.8}'
from modelo import *
R, P, par = preparar(json.load(open(f'{AQ}/disenos/{sys.argv[1]}.json'))); p = json.load(open(os.path.join(AQ, sys.argv[2])))
def una(a): r = vuelta(R, P[0][1], p, par, 4 * 10**8 + a[0], a[1]); return a, r.completo, r.motivo, r.avance * P[0][2], r.e_max * 1000, r.tiempo
if __name__ == '__main__':
    with Pool(4) as q: o = [x for x in q.map(una, [(i, m) for m in (0, 1) for i in range(int(sys.argv[3]))], 20) if not x[1]]
    for a, c, m, s, e, t in o: print('malo  ' if a[1] else 'normal', a[0], 'motivo', m, f'a {s:.2f} m, {t:.2f} s, error {e:.0f} mm')
