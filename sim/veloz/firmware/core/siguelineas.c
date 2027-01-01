#if defined(__has_include)
#if __has_include("parametros.h")
#include "parametros.h"      /* en la tarjeta: medidas del robot */
#endif
#endif
#include "siguelineas.h"
#include <math.h>
#include <stdlib.h>
#include <string.h>
#ifdef DEPURA
#include <stdio.h>
#endif

#ifndef PASO_MM
#define PASO_MM 9.525f       /* separación entre sensores del QTR-8A */
#endif
#ifndef E_LIBRE
#define E_LIBRE 14.0f        /* mm de error desde los que se suelta velocidad */
#endif
#define CENTRO ((SL_SENSORES - 1) * 0.5f)
#ifndef EXTRA
#define EXTRA ((SL_SENSORES - 8) * 0.5f * PASO_MM)   /* mm que la barra abarca de más, por lado, que la de 8 sensores */
#endif
#ifndef SEPARA
#define SEPARA 4             /* sensores: los bordes de un tramo blanco quedan a 2 o 3; las ramas de una figura siguen abriéndose */
#endif
#ifndef JUNTA
#define JUNTA 0.06f          /* m que puede tardar en separarse una punta */
#endif
#define UMBRAL 0.15f         /* menos que esto es ruido */
#ifndef V_MOTOR
#define V_MOTOR 6.0f         /* tope de los micromotores */
#endif
#ifndef VIA
#define VIA 0.080f           /* m entre llantas */
#endif
#ifndef V_POR_MS
#define V_POR_MS 1.194f      /* V por m/s: 6 V a 3000 rpm con llanta de 32 mm */
#endif
#define K_MAX 12.0f          /* 1/m: un poco más que la curva mínima de 10 cm */
#define T_SUAVE 0.25f        /* s de rampa al arrancar */
#define T_NEGRO 0.10f        /* s con todo negro antes de detenerse */
#ifndef T_PERDIDA
#define T_PERDIDA 0.30f
#endif
/* s sin línea antes de detenerse, si se fue por un lado */
#ifndef T_BLANCO
#define T_BLANCO 0.5f        /* s sin ver nada antes de detenerse; con 0.4 ya se pierden vueltas */
#endif
#define T_HUECO 0.25f        /* s que sigue derecho en un tramo punteado (no usa encoders) */
#ifndef D_CAMBIO
#define D_CAMBIO 0.003f      /* m para confirmar que la línea cambió de color */
#endif
#ifndef ENCAJA
#define ENCAJA 0.12f         /* diferencia máxima con el molde para aceptar la línea */
#endif
#ifndef LENTO
#define LENTO 0.5f           /* las reglas de rescate confirman más despacio */
#endif
#ifndef ORILLA
#define ORILLA (20.0f + EXTRA)
#endif
#ifndef NEGRO
#define NEGRO 4.4f
#endif
#ifndef D_INDICIO
#define D_INDICIO 0.012f     /* m que dura un indicio */
#endif
#ifndef ABRE
#define ABRE 200.0f          /* mm de tolerancia por metro sin reconocer la línea */
#endif
#ifndef CONSERVA
#define CONSERVA 1
#endif
#ifndef D_DUDA
#define D_DUDA 0.037f        /* m que sigue como iba si la línea no se reconoce */
#endif
#ifndef E_HUECO
#define E_HUECO (30.0f + EXTRA)        /* mm: si la línea se pierde estando centrada, es un hueco */
#endif
#ifndef MEZCLA
#define MEZCLA 25.0f         /* mm: desde aquí la franja puede ser la línea pegada a otra cosa */
#endif
#ifndef TOL_ORILLA
#define TOL_ORILLA 6.0f      /* mm que puede brincar la línea de una lectura a otra */
#endif
#ifndef ABRE_ORILLA
#define ABRE_ORILLA 100.0f   /* mm más por cada metro sin verla */
#endif
#ifndef D_ANCHA
#define D_ANCHA 0.006f       /* m */
#endif
#ifndef T_SOLTAR
#define T_SOLTAR 0.03f       /* s */
#endif
#ifndef TOL_MAX
#define TOL_MAX 12.0f
#endif
#ifndef A_AGARRE
#define A_AGARRE 15.0f       /* m/s2: más que esto patina; sirve para estimar la velocidad */
#endif
#ifndef V_REGRESA
#define V_REGRESA 0.3f       /* m/s */
#endif
#ifndef FRENTE
#define FRENTE 0.2f          /* rad */
#endif
#ifndef LATERAL
#define LATERAL 2
#endif
#ifndef G_BARRA
#define G_BARRA GIRO_MIN      /* rad: en una barra atravesada la línea nueva está casi a 90 grados */
#endif
#ifndef OTRA_VEZ
#define OTRA_VEZ 0.04f     /* m */
#endif
#ifndef V_VISTA
#define V_VISTA 0.0f
#endif
#ifndef V_VUELVE
#define V_VUELVE 0.6f        /* m/s */
#endif
#ifndef VER_BARRA
#define VER_BARRA 1
#endif
#ifndef X_ADEL
#define X_ADEL 0.0f          /* m */
#endif
#ifndef T_VER
#define T_VER 0.6f           /* s */
#endif
#ifndef CORTA
#define CORTA 1
#endif
#ifndef D_ORILLAS
#define D_ORILLAS 0.03f      /* m */
#endif
#ifndef HUECO_FIG
#define HUECO_FIG 1
#endif
#ifndef G_ANCHA
#define G_ANCHA 0.8f         /* rad */
#endif
#ifndef X_BARRA
#define X_BARRA 0.0f         /* m */
#endif
#ifndef DOS
#define DOS 1
#endif
#ifndef C_DOS
#define C_DOS 2.0f           /* mm */
#endif
#ifndef E_ESQUINA
#define E_ESQUINA 14.0f      /* mm: si la línea se acaba yendo de lado... */
#endif
#ifndef G_ESQUINA
#define G_ESQUINA 5.0f       /* rad/s: ...o girando, lo más seguro es que sea esquina */
#endif
#ifndef D_ESQUINA
#define D_ESQUINA 0.05f      /* m: y se regresa antes */
#endif
#ifndef X_REGRESA
#define X_REGRESA -0.10f     /* m antes de donde se acabó la línea: tope de la reversa */
#endif
#ifndef C_HUECO
#define C_HUECO 16.0f       /* mm del centro para aceptar que la línea sigue enfrente */
#endif
#ifndef SIGUE_EX
#define SIGUE_EX 1
#endif
#ifndef BRINCO
#define BRINCO 14.0f         /* mm */
#endif
#ifndef EX_ARCO
#define EX_ARCO 0
#endif
#ifndef EX_DIF
#define EX_DIF 0.5f
#endif
#ifndef LADO_Y
#define LADO_Y 0.0f         /* qué tanto del resbalón de lado entra a la cuenta de x, y */
#endif
#ifndef FUERA_R
#define FUERA_R 6.0f         /* mm */
#endif
#ifndef Z_MAX
#define Z_MAX 0.025f         /* m */
#endif
#ifndef DIF_CORTE
#define DIF_CORTE 0.95f      /* rad: con más ángulo está girando sobre una barra */
#endif
#ifndef Y_CORTE
#define Y_CORTE 0.045f       /* m */
#endif
#ifndef Y_EJE
#define Y_EJE 0.04f          /* m: también el eje debe estar sobre la ruta; a media vuelta de un círculo solo la nariz pasa cerca */
#endif
#ifndef SALTO_E
#define SALTO_E 8.0f         /* mm: la línea no brinca más que esto de una lectura a otra */
#endif
#ifndef COLOR_GOLPE
#define COLOR_GOLPE 0.010f   /* m */
#endif
#ifndef BORDE_B
#define BORDE_B 9.0f          /* mm */
#endif
#ifndef SUBE_E
#define SUBE_E 600.0f        /* mm por metro: lo más que se mueve de lado una línea de verdad */
#endif
#ifndef D_TRAS
#define D_TRAS 0.02f         /* m */
#endif
#ifndef D_VAC
#define D_VAC 0.01f          /* m */
#endif
#ifndef Y_LEJOS
#define Y_LEJOS 0.05f        /* m: tan lejos de la ruta todavía no ha salido de la figura */
#endif
#ifndef SALTO_F
#define SALTO_F 7.0f         /* mm: igual que SALTO_E, para la línea que sale de la regleta */
#endif
#ifndef D_INV
#define D_INV 0.03f          /* m de tramo blanco ya confirmado */
#endif
#ifndef E_SALE
#define E_SALE 29.0f        /* mm */
#endif
#ifndef OTRA_FIG
#define OTRA_FIG 1
#endif
#ifndef R_FIG
#define R_FIG 0.50f         /* m desde la entrada: más lejos ya no es la figura */
#endif
#ifndef X_FIN
#define X_FIN 0.12f         /* m de avance sobre la ruta: la figura más chica mide más */
#endif
#ifndef SIN_REVERSA
#define SIN_REVERSA 0
#endif
#ifndef PISTA_COMUN
#define PISTA_COMUN 0       /* 1: pista de velocista sin figuras ni colores al revés. Si se acaba la línea sigue derecho y se detiene: no regresa a buscarla */
#endif
#ifndef D_HUECO
#define D_HUECO 0.16f       /* m sin línea: más que cualquier hueco permitido (13 cm). No era un punteado: regresar y buscar */
#endif
#ifndef CERCA
#define CERCA 0.20f          /* m que se acepta la línea blanca borrosa */
#endif
#ifndef FIN_FIG
#define FIN_FIG 4.0f         /* m */
#endif
#ifndef D_REV
#define D_REV 0.10f          /* m en sentido contrario */
#endif
#ifndef D_FIN
#define D_FIN 0.10f
#endif
#ifndef Y_FIN
#define Y_FIN 0.05f
#endif
#ifndef S_OTRA
#define S_OTRA 12.0f
#endif
#ifndef DIF_PIVOTE
#define DIF_PIVOTE 0.5f
#endif
#ifndef DIF_SALIDA
#define DIF_SALIDA 0.30f     /* rad */
#endif
#ifndef Y_SALIDA
#define Y_SALIDA 0.05f       /* m */
#endif
#ifndef BRAZO
#define BRAZO 0.14f          /* m del eje a los sensores */
#endif
#ifndef RAMA
#define RAMA 22.0f           /* mm de la línea a la orilla de lo negro para creer que sale un ramal */
#endif
#ifndef D_RAMA
#define D_RAMA 0.03f         /* m que se recuerda el ramal */
#endif
#ifndef GIRO_MIN
#define GIRO_MIN 0.35f       /* rad que se giran antes de aceptar la línea nueva */
#endif
#define ANCHO_CRUCE 36.0f    /* mm: una franja más ancha que esto es otra línea que cruza */

#ifndef T_MOTOR
#define T_MOTOR 0.23f        /* s: constante de tiempo del robot con los motores (m R^2 w0 / 2 par) */
#endif

static float lim(float x, float a, float b) { return x < a ? a : (x > b ? b : x); }

