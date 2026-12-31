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


# competencia/pistas: la pista sencilla, de 4.0 x 2.5 m, con un cruce
SENCILLA = [(.3, .3, .35), (3.7, .3, .35), (3.7, 2.2, .4), (2.9, 2.2, .4), (2.9, 1.25, .25), (1.2, 1.25, .3), (1.2, 2.2, .4), (2.1, 2.2, .4),
            (2.1, .75, .15), (.7, .75, .2), (.7, 2.2, .2), (.3, 2.2, .2)]


DOS_CRUCES = [(.3, 1.25), (3.7, 1.25), (3.7, 2.2), (2.6, 2.2), (2.6, .3), (1.4, .3), (1.4, 2.2), (.3, 2.2)]
SIN_CRUCES = [(.3, .3), (3.7, .3), (3.7, 2.2), (2.9, 2.2), (2.9, .9), (2.1, .9), (2.1, 2.2), (1.3, 2.2), (1.3, .9), (.3, .9)]


ABIERTA = [(.3, .3, .6), (5.7, .3, .6), (5.7, 3.2, .6), (4.2, 3.2, .6), (4.2, 1.6, .5), (1.8, 1.6, .5), (1.8, 3.2, .6), (.3, 3.2, .6)]


def abierta(semilla):
    """Pista de velocista en 6.0 x 3.5 m con curvas de 40 a 60 cm. Con 0, la de base."""
    if not semilla: return trazar(ABIERTA)[::2]
    g = np.random.default_rng(semilla + 70000)
    while True:
        v = [(x + g.uniform(-.12, .12), y + g.uniform(-.12, .12), g.uniform(.4, .6)) for x, y, _ in ABIERTA]
        if semilla & 1: v = [(6 - x, y, r) for x, y, r in v]
        try: return trazar(v)[::2]
        except ValueError: continue


def velocista(semilla):
    """Pista común de velocista en 4.0 x 2.5 m: línea continua, curvas de 15 a 40 cm y de 0 a 2 cruces casi derechos.
    Sin figuras, tramos punteados ni colores al revés. La mitad son variaciones de tres trazos; la otra mitad, al azar."""
    g = np.random.default_rng(semilla + 40000); caso = int(g.integers(6))
    while True:
        if caso < 3:
            v = np.array([w[:2] for w in (SENCILLA, DOS_CRUCES, SIN_CRUCES)[caso]]); v = v + g.uniform(-.14, .14, v.shape)
            v = np.c_[np.clip(v[:, 0], .2, 3.8), np.clip(v[:, 1], .2, 2.3)]
            if semilla & 1: v[:, 0] = 4 - v[:, 0]
            if g.random() < .5: v[:, 1] = 2.5 - v[:, 1]
        else:
            n = int(g.integers(7, 12)); a = 2 * np.pi * (np.arange(n) + g.uniform(-.3, .3, n)) / n; f = g.uniform(.3, 1.0, n)
            v = np.c_[2.0 + 1.75 * f * np.cos(a), 1.25 + 1.0 * f * np.sin(a)]
            if semilla & 1: v = v[::-1]
        n = len(v); b = np.roll(v, -1, 0) - v; th = np.arctan2(b[:, 1], b[:, 0])
        giro = np.abs((th - np.roll(th, 1) + np.pi) % (2 * np.pi) - np.pi)
        if giro.max() > np.radians(150) or np.hypot(*b[0]) < .8:
            continue
        try:
            vs = [(x, y, r) for (x, y), r in zip(v, g.uniform(.15, .40, n))]; pts, _, L = trazar(vs, .02)      # burda: solo para revisar
        except ValueError:
            continue
        if not 7 < L < 20 or separacion(np.repeat(pts, 10, 0), L) < .20:
            continue
        nc = cruces(np.repeat(pts, 10, 0), L)
        if len(nc) <= 2 and all(c > np.radians(60) for c in nc):
            return trazar(vs)[::2]


