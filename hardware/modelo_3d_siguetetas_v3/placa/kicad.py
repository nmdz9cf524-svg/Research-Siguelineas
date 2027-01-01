"""Escribe la placa de KiCad 7 a partir de la geometría del CAD. python3 kicad.py geometria.json panel.json carpeta
Trae contorno, barrenos, ranuras con cobre, refuerzos en el panel, zonas de cobre, pads de la Black Pill y el lugar de cada módulo.
Las pistas las pone rutear.py."""
import json, math, os, sys
import pcbnew as K
g, p, sal = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])), sys.argv[3]; os.makedirs(sal, exist_ok=True)
b = K.BOARD(); mm = K.FromMM; X = lambda x, y: K.VECTOR2I(mm(x + 150), mm(60 - y)); ds = b.GetDesignSettings(); ds.SetBoardThickness(mm(g['espesor'])); ds.m_CopperEdgeClearance = mm(.25); b.SetCopperLayerCount(2)
redes = {}; EJE = lambda y: 28.914 + (y + 63.97) * .09813; FRENTE = float(os.environ.get('FRENTE', 37))
for n in ['', 'GND', 'VBAT_FUS5', '+5V', '+3V3']:
    if n: redes[n] = K.NETINFO_ITEM(b, n); b.Add(redes[n])
def red(n):
    if n not in redes: redes[n] = K.NETINFO_ITEM(b, n); b.Add(redes[n])
    return redes[n]
def poli(pts, capa, lleno=False, w=.1):
    s = K.PCB_SHAPE(b); s.SetShape(K.SHAPE_T_POLY); s.SetPolyPoints([X(*q) for q in pts]); s.SetFilled(lleno); s.SetWidth(mm(w if not lleno else 0)); s.SetLayer(capa); b.Add(s); return s
def linea(pts, capa, w=.1):
    for a, c in zip(pts, pts[1:] + pts[:1]):
        if math.dist(a, c) < 1e-4: continue
        s = K.PCB_SHAPE(b); s.SetShape(K.SHAPE_T_SEGMENT); s.SetStart(X(*a)); s.SetEnd(X(*c)); s.SetWidth(mm(w)); s.SetLayer(capa); b.Add(s)
def texto(t, x, y, capa=K.F_SilkS, h=1.2, a=0):
    s = K.PCB_TEXT(b); s.SetText(t); s.SetPosition(X(x, y)); s.SetTextSize(K.VECTOR2I(mm(h), mm(h))); s.SetTextThickness(mm(h * .14)); s.SetTextAngleDegrees(a); s.SetLayer(capa)
    if capa in (K.B_SilkS,): s.SetMirrored(True)
    b.Add(s)
for c in [p['contorno'], *p['huecos'], *[v for v in g['ventanas'] if not any(math.dist(v[0], q) < .3 for h in p['huecos'] for q in h)]]: linea(c, K.Edge_Cuts)
n = [0]
def huella(ref, val=''):
    f = K.FOOTPRINT(b); f.SetReference(ref); f.SetValue(val or ref); f.Reference().SetVisible(False); f.Value().SetVisible(False); b.Add(f); f.SetPosition(X(0, 0)); return f
def barreno(f, x, y, d, cobre=0, red_=None, num='', oval=None, ang=0):
    a = K.PAD(f); a.SetNumber(num); s = K.VECTOR2I(mm(d), mm(d)) if not oval else K.VECTOR2I(mm(oval + d), mm(d))
    if oval: a.SetDrillShape(K.PAD_DRILL_SHAPE_OBLONG)
    a.SetDrillSize(s)
    if cobre: a.SetAttribute(K.PAD_ATTRIB_PTH); a.SetShape(K.PAD_SHAPE_OVAL if oval else K.PAD_SHAPE_CIRCLE); a.SetSize(K.VECTOR2I(s.x + mm(2 * cobre), s.y + mm(2 * cobre))); a.SetLayerSet(a.PTHMask())
    else: a.SetAttribute(K.PAD_ATTRIB_NPTH); a.SetShape(K.PAD_SHAPE_CIRCLE); a.SetSize(s); a.SetLayerSet(a.UnplatedHoleMask())
    a.SetPosition(X(x, y)); a.SetOrientationDegrees(ang)
    if red_: a.SetNet(red(red_))
    f.Add(a); a.SetLocalCoord(); return a
