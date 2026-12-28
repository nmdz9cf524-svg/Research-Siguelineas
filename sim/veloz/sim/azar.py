"""Robot sin memoria ni encoders: busca ajustes que sirvan en varias pistas a la vez
y los prueba en pistas al azar que nunca vio.

Uso: python3 azar.py <cuerpo> [semilla]   (ver correr_azar.sh)"""
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import robot as R

RANGO = dict(kp=(.06, .8), kd=(.003, .06), filtro=(.001, .012), v_recta=(.7, 4.5), v_curva=(.3, 2.2),
             e_freno=(4, 60), t_acel=(.02, .8))
RANGO_G = dict(ke=(.03, .5), kde=(.001, .08), kw=(.03, 1.5), filtro=(.001, .01), ce=(.02, 2), t_k=(.005, .15), t_h=(.02, .3), v_h=(.7, 2.5), cd=(.0003, .08),
               a_lat=(7, 30), a_acel=(4, 40), a_freno=(8, 60), v_max=(1.3, 3.4), kv=(.5, 10))
MODO = int(os.environ.get("MODO", 0))
if MODO == 3:
    RANGO = RANGO_G
FIJO = dict(ke=.1, kde=.01, kw=.1, ce=.1, t_k=.03, t_h=.1, cd=.001, v_h=1.2, kp=0, kd=0, v_recta=1, v_curva=1, e_freno=10, t_acel=.3, turbina=1.0, a_lat=1, a_acel=1, a_freno=1, v_max=1, kv=1, adelanto=0, giro=0, ad_giro=0)
FINO = bool(os.environ.get('FINO'))   # ajuste final: pasos cortos y más vueltas en mal día
ENTRENA = ["foto", "dificil", 1, 3] if MODO == 3 else ["foto", "dificil", 1, 2, 3, 4]
NOMBRES = list(RANGO)


def main(cuerpo, semilla):
    par = .022 if cuerpo == "base" else .0167
    ex = ThreadPoolExecutor(int(os.environ.get("HILOS", 2)))
    libs = {c: R.cargar(c) for c in ENTRENA}
    lo, hi = np.log([RANGO[k] for k in NOMBRES]).T
    g = np.random.default_rng(semilla)
    media, desv = (lo + hi) / 2, (hi - lo) / 3.5
    PESO = [3, 2, 1, 1] if MODO == 3 else [3, 1, 1, 1, 1, 1]

    def nota(p, casos):
        """Segundos por cada 20 m; salirse cuesta mucho más que ir lento."""
        c = []
        for (lib, L), w in zip(libs.values(), PESO):
            z = []
            for rb, i in casos:
                r = R.correr(lib, p, MODO, None, rb, i)
                z.append(r.tiempo * 20 / L if r.completo else 90 - 40 * r.avance)
            c.append(w * (np.mean(z) + .5 * max(z)))
        return sum(c) / sum(PESO) / 1.5

    if os.environ.get('INICIO'):
        a = json.load(open(os.environ['INICIO']))
        media, desv = np.clip(np.log([a.get(k) or FIJO.get(k) or 1 for k in NOMBRES]), lo, hi), (hi - lo) / (14 if FINO else 5)
    for k in range(int(os.environ.get("RONDAS", 22))):
        z = np.clip(media + desv * g.standard_normal((28, len(NOMBRES))), lo, hi)
        z[0] = media
        casos = [(R.variado(1000 * k + i, par, cuerpo), 50 * k + i + 1) for i in range(1 if FINO else 2)]
        casos += [(R.duro(1000 * k + 9 + i, par, cuerpo), 50 * k + 9 + i) for i in range(6 if FINO else 3)]
        c = np.array(list(ex.map(lambda v: nota(dict(FIJO, **dict(zip(NOMBRES, np.exp(v)))), casos), z)))
        o = np.argsort(c)[:8]
        media = .3 * media + .7 * z[o].mean(0)
        desv = .3 * desv + .7 * z[o].std(0) + .01
        if k % 5 == 4:
            print(cuerpo, k + 1, round(float(c[o[0]]), 2), round(float(c[0]), 2), flush=True)
    p = dict(FIJO, **{a: float(b) for a, b in zip(NOMBRES, np.exp(media))})
    json.dump(p, open(f"../resultados/{'giro' if MODO == 3 else 'sin_memoria'}{os.environ.get('SUF', '')}_{cuerpo}.json", "w"), indent=1)
    for c, (lib, L) in libs.items():
        if MODO == 3:
            break
        rs = list(ex.map(lambda i: R.correr(lib, p, MODO, None, R.variado(5 * 10**8 + i, par, cuerpo), i + 7), range(60)))
        t = [r.tiempo for r in rs if r.completo]
        print("RES", cuerpo, c, f"{L:.1f} m", len(t), "de 60", round(float(np.mean(t)), 2) if t else "-", flush=True)
    print(p, flush=True)


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 1)