def cruces(pts, L):
    """Ángulo de cada cruce de la línea consigo misma."""
    q = pts[::10]; k = len(q); t = np.roll(q, -1, 0) - q; o = []
    for i in range(k):
        r = q[i + 5:k - (5 if i < 5 else 0)] - q[i]; u = t[i + 5:k - (5 if i < 5 else 0)]
        den = t[i, 0] * u[:, 1] - t[i, 1] * u[:, 0]
        with np.errstate(divide="ignore", invalid="ignore"):
            s = (r[:, 0] * u[:, 1] - r[:, 1] * u[:, 0]) / den; w = (r[:, 0] * t[i, 1] - r[:, 1] * t[i, 0]) / den
        for j in np.flatnonzero((s >= 0) & (s < 1) & (w >= 0) & (w < 1)):
            o.append(float(np.arcsin(min(1, abs(den[j]) / np.hypot(*t[i]) / np.hypot(*u[j])))))
    return o


def separacion(pts, L):
    """Menor distancia entre tramos que no se cruzan: dos líneas casi paralelas y juntas confunden a cualquiera."""
    q = pts[::10]; k = len(q); t = np.roll(q, -1, 0) - q; t /= np.hypot(*t.T)[:, None]
    d = np.hypot(q[:, None, 0] - q[None, :, 0], q[:, None, 1] - q[None, :, 1])
    i = np.arange(k); l = np.abs(i[:, None] - i[None]); l = np.minimum(l, k - l) * L / k
    seno = np.abs(t[:, None, 0] * t[None, :, 1] - t[:, None, 1] * t[None, :, 0])
    return d[(l > 0.45) & (seno < 0.8)].min()


def borde(cual):
    """Ancho en metros de cada borde negro: de 1 a 5 cm según la pista."""
    cual = str(cual)
    if cual.startswith("fig:"):
        cual = cual[4:].rsplit(":", 1)[0]
    c = cual.split(":")[-1] if cual.startswith("inv:") else ""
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


FORMAS = {"triangulo": 3, "cuadrado": 4, "hexagono": 6}


def distancia(q, v):
    """Distancia con signo (negativa adentro) de los puntos q al polígono v."""
    d = np.full(len(q), 1e9); dentro = np.zeros(len(q), bool)
    for a, b in zip(v, np.roll(v, -1, 0)):
        t = b - a; u = np.clip((q - a) @ t / (t @ t), 0, 1)
        d = np.minimum(d, np.hypot(*(q - a - u[:, None] * t).T))
        c = (a[1] > q[:, 1]) != (b[1] > q[:, 1])
        with np.errstate(divide="ignore", invalid="ignore"):
            dentro ^= c & (q[:, 0] < (b[0] - a[0]) * (q[:, 1] - a[1]) / (b[1] - a[1]) + a[0])
    return np.where(dentro, -d, d)


def figuras(pts, ok, L, semilla, cuantas=5, clase=None, evitar=()):
    """Figuras grandes (triángulos, cuadrados, hexágonos de 15 a 35 cm por lado) con un lado sobre la ruta: en cada
    esquina sale un ramal que no hay que seguir. "contorno": de línea de 19 mm. "rellena": toda negra, solo queda
    limpia una orilla de la línea. "chica": señuelo de 4 a 9 cm encima o junto a la línea."""
    g = np.random.default_rng(semilla + 555); n = len(pts); paso = L / n; hechas = []; usado = np.zeros(n, bool)
    t = np.roll(pts, -1, 0) - pts; ang = np.arctan2(t[:, 1], t[:, 0]); th = np.unwrap(ang); q = np.arange(0, n, 4)
    for v in range(12000):
        if len(hechas) == cuantas:
            break
        cl = clase or ["contorno", "contorno", "rellena", "chica"][int(g.integers(4))]
        chica = cl == "chica"
        forma = list(FORMAS)[int(g.integers(3))]; k = FORMAS[forma]
        lado = g.uniform(.04, .09) if chica else g.uniform(.15, .35) * (.6 if k == 6 else 1)
        m = int(lado / paso); a = int(g.integers(int(.35 / paso), n - m - int(.30 / paso))); b = a + m
        z = slice(a - int(.07 / paso), b + int(.07 / paso))
        if (ok[z] != 1).any() or usado[z].any() or np.ptp(th[z]) > .01:
            continue
        s = int(g.choice([-1, 1])); hueca = cl == "contorno" or (chica and g.random() < .5)
        r = ang[a] + s * 2 * np.pi * np.arange(k) / k; d = lado * np.c_[np.cos(r), np.sin(r)]
        w = pts[a] + np.r_[[[0, 0]], np.cumsum(d, 0)[:-1]]; nrm = s * np.array([-np.sin(ang[a]), np.cos(ang[a])])
        if chica:                                          # encima, tocando o a un lado
            w = w + nrm * (g.choice([-lado / 2, 0, LINEA, g.uniform(LINEA, .05)]))
        o = np.concatenate([w[i] + np.linspace(0, 1, 24)[:, None] * (w[(i + 1) % k] - w[i]) for i in range(k)])
        if (o < .02).any() or (o[:, 0] > ANCHO - .02).any() or (o[:, 1] > ALTO - .02).any():
            continue
        lejos = q[(q < a - int(.12 / paso)) | (q > b + int(.12 / paso))]
        if np.hypot(o[:, None, 0] - pts[None, lejos, 0], o[:, None, 1] - pts[None, lejos, 1]).min() < .055:
            continue
        if not hueca and (distancia(pts[lejos], w) < .055).any():
            continue
        if any(np.hypot(o[:, None, 0] - f["o"][None, :, 0], o[:, None, 1] - f["o"][None, :, 1]).min() < .05 for f in [dict(o=e) for e in evitar] + hechas):
            continue
        usado[z] = True
        hechas.append(dict(clase=cl, forma=forma, hueca=bool(hueca), grosor=LINEA, v=w, o=o, lado=lado, s=(a + m / 2) * paso, lad=s))
    return hechas


