"""Escribe la placa de KiCad 7 a partir de la geometría del CAD. python3 kicad.py geometria.json panel.json carpeta
Trae contorno, barrenos, ranuras con cobre, refuerzos en el panel, zonas de cobre, pads de la Black Pill y el lugar de cada módulo.
NO trae pistas: faltan medir los pines de los módulos comprados."""
import json, math, os, sys
import pcbnew as K
g, p, sal = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])), sys.argv[3]; os.makedirs(sal, exist_ok=True)
b = K.BOARD(); mm = K.FromMM; X = lambda x, y: K.VECTOR2I(mm(x + 150), mm(60 - y)); ds = b.GetDesignSettings(); ds.SetBoardThickness(mm(g['espesor'])); ds.m_CopperEdgeClearance = mm(.25); b.SetCopperLayerCount(2)
redes = {}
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
ymin = min(q[1] for q in g['barrenos'] if q[2] == 1.0); pill = huella('U1', 'Black Pill STM32F411'); reg = huella('J1', 'XLINE 16 V2'); mec = huella('H1', 'barrenos'); ref = huella('R_PCB', 'ranuras de los refuerzos')
# orden de pines de la WeAct F411 con el USB hacia la izquierda: comprobar contra la tarjeta que se compre
ade = 'PB12 PB13 PB14 PB15 PA8 PA9 PA10 PA11 PA12 PA15 PB3 PB4 PB5 PB6 PB7 PB8 PB9 +5V GND +3V3'.split(); atr = '+5V GND +3V3 PB10 PB2 PB1 PB0 PA7 PA6 PA5 PA4 PA3 PA2 PA1 PA0 NRST PC15 PC14 PC13 VB'.split()
usan = {'PB6': 'DER_IN1', 'PB12': 'DER_IN2', 'PB7': 'IZQ_IN1', 'PB14': 'IZQ_IN2', 'PA8': 'SLEEP', 'PA7': 'I_DER', 'PA6': 'I_IZQ', 'PB3': 'IMU_CLK', 'PB4': 'IMU_SDO', 'PB5': 'IMU_SDA', 'PA15': 'IMU_CS', 'PB10': 'BOTON', 'PA9': 'BT_TX', 'PA10': 'BT_RX', 'PB0': 'ESC', 'PA0': 'REG_OUT2', 'PA1': 'REG_S0', 'PA2': 'REG_S1', 'PA3': 'REG_S2', 'PA4': 'REG_S3', 'PB13': 'IR_S', 'PB15': 'IR_V', '+5V': '+5V', 'GND': 'GND', '+3V3': '+3V3'}
k = 0
for x, y, d in sorted(g['barrenos']):
    if d != 1.0: barreno(mec, x, y, d)
    elif y < ymin + 1: k += 1; barreno(reg, x, y, d, .35, num=str(k))
    else: i = round((x + 24.13) / 2.54); q = (ade if y < -65.5 else atr)[i]; barreno(pill, x, y, d, .35, usan.get(q), ('A' if y < -65.5 else 'B') + str(i + 1))
for i, (a, c, d) in enumerate(g['ranuras']): barreno(ref, (a[0] + c[0]) / 2, (a[1] + c[1]) / 2, d, .4, num=str(i + 1), oval=math.dist(a, c), ang=math.degrees(math.atan2(c[1] - a[1], c[0] - a[0])))
for x, y, d in p['mordidas']: barreno(mec, x, y, d)
# franjas de cobre sin barniz donde se suelda cada refuerzo, en la placa y en el canto del refuerzo
ny = -184.8 + 4.8; fr = [((29.5, -58), (18.53, -165.9)), ((-31.9, -34.2), (-18.53, -165.9)), ((-49.5, 15.4), (49.5, 15.4)), ((-30.4, -11.6), (30.4, -11.6)), ((-18, ny + 13.8), (18, ny + 13.8))]
def franja(a, c, w, capas):
    L = math.dist(a, c); u = ((c[0] - a[0]) / L, (c[1] - a[1]) / L); v = (-u[1] * w / 2, u[0] * w / 2); q = [(a[0] + v[0], a[1] + v[1]), (c[0] + v[0], c[1] + v[1]), (c[0] - v[0], c[1] - v[1]), (a[0] - v[0], a[1] - v[1])]
    for l in capas: poli(q, l, True)
