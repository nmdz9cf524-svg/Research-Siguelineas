"""Compara los dos chasis (turbina al centro y en la cola) en la pista difícil.

A cada uno se le busca su propio control con el mismo procedimiento, se le da el menor margen
con el que pasan 300 de 300 robots, y se prueba con 1000 robots nuevos.

Uso: python3 comparar.py centro|cola   ->  comparacion_<chasis>.json
"""
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import optimizar as O
import robot as R

AQUI = os.path.dirname(os.path.abspath(__file__))
CASOS = {"sin_turbina": (0, 0.0), "turbina50": (0, 0.5), "turbina100": (0, 1.0), "memoria100": (2, 1.0)}


def bien(r):
    return bool(r.completo and r.e_max < 0.0333 and r.levanta <= 20)


def main(cuerpo):
    lib, _ = R.cargar()
    previo = json.load(open(f"{AQUI}/parametros_memoria.json"))
    sal = {}
    for nombre, (modo, turbina) in CASOS.items():
        par = R.PAR_ENCODER if modo else 0.022
        lento = previo["reconocimiento"] if modo else None
        p = O.buscar(modo, lento, rondas=16, pob=40, semillas=6, inicio=previo["rapida"] if modo else None,
                     azar=7, turbina=turbina, cuerpo=cuerpo, par=par)

        def correr(q, base, n):
            with ThreadPoolExecutor(2) as ex:
                return list(ex.map(lambda i: R.correr(lib, q, modo, lento, R.variado(base + i, par, cuerpo), base + i), range(n)))

        for f in (1, 0.97, 0.94, 0.91, 0.88, 0.85, 0.82, 0.78, 0.74, 0.7):
            if modo:
                q = dict(p, a_lat=p["a_lat"] * f**2, v_max=p["v_max"] * f, a_freno=p["a_freno"] * f)
            else:
                q = dict(p, v_recta=p["v_recta"] * f, v_curva=p["v_curva"] * f)
            if all(map(bien, correr(q, 200_000_000, 300))):
                break
        rs = correr(q, 300_000_000, 1000)
        t = np.array([r.tiempo for r in rs if r.completo])
        sal[nombre] = dict(margen=f, terminan=len(t), sin_falla=sum(map(bien, rs)), promedio_s=round(float(t.mean()), 2),
                           peor_s=round(float(t.max()), 2), error_max_mm=round(1000 * max(r.e_max for r in rs), 1),
                           levanta_max_ms=max(r.levanta for r in rs), parametros=q)
        print(cuerpo, nombre, {k: v for k, v in sal[nombre].items() if k != "parametros"}, flush=True)
        json.dump(sal, open(f"{AQUI}/comparacion_{cuerpo}.json", "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1])