void sl_iniciar(sl_robot *r, const sl_param *p, sl_modo modo) {
    if (modo != SL_MEMORIA) {
        memset(r->curva, 0, sizeof r->curva);
        r->casillas = 0;
    }
    r->p = *p;
#ifdef SL_REGLETA16
    r->reg_n = r->reg_i = 0; r->reg_x[0] = r->reg_g[0] = 0;
#endif
    r->modo = modo;
    r->e = r->e_ant = r->de = r->t = r->t_perdida = r->t_negro = r->s = r->s_curva = r->hueco = r->k_med = r->d_acum = r->g_acum = 0;
    r->base = p->v_curva;
    r->giro = r->v = r->w_ref = r->k_freno = r->k_guia = r->v_meta = r->t_ciego = r->tras_cruce = r->d_cambio = r->d_duda = r->d_indicio = r->d_raro = r->d_sin = r->d_pegada = r->d_ancha = r->d_recta = r->x_pasa = r->e_ref = r->e_l = r->d_l = r->d_vac = r->d_tras = r->d_inv = r->d_junta = 0; r->d_giro = 1;
    r->w_est = 19;
    r->ox = r->oy = r->op = 0; r->rn = 0; r->busca = r->regresa = 0; r->x = r->d_hueco = r->recto = r->e_punta = r->d_maciza = r->d_abre = 0; r->abre = r->arco = r->visto = 0; r->mide_i = r->mide_a = 0; r->acel = r->giro_a = r->dgiro = r->d_llena = r->f_dv = r->f_ax = r->acel_y = r->v_lat = 0; r->t_blanco = r->abierto = 0; r->agarre = 1; r->corriente[0] = r->corriente[1] = r->u_ant[0] = r->u_ant[1] = r->u_fil[0] = r->u_fil[1] = 0; r->bat = 1; r->f_du = r->f_q = 0; r->th = r->th0 = r->th_f = r->y = r->d_alin = r->d_fig = r->t_forz = 0;
    r->d_izq = r->d_der = 1;
    r->sal = r->atras = r->esquina = r->fig = r->forz = r->vio_blanco = 0;
    r->lado = r->detenido = r->en_curva = r->invertido = r->atasco = 0; r->t_atasco[0] = r->t_atasco[1] = 0;
}

void sl_planear(sl_robot *r, const sl_param *p) {
    int n = r->casillas, i;
    float a1 = n ? r->curva[0] : 0, a2 = a1;   /* originales de las dos casillas previas */
    for (i = 0; i < n; i++) {
        float x = r->curva[i];
        float s1 = r->curva[i + 1 < n ? i + 1 : n - 1], s2 = r->curva[i + 2 < n ? i + 2 : n - 1];
        float k = (a2 + a1 + x + s1 + s2) / 5;   /* suaviza el ruido de los encoders */
        float v = sqrtf(p->a_lat / (fabsf(k) > 0.01f ? fabsf(k) : 0.01f));
        a2 = a1; a1 = x;
        r->curva[i] = k;
        r->veloc[i] = v > p->v_max ? p->v_max : v;
    }
    /* Hacia atrás: frenar a tiempo. Hacia adelante: no pedir más de lo que acelera. */
    for (i = n - 2; i >= 0; i--) {
        float v = sqrtf(r->veloc[i + 1] * r->veloc[i + 1] + 2 * p->a_freno * SL_CASILLA);
        if (r->veloc[i] > v) r->veloc[i] = v;
    }
    for (i = 1; i < n; i++) {
        float v = sqrtf(r->veloc[i - 1] * r->veloc[i - 1] + 2 * p->a_acel * SL_CASILLA);
        if (r->veloc[i] > v) r->veloc[i] = v;
    }
}

/* Una casilla a la vez: giro acumulado entre distancia acumulada. Dividir muestra por
 * muestra daría curvaturas absurdas cuando una llanta patina y casi no hay avance. */
static void aprender(sl_robot *r, float d, float giro) {
    int c = (int)(r->s / SL_CASILLA);
    r->d_acum += d;
    r->g_acum += giro;
    if (c <= r->casillas || r->d_acum < 0.5f * SL_CASILLA) return;
    float k = lim(r->g_acum / VIA / r->d_acum, -K_MAX, K_MAX);
    while (r->casillas < c && r->casillas < SL_MAPA) r->curva[r->casillas++] = k;
    r->d_acum = r->g_acum = 0;
}

static int casilla(const sl_robot *r, float s) {
    int c = (int)(s / SL_CASILLA);
    return c < 0 ? 0 : (c < r->casillas ? c : r->casillas - 1);
}

/* Las llantas patinan y la distancia se va corriendo. Al entrar a cada curva se busca
 * la entrada más cercana en el mapa (a menos de 8 cm) y se corrige la mitad. */
static void sincronizar(sl_robot *r) {
    int antes = r->en_curva, i, c, mejor = 99;
    float sg = r->k_med > 0 ? 1.0f : -1.0f;
    float recta = r->s - r->s_curva;   /* lo recorrido desde la última curva */
    if (fabsf(r->k_med) > 4.0f) r->en_curva = 1;
    if (fabsf(r->k_med) < 2.0f) r->en_curva = 0;
    if (r->en_curva) r->s_curva = r->s;
    /* Entre curvas pegadas la entrada no es clara: solo se corrige tras una recta */
    if (antes || !r->en_curva || recta < 0.10f) return;
    c = casilla(r, r->s);
    for (i = -8; i <= 8; i++) {
        int j = c + i;
        if (j < 1 || j >= r->casillas) continue;
        if (sg * r->curva[j - 1] < 4.0f && sg * r->curva[j] >= 4.0f && abs(i) < abs(mejor)) mejor = i;
    }
    if (mejor != 99) {
        r->s += 0.5f * (float)mejor * SL_CASILLA;
        r->s_curva = r->s;
    }
}

/* Compara lo leído con el molde de una línea (blanca = 1: blanca entre bordes negros) en cada
 * lugar a menos de `tol` mm de e. La línea mide 19 mm, pero se ve más ancha si el robot va chueco.
 * Devuelve la diferencia (0 = encaja perfecto) y el centro. */
static float molde(const float *leido, int blanca, int nueva, float e, float tol, float *c) {
    static const float MEDIO[3] = {9.5f, 12.5f, 16.0f};
    float mejor = 9, orilla = CENTRO * PASO_MM + 5, x; int i, k;
    for (k = 0; k < 3; k++) for (x = e - tol; x <= e + tol; x += 2.0f) {
        float err = 0, w = 0, m = 0, h = MEDIO[k], izq = -1, der = -1; int n = 0;
        if (fabsf(x) > orilla) continue;
        for (i = 0; i < SL_SENSORES; i++) {
            float p = ((float)i - CENTRO) * PASO_MM, d = p - x, y = blanca ? 1 - leido[i] : leido[i], q;
            if (d < -h && d > -h - 13) izq = fmaxf(izq, 1 - y);
            if (d > h && d < h + 13) der = fmaxf(der, 1 - y);
            d = fabsf(d);
            if (d > h + 7.5f) continue;
            q = y - lim(0.5f - (d - h) / 6, 0, 1);
            err += q * q; n++;
            if (y > UMBRAL) { w += y; m += y * p; }
        }
        if (n < 2 || (n > 2 && w < 1.4f)) continue;    /* un pedazo de línea no cuenta */
        if (blanca && nueva && (izq < 0 || der < 0)) continue;     /* para empezar a creerle, ver los dos bordes */
        if ((izq >= 0 && izq < 0.5f) || (der >= 0 && der < 0.5f)) continue;   /* sin el otro color a los lados no es una línea */
        err = err / (float)n + 0.0002f * fabsf(x - e) + 0.01f * (float)k;
        if (err < mejor) { mejor = err; *c = m / w; }
    }
    return mejor;
}

/* La franja negra más cercana a e. Devuelve su distancia (1e9 si no hay), su centro y su ancho en mm. */
#ifndef T_ATRAS
#define T_ATRAS 0.0f         /* s; compensarlo no ayudó */
#endif
#ifndef M_RUTA
#define M_RUTA 0.5f          /* cuánto se le cree a la recta: si antes hubo curva, corrige de más */
#endif
#ifndef L_RUTA
#define L_RUTA 0.09f         /* m de línea con que se calcula el rumbo de la ruta */
#endif
#ifndef L_BORDE
#define L_BORDE 0.02f        /* m: lo más reciente no cuenta, ya puede ser la figura */
#endif
#ifndef R_RUTA
#define R_RUTA 5.0f          /* mm que pueden separarse de la recta los puntos vistos */
#endif
/* Empieza una figura: rumbo de la ruta y posición del eje respecto a ella, con una recta por los últimos puntos de línea.
 * Si esos puntos no forman una recta, usa el rumbo del robot. */
static void ruta(sl_robot *r) {
    float L, c = cosf(r->th), q = sinf(r->th); int k;
    r->th0 = r->th; r->x = r->y = 0;
#ifdef DEPURA
    fprintf(stderr, "PTS"); for (k = 0; k < 40 && k < r->rn; k++) fprintf(stderr, " %.4f,%.4f,%.5f", r->op - r->rp[k], (r->rx[k] - r->ox) * c + (r->ry[k] - r->oy) * q, -(r->rx[k] - r->ox) * q + (r->ry[k] - r->oy) * c); fprintf(stderr, "\n");
#endif
    for (L = L_RUTA; L > 0.06f; L -= 0.03f) {
        float n = 0, a = 0, b = 0, aa = 0, ab = 0, bb = 0, m, d, res, s0 = -9;
        for (k = 0; k < 40 && k < r->rn; k++) {
            float s, t, h = r->op - r->rp[k];
            if (h < L_BORDE || h > L_BORDE + L) continue;
            s = (r->rx[k] - r->ox) * c + (r->ry[k] - r->oy) * q; t = -(r->rx[k] - r->ox) * q + (r->ry[k] - r->oy) * c;
            if (s > s0) s0 = s;
            n++; a += s; b += t; aa += s * s; ab += s * t; bb += t * t;
        }
        if (n < 6) return;
        a /= n; b /= n; aa = aa / n - a * a; ab = ab / n - a * b; bb = bb / n - b * b;
        if (aa < 1e-4f) return;
        m = ab / aa; res = bb - m * ab; d = b - m * a;
        if (res > R_RUTA * R_RUTA * 1e-6f || fabsf(m) > 0.5f) continue;
d += (1 - M_RUTA) * m * s0; m *= M_RUTA;             /* gira la recta alrededor de su punto más reciente */
#ifdef DEPURA
        fprintf(stderr, "AJUSTE n%.0f largo%.3f res%.2f m%.3f\n", n, sqrtf(aa * 12), sqrtf(res) * 1000, m);
#endif
        r->th0 = r->th + atanf(m); r->y = -d / sqrtf(1 + m * m);
        return;
    }
}

static float franja(const float *linea, float e, float *c, float *ancho) {
    float mejor = 1e9f; int i, j;
    for (i = 0; i < SL_SENSORES; i = j + 1) {
        float w = 0, m = 0;
        for (j = i; j < SL_SENSORES && linea[j] > UMBRAL; j++) { w += linea[j]; m += linea[j] * ((float)j - CENTRO) * PASO_MM; }
        if (w < 0.3f) continue;
        m /= w;
        if (fabsf(m - e) < mejor) { mejor = fabsf(m - e); *c = m; *ancho = w * PASO_MM; }
    }
    return mejor;
}

/* Línea pegada a otra cosa negra (ramal, figura rellena, señuelo): se sigue por la orilla que queda
 * limpia. Cada franja da hasta tres lugares posibles: su centro, y media línea hacia adentro desde
 * cada orilla. Gana el más cercano a e. Devuelve la distancia (1e9 si no hay). */
static float orillas(const float *v, float e, float ancho_linea, float *c, float *ancho) {
    float mejor = 1e9f; int i, j, k;
    for (i = 0; i < SL_SENSORES; i = j + 1) {
        float w = 0, m = 0, q[3]; int n = 0;
        for (j = i; j < SL_SENSORES && v[j] > UMBRAL; j++) { w += v[j]; m += v[j] * ((float)j - CENTRO); }
        if (w < 0.3f) continue;
        q[n++] = m / w * PASO_MM; w *= PASO_MM;
        if (w > MEZCLA) {
            if (w > ANCHO_CRUCE) n = 0;
            if (i > 0) q[n++] = ((float)i - CENTRO - 0.5f + (1 - v[i]) + (1 - v[i + 1])) * PASO_MM + 0.5f * ancho_linea;
            if (j < SL_SENSORES) q[n++] = ((float)(j - 1) - CENTRO + 0.5f - (1 - v[j - 1]) - (1 - v[j - 2])) * PASO_MM - 0.5f * ancho_linea;
        }
        for (k = 0; k < n; k++) if (fabsf(q[k] - e) < mejor) { mejor = fabsf(q[k] - e); *c = q[k]; *ancho = w; }
    }
    return mejor;
}

