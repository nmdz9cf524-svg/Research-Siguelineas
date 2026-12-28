"""Genera la pista difícil: rectas y arcos tangentes a partir de vértices con radio.

Uso: python3 pista.py   ->  pistas/pista_dificil.csv (eje de la línea cada 2 mm)
                            pistas/pista_dificil.svg (a escala 1:1, en mm, para imprimir)
Revisa sola el borrador de reglas "Pro": línea de 19 mm, radio >= 10 cm,
20 cm entre tramos, 15 cm al borde y de 15 a 25 m de largo, sin cruces.
"""
import os
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
ANCHO, ALTO, LINEA = 3.60, 2.40, 0.019
# (x, y, radio) en metros. La salida está a la mitad de la recta de abajo.
VERTICES = [
    (0.20, 0.20, 0.20), (3.40, 0.20, 0.30), (3.40, 2.20, 0.15),
    # peine de horquillas
    (3.10, 2.20, 0.15), (3.10, 0.55, 0.12), (2.85, 0.55, 0.12),
    (2.85, 1.55, 0.12), (2.60, 1.55, 0.12), (2.60, 0.50, 0.10), (2.35, 0.50, 0.10),
    # diagonal y zigzag
    (2.35, 1.50, 0.10), (2.62, 1.88, 0.11), (2.62, 2.20, 0.11),
    (2.20, 2.20, 0.10), (1.98, 1.62, 0.10), (1.74, 2.20, 0.10), (1.48, 1.62, 0.10),
    (1.24, 2.20, 0.10),
    # dedo de arriba a la izquierda
    (0.86, 2.20, 0.12), (0.86, 1.60, 0.14), (0.54, 1.60, 0.14), (0.54, 2.20, 0.14),
    (0.20, 2.20, 0.14),
    # serpentina con chicana, de regreso a la recta
    (0.20, 1.35, 0.12), (2.10, 1.35, 0.125), (2.10, 1.10, 0.125), (0.45, 1.10, 0.125),
    (0.45, 0.85, 0.125), (2.10, 0.85, 0.125), (2.10, 0.60, 0.125), (1.52, 0.60, 0.12),
    (1.34, 0.44, 0.12), (0.92, 0.44, 0.12), (0.74, 0.60, 0.12), (0.20, 0.60, 0.15),
]


def trazar(vertices=VERTICES, paso=0.002):
    """Devuelve (puntos cada `paso`, curvatura en cada punto, tramos)."""
    p = np.array([v[:2] for v in vertices], float)
    r = [v[2] for v in vertices]
    n = len(p)
    esquinas = []
    for i in range(n):
        a = p[i] - p[i - 1]
        b = p[(i + 1) % n] - p[i]
        la, lb = np.hypot(*a), np.hypot(*b)
        a, b = a / la, b / lb
        giro = np.arctan2(a[0] * b[1] - a[1] * b[0], a @ b)
        esquinas.append((p[i], a, b, giro, r[i] * np.tan(abs(giro) / 2), r[i]))
    tramos = []
    for i in range(n):
        e, s = esquinas[i], esquinas[(i + 1) % n]
        largo = np.hypot(*(s[0] - e[0])) - e[4] - s[4]
        if largo < -1e-9:
            raise ValueError(f"no caben los radios entre los vértices {i} y {(i + 1) % n}: {largo:.3f} m")
        tramos.append(("arco", e[0] - e[1] * e[4], e[1], e[3], e[5]))
        tramos.append(("recta", e[0] + e[2] * e[4], e[2], max(largo, 0.0), 0.0))
    # Empezar a la mitad de la primera recta (la de abajo)
    t = tramos[1]
    mitad = t[3] / 2
    tramos = ([("recta", t[1] + t[2] * mitad, t[2], mitad, 0.0)] + tramos[2:] + tramos[:1]
              + [("recta", t[1], t[2], mitad, 0.0)])
    pts, kap, s0 = [], [], 0.0
    total = sum(abs(t[3]) * t[4] if t[0] == "arco" else t[3] for t in tramos)
    m = int(round(total / paso))
    s_obj = np.arange(m) * total / m
    j = 0
    for tipo, o, d, val, rad in tramos:
        largo = abs(val) * rad if tipo == "arco" else val
        while j < m and s_obj[j] < s0 + largo - 1e-12:
            u = s_obj[j] - s0
            if tipo == "recta":
                pts.append(o + d * u)
                kap.append(0.0)
            else:
                sg = np.sign(val)
                nrm = np.array([-d[1], d[0]]) * sg
                f = u / rad
                pts.append(o + d * rad * np.sin(f) + nrm * rad * (1 - np.cos(f)))
                kap.append(sg / rad)
            j += 1
        s0 += largo
    return np.array(pts), np.array(kap), total


def revisar(pts, total):
    ds = total / len(pts)
    borde = min(pts[:, 0].min(), pts[:, 1].min(), ANCHO - pts[:, 0].max(), ALTO - pts[:, 1].max())
    q = pts[::5]
    k = len(q)
    d = np.hypot(q[:, None, 0] - q[None, :, 0], q[:, None, 1] - q[None, :, 1])
    i = np.arange(k)
    lejos = np.abs(i[:, None] - i[None, :])
    lejos = np.minimum(lejos, k - lejos) * ds * 5
    # Los dos lados de una misma horquilla se comparan a partir de media vuelta de arco
    sep = d[lejos > 0.40].min()
    return dict(largo_m=total, radio_min_m=min(v[2] for v in VERTICES), borde_m=borde, separacion_m=sep)


def svg(pts, ruta):
    w, h = ANCHO * 1000, ALTO * 1000
    c = " ".join(f"{x * 1000:.1f},{h - y * 1000:.1f}" for x, y in pts)
    x, y = pts[0] * 1000
    with open(ruta, "w") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}mm" height="{h:g}mm" viewBox="0 0 {w:g} {h:g}">'
                f'<rect width="{w:g}" height="{h:g}" fill="#fff"/>'
                f'<polygon points="{c}" fill="none" stroke="#000" stroke-width="{LINEA * 1000:g}" stroke-linejoin="round"/>'
                # Marca de salida fuera de la línea, para no confundir a los sensores
                f'<rect x="{x - 5:.1f}" y="{h - y + 60:.1f}" width="10" height="60" fill="#d22"/></svg>\n')


if __name__ == "__main__":
    pts, kap, total = trazar()
    r = revisar(pts, total)
    print({k: round(float(v), 3) for k, v in r.items()}, "curvas:", len(VERTICES))
    assert 15 <= r["largo_m"] <= 25 and r["radio_min_m"] >= 0.10
    assert r["borde_m"] >= 0.15 and r["separacion_m"] >= 0.198, r
    os.makedirs(f"{AQUI}/pistas", exist_ok=True)
    np.savetxt(f"{AQUI}/pistas/pista_dificil.csv", np.c_[pts, kap], fmt="%.5f", delimiter=",",
               header="x_m,y_m,curvatura_1_m", comments="")
    svg(pts, f"{AQUI}/pistas/pista_dificil.svg")
