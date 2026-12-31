import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import lib
import numpy as np, ctypes as C
COL="t s x y th u v w dist vizq vder wizq wder iizq ider desl_i desl_d Ni Nd Nl ax ay uso_i uso_d v_est v_meta k_freno w_ref e de k_guia giro cizq cder hueco perdida turbina P I D agarre".split()
def vuelta(l,R,p,rob,sem,filas=40000):
    b=np.zeros((filas,len(COL)));l.sim_detalle.argtypes=[C.POINTER(C.c_double),C.c_int];l.sim_detalle(b.ctypes.data_as(C.POINTER(C.c_double)),filas)
    r=R.correr(l,p,3,None,rob,sem);n=l.sim_detalle_n();l.sim_detalle(None,0);return r,{c:b[:n,i] for i,c in enumerate(COL)}
def nominal(R,**k):
    d=dict(R.CUERPOS['siguetetas']);v=k.pop('volt',7.4);d.update(par=lib.PAR,volt=v,desajuste=0,ruido=.03);d['empuje']*=(v/8.4)**2;d.update(k);return R.nominal(**d)