/* Figuras puestas sobre la ruta. La línea se abre en dos o termina en una barra; se rodea por un lado
 * y se sale por donde el rumbo vuelve a ser el que se llevaba al llegar (th0, con el giroscopio).
 * Devuelve 1 si el robot debe girar en seco hacia r->forz. */
#ifndef S_CENTRO
#define S_CENTRO 14.0f
#endif
#ifndef G_BUSCA
#define G_BUSCA 1.9f         /* rad que gira hacia un lado antes de buscar del otro */
#endif
#ifndef Y_PIVOTE
#define Y_PIVOTE 0.07f
#endif
#ifndef M_BARRA
#define M_BARRA 0.15f
#endif
#ifndef R_BARRA
#define R_BARRA 1.0f          /* 1 = la nariz recorre la barra exactamente */
#endif
#ifndef T_ARCO
#define T_ARCO 0.05f
#endif
#ifndef SALTO
#define SALTO 14
#endif
#ifndef Y_PASA2
#define Y_PASA2 0.10f
#endif
#ifndef D_VE
#define D_VE 0.5f
#endif
#ifndef ARCO
#define ARCO 1
#endif
#ifndef X_ARCO
#define X_ARCO 0.08f         /* m de avance de la nariz: antes de eso es la entrada, no la salida */
#endif
#ifndef Y_VER
#define Y_VER 0.07f          /* m de error de la cuenta que se acepta al ver la salida */
#endif
#ifndef Y_PASA
#define Y_PASA 0.08f         /* m que la nariz puede pasarse de la ruta sin haber visto la salida */
#endif
#ifndef C_ARCO
#define C_ARCO 60.0f         /* mm entre donde debe estar la línea y donde se ve */
#endif
#ifndef F_ARCO
#define F_ARCO 0.6f          /* rad: con menos desvío que esto ya se puede tomar la línea */
#endif
#ifndef V_ARCO
#define V_ARCO 1.0f          /* m/s */
#endif
#ifndef A_ARCO
#define A_ARCO 6.0f          /* m/s2 de lado en el arco */
#endif
#ifndef S_ATRAS
#define S_ATRAS 1
#endif
static int rodear(sl_robot *r, float p_xg, const float *v, float suma, float *nuevo, int *firme, float dt) {
    int blanco_en_e = 1, curva = 0, abre = 0;
    float dx = (r->v > 0.2f ? r->v : 0.2f) * dt, dif, orilla = CENTRO * PASO_MM + 5, c = 0, a = 0;
    int i, j, izq = 0, der = 0, lado;
    r->th += r->giro * dt;
    r->d_izq += dx; r->d_der += dx;
    r->d_or0 = v[0] > UMBRAL ? 0 : r->d_or0 + dx; r->d_or7 = v[SL_SENSORES - 1] > UMBRAL ? 0 : r->d_or7 + dx;
    dif = r->th0 - r->th;
    if (r->fig) dif = remainderf(dif, 6.2831853f);     /* si da una vuelta completa, vuelve a contar */
    if (r->fig) {                                      /* ¿ya se salió de la figura? */
        r->y += (r->v * sinf(-dif) + LADO_Y * r->v_lat * cosf(dif)) * dt; r->x += (r->v * cosf(dif) + LADO_Y * r->v_lat * sinf(dif)) * dt; r->d_fig += dx;
        r->d_alin = fabsf(dif) < 0.3f ? r->d_alin + dx : 0;
        if (r->d_alin > (fabsf(r->y) < Y_LEJOS ? 0.35f : 0.7f) || (r->d_alin > D_FIN && fabsf(r->y + BRAZO * sinf(-dif)) < Y_FIN && fabsf(r->y) < Y_EJE && r->d_fig > 0.2f && r->x > X_FIN) || r->x * r->x + r->y * r->y > R_FIG * R_FIG || r->d_fig > FIN_FIG) r->fig = CORTA && r->forz ? 1 : 0;
        r->d_rev = fabsf(dif) > 2.6f && fabsf(r->y) < 0.15f && suma > 0.3f && suma < 2.6f && !r->forz ? r->d_rev + dx : 0;
        if (r->d_rev > D_REV) {                        /* salió por donde entró: darse la vuelta y volver a intentar */
            r->d_rev = r->d_fig = r->d_alin = r->x = r->y = 0; r->forz = lado = dif > 0 ? 1 : -1; r->sal = 2; r->g_min = 2.4f; r->vio_blanco = 1; r->esquina = 1; r->atras = 0;
            r->x_pasa = 0; r->th_f = r->th; r->t_forz = 0; r->d_izq = r->d_der = 1; r->lado = r->forz;
            return 1;
        }
    }
    /* Ya alineado y sobre la ruta, la línea se vuelve a abrir en dos: es otra figura, pegada a la anterior */
    if (OTRA_FIG && r->fig && !r->forz && !r->arco && r->abre && fabsf(dif) < 0.35f && r->x > X_FIN && r->d_fig > 0.25f && fabsf(r->y - BRAZO * sinf(dif)) < 0.06f) {
        r->x = r->y = r->d_fig = r->d_alin = r->d_rev = 0; r->d_izq = r->d_der = 1;
    }
    /* Salida en arco. x, y dicen dónde va el eje respecto a la ruta con la que se llegó. Cuando la nariz vuelve a
     * cruzar esa ruta del otro lado de la figura, se traza el arco que deja al robot encima de ella y con su rumbo. */
    if (ARCO && r->fig && r->arco) {
        float yn = r->y - BRAZO * sinf(dif), l = -yn / cosf(dif) * 1000, s = (float)r->arco, z;
        r->t_forz += dt; r->x_pasa += r->v * dt;
        /* La salida se ve de este lado (s) y dice cuánto falta de verdad. Al avanzar debe moverse como predice la cuenta;
         * si se va hacia el otro lado, lo que se ve es la figura: se deshace la corrección. */
        if (r->visto < 2 && fabsf(dif) < 1.3f) {
            float q = franja(v, r->visto || Z_MAX < 1 ? l : 60 * s, &c, &a);
            if (q > 1e8f || (r->visto && fabsf(l) > CENTRO * PASO_MM - FUERA_R)) r->visto = r->visto ? 2 : 0;   /* ya no se ve, o ya va saliendo por la orilla: la corrección vale */
            else if (r->visto && q > SALTO) { if ((c - l) * s < 0) { r->y -= r->c_sal; yn -= r->c_sal; } r->visto = 2; l = -yn / cosf(dif) * 1000; }
            else if (a < ANCHO_CRUCE && (r->visto || fabsf(-c * cosf(dif) / 1000 - yn) < Z_MAX)) {   /* la cuenta falla por milímetros: algo más lejos es otra línea */
                z = -c * cosf(dif) / 1000 - yn; if (r->visto) z *= lim(dt / T_ARCO, 0, 1); else r->c_sal = 0;
                r->visto = 1; r->c_sal += z; r->y += z; yn += z; l = -yn / cosf(dif) * 1000;
            }
        }
        if (fabsf(dif) < F_ARCO && franja(v, l, &c, &a) < C_ARCO && a < ANCHO_CRUCE && (fabsf(dif) < 0.3f || c * s < 10)) {
            r->arco = r->forz = r->fig = 0; r->sal = r->dos = r->busca = r->regresa = 0; r->d_giro = 0; r->e = r->e_ant = c; r->de = 0; *nuevo = c; *firme = 1;
            r->d_izq = r->d_der = 1; r->d_sin = r->d_ancha = 0; r->t_perdida = r->hueco = 0;
            return 0;
        }
        if (r->t_forz > 1.0f || r->x_pasa > 0.45f) {   /* no apareció: buscarla girando hacia donde debería estar */
            r->arco = 0; r->forz = r->lado = yn > 0 ? -1 : 1; r->sal = 2; r->g_min = -9; r->dos = r->atras = r->barra = 0; r->vio_blanco = r->esquina = 1; r->t_forz = 0; r->th_f = r->th;
            return 1;
        }
        a = 1 - cosf(dif); c = r->y * s;               /* radio que falta */
        if (fabsf(dif) < 0.12f || dif * s < 0) { r->v_arco = V_ARCO; r->w_arco = lim(-2 * yn * r->v / (BRAZO * BRAZO) + 4 * dif, -8, 8); }
        else { c = lim(c / a, 0.02f, 9); r->v_arco = lim(sqrtf(A_ARCO * c), 0.15f, V_ARCO); r->w_arco = s * lim((r->v > 0.15f ? r->v : 0.15f) / c, 0, 14); }
        return 1;
    }
    if (ARCO && r->fig && !r->forz && fabsf(dif) > 0.3f && r->y * dif > 0 && fabsf(r->y) > 0.015f && r->x + BRAZO * cosf(dif) - BRAZO > X_ARCO) {
        float yn = r->y - BRAZO * sinf(dif), s = r->y > 0 ? 1 : -1; int ve = (s > 0 ? r->d_der : r->d_izq) < 0.001f && fabsf(dif) > D_VE && fabsf(yn) < Y_VER;
        if (ve || yn * s < (fabsf(dif) > 0.8f ? -Y_PASA : -Y_PASA2)) {
            
            r->visto = 0; r->arco = r->forz = r->lado = s > 0 ? 1 : -1; r->t_forz = r->x_pasa = 0; r->th_f = r->th; r->atras = 0; r->v_arco = 0.5f; r->w_arco = 0;
            return 1;
        }
    }
    lado = dif > 0 ? 1 : -1;
    if (r->forz) {
        float g = (r->th - r->th_f) * (float)r->forz;
        r->t_forz += dt;
        if (r->atras) {                                /* frenar y regresar derecho hasta volver a ver la esquina */
            r->x_pasa += r->v * dt;
            if (r->regresa && suma > 0.8f && suma < 2.6f && franja(v, 0, &c, &a) < C_HUECO && a < ANCHO_CRUCE) {   /* la línea está enfrente, angosta: sí era un hueco */
                r->forz = r->sal = r->dos = r->atras = 0; r->fig = r->t_perdida = 0; r->d_izq = r->d_der = 1; r->k_guia = 0;
                r->e = r->e_ant = *nuevo = c; r->de = 0; *firme = 1;
                r->hueco = 0; r->regresa = 0; r->busca = 0; r->recto = 0.35f;
                return 0;
            }
            if (VER_BARRA && r->barra) {               /* barra atravesada: volver a verla dice dónde está de verdad */
                if (r->barra == 1 && r->v < 0 && suma > 2.6f && v[SL_SENSORES / 2 - 1] > UMBRAL && v[SL_SENSORES / 2] > UMBRAL) { r->barra = 2; r->x_pasa = 0; }
                /* Al volver a avanzar se espera a verla otra vez: ahí está, sin depender de la velocidad calculada */
                if (r->barra == 2 ? r->v > V_VISTA && ((OTRA_VEZ && suma > 2.6f && v[SL_SENSORES / 2 - 1] > UMBRAL && v[SL_SENSORES / 2] > UMBRAL) || r->x_pasa > X_ADEL + OTRA_VEZ) : r->t_forz > T_VER) { r->atras = 0; r->vio_blanco = 1; r->t_forz = 0; r->th_f = r->th; }
                return 1;
            }
            if (r->regresa) {                          /* regresar hasta volver a ver dónde se acabó la línea */
                float fin = r->x_pasa - 0.5f * r->v * r->v / A_AGARRE;
                if (r->v < 0.1f && (suma > 0.8f || fin < X_REGRESA || r->t_forz > 0.9f)) { r->atras = 0; r->vio_blanco = 1; r->t_forz = 0; r->th_f = r->th;
                    if (suma > 0.8f && franja(v, 0, &c, &a) < 1e8f && a < ANCHO_CRUCE && fabsf(c) > C_HUECO) r->forz = r->lado = c > 0 ? 1 : -1; }
                return 1;
            }
            if (r->v < 0.1f && (suma > 2.6f || r->x_pasa - 0.5f * r->v * r->v / A_AGARRE < p_xg - (r->barra ? X_BARRA : 0) || r->t_forz > (r->regresa ? 0.8f : 0.4f))) { r->atras = 0; r->vio_blanco = 1; r->t_forz = 0; r->th_f = r->th; }
            return 1;
        }
        /* La nariz ya cruzó la ruta de salida: lo que vea de aquí en adelante es otra línea. Regresar a la ruta con la cuenta */
        if (Y_CORTE > 0 && r->fig && !r->regresa && !r->busca && r->d_fig > 0.15f && fabsf(dif) > 0.3f && fabsf(dif) < DIF_CORTE && r->y * (float)lado > -0.01f && r->x + BRAZO * cosf(dif) - BRAZO > X_ARCO && (r->y - BRAZO * sinf(dif)) * (float)lado < -Y_CORTE) {
            r->visto = 0; r->arco = r->forz = r->lado = lado; r->sal = r->dos = 0; r->t_forz = r->x_pasa = 0; r->th_f = r->th; r->v_arco = 0.5f; r->w_arco = 0;
            return 1;
        }
        if (suma < 0.3f) r->vio_blanco = 1;
        /* Giró de más sin encontrar nada: buscar del otro lado, y si tampoco, detenerse */
        if (r->busca == 0 && g > G_BUSCA && suma < 0.3f && !(r->g_min > 1 && r->sal)) { r->busca = 1; r->forz = r->lado = -r->forz; r->sal = 2; r->g_min = r->regresa ? GIRO_MIN : -9; r->dos = 0; r->t_forz = 0; r->vio_blanco = 1; return 1; }
        if (r->busca == 2) {                           /* de vuelta al rumbo con el que venía: sí era un hueco, seguir derecho */
            if (g < -0.05f) return 1;
            r->forz = r->sal = r->dos = 0; r->hueco = 0.001f; r->d_hueco = 0.0001f; r->l_hueco = 1; r->e = r->e_ant = 0; r->t_perdida = 0; r->d_izq = r->d_der = 1; r->k_guia = 0; r->fig = 0;
            return 0;
        }
        if (r->busca && r->regresa && g > G_BUSCA) { r->busca = 2; r->forz = -r->forz; r->t_forz = 0; return 1; }
        if (r->busca) { if (g > G_BUSCA + 0.2f || r->t_forz > 1.0f) { r->detenido = 1; return 1; } }
        else if (g > (r->g_min > 1 && r->sal ? 3.8f : 2.9f) || r->t_forz > 0.6f) { r->detenido = 1; return 1; }
        if (r->t_forz < 1.5f * dt) r->c_ex = 99;
        if (r->sal == 1 && DOS) {                      /* la primera línea separada que viene del lado de la salida es la salida */
            int n = 0; for (i = 0; i < SL_SENSORES; i++) n += v[i] > UMBRAL && (i == 0 || v[i - 1] <= UMBRAL);
            if (n > 1) r->dos = 1;
            if (r->dos && franja(v, orilla * (float)r->forz, &c, &a) < 1e8f && a >= ANCHO_CRUCE - 10) {   /* pegada a la figura: vale su orilla */
                for (i = r->forz > 0 ? SL_SENSORES - 1 : 0; v[i] <= UMBRAL; i -= r->forz) ;
                c = ((float)i - CENTRO) * PASO_MM + (float)r->forz * ((v[i] - 0.5f) * PASO_MM - 9.5f); a = 19;
            }
            if (SIGUE_EX && r->dos) {                   /* seguirla sin brincos: si se salió por la orilla, vale solo la que vuelva a entrar por ahí */
                float q = c * (float)r->forz;
                if (r->c_ex > 98) { if (n > 1) r->c_ex = q; }
                else if (a > 500 || fabsf(q - r->c_ex) > BRINCO) { if (q > 22) r->c_ex = q; else { r->c_ex = r->c_ex > 10 ? 40 : r->c_ex; return g > 2.9f || r->t_forz > 0.6f ? (r->detenido = 1) : 1; } }
                else r->c_ex = q;
            }
            if (r->dos && a < ANCHO_CRUCE && c * (float)r->forz <= C_DOS && c * (float)r->forz > -S_CENTRO) goto tomar;
        }
        if (r->sal == 1 && dif * (float)r->forz < FRENTE && (v[SL_SENSORES / 2] > UMBRAL || v[SL_SENSORES / 2 - 1] > UMBRAL)) { c = 0; goto tomar; }   /* ya apunta como al llegar y hay línea abajo: es la salida */
        if (g < (r->sal ? r->g_min : r->barra ? G_BARRA : r->vio_blanco ? GIRO_MIN : 0.6f)) return 1;
        if (r->sal != 1 && g > G_ANCHA && suma < SL_SENSORES - 2 && v[SL_SENSORES / 2 - 1] > UMBRAL && v[SL_SENSORES / 2] > UMBRAL) { c = 0; goto tomar; }   /* ya giró bastante: línea con algo pegado */
        if (franja(v, orilla * (float)r->forz, &c, &a) > 60 || a > ANCHO_CRUCE + 10) return 1;
        if (r->sal && (c * (float)r->forz > S_CENTRO || c * (float)r->forz < (r->sal == 1 ? -S_OTRA : -25))) return 1;     /* tomarla cuando pasa por el centro */
    tomar:
        if (CORTA) r->d_alin = 0;
        r->sal = r->dos = r->busca = r->regresa = 0; r->d_giro = 0; r->forz = 0; r->e = r->e_ant = c; r->de = 0; *nuevo = c; *firme = 1; r->d_izq = r->d_der = 1; r->d_sin = 0;
        r->t_perdida = r->hueco = 0;
        return 0;
    }
    if (HUECO_FIG && r->fig && r->d_fig < 0.10f && r->hueco > 0 && suma < 0.3f && !r->invertido) r->hueco = 0;   /* recién abierta la línea no hay punteado: es la figura */
    if (r->invertido || r->t_ciego > 0 || r->hueco > 0) return 0;
    if (suma < 0.3f && fabsf(r->e) > CENTRO * PASO_MM + 5.5f) {   /* se siguió hasta la orilla de la regleta: se fue por ahí */
        r->forz = r->lado = r->e > 0 ? 1 : -1; r->sal = 2; r->g_min = -9; r->vio_blanco = r->esquina = 1; r->barra = r->dos = r->atras = 0; r->x_pasa = 0;
        r->th_f = r->th; r->t_forz = 0; r->d_izq = r->d_der = 1;
        return 1;
    }
    /* Dentro de una figura la línea se fue poco a poco por la orilla: no es esquina, es la misma línea.
     * Frenar y girar hacia ella hasta que pase por el centro, sin regresar. */
    if (LATERAL && r->fig && (suma < 0.3f || r->t_perdida > 0) && fabsf(r->e) > 24 + EXTRA
        && ((r->d_izq > D_RAMA && r->d_der > D_RAMA) || (LATERAL > 1 && r->e * (float)lado > 0 && fabsf(dif) > 0.4f))) {
        r->forz = r->e > 0 ? 1 : -1; r->sal = 2; r->g_min = -9; r->vio_blanco = 1; r->esquina = 1; r->atras = 0; r->x_pasa = 0;
        r->th_f = r->th; r->t_forz = 0; r->d_izq = r->d_der = 1; r->lado = r->forz;
        return 1;
    }
    if (r->t_perdida > (r->fig ? 0 : T_SOLTAR)) {      /* se fue por un lado: girar en seco hacia allá */
        r->barra = 0; r->forz = r->lado; r->vio_blanco = 1; r->esquina = r->atras = r->fig; r->x_pasa = 0; r->th_f = r->th; r->t_forz = 0; r->d_izq = r->d_der = 1;
        return 1;
    }
    /* Recién terminado un giro en seco, lo negro a los lados es la esquina que se deja atrás */
#ifndef D_GIRO
#define D_GIRO 0.035f
#endif
    r->d_giro += r->v * dt;
    if (r->abre) { abre = 1; if (r->d_giro < D_GIRO) r->d_giro = D_GIRO; }
    /* Dónde venía la línea antes de ensancharse: contra eso se mide si se abre en dos */
    {
        int f = 0, sola; for (i = 0; i < SL_SENSORES; i++) f += v[i] > UMBRAL && (i == 0 || v[i - 1] <= UMBRAL);
        sola = f == 1 && suma < 2.4f;
        r->d_junta = sola ? 0 : r->d_junta + dx;
        if (sola || r->d_junta > JUNTA) r->e_ref = r->e;
    }
    /* Hasta dónde llega lo negro a cada lado de la línea */
    for (i = 0; i < SL_SENSORES; i = j + 1) {
        float p0, p1;
        for (j = i; j < SL_SENSORES && v[j] > UMBRAL; j++) ;
        if (j == i) continue;
        p0 = ((float)i - CENTRO - 0.5f + 1 - v[i]) * PASO_MM; p1 = ((float)(j - 1) - CENTRO + 0.5f - 1 + v[j - 1]) * PASO_MM;
        if (p0 > r->e + 2) { der = 1; continue; }     /* otra franja */
        if (p1 < r->e - 2) { izq = 1; continue; }
        blanco_en_e = 0;
        /* cuánto dura lo negro hacia los dos lados: un cambio de color dura menos que una bifurcación */
        r->d_ancha = p0 < r->e - RAMA && p1 > r->e + RAMA ? r->d_ancha + dx : (r->d_izq > D_RAMA && r->d_der > D_RAMA ? 0 : r->d_ancha);
        if (p0 < r->e - RAMA) r->d_izq = 0;
        if (p1 > r->e + RAMA) r->d_der = 0;
    }
    if (!r->fig && r->d_junta > 0.004f && r->d_junta < JUNTA) {   /* dos ramas que se separan de donde venía la línea */
        float m = r->e_ref / PASO_MM + CENTRO; int k0 = (int)(m + 0.5f), a0 = -1, a1 = -1;
        for (i = 0; i < SL_SENSORES; i++) if (v[i] > UMBRAL) { if (i < m - 0.6f) a0 = i; else if (i > m + 0.6f && a1 < 0) a1 = i; }
        if (k0 > 0 && k0 < SL_SENSORES - 1 && v[k0] < UMBRAL && a0 >= 0 && a1 - a0 >= SEPARA && fabsf((float)(a0 + a1) / 2 - m) < 1.1f) abre = 1;
    }
    /* Rodeando, al volver a la altura de la ruta aparecen dos líneas: la salida es la que queda hacia el rumbo
     * con el que se llegó; la otra es el otro lado de la figura */
    if (r->fig && r->d_fig > 0.10f && fabsf(dif) > DIF_SALIDA && fabsf(r->y - BRAZO * sinf(dif)) < Y_SALIDA) {
        int s0 = -1, s1 = -1;
        for (i = 0; i < SL_SENSORES; i++) if (v[i] > UMBRAL) { if (s0 >= 0 && i - s1 >= 3) break; if (s0 < 0) s0 = i; s1 = i; }
        if (i < SL_SENSORES && s0 >= 0) {              /* hay al menos dos sensores blancos en medio */
            franja(v, orilla * (float)lado, &c, &a);
            /* La salida ya está a la vista: trazar el arco hacia ella en vez de perseguirla */
            if (EX_ARCO && a < ANCHO_CRUCE && fabsf(dif) > EX_DIF && r->y * (float)lado > 0.015f && r->x + BRAZO * cosf(dif) - BRAZO > X_ARCO && fabsf(r->y - BRAZO * sinf(dif)) < Y_VER) {
                r->visto = 0; r->arco = r->forz = r->lado = lado; r->t_forz = r->x_pasa = 0; r->th_f = r->th; r->atras = 0; r->v_arco = 0.5f; r->w_arco = 0;
                return 1;
            }
            if (a < ANCHO_CRUCE && (c - r->e) * (float)lado > 15 && fabsf(dif) > DIF_PIVOTE) {
                r->sal = r->dos = 1; r->g_min = lim(fabsf(dif) - 0.65f, 0.05f, GIRO_MIN); r->forz = lado; r->vio_blanco = 0; r->esquina = 1; r->atras = 0;
                r->x_pasa = 0; r->th_f = r->th; r->t_forz = 0; r->d_izq = r->d_der = 1; r->lado = lado;
                return 1;
            }
            if (a < ANCHO_CRUCE && (c - r->e) * (float)lado > 15) {
                r->e = r->e_ant = *nuevo = c; *firme = 1; r->d_izq = r->d_der = 1; r->d_sin = r->d_ancha = 0; r->d_giro = 0; r->lado = lado;
                return 0;
            }
        }
    }
    if (suma < 0.3f) {                                 /* la línea se acabó: ¿esquina, barra o hueco? */
        izq = r->d_izq < D_RAMA; der = r->d_der < D_RAMA;
        if (!r->fig && r->d_or0 < D_ORILLAS && r->d_or7 < D_ORILLAS) izq = der = 1;   /* lo negro tocó las dos orillas: barra inclinada */
        if (!r->fig && fabsf(r->e) > 26 + EXTRA && !(izq && der)) { izq = r->e < 0; der = !izq; curva = 1; }   /* iba en la orilla: se fue por ahí */
        if (!izq && !der) {
            if (!r->fig) return 0;                     /* en un tramo normal es un hueco: seguir derecho */
            if (fabsf(dif) > 0.25f ? lado > 0 : r->e > 0) der = 1; else izq = 1;   /* en una figura es una esquina */
        }
        /* Rodeando de lado, paralelo a la ruta: la figura siempre regresa hacia la ruta */
        if (r->fig && fabsf(r->y) > 0.05f && (r->y > 0 ? dif : -dif) < 0.45f) { der = r->y < 0; izq = !der; }
        if (SIN_REVERSA && !r->fig && izq && der) {    /* pista sin barras ni figuras: la linea se fue por donde se vio al ultimo */
            float a0 = r->d_or0 < r->d_or7 ? r->d_or0 : r->d_or7, q = a0 < D_RAMA ? r->d_or0 - r->d_or7 : r->d_izq - r->d_der;
            der = q > 0 || (q == 0 && r->lado > 0); izq = !der;
        }
        r->barra = izq && der;
        if (r->fig && r->d_fig > 0.10f && fabsf(dif) > 0.3f && r->y * (float)lado > -0.02f) { der = lado > 0; izq = !der; }   /* ya venía de regreso a la ruta: la salida */
        if (izq && der) {
            if (r->fig && fabsf(dif) > 0.3f) r->forz = lado;
            else { r->forz = 1; r->sal = 0; if (!r->fig) { r->fig = 1; r->d_fig = r->d_alin = 0; ruta(r); } }
        } else r->forz = der ? 1 : -1;
        r->vio_blanco = 1;
    } else if (r->fig && fabsf(dif) > 0.62f && (lado > 0 ? r->d_der : r->d_izq) < 0.001f && r->d_fig > 0.05f
               && (r->d_giro >= D_GIRO || (r->y * (float)lado > 0.02f && fabsf(r->giro) < 3))) {
        if (fabsf(r->y) > Y_PIVOTE) {                  /* el eje está lejos de la ruta: girar en seco alejaría la regleta. Seguir la orilla de ese lado */
            for (i = lado > 0 ? SL_SENSORES - 1 : 0; v[i] <= UMBRAL && i > 0 && i < SL_SENSORES - (lado > 0 ? 0 : 1); i -= lado) ;
            c = ((float)i - CENTRO) * PASO_MM + (float)lado * ((v[i] - 0.5f) * PASO_MM - 9.5f);
            r->e = r->e_ant = *nuevo = c; *firme = 1; r->d_izq = r->d_der = 1; r->d_sin = r->d_ancha = 0; r->d_giro = 0; r->lado = lado;
            return 0;
        }
        r->sal = 1; r->g_min = lim(fabsf(dif) - 0.65f, 0.05f, GIRO_MIN);     /* la salida apunta hacia th0 */
        r->forz = lado; r->vio_blanco = 0;             /* la salida queda de este lado */
    } else if (r->d_giro < D_GIRO) { r->d_izq = r->d_der = 1; r->d_ancha = 0; return 0;
    } else if (r->d_llena <= 0 && (abre || (blanco_en_e && r->d_ancha > D_ANCHA && izq && der && r->d_izq < D_RAMA && r->d_der < D_RAMA))) {   /* se abre en dos */
        if (!r->fig) { r->fig = 1; r->sal = 0; r->d_fig = r->d_alin = 0; ruta(r); lado = 1; }
        franja(v, 14.0f * (float)lado, &c, &a);
        r->e = r->e_ant = *nuevo = c; *firme = 1; r->d_izq = r->d_der = 1; r->d_sin = r->d_ancha = 0; r->lado = c > 0 ? 1 : -1;
        return 0;
    }
    if (SIN_REVERSA && !r->fig && !(izq && der)) curva = 1;   /* esquina de 90 grados: frenar y girar avanzando, sin regresar a buscarla */
    if (r->forz) { r->dos = 0; r->esquina = !curva; r->atras = !curva && !(r->sal && S_ATRAS); r->x_pasa = 0; r->th_f = r->th; r->t_forz = 0; r->d_izq = r->d_der = 1; r->lado = r->forz; }
    return r->forz != 0;
}

