# validar_todo.py a|b1|b2|b2_14k|b2_e|siguetetas ajustes.json grupos desde hasta vueltas [fallas.json] : pruebas en paralelo. X= opciones extra al compilar, N= procesos
# todo = la pista más complicada: figuras que se rodean y que estorban, tramos blancos, punteadas y cruces
# ejemplo: python3 validar_todo.py a ../resultados/ajustes_robot_a.json todo 1200 1700 2
# grupos: foto dificil azar recta curva fig figinv (o fig:rombo, figinv:rombo)
import sys,json,os,collections,zlib;sys.path.insert(0,'.')
from robots import ROBOTS,entorno
k=sys.argv[1];e=entorno(k);e['DEFS']+=' '+os.environ.get('X','');os.environ.update(e)
import robot as R,pista,_ctypes
from multiprocessing import Pool
c,par=ROBOTS[k]['cuerpo'],ROBOTS[k]['par'];p=json.load(open(sys.argv[2]));p.update(json.loads(os.environ.get('P','{}')))
CL='circulo cuadrado rombo triangulo triangulo_al_reves hexagono'.split()
def pistas(g,a,b):
    if g in('foto','dificil'):return[(g,g,s) for s in range(a,b)]       # misma pista, otros robots
    if g=='azar':return[(g,str(s),s) for s in range(a,b)]
    if g=='todo':return[(g,f'fig:inv:foto:{1000+s if s%2 else s}:{s}',s) for s in range(a,b)]   # figuras que se rodean y que estorban, blancos, punteadas y cruces
    if g=='sencilla':return[(g,g,s) for s in range(a,b)]
    if g=='abierta':return[(g,f'abierta:{s}',s) for s in range(a,b)]  # curvas de 40 a 60 cm, 6.0 x 3.5 m
    if g=='vel':return[(g,f'vel:{s}',s) for s in range(a,b)]         # pistas comunes de velocista: de 0 a 2 cruces y nada más
    if g=='recta':return[(g,f'inv:foto:{1000+s}',s) for s in range(a,b)]
    if g=='curva':return[(g,f'inv:foto:{s}',s) for s in range(a,b)]
    g,_,cl=g.partition(':');o=[]
    for s in range(a,b):
        for x in([cl] if cl else CL):o.append((f'{g}:{x}',f'fig:foto:{s},{x}' if g=='fig' else f'fig:inv:foto:{1000+s}:{s},{x}',s))
    return o
def f(z):
    g,q,s=z;lib,L=R.cargar(int(q) if q.isdigit() else q);h=pista.preparar_figuras(q)[3] if q[:3]=='fig' else [];o=[]
    for nom,v in(('nor',R.variado),('mal',R.duro)):
        for i in range(n):
            h0=zlib.crc32(q.encode())%9000 if s>=1100 else 0;sr=6*10**8+100*s+i+10**6*h0;r=R.correr(lib,p,3,None,v(sr,par,c),i+11+h0);d=''
            if not r.completo:
                x=r.avance*L;d=f'{x:.2f}m m{r.motivo}'
                if h:
                    w=min(h,key=lambda w:abs(x-w['s']))
                    if abs(x-w['s'])<.6:d+=f" {w['forma']} {w['lado']:.2f} d{x-w['s']:+.2f}"
            o.append((g,q,nom,i,int(r.completo),round(r.tiempo,3),d))
    lib.sim_libera();_ctypes.dlclose(lib._handle)
    return o
if __name__=='__main__':
    a,b,n=map(int,sys.argv[4:7]);T=[t for g in sys.argv[3].split(',') for t in pistas(g,a,b)]
    with Pool(int(os.environ.get('N','4'))) as P:o=sum(P.imap_unordered(f,T,1),[])
    G=collections.OrderedDict()
    for x in o:G.setdefault((x[0],x[2]),[]).append(x)
    for (g,m),z in sorted(G.items()):
        b=[x[5] for x in z if x[4]]
        if not os.environ.get('CORTO'):print(f'{g:28s}{m} {len(b)}/{len(z)} {sum(b)/max(1,len(b)):.2f}s')
    b=[x[5] for x in o if x[4]];print('TOTAL',len(b),'/',len(o),f'{sum(b)/max(1,len(b)):.2f}s')
    if len(sys.argv)>7:json.dump([x for x in o if not x[4]],open(sys.argv[7],'w'))
    else:
        for x in o:
            if not x[4]:print(*x)