# barrenos del CAD: 1 mm son pines soldados; los demás, tornillos, turbina y bola
ymin = min(q[1] for q in g['barrenos'] if q[2] == 1.0); pill = huella('U1', 'Black Pill STM32F411'); reg = huella('J1', 'XLINE 16 V2'); mec = huella('H1', 'barrenos'); ref = huella('R_PCB', 'ranuras de los refuerzos'); ref.SetAttributes(K.FP_ALLOW_SOLDERMASK_BRIDGES)
# orden de pines de la WeAct F411 con el USB hacia la izquierda: comprobar contra la tarjeta que se compre
ade = 'PB12 PB13 PB14 PB15 PA8 PA9 PA10 PA11 PA12 PA15 PB3 PB4 PB5 PB6 PB7 PB8 PB9 +5V GND +3V3'.split(); atr = '+5V GND +3V3 PB10 PB2 PB1 PB0 PA7 PA6 PA5 PA4 PA3 PA2 PA1 PA0 NRST PC15 PC14 PC13 VB'.split()
usan = {'PB6': 'DER_IN1', 'PB12': 'DER_IN2', 'PB7': 'IZQ_IN1', 'PB14': 'IZQ_IN2', 'PA8': 'SLEEP', 'PA7': 'I_DER', 'PA6': 'I_IZQ', 'PB3': 'IMU_CLK', 'PB4': 'IMU_SDO', 'PB5': 'IMU_SDA', 'PA15': 'IMU_CS', 'PB10': 'BOTON', 'PA9': 'BT_TX', 'PA10': 'BT_RX', 'PB0': 'ESC', 'PA0': 'ADC', 'PA1': 'REG_S0', 'PA2': 'REG_S1', 'PA3': 'REG_S2', 'PA4': 'REG_S3', 'PB13': 'IR_S', 'PB15': 'IR_V', '+5V': '+5V', 'GND': 'GND', '+3V3': '+3V3'}
# conector de la regleta visto desde arriba, de -x a +x. Orden publicado por JSumo (hoja de la XLINE V2)
XL = ['GND', '+5V', None, 'REG_S0', 'REG_S1', 'REG_S2', 'REG_S3', 'REG_OUT2']
pines = sorted({round(y, 2) for x, y, d in g['barrenos'] if d == 1.0}); YF, YB = pines[1], pines[2]; k = 0      # regleta, fila de adelante y fila de atrás de la Black Pill
for x, y, d in sorted(g['barrenos']):
    if d != 1.0: barreno(mec, x, y, d)
    elif y < YF - 1: barreno(reg, x, y, d, .35, XL[k], str(k + 1)); k += 1
    else: i = round((x + 24.13) / 2.54); q = (ade if abs(y - YF) < .1 else atr)[i]; barreno(pill, x, y, d, .35, usan.get(q), ('A' if abs(y - YF) < .1 else 'B') + str(i + 1))
for i, (a, c, d) in enumerate(g['ranuras']): barreno(ref, (a[0] + c[0]) / 2, (a[1] + c[1]) / 2, d, .4, num=str(i + 1), oval=math.dist(a, c), ang=math.degrees(math.atan2(c[1] - a[1], c[0] - a[0])))
for x, y, d in p['mordidas']: barreno(mec, x, y, d)
# Cada módulo comprado va pegado y se une con cables cortos a su fila de pads: no hace falta saber dónde trae sus barrenos.
# (referencia, x, y, paso x, paso y, barreno, anillo, [(etiqueta, red)])
FILAS = [('J2', 38.9, -36.7, 2.2, 0, .9, .35, [('VM', 'VBAT_FUS5'), ('GND', 'GND'), ('EN', 'DER_IN1'), ('PH', 'DER_IN2'), ('SLP', 'SLEEP'), ('CS', 'I_DER'), ('PM', 'GND')]),
         ('J3', 54.9, -36.7, 2.2, 0, .9, .35, [('VM', 'VBAT_FUS5'), ('GND', 'GND'), ('EN', 'IZQ_IN1'), ('PH', 'IZQ_IN2'), ('SLP', 'SLEEP'), ('CS', 'I_IZQ'), ('PM', 'GND')]),
         ('J4', -40.6, -33.2, 0, -2.4, 1.0, .4, [('IN', 'VBAT_FUS5'), ('GND', 'GND'), ('5V', '+5V'), ('GND', 'GND')]),
         ('J5', -38.4, -24.6, 0, -2.3, .9, .35, [('ESC', 'ESC'), ('GND', 'GND')]),
         ('J6', 21.4, -46.4, 0, -2.2, .9, .35, [('5V', '+5V'), ('GND', 'GND'), ('TX', 'BT_RX'), ('RX', 'BT_TX')]),
         ('J7', 27.4, -45.4, 0, -2.2, .9, .35, [('V', 'IR_V'), ('GND', 'GND'), ('S', 'IR_S')]),
         ('J8', 5.2, -28.2, 0, -2.0, .8, .3, [('5V', '+5V'), ('GND', 'GND'), ('SCK', 'IMU_CLK'), ('SDO', 'IMU_SDO'), ('SDI', 'IMU_SDA'), ('CS', 'IMU_CS')]),
         ('J9', -26.2, -12.2, 0, 0, 1.5, .6, [('F5', 'VBAT_FUS5')]), ('J10', -29.2, -16.6, 0, 0, 1.5, .6, [('GND', 'GND')])]