#ifdef SL_REGLETA16
#ifndef COMBA
#define COMBA 3.25f          /* 1/m: el sensor a x metros del centro queda COMBA*x*x más atrás */
#endif
/* Metros que queda atrás del centro lo que se ve a x metros de lado */
static float atras(float x) {
#ifdef SL_XLINE16
    x = fabsf(x) - 0.02715f;             /* siete sensores en fila recta y luego dos brazos inclinados */
    return x > 0 ? 0.570f * x : 0;
#else
    return COMBA * x * x;
#endif
}
#ifndef T_COLA
#define T_COLA 0.030f        /* s: lectura más vieja que se usa */
#endif
/* La regleta es un arco y su centro ve todo antes que las orillas: una franja ancha parecería abrirse en dos.
 * Cada lugar de la fila recta toma la lectura de cuando pasó por donde ahora van las orillas,
 * corrida de lado por lo que giró desde entonces. Quedan separados 9.525 mm, como piensa el resto del programa. */
void sl_regleta(sl_robot *r, const float leido[SL_FISICOS], float linea[SL_SENSORES], float dt) {
    int i, j, k, n, a, b, c;
    const float x0 = CENTRO * PASO_MM * 0.001f;
    a = r->reg_i; b = (a + 1) % SL_COLA;
    for (i = 0; i < SL_FISICOS; i++) r->reg_f[b][i] = leido[i];
    r->reg_x[b] = r->reg_n ? r->reg_x[a] + r->v * dt : 0;
    r->reg_g[b] = r->reg_n ? r->reg_g[a] + r->giro * dt : 0;
    r->reg_i = b; if (r->reg_n < SL_COLA) r->reg_n++;
    n = (int)(T_COLA / dt); if (n > r->reg_n - 1) n = r->reg_n - 1;
    for (i = -2; i < SL_SENSORES + 2; i++) {      /* las orillas ya van atrás: usan la lectura de ahora */
        float x = ((float)i - CENTRO) * PASO_MM * 0.001f, f, mejor = 1e9f;
        /* lugar que hay que mirar: de frente, donde van las orillas; en reversa, donde va el centro */
        float meta = r->reg_x[b] + atras(x) - (r->v >= 0 ? atras(x0) : 0);
        for (k = 0, j = c = b; k <= n; k++, c = (c + SL_COLA - 1) % SL_COLA) {
            f = fabsf(r->reg_x[c] - meta);
            if (f < mejor - 1e-5f) { mejor = f; j = c; }
        }
        f = (x + BRAZO * (r->reg_g[b] - r->reg_g[j])) * 1000 / SL_PASO16 + (SL_FISICOS - 1) * 0.5f;
        f = f < 0 ? 0 : f > SL_FISICOS - 1.001f ? SL_FISICOS - 1.001f : f;
        k = (int)f; f -= (float)k;
        r->todo[i + 2] = r->reg_f[j][k] * (1 - f) + r->reg_f[j][k + 1] * f;
        if (i >= 0 && i < SL_SENSORES) linea[i] = r->todo[i + 2];
    }
}
#endif

