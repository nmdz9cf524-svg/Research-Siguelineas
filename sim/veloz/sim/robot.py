"""Datos físicos del robot y enlace con el simulador en C.

Las masas y posiciones salen del modelo 3D (chasis contado como macizo).
SUPUESTOS sin medir: fricción de las llantas, par de los motores, fuerza de la turbina y ruido.
"""
import ctypes as C
import hashlib
import shutil
import os
import subprocess
import tempfile
import numpy as np
import pista

# (gramos, x adelante del eje en mm, z en mm): centros aproximados por pieza
PIEZAS = [(104.5, 44.5, 14), (7.5, 129, 5), (3.7, 53, 4), (5.5, 0, 22), (20, 0, 16), (30, -25, 18.5), (1, -25, 17),
          (19, 38, 25), (18.3, 38, 30), (3.1, 126.5, 6), (7, 49, 16), (3, 32.5, 15), (3, 57, 16), (7.9, 0, 25),
          (4, 67, 15.5), (5, 103, 5), (4, -52, 18), (6, -70, 18), (2, -49, 18), (6, 0, 16), (2.8, 38, 18),
          (7, 0, 15), (4.4, 38, 12), (1.2, 126, 10), (1, 103, 11), (1, -50, 18)]
_m = np.array(PIEZAS)
MASA = _m[:, 0].sum() / 1000
COM = float((_m[:, 0] * _m[:, 1]).sum() / _m[:, 0].sum() / 1000)
ALTURA = float((_m[:, 0] * _m[:, 2]).sum() / _m[:, 0].sum() / 1000)
# Inercia: masas puntuales más el chasis como placa de 193 x 100 mm
INERCIA = float((_m[:, 0] * (_m[:, 1] / 1000 - COM) ** 2).sum() / 1000 + 0.1045 * (0.193**2 + 0.1**2) / 12 + 0.02 * 0.026**2)

# SUPUESTOS sin medir: parte de la succión que carga el faldón y roce de la cinta con el piso.
FALDON, MU_FALDON = float(os.environ.get("FALDON", 0.15)), 0.35

CAMPOS = "kp kd filtro v_recta v_curva e_freno t_acel turbina a_lat a_acel a_freno v_max kv adelanto giro ad_giro ke kde kw ce t_k t_h cd v_h kg kq ka t_g wg vg vb v_r d_r g_r e_r rp v_at x_g vb2 vg2 vf".split()


class Param(C.Structure):
    _fields_ = [(c, C.c_float) for c in CAMPOS]


class Robot(C.Structure):
    _fields_ = [(c, C.c_double) for c in "masa inercia com loca sensor mu mu_loca empuje com_turbina altura par ruido desajuste volt radio ancho via encoder faldon mu_faldon".split()]


class Res(C.Structure):
    _fields_ = [(c, C.c_double) for c in "tiempo e_max avance v_max".split()] + [("completo", C.c_int), ("patina", C.c_int), ("levanta", C.c_int), ("amp", C.c_double), ("motivo", C.c_int)]


def nominal(**cambios):
    d = dict(masa=MASA, inercia=INERCIA, com=COM, loca=0.103, sensor=0.1265, mu=0.9, mu_loca=0.05, empuje=2.1,
             com_turbina=0.038, altura=ALTURA, par=0.022, ruido=0.03, desajuste=0.05, volt=6.0, radio=0.016, ancho=0.007, via=0.080, encoder=0, faldon=FALDON, mu_faldon=MU_FALDON)
    d.update(cambios)
    return Robot(**d)


