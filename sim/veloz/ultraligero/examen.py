"""examen.py diseno.json ajustes.json vueltas semilla [pista,pista] : examen con semillas que la búsqueda nunca vio."""
import json, sys
from modelo import *
import numpy as np
d = json.load(open(sys.argv[1])); p = json.load(open(sys.argv[2])); n, sg = int(sys.argv[3]), int(sys.argv[4])
R, P, par = preparar(d, tuple(sys.argv[5].split(',')) if len(sys.argv) > 5 else ('reto:150',), os.environ.get('X', ''))
for malo in (0, 1):
    o = [vuelta(R, l, p, par, sg * 10**7 + i, malo, float(os.environ.get('DV', 0))) for q, l, L in P for i in range(n)]
    k = [r for r in o if r.completo]; t = [r.tiempo for r in k]
    print(f"{os.path.basename(sys.argv[1])[:-5]:22s} {'malo' if malo else 'normal':6s} {len(k)}/{len(o)} media {np.mean(t or [0]):.2f} mejor {min(t or [0]):.2f} vmax {np.mean([r.v_max for r in k] or [0]):.2f} nariz_ms {max(r.levanta for r in o)} A {np.mean([r.amp for r in k] or [0]):.2f}", flush=True)
