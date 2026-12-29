"""Prueba un robot (regleta de 16 sensores, giroscopio, sin memoria): vueltas normales, en mal día, en pistas al
azar, con tramos blancos y con figuras sobre la línea. Nada de esto se usó para ajustar. Uso: ../validar.sh"""
import json
import os
import sys
import pista
import robot as R

CU, PAR = os.environ["CUERPO"], float(os.environ["PAR"])     # medidas del robot: ver robots.py
AJ = json.load(open(sys.argv[1]))
TAREA, DESDE, HASTA = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
if TAREA == "azar":                                     # pistas DESDE..HASTA, 8 vueltas normales y 8 malas
    for s in range(DESDE, HASTA):
        lib, L = R.cargar(s)
        t = pista.con_trampa(s)
        for nom, f in (("normal", R.variado), ("mal_dia", R.duro)):
            for i in range(8):
                r = R.correr(lib, AJ, 3, None, f(9 * 10**8 + 100 * s + i, PAR, CU), i + 11)
                print("con_trampa" if t else "de_reglamento", nom, s, r.completo, round(L / r.tiempo, 3))
elif TAREA == "blancos":                                # la foto con 3 tramos blancos en lugares distintos
    for s in range(DESDE, HASTA):
        lib, L = R.cargar(f"inv:foto:{s}")
        for nom, f in (("normal", R.variado), ("mal_dia", R.duro)):
            for i in range(5):
                r = R.correr(lib, AJ, 3, None, f(7 * 10**8 + 100 * s + i, PAR, CU), i + 11)
                print("foto_blancos_en_recta" if s >= 1000 else "foto_blancos_en_cualquier_curva", nom, s, r.completo, round(r.tiempo, 3))
elif TAREA.startswith("figuras"):                       # figuras:circulo o figuras_y_blancos:circulo, 3 por pista
    tipo, clase = TAREA.split(":")
    for s in range(DESDE, HASTA):
        q = f"fig:inv:foto:{1000 + s}:{s},{clase}" if tipo == "figuras_y_blancos" else f"fig:foto:{s},{clase}"
        lib, L = R.cargar(q)
        for nom, f in (("normal", R.variado), ("mal_dia", R.duro)):
            for i in range(2):
                r = R.correr(lib, AJ, 3, None, f(6 * 10**8 + 100 * s + i, PAR, CU), i + 11)
                print(f"{tipo}_{clase}", nom, s, r.completo, round(r.tiempo, 3))
else:                                                   # TAREA = foto:normal, dificil:mal_dia...
    pista, nom = TAREA.split(":")
    lib, L = R.cargar(pista)
    for i in range(DESDE, HASTA):
        r = R.correr(lib, AJ, 3, None, (R.variado if nom == "normal" else R.duro)(8 * 10**8 + i, PAR, CU), i + 11)
        print(pista, nom, i, r.completo, round(r.tiempo, 3))