#ifdef SL_REGLETA16
#ifndef E_FUERA
#define E_FUERA 28.0f        /* mm: desde aquí la línea se sigue con toda la regleta */
#endif
#ifndef TOL_FUERA
#define TOL_FUERA 12.0f      /* mm que puede brincar */
#endif
/* La línea se va por un lado: seguirla con los sensores de las orillas, en vez de darla por perdida. */
#ifndef FUERA_FIG
#define FUERA_FIG 0
#endif
static int afuera(const sl_robot *r, float *c) {
    float mejor = fminf(TOL_FUERA, SALTO_F + ABRE_ORILLA * r->d_sin); int i, j, si = 0;
    if (fabsf(r->e) < E_FUERA - TOL_FUERA || r->invertido || r->forz || (r->fig && !FUERA_FIG) || r->hueco > 0 || r->t_ciego > 0 || r->t_perdida > 0) return 0;
    for (i = 0; i < SL_SENSORES + 4; i = j + 1) {
        float w = 0, m = 0;
        for (j = i; j < SL_SENSORES + 4 && r->todo[j] > UMBRAL; j++) { w += r->todo[j]; m += r->todo[j] * ((float)(j - 2) - CENTRO) * PASO_MM; }
        if (w < 0.3f || w * PASO_MM > 30) continue;
        m /= w;
        if (m * r->e > 0 && fabsf(m) > E_FUERA && fabsf(m - r->e) < mejor) { mejor = fabsf(m - r->e); *c = m; si = 1; }
    }
    return si;
}
#endif

#ifndef D_MACIZA
#define D_MACIZA 0.006f      /* m que la línea se ve ancha y maciza antes de abrirse: la punta de una figura */
#endif
#ifndef SIMETRIA
#define SIMETRIA 0.8f        /* sensores */
#endif
#ifndef D_ESPERA
#define D_ESPERA 0.012f     /* m que se espera antes de creer que es una línea blanca */
#endif
#ifndef D_ABRE
#define D_ABRE 0.030f        /* m que dura la decisión desde que dejó de verse maciza */
#endif
/* ¿La línea se abre en dos? En la punta de una figura primero se ensancha y luego se separa. Un tramo
 * con los colores al revés cambia de golpe, sin ese ensanchamiento. */
static int punta(sl_robot *r, const float v[SL_SENSORES], float suma, float dx) {
    int i, f = 0, k, a, b;
    for (i = 0; i < SL_SENSORES; i++) f += v[i] > UMBRAL && (i == 0 || v[i - 1] <= UMBRAL);
    if (f == 1 && suma < 2.6f) { r->e_punta = r->e; r->d_maciza = 0; r->d_abre = 0; return 0; }
    if (suma < 0.3f || r->invertido) { r->d_maciza = 0; return 0; }
    k = (int)(r->e_punta / PASO_MM + CENTRO + 0.5f);
    if (k < 1 || k > SL_SENSORES - 2) return 0;
    if (v[k] > UMBRAL && v[k - 1] > UMBRAL && v[k + 1] > UMBRAL) { r->d_maciza += dx; r->d_abre = 0; return 0; }
    r->d_abre += dx;
    if (r->d_maciza < D_MACIZA || r->d_abre > D_ABRE) return 0;
    for (a = k; a >= 0 && v[a] <= UMBRAL; a--) ;
    for (b = k; b < SL_SENSORES && v[b] <= UMBRAL; b++) ;
    if (v[k] > UMBRAL || a < 0 || b >= SL_SENSORES || b - a < 2) return 0;
    {   /* las dos ramas quedan a la misma distancia de donde venía la línea; en un cruce una de las dos es la línea */
        float p0 = (float)a - 0.5f + v[a] + (a < SL_SENSORES - 1 ? v[a + 1] : 0), p1 = (float)b + 0.5f - v[b] - (b > 0 ? v[b - 1] : 0);
        if (fabsf(0.5f * (p0 + p1) - r->e_punta / PASO_MM - CENTRO) > SIMETRIA) return 0;
    }
    r->d_maciza = 0;
    return 1;
}

