# Limites en regimen permanente con el MISMO modelo de llantas y motores del simulador (sim.c)
import numpy as np
from scipy.optimize import least_squares
B=dict(m=.2581,I=.00112,com=.0211,loca=.165,mu=.9,mul=.05,F=2.157*(7.4/8.4)**2,ct=.038,h=.0137,par=.0085,V=7.4,R=.010,b=.185,an=.04,fal=.15,muf=.35,W6=308.9,pwm=.95)
def fz(x,u,k,c,a=0):
    sl,sr,lat=x;w=u*k;P=c['m']*9.81;NF=c['fal']*c['F'];F=c['F']-NF
    nc=max(0,(P*c['com']+F*c['ct']-c['m']*a*c['h'])/c['loca']);dn=c['m']*u*w*c['h']/c['b'];nl=max(0,.5*(P+F-nc)-dn);nr=max(0,.5*(P+F-nc)+dn)
    V0=.03+.05*abs(u);XL=XR=YT=MZ=0
    for j in(-1,0,1):
        o=j*c['an']/3;yl=c['b']/2+o;yr=-c['b']/2+o
        s1=sl-w*o;s2=sr-w*o;h1=np.hypot(s1,lat);h2=np.hypot(s2,lat)      # sl = u-w*b/2-ol*R
        f1=-c['mu']*nl/3*np.tanh(h1/V0)/(h1+1e-9);f2=-c['mu']*nr/3*np.tanh(h2/V0)/(h2+1e-9)
        XL+=f1*s1;XR+=f2*s2;YT+=(f1+f2)*lat;MZ-=f1*s1*yl+f2*s2*yr
    v=lat+w*c['com'];br=c['loca']-c['com'];lc=v+w*br;hc=np.hypot(u,lc);fc=-c['mul']*nc*np.tanh(hc/V0)/(hc+1e-9)
    bf=c['ct']-c['com'];lf=v+w*bf;hf=np.hypot(u,lf);fr=-c['muf']*NF*np.tanh(hf/.05)/(hf+1e-9)
    X=XL+XR+fc*u+fr*u;Y=YT+fc*lc+fr*lf;M=MZ-YT*c['com']+fc*lc*br+fr*lf*bf-c['muf']*NF*.035*np.tanh(w*.035/.05)
    ol=(u-w*c['b']/2-sl)/c['R'];or_=(u+w*c['b']/2-sr)/c['R']
    return np.array([X+c['m']*v*w-c['m']*a,Y-c['m']*u*w,M/.05]),XL,XR,ol,or_,nl,nr
def volt(T,om,c): return 6*(T/c['par']+om/c['W6'])          # V que pide un par y una velocidad
def eq(u,k,c,a=0):
    best=None
    for g in([0,0,0],[-.05,-.05,-.05],[.1,-.1,-.05],[.1,-.2,-.15]):
        r=least_squares(lambda x:fz(x,u,k,c,a)[0],g,x_scale=.05)
        if best is None or r.cost<best.cost:best=r
    f,XL,XR,ol,or_,nl,nr=fz(best.x,u,k,c,a)
    ok=np.abs(f).max()<2e-3
    return ok,volt(XL*c['R'],ol,c),volt(XR*c['R'],or_,c),best.x,XL,XR,nl,nr,ol,or_
def vmax(k,c,solo=None):
    lo,hi,why=.2,8,''
    for _ in range(26):
        u=.5*(lo+hi);ok,a,b,*_r=eq(u,k,c);lim=c['pwm']*c['V']
        e=max(abs(a),abs(b))<=lim
        if ok and (e or solo=='agarre'):lo=u
        else:hi=u;why='agarre' if not ok else 'voltaje'
    return lo,why
if __name__=='__main__':
    c=B;P=c['m']*9.81
    print('empuje de arranque total N',2*c['par']*c['pwm']*c['V']/6/c['R'],'vacio m/s',c['pwm']*c['V']/6*c['W6']*c['R'])
    print('recta: v max sostenida',vmax(1e-9,c))
    for R in(.15,.20,.30,.40,1.):
        v,w=vmax(1/R,c);va,_=vmax(1/R,c,'agarre');r=eq(v,1/R,c);print(R,'v',round(v,2),w,'solo agarre',round(va,2),'V',round(r[1],2),round(r[2],2),'desliz lat',round(r[3][2],3),'a_lat',round(v*v/R,1),'w rueda ext rpm',round(r[9]*9.549),'eje-lateral')
    for V in(7.4,8.4,8.06,7.2):
        d=dict(B,V=V,F=2.157*(V/8.4)**2);print('V',V,[ (round(vmax(1/R,d)[0],2),vmax(1/R,d)[1]) for R in(.15,.2)],round(vmax(1e-9,d)[0],2))
