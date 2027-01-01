"""Siguetetas UL: robot completo en CadQuery, paramétrico. Fuente única de geometría, masa, centro de masa e inercia.

Ejes en mm: x adelante del eje de las ruedas, y a la izquierda, z arriba desde el piso.
Uso: python siguetetas_ul.py [hpcb|profast] carpeta_de_salida
Cada pieza se declara con add(nombre, sólido, grupo, material, masa_g=None). Si no hay masa de ficha, sale de volumen x densidad.
"""
import json, math, os, sys
import cadquery as cq

DENS = dict(ABS=1.05, PETG=1.27, FR4=1.85, carbono=1.60, nylon=1.01, aluminio=2.81, PTFE=2.2, cinta=1.0, velcro=.9)

CONFIG = {
    # motor: cuerpo (x, z), largo del cuerpo, chaflán, masa, largo del eje
    'hpcb': dict(mx=12., mz=10., ml=25., mc=0., mg=9.5, eje=9., via=185., ty=28.5),
    'profast': dict(mx=15., mz=15., ml=40.4, mc=2.5, mg=28., eje=8.26, via=190., ty=28.5),
}

def B(x0, x1, y0, y1, z0, z1): return cq.Workplane('XY').box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))
def CZ(x, y, z0, z1, d): return cq.Workplane('XY').center(x, y).circle(d / 2).extrude(z1 - z0).translate((0, 0, z0))
def CY(x, z, y0, y1, d): return cq.Workplane('XZ', origin=(0, y0, 0)).center(x, z).circle(d / 2).extrude(-(y1 - y0))
def CX(y, z, x0, x1, d): return cq.Workplane('YZ', origin=(x0, 0, 0)).center(y, z).circle(d / 2).extrude(x1 - x0)
def REV(pts, x=0, y=0): return cq.Workplane('XZ').polyline(pts).close().revolve(360, (0, 0, 0), (0, 1, 0)).translate((x, y, 0))
def espejo(s): return s.mirror('XZ')

