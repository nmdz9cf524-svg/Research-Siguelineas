/* Control del robot siguelíneas CUCEI. C99, sin memoria dinámica ni dependencias
 * del microcontrolador: el mismo archivo corre en el simulador y en el robot. */
#ifndef SIGUELINEAS_H
#define SIGUELINEAS_H
#include <stdint.h>

#ifndef SL_SENSORES
#define SL_SENSORES 8
#endif
#ifdef SL_REGLETA16       /* TRACE PRO: 16 sensores en arco. El control recibe 8 lecturas parejas de la parte central, cada 9.525 mm */
#undef SL_SENSORES
#ifndef SL_VIRTUALES
#define SL_VIRTUALES 8
#endif
#define SL_SENSORES SL_VIRTUALES
#ifdef SL_XLINE16         /* JSumo XLINE 16 V2: 15 sensores al frente en forma de V y el 16 atrás, en el centro. Ese no guía */
#define SL_FISICOS 15
#ifndef SL_PASO16
#define SL_PASO16 9.05f   /* mm entre sensores, a lo ancho: medido en la foto, a escala de sus 138.75 mm */
#endif
#else
#define SL_FISICOS 16
#endif
#define SL_COLA 32           /* lecturas guardadas: a 1 kHz, 32 ms */
#ifndef SL_PASO16
#define SL_PASO16 7.5f    /* mm entre sensores, medido en la foto de la tienda */
#endif
#endif
#define SL_MAPA 3000      /* casillas del mapa */
#define SL_CASILLA 0.01f  /* metros por casilla: hasta 30 m de pista */

typedef enum { SL_REACTIVO = 0, SL_APRENDER = 1, SL_MEMORIA = 2, SL_GIRO = 3 } sl_modo;

typedef struct {
    float kp;        /* V por mm de error */
    float kd;        /* V por (mm/s) */
    float filtro;    /* s, filtro de la derivada */
    float v_recta;   /* V base en recta (motores de 6 V) */
    float v_curva;   /* V base mínima en curva */
    float e_freno;   /* mm de error con los que ya se usa v_curva */
    float t_acel;    /* s, para recuperar de v_curva a v_recta */
    float turbina;   /* 0..1 */
    /* Solo modo MEMORIA (necesita encoders) */
    float a_lat;     /* m/s2 permitidos en curva */
    float a_acel;    /* m/s2 */
    float a_freno;   /* m/s2 */
    float v_max;     /* m/s */
    float kv;        /* V por m/s de error de velocidad */
    float adelanto;  /* m: cuánto antes se aplica el perfil */
    float giro;      /* 0..1.5: cuánto del giro se toma del mapa */
    float ad_giro;   /* m: adelanto del giro */
    /* Solo modo GIRO (sin memoria, con giroscopio). También usa filtro, a_lat, a_acel, a_freno, v_max y kv */
    float ke;        /* 1/m de curva pedida por mm de error */
    float kde;       /* rad/s por mm/s de error */
    float kw;        /* V por rad/s de error de giro */
    float ce;        /* 1/m de curva supuesta por mm de error, para frenar a tiempo */
    float t_k;       /* s que se recuerda la curva recién pasada antes de acelerar */
    float t_h;       /* s: en un hueco, qué tan rápido se endereza */
    float cd;        /* igual que ce, por mm/s: la línea que se mueve rápido anuncia curva */
    float v_h;       /* m/s en tramos punteados */
    float kg;        /* 0..1: parte de la curva que ya se siente y se sigue pidiendo sin esperar error */
    float kq;        /* cuánto crece ke hacia la orilla de la barra (0 = nada) */
    float ka;        /* V por rad/s2: empuje extra al empezar a girar */
    float t_g;       /* s, filtro de la curva que se siente */
    float wg;        /* rad/s al girar en seco en una esquina */
    float vg;        /* m/s al girar en seco */
    float vb;        /* m/s: hasta aquí frena derecho antes de girar en seco */
    float v_r;       /* m/s máximos en una recta larga */
    float d_r;       /* m que debe llevar derecho antes de acelerar */
    float g_r;       /* m/s que gana por cada metro derecho */
    float e_r;       /* mm: si la línea se mueve más que esto, ya no es recta */
    float rp;        /* 0..1: parte del motor para girar mientras viene demasiado rápido; el resto frena */
    float v_at;      /* m/s en reversa para volver a la esquina */
    float x_g;       /* m que debe quedar pasado de la esquina para girar sobre la línea nueva */
    float vb2;       /* igual que vb y vg, si perdió la línea en una curva normal */
    float vg2;
    float vf;        /* m/s máximos mientras se rodea una figura */
} sl_param;