# Los dos chasis, medidos igual en el modelo 3D con relleno real de impresión.
# com y com_turbina: metros adelante del eje motriz (negativo = detrás).
B = dict(masa=0.2478, com=0.0289, altura=0.0168, inercia=799e-6, com_turbina=0.038)
# r20/r40: largo de la llanta en mm. mu: agarre supuesto 1.3. suc: 6 N de succión en vez de 2.16 N.
CUERPOS = {
    "base": dict(masa=0.2478, com=0.0289, altura=0.0168, inercia=799e-6, com_turbina=0.038),
    "r20": dict(masa=0.233, com=0.0225, altura=0.0121, inercia=0.0006, com_turbina=0.038, loca=0.098, sensor=0.116, mu=0.9, radio=0.010, empuje=2.16, ancho=0.02, via=0.097),
    "r40": dict(masa=0.247, com=0.0225, altura=0.0121, inercia=0.00074, com_turbina=0.038, loca=0.098, sensor=0.116, mu=0.9, radio=0.010, empuje=2.16, ancho=0.04, via=0.117),
    "r40mu": dict(masa=0.247, com=0.0225, altura=0.0121, inercia=0.00074, com_turbina=0.038, loca=0.098, sensor=0.116, mu=1.3, radio=0.010, empuje=2.16, ancho=0.04, via=0.117),
    "r40suc": dict(masa=0.247, com=0.0225, altura=0.0121, inercia=0.00074, com_turbina=0.038, loca=0.098, sensor=0.116, mu=0.9, radio=0.010, empuje=6, ancho=0.04, via=0.117),
    # e: una fila de 8 sensores, Black Pill, motores sin encoder y placa de 1.2 mm.
    # Primer número: largo de la llanta en mm. Segundo: mm del eje a los sensores.
    "e40_85": dict(masa=0.221, com=0.0175, altura=0.0118, inercia=0.000525, com_turbina=0.038, loca=0.067, sensor=0.085, mu=0.9, radio=0.010, empuje=2.16, ancho=0.04, via=0.117),
    "e40_100": dict(masa=0.221, com=0.0182, altura=0.0118, inercia=0.000559, com_turbina=0.038, loca=0.082, sensor=0.1, mu=0.9, radio=0.010, empuje=2.16, ancho=0.04, via=0.117),
    "e40_116": dict(masa=0.221, com=0.0190, altura=0.0118, inercia=0.000600, com_turbina=0.038, loca=0.098, sensor=0.116, mu=0.9, radio=0.010, empuje=2.16, ancho=0.04, via=0.117),
    "e40_130": dict(masa=0.221, com=0.0197, altura=0.0118, inercia=0.000641, com_turbina=0.038, loca=0.112, sensor=0.13, mu=0.9, radio=0.010, empuje=2.16, ancho=0.04, via=0.117),
    "e20_85": dict(masa=0.207, com=0.0175, altura=0.0118, inercia=0.000455, com_turbina=0.038, loca=0.067, sensor=0.085, mu=0.9, radio=0.010, empuje=2.16, ancho=0.02, via=0.097),
    "e20_100": dict(masa=0.207, com=0.0182, altura=0.0118, inercia=0.000489, com_turbina=0.038, loca=0.082, sensor=0.1, mu=0.9, radio=0.010, empuje=2.16, ancho=0.02, via=0.097),
    "e20_116": dict(masa=0.207, com=0.0190, altura=0.0118, inercia=0.000530, com_turbina=0.038, loca=0.098, sensor=0.116, mu=0.9, radio=0.010, empuje=2.16, ancho=0.02, via=0.097),
    "e20_130": dict(masa=0.207, com=0.0197, altura=0.0118, inercia=0.000571, com_turbina=0.038, loca=0.112, sensor=0.13, mu=0.9, radio=0.010, empuje=2.16, ancho=0.02, via=0.097),
    "e40_150": dict(masa=0.221, com=0.0207, altura=0.0118, inercia=0.000709, com_turbina=0.038, loca=0.132, sensor=0.15, mu=0.9, radio=0.010, empuje=2.16, ancho=0.04, via=0.117),
    "e40_170": dict(masa=0.221, com=0.0217, altura=0.0118, inercia=0.000785, com_turbina=0.038, loca=0.14, sensor=0.17, mu=0.9, radio=0.010, empuje=2.16, ancho=0.04, via=0.117),
    "e40_190": dict(masa=0.221, com=0.0227, altura=0.0118, inercia=0.000872, com_turbina=0.038, loca=0.14, sensor=0.19, mu=0.9, radio=0.010, empuje=2.16, ancho=0.04, via=0.117),
    "e20_150": dict(masa=0.207, com=0.0207, altura=0.0118, inercia=0.000639, com_turbina=0.038, loca=0.132, sensor=0.15, mu=0.9, radio=0.010, empuje=2.16, ancho=0.02, via=0.097),
    "e20_170": dict(masa=0.207, com=0.0217, altura=0.0118, inercia=0.000715, com_turbina=0.038, loca=0.14, sensor=0.17, mu=0.9, radio=0.010, empuje=2.16, ancho=0.02, via=0.097),
    "e20_190": dict(masa=0.207, com=0.0227, altura=0.0118, inercia=0.000802, com_turbina=0.038, loca=0.14, sensor=0.19, mu=0.9, radio=0.010, empuje=2.16, ancho=0.02, via=0.097),
    "e40_140": dict(masa=0.221, com=0.0202, altura=0.0118, inercia=0.000674, com_turbina=0.038, loca=0.122, sensor=0.14, mu=0.9, radio=0.010, empuje=2.16, ancho=0.04, via=0.117),
    # Medidas reales del modelo 3D con la PCB como chasis (229 g con cables), sensores a 140 mm
    "veloz": dict(masa=0.229, com=0.0214, altura=0.0123, inercia=0.00073, com_turbina=0.038, loca=0.122, sensor=0.14, mu=0.9, radio=0.010, empuje=2.16, ancho=0.04, via=0.117),
    # Robot B: 500 g de succión (4.9 N). Masa e inercia estimadas a partir de "veloz"; falta su modelo 3D.
    # b_n20: mismos motores N20. b_sb: Silverback 5:1 con una sola LiPo 3S de 41 g. b_sb2b: Silverback con 3S para
    # motores y 2S para la turbina. b_sb74: Silverback solo con la 2S.
    "b_n20": dict(masa=0.229, com=0.0214, altura=0.0123, inercia=0.00073, empuje=4.9, via=0.117, com_turbina=0.038, loca=0.122, sensor=0.14, mu=0.9, radio=0.010, ancho=0.04),
    "b_sb": dict(masa=0.280, com=0.0175, altura=0.0125, inercia=0.00088, empuje=4.9, via=0.135, com_turbina=0.038, loca=0.122, sensor=0.14, mu=0.9, radio=0.010, ancho=0.04),
    # Versiones ligeras, medidas en su modelo 3D con 5 g de cables: placa delgada, tornillos de aluminio, batería de 300 mAh
    "h": dict(masa=0.1960, com=0.0251, altura=0.0114, inercia=0.00067, com_turbina=0.038, loca=0.122, sensor=0.152, mu=0.9, radio=0.010, empuje=2.16, ancho=0.04, via=0.117),
    # B1: Silverback 5:1. B2: Pololu 10:1 de 6 V. Medidas del modelo 3D sin alarma, con 8 g supuestos de cables, soldadura y cinta.
    "b1": dict(masa=0.2675, com=0.0175, altura=0.0146, inercia=0.00090, com_turbina=0.038, loca=0.165, sensor=0.152, mu=0.9, mu_loca=0.05, radio=0.010, empuje=4.9, ancho=0.04, via=0.135),
    "b2": dict(masa=0.2289, com=0.0204, altura=0.0155, inercia=0.00082, com_turbina=0.038, loca=0.165, sensor=0.152, mu=0.9, mu_loca=0.05, radio=0.010, empuje=4.9, ancho=0.04, via=0.117),
    # B2-14K: turbina de 14000 KV (215 a 220 g a 7.4 V) con batería 2S. El programa la deja en 7.0 V como máximo: 220 g x (7.0/7.4)^2
    "b2_14k": dict(masa=0.2060, com=0.0259, altura=0.0141, inercia=0.00072, com_turbina=0.038, loca=0.165, sensor=0.152, mu=0.9, mu_loca=0.05, radio=0.010, empuje=1.93, ancho=0.04, via=0.117),
    "b2_e": dict(masa=0.2220, com=0.0244, altura=0.0144, inercia=0.00077, com_turbina=0.038, loca=0.165, sensor=0.152, mu=0.9, mu_loca=0.05, radio=0.010, empuje=1.93, ancho=0.04, via=0.117),
    "siguetetas": dict(masa=0.2581, com=0.0211, altura=0.0137, inercia=0.00112, com_turbina=0.038, loca=0.165, sensor=0.152, mu=0.9, mu_loca=0.05, radio=0.010, empuje=2.157, ancho=0.04, via=0.185),
    # Ultraligero con motores Pololu 10:1 HPCB de 6 V. Medidas de hardware/modelo_3d_siguetetas_ul, con 8 g supuestos de cables.
    "siguetetas_ul": dict(masa=0.1671, com=0.0319, altura=0.0136, inercia=0.0007516, com_turbina=0.036, loca=0.1852, sensor=0.18, mu=0.9, mu_loca=0.15, radio=0.010, empuje=1.766, ancho=0.04, via=0.185),
    # Componentes originales sobre la PCB-chasis y ruedas hechas en casa. Medidas de hardware/modelo_3d_siguetetas_v3, con 8 g supuestos de cables.
    "siguetetas_v3": dict(masa=0.2030, com=0.0268, altura=0.0130, inercia=0.0007655, com_turbina=0.0335, loca=0.138, sensor=0.18, mu=0.9, mu_loca=0.05, radio=0.010, empuje=1.766, ancho=0.04, via=0.190),
    # v5: la turbina sobre el eje de las ruedas y la batería atrás. Mismas piezas que v3 y v4.
    "siguetetas_v5": dict(masa=0.2062, com=0.0158, altura=0.0129, inercia=0.0008493, com_turbina=0.0, loca=0.138, sensor=0.18, mu=0.9, mu_loca=0.05, radio=0.010, empuje=1.766, ancho=0.04, via=0.190),
    "d": dict(masa=0.2410, com=0.0204, altura=0.0115, inercia=0.00074, com_turbina=0.038, loca=0.122, sensor=0.152, mu=0.9, radio=0.010, empuje=2.16, ancho=0.04, via=0.135),
    "a": dict(masa=0.2350, com=0.0209, altura=0.0115, inercia=0.00073, com_turbina=0.038, loca=0.122, sensor=0.152, mu=0.9, radio=0.010, empuje=2.16, ancho=0.04, via=0.135),
    "c": dict(masa=0.2120, com=0.0238, altura=0.0115, inercia=0.00076, com_turbina=0.038, loca=0.122, sensor=0.152, mu=0.9, radio=0.010, empuje=4.9, ancho=0.04, via=0.117),
    "b_sb2b": dict(masa=0.309, com=0.0160, altura=0.0125, inercia=0.00094, empuje=4.9, via=0.135, com_turbina=0.038, loca=0.122, sensor=0.14, mu=0.9, radio=0.010, ancho=0.04),
    "b_sb74": dict(masa=0.268, com=0.0185, altura=0.0125, inercia=0.00085, empuje=4.9, via=0.135, com_turbina=0.038, loca=0.122, sensor=0.14, mu=0.9, radio=0.010, ancho=0.04),
}
PAR_ENCODER = 0.0167  # N·m: el HPCB con eje extendido se anuncia con 0.17 kg·cm


