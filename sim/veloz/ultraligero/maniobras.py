"""maniobras.py diseno... : aceleración, tope, frenado, curvas, giro y pérdida de agarre. Mismas ecuaciones de llanta, motor, batería y succión que sim.c,
sin línea ni sensores: un control ideal pide velocidad y giro. Mide lo que el cuerpo PUEDE dar, no lo que el programa logra."""
import json, math, os, sys
from modelo import MOTORES, V_CENTRAL, R_BAT, EMPUJE84, G
AQ = os.path.dirname(os.path.abspath(__file__)); th = math.tanh; DT = 2e-4
class Coche:
    def __init__(s, d, mu=.9):
        s.d, s.m, s.mu = d, MOTORES[d['motor']] | ({'J': d['J']} if 'J' in d else {}), mu; s.F0 = EMPUJE84 * (V_CENTRAL / 8.4)**2; s.u = s.v = s.w = s.ol = s.or_ = s.ax = s.ib = 0.; s.x = s.y = s.th = 0.; s.a_lat = 0
    def paso(s, vl, vr):
        d, m = s.d, s.m; M, com, L, R = d['masa'], d['com'], d['loca'], .01; NF = .15 * s.F0; F = s.F0 - NF; u, v, w = s.u, s.v, s.w
        nc = max(0, M * G * com / L + F * d['com_turbina'] / L - M * s.ax * d['altura'] / L); n = .5 * (M * G + F - nc); dn = M * u * w * d['altura'] / d['via']; nl, nr = max(0, n - dn), max(0, n + dn)
        VB = V_CENTRAL - R_BAT * s.ib; f = lambda q, o: max(-(VB if q * o > 0 else .95 * VB), min(VB if q * o > 0 else .95 * VB, q)); vl, vr = f(vl, s.ol), f(vr, s.or_)
        il, ir = m['i6'] * (vl / 6 - s.ol / m['w6']), m['i6'] * (vr / 6 - s.or_ / m['w6']); s.ib = max(0, (il * vl + ir * vr) / V_CENTRAL)
        tl, tr = m['par'] * il / m['i6'] - m['roce'] * th(s.ol / 2), m['par'] * ir / m['i6'] - m['roce'] * th(s.or_ / 2)
        lat = v - w * com; V0 = .03 + .05 * abs(u); XL = XR = YT = MZ = 0
        for k in (-1, 0, 1):
            o = k * d['ancho'] / 3; yl, yr = d['via'] / 2 + o, -d['via'] / 2 + o; s1, s2 = u - w * yl - s.ol * R, u - w * yr - s.or_ * R; h1, h2 = math.hypot(s1, lat), math.hypot(s2, lat)
            f1, f2 = -s.mu * nl / 3 * th(h1 / V0) / (h1 + 1e-9), -s.mu * nr / 3 * th(h2 / V0) / (h2 + 1e-9); XL += f1 * s1; XR += f2 * s2; YT += (f1 + f2) * lat; MZ -= f1 * s1 * yl + f2 * s2 * yr
        b = L - com; lc = v + w * b; hc = math.hypot(u, lc); fc = -d['mu_loca'] * nc * th(hc / V0) / (hc + 1e-9); X, Y, Mz = XL + XR + fc * u, YT + fc * lc, MZ - YT * com + fc * lc * b
        bf = d['com_turbina'] - com; lf = v + w * bf; hf = math.hypot(u, lf); fr = -.35 * NF * th(hf / .05) / (hf + 1e-9); X += fr * u; Y += fr * lf; Mz += fr * lf * bf - .35 * NF * .035 * th(w * .035 / .05)
        s.ol += DT * (tl - XL * R) / m['J']; s.or_ += DT * (tr - XR * R) / m['J']; s.ax += DT / .005 * (X / M - s.ax); s.a_lat = Y / M
        s.u += DT * (X / M + v * w); s.v += DT * (Y / M - u * w); s.w += DT * Mz / d['inercia']
        s.x += DT * (u * math.cos(s.th) - v * math.sin(s.th)); s.y += DT * (u * math.sin(s.th) + v * math.cos(s.th)); s.th += DT * w
    def manda(s, um, wm, k=60., kw=40.):
        """voltaje de crucero más corrección; 6/(w6 R) V por m/s"""
        kv = 6 / (s.m['w6'] * .01); base = kv * um + k * (um - s.u); gi = kv * s.d['via'] / 2 * wm + kw * (wm - s.w); return base - gi, base + gi
