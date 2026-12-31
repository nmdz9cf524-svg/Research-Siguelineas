# opt.py nombre segundos semilla inicio.json : minimiza el tiempo de vuelta en la pista del equipo (dos lecturas de la cota de 150)
import sys,os,json,time,re;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import lib
D=os.path.dirname(os.path.abspath(__file__));nom,SEG,SEM,INI=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
BR=float(os.environ.get('BRAZO_MM',152))/1000;PIDC='SL_PID' in os.environ.get('X','')
lib.prep('-DSIN_REVERSA=1 '+os.environ.get('X',''));os.environ['DEFS']=re.sub(r'-DBRAZO=\S+',f'-DBRAZO={BR}f',os.environ['DEFS'])
# CARGA=1: bateria recien cargada (7.9 a 8.06 V con carga) y PWM completo al empujar. USADA=1: mismos ajustes con la bateria entre 7.2 y 8.06 V.
CARGA=os.environ.get('CARGA')
if CARGA:
    for k_ in('V_SUPUESTA','V_MOTOR'):os.environ['DEFS']=re.sub(rf'-D{k_}=\S+',f'-D{k_}=8.0f',os.environ['DEFS'])
    os.environ['DEFS']+=' -DPWM_LLENO'
import robot as R,numpy as np,cma
C=dict(R.CUERPOS['siguetetas'],sensor=BR);C.update(json.loads(os.environ.get('CU','{}')));R.CUERPOS['sx']=C
N="ce t_k t_h cd v_h a_lat a_acel a_freno v_max kv filtro wg vg2 vb2 rp".split()+(["kp","adelanto","kd"] if PIDC else "ke kde kw kg kq ka t_g".split())
if os.environ.get('REC'):N+='v_r d_r g_r e_r'.split()
TOPE=dict(v_max=3.6,v_h=3.6,v_r=3.6,g_r=60,a_lat=60,a_acel=100,a_freno=150,kv=20,kg=1.,wg=25,rp=1.)
PIS=os.environ.get('PIS','reto:110,reto:150').split(',');LB=[R.cargar(q) for q in PIS]
ini=json.load(open(INI))
if PIDC and not ini.get('kp'):ini.update(kp=.1,adelanto=.04,kd=.035,filtro=.007)
def dic(z):
    p=dict(ini)
    for n,v in zip(N,z):p[n]=float(min(max(ini[n],1e-4)*np.exp(v),TOPE.get(n,1e9)))
    return p
def lap(l,p,i,duro):
    r=(R.duro if duro else R.variado)(i,lib.PAR,'sx')
    if CARGA and 'USADA' not in os.environ:v=8.4*(.94+.02*((i*7919)%1000)/1000);r.empuje*=(v/r.volt)**2;r.volt=v
    return R.correr(l,p,3,None,r,i%9973+1)
def ev(z,g):
    p=dic(z);o=[]
    for k,(l,L) in enumerate(LB):
        for j in range(4):
            r=lap(l,p,10**6*(SEM+1)+1000*g+10*k+j,j&1);o.append(r.tiempo if r.completo else 14+30*(1-.5*max(0,r.avance)))
    return np.mean(o)
if __name__=='__main__':
    es=cma.CMAEvolutionStrategy([0]*len(N),float(os.environ.get('SIG','.3')),dict(popsize=18,verbose=-9,seed=SEM));t0=time.time();g=0
    while time.time()-t0<SEG:
        z=es.ask();es.tell(z,[ev(x,g) for x in z]);g+=1
        if g%5==0:print(g,round(time.time()-t0),round(ev(es.mean,g+10**5),2),round(es.sigma,3),flush=True);json.dump(dic(es.mean),open(f'{D}/op_{nom}.json','w'),indent=1)
    json.dump(dic(es.mean),open(f'{D}/op_{nom}.json','w'),indent=1)