def variado(semilla, par=0.022, cuerpo=None):
    """Un robot un poco distinto cada vez: agarre, par, peso y turbina no serán exactos."""
    g = np.random.default_rng(semilla)
    d = dict(CUERPOS[cuerpo]) if cuerpo else dict(masa=MASA)
    mu, k, m, f = g.uniform(0.9, 1.1), g.uniform(0.9, 1.1), g.uniform(0.95, 1.05), g.uniform(0.9, 1.0)
    d.setdefault('volt', float(os.environ.get('VOLT', 6)))
    if 'LLENA' in os.environ:   # sin medir la batería: su voltaje ya con carga cambia la succión y los motores
        v = float(os.environ['LLENA']) * g.uniform(0.86, 0.96); d['volt'] = v; f *= (v / float(os.environ['LLENA'])) ** 2
    if os.environ.get('FIJO'): d['volt'] = float(os.environ['FIJO'])     # boost: los motores no sienten la batería
    d.update(mu=d.get("mu", 0.9) * mu, par=par * k, masa=d["masa"] * m, empuje=d.get("empuje", 2.1) * f)
    return nominal(**d)


def duro(semilla, par=0.022, cuerpo=None):
    """Mal día: llanta sucia, batería baja, turbina floja, más ruido y motores disparejos."""
    g = np.random.default_rng(semilla)
    r = variado(semilla, par, cuerpo)
    r.mu *= g.uniform(0.75, 1.0)
    r.empuje *= g.uniform(0.6, 1.0)
    b = g.uniform(0.92, 1.0) if "LLENA" in os.environ else g.uniform(0.85, 1.0)
    if not os.environ.get('FIJO'): r.volt *= b
    if "LLENA" in os.environ: r.empuje *= b * b
    r.ruido, r.desajuste = g.uniform(0.03, 0.08), g.uniform(0.05, 0.10)
    return r