def rodear(pts, ok, L, otras, semilla, cuantas=3, forma=None):
    """Figuras de 20 a 34 cm puestas SOBRE la ruta: la línea llega, se abre en dos y la figura se rodea por
    cualquiera de sus lados hasta salir enfrente. Adentro no hay línea. Esquinas sin redondear.
    Devuelve los datos de cada una y los dos caminos (derecha e izquierda, del mismo largo)."""
    g = np.random.default_rng(semilla + 999); n = len(pts); paso = L / n; hechas = []
    t = np.roll(pts, -1, 0) - pts; ang = np.arctan2(t[:, 1], t[:, 0]); th = np.unwrap(ang); q = np.arange(0, n, 4)
    c60, s60 = .5, np.sqrt(.75)
    MEDIAS = {"rombo": [(0, 0), (.5, .5), (1, 0)], "cuadrado": [(0, 0), (0, .5), (1, .5), (1, 0)],
              "triangulo": [(0, 0), (s60, .5), (s60, 0)], "triangulo_al_reves": [(0, 0), (0, .5), (s60, 0)],
              "hexagono": [(0, 0), (.25, .5 * s60), (.75, .5 * s60), (1, 0)],
              "circulo": [(.5 - .5 * np.cos(a), .5 * np.sin(a)) for a in np.linspace(0, np.pi, 40)]}
    for _ in range(12000):
        if len(hechas) == cuantas:
            break
        f = forma or list(MEDIAS)[int(g.integers(6))]; tam = g.uniform(.20, .34)
        me = np.array(MEDIAS[f]) * tam; largo = me[-1, 0]
        m = int(round(largo / paso)); a = int(g.integers(int(.5 / paso), n - m - int(.35 / paso))); b = a + m
        z = slice(a - int(.16 / paso), b + int(.16 / paso))
        if (ok[z] != 1).any() or np.ptp(th[z]) > .01:
            continue
        T = np.array([np.cos(ang[a]), np.sin(ang[a])]); N = np.array([-T[1], T[0]])
        me[:, 0] *= m * paso / largo
        der, izq = pts[a] + me @ np.array([T, -N]), pts[a] + me @ np.array([T, N])
        o = np.concatenate([w[i] + np.linspace(0, 1, 16)[:, None] * (w[i + 1] - w[i]) for w in (der, izq) for i in range(len(w) - 1)])
        if (o < .04).any() or (o[:, 0] > ANCHO - .04).any() or (o[:, 1] > ALTO - .04).any():
            continue
        lejos = q[(q < a - int(.14 / paso)) | (q > b + int(.14 / paso))]
        if np.hypot(o[:, None, 0] - pts[None, lejos, 0], o[:, None, 1] - pts[None, lejos, 1]).min() < .075:
            continue
        if any(np.hypot(o[:, None, 0] - h["o"][None, :, 0], o[:, None, 1] - h["o"][None, :, 1]).min() < .07 for h in otras + hechas):
            continue
        hechas.append(dict(clase="rodeo", forma=f, hueca=True, grosor=LINEA, a=a, b=b, der=der, izq=izq, o=o, lado=tam))
    return sorted(hechas, key=lambda h: h["a"])


