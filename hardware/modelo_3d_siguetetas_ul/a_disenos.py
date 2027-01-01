"""Escribe en sim/veloz/ultraligero/disenos los datos que salen del CAD. a_disenos.py nombre=motor[:clave=valor...] ; bola=1 cambia el patín por la rueda loca de 5 g"""
import json, os, sys
from siguetetas_ul import cargar
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'sim', 'veloz', 'ultraligero', 'disenos')
MOT = dict(hpcb='hpcb10', profast='profast')
for a in sys.argv[1:]:
    n, v = a.split('='  , 1); v = v.split(':'); k = {c: float(w) for c, w in (q.split('=') for q in v[1:])}; bola = k.pop('bola', 0); r = cargar(v[0], **k); m = r.masa(8); M, x, z, I = m['masa'], m['x'], m['z'], m['Izz']; loca, mu = r.p['sensor'] + 5.25, .15
    if bola:      # quita el pie impreso (0.3 g) y pone 5 g de rueda loca con sus tornillos en x = sensor + 7
        g, xb = 5., r.p['sensor'] + 7; X = (M * x + g * xb) / (M + g); I += (M * (x - X)**2 + g * (xb - X)**2) * 1e-9; M += g; x = X; loca, mu = xb, .05
    d = dict(motor=MOT[v[0]], masa=round(M / 1000, 4), com=round(x / 1000, 4), altura=round(z / 1000, 4), inercia=round(I, 7), loca=round(loca / 1000, 4), via=r.p['via'] / 1000, ancho=r.p['llanta'] / 1000, mu=.9, mu_loca=mu, com_turbina=.036, sensor=r.p['sensor'] / 1000, imu=[round(r.P['bmi270']['s'].Center().x / 1000, 3), round(-r.P['bmi270']['s'].Center().y / 1000, 3)])      # Y_IMU es positivo a la derecha
    json.dump(d, open(f'{D}/{n}.json', 'w'), indent=1); print(n, d, flush=True)