class Robot:
    def __init__(s, cual='hpcb', **k):
        s.cual = cual; s.p = dict(
            sensor=180.,        # del eje a los sensores
            ft=33.5,            # centro de la turbina, adelante del eje
            pcb=.6, zp=6.,      # espesor de la placa y altura de su cara de abajo
            t=1.,               # pared de la viga
            llanta=40.,         # largo de la llanta
            barra=1.2,          # ancho de las barras de la rejilla
            cuello=11.,         # cuánto abraza la viga al tubo por delante del motor
            sube=7.,            # de la placa al labio de la turbina
            jaula_h=59.4)       # altura de la rejilla de arriba
        s.p.update(CONFIG[cual]); s.p.update(json.loads(os.environ.get('PARAM', '{}'))); s.p.update(k); s.P = {}; s.construir()

    def add(s, n, sol, grupo, mat, g=None, color=(.6, .6, .6)):
        v = sol.val() if isinstance(sol, cq.Workplane) else sol
        if isinstance(sol, cq.Workplane) and len(sol.vals()) > 1: v = cq.Compound.makeCompound(sol.vals())
        s.P[n] = dict(s=v, grupo=grupo, mat=mat, g=g if g is not None else v.Volume() / 1000 * DENS[mat], medida=g is not None, color=color)

    def construir(s):
        p = s.p; NAR, BLA, GRI, VER, NEG = (.96, .42, .15), (.93, .91, .85), (.75, .78, .8), (.1, .35, .25), (.15, .16, .18)
        b2 = p['via'] / 2; W = p['llanta']; yf = b2 - W / 2 - 2.5    # cara del motor
        zt = p['zp'] + p['pcb']; mx, mz, ml = p['mx'] / 2, p['mz'] / 2, p['ml']; ty, tz = p['ty'], zt + 2.1; ft = p['ft']; t = p['t']
        s.yf, s.zt, s.tz = yf, zt, tz; s.boca = mx + .15 + t + p['cuello']
        # ---- ruedas y motores
        for l, f in (('izq', lambda q: q), ('der', espejo)):
            c = cq.Workplane('XZ', origin=(0, yf, 0)).center(0, 10).rect(2 * mx, 2 * mz)
            m = c.extrude(ml)
            if p['mc']: m = m.edges('|Y').chamfer(p['mc'])
            m = m.union(CY(0, 10, yf, yf + p['eje'], 3)); s.add('motor_' + l, f(m), 'motores', '-', p['mg'], GRI)
            y0 = yf + 1.5
            rin = CY(0, 10, y0, y0 + W + 2, 14).cut(CY(0, 10, y0 + 2, y0 + W + 2, 11)).union(CY(0, 10, y0, y0 + 9, 7)).cut(CY(0, 10, y0, y0 + 9.5, 3.02))
            s.add('rin_' + l, f(rin), 'ruedas', '-', 7.0 * (W + 2) / 42, GRI)
            s.add('llanta_' + l, f(CY(0, 10, y0 + 1, y0 + 1 + W, 20).cut(CY(0, 10, y0 + 1, y0 + 1 + W, 14))), 'ruedas', '-', 7.4 * W / 40, NEG)
        # ---- batería al centro, sobre el eje, entre los motores
        bz = 6.0; s.add('bateria', B(-10.3, 10.3, -22.4, 17.3, bz, bz + 13.5).edges('|Z').fillet(1.5), 'batería', '-', 21., (.18, .39, .79))
        # ---- viga: caja de la batería + fundas de los motores, una sola pieza
        xi, yi = 10.65, 22.6; zc = 15.5
        caja = B(-xi - t - .4, xi + t, -yi - t, yi + t, bz - .8, zc).cut(B(-xi, xi, -yi, yi, bz, 40))
        caja = caja.cut(B(5.5, xi, -yi, yi, 0, bz + .1))                                     # el faldón sube por aquí
        for y in (-13.5, 0, 13.5): caja = caja.cut(B(-5.9, 7, y - 4.75, y + 4.75, 0, bz + .1).edges('|Z').fillet(1.4))   # piso aligerado
        caja = caja.cut(B(-4.5, 4.5, yi - 1, yi + 3, 10.5, 30)).cut(B(-4.5, 4.5, -yi - 3, -yi + 1, 10.5, 30))   # salen cables: potencia y balanceo
        gx, gz = mx + .15, mz + .15; zb, za = 10 - gz - t, 10 + gz + t; zb = max(zb, 1.6)
        y_in = yi + t - .01; fu = B(-gx - t, gx + t, y_in, yf - 1, zb, za)
        if p['mc']: fu = fu.edges('|Y').chamfer(p['mc'] * .9)
        hueco = B(-gx, gx, y_in, yf + 1, 10 - gz, 10 + gz)
        if p['mc']: hueco = hueco.edges('|Y').chamfer(p['mc'] * .85)
        tope = yf - ml - .2
        hueco = hueco.cut(B(-gx, -gx + 1.2, tope - 1.2, tope, 0, 30)).cut(B(gx - 1.2, gx, tope - 1.2, tope, 0, 30))   # topes: el motor no se mete
        # funda del tubo de carbono: atraviesa la viga de lado a lado
        tubo = CX(ty, tz, -gx - t, gx + t + 5, 6.2).intersect(B(-40, 40, 0, 60, zt + .05, 30)) if zt + .05 < tz - 2 else None
        cana = CX(ty, tz, -gx - t, s.boca, 7.4).union(CX(ty, tz, -3, s.boca, 8.4)).union(B(-gx - t, gx + t, y_in, ty, tz - 2.8, tz + 2.8))
        # esquina entre caja y funda
        za_ = za
        cart = cq.Workplane('XY').polyline([(gx, y_in), (xi + t, y_in), (xi + t, y_in - .5), (xi + t, y_in + .2), (gx + t, y_in + 5.5), (gx, y_in + 5.5)]).close().extrude(min(za, zc) - (bz - .8)).translate((0, 0, bz - .8))
        cart = cart.union(cart.mirror('YZ'))
        # escuadra por encima de la placa: lleva el momento del tubo a la pared de enfrente de la caja
        cart = cart.union(cq.Workplane('XY').polyline([(xi + t - .1, 11), (xi + t - .1, ty), (s.boca, ty), (s.boca, ty - 3.2)]).close().extrude(tz + 3 - zt - .1).translate((0, 0, zt + .1)))
        # aligerado: ventanas en las caras de arriba y abajo de la funda, donde casi no trabaja
        fu = fu.cut(hueco)
        n = max(1, int((yf - 1 - (ty + 5)) // 9)); paso = (yf - 4 - (ty + 4.5)) / n; tor = yf - 5.
        vent = None
        for i in range(n):
            yc = ty + 4.5 + paso * (i + .5); v = B(-gx + 2, gx - 2, yc - paso / 2 + 1, yc + paso / 2 - 1, 0, 9).edges('|Z').fillet(2.4)
            vent = v if vent is None else vent.union(v)
            if yc + paso / 2 < tor - 2.5: vent = vent.union(B(-gx + 2, gx - 2, yc - paso / 2 + 1, yc + paso / 2 - 1, 11, 30).edges('|Z').fillet(2.4))
        fu = fu.cut(vent)
        # M2 que aprieta la caja de engranes, y oreja que sujeta la placa
        fu = fu.union(CZ(0, tor, za - .6, za + 2.2, 5)).cut(CZ(0, tor, 10 + gz - .5, 40, 1.7))
        ox, oy = gx + t + 6.3, ty + 6.8
        oreja = B(gx + .2, ox, oy - 2.9, oy + 2.9, zt, zt + 1.8).union(CZ(ox, oy, zt, zt + 1.8, 5.8)).cut(CZ(ox, oy, 0, 30, 2.2))
        lado = fu.union(cana).union(cart).union(oreja).cut(CX(ty, tz, -40, 40, 4.1))
        if p['mc']: lado = lado.cut(hueco.intersect(B(-40, 40, tope, 200, 0, 40)))
        else: lado = lado.cut(B(-gx, gx, tope, yf + 1, 10 - gz, 10 + gz))
        viga = caja.union(lado).union(espejo(lado))
        # cables de los motores: suben por el hueco entre la caja y el motor
        hc = B(-3, 3, y_in + 1.0, min(ty - 1.2, y_in + 5), 10 + gz - .5, 40) if p['mc'] == 0 else B(-3, 3, tope - 1.2, tope + 1.5, 15, 40)
        viga = viga.cut(hc).cut(espejo(hc))
        # asas para la cinta que sujeta la batería, en la pared de atrás y la de enfrente
        for sx in (-1, 1): viga = viga.cut(B(min(sx * (xi - 1), sx * (xi + t + 1)), max(sx * (xi - 1), sx * (xi + t + 1)), -4.2, 4.2, 12.6, 13.8))
        s.viga_info = dict(tor=tor, za=za, ox=ox, oy=oy)
        s.add('viga', viga, 'chasis impreso', 'PETG', None, NAR)
        s.add('cinta_bateria', B(-xi - t - 1., xi + t + .6, -4, 4, 19.5, 20.1).union(B(-xi - t - 1., -xi - t - .4, -4, 4, 12.7, 20.1)).union(B(xi + t, xi + t + .6, -4, 4, 12.7, 20.1)), 'fijación', 'velcro', None, NEG)
        # ---- PCB
        x0 = xi + t + .2; xl = 67.5; yw = 46.6; xn = 92.; yn = 31.5
        pts = [(x0, -yw), (xl, -yw), (xl + 5, -yn), (xn, -yn), (xn, yn), (xl + 5, yn), (xl, yw), (x0, yw)]
        placa = cq.Workplane('XY').polyline(pts).close().extrude(p['pcb']).translate((0, 0, p['zp'])).edges('|Z').fillet(1.5)
        placa = placa.cut(CZ(ft, 0, 0, 20, 36.4))
        cu = [(ft + 15.9 * a, 15.9 * c) for a in (-1, 1) for c in (-1, 1)]; s.cu = cu
        ventanas = [(20.5, 46, 33.2, 41.5), (51, 65, 33.5, 40.5), (22, 33, -43.5, -33.5), (38, 49, -43.5, -33.5), (54, 65, -42, -33.5), (80, 89, 1, 22.5), (80, 89, -22.5, -5), (60, 71, -23, -3), (60, 71, 3, 23)]
        for a, c, d, e in ventanas: placa = placa.cut(B(a, c, d, e, 0, 20).edges('|Z').fillet(1.5))
        for q in (1, -1):
            placa = placa.cut(B(0, s.boca + .3, q * ty - 3.9, q * ty + 3.9, 0, 20))      # muesca para el cuello de la viga
            placa = placa.cut(CZ(ox, q * oy, 0, 20, 2.2))
            for x in (57.5, 87): placa = placa.cut(B(x - 1.5, x + 1.5, q * ty - 3.3, q * ty - 2.2, 0, 20)).cut(B(x - 1.5, x + 1.5, q * ty + 2.2, q * ty + 3.3, 0, 20))
        s.add('pcb', placa, 'placa', 'FR4', None, VER)
        # ---- tubos y nariz
        xs = p['sensor']; xt = xs - 1.; zs = tz - 2.1 - 1.7      # cara de abajo de la regleta
        s.zs = zs
        for l, q in (('izq', 1), ('der', -1)): s.add('tubo_' + l, CX(q * ty, tz, -gx - t, xt, 4).cut(CX(q * ty, tz, -gx - t, xt, 3)), 'tubos de carbono', 'carbono', None, NEG)
        ojo = json.loads(REGLETA); tab = [(u[0], u[1]) for u in ojo]
        reg = cq.Workplane('XY').polyline([(xs - v, u) for u, v in tab]).close().extrude(1.6).translate((0, 0, zs))
        for u in (9.95, -9.95): reg = reg.cut(CZ(xs - 9.3, u, 0, 20, 2.8))
        sx = [0, 9.05, 18.1, 27.15, 36.2, 45.25, 54.3, 63.35]; sy = [0, 0, 0, 0, 5.15, 10.3, 15.45, 20.6]
        for a, c in zip(sx, sy):
            for q in ((1, -1) if a else (1,)): reg = reg.union(B(xs - c - 1.8, xs - c + 1.8, q * a - 1.45, q * a + 1.45, zs - 1.4, zs + .2))
        reg = reg.union(B(xs - 29.9, xs - 26.3, -1.45, 1.45, zs - 1.4, zs + .2)).union(B(xs - 14.8, xs - 8.8, -4, 4, zs - 1.8, zs + .2)).union(B(xs - 30.6, xs - 25.6, -2.5, 2.5, zs + 1.4, zs + 4.6))
        reg = reg.union(B(xs - 19, xs - 18.3, -9.2, 9.2, zs + 1.4, zs + 6.6))
        s.add('regleta', reg, 'regleta', '-', 8., (.94, .94, .95))
        # puente: une los dos tubos, la regleta y el patín. El patín va enfrente y recibe los golpes
        zr = zs + 1.6; xb = xs - 9.3; h = 4.6; z1 = zr + .1
        pu = B(xb - 1.8, xb + 1.8, -ty, ty, z1, z1 + h)
        for u in (9.95, -9.95): pu = pu.union(CZ(xb, u, z1, z1 + h, 6.4))
        arm = cq.Workplane('XY').polyline([(xs + 6.5, -4.), (xs + 6.5, 4.), (xs + 2.6, 5.2), (xb + 1, ty - .5), (xb + 1, ty - 8), (xs + 1.2, 0), (xb + 1, -ty + 8), (xb + 1, -ty + .5), (xs + 2.6, -5.2)]).close().extrude(h).translate((0, 0, z1))
        pu = pu.union(arm)
        for q in (1, -1):
            fun = B(xb - 9, xs + .6, q * ty - 3.5, q * ty + 3.5, z1, tz + 4.2).edges('|X and >Z').fillet(2.2); pu = pu.union(fun)
            pu = pu.union(B(xb - 9, xb + 2.4 - 4.3, q * ty - 3.5, q * ty + 3.5, tz - 3.8, z1 + .1))      # labio de abajo, detrás de la regleta
        pu = pu.union(B(xs + 2.9, xs + 7.6, -4.5, 4.5, .35, z1 + h).edges('|Y and <Z').fillet(1.1))         # pie del patín, despega 0.35 mm para la cinta PTFE
        for q in (1, -1): pu = pu.cut(CX(q * ty, tz, 0, xt + .1, 4.1)).cut(B(0, xb - 9.0, q * ty - 5, q * ty + 5, 0, 30))
        for u in (9.95, -9.95): pu = pu.cut(CZ(xb, u, 0, 30, 2.2)).cut(CZ(xb, u, z1 + 2.6, 30, 4.3))   # la cabeza va hundida
        s.add('puente', pu, 'chasis impreso', 'PETG', None, NAR)
        s.add('patin_ptfe', B(xs + 4.1, xs + 6.4, -4.5, 4.5, 0, .34), 'apoyo delantero', 'PTFE', .05, BLA)
        for q, l in ((1, 'a'), (-1, 'b')):
            x, y = xb, q * 9.95; s.add('m2x6_regleta_' + l, CZ(x, y, z1 + 2.6, z1 + 4.2, 3.8).union(CZ(x, y, z1 - 3.4, z1 + 2.6, 2)), 'fijación', 'nylon', None, BLA)
            s.add('tuerca_regleta_' + l, cq.Workplane('XY').center(x, y).polygon(6, 4.6).extrude(-1.2).translate((0, 0, zs)).cut(CZ(x, y, 0, 30, 2.02)), 'fijación', 'nylon', None, BLA)
        # ---- soporte de turbina: rejilla + tobera + asiento, una sola pieza que entra por el hueco de la placa
        zl = zt + p['sube']; zg = zt - 3.2
        so = REV([(16.1, zg), (17.9, zg), (17.9, zt), (20.9, zt), (20.9, zt + .8), (18.0, zt + 1.6), (18.3, zl - 1.6), (20.4, zl), (20.4, zl + 1.6), (19.5, zl + 1.6), (19.5, zl), (17.6, zl), (16.9, zt + 1)], ft)
        pas = 5.9 + p['barra']; gr = CZ(ft, 0, zg, zt, 33)
        cel = None
        for i in range(-2, 3):
            for j in range(-2, 3):
                q = B(ft + i * pas - 2.95, ft + i * pas + 2.95, j * pas - 2.95, j * pas + 2.95, 0, 30); cel = q if cel is None else cel.union(q)
        so = so.union(gr.cut(cel.intersect(CZ(ft, 0, 0, 30, 32.2)))); lug = None
        rl = 15.6; zj = zl + 1.6
        for a in (-1, 1):
            for c in (-1, 1):
                o = CZ(ft + rl * a, rl * c, zt + 2.6, zj, 4.6).cut(CZ(ft, 0, 0, 60, 2 * 18.4)); so = so.union(o).cut(CZ(ft + rl * a, rl * c, zt + 3.2, 60, 1.7))
        corte = B(-20, xi + t + .15, -40, 40, 0, 60); so = so.cut(corte)
        s.add('soporte_turbina', so, 'turbina: soporte y jaula', 'PETG', None, (.91, .73, .11))
        s.add('turbina', REV([(18.25, zl), (19.25, zl), (17.5, zl + 8), (17.5, zl + 22), (15.4, zl + 22), (15.4, zl + 8)], ft).union(CZ(ft, 0, zl + 14, zl + 45, 16)).union(B(ft - 15.5, ft + 15.5, -.5, .5, zl + 14.5, zl + 20.5)).union(B(ft - .5, ft + .5, -15.5, 15.5, zl + 14.5, zl + 20.5)), 'turbina', '-', 19., (.3, .32, .36))
        s.add('rotor', REV([(0, zl - 5), (2, zl - 5), (7.6, zl), (8, zl + 3), (8, zl + 13), (0, zl + 13)], ft).union(REV([(7.9, zl + 5), (14.9, zl + 5), (14.9, zl + 11), (7.9, zl + 11)], ft).intersect(B(ft - 20, ft + 20, -.6, .6, 0, 60).union(B(ft - .6, ft + .6, -20, 20, 0, 60)))), 'turbina', '-', 2.8, (.9, .4, .18))
        # ---- jaula: banda maciza a la altura de las aspas, malla en rombo y rejilla; rombos de menos de 6 mm
        re, ri = 18.95, 17.8; z2 = zl + 13.2; z3 = p['jaula_h']
        ja = REV([(19.15, zj), (20.4, zj), (20.4, zj + 1.2), (re, zj + 6), (re, z2), (ri, z2), (ri, zl + 7.4)], ft)
        H = z3 - z2; ang = math.degrees(H / 18.4); N = 12; malla = None
        for sg, a_, b_ in ((1, ri, re), (-1, ri + .1, re - .1)):      # dos familias de tiras en hélice a 45 grados
            w = cq.Workplane('XY')
            for i in range(N):
                u = 2 * math.pi * i / N + (.07 if sg < 0 else 0); cu_, su_ = math.cos(u), math.sin(u); h_ = 2.3 / 2
                w = w.polyline([(a_ * cu_ - k * h_ * su_, a_ * su_ + k * h_ * cu_) for k in (1, -1)] + [(b_ * cu_ - k * h_ * su_, b_ * su_ + k * h_ * cu_) for k in (-1, 1)]).close()
            w = w.twistExtrude(H + .6, sg * ang).translate((ft, 0, z2 - .3)); malla = w if malla is None else malla.union(w)
        ja = ja.union(malla)
        tapa = CZ(ft, 0, z3, z3 + 2., 2 * re).cut(CZ(ft, 0, z3, z3 + 2, 2 * (re - 1.6)))
        for r in (6.0, 11.9): tapa = tapa.union(CZ(ft, 0, z3, z3 + 2, 2 * r).cut(CZ(ft, 0, z3, z3 + 2, 2 * r - 2.2)))
        for i in range(8):
            tapa = tapa.union(cq.Workplane('XY').box(re - 4.9, 1.2, 2, centered=(False, True, False)).translate((4.9, 0, 0)).rotate((0, 0, 0), (0, 0, 1), 45 * i).translate((ft, 0, z3)))
        ja = ja.union(tapa)
        for a in (-1, 1):
            for c in (-1, 1):
                x, y = ft + rl * a, rl * c
                o = CZ(x, y, zj, zj + 1.8, 5.2).cut(CZ(ft, 0, 0, 60, 2 * 18.9)); ja = ja.union(o).cut(CZ(x, y, zj - 1, zj + 1.9, 2.2)).cut(CZ(x, y, zj + 1.8, zj + 8, 4.4))
                s.add(f'm2x6_jaula_{a}{c}', CZ(x, y, zj + 1.8, zj + 3.4, 3.8).union(CZ(x, y, zj - 4.2, zj + 1.8, 2)), 'fijación', 'nylon', None, BLA)
        ja = ja.cut(corte)
        s.add('jaula', ja, 'turbina: soporte y jaula', 'ABS', None, BLA)
        # ---- faldón de cinta: se modela plano, despegado del piso; la cinta real es flexible y lo toca
        L0, xc = 26.5, ft + 5.; f = None
        for (a, c, d, e) in ((L0, L0 + 8, 5.95, 2.2), (L0 + 8, L0 + 19, 2.2, 1.0)):
            o = cq.Workplane('XY').rect(2 * a, 2 * a).workplane(offset=e - d).rect(2 * c, 2 * c).loft().translate((xc, 0, d))
            i = cq.Workplane('XY').rect(2 * a, 2 * a).workplane(offset=e - d).rect(2 * c, 2 * c).loft().translate((xc, 0, d - .3))
            o = o.cut(i); f = o if f is None else f.union(o)
        banda = B(xc - L0, xc + L0, -L0, L0, 5.65, 5.95).cut(B(xc - L0 + 6, xc + L0 - 6, -L0 + 6, L0 - 6, 0, 9)).cut(CZ(ft, 0, 0, 9, 36.4))
        f = f.cut(B(xc - L0 + 6, xc + L0 - 6, -L0 + 6, L0 - 6, 0, 9)).cut(B(xc - L0, xc + L0, -L0, L0, 5.6, 9)).union(banda).cut(B(-60, xi + t + .2, -80, 80, 1.9, 9)).cut(B(-60, gx + t + .3, -90, 90, zb - .25, 9)).cut(B(-60, 11.5, yf, 200, 0, 9)).cut(B(-60, 11.5, -200, -yf, 0, 9))
        for q in (1, -1): f = f.cut(CZ(ox, q * oy, 0, 9, 7)).cut(B(56, 59, q * ty - 3.5, q * ty + 3.5, 4.2, 9))
        for q in (1, -1): f = f.cut(B(0, s.boca + .3, q * ty - 4.3, q * ty + 4.3, 4.3, 9))
        s.add('faldon', f, 'faldón', 'cinta', None, (.56, .58, .6))
        # ---- electrónica: pegada y soldada a la placa
        def mod(n, x0, x1, y0, y1, h, g, col, z=zt + .1, extra=None):
            q = B(x0, x1, y0, y1, z, z + 1.6)
            if h > 1.6: q = q.union(B(x0 + (x1 - x0) * .25, x1 - (x1 - x0) * .25, y0 + (y1 - y0) * .2, y1 - (y1 - y0) * .2, z, z + h))
            if extra: q = q.union(extra)
            s.add(n, q, 'electrónica', '-', g, col)
        zbp = zt + 6.1; xbp = 65.8
        pines = B(xbp - 7.62 - 1.25, xbp - 7.62 + 1.25, -25.2, 25.2, zt + .1, zbp).union(B(xbp + 7.62 - 1.25, xbp + 7.62 + 1.25, -25.2, 25.2, zt + .1, zbp)).union(B(xbp - 4.5, xbp + 4.5, 18.5, 26.4, zbp, zbp + 4.8))
        mod('blackpill', xbp - 10.4, xbp + 10.4, -26.4, 26.4, 3, 6., NEG, zbp, pines)
        mod('esc_35a', 20, 47, 32., 44., 2.5, 7.9, NEG)
        mod('drv8874_a', 20.2, 35.4, -46.1, -31.9, 2.9, .9, (.11, .36, .23)); mod('drv8874_b', 36, 51.2, -46.1, -31.9, 2.9, .9, (.11, .36, .23))
        mod('regulador_5v', 50, 67, 32.2, 43.2, 4, 1.5, (.12, .25, .56))
        mod('modulo_ir', 51.9, 67.2, -44.9, -32.3, 8, 2., (.7, .13, .16))
        mod('bluetooth', 78, 91, -1.8, 25.2, 2.6, 1.5, (.12, .37, .69)); mod('bmi270', 77.6, 90.9, -25., -2.2, 2.4, 2., (.12, .37, .69))
        s.add('boton', CZ(73.5, 0, zbp + 1.7, zbp + 5, 5), 'electrónica', '-', .4, NEG)
        # potencia: XT30 parado junto a la batería y fusible de navaja soldado a la placa
        s.add('xt30', B(-11.5, 11.5, -17, -6.8, 20.3, 25.5), 'electrónica', '-', 1.5, (.91, .73, .11))
        s.add('fusible_20a', B(13.4, 17.4, -45.5, -38.9, zt + .1, zt + 9.), 'electrónica', '-', .8, (.95, .77, .1))
        # ---- tornillería
        for q, l in ((1, 'izq'), (-1, 'der')):
            x, y = ox, q * oy
            s.add('m2x6_placa_' + l, CZ(x, y, zt + 1.8, zt + 3.4, 3.8).union(CZ(x, y, zt - 4.2, zt + 1.8, 2)), 'fijación', 'nylon', None, BLA)
            s.add('tuerca_placa_' + l, cq.Workplane('XY').center(x, y).polygon(6, 4.6).extrude(-1.2).translate((0, 0, p['zp'])).cut(CZ(x, y, 0, 30, 2.02)), 'fijación', 'nylon', None, BLA)
            s.add('m2_motor_' + l, CZ(0, q * tor, 10 + mz + .02, za + 2.4, 1.72).union(CZ(0, q * tor, za + 2.4, za + 4.0, 3.8)), 'fijación', 'aluminio', None, GRI)
            for x in (57.5, 87):
                c = B(x - 1.2, x + 1.2, q * ty - 3.2, q * ty + 3.2, 5.0, tz + 3.0).cut(B(x - 2, x + 2, q * ty - 2.25, q * ty + 2.25, p['zp'] - .02, tz + 2.02))
                s.add(f'cincho_{int(x)}_{l}', c, 'fijación', 'nylon', None, NEG)

    def masa(s, cables=0.):
        """masa (g), centro (mm) e inercias propias alrededor de z (kg m2), con cada pieza uniforme. cables: gramos repartidos en la placa."""
        L = []
        for n, q in s.P.items():
            v = q['s']; V = v.Volume(); c = v.Center(); I = cq.Shape.matrixOfInertia(v)[2][2]   # mm5, en su centro
            L.append((q['g'], c.x, c.y, c.z, I / V * q['g']))
        if cables: L.append((cables, 35., 0., 9., cables * (70**2 + 70**2) / 12))
        M = sum(l[0] for l in L); X, Y, Z = (sum(l[0] * l[i] for l in L) / M for i in (1, 2, 3))
        return dict(masa=M, x=X, y=Y, z=Z, Izz=sum(l[4] + l[0] * ((l[1] - X)**2 + (l[2] - Y)**2) for l in L) * 1e-9)

    def grupos(s):
        g = {}
        for q in s.P.values(): g[q['grupo']] = g.get(q['grupo'], 0) + q['g']
        return g

    def choques(s, tol=.05):
        import itertools; r = []
        bb = {n: q['s'].BoundingBox() for n, q in s.P.items()}
        for a, c in itertools.combinations(s.P, 2):
            A, C = bb[a], bb[c]
            if A.xmax < C.xmin or C.xmax < A.xmin or A.ymax < C.ymin or C.ymax < A.ymin or A.zmax < C.zmin or C.zmax < A.zmin: continue
            v = s.P[a]['s'].intersect(s.P[c]['s']).Volume()
            if v > tol: r.append((a, c, round(v, 2)))
        return r

    def ensamble(s):
        a = cq.Assembly(name='Siguetetas_UL')
        for n, q in s.P.items(): a.add(q['s'], name=n, color=cq.Color(*q['color']))
        return a

def cargar(cual='hpcb', **k):
    """Robot ya armado; guarda los sólidos en una carpeta temporal mientras no cambien este archivo ni los parámetros"""
    import hashlib, pickle, tempfile
    h = hashlib.sha1((open(__file__).read() + cual + json.dumps(k, sort_keys=True) + os.environ.get('PARAM', '')).encode()).hexdigest()[:16]; f = f'{tempfile.gettempdir()}/siguetetas_ul_{h}'
    if os.path.exists(f + '.pkl'):
        r, P = pickle.load(open(f + '.pkl', 'rb')); r.P = {n: dict(q, s=cq.Shape.importBrep(f'{f}_{i}.brep')) for i, (n, q) in enumerate(P.items())}; return r
    r = Robot(cual, **k)
    for i, q in enumerate(r.P.values()): q['s'].exportBrep(f'{f}_{i}.brep')
    P = r.P; r.P = {}; pickle.dump((r, {n: {a: b for a, b in q.items() if a != 's'} for n, q in P.items()}), open(f + '.pkl', 'wb')); r.P = P; return r

REGLETA = "[[30.2,-2.6],[69.37,19.4],[69.37,26.6],[66.2,29.8],[63.2,29.8],[26,7.1],[14,7.1],[12.7,10.6],[12.7,21.4],[4.3,21.4],[3.4,34.15],[-3.4,34.15],[-4.3,21.4],[-12.7,21.4],[-12.7,10.6],[-14,7.1],[-26,7.1],[-63.2,29.8],[-66.2,29.8],[-69.37,26.6],[-69.37,19.4],[-30.2,-2.6]]"

if __name__ == '__main__':
    r = Robot(sys.argv[1] if len(sys.argv) > 1 else 'hpcb')
    for n, q in r.P.items(): print(f"{n:22s} {q['grupo']:26s} {q['mat']:8s} {q['g']:6.2f} g {'ficha/estimada' if q['medida'] else 'CAD'}  sólidos {len(q['s'].Solids())} válido {q['s'].isValid()}")
    print(r.grupos()); print(r.masa(), r.masa(8)); print('choques', r.choques())
    b = r.ensamble().toCompound().BoundingBox(); print('caja', b.xlen, b.ylen, b.zlen, b.zmin)
