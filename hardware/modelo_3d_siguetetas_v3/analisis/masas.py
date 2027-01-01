"""Masa, centro de gravedad e inercias del robot a partir del STEP. masas.py robot.step diseno.json tabla.csv
Las piezas compradas pesan lo que dice la tienda; las hechas, volumen por densidad. Los cables y la soldadura (8 g) son un SUPUESTO."""
import csv, json, os, re, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from leer_step import leer
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
DENS = {'PCB chasis': 2.16, 'Refuerzo de PCB': 1.85, 'Abrazadera de motor': 1.27, 'Núcleo de rueda': 1.27, 'Espuma de rueda': .24, 'Piel de silicón': 1.07, 'Soporte de turbina': 1.27, 'Jaula de la turbina': 1.05,
        'Faldón de cinta americana': 1.0, 'Asiento de la rueda loca': 1.27, 'Cinta de batería': .9, 'Tornillo M2 de nylon': 1.01, 'Tuerca M2 de nylon': 1.01}
COMP = {'Motor JSumo ProFast 5900 rpm': 28, 'Turbina EDF 30 mm': 19, 'Rotor de la turbina': 2.8, 'Regleta JSumo XLINE 16 V2': 8, 'Rueda loca de bola': 5, 'Batería LiPo 2S 400 mAh': 21, 'Conector XT30 acoplado': 1.5,
        'Fusible principal de 20 A': 5, 'Fusible de 5 A': 3, 'STM32 Black Pill': 6, 'Giroscopio BMI270': 2, 'Driver DRV8874': .9, 'ESC 35 A': 7.9, 'Regulador 5 V': 3, 'Bluetooth HC-05': 4, 'Módulo de inicio infrarrojo': 2, 'Botón de arranque': .4}
CABLES = float(os.environ.get('CABLES', 8))
def props(s):
    g = GProp_GProps(); BRepGProp.VolumeProperties_s(s.wrapped, g); c = g.CentreOfMass(); m = g.MatrixOfInertia(); return g.Mass(), np.array([c.X(), c.Y(), c.Z()]), np.array([[m.Value(i, j) for j in (1, 2, 3)] for i in (1, 2, 3)])
def suma(cu):
    M = sum(c[1] for c in cu); C = sum(c[1] * c[2] for c in cu) / M; I = np.zeros((3, 3))
    for n, m, c, i in cu: d = c - C; I += i + m * (d @ d * np.eye(3) - np.outer(d, d))
    return M, C, I
def cuerpos(ruta):
    o = []
    for n, s in leer(ruta):
        if n.startswith('Alarma'): continue      # se quita para correr
        v, c, i = props(s); m = COMP[n] if n in COMP else v * DENS[n] / 1000; o.append((n, m, c, i * m / v))
    return o
if __name__ == '__main__':
    cu = cuerpos(sys.argv[1]); q = [c for c in cu if c[0] == 'PCB chasis'][0]; M0 = sum(c[1] for c in cu)
    # los cables van de la batería a la electrónica: caja de 110 x 90 x 8 mm centrada en la zona de la turbina
    cu.append(('Cables y soldadura (supuesto)', CABLES, np.array([0, -30., 10]), CABLES / 12 * np.diag([90**2 + 8**2, 110**2 + 8**2, 110**2 + 90**2]))); M, C, I = suma(cu)
    rueda = suma([c for c in cu if c[0] in ('Núcleo de rueda', 'Espuma de rueda', 'Piel de silicón') and c[2][0] > 0]); loca = [c for c in cu if c[0].startswith('Rueda loca')][0][2]; tur = suma([c for c in cu if 'urbina' in c[0]])[1]; imu = [c for c in cu if 'BMI270' in c[0]][0][2]
    sen = 182.6 - 2.6; sen = round(-min(s.BoundingBox().ymin for n, s in leer(sys.argv[1]) if n.startswith("Regleta")) - 4.23, 1)
    J0 = 5.9e-6; rin = float(os.environ.get('J_RUEDA_ANTERIOR', 0)); Jr = rueda[2][0, 0] * 1e-9
    d = dict(motor='profast', masa=round(M / 1000, 4), com=round(-C[1] / 1000, 4), altura=round(C[2] / 1000, 4), inercia=round(I[2, 2] * 1e-9, 7), loca=round(-loca[1] / 1000, 4), via=.19, ancho=.04, mu=.9, mu_loca=.05, com_turbina=round(-tur[1] / 1000, 4), sensor=sen / 1000, imu=[round(-imu[1] / 1000, 4), round(imu[0] / 1000, 4)], J=round(J0 - (rin - Jr), 9) if rin else J0)
    json.dump(d, open(sys.argv[2], 'w'), indent=1)
    t = {}
    for n, m, c, i in cu: a = t.setdefault(n, [0, 0, 0, 0, 0]); a[0] += 1; a[1] += m; a[2] += m * c[0]; a[3] += m * -c[1]; a[4] += m * c[2]
    with open(sys.argv[3], 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['pieza', 'cantidad', 'masa_total_g', 'x_lateral_mm', 'adelante_del_eje_mm', 'altura_mm', 'porcentaje'])
        for n, a in sorted(t.items(), key=lambda a: -a[1][1]): w.writerow([n, a[0], round(a[1], 2), *(round(v / a[1], 1) for v in a[2:]), round(100 * a[1] / M, 1)])
        w.writerow(['TOTAL', '', round(M, 1), round(C[0], 2), round(-C[1], 2), round(C[2], 2), 100])
    N = M / 1000 * 9.81; nl = N * -C[1] / -loca[1]; print(json.dumps(d)); print(f'CAD {M0:.1f} g + cables {CABLES:g} = {M:.1f} g; una rueda {rueda[0]:.2f} g, J rueda {Jr:.3g}; carga en la rueda loca {100 * nl / N:.0f} %; Ixx {I[0, 0]*1e-9:.3g} Iyy {I[1, 1]*1e-9:.3g} Izz {I[2, 2]*1e-9:.3g} kg m2')