def acelera(d):
    c = Coche(d); r = {}; t = 0; x0 = None
    while t < 4:
        c.paso(99, 99); t += DT
        for q in (1., 1.5, 2.):
            if c.u >= q and q not in r: r[q] = (t, c.x)
        if x0 is None and c.x >= 1: x0 = t
    return dict(t_1=r.get(1., (None,))[0], t_2=r.get(2., (None,))[0], x_2=r.get(2., (0, None))[1], t_1m=x0, tope=c.u)
def frena(d, v0):
    c = Coche(d); c.u = v0; c.ol = c.or_ = v0 / .01; t = 0
    while c.u > .02 and t < 2: c.paso(-99 if c.ol > 0 else 0, -99 if c.or_ > 0 else 0); t += DT
    return c.x, t
def curva(d, R):
    """sube la velocidad poco a poco en un círculo; se acaba cuando ya no logra el giro pedido (5 %) o la cola derrapa más de 0.15 m/s"""
    c = Coche(d); u = .5; t = 0; ok = 0; s_ = []
    while u < 4 and t < 12:
        u += DT * .35; c.paso(*c.manda(u, u / R)); t += DT
        if t > .8:
            if abs(c.u / max(c.w, 1e-3) - R) < .05 * R and abs(c.v - c.w * d['com']) < .15 and c.u > .95 * u: ok = max(ok, c.u)
            elif c.u < .9 * u or c.u / max(c.w, 1e-3) > 1.15 * R: break
    return ok
def giro(d, v=1.):
    """de recto a 8 rad/s a 1 m/s: tiempo al 90 %"""
    c = Coche(d)
    for _ in range(3000): c.paso(*c.manda(v, 0))
    t = 0
    while c.w < 7.2 and t < .5: c.paso(*c.manda(v, 8., kw=99)); t += DT
    return t * 1000
def resbala(d, R=.2, v=1.05):
    """curva de 20 cm a 1.05 m/s, igual para todos; el agarre baja a la mitad durante 0.15 s: cuánto se abre, y si se recupera"""
    c = Coche(d)
    for _ in range(5000): c.paso(*c.manda(v, v / R))
    cx, cy = c.x - R * math.sin(c.th), c.y + R * math.cos(c.th); r0 = math.hypot(c.x - cx, c.y - cy); mx = 0
    for i in range(2500):
        c.mu = .45 if i < 750 else .9; e = math.hypot(c.x - cx, c.y - cy) - r0; mx = max(mx, abs(e)); c.paso(*c.manda(v, v / R + 60 * e))
    return v, mx * 1000, abs(e) * 1000
if __name__ == '__main__':
    T = {}
    for n in sys.argv[1:]:
        d = json.load(open(f'{AQ}/disenos/{n}.json')); a = acelera(d); f = {v: frena(d, v) for v in (1.5, 2.)}; cu = {R: curva(d, R) for R in (.15, .2, .4)}; rs = resbala(d)
        T[n] = dict(**a, **{f'freno_{k}_m': v[0] for k, v in f.items()}, **{f'curva_{int(R * 100)}cm': v for R, v in cu.items()}, giro_ms=giro(d), resbala_v=rs[0], resbala_mm=rs[1], resbala_final_mm=rs[2]); T[n] = {k: round(v, 3) if v is not None else None for k, v in T[n].items()}; print(n, T[n], flush=True)
    json.dump(T, open(f"{AQ}/resultados/{os.environ.get('SALIDA', 'maniobras')}.json", 'w'), indent=1)
