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


# Pista de la foto, con la perspectiva corregida sobre una lona supuesta de 3.60 x 2.40 m.
# Cruza sobre sí misma tres veces y tiene dos tramos punteados.
FOTO = [
    (0.70, 1.675, 0.15), (3.37, 1.675, 0.30), (3.37, 2.275, 0.30), (1.55, 2.275, 0.13), (1.55, 2.005, 0.13),
    (2.42, 2.005, 0.12), (2.42, 0.205, 0.13), (3.275, 0.205, 0.12), (3.275, 0.41, 0.10), (3.145, 0.51, 0.085),
    (3.145, 0.62, 0.085), (3.275, 0.70, 0.085), (3.275, 0.80, 0.085), (3.145, 0.89, 0.085), (3.145, 0.985, 0.08),
    (3.275, 1.07, 0.10), (3.275, 1.363, 0.12), (1.95, 1.363, 0.12), (1.95, 1.18, 0.10), (1.62, 0.99, 0.10),
    (1.62, 0.60, 0.10), (1.95, 0.41, 0.10), (1.95, 0.205, 0.12),
    (0.235, 0.205, 0.0975), (0.235, 0.40, 0.0975), (0.545, 0.40, 0.0975), (0.545, 0.595, 0.0975),
    (0.235, 0.595, 0.0975), (0.235, 0.79, 0.0975), (0.545, 0.79, 0.0975), (0.545, 0.985, 0.0975),
    (0.235, 0.985, 0.0975), (0.235, 1.18, 0.0975), (0.53, 1.18, 0.09), (0.53, 1.37, 0.10),
    (0.83, 1.37, 0.13), (0.83, 0.41, 0.12), (1.27, 0.41, 0.12), (1.27, 1.15, 0.10), (1.61, 1.33, 0.10),
    (1.61, 1.917, 0.12), (1.275, 1.917, 0.10), (0.715, 2.285, 0.10), (0.53, 2.285, 0.10), (0.225, 2.045, 0.08),
    (0.225, 1.95, 0.08),
]
# (x0, x1, y0, y1): partes sin pintar
HUECOS_FOTO = ([(2.38, 2.46, a, a + 0.09) for a in (1.03, 0.84, 0.66, 0.48)]
               + [(a, a + 0.11, 0.165, 0.245) for a in (1.385, 1.125, 0.875, 0.62)])
def azar(semilla):
    """Pista al azar en la misma lona: curvas de 10 a 20 cm, a veces un cruce, y tramos punteados."""
    g = np.random.default_rng(semilla)
    while True:
        n = int(g.integers(12, 19))
        a = np.sort(g.uniform(0, 2 * np.pi, n))
        f = g.uniform(0.35, 1.0, n)
        v = np.c_[1.8 + 1.6 * f * np.cos(a), 1.2 + 1.0 * f * np.sin(a)]
        if g.random() < 0.5:                      # invertir un pedazo hace que la línea se cruce
            i = int(g.integers(1, n - 5)); v[i:i + 4] = v[i:i + 4][::-1]
        vs = [(x, y, r) for (x, y), r in zip(v, g.uniform(0.10, 0.20, n))]
        b = np.roll(v, -1, 0) - v
        th = np.unwrap(np.arctan2(b[:, 1], b[:, 0]))
        giro = np.abs((np.diff(np.r_[th[-1], th]) + np.pi) % (2 * np.pi) - np.pi)
        if giro.max() > np.radians(140) or np.hypot(*b[0]) < 0.6:
            continue
        try:
            pts, kap, L = trazar(vs)
        except ValueError:
            continue
        if separacion(pts, L) < 0.12 or not 7 < L < 20:
            continue
        rect = [i for i in range(1, n) if np.hypot(*b[i]) > 1.0]
        return vs, rect[:2]


def separacion(pts, L):
    """Menor distancia entre tramos que no se cruzan: dos líneas casi paralelas y juntas confunden a cualquiera."""
    q = pts[::10]; k = len(q); t = np.roll(q, -1, 0) - q; t /= np.hypot(*t.T)[:, None]
    d = np.hypot(q[:, None, 0] - q[None, :, 0], q[:, None, 1] - q[None, :, 1])
    i = np.arange(k); l = np.abs(i[:, None] - i[None]); l = np.minimum(l, k - l) * L / k
    seno = np.abs(t[:, None, 0] * t[None, :, 1] - t[:, None, 1] * t[None, :, 0])
    return d[(l > 0.45) & (seno < 0.8)].min()


def borde(cual):
    """Ancho en metros de cada borde negro: de 1 a 5 cm según la pista."""
    c = str(cual).split(":")[-1] if str(cual).startswith("inv:") else ""
    return [0.010, 0.019, 0.030, 0.050][int(c) % 4] if c.isdigit() else 0.019


