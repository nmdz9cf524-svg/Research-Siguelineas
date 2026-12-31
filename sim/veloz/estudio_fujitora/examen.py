import sys,json;import fu
import robot as R
from multiprocessing import Pool
p=json.load(open(sys.argv[1]))
def f(q):
    lib,L=R.cargar(q);o=[]
    for fn in(R.variado,R.duro):
        for i in range(2):
            s=int(q.split(':')[1])*10+i+7*10**7;r=R.correr(lib,p,3,None,fn(s,fu.PAR,'fuji'),i+11);o.append((r.completo,r.tiempo,L/r.tiempo,r.v_max))
    lib.sim_libera();return o
if __name__=='__main__':
    g,a,b=sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
    with Pool(int(sys.argv[5])) as P:o=sum(P.map(f,[f'{g}:{i}' for i in range(a,b)]),[])
    k=[x for x in o if x[0]];n=max(1,len(k));print(g,len(k),'/',len(o),*(round(sum(x[j] for x in k)/n,2) for j in(1,2,3)))