#ifndef ATASCO
#define ATASCO 0.75f         /* parte del voltaje que se pierde en el embobinado cuando la llanta casi no gira */
#endif
#ifndef T_ATASCO
#define T_ATASCO 0.8f        /* s atorada antes de parar */
#endif
/* Entre ATASCO y ATASCO_CLARO puede ser una llanta atorada o solo un robot lento empujando a fondo, como al salir de
 * una esquina: ahí el reloj corre más despacio. 0.4 = para en 2 s en vez de 0.8 s. De fábrica las dos zonas cuentan igual. */
#ifndef ATASCO_CLARO
#define ATASCO_CLARO ATASCO
#endif
#ifndef ATASCO_DUDA
#define ATASCO_DUDA 1.0f
#endif
#ifndef R_MOTOR
#define R_MOTOR 7.5f         /* ohms del motor: 12 V / 1.6 A trabado en el Silverback */
#endif
#ifndef Y_ATASCO
#ifdef I_MAX
#define Y_ATASCO (0.5f * I_MAX * R_MOTOR)
#else
#define Y_ATASCO (0.25f * V_MOTOR)   /* V: con menos no se revisa si está atorada */
#endif
#endif
#ifndef T_FILTRO_I
#define T_FILTRO_I 0.0017f  /* s: retraso de la medida de corriente, para comparar con el voltaje del mismo momento */
#endif
#ifndef T_CORRIENTE
#define T_CORRIENTE 0.012f   /* s: filtro de la velocidad medida con la corriente */
#endif
#ifndef T_BAT
#define T_BAT 0.3f           /* s girando para calcular el voltaje de la batería */
#endif
#ifndef E_ABIERTO
#define E_ABIERTO 50.0f     /* mm */
#endif
#ifndef BAJON
#define BAJON 0.93f
#endif
#ifndef TOPE_AG
#define TOPE_AG(a) (0.5f + 0.5f * (a))
#endif
#ifndef A_FIG
#define A_FIG 12.0f        /* m/s2 */
#endif
#ifndef X_IMU
#ifndef X_IMU
#define X_IMU 0.081f        /* m del eje al BMI270, hacia adelante */
#endif
#endif
#ifndef Y_IMU
#ifndef Y_IMU
#define Y_IMU 0.016f        /* m hacia la derecha */
#endif
#endif
#ifndef T_CON_A
#define T_CON_A 0.03f        /* s */
#endif
#ifndef A_DUDA
#define A_DUDA 6.0f          /* m/s2 */
#endif
#ifndef LADO
#define LADO 1
#endif
#ifndef T_LADO
#define T_LADO 0.2f          /* s */
#endif
#ifndef V_DUDA
#define V_DUDA 0.15f         /* m/s */
#endif
#ifndef LLENA_S
#define LLENA_S 0.85f
#endif
#ifndef D_LLENA
#define D_LLENA 0.02f        /* m */
#endif
#ifndef BAJA_BAT
#define BAJA_BAT 0.15f
#endif
#ifndef T_DIF
#define T_DIF 0.02f          /* s */
#endif
#ifndef S_GIRO
#define S_GIRO 0.15f         /* m/s de duda de cada dato */
#endif
#ifndef S_VEL
#define S_VEL 0.3f
#endif
#ifndef TOPE_A
#define TOPE_A 0.8f
#endif
#ifndef PATINA
#define PATINA 0.05f         /* al empujar, la llanta patina un poco: parte del voltaje se va en eso */
#endif
#ifndef MIN_DIF
#define MIN_DIF 4.0f         /* V de diferencia entre llantas para que el cálculo valga */
#endif
/* Velocidad sin encoders. El modelo del motor adivina el cambio de cada paso; la corriente que mide el driver
 * (DRV8874, pata IPROPI) dice cuánto voltaje se pierde en el embobinado, y el resto es velocidad. */
static float velocidad(sl_robot *r, float base, float dt) {
    float v = r->v + dt * lim((base / V_POR_MS - r->v) / T_MOTOR, -A_AGARRE, A_AGARRE), m = 0, ax = 0; int i;
    if (!r->mide_i) return v;
    if (r->mide_a) {   /* el acelerómetro siente el frenado de verdad, aunque patinen las llantas. Va adelante del eje: quitarle lo que siente por girar */
        r->dgiro += lim(dt / 0.004f, 0, 1) * ((r->giro - r->giro_a) / dt - r->dgiro); r->giro_a = r->giro;
        ax = r->acel + X_IMU * r->giro * r->giro + Y_IMU * r->dgiro;
        /* derrape: lo que se siente de lado menos lo que toca por ir en curva (positivo a la derecha) */
        r->v_lat += dt * (lim(r->acel_y - X_IMU * r->dgiro + Y_IMU * r->giro * r->giro - r->v * r->giro, -30, 30) - r->v_lat / T_LADO);
        if (LADO) ax += r->v_lat * r->giro;
        v = r->v + dt * lim(ax, -30, 30);
    }
    float q[2] = {0, 0}, du, err, mejor = 1e9f;
    for (i = 0; i < 2; i++) r->u_fil[i] += lim(dt / T_FILTRO_I, 0, 1) * (r->u_ant[i] - r->u_fil[i]);
    /* Llanta atorada: casi todo el voltaje se vuelve corriente porque el motor no gira. Si dura, parar todo antes de que se queme. */
    for (i = 0; i < 2; i++) {
        float y = fabsf(r->u_fil[i]) * r->bat;
        float z = r->corriente[i] * R_MOTOR;
        r->t_atasco[i] += y > Y_ATASCO && z > ATASCO * y ? (z > ATASCO_CLARO * y ? dt : ATASCO_DUDA * dt) : -2 * dt;
        if (r->t_atasco[i] < 0) r->t_atasco[i] = 0;
        if (r->t_atasco[i] > T_ATASCO) r->detenido = r->atasco = 1;
    }
    /* El driver da la corriente sin signo (empujando o frenando). De las cuatro combinaciones vale la que
     * cuadra con el giro que mide el giroscopio y con la velocidad que ya llevaba. giro positivo = a la derecha. */
    for (i = 0; i < 4; i++) {
        float a = (i & 1 ? r->corriente[0] : -r->corriente[0]) * R_MOTOR, b = (i & 2 ? r->corriente[1] : -r->corriente[1]) * R_MOTOR;
        float izq = (r->bat * r->u_fil[0] - a) / V_POR_MS, der = (r->bat * r->u_fil[1] - b) / V_POR_MS;
        float e1 = (izq - der - VIA * r->giro) / S_GIRO, e2 = (0.5f * (izq + der) - v) / S_VEL, z = e1 * e1 + e2 * e2;
        if (z < mejor) { mejor = z; q[0] = a; q[1] = b; m = izq + der; }
    }
    /* La diferencia entre llantas ya la mide el giroscopio: lo que no cuadre es que la batería no trae el voltaje supuesto */
    r->f_du += lim(dt / T_DIF, 0, 1) * (r->u_fil[0] - r->u_fil[1] - r->f_du);
    r->f_q += lim(dt / T_DIF, 0, 1) * ((q[0] - q[1]) * (1 + PATINA) + V_POR_MS * VIA * r->giro - r->f_q);
    du = r->f_du; err = r->bat * du - r->f_q;
    if (fabsf(du) > MIN_DIF) r->bat = lim(r->bat - lim(dt / T_BAT, 0, 1) * lim(err / du, -0.3f, 0.3f) * (err / du > 0 ? BAJA_BAT : 1), 0.8f, 1.15f);   /* patinar solo engaña hacia abajo: bajar despacio */
    if (r->mide_a) {   /* si acelera o frena fuerte, la llanta puede ir patinando: hacerle menos caso */
        r->f_ax += lim(dt / 0.005f, 0, 1) * (fabsf(ax) - r->f_ax);
        r->f_dv += lim(dt / 0.005f, 0, 1) * (0.5f * m - v - r->f_dv);
        return v + lim(dt / (T_CON_A * (1 + r->f_ax * r->f_ax / (A_DUDA * A_DUDA) + r->f_dv * r->f_dv / (V_DUDA * V_DUDA))), 0, 1) * (0.5f * m - v);
    }
    v += lim(dt / T_CORRIENTE, 0, 1) * (0.5f * m - v);
    return r->v + lim(v - r->v, -TOPE_A * A_AGARRE * dt, TOPE_A * A_AGARRE * dt);   /* más que el agarre no puede frenar: son las llantas patinando */
}