typedef struct {
    float v_izq, v_der; /* V a cada motor, -6..6 */
    float turbina;      /* 0..1 */
} sl_salida;

typedef struct {
    sl_param p;
    sl_modo modo;
    float e, e_ant, de, base, t, t_perdida, hueco, t_negro, s, s_curva, d_acum, g_acum;
    int lado, detenido, casillas;
    int atasco; float t_atasco[2];   /* paró por una llanta atorada; segundos que lleva así cada una */
    float k_med;              /* curvatura medida, filtrada (1/m) */
    int en_curva;
    float giro;               /* rad/s, positivo a la derecha: escribirlo antes de cada sl_paso */
    float corriente[2], u_ant[2], u_fil[2], bat, f_du, f_q, c_sal, t_blanco, abierto, agarre; int mide_i; float acel, acel_y, giro_a, dgiro, f_ax, f_dv, v_lat, d_llena, c_ex; int mide_a; /* m/s2 hacia adelante, del BMI270, ya sin su cero: escribirla antes de cada sl_paso y poner mide_a en 1 */ /* A de cada motor (izq, der), sin signo: escribirlas antes de cada sl_paso y poner mide_i en 1 */
    float v, w_ref, k_freno, k_guia, v_meta, t_ciego, tras_cruce, d_cambio, d_duda, d_indicio, d_raro, w_est, d_sin, d_pegada, d_ancha, d_recta, x_pasa, d_giro, e_ref, e_l, d_l, d_vac, d_tras, d_inv, d_junta, g_min;
    float x, d_hueco, l_hueco, recto, e_punta, d_maciza, d_abre, v_arco, w_arco;         /* avance sobre la ruta desde que empezó la figura; m sin ver línea */
    float th, th0, th_f, y, d_izq, d_der, d_alin, d_fig, t_forz, d_rev, d_or0, d_or7; /* rumbo, y rumbo que se llevaba al llegar a la figura */
    float ox, oy, op, rx[40], ry[40], rp[40]; int rn;   /* avance total y los últimos centímetros de línea vista, para saber su rumbo al llegar a una figura */
    int busca, regresa, abre, arco, visto, fig, esquina, sal, dos, barra, forz, atras, vio_blanco;
#ifdef SL_REGLETA16
    float reg_f[SL_COLA][SL_FISICOS], reg_x[SL_COLA], reg_g[SL_COLA]; /* últimas lecturas, con el avance y el rumbo de cada una */
    int reg_n, reg_i;
    float todo[SL_SENSORES + 4];  /* la fila completa: dos lugares más por lado que linea[] */
#endif
    int invertido;            /* 1: la línea es blanca entre bordes negros */
#ifdef SL_PID
    float pid_i, pid[3];      /* suma del error (mm s) y partes P, I y D en volts */
#endif
    float curva[SL_MAPA];     /* curvatura de la vuelta aprendida (1/m) */
    float veloc[SL_MAPA];     /* velocidad planeada (m/s) */
} sl_robot;

#ifdef SL_REGLETA16
/* De las 16 lecturas del arco a una fila recta. Llamar antes de cada sl_paso, con r->giro ya escrito. */
void sl_regleta(sl_robot *r, const float leido[SL_FISICOS], float linea[SL_SENSORES], float dt);
#endif
void sl_iniciar(sl_robot *r, const sl_param *p, sl_modo modo);
/* Tras una vuelta en SL_APRENDER, convierte la curvatura en perfil de velocidad. */
void sl_planear(sl_robot *r, const sl_param *p);
/* Llamar cada dt segundos. linea[]: 0 = blanco, 1 = negro, ya calibrado, de izquierda
 * a derecha. d_izq y d_der: metros que avanzó cada rueda desde la última llamada
 * (pasar 0 si no hay encoders; el modo REACTIVO no los usa). */
sl_salida sl_paso(sl_robot *r, const float linea[SL_SENSORES], float d_izq, float d_der, float dt);
#endif
