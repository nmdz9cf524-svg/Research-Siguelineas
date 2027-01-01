"""Banco de comparación del rediseño ultraligero: mismos supuestos realistas para todos los diseños.

Motores (a la salida de la caja, a 6 V). Se separa el roce constante del par eléctrico:
  i = V/R - ke*w/R ;  par = eta*(kt*i - kt*i_vacio)
ProFast 12 V: hoja JSumo 1.2 A trabado, 0.15 A y 5900 rpm en vacío a 12 V. eta 0.88 SUPUESTA (favorece al motor actual).
HPCB 10:1 6 V: Pololu 3061 publica 1.5 A, 0.15 A, 3300 rpm y 0.17 kg cm (extrapolado): eta sale 0.79.
Inercias J: SUPUESTAS (ver README).
"""
import json, os, re, sys
AQ = os.path.dirname(os.path.abspath(__file__)); SIM = os.path.join(AQ, '..', 'sim')
sys.path.insert(0, SIM)
G = 9.81

def motor(V, Is, I0, rpm, eta):
    R = V / Is; ke = (V - I0 * R) / (rpm * 3.14159265 / 30)
    return dict(R=R, ke=ke, w6=6 / ke, i6=6 / R, par=eta * ke * 6 / R, roce=eta * ke * I0)

MOTORES = {
    'profast': dict(motor(12, 1.2, .15, 5900, .88), J=5.9e-6, g=28),
    'hpcb10': dict(motor(6, 1.5, .15, 3300, .79), J=3.5e-6, g=9.5),
}
# Batería "central": 7.6 V con la turbina encendida (7.45 a 7.75) y 60 mohm para la corriente de los motores. SUPUESTO.
V_CENTRAL, V_DISP, R_BAT = 7.6, .15, .06
EMPUJE84 = 2.157          # N a 8.4 V; 220 g a 7.4 V en el modelo, baja con V^2

def preparar(d, pistas=('reto:150',), extra=''):
    """d: masa com altura inercia loca via ancho mu mu_loca com_turbina sensor motor  -> simulador compilado"""
    m = MOTORES[d['motor']]; rad = d.get('radio', .010); w6, par = m['w6'], m['par']
    empuje = EMPUJE84 * (V_CENTRAL / 8.4) ** 2
    nl = (d['masa'] * G * d['com'] + .85 * empuje * d['com_turbina']) / d['loca']
    agarre = .9 * (d['masa'] * G + .85 * empuje - nl) / d['masa']
    xi, yi = d.get('imu', (.086, .014))
    D = dict(SL_XLINE16=1, PISTA_COMUN=1, SL_REGLETA16=1, SIN_REVERSA=1, PWM_LLENO=1, SALIDA=.20, V_SUPUESTA='7.6f', V_MOTOR='7.6f',
             R_MOTOR=f"{m['R']:.2f}f", VIA=f"{d['via']:.3f}f", V_POR_MS=f"{6 / (w6 * rad):.3f}f",
             T_MOTOR=f"{(d['masa'] * rad**2 + 2 * m['J']) * w6 / (2 * par):.3f}f", A_AGARRE=f"{1.25 * agarre:.1f}f", X_ADEL='0.005f',
             BRAZO=f"{d['sensor']:.3f}f", X_IMU=f'{xi:.3f}f', Y_IMU=f'{yi:.3f}f',
             W0_6V=f'{w6:.1f}', I0_6V=f"{m['i6']:.3f}", J_RUEDA=f"{d.get('J', m['J']):.3g}", ROCE=f"{m['roce']:.5f}", R_BAT=R_BAT)
    if d.get('atasco'): D |= dict(ATASCO_CLARO=f"{d['atasco'][0]:.2f}f", ATASCO_DUDA=f"{d['atasco'][1]:.2f}f")
    os.environ['DEFS'] = ' '.join(f'-D{k}={v}' for k, v in D.items()) + ' ' + extra
    for k in ('LLENA', 'FIJO', 'VOLT'): os.environ.pop(k, None)
    os.chdir(SIM)
    import robot as R
    d = d | json.loads(os.environ.get('DX', '{}'))      # sensibilidad: cambia el robot, no lo que el programa cree de él
    empuje *= d.get('f_empuje', 1)
    R.CUERPOS['ul'] = {k: d[k] for k in 'masa com altura inercia loca via ancho mu mu_loca com_turbina sensor'.split()} | dict(radio=rad, empuje=empuje)
    return R, [(q, *R.cargar(q)) for q in pistas], par * d.get('f_par', 1)

def vuelta(R, lib, p, par, i, malo, dv=0):
    r = (R.duro if malo else R.variado)(i, par, 'ul')
    v = (V_CENTRAL + dv) * (1 + V_DISP / V_CENTRAL * (2 * ((i * 7919) % 1000) / 1000 - 1)) * (r.volt / 6)   # en 'malo' r.volt ya trae la batería baja
    r.empuje *= ((V_CENTRAL + dv + V_DISP * (2 * ((i * 7919) % 1000) / 1000 - 1)) / V_CENTRAL) ** 2
    r.volt = v
    return R.correr(lib, p, 3, None, r, i % 9973 + 1)
