"""Prueba final: muchos robots distintos en la pista, con los parámetros guardados.

Uso: python3 probar.py [cuántos]   ->  resultados.json y pistas/vuelta.svg
Termina con error si alguno no completa la vuelta o pierde la línea.
"""
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import pista
import robot as R

AQUI = os.path.dirname(os.path.abspath(__file__))
BARRA_MM = 33.3  # último sensor: más allá de esto se pierde la línea


def main(n):
    lib, largo = R.cargar()
    reac = json.load(open(f"{AQUI}/parametros_reactivo.json"))
    mem = json.load(open(f"{AQUI}/parametros_memoria.json"))
    casos = {"reactivo": (reac, 0, None), "memoria": (mem["rapida"], 2, mem["reconocimiento"])}
    for nombre in ("turbina50", "sin_turbina"):
        ruta = f"{AQUI}/parametros_{nombre}.json"
        if os.path.exists(ruta):
            casos[nombre] = (json.load(open(ruta)), 0, None)
    sal, mal = {"pista_m": round(largo, 2), "robots": n}, False
    with ThreadPoolExecutor(os.cpu_count()) as ex:
        for nombre, (p, modo, lento) in casos.items():
            par = R.PAR_ENCODER if modo else 0.022
            rs = list(ex.map(lambda i: R.correr(lib, p, modo, lento, R.variado(111_000_000 + i, par), 8_000_000 + i), range(n)))
            nom = R.correr(lib, p, modo, lento, R.nominal(par=par))
            ok = [r for r in rs if r.completo]
            t = np.array([r.tiempo for r in ok])
            e = np.array([r.e_max for r in ok]) * 1000
            sal[nombre] = dict(completan=len(ok), sin_perder_linea=int((e < BARRA_MM).sum()),
                               nominal_s=round(nom.tiempo, 2), nominal_v_media=round(largo / nom.tiempo, 2),
                               nominal_v_max=round(nom.v_max, 2), promedio_s=round(float(t.mean()), 2),
                               mejor_s=round(float(t.min()), 2), peor_s=round(float(t.max()), 2),
                               error_max_mm=round(float(e.max()), 1))
            mal |= len(ok) < n or (e >= BARRA_MM).any()
    json.dump(sal, open(f"{AQUI}/resultados.json", "w"), indent=1)
    print(json.dumps(sal, indent=1))
    p, modo, lento = casos["memoria"]
    dibujar(R.correr(lib, p, modo, lento, R.nominal(par=R.PAR_ENCODER), traza=True)[1])
    return mal


def dibujar(z):
    """La pista con la trayectoria del sensor coloreada por velocidad (azul lento, rojo rápido)."""
    w, h = pista.ANCHO * 1000, pista.ALTO * 1000
    pts, _, _ = pista.trazar()
    sx, sy = z[:, 0] + 0.1265 * np.cos(z[:, 2]), z[:, 1] + 0.1265 * np.sin(z[:, 2])
    v0, v1 = 0.6, z[:, 3].max()
    linea = " ".join(f"{x * 1000:.0f},{h - y * 1000:.0f}" for x, y in pts[::4])
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}"><rect width="{w:g}" height="{h:g}" fill="#fff"/>'
         f'<polygon points="{linea}" fill="none" stroke="#c9c9c9" stroke-width="26"/>']
    for i in range(0, len(z) - 4, 4):
        f = min(1, max(0, (z[i, 3] - v0) / (v1 - v0)))
        s.append(f'<path d="M{sx[i] * 1000:.0f} {h - sy[i] * 1000:.0f}L{sx[i + 4] * 1000:.0f} {h - sy[i + 4] * 1000:.0f}" '
                 f'stroke="rgb({40 + 190 * f:.0f},{90 - 50 * f:.0f},{220 - 180 * f:.0f})" stroke-width="13" stroke-linecap="round"/>')
    s.append(f'<text x="1500" y="2330" font-size="60" font-family="sans-serif">azul {v0:.1f} m/s · rojo {v1:.1f} m/s</text></svg>\n')
    open(f"{AQUI}/pistas/vuelta.svg", "w").write("".join(s))


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 1000))