static sl_salida paso(sl_robot *r, const float leido[SL_SENSORES], float d_izq, float d_der, float dt) {
    const sl_param *p = &r->p;
    sl_salida u = {0, 0, 0};
    float suma = 0, dif, base, previo = 0, d = 0.5f * (d_izq + d_der);
    int i;

    float linea[SL_SENSORES], mejor = 1e9f, nuevo = 0; int duda = 0, firme = 0, ancha = 0, j;
    for (i = 0; i < SL_SENSORES; i++) { linea[i] = leido[i]; suma += leido[i] > UMBRAL ? leido[i] : 0; }
    if (r->modo == SL_GIRO) {
        /* La línea no puede saltar: si nada cerca de donde iba encaja con el molde, se sigue como
         * iba. Si ahí encaja el molde del otro color, el tramo está invertido. */
        /* Se cuenta en metros recorridos, no en tiempo: así funciona a cualquier velocidad */
        float dx = (r->v > 0.2f ? r->v : 0.2f) * dt, c = 0, z = 0, tol = 5 + ABRE * r->d_duda, a = 7, b = 7, q = 0;
        /* Una barra atravesada llena toda la regleta; la punta de una figura, nunca. Al salir de la barra de lado, lo último que se ve en una orilla no es otra línea. */
        r->d_llena = suma > LLENA_S * SL_SENSORES ? D_LLENA : r->d_llena - dx;
        if (r->d_llena > 0 && fmaxf(leido[0], leido[1]) > 0.5f && fmaxf(leido[SL_SENSORES - 1], leido[SL_SENSORES - 2]) > 0.5f && leido[SL_SENSORES / 2] < UMBRAL && leido[SL_SENSORES / 2 - 1] < UMBRAL) r->d_llena = 0;   /* un arco de frente sí se abre, a los dos lados */
        r->abre = PISTA_COMUN || r->forz || r->d_llena > 0 ? 0 : punta(r, leido, suma, dx);
        /* Al acabar un tramo blanco hay un instante en que casi no se ve negro: eso no es el lado de una figura */
        r->d_tras = r->invertido ? D_TRAS : r->d_tras - dx;
        if (suma < 0.3f || r->abre) r->invertido = 0;                 /* todo blanco: hueco normal */
        /* Indicios: más negro del que cabe en una línea, o dos franjas a la vez. Sin ellos no se
         * cambia nada de lo que ya funciona en una pista normal. */
        for (i = 0, j = 0; i < SL_SENSORES; i++) j += leido[i] > 0.4f && (i == 0 || leido[i - 1] <= 0.4f);
        r->d_indicio = j > 1 || suma > NEGRO ? D_INDICIO : r->d_indicio - dx;
        if (PISTA_COMUN == 1) r->d_indicio = 0;
        /* La línea iba en la orilla de la regleta y "brincó" hacia el centro: una línea no hace eso. Es el borde de un tramo
         * blanco, y la línea blanca sigue donde iba la negra. e_l es e con el brinco recortado. */
        if (r->invertido || r->fig || r->forz || r->abre || r->v < 0.3f) { r->e_l = r->e; r->d_l = r->d_vac = 0; }
        else if (suma < 0.3f || r->t_perdida > 0 || r->hueco > 0) { r->d_vac += dx; if (r->d_vac > D_VAC) { r->e_l = r->e; r->d_l = 0; } }   /* en el cambio de color hay un instante sin negro */
        else { r->d_vac = 0; r->d_l += dx; if (r->d_l < 0.02f) r->e_l = r->e; else r->e_l += lim(r->e - r->e_l, -SUBE_E * dx, SUBE_E * dx); }
        if (!PISTA_COMUN && BORDE_B > 0 && r->d_l > 0.02f && !r->invertido && !r->fig && !r->forz && !r->abre && fabsf(r->e_l) > 15 && (r->e_l - r->e) * (r->e_l > 0 ? 1.0f : -1.0f) > BORDE_B
            && suma > 0.8f && molde(leido, 1, 0, r->e_l, 7, &q) < ENCAJA) {
#ifdef DEPURA
            fprintf(stderr, "BRINCA e%.0f el%.0f q%.0f v%.2f mac%.3f jun%.3f anc%.3f dfig%.2f dl%.2f |", (double)r->e, (double)r->e_l, (double)q, (double)r->v, (double)r->d_maciza, (double)r->d_junta, (double)r->d_ancha, (double)r->d_fig, (double)r->d_l); for (i = 0; i < SL_SENSORES; i++) fprintf(stderr, "%2.0f ", (double)leido[i] * 10); fprintf(stderr, "\n");
#endif
            r->invertido = 1; r->d_cambio = r->d_duda = 0; firme = 1; nuevo = r->e = r->e_ant = q; goto listo;
        }
        if (suma < 0.3f || (!r->invertido && r->d_indicio <= 0)) r->d_duda = r->d_cambio = 0;
        else if (r->t_perdida == 0 && r->hueco == 0) {
            float w = 0;
            /* Cambio de color de golpe: donde iba la línea negra ahora hay una blanca con negro a los dos lados. Una bifurcación
             * se abre poco a poco, primero se ve maciza; esto aparece en un par de centímetros. */
            if (COLOR_GOLPE > 0 && !r->invertido && !r->fig && !r->forz && !r->abre && r->d_junta < COLOR_GOLPE && r->d_maciza < 0.5f * D_MACIZA && suma > 2.2f && molde(leido, 1, 1, r->e_ref, 9, &q) < ENCAJA) {
                r->d_cambio += dx; firme = 1; nuevo = q;
#ifdef DEPURA
                fprintf(stderr, "GOLPE maciza%.4f ancha%.4f junta%.4f suma%.1f q%.0f eref%.0f\n", r->d_maciza, r->d_ancha, r->d_junta, suma, q, r->e_ref);
#endif
                if (r->d_cambio > D_CAMBIO) { r->invertido = 1; r->d_cambio = r->d_duda = 0; }
                goto listo;
            }
            /* Primero lo más simple: la línea negra sigue donde estaba, aunque tenga algo pegado */
            if (!r->invertido && orillas(leido, r->e, r->w_est, &c, &w) < fminf(TOL_ORILLA + ABRE_ORILLA * r->d_sin, TOL_MAX) && r->d_pegada < 0.6f && fabsf(c - r->e) < SALTO_E + ABRE_ORILLA * r->d_sin) {
                r->d_pegada = w > ANCHO_CRUCE + 10 ? r->d_pegada + dx : 0;     /* solo una orilla a la vista: hasta 60 cm */
                firme = 1; nuevo = c; r->d_duda = r->d_cambio = 0; goto listo;
            }
            a = molde(leido, r->invertido, 0, r->e, tol, &c);
            b = molde(leido, !r->invertido, 1, r->e, tol, &z);
            /* Para creer que es blanca hay que verle los dos bordes */
            if (!r->invertido && (r->fig || r->abre || (r->d_maciza > D_MACIZA && r->d_abre > 0 && r->d_abre < D_ESPERA) || fabsf(z) > 22 + EXTRA)) b = 9;   /* rodeando una figura no hay tramos blancos */
            /* Una sola línea negra a la vista mientras se sigue la blanca: solo puede ser su borde si
             * queda pegada a ella y el otro borde está fuera de la barra. Si no, es la línea normal. */
            if (r->invertido && suma < 3 && molde(leido, 0, 1, 0, 30 + EXTRA, &q) < 0.5f * ENCAJA
                && !(fabsf(r->e) > 17 + EXTRA && fabsf(fabsf(q - r->e) - 19) < 5)) { b = 0; a = 1; z = q; r->d_cambio -= (1 - LENTO) * dx; }
            /* Al revés: se sigue algo negro en la orilla y en medio hay una línea blanca clarísima */
            if (!r->invertido && fabsf(r->e) > 17 && suma > 3.4f && molde(leido, 1, 1, 0, 20, &q) < 0.5f * ENCAJA) { b = 0; a = 1; z = q; r->d_cambio -= (1 - LENTO) * dx; }
            r->d_cambio = b < ENCAJA && b < a ? r->d_cambio + dx : 0;
            if (!r->invertido && r->d_ancha > D_ANCHA && r->d_izq < D_RAMA && r->d_der < D_RAMA) r->d_cambio = 0;
            if (r->d_cambio > D_CAMBIO) { r->invertido = !r->invertido; firme = 1; nuevo = z; }
            else if (a < ENCAJA && a < b) { firme = 1; nuevo = c; }
            else {
                /* En la orilla de la barra la línea se ve a medias y el molde no sirve */
                duda = r->invertido || fabsf(r->e) < ORILLA || suma > 2.5f;
                r->d_duda = duda ? r->d_duda + dx : 0;
                if (r->d_duda > D_DUDA && r->invertido && r->d_duda < CERCA && molde(leido, 1, 0, r->e, 12, &c) < 2 * ENCAJA) {   /* borrosa pero en su lugar: no saltar a otra */
                    firme = 1; nuevo = c; duda = 0;
                } else if (r->d_duda > D_DUDA) {                      /* buscar en toda la barra */
                    a = molde(leido, 0, 1, 0, 34 + EXTRA, &c); b = molde(leido, 1, 1, 0, 22 + EXTRA, &z);
                    if (a < ENCAJA || b < ENCAJA) { r->invertido = b < a; firme = 1; nuevo = b < a ? z : c; }
                    if (firme || !r->invertido) duda = 0;
                }
            }
            if (firme) { if (!(r->invertido && r->d_duda > D_DUDA && a >= ENCAJA)) r->d_duda = 0; if (r->d_cambio > D_CAMBIO) r->d_cambio = 0; }
        }
    listo:
#ifdef DEPURA
        if (suma > 0.3f) { fprintf(stderr, "COLOR a%.2f b%.2f c%.0f z%.0f dc%.4f abre%d fir%d nv%.0f e%.0f duda%.3f pega%.2f |", (double)a, (double)b, c, z, r->d_cambio, r->abre, firme, nuevo, r->e, r->d_duda, r->d_pegada); for (i = 0; i < SL_SENSORES; i++) fprintf(stderr, "%2.0f ", leido[i] * 10); fprintf(stderr, "\n"); }
#endif
        r->d_sin = firme ? 0 : r->d_sin + dx;
#ifdef SL_REGLETA16
        if (!r->abre && r->d_llena <= 0 && afuera(r, &c)) { firme = 1; duda = 0; nuevo = c; r->d_duda = r->d_cambio = r->d_sin = 0; r->d_giro += r->v * dt; }
        else
#endif
        if (r->d_tras > 0 && !r->invertido && !r->forz && !r->fig && suma < 1.0f) {
            r->d_izq = r->d_der = 1; r->d_ancha = 0; firme = 1; nuevo = r->e;
        } else
        if (rodear(r, p->x_g, leido, suma, &nuevo, &firme, dt)) {
            if (r->detenido) return u;
            r->e = r->e_ant = (CENTRO * PASO_MM + 5) * (float)r->forz; r->de = 0; r->t += dt;
            r->d_duda = r->d_cambio = r->t_negro = r->d_raro = 0; r->k_guia = r->k_freno = 0;
            float vg = r->fig || r->esquina ? p->vg : p->vg2, vb = r->fig || r->esquina ? p->vb : p->vb2;
            r->w_ref = p->wg;
            if (r->barra && !r->atras && r->fig) {         /* recorrer la barra con la nariz: avanzar según lo girado, y no girar más rápido de lo que avanza */
                float g = fabsf(r->th - r->th_f), z = R_BARRA * BRAZO * sinf(g < 1.57f ? g : 1.57f), w = (r->v + M_BARRA) / (z + 0.01f);
                if (g > 0.15f && r->w_ref > w) r->w_ref = w > 2 ? w : 2;
                vg = z * p->wg; if (vb < vg + 0.4f) vb = vg + 0.4f;
            }
            r->w_ref *= (float)r->forz; r->v_meta = vg;
            if (r->arco) {
                r->w_ref = r->w_arco; r->v_meta = r->v_arco;
                dif = lim(V_POR_MS * VIA / 2 * r->w_ref + p->kw * (r->w_ref - r->giro), -V_MOTOR, V_MOTOR);
                base = lim(r->v_arco * V_POR_MS + p->kv * (r->v_arco - r->v), -V_MOTOR + fabsf(dif), V_MOTOR - fabsf(dif));
            } else if (r->atras) {
                dif = lim(p->kw * (0 - r->giro), -0.4f * V_MOTOR, 0.4f * V_MOTOR);
                base = r->barra == 2 ? (r->v < 0 || !OTRA_VEZ ? V_MOTOR : lim(V_VUELVE * V_POR_MS + p->kv * (V_VUELVE - r->v), -V_MOTOR, V_MOTOR)) : r->v > 0 ? -V_MOTOR : lim(-p->v_at * V_POR_MS + p->kv * (-p->v_at - r->v), -V_MOTOR, V_MOTOR);
                base = lim(base, -V_MOTOR + fabsf(dif), V_MOTOR - fabsf(dif));
            } else if (r->v > vb) {                        /* primero frenar con las dos llantas y luego girar */
                dif = lim(p->kw * (r->w_ref - r->giro), -p->rp * V_MOTOR, p->rp * V_MOTOR); base = -V_MOTOR + fabsf(dif);
            } else if (r->v < -V_REGRESA) {                /* viene de regresar: frenar antes de girar */
                dif = lim(p->kw * (r->w_ref - r->giro), -p->rp * V_MOTOR, p->rp * V_MOTOR); base = V_MOTOR - fabsf(dif);
            } else {
                dif = lim(V_POR_MS * VIA / 2 * r->w_ref + p->kw * (r->w_ref - r->giro), -V_MOTOR, V_MOTOR);
                base = lim(vg * V_POR_MS + p->kv * (vg - r->v), -V_MOTOR + fabsf(dif), V_MOTOR - fabsf(dif));
            }
            u.v_izq = base + dif; u.v_der = base - dif;
            r->v = velocidad(r, base, dt);
            u.turbina = p->turbina * lim(r->t / T_SUAVE, 0, 1);
            return u;
        }
        if (r->invertido) for (i = 0; i < SL_SENSORES; i++) linea[i] = 1 - leido[i];
    }
    if (r->recto > 0 && r->v > 0) r->recto -= r->v * dt;
    /* Se separa lo negro en franjas y se sigue la más cercana a donde iba la línea */
    if (firme) mejor = fabsf(nuevo - r->e);
    else { float w = 0; mejor = franja(linea, r->e, &nuevo, &w); ancha = w > ANCHO_CRUCE; }
    /* Cruce dentro de un tramo punteado: la única línea a la vista puede ser la otra. Durante
     * 10 cm solo se acepta la que siga cerca de donde iba la nuestra. */
    if (r->modo == SL_GIRO) {
        if (ancha && r->t_ciego > 0) r->tras_cruce = 0.1f;
        else if (r->tras_cruce > 0) {
            float x = 0.1f - r->tras_cruce;
            r->tras_cruce -= r->v * dt;
            if (mejor < 1e8f && mejor > 6 + x * x / 0.35f * 1000) mejor = 1e9f;
        }
    }
    if (duda) { ancha = 1; mejor = 0; }           /* sin reconocer la línea: seguir como iba */
    /* La línea blanca se salió por la orilla: seguir girando hacia allá, no soltar la curva ni acelerar */
    r->d_inv = r->invertido ? r->d_inv + r->v * dt : 0;
    int fuera = duda && r->invertido && r->d_inv > D_INV && r->modo == SL_GIRO && fabsf(r->e) > E_SALE;
    if (fuera) r->e = (CENTRO * PASO_MM + 5) * (r->e > 0 ? 1.0f : -1.0f);
    if (mejor < 1e8f && !ancha) {
        r->e = nuevo;
        r->busca = r->regresa = 0;
        if (r->e != 0) r->lado = r->e > 0 ? 1 : -1;
        r->d_hueco = 0;
        r->t_perdida = r->hueco = 0;
    } else if (ancha) {
        r->e_ant = r->e;                 /* cruce: seguir como iba */
    } else if (r->hueco > 0 || (r->t_perdida == 0 && fabsf(r->e) < E_HUECO)) {
        if (r->d_hueco == 0) r->l_hueco = r->recto > 0 ? 0.30f : fabsf(r->e) > E_ESQUINA || fabsf(r->giro) > G_ESQUINA ? D_ESQUINA : D_HUECO;
        r->hueco += dt;    /* línea punteada: seguir derecho */
        r->e *= 1 - lim(dt / 0.03f, 0, 1);
        r->e_ant = r->e;
        r->d_hueco += r->v * dt;
        if (!PISTA_COMUN && r->modo == SL_GIRO && r->d_hueco > r->l_hueco && !r->busca && !r->regresa) {   /* no era un punteado sino una esquina: regresar a donde se acabó la línea y girar */
            r->forz = r->lado; r->sal = 2; r->g_min = GIRO_MIN; r->barra = r->dos = 0; r->esquina = r->atras = r->regresa = 1;
            r->x_pasa = r->d_hueco; r->th_f = r->th; r->t_forz = r->hueco = 0; r->d_izq = r->d_der = 1;
            if (!r->fig) { r->fig = 1; r->d_fig = r->d_alin = 0; ruta(r); }
        } else if (r->hueco > (r->modo == SL_GIRO && !PISTA_COMUN ? 0.6f : T_HUECO)) r->detenido = 1;
    } else {
        r->e = (CENTRO * PASO_MM + 5) * (float)r->lado;   /* recordar por dónde se fue */
        r->t_perdida += dt;
        if (r->t_perdida > T_PERDIDA) r->detenido = 1;
    }
    /* Levantado o fuera de la pista, el QTR-8A lee todo negro. Una línea cruzada a 0.5 m/s
     * o más dura menos de 60 ms, así que no dispara este paro. */
    r->t_negro = suma > 0.75f * SL_SENSORES && !firme && !(r->invertido && mejor < 1e8f && !ancha) ? r->t_negro + dt : 0;
    if (r->t_negro > T_NEGRO) r->detenido = 1;
    /* Sin reconocer ninguna línea durante 25 cm (un cruce mide 2): detenerse */
    r->d_raro = r->modo == SL_GIRO && ancha ? r->d_raro + (r->v > 0.2f ? r->v : 0.2f) * dt : 0;
    if (r->d_raro > 0.25f) r->detenido = 1;
    /* Tope total sin ver nada, aunque esté regresando a buscar la línea */
    r->t_blanco = suma < 0.3f ? r->t_blanco + dt : 0;
    if (r->t_blanco > T_BLANCO) r->detenido = 1;
    if (r->detenido) return u;

    r->de += (dt / (p->filtro + dt)) * ((r->e - r->e_ant) / dt - r->de);
    r->e_ant = r->e;
    r->t += dt;
    r->s += d;

    if (r->modo == SL_MEMORIA && r->casillas > 1) {
        float v, k;
        if (d > 1e-5f) r->k_med += dt / (0.015f + dt) * ((d_izq - d_der) / VIA / d - r->k_med);
        sincronizar(r);
        v = r->veloc[casilla(r, r->s + p->adelanto)];
        /* Si se va alejando de la línea, soltar velocidad antes de perderla */
        v *= 1 - 0.5f * lim((fabsf(r->e) - E_LIBRE) / 14.0f, 0, 1);
        k = r->curva[casilla(r, r->s + p->ad_giro)];
        previo = p->giro * V_POR_MS * v * k * VIA / 2;
        base = v * V_POR_MS + p->kv * (v - d / dt);
    } else {
        float f = lim(fabsf(r->e) / p->e_freno, 0, 1);
        float meta = p->v_recta + (p->v_curva - p->v_recta) * f;
        float sube = (p->v_recta - p->v_curva) * dt / p->t_acel;
        r->base = meta > r->base + sube ? r->base + sube : meta;
        base = r->base * lim(r->t / T_SUAVE, 0, 1);
        if (r->modo == SL_APRENDER) aprender(r, d, d_izq - d_der);
    }
    if (r->modo == SL_GIRO) {
        /* La velocidad se estima con el voltaje aplicado (o con encoders, si los hay). */
        float w, v, k, sube, ciego = r->hueco > 0 || (ancha && !fuera);
        if (d != 0) r->v += lim(dt / 0.004f, 0, 1) * (d / dt - r->v);
        v = r->v > 0.3f ? r->v : 0.3f;
        k = r->giro / v;
        if (duda && CONSERVA && !fuera) ;                                     /* cambio de color: conservar la curva */
        else if (ciego) r->k_guia *= 1 - lim(dt / p->t_h, 0, 1);         /* hueco: soltar la curva poco a poco */
        else r->k_guia += dt / ((p->t_g > 0 ? p->t_g : 0.02f) + dt) * (k - r->k_guia);
        w = ciego ? v * r->k_guia
                  : v * (p->kg * r->k_guia + p->ke * r->e * (1 + p->kq * (r->e / 33) * (r->e / 33))) + p->kde * r->de;
        previo = p->ka * lim((w - r->w_ref) / dt, -3000, 3000);
        r->w_ref = w;
        /* Curva supuesta: la que ya se siente o la que anuncia el error. Sube al instante, baja lento. */
        k = fmaxf(fabsf(r->k_guia), p->ce * fabsf(r->e) + p->cd * fabsf(r->de));
        r->k_freno = k > r->k_freno ? k : r->k_freno + dt / (p->t_k + dt) * (k - r->k_freno);
        /* Se abrió de más en una curva normal: hay menos agarre del previsto. Ir más despacio lo que queda de la vuelta */
        if (fabsf(r->e) < 12) r->abierto = 0;
        else if (fabsf(r->e) > E_ABIERTO && !r->abierto && !r->fig && !r->forz && !ciego) { r->abierto = 1; r->agarre = fmaxf(r->agarre * BAJON, 0.5f); }
        v = sqrtf(p->a_lat * r->agarre / fmaxf(r->k_freno, 0.01f));
        /* Recta larga: acelerar. Al primer indicio de curva se vuelve a v_max y se frena a fondo. */
        r->d_recta = !ciego && !r->fig && fabsf(r->e) < p->e_r && fabsf(r->giro) < 0.6f * (r->v + 1) ? r->d_recta + r->v * dt
                   : ancha && fabsf(r->giro) < 1.0f ? r->d_recta : 0;
        sube = lim((r->d_recta - p->d_r) * p->g_r, 0, fmaxf(p->v_r - p->v_max, 0));
        if (v > (p->v_max + sube) * TOPE_AG(r->agarre)) v = (p->v_max + sube) * TOPE_AG(r->agarre);
        /* En un punteado no se ve venir la curva: ir a v_h hasta 0.15 s después del último hueco */
        r->t_ciego = r->hueco > 0 ? 0.15f : r->t_ciego - dt;
        if (r->t_ciego > 0 && v > p->v_h) v = p->v_h;
        if (r->fig && v > p->vf) v = p->vf;
        sube = p->a_acel * r->agarre * dt;
        r->v_meta = v > r->v_meta + sube ? r->v_meta + sube : fmaxf(v, r->v_meta - p->a_freno * r->agarre * dt);
        base = r->v_meta * V_POR_MS + p->kv * (r->v_meta - r->v);
        dif = V_POR_MS * VIA / 2 * w + p->kw * (w - r->giro) + previo;
#ifdef SL_PID   /* PID clásico sobre el error de línea, para comparar: el giroscopio no dirige. kp V/mm, kd V s/mm, ki V/(mm s) (usa el lugar de adelanto, que aquí no sirve) */
        if (!ciego) r->pid_i += r->e * dt;
        if (r->pid_i * r->e < 0 && fabsf(r->e) > 3) r->pid_i *= 1 - lim(dt / 0.02f, 0, 1);           /* al cruzar la línea, olvidar lo acumulado */
        if (p->adelanto > 0) r->pid_i = lim(r->pid_i, -0.5f * V_MOTOR / p->adelanto, 0.5f * V_MOTOR / p->adelanto);
        r->pid[0] = p->kp * r->e; r->pid[1] = p->adelanto * r->pid_i; r->pid[2] = p->kd * r->de;
        dif = r->pid[0] + r->pid[1] + r->pid[2];
#endif
        if (r->v > v + 0.25f) {                          /* viene demasiado rápido: primero frenar */
            dif = lim(dif, -p->rp * V_MOTOR, p->rp * V_MOTOR); base = -V_MOTOR; r->v_meta = v;
        }
    } else dif = p->kp * r->e + p->kd * r->de + previo;
    /* Si se satura, primero se conserva el giro y se sacrifica velocidad */
    dif = lim(dif, -V_MOTOR, V_MOTOR);
    base = lim(base, -V_MOTOR + fabsf(dif), V_MOTOR - fabsf(dif));
    u.v_izq = base + dif;
    u.v_der = base - dif;
    if (r->modo == SL_GIRO && d == 0) r->v = velocidad(r, base, dt);
    u.turbina = p->turbina * lim(r->t / T_SUAVE, 0, 1);
    return u;
}

