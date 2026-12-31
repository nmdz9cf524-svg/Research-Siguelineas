# sens.py i n : reparte las variantes
import sys,os,json,re;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import lib
from robots import ROBOTS
A=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/../resultados/ajustes_robot_siguetetas_equipo.json'))
def f(x,n=4):return f'{x:.{n}f}f'
b=ROBOTS['siguetetas']['c'];vp,tm=1.942,float(b['T_MOTOR'][:-1])
V=[('base',{}, {}, {}),
('Voltaje de bateria +10%',{},dict(volt=1.1,empuje=1.21),{}),('Voltaje de bateria -10%',{},dict(volt=.9,empuje=.81),{}),
('Solo motores +10% V',dict(V_MOTOR='8.14f',V_SUPUESTA='8.36f'),dict(volt=1.1),{}),
('Motores a 12 V (elevador)',dict(V_MOTOR='12.0f',V_SUPUESTA='12.0f'),dict(volt_fijo=12.),{}),
('PWM 100% en vez de 95%',dict(PWM_MAX='1.0',V_MOTOR='7.6f'),{},{}),('PWM 80%',dict(PWM_MAX='0.80',V_MOTOR='6.08f'),{},{}),
('Torque del motor +16%',{},dict(par=1.16),{}),('Torque del motor -15%',{},dict(par=.85),{}),
('Reduccion 12:1 -> 14.4:1',dict(V_POR_MS=f(vp*1.2),T_MOTOR=f(tm/1.44),W0_6V='257.4'),dict(par=1.2),{}),
('Reduccion 12:1 -> 10:1',dict(V_POR_MS=f(vp/1.2),T_MOTOR=f(tm*1.44),W0_6V='370.7'),dict(par=1/1.2),{}),
('Rueda 20 -> 22 mm',dict(V_POR_MS=f(vp/1.1),T_MOTOR=f(tm*1.21)),dict(radio=1.1),{}),('Rueda 20 -> 18 mm',dict(V_POR_MS=f(vp/.9),T_MOTOR=f(tm*.81)),dict(radio=.9),{}),
('Masa -10%',dict(T_MOTOR=f(tm*.9)),dict(masa=.9,inercia=.9),{}),('Masa +10%',dict(T_MOTOR=f(tm*1.1)),dict(masa=1.1,inercia=1.1),{}),
('Inercia -20%',{},dict(inercia=.8),{}),('Inercia +20%',{},dict(inercia=1.2),{}),
('Friccion 0.9 -> 1.1',{},dict(mu=1.1/.9),{}),('Friccion 0.9 -> 0.7',{},dict(mu=.7/.9),{}),
('Succion 220 -> 330 g',{},dict(empuje=1.5),{}),('Succion 220 -> 500 g',{},dict(empuje=2.273),{}),('Succion 220 -> 110 g',{},dict(empuje=.5),{}),
('Ruedas a 160 mm',dict(VIA='0.160f'),dict(via=160/185),{}),('Ruedas a 210 mm',dict(VIA='0.210f'),dict(via=210/185),{}),
('Regleta a 138 mm',dict(BRAZO='0.138f'),dict(sensor=138/152),{}),('Regleta a 165 mm',dict(BRAZO='0.165f'),dict(sensor=165/152),{}),
('Llanta 40 -> 25 mm de largo',{},dict(ancho=.625),{}),('Centro de masa 10 mm atras',{},dict(com=11.1/21.1),{}),
('Ganancia ke +30%',{},{},dict(ke=1.3)),('Ganancia ke -30%',{},{},dict(ke=.7)),('Ganancia kw +30%',{},{},dict(kw=1.3)),('Ganancia kw -30%',{},{},dict(kw=.7)),
('Freno a_freno x2',{},{},dict(a_freno=2)),('Freno a_freno x0.5',{},{},dict(a_freno=.5)),('Aceleracion pedida 60 -> 20',{},{},dict(a_acel=1/3)),
('Caida electrica 5% (DRV8874, cables y bateria)',{},dict(volt=.95,empuje=.95),{}),
('Centro de masa 8 mm atras y llanta de 25 mm',{},dict(com=13.1/21.1,ancho=.625),{}),
('Masa -20%',dict(T_MOTOR=f(tm*.8)),dict(masa=.8,inercia=.8),{}),
('Roce del faldon a la mitad',{},dict(mu_faldon=.5),{}),
('12 V + 500 g',dict(V_MOTOR='12.0f',V_SUPUESTA='12.0f'),dict(volt_fijo=12.,empuje=2.273),{}),
]
def defs(x):
    lib.prep('-DSIN_REVERSA=1');d=os.environ['DEFS']
    for k,v in x.items(): d=re.sub(rf'-D{k}=\S+','',d)+f' -D{k}={v}'
    os.environ['DEFS']=d
if __name__=='__main__':
    import robot as R
    from collections import Counter
    N=int(os.environ.get('NV',60));CAP=[1.3,1.5,A['v_max'],1.85,2.05,2.3];out=[]
    for j,(n,dx,rx,px) in enumerate(V):
        if j%int(sys.argv[2])!=int(sys.argv[1]):continue
        defs(dx);l,L=R.cargar('reto:110');tab=[]
        for c in CAP:
            p=dict(A,v_max=c)
            for k,v in px.items():p[k]*=v
            o=[]
            for i in range(N):
                r=(R.duro if i%2 else R.variado)(77*10**7+i,lib.PAR,'siguetetas')
                for k,v in rx.items():
                    if k=='volt_fijo':r.volt=v
                    else:setattr(r,k,getattr(r,k)*v)
                o.append(R.correr(l,p,3,None,r,i+11))
            k=[r for r in o if r.completo];m=max(1,len(k))
            tab.append((c,len(k),sum(r.tiempo for r in k)/m,sum(r.v_max for r in k)/m,Counter(round(r.avance*L,1) for r in o if not r.completo).most_common(2)))
        out.append((n,tab));print(n,[(a,b,round(t,2),round(v,2)) for a,b,t,v,_ in tab],flush=True)
        json.dump(out,open(os.path.dirname(os.path.abspath(__file__))+f'/sens_{sys.argv[1]}.json','w'))