def desviar(pts, ok, L, rod):
    """Cambia cada tramo recto por el contorno de su figura. Da los dos caminos, lo pintado y el largo."""
    paso = L / len(pts); A, B, K = [], [], []; j = 0
    def muestra(w):
        s = np.r_[0, np.cumsum(np.hypot(*np.diff(w, axis=0).T))]; m = int(round(s[-1] / paso)); u = np.arange(m) * s[-1] / m
        return np.c_[np.interp(u, s, w[:, 0]), np.interp(u, s, w[:, 1])]
    for f in rod:
        d, i = muestra(f["der"]), muestra(f["izq"])
        A += [pts[j:f["a"]], d]; B += [pts[j:f["a"]], i]; K += [ok[j:f["a"]], np.ones(len(d), ok.dtype)]
        f["s"] = sum(map(len, A)) * paso - len(d) * paso / 2; j = f["b"]
    A.append(pts[j:]); B.append(pts[j:]); K.append(ok[j:])
    A, B, K = np.concatenate(A), np.concatenate(B), np.concatenate(K)
    return A, B, K, len(A) * paso


# Pista de la imagen acotada que mandó el equipo ("reto:110" o "reto:150"). Centro de la línea, en cm; x a la derecha, y hacia arriba.
# Cotas escritas: 60, 40, 30, 20, 60 y radios de 15 y 20. Medido sobre la imagen (4.12 px/cm) y redondeado a 5 cm: lo demás.
# ZONA es el tramo vertical del centro. La imagen dice 150, pero a la escala de las otras cotas mide 109. Con 110 el dibujo cuadra.
# El medio círculo (radio 15) sale de la recta en esquina de 90 grados: la primera tiene hueco, la segunda no.
def reto(zona=110):
    """Devuelve puntos cada 2 mm (m), pintado, largo y la lista de tramos (tipo, largo m, radio m con signo, s inicial)."""
    Z = zona; m = (Z - 30) / 2                       # recta antes y después del medio círculo: iguales (40.1 y 38.5 medidos)
    # desde INICIO hacia arriba. ("r", largo) recta; ("a", radio, grados) + izquierda; ("e", grados) esquina
    ini = 18.5                                       # cm de la salida a la curva de abajo (medido)
    T = [("r", Z - ini), ("a", 20, -180), ("a", 15, 180), ("r", 30), ("a", 15, 90), ("r", 60), ("a", 15, 90), ("r", 20), ("a", 15, -180), ("r", 20),
         ("a", 15, 90), ("r", 60), ("a", 15, 180), ("r", 40), ("a", 15, -90), ("r", m), ("e", -90), ("a", 15, 180), ("e", -90), ("r", m), ("a", 20, -180),
         ("a", 15, 180), ("r", 30), ("a", 15, 90), ("r", 60), ("a", 15, 90), ("r", 20), ("a", 15, -180), ("r", 20), ("a", 15, 90), ("r", 60), ("a", 15, 180),
         ("r", 40), ("a", 15, -90), ("r", ini)]
    x, y, th, s = 140.0, 45.0 + ini, np.pi / 2, 0.0; P = []; tr = []
    for t in T:
        if t[0] == "e": th += np.radians(t[1]); tr.append(("esquina", 0.0, 0.0, s / 100)); continue
        if t[0] == "r": L, k = t[1], 0.0
        else: L, k = t[1] * np.radians(abs(t[2])), np.sign(t[2]) / t[1]
        tr.append(("recta" if k == 0 else "curva", L / 100, 0.0 if k == 0 else 1 / k / 100, s / 100))
        n = max(2, int(round(L / .2))); u = np.arange(n) * L / n
        P.append(np.c_[x + u * np.cos(th), y + u * np.sin(th)] if k == 0 else np.c_[x + (np.sin(th + k * u) - np.sin(th)) / k, y - (np.cos(th + k * u) - np.cos(th)) / k])
        if k == 0: x += L * np.cos(th); y += L * np.sin(th)
        else: x += (np.sin(th + k * L) - np.sin(th)) / k; y -= (np.cos(th + k * L) - np.cos(th)) / k; th += k * L
        s += L
    pts = np.concatenate(P) / 100; assert np.hypot(x - 140, y - 45 - ini) < 1e-6 and abs(np.cos(th)) < 1e-9, (x, y, th)
    ok = np.ones(len(pts), np.int32); L = s / 100
    # huecos: centro medido en la imagen, 2 cm (el máximo que dice la nota)
    alto = 90 + Z
    for hx, hy in HUECOS_RETO(Z, alto): ok[np.hypot(pts[:, 0] - hx / 100, pts[:, 1] - hy / 100) < .010] = 0
    return pts, ok, L, tr