def cargar(cual="dificil"):
    aqui = os.path.dirname(os.path.abspath(__file__))
    # Se compila una sola vez por cada juego de opciones; cada pista usa su propia copia
    fuentes = [f"{aqui}/sim.c", f"{aqui}/../firmware/core/siguelineas.c", f"{aqui}/../firmware/core/siguelineas.h"]
    orden = ["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", *os.environ.get("DEFS", "").split(), *fuentes[:2], "-lm"]
    clave = hashlib.sha1(repr(orden).encode() + b"".join(open(q, "rb").read() for q in fuentes)).hexdigest()
    hecha = os.path.join(tempfile.gettempdir(), f"libsim_{clave}.so")
    if not os.path.exists(hecha):
        tmp = f"{hecha}.{os.getpid()}"; subprocess.run([*orden, "-o", tmp], check=True); os.replace(tmp, hecha)
    fd, so = tempfile.mkstemp(suffix=".so"); os.close(fd); shutil.copy(hecha, so)
    lib = C.CDLL(so); os.unlink(so)
    dp = C.POINTER(C.c_double)
    lib.sim_pista.argtypes = [dp, dp, C.POINTER(C.c_int), C.c_int, C.c_double]
    lib.sim_correr.argtypes = [C.POINTER(Param), C.POINTER(Param), C.c_int, C.POINTER(Robot), C.c_ulonglong, dp, C.c_int, C.POINTER(C.c_int)]
    lib.sim_correr.restype = Res
    pts, pinta, largo = pista.preparar(cual)
    lib.sim_borde.argtypes = [C.c_double]; lib.sim_borde(pista.borde(cual))
    x, y = pts[:, 0].copy(), pts[:, 1].copy()
    pts, pinta = np.ascontiguousarray(pts), np.ascontiguousarray(pinta)
    lib.sim_pista(x.ctypes.data_as(dp), y.ctypes.data_as(dp), pinta.ctypes.data_as(C.POINTER(C.c_int)), len(x), largo)
    if str(cual).startswith("fig:"):
        otro = pista.preparar_figuras(cual)[4]; ox, oy = otro[:, 0].copy(), otro[:, 1].copy()
        lib.sim_camino_b.argtypes = [dp, dp]; lib.sim_camino_b(ox.ctypes.data_as(dp), oy.ctypes.data_as(dp))
        z = (C.c_double * 4)(); lib.sim_medidas(z); nx, ny = int(z[2]), int(z[3])
        neg = np.zeros((ny, nx), np.float32)
        for f in pista.preparar_figuras(cual)[3]:
            if "v" not in f:
                continue                            # las que se rodean ya van dibujadas en el camino
            a, b = f["v"].min(0) - .02, f["v"].max(0) + .02
            i0, i1 = [int(np.clip((q - z[0]) * 1000, 0, nx)) for q in (a[0], b[0])]
            j0, j1 = [int(np.clip((q - z[1]) * 1000, 0, ny)) for q in (a[1], b[1])]
            Y, X = np.mgrid[j0:j1, i0:i1]
            d = pista.distancia(np.c_[X.ravel() * .001 + z[0], Y.ravel() * .001 + z[1]], f["v"])
            d = (np.abs(d) - f["grosor"] / 2) if f["hueca"] else d - f["grosor"] / 2   # la orilla de afuera coincide con la de la línea
            neg[j0:j1, i0:i1] = np.maximum(neg[j0:j1, i0:i1], np.clip(.5 - d / .006, 0, 1).reshape(X.shape))
        lib.sim_figuras.argtypes = [C.POINTER(C.c_float)]; lib.sim_figuras(neg.ctypes.data_as(C.POINTER(C.c_float)))
    lib.sim_listo()
    return lib, largo


def correr(lib, p, modo=0, lento=None, robot=None, semilla=1, traza=False):
    p = Param(**p)
    q = Param(**lento) if lento else p
    r = robot or nominal()
    if not traza:
        return lib.sim_correr(p, q, modo, r, semilla, None, 0, None)
    buf = np.zeros((6000, 6))
    n = C.c_int(0)
    res = lib.sim_correr(p, q, modo, r, semilla, buf.ctypes.data_as(C.POINTER(C.c_double)), 6000, C.byref(n))
    return res, buf[:n.value]
