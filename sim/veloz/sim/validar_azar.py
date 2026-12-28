"""Prueba el control sin memoria: 1000 vueltas en la pista de la foto y 30 pistas al azar que no se usaron para ajustar.
Uso: python3 validar_azar.py <r20|r40|base>, con las mismas DEFS de correr_azar.sh (base: sin DEFS)."""
import sys,json;sys.path.insert(0,'.')
import robot as R,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
c=sys.argv[1];par=.022 if c=='base' else .0167;p=json.load(open(f'../resultados/sin_memoria_{c}.json'));out={}
with T(2) as ex:
    for f,n in (('foto',1000),('dificil',200)):
        lib,L=R.cargar(f);rs=list(ex.map(lambda i:R.correr(lib,p,0,None,R.variado(8*10**8+i,par,c),i+11),range(n)))
        t=[r.tiempo for r in rs if r.completo];out[f]=dict(largo_m=round(L,2),probados=n,completan=len(t),promedio_s=round(np.mean(t),2),peor_s=round(max(t),2));print(c,f,out[f],flush=True)
    tot=0;v=[];mal=[]
    for s in range(100,130):
        lib,L=R.cargar(s);rs=list(ex.map(lambda i:R.correr(lib,p,0,None,R.variado(9*10**8+i,par,c),i+11),range(20)))
        k=sum(r.completo for r in rs);tot+=k;v+=[L/r.tiempo for r in rs if r.completo]
        if k<20:mal.append((s,k))
    out['azar']=dict(pistas=30,vueltas=600,completan=tot,velocidad_m_s=round(float(np.mean(v)),2),con_fallas=mal);print(c,out['azar'],flush=True)
json.dump(out,open(f'../resultados/validacion_{c}.json','w'),indent=1)