def invertir(pts, ok, L, b, semilla, cuantos=2, rectas=False):
    """Marca con 2 tramos de 10 a 40 cm, en recta o curva, lejos de huecos y de otras líneas.
    Con rectas=True empieza y termina en recta (en medio puede haber curva)."""
    t = np.roll(pts, -1, 0) - pts; th = np.unwrap(np.arctan2(t[:, 1], t[:, 0]))
    g = np.random.default_rng(semilla + 77); ok = ok.copy(); n = len(pts); paso = L / n; hechos = 0
    for _ in range(3000):
        m = int(g.uniform(0.10, 0.40) / paso); a = int(g.integers(int(0.3 / paso), n - m - int(0.2 / paso)))
        k = int(0.06 / paso)
        if (ok[a - k:a + m + k] != 1).any():
            continue
        if rectas and any(abs(th[j + 15] - th[j - 15]) > 0.01 for j in (a, a + m)):
            continue
        z = np.arange(a, a + m, 5); q = np.arange(0, n, 5)
        d = np.hypot(pts[z, None, 0] - pts[None, q, 0], pts[z, None, 1] - pts[None, q, 1])
        l = np.abs(z[:, None] - q[None]); l = np.minimum(l, n - l) * paso
        if d[l > 0.35].min() < 0.0095 + b + 0.045:
            continue
        ok[a:a + m] = 2; hechos += 1
        if hechos == cuantos:
            break
    return ok


def preparar(cual):
    """'dificil', 'foto' o un número (semilla al azar) -> puntos, pintado, largo.
    Con "inv:" adelante agrega dos tramos invertidos (línea blanca con bordes negros, valor 2).
    Un número de 1000 en adelante hace que esos tramos empiecen y terminen en recta."""
    if str(cual).startswith("inv:"):
        c, _, k = cual[4:].partition(":")               # "inv:300", "inv:foto:7"
        pts, ok, L = preparar(int(c) if c.isdigit() else c)
        k = int(k or (c if c.isdigit() else 1))
        return pts, invertir(pts, ok, L, borde(cual), k, 2 if c.isdigit() else 3, k >= 1000), L
    if cual == "dificil":
        pts, _, L = trazar(VERTICES); return pts, np.ones(len(pts), np.int32), L
    if cual == "foto":
        pts, _, L = trazar(FOTO); return pts, pintado(pts, HUECOS_FOTO), L
    vs, rect = azar(cual)
    pts, _, L = trazar(vs); ok = np.ones(len(pts), np.int32)
    v = np.array([w[:2] for w in vs])
    for i in rect:                                # cuatro huecos de 9 cm a la mitad de la recta
        a, c = v[i], v[(i + 1) % len(v)]; l = np.hypot(*(c - a)); t = (c - a) / l
        s = (pts - a) @ t; lado = np.abs((pts - a) @ np.array([-t[1], t[0]]))
        for k in range(4):
            h = l / 2 - 0.33 + 0.19 * k
            ok[(lado < 0.002) & (s > h - LINEA / 2) & (s < h + 0.09 + LINEA / 2)] = 0
    return pts, ok, L


def pintado(pts, huecos):
    """1 donde hay línea y 0 en los huecos (recortado para que el borde quede recto)."""
    ok = np.ones(len(pts), np.int32)
    m = LINEA / 2
    for a, b, c, d in huecos:
        h = b - a > d - c            # tramo horizontal: el hueco se mide en x
        mx, my = (m, 0) if h else (0, m)
        ok[(pts[:, 0] > a - mx) & (pts[:, 0] < b + mx) & (pts[:, 1] > c - my) & (pts[:, 1] < d + my)] = 0
    return ok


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


def con_trampa(semilla):
    """True si un punteado queda a menos de 10 cm de una curva o lo cruza otra línea (muchos reglamentos lo prohíben)."""
    vs, rect = azar(semilla)
    pts, kap, L = trazar(vs)
    ok = preparar(semilla)[1]
    n = len(pts); paso = L / n; m = int(round(0.10 / paso)); malo = np.flatnonzero(ok == 0)
    if not len(malo):
        return False
    zona = np.zeros(n, bool)
    for i in malo:
        zona[np.arange(i - m, i + m + 1) % n] = True
    if (np.abs(np.asarray(kap))[zona] > 0.01).any():
        return True
    z = np.flatnonzero(zona)[::5]; q = np.arange(0, n, 5)
    d = np.hypot(pts[z, None, 0] - pts[None, q, 0], pts[z, None, 1] - pts[None, q, 1])
    lej = np.abs(z[:, None] - q[None]); lej = np.minimum(lej, n - lej) * paso
    return bool((d[lej > 0.4] < 0.06).any())
