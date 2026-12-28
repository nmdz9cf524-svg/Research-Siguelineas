"""Busca los parámetros más rápidos que terminen la vuelta con todos los robots variados.

Uso: python3 optimizar.py [reactivo|memoria] [semilla] [salida] [turbina 0..1]   ->  parametros_<modo>.json
"""
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import robot as R

AQUI = os.path.dirname(os.path.abspath(__file__))
# (mínimo, máximo) de cada parámetro
RANGO = dict(kp=(0.1, 0.8), kd=(2e-3, 0.03), filtro=(1e-3, 0.012), v_recta=(1.0, 4.0), v_curva=(0.4, 1.6),
             e_freno=(3, 40), t_acel=(0.02, 1.0))
RANGO_MEM = dict(kp=(0.05, 1.2), kd=(2e-3, 0.06), filtro=(5e-4, 0.01), a_lat=(3, 45), a_acel=(2, 30),
                 a_freno=(1, 25), v_max=(1.2, 5), kv=(0.5, 10), adelanto=(0.001, 0.12),
                 giro=(0.1, 1.5), ad_giro=(0.001, 0.12))
FIJO = dict(a_lat=1, a_acel=1, a_freno=1, v_max=1, kv=1, adelanto=0, giro=0, ad_giro=0, v_recta=1, v_curva=1, e_freno=10, t_acel=.3)
E_OK = float(os.environ.get('E_OK', 0.022))  # la línea debe quedar siempre bajo la barra de sensores (llega a 33 mm)


def costo(r):
    if not r.completo:
        return 60 - 30 * r.avance
    # Una nariz levantada más de 20 ms aleja los sensores del piso
    return r.tiempo + 400 * max(0, r.e_max - E_OK) + 0.02 * max(0, r.levanta - 20)


def buscar(modo, lento=None, rondas=28, pob=48, semillas=5, inicio=None, azar=3, turbina=1.0,
           cuerpo=None, par=0.022):
    lib, _ = R.cargar()
    rango = RANGO_MEM if modo else RANGO
    nombres = list(rango)
    lo, hi = np.log([rango[k] for k in nombres]).T
    g = np.random.default_rng(azar)
    media, desv = (lo + hi) / 2, (hi - lo) / 3
    if inicio:
        media = np.log([inicio.get(k, np.exp(m)) for k, m in zip(nombres, media)])
        desv = desv / 2
    mejor = (1e9, None)
    with ThreadPoolExecutor(int(os.environ.get('HILOS', 4))) as ex:
        for k in range(rondas):
            z = np.clip(media + desv * g.standard_normal((pob, len(nombres))), lo, hi)
            z[0] = media
            robots = [R.variado(1000 * k + i, par, cuerpo) for i in range(semillas)]

            def nota(v):
                p = dict(FIJO, turbina=turbina, **dict(zip(nombres, np.exp(v))))
                c = [costo(R.correr(lib, p, modo, lento, rb, 50 * k + i + 1)) for i, rb in enumerate(robots)]
                return 0.4 * np.mean(c) + 0.6 * max(c)

            c = np.array(list(ex.map(nota, z)))
            o = np.argsort(c)[:pob // 6]
            if c[o[0]] < mejor[0]:
                mejor = (c[o[0]], z[o[0]])
            media = 0.3 * media + 0.7 * z[o].mean(0)
            desv = 0.3 * desv + 0.7 * z[o].std(0) + 0.01
            if k % 10 == 9:
                print(k + 1, "mejor", round(float(c[o[0]]), 2), "media", round(float(c[0]), 2), flush=True)
        # Final justa: el promedio y el mejor, con 64 robots que no se usaron para buscar
        fin = []
        for v in (media, mejor[1]):
            p = dict(FIJO, turbina=turbina, **{a: float(b) for a, b in zip(nombres, np.exp(v))})
            rs = list(ex.map(lambda i: R.correr(lib, p, modo, lento, R.variado(9_000_000 + i, par, cuerpo), i + 1), range(64)))
            fin.append((np.mean([costo(r) for r in rs]), sum(r.completo for r in rs), p))
    fin.sort(key=lambda f: f[0])
    print("final:", round(float(fin[0][0]), 2), "s;", fin[0][1], "de 64 completan")
    return fin[0][2]


if __name__ == "__main__":
    modo = sys.argv[1] if len(sys.argv) > 1 else "reactivo"
    azar = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    salida = sys.argv[3] if len(sys.argv) > 3 else f"{AQUI}/parametros_{modo}.json"
    if modo == "memoria":
        ruta = f"{AQUI}/parametros_memoria.json"
        previo = json.load(open(ruta))["rapida"] if os.path.exists(ruta) else None  # sigue desde lo último
        # Vuelta lenta de reconocimiento, con margen de agarre
        lento = dict(FIJO, turbina=1.0, kp=0.46, kd=0.016, filtro=0.004, v_recta=0.8, v_curva=0.75, e_freno=15, t_acel=0.3)
        p = {"reconocimiento": lento, "rapida": buscar(2, lento, rondas=20, semillas=6, inicio=previo, azar=azar)}
    else:
        p = buscar(0, rondas=18, semillas=7, azar=azar,
                   turbina=float(sys.argv[4]) if len(sys.argv) > 4 else 1.0)
    json.dump(p, open(salida, "w"), indent=1)
    print(json.dumps(p, indent=1))