def HUECOS_RETO(Z, alto):
    c, m = 15 * np.cos(np.pi / 4), (Z - 30) / 2
    return [(195 + 15 * np.cos(.75), alto - 15 + 15 * np.sin(.75)), (120, alto - 34.5), (19, alto), (70 - 1.0, alto - 45 - m - .1), (70, 47.6), (0, 30), (105, 50)]


def preparar(cual):
    """'dificil', 'foto' o un número (semilla al azar) -> puntos, pintado, largo.
    Con "inv:" adelante agrega dos tramos invertidos (línea blanca con bordes negros, valor 2).
    Un número de 1000 en adelante hace que esos tramos empiecen y terminen en recta."""
    if str(cual).startswith("fig:"):
        return preparar_figuras(cual)[:3]
    if str(cual).startswith("inv:"):
        c, _, k = cual[4:].partition(":")               # "inv:300", "inv:foto:7"
        pts, ok, L = preparar(int(c) if c.isdigit() else c)
        k = int(k or (c if c.isdigit() else 1))
        return pts, invertir(pts, ok, L, borde(cual), k, 2 if c.isdigit() else 3, k >= 1000), L
    if cual == "sencilla" or str(cual).startswith("vel:"):          # "vel:12": pista común de velocista, número 12
        pts, L = trazar(SENCILLA)[::2] if cual == "sencilla" else velocista(int(cual[4:])); return pts, np.ones(len(pts), np.int32), L
    if str(cual).startswith("abierta:"):
        pts, L = abierta(int(cual[8:])); return pts, np.ones(len(pts), np.int32), L
    if str(cual).startswith("reto:"):
        return reto(float(cual[5:]))[:3]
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


def preparar_figuras(cual):
    """"fig:foto:7", "fig:inv:foto:1005:7", "fig:300:7": la pista con figuras. Al final va la semilla y, si se quiere,
    una sola clase ("fig:foto:7,rellena", "fig:foto:7,rodeo", "fig:foto:7,rombo").
    Devuelve camino, pintado, largo, figuras y el camino por el otro lado."""
    c, k = str(cual)[4:].rsplit(":", 1); k, _, clase = k.partition(",")
    pts, ok, L = preparar(int(c) if c.isdigit() else c)
    solo = clase in ("contorno", "rellena", "chica")
    rod = [] if solo else rodear(pts, ok, L, [], int(k), 3, None if clase in ("", "rodeo") else clase)
    ok2 = ok.copy(); paso = L / len(pts)
    for f in rod:
        ok2[f["a"] - int(.16 / paso):f["b"] + int(.16 / paso)] = 3
    fig = [] if clase and not solo else figuras(pts, ok2, L, int(k), 4, clase or None, [f["o"] for f in rod])
    A, B, K, L2 = desviar(pts, ok, L, rod)
    for f in fig:                                 # su lugar en el camino nuevo
        f["s"] += sum((np.hypot(*np.diff(h["der"], axis=0).T).sum() - (h["b"] - h["a"]) * paso) for h in rod if h["a"] * paso < f["s"])
    return A, K, L2, fig + rod, B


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