sl_salida sl_paso(sl_robot *r, const float leido[SL_SENSORES], float d_izq, float d_der, float dt) {
    sl_salida u = paso(r, leido, d_izq, d_der, dt);
    /* No pedir más empuje del que aguantan las llantas: si patinan, la velocidad calculada se equivoca */
    if (r->modo == SL_GIRO && !r->detenido && (r->fig || r->forz || r->hueco > 0 || r->t_perdida > 0)) {
        float m = 0.5f * (u.v_izq + u.v_der), dif = 0.5f * (u.v_izq - u.v_der), c = V_POR_MS * r->v, t = V_POR_MS * A_FIG * T_MOTOR;
        m = lim(m, c - t, c + t); m = lim(m, -V_MOTOR + fabsf(dif), V_MOTOR - fabsf(dif));
        u.v_izq = m + dif; u.v_der = m - dif;
    }
    if (r->modo == SL_GIRO) {                          /* anotar por dónde va la línea */
        float z = r->th + r->giro * T_ATRAS, c = cosf(z), q = sinf(z);     /* el giroscopio llega un poco tarde */
        r->ox += r->v * c * dt; r->oy += r->v * q * dt; r->op += r->v * dt;
        if (r->fig || r->forz) r->rn = 0;
        else if (r->hueco <= 0 && r->t_perdida <= 0 && r->t > 0.05f && (!r->rn || r->op - r->rp[(r->rn - 1) % 40] > 0.005f)) {
            int k = r->rn % 40;
            r->rx[k] = r->ox + BRAZO * c - r->e * 1e-3f * q; r->ry[k] = r->oy + BRAZO * q + r->e * 1e-3f * c; r->rp[k] = r->op;
            if (++r->rn >= 80) r->rn -= 40;
        }
    }
#ifdef I_MAX   /* motores sin caja: trabados piden mucho más de lo que aguanta el driver. Se limita el voltaje para no llegar a su recorte,
               * porque recortando ya no se sabría qué voltaje recibe el motor ni a qué velocidad va */
    { float a = V_POR_MS * r->v, b = V_POR_MS * VIA / 2 * r->giro, t = I_MAX * R_MOTOR;
      u.v_izq = lim(u.v_izq, (a + b - t) / r->bat, (a + b + t) / r->bat); u.v_der = lim(u.v_der, (a - b - t) / r->bat, (a - b + t) / r->bat); }
#endif
    r->u_ant[0] = u.v_izq; r->u_ant[1] = u.v_der;
    return u;
}