for i, (a, c) in enumerate(fr): franja(a, c, (2.2, 2.2, 1.9, 1.4, 2.2)[i], (K.F_Cu, K.F_Mask))
for q in p['refuerzos']:
    xb = sorted({round(x, 2) for x, y in q}); x0 = min(x for x, y in q); ys = [y for x, y in q if x > x0 + 3]; s = [y for x, y in q if abs(x - (x0 + .8)) < .05] or ys
    for l in (K.F_Cu, K.F_Mask, K.B_Cu, K.B_Mask): poli([(x0 + 1.1, max(s) - 1.5), (x0 + 2.3, max(s) - 1.5), (x0 + 2.3, min(s) + 1.5), (x0 + 1.1, min(s) + 1.5)], l, True)
# zonas: tierra abajo en todo el cuerpo; arriba, motores y 5 V. La corriente de la turbina (hasta 20 A) va por cable, no por la placa
def zona(n_, capa, pts, pr=0):
    z = K.ZONE(b); z.SetLayer(capa); z.SetNet(red(n_)); z.SetAssignedPriority(pr); o = z.Outline(); o.NewOutline()
    for q in pts: o.Append(X(*q))
    z.SetLocalClearance(mm(.25)); z.SetMinThickness(mm(.25)); z.SetPadConnection(K.ZONE_CONNECTION_THERMAL); b.Add(z); return z
zona('GND', K.B_Cu, [(-69, 14), (69, 14), (69, -36), (60, -52), (30, -57), (27, -76), (-27, -76), (-36, -40), (-69, -30)])
zona('VBAT_FUS5', K.F_Cu, [(34, -15), (69, -15), (69, -36), (60.5, -52), (38, -52.5), (34, -48)]); zona('+5V', K.F_Cu, [(-26, -59.5), (26, -59.5), (26, -71.5), (-26, -71.5)])
# lugar de cada módulo (silueta); sus pines se miden con la pieza en la mano
mod = {'ESC 35A': (-54, -22.5, 27, 12), 'INICIO IR': (-29.5, -23, 12.6, 15.4), 'HC-05': (29.8, -33.8, 15.6, 37), 'DRV8874 IZQ': (45.5, -25.4, 15.2, 17.8), 'DRV8874 DER': (61.5, -25.4, 15.2, 17.8), 'REG 5V': (49.2, -43, 22, 17), 'BMI270': (-9, -65.5, 22.8, 13.3), 'BLACK PILL': (0, -65.5, 52.8, 20.8), 'BATERIA 2S': (-1.8, 0, 39.7, 20.6), 'FUS 20A': (24.6, 0, 12, 18), 'FUS 5A': (-26.2, 0, 8, 16), 'BOTON': (-24.8, -51.3, 6, 6)}
for t, (x, y, w, h) in mod.items(): linea([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], K.F_Fab, .12); texto(t, x, y + (3 if 'BMI' in t else 0), K.F_SilkS if t not in ('BMI270',) else K.F_Fab, 1.0, 90 if h > 1.5 * w else 0)
texto('SIGUETETAS V3', 0, -55.6, K.F_SilkS, 1.0); texto('SIN PISTAS: NO FABRICAR AUN', 0, -74.9, K.F_SilkS, 1.0)
for i, t in enumerate(('NARIZ', 'ATRAS')): texto(t, 0, (-170.5, 12.9)[i], K.F_SilkS, .9)
f = f'{sal}/siguetetas_v3.kicad_pcb'; K.SaveBoard(f, b); Ab = g['area']
b = K.LoadBoard(f); K.ZONE_FILLER(b).Fill(b.Zones()); K.SaveBoard(f, b)      # el relleno necesita la placa ya guardada
area = {l: sum(z.GetFilledArea() for z in b.Zones() if z.GetLayer() == q) / 1e12 for l, q in (('arriba', K.F_Cu), ('abajo', K.B_Cu))}
json.dump(dict(area_placa_mm2=round(Ab, 1), zona_cobre_mm2={k: round(v, 1) for k, v in area.items()}, cobertura=round(sum(area.values()) / 2 / Ab, 3), masa_cobre_zonas_g=round(sum(area.values()) * .035 * 8.96e-3, 2), barrenos=len(g['barrenos']), ranuras=len(g['ranuras']), ventanas=len(g['ventanas'])), open(f'{sal}/placa.json', 'w'), indent=1); print(open(f'{sal}/placa.json').read())
