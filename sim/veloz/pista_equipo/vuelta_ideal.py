# Vuelta ideal: velocidad limite en cada curva + aceleracion y frenado al limite del motor y la llanta. Las esquinas de 90 se cuentan como parte del arco (optimista).
import sys,os;AQ=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[AQ,AQ+'/../sim']
from limites import *;import pista
def amax(v,c,s=1):
    lim=c['pwm']*c['V'];P=c['m']*9.81;F=c['F']*(1-c['fal']);nc=(P*c['com']+F*c['ct'])/c['loca'];N=P+F-nc
    rozo=c['mul']*nc+c['muf']*c['fal']*c['F'];T=c['par']*(lim/6-s*v/c['R']/c['W6'])/c['R']*2
    return (min(T,.97*c['mu']*N)-s*rozo)/c['m'] if s>0 else (min(T,.97*c['mu']*N)+rozo)/c['m']
def vuelta(c,z=110):
    tr=pista.reto(z)[3];ds=.005;lim=[];vc={R:vmax(1/R,c)[0] for R in(.15,.2)};S=[]
    for t,L,R,s0 in tr:
        if t!='esquina':S+=[9. if t=='recta' else vc[round(abs(R),2)]]*int(round(L/ds))
    v=np.array(S);n=len(v);v[0]=.05
    f=v.copy()
    for i in range(1,n):f[i]=min(v[i],np.sqrt(f[i-1]**2+2*ds*max(0,amax(f[i-1],c))))
    for i in range(n-2,-1,-1):f[i]=min(f[i],np.sqrt(f[i+1]**2+2*ds*amax(f[i+1],c,-1)))
    return (ds/np.maximum(f,.05)).sum(),f.max(),vc,f
if __name__=='__main__':
    t,vm,vc,f=vuelta(B);print('base',round(t,2),round(vm,2),vc,'150:',[round(x,2) for x in vuelta(B,150)[:2]],'amax 1.2 m/s',amax(1.2,B),'freno',amax(1.6,B,-1))
    X=[('V +10%',dict(V=8.14,F=B['F']*1.21)),('V -10%',dict(V=6.66,F=B['F']*.81)),('solo motores +10% V',dict(V=8.14)),('motores 12 V',dict(V=12.)),('PWM 100%',dict(pwm=1.)),('PWM 80%',dict(pwm=.8)),
    ('torque +16%',dict(par=.0085*1.16)),('torque -15%',dict(par=.0085*.85)),('red 14.4',dict(par=.0085*1.2,W6=308.9/1.2)),('red 10',dict(par=.0085/1.2,W6=308.9*1.2)),('rueda 22',dict(R=.011)),('rueda 18',dict(R=.009)),
    ('masa -10%',dict(m=.2323)),('masa +10%',dict(m=.2839)),('mu 1.1',dict(mu=1.1)),('mu .7',dict(mu=.7)),('suc x1.5',dict(F=B['F']*1.5)),('suc 500',dict(F=B['F']*2.273)),('suc x.5',dict(F=B['F']*.5)),('suc 220 real',dict(F=2.157)),
    ('via 160',dict(b=.16)),('via 210',dict(b=.21)),('llanta 25',dict(an=.025)),('com -10mm',dict(com=.0111)),('12V+500g',dict(V=12.,F=2.157*2.273)),('2S llena 8.06',dict(V=8.06,F=2.157*(8.06/8.4)**2))]
    for n,d in X:
        a,b,c,_=vuelta(dict(B,**d));print(f"{n:20s} t {a:.2f} vpico {b:.2f} R15 {c[.15]:.2f} R20 {c[.2]:.2f}")
