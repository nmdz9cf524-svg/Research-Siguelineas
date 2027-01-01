"""Pone las pistas que faltan (trazador.py) y revisa la placa con las reglas de KiCad 7. python3 rutear.py placa.kicad_pcb panel.json geometria.json
PY = python con numpy, pillow y scikit-image. Lo que ya esté trazado y fijo no se toca. Deja ruteo.json al lado."""
import json, math, os, re, subprocess, sys
import pcbnew as K
pcb, pan, geo = sys.argv[1], json.load(open(sys.argv[2])), json.load(open(sys.argv[3])); aq = os.path.dirname(os.path.abspath(__file__)); mm = K.FromMM
ANCHO = {'+5V': .8, 'IR_V': .25, '+3V3': .3, 'GND': .5}      # mm; señales .25
b = K.LoadBoard(pcb); U = lambda p: (p.x / 1e6 - 150, 60 - p.y / 1e6)
for t in [t for t in b.GetTracks() if not t.IsLocked()]: b.Delete(t)
cobre, nombres = [], {}
for p in b.GetPads():
    if p.GetAttribute() == K.PAD_ATTRIB_NPTH: continue
    x, y = U(p.GetPosition()); s = p.GetSize(); L, r = abs(s.x - s.y) / 2e6, min(s.x, s.y) / 2e6; a = p.GetOrientation().AsRadians(); u = (math.cos(a) * L, math.sin(a) * L)
    n = p.GetNetname() or f'-{len(cobre)}'; cobre.append(((x - u[0], y - u[1]), (x + u[0], y + u[1]), r, 2, n)); nombres[n] = nombres.get(n, 0) + 1
for t in b.GetTracks(): cobre.append((U(t.GetStart()), U(t.GetEnd()), t.GetWidth() / 2e6, 0 if t.GetLayer() == K.F_Cu else 1, t.GetNetname()))
proh = []
for z in b.Zones():
    if z.GetIsRuleArea() and z.IsOnLayer(K.F_Cu): o = z.Outline().Outline(0); proh.append([U(o.CPoint(i)) for i in range(o.PointCount())])
# de las más cortas y amarradas a las más largas; la tierra al final
redes = [n for n, k in nombres.items() if k > 1 and n[0] != '-' and n != 'GND' and n != 'VBAT_FUS5']
largo = lambda n: (lambda q: max(a[0] for a in q) - min(a[0] for a in q) + max(a[1] for a in q) - min(a[1] for a in q))([c[0] for c in cobre if c[4] == n and c[3] == 2])
redes.sort(key=lambda n: (n != '+5V', largo(n))); redes += ['GND']
js = dict(caja=[-71, -64, 71, 16], contorno=pan['contorno'], huecos=pan['huecos'] + [v for v in geo['ventanas']], barrenos=[q for q in geo['barrenos'] if q[2] != 1.0], prohibido=proh, cobre=cobre, redes={n: ANCHO.get(n, .2 if n[:4] == 'REG_' else .25) for n in redes})
oj = aq + '/orden.json'      # orden en que cupieron la última vez: ahorra intentos
if os.path.exists(oj): js['orden'] = json.load(open(oj))
e, s = pcb[:-10] + '_ent.json', pcb[:-10] + '_sal.json'; json.dump(js, open(e, 'w')); print(subprocess.run([os.environ.get('PY', 'python3'), aq + '/trazador.py', e, s], capture_output=True, text=True).stdout[-900:])
R = json.load(open(s)); json.dump(R['orden'], open(oj, 'w')); Q = lambda p: K.VECTOR2I(mm(p[0] + 150), mm(60 - p[1]))
for a, c, r, l, n in R['trazos']:
    if l == 2: x = K.PCB_VIA(b); x.SetPosition(Q(a)); x.SetWidth(mm(2 * r)); x.SetDrill(mm(.3))
    else: x = K.PCB_TRACK(b); x.SetStart(Q(a)); x.SetEnd(Q(c)); x.SetWidth(mm(2 * r)); x.SetLayer(K.B_Cu if l else K.F_Cu)
    x.SetNet(b.FindNet(n)); b.Add(x)
K.SaveBoard(pcb, b); b = K.LoadBoard(pcb); K.ZONE_FILLER(b).Fill(b.Zones()); K.SaveBoard(pcb, b)
rep = pcb[:-10] + '_drc.txt'; K.WriteDRCReport(b, rep, K.EDA_UNITS_MILLIMETRES, True); r = open(rep).read(); tipos = {}
for x in re.findall(r'^\[(\w+)\]', r, re.M): tipos[x] = tipos.get(x, 0) + 1
tr = [x for x in b.GetTracks() if x.GetClass() == 'PCB_TRACK']
o = dict(completo=R['ok'], pistas=len(tr), vias=sum(x.GetClass() == 'PCB_VIA' for x in b.GetTracks()), largo_mm=round(sum(x.GetLength() for x in tr) / 1e6, 1), sin_conectar=tipos.get('unconnected_items', 0), drc=tipos)
json.dump(o, open(os.path.join(os.path.dirname(pcb), 'ruteo.json'), 'w'), indent=1); print(json.dumps(o))
