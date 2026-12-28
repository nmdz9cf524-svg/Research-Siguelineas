import json,sys,numpy as np,itertools
import optimizar as O, robot as R
from concurrent.futures import ThreadPoolExecutor as T
c=sys.argv[1];par=float(sys.argv[2]) if len(sys.argv)>2 else .0167
lib,_=R.cargar();j=json.load(open("parametros_memoria.json"));best=[]
for kp,kd,v in itertools.product((.2,.35,.5),(.01,.02),(1.0,1.3)):
    q=dict(j["reconocimiento"],kp=kp,kd=kd,filtro=.002,v_recta=v,v_curva=v*.95)
    rs=[R.correr(lib,q,0,None,R.variado(i,par,c),i) for i in range(10)]
    best.append((-sum(r.completo for r in rs),max(r.e_max for r in rs),q))
best.sort(key=lambda b:b[:2]);l=best[0][2];print("recon",best[0][:2],flush=True)
ini=dict(j["rapida"],a_lat=9,a_acel=12,a_freno=6,v_max=2.4,filtro=.003,adelanto=.03)
p=O.buscar(2,l,rondas=14,pob=36,semillas=4,inicio=ini,azar=5,cuerpo=c,par=par)
TOPE=.055
bien=lambda r:bool(r.completo and r.e_max<TOPE and r.levanta<=20)
def corr(q,b,n):
    with T(2) as ex:return list(ex.map(lambda i:R.correr(lib,q,2,l,R.variado(b+i,par,c),b+i),range(n)))
for f in (1,.97,.94,.91,.88,.85,.8,.75,.7):
    q=dict(p,a_lat=p["a_lat"]*f*f,v_max=p["v_max"]*f,a_freno=p["a_freno"]*f)
    if sum(map(bien,corr(q,2*10**8,300)))==300:break
rs=corr(q,3*10**8,1000);t=[r.tiempo for r in rs if r.completo]
print("RES",c,par,"margen",f,"completan",len(t),"ok",sum(map(bien,rs)),"prom",round(np.mean(t),2),"peor",round(max(t),2),"vmax",round(np.mean([r.v_max for r in rs]),2),{k:round(q[k],3) for k in O.RANGO_MEM},flush=True)
json.dump({"reconocimiento":l,"rapida":q},open(f"top_{c}_{par}.json","w"))
