# ev.py config.json N semilla : examen (X, BRAZO_MM, CU, PIS por entorno)
import sys,os;a=sys.argv[:];sys.argv=['opt','e','0','5',a[1]]
from optimizar import *;from collections import Counter
sg=int(a[3]) if len(a)>3 else 70;N=int(a[2]);tt=0
for (l,L),q in zip(LB,PIS):
    for du in(0,1):
        o=[lap(l,ini,sg*10**7+i,du) for i in range(N)];k=[r for r in o if r.completo];tt+=len(k)
        print(os.path.basename(a[1]),q,'malo' if du else 'normal',f"{len(k)}/{N} media {np.mean([r.tiempo for r in k]):.2f} mejor {min(r.tiempo for r in k):.2f} vmax {np.mean([r.v_max for r in k]):.2f} v {L/np.mean([r.tiempo for r in k]):.2f}",'fallas',Counter(round(r.avance*L,1) for r in o if not r.completo).most_common(5))