for r_, x, y, dx, dy, d, c, q in FILAS:
    f = huella(r_)
    for i, (t, n_) in enumerate(q):
        barreno(f, x + i * dx, y + i * dy, d, c, n_, str(i + 1)); texto(t, *((x + i * dx, y + i * dy + 1.75) if dx else (x + i * dx + (1.9 if r_ not in ('J7',) else -1.9), y + i * dy)), h=.8, a=90 if dx and len(t) > 1 and 0 else 0)
# resistencias de 1/8 W paradas a lo largo, debajo de la Black Pill
RES = [('R1', '2.2k', '+5V', 'REG_S0'), ('R2', '2.2k', '+5V', 'REG_S1'), ('R3', '2.2k', '+5V', 'REG_S2'), ('R4', '2.2k', '+5V', 'REG_S3'), ('R5', '10k', 'REG_OUT2', 'ADC'), ('R6', '15k', 'GND', 'ADC')]
for i, (r_, v, n1, n2) in enumerate(RES):
    f = huella(r_, v); x = 9.6 + 2.55 * i; barreno(f, x, -29.4, .75, .35, n1, '1'); barreno(f, x, -37.02, .75, .35, n2, '2'); texto(v, x, -33.2, h=.8, a=90)
f = huella('SW1', 'boton')
for x, y, n_, q in ((-3.25, -2.25, 'BOTON', '1'), (3.25, -2.25, 'BOTON', '1'), (-3.25, 2.25, 'GND', '2'), (3.25, 2.25, 'GND', '2')): barreno(f, -23.6 + x, -52 + y, 1.0, .35, n_, q)
# franjas de cobre sin barniz donde se suelda cada refuerzo. Ninguna pista las cruza: llevan zona prohibida
ny = -180 + 12.6; fr = [((EJE(-58), -58), (EJE(-165.9), -165.9)), ((-EJE(-34.2), -34.2), (-EJE(-165.9), -165.9)), ((-44, 21.8), (-14.6, 21.8)), ((-4.4, 21.8), (45.5, 21.8)), ((-FRENTE, -21.8), (FRENTE, -21.8)), ((-18, ny), (18, ny))]
def rect(a, c, w):
    L = math.dist(a, c); u = ((c[0] - a[0]) / L, (c[1] - a[1]) / L); v = (-u[1] * w / 2, u[0] * w / 2); return [(a[0] + v[0], a[1] + v[1]), (c[0] + v[0], c[1] + v[1]), (c[0] - v[0], c[1] - v[1]), (a[0] - v[0], a[1] - v[1])]
def prohibe(q, capa):
    z = K.ZONE(b); z.SetIsRuleArea(True); z.SetDoNotAllowTracks(True); z.SetDoNotAllowVias(True); z.SetDoNotAllowCopperPour(True); z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False); z.SetLayer(capa); o = z.Outline(); o.NewOutline()
    for c in q: o.Append(X(*c))
    b.Add(z)
for a, c in fr:
    for l in (K.F_Cu, K.F_Mask): poli(rect(a, c, 2.0), l, True)
    prohibe(rect(a, c, 2.5), K.F_Cu)
for q in p['refuerzos']:
    xb = sorted({round(x, 2) for x, y in q}); x0 = min(x for x, y in q); ys = [y for x, y in q if x > x0 + 3]; s = [y for x, y in q if abs(x - (x0 + .8)) < .05] or ys
    for l in (K.F_Cu, K.F_Mask, K.B_Cu, K.B_Mask): poli([(x0 + 1.1, max(s) - 1.5), (x0 + 2.3, max(s) - 1.5), (x0 + 2.3, min(s) + 1.5), (x0 + 1.1, min(s) + 1.5)], l, True)
# La corriente de la turbina (hasta 20 A) va por cable, no por la placa. Tierra abajo en todo el cuerpo
def zona(n_, capa, pts, pr=0):
    z = K.ZONE(b); z.SetLayer(capa); z.SetNet(red(n_)); z.SetAssignedPriority(pr); o = z.Outline(); o.NewOutline()
    for q in pts: o.Append(X(*q))
    z.SetLocalClearance(mm(.25)); z.SetMinThickness(mm(.25)); z.SetPadConnection(K.ZONE_CONNECTION_THERMAL); b.Add(z); return z
