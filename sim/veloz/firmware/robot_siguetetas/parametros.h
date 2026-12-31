/* ROBOT SIGUETETAS. No usar en el otro robot: cambian la batería y los motores.
 * Generado por sim/exportar.py. No editar a mano. */
#ifndef PARAMETROS_H
#define PARAMETROS_H
#define ROBOT "SIGUETETAS"
#define SL_REGLETA16
#define SL_XLINE16 1
#define PISTA_COMUN 1
#define R_MOTOR 10.0f
#define VIA 0.185f
#define V_POR_MS 1.942f
#define V_MOTOR 7.4f
#define T_MOTOR 0.469f
#define A_AGARRE 16.0f
#define X_ADEL 0.005f
#define BRAZO 0.152f
#define X_IMU 0.086f
#define Y_IMU 0.014f
#define V_LLENA 8.4f
#define V_SUPUESTA 7.6f
#define T_ARRANQUE 20
#define T_BATERIA 45
#define V_TURBINA 7.4f
#define ARRANQUE_IR 1
/* PISTA_ABIERTA 1: solo si TODAS las curvas tienen 40 cm de radio o más. En una pista común se sale. */
/* PISTA_EQUIPO 1: la pista acotada del equipo (curvas de 15 y 20 cm, dos esquinas de 90 grados, huecos de 2 cm). No sirve con barras ni figuras. */
#ifndef PISTA_EQUIPO
#define PISTA_EQUIPO 0
#endif
#ifndef PISTA_ABIERTA
#define PISTA_ABIERTA 0
#endif
#if PISTA_ABIERTA
#define SL_PARAMETROS { \
  0.000000f, /* kp */ \
  0.000000f, /* kd */ \
  0.144914f, /* filtro */ \
  1.000000f, /* v_recta */ \
  1.000000f, /* v_curva */ \
  10.000000f, /* e_freno */ \
  0.300000f, /* t_acel */ \
  1.000000f, /* turbina */ \
  40.000000f, /* a_lat */ \
  16.967233f, /* a_acel */ \
  78.648950f, /* a_freno */ \
  2.284444f, /* v_max */ \
  13.938047f, /* kv */ \
  0.000000f, /* adelanto */ \
  0.000000f, /* giro */ \
  0.000000f, /* ad_giro */ \
  0.102668f, /* ke */ \
  0.004476f, /* kde */ \
  4.854850f, /* kw */ \
  0.151088f, /* ce */ \
  0.063670f, /* t_k */ \
  0.008061f, /* t_h */ \
  0.010907f, /* cd */ \
  1.614514f, /* v_h */ \
  0.043354f, /* kg */ \
  0.080617f, /* kq */ \
  0.001344f, /* ka */ \
  0.000664f, /* t_g */ \
  30.000000f, /* wg */ \
  -0.390327f, /* vg */ \
  1.438811f, /* vb */ \
  1.766990f, /* v_r */ \
  1.234026f, /* d_r */ \
  15.188405f, /* g_r */ \
  1.039194f, /* e_r */ \
  0.339110f, /* rp */ \
  0.513131f, /* v_at */ \
  0.083889f, /* x_g */ \
  0.324272f, /* vb2 */ \
  0.135501f, /* vg2 */ \
  0.309581f, /* vf */ \
}
#elif PISTA_EQUIPO
#define SIN_REVERSA 1   /* en las esquinas de 90 grados gira avanzando */
#define PWM_LLENO       /* 100 % de PWM al empujar, 95 % al frenar */
#undef BRAZO
#define BRAZO 0.165f    /* regleta a 165 mm del eje, con tubos de 87 mm */
#undef V_SUPUESTA
#define V_SUPUESTA 8.0f /* bateria recien cargada */
#undef V_MOTOR
#define V_MOTOR 8.0f
#define SL_PARAMETROS { \
  0.000000f, /* kp */ \
  0.000000f, /* kd */ \
  0.102325f, /* filtro */ \
  1.000000f, /* v_recta */ \
  1.000000f, /* v_curva */ \
  10.000000f, /* e_freno */ \
  0.300000f, /* t_acel */ \
  1.000000f, /* turbina */ \
  27.972880f, /* a_lat */ \
  100.000000f, /* a_acel */ \
  113.792905f, /* a_freno */ \
  1.754976f, /* v_max */ \
  12.816415f, /* kv */ \
  0.000000f, /* adelanto */ \
  0.000000f, /* giro */ \
  0.000000f, /* ad_giro */ \
  0.090775f, /* ke */ \
  0.017184f, /* kde */ \
  6.378816f, /* kw */ \
  0.183783f, /* ce */ \
  0.020707f, /* t_k */ \
  0.175575f, /* t_h */ \
  0.018922f, /* cd */ \
  1.305251f, /* v_h */ \
  0.208320f, /* kg */ \
  0.012124f, /* kq */ \
  0.000171f, /* ka */ \
  0.000300f, /* t_g */ \
  8.815205f, /* wg */ \
  -0.390327f, /* vg */ \
  1.438811f, /* vb */ \
  0.000000f, /* v_r */ \
  1.663785f, /* d_r */ \
  17.401978f, /* g_r */ \
  5.807095f, /* e_r */ \
  0.501478f, /* rp */ \
  0.513131f, /* v_at */ \
  0.083889f, /* x_g */ \
  0.522763f, /* vb2 */ \
  0.118758f, /* vg2 */ \
  0.309581f, /* vf */ \
}
#else
#define SL_PARAMETROS { \
  0.000000f, /* kp */ \
  0.000000f, /* kd */ \
  0.146874f, /* filtro */ \
  1.000000f, /* v_recta */ \
  1.000000f, /* v_curva */ \
  10.000000f, /* e_freno */ \
  0.300000f, /* t_acel */ \
  1.000000f, /* turbina */ \
  40.000000f, /* a_lat */ \
  60.000000f, /* a_acel */ \
  13.592837f, /* a_freno */ \
  1.710000f, /* v_max */ \
  15.000000f, /* kv */ \
  0.000000f, /* adelanto */ \
  0.000000f, /* giro */ \
  0.000000f, /* ad_giro */ \
  0.210616f, /* ke */ \
  0.003992f, /* kde */ \
  5.864543f, /* kw */ \
  0.246771f, /* ce */ \
  0.068862f, /* t_k */ \
  0.008061f, /* t_h */ \
  0.042018f, /* cd */ \
  1.614514f, /* v_h */ \
  0.045206f, /* kg */ \
  0.023082f, /* kq */ \
  0.000999f, /* ka */ \
  0.000756f, /* t_g */ \
  30.000000f, /* wg */ \
  -0.390327f, /* vg */ \
  1.438811f, /* vb */ \
  1.379438f, /* v_r */ \
  1.663785f, /* d_r */ \
  17.401978f, /* g_r */ \
  5.807095f, /* e_r */ \
  0.489998f, /* rp */ \
  0.513131f, /* v_at */ \
  0.083889f, /* x_g */ \
  0.324272f, /* vb2 */ \
  0.135501f, /* vg2 */ \
  0.309581f, /* vf */ \
}
#endif
#endif
