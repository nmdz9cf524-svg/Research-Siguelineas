"""Dibuja las dos pistas a escala real (SVG en milímetros) y revisa medidas. Uso: python3 generar.py"""
from math import hypot, atan2, tan, acos, pi, cos, sin
from pathlib import Path
AQUI = Path(__file__).parent
ANCHO, ALTO, LINEA = 4.0, 2.5, 0.019          # metros
# x, y, radio de la curva
SENCILLA = [(.3,.3,.35),(3.7,.3,.35),(3.7,2.2,.4),(2.9,2.2,.4),(2.9,1.25,.25),(1.2,1.25,.3),(1.2,2.2,.4),(2.1,2.2,.4),
            (2.1,.75,.15),(.7,.75,.2),(.7,2.2,.2),(.3,2.2,.2)]
TRIANGULO = [(3.7,.95,0),(3.4,1.25,0),(3.7,1.55,0)]
COMPLICADA = SENCILLA[:2] + TRIANGULO + SENCILLA[2:]


def puntos(P, ds=.005):
    q, n = [], len(P)
    for k in range(n):
        (ax,ay,_),(bx,by,r),(cx,cy,_) = P[k-1], P[k], P[(k+1)%n]
        u = ((ax-bx),(ay-by)); L = hypot(*u); u = (u[0]/L,u[1]/L)
        w = ((cx-bx),(cy-by)); M = hypot(*w); w = (w[0]/M,w[1]/M)
        if not r: q.append((bx,by)); continue
        ang = acos(u[0]*w[0]+u[1]*w[1]); d = r/tan(ang/2)
        s,e = (bx+u[0]*d,by+u[1]*d),(bx+w[0]*d,by+w[1]*d)
        b = (u[0]+w[0],u[1]+w[1]); h = hypot(*b); R = r/sin(ang/2); c = (bx+b[0]/h*R,by+b[1]/h*R)
        a0 = atan2(s[1]-c[1],s[0]-c[0]); da = (atan2(e[1]-c[1],e[0]-c[0])-a0+pi)%(2*pi)-pi
        m = max(2,int(abs(da)*r/ds)); q += [(c[0]+r*cos(a0+da*j/m),c[1]+r*sin(a0+da*j/m)) for j in range(m+1)]
    f = []
    for k in range(len(q)):
        (x0,y0),(x1,y1) = q[k], q[(k+1)%len(q)]; L = hypot(x1-x0,y1-y0); m = max(1,round(L/ds))
        f += [(x0+(x1-x0)*j/m,y0+(y1-y0)*j/m) for j in range(m)]
    return f


def revisa(nombre, P):
    f = puntos(P); n = len(f); d = [hypot(f[k][0]-f[k-1][0],f[k][1]-f[k-1][1]) for k in range(n)]; T = sum(d); s = [0]
    for k in range(1,n): s.append(s[-1]+d[k])
    X = (2.1,1.25); sep = 9
    for i in range(0,n,3):
        for j in range(i+3,n,3):
            a = min(s[j]-s[i],T-s[j]+s[i])
            if a > .7 and hypot(f[i][0]-X[0],f[i][1]-X[1]) > .4 and hypot(f[j][0]-X[0],f[j][1]-X[1]) > .4:
                sep = min(sep,hypot(f[i][0]-f[j][0],f[i][1]-f[j][1]))
    borde = min(min(x,y,ANCHO-x,ALTO-y) for x,y in f)
    print(f"{nombre}: largo {T:.1f} m, radio mínimo {min(r for *_,r in P if r)*100:.0f} cm, separación mínima {sep*100:.0f} cm, al borde {borde*100:.0f} cm")


def dibuja(archivo, P, extra):
    y = lambda v: (ALTO-v)*1000
    linea = lambda x0,y0,x1,y1,c="#111",g=19: f'<line x1="{x0*1000:.1f}" y1="{y(y0):.1f}" x2="{x1*1000:.1f}" y2="{y(y1):.1f}" stroke="{c}" stroke-width="{g}"/>'
    d = "M" + " L".join(f"{a*1000:.1f},{y(b):.1f}" for a,b in puntos(P)) + "Z"
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="4000mm" height="2500mm" viewBox="0 0 4000 2500"><rect width="4000" height="2500" fill="#fff"/>',
         f'<path d="{d}" fill="none" stroke="#111" stroke-width="19" stroke-linejoin="miter"/>']
    if extra:
        o += [f'<rect x="1300" y="{y(.42)}" width="700" height="240" fill="#111"/>', linea(1.3,.3,2.0,.3,"#fff")]           # tramo con colores al revés
        o += [linea(1.05+.1*k,.75,1.10+.1*k,.75,"#fff",23) for k in range(8)]                                                    # punteada
        o += [linea(2.7,.15,2.7,.45)]                                                                                               # cruce falso
        o += [f'<path d="M700,{y(1.2)} H1000 V{y(1.5)} H700" fill="none" stroke="#111" stroke-width="19"/>']                       # cuadrado
    o += [linea(.95,.36,.95,.42), linea(.95,.24,.95,.18), '</svg>']                                                                    # salida y meta
    (AQUI/archivo).write_text("\n".join(o))


if __name__ == "__main__":
    revisa("Sencilla", SENCILLA); revisa("Complicada", COMPLICADA)
    dibuja("pista_sencilla.svg", SENCILLA, False); dibuja("pista_complicada.svg", COMPLICADA, True)