ZT = [(-34, -11), (-24, -11), (-20, -21), (69, -21), (69, -38), (45, -54), (33, -62), (21.5, -183), (-21.5, -183), (-33, -62), (-42, -46), (-65, -45), (-69, -28), (-69, -21), (-34, -21)]
# lugar de cada módulo (silueta); sus pines se miden con la pieza en la mano
mod = {'ESC 35A': (-54, -22.5, 27, 12), 'INICIO IR': (36.6, -45.6, 12.6, 15.4), 'HC-05': (0, -52.6, 37, 15.6), 'DRV8874 DER': (45.5, -25.4, 15.2, 17.8), 'DRV8874 IZQ': (61.5, -25.4, 15.2, 17.8), 'REG 5V': (-54, -38, 22, 17), 'BMI270': (-9, -33.2, 22.8, 13.3), 'BLACK PILL': (0, -33.2, 52.8, 20.8), 'BATERIA 2S': (0, 34.6, 39.7, 20.6), 'FUS 20A': (27, 32, 12, 18), 'FUS 5A': (-26.2, 0, 8, 16), 'BOTON': (-23.6, -52, 6, 6)}
for t, (x, y, w, h) in mod.items(): linea([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], K.F_Fab, .12); texto(t, x, y + (3 if 'BMI' in t else 0), K.F_SilkS if t not in ('BMI270',) else K.F_Fab, 1.0, 90 if h > 1.5 * w else 0)
texto('SIGUETETAS V3.5', 0, 26.5, K.F_SilkS, 1.0); texto('REVISAR ANTES DE FABRICAR', 0, 44.2, K.F_SilkS, 1.0)
for i, t in enumerate(('NARIZ', 'ATRAS')): texto(t, 0, (-178.6, 42.6)[i], K.F_SilkS, .9)
zona('GND', K.B_Cu, ZT)
# pistas puestas a mano (fijas): alimentación de motores por arriba, y los cables de la regleta por debajo de los brazos
def pista(n_, capa, w, pts):
    for a, c in zip(pts, pts[1:]): t = K.PCB_TRACK(b); t.SetStart(X(*a)); t.SetEnd(X(*c)); t.SetWidth(mm(w)); t.SetLayer(capa); t.SetNet(red(n_)); t.SetLocked(True); b.Add(t)
pista('VBAT_FUS5', K.F_Cu, 1.6, [(-26.2, -12.2), (-26.2, -19.4), (37.8, -19.4), (38.9, -20.5), (38.9, -36.7)]); pista('VBAT_FUS5', K.F_Cu, 1.6, [(-26.2, -19.4), (-39.4, -19.4), (-40.6, -20.6), (-40.6, -33.2)]); pista('VBAT_FUS5', K.F_Cu, 1.6, [(37.8, -19.4), (39, -18.2), (53.7, -18.2), (54.9, -19.4), (54.9, -36.7)])
PD = [(x, y) for x, y, d in sorted(g['barrenos']) if d == 1.0 and y < YF - 1]; yp = PD[0][1]
def brazo(o, y, s=1): return (s * (EJE(y) + o), y)      # o: corrimiento hacia afuera del eje del brazo
for n_, o, l, i in (('REG_OUT2', -2.04, 0, 7), ('REG_S3', -1.63, 1, 6), ('REG_S2', -1.22, 2, 5), ('REG_S1', 1.22, 3, 4), ('REG_S0', 1.63, 4, 3)):
    yl = yp - 1.17 - .41 * l; pista(n_, K.B_Cu, .2, [brazo({-2.04: -3.0, -1.63: -2.2, -1.22: -1.4, 1.22: 1.4, 1.63: 2.2}[o], -56.6), brazo(o, -59.8), brazo(o, yl + .6), (brazo(o, yl)[0] - .6, yl), (PD[i][0], yl), (PD[i][0], yp)])
pista('+5V', K.B_Cu, .8, [brazo(1.52, -60, -1), brazo(1.52, yp - .7, -1), (-brazo(1.52, yp)[0] + .8, yp - 1.5), (PD[1][0], yp - 1.5), PD[1]])
f = f'{sal}/siguetetas_v3.kicad_pcb'; K.SaveBoard(f, b); Ab = g['area']
b = K.LoadBoard(f); K.ZONE_FILLER(b).Fill(b.Zones()); K.SaveBoard(f, b)      # el relleno necesita la placa ya guardada
area = {l: sum(z.GetFilledArea() for z in b.Zones() if z.GetLayer() == q) / 1e12 for l, q in (('arriba', K.F_Cu), ('abajo', K.B_Cu))}
json.dump(dict(area_placa_mm2=round(Ab, 1), zona_cobre_mm2={k: round(v, 1) for k, v in area.items()}, cobertura=round(sum(area.values()) / 2 / Ab, 3), masa_cobre_zonas_g=round(sum(area.values()) * .035 * 8.96e-3, 2), barrenos=len(g['barrenos']), ranuras=len(g['ranuras']), ventanas=len(g['ventanas'])), open(f'{sal}/placa.json', 'w'), indent=1); print(open(f'{sal}/placa.json').read())
