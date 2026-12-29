#if defined(__has_include)
#if __has_include("parametros.h")
#include "parametros.h"      /* en la tarjeta: medidas del robot */
#endif
#endif
#include "siguelineas.h"
#include <math.h>
#include <stdlib.h>
#include <string.h>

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
#define T_PERDIDA 0.30f      /* s sin línea antes de detenerse, si se fue por un lado */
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
#ifndef FIN_FIG
#define FIN_FIG 1.5f         /* m */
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
    r->giro = r->v = r->w_ref = r->k_freno = r->k_guia = r->v_meta = r->t_ciego = r->tras_cruce = r->d_cambio = r->d_duda = r->d_indicio = r->d_raro = r->d_sin = r->d_pegada = r->d_ancha = r->d_recta = r->x_pasa = r->e_ref = r->d_junta = 0; r->d_giro = 1;
    r->w_est = 19;
    r->th = r->th0 = r->th_f = r->y = r->d_alin = r->d_fig = r->t_forz = 0;
    r->d_izq = r->d_der = 1;
    r->sal = r->atras = r->esquina = r->fig = r->forz = r->vio_blanco = 0;
    r->lado = r->detenido = r->en_curva = r->invertido = 0;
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
        r->y += r->v * sinf(-dif) * dt; r->d_fig += dx;
        r->d_alin = fabsf(dif) < 0.3f ? r->d_alin + dx : 0;
        if (r->d_alin > 0.35f || (r->d_alin > D_FIN && fabsf(r->y + BRAZO * sinf(-dif)) < Y_FIN && r->d_fig > 0.2f) || r->d_fig > FIN_FIG) r->fig = CORTA && r->forz ? 1 : 0;
        r->d_rev = fabsf(dif) > 2.6f && fabsf(r->y) < 0.15f && suma > 0.3f && suma < 2.6f && !r->forz ? r->d_rev + dx : 0;
        if (r->d_rev > D_REV) {                        /* salió por donde entró: darse la vuelta y volver a intentar */
            r->d_rev = r->d_fig = r->d_alin = r->y = 0; r->forz = lado = dif > 0 ? 1 : -1; r->sal = 2; r->g_min = 2.4f; r->vio_blanco = 1; r->esquina = 1; r->atras = 0;
            r->x_pasa = 0; r->th_f = r->th; r->t_forz = 0; r->d_izq = r->d_der = 1; r->lado = r->forz;
            return 1;
        }
    }
    lado = dif > 0 ? 1 : -1;
    if (r->forz) {
        float g = (r->th - r->th_f) * (float)r->forz;
        r->t_forz += dt;
        if (r->atras) {                                /* frenar y regresar derecho hasta volver a ver la esquina */
            r->x_pasa += r->v * dt;
            if (VER_BARRA && r->barra) {               /* barra atravesada: volver a verla dice dónde está de verdad */
                if (r->barra == 1 && r->v < 0 && suma > 2.6f && v[SL_SENSORES / 2 - 1] > UMBRAL && v[SL_SENSORES / 2] > UMBRAL) { r->barra = 2; r->x_pasa = 0; }
                if (r->barra == 2 ? r->v > 0 && r->x_pasa > X_ADEL : r->t_forz > T_VER) { r->atras = 0; r->vio_blanco = 1; r->t_forz = 0; r->th_f = r->th; }
                return 1;
            }
            if (r->v < 0.1f && (suma > 2.6f || r->x_pasa - 0.5f * r->v * r->v / A_AGARRE < p_xg - (r->barra ? X_BARRA : 0) || r->t_forz > 0.4f)) { r->atras = 0; r->vio_blanco = 1; r->t_forz = 0; r->th_f = r->th; }
            return 1;
        }
        if (suma < 0.3f) r->vio_blanco = 1;
        if (g > (r->g_min > 1 && r->sal ? 3.8f : 2.9f) || r->t_forz > 0.6f) { r->detenido = 1; return 1; }
        if (r->sal == 1 && DOS) {                      /* la primera línea separada que viene del lado de la salida es la salida */
            int n = 0; for (i = 0; i < SL_SENSORES; i++) n += v[i] > UMBRAL && (i == 0 || v[i - 1] <= UMBRAL);
            if (n > 1) r->dos = 1;
            if (r->dos && franja(v, orilla * (float)r->forz, &c, &a) < 1e8f && a >= ANCHO_CRUCE - 10) {   /* pegada a la figura: vale su orilla */
                for (i = r->forz > 0 ? SL_SENSORES - 1 : 0; v[i] <= UMBRAL; i -= r->forz) ;
                c = ((float)i - CENTRO) * PASO_MM + (float)r->forz * ((v[i] - 0.5f) * PASO_MM - 9.5f); a = 19;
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
        r->sal = r->dos = 0; r->d_giro = 0; r->forz = 0; r->e = r->e_ant = c; r->de = 0; *nuevo = c; *firme = 1; r->d_izq = r->d_der = 1; r->d_sin = 0;
        r->t_perdida = r->hueco = 0;
        return 0;
    }
    if (HUECO_FIG && r->fig && r->d_fig < 0.10f && r->hueco > 0 && suma < 0.3f && !r->invertido) r->hueco = 0;   /* recién abierta la línea no hay punteado: es la figura */
    if (r->invertido || r->t_ciego > 0 || r->hueco > 0) return 0;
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
        if (r->fig && fabsf(dif) < 0.45f && fabsf(r->y) > 0.05f) { der = r->y < 0; izq = !der; }
        r->barra = izq && der;
        if (r->fig && r->d_fig > 0.10f && fabsf(dif) > 0.3f && r->y * (float)lado > -0.02f) { der = lado > 0; izq = !der; }   /* ya venía de regreso a la ruta: la salida */
        if (izq && der) {
            if (r->fig && fabsf(dif) > 0.3f) r->forz = lado;
            else { r->forz = 1; if (!r->fig) { r->fig = 1; r->th0 = r->th; r->y = r->d_fig = r->d_alin = 0; } }
        } else r->forz = der ? 1 : -1;
        r->vio_blanco = 1;
    } else if (r->fig && fabsf(dif) > 0.62f && (lado > 0 ? r->d_der : r->d_izq) < 0.001f && r->d_fig > 0.05f
               && (r->d_giro >= D_GIRO || (r->y * (float)lado > 0.02f && fabsf(r->giro) < 3))) {
        r->sal = 1; r->g_min = lim(fabsf(dif) - 0.65f, 0.05f, GIRO_MIN);     /* la salida apunta hacia th0 */
        r->forz = lado; r->vio_blanco = 0;             /* la salida queda de este lado */
    } else if (r->d_giro < D_GIRO) { r->d_izq = r->d_der = 1; r->d_ancha = 0; return 0;
    } else if (abre || (blanco_en_e && r->d_ancha > D_ANCHA && izq && der && r->d_izq < D_RAMA && r->d_der < D_RAMA)) {   /* se abre en dos */
        if (!r->fig) { r->fig = 1; r->th0 = r->th; r->y = r->d_fig = r->d_alin = 0; lado = 1; }
        franja(v, 14.0f * (float)lado, &c, &a);
        r->e = r->e_ant = *nuevo = c; *firme = 1; r->d_izq = r->d_der = 1; r->d_sin = r->d_ancha = 0; r->lado = c > 0 ? 1 : -1;
        return 0;
    }
    if (r->forz) { r->dos = 0; r->esquina = !curva; r->atras = !curva && !(r->sal && S_ATRAS); r->x_pasa = 0; r->th_f = r->th; r->t_forz = 0; r->d_izq = r->d_der = 1; r->lado = r->forz; }
    return r->forz != 0;
}

#ifdef SL_REGLETA16
#ifndef COMBA
#define COMBA 3.25f          /* 1/m: el sensor a x metros del centro queda COMBA*x*x más atrás */
#endif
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
    for (i = 0; i < SL_SENSORES; i++) {
        float x = ((float)i - CENTRO) * PASO_MM * 0.001f, f, mejor = 1e9f;
        /* lugar que hay que mirar: de frente, donde van las orillas; en reversa, donde va el centro */
        float meta = r->reg_x[b] + COMBA * x * x - (r->v >= 0 ? COMBA * x0 * x0 : 0);
        for (k = 0, j = c = b; k <= n; k++, c = (c + SL_COLA - 1) % SL_COLA) {
            f = fabsf(r->reg_x[c] - meta);
            if (f < mejor - 1e-5f) { mejor = f; j = c; }
        }
        f = (x + BRAZO * (r->reg_g[b] - r->reg_g[j])) * 1000 / SL_PASO16 + (SL_FISICOS - 1) * 0.5f;
        f = f < 0 ? 0 : f > SL_FISICOS - 1.001f ? SL_FISICOS - 1.001f : f;
        k = (int)f; f -= (float)k;
        linea[i] = r->reg_f[j][k] * (1 - f) + r->reg_f[j][k + 1] * f;
    }
}
#endif

sl_salida sl_paso(sl_robot *r, const float leido[SL_SENSORES], float d_izq, float d_der, float dt) {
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
        float dx = (r->v > 0.2f ? r->v : 0.2f) * dt, c = 0, z = 0, tol = 5 + ABRE * r->d_duda, a, b, q = 0;
        if (suma < 0.3f) r->invertido = 0;                            /* todo blanco: hueco normal */
        /* Indicios: más negro del que cabe en una línea, o dos franjas a la vez. Sin ellos no se
         * cambia nada de lo que ya funciona en una pista normal. */
        for (i = 0, j = 0; i < SL_SENSORES; i++) j += leido[i] > 0.4f && (i == 0 || leido[i - 1] <= 0.4f);
        r->d_indicio = j > 1 || suma > NEGRO ? D_INDICIO : r->d_indicio - dx;
        if (suma < 0.3f || (!r->invertido && r->d_indicio <= 0)) r->d_duda = r->d_cambio = 0;
        else if (r->t_perdida == 0 && r->hueco == 0) {
            float w = 0;
            /* Primero lo más simple: la línea negra sigue donde estaba, aunque tenga algo pegado */
            if (!r->invertido && orillas(leido, r->e, r->w_est, &c, &w) < fminf(TOL_ORILLA + ABRE_ORILLA * r->d_sin, TOL_MAX) && r->d_pegada < 0.6f) {
                r->d_pegada = w > ANCHO_CRUCE + 10 ? r->d_pegada + dx : 0;     /* solo una orilla a la vista: hasta 60 cm */
                firme = 1; nuevo = c; r->d_duda = r->d_cambio = 0; goto listo;
            }
            a = molde(leido, r->invertido, 0, r->e, tol, &c);
            b = molde(leido, !r->invertido, 1, r->e, tol, &z);
            /* Para creer que es blanca hay que verle los dos bordes */
            if (!r->invertido && (r->fig || fabsf(z) > 22 + EXTRA)) b = 9;   /* rodeando una figura no hay tramos blancos */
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
                if (r->d_duda > D_DUDA) {                             /* buscar en toda la barra */
                    a = molde(leido, 0, 1, 0, 34 + EXTRA, &c); b = molde(leido, 1, 1, 0, 22 + EXTRA, &z);
                    if (a < ENCAJA || b < ENCAJA) { r->invertido = b < a; firme = 1; nuevo = b < a ? z : c; }
                    if (firme || !r->invertido) duda = 0;
                }
            }
            if (firme) { r->d_duda = 0; if (r->d_cambio > D_CAMBIO) r->d_cambio = 0; }
        }
    listo:
        r->d_sin = firme ? 0 : r->d_sin + dx;
        if (rodear(r, p->x_g, leido, suma, &nuevo, &firme, dt)) {
            if (r->detenido) return u;
            r->e = r->e_ant = (CENTRO * PASO_MM + 5) * (float)r->forz; r->de = 0; r->t += dt;
            r->d_duda = r->d_cambio = r->t_negro = r->d_raro = 0; r->k_guia = r->k_freno = 0;
            float vg = r->fig || r->esquina ? p->vg : p->vg2, vb = r->fig || r->esquina ? p->vb : p->vb2;
            r->w_ref = p->wg * (float)r->forz; r->v_meta = vg;
            if (r->atras) {
                dif = lim(p->kw * (0 - r->giro), -0.4f * V_MOTOR, 0.4f * V_MOTOR);
                base = r->barra == 2 ? V_MOTOR : r->v > 0 ? -V_MOTOR : lim(-p->v_at * V_POR_MS + p->kv * (-p->v_at - r->v), -V_MOTOR, V_MOTOR);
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
            r->v += dt * lim((base / V_POR_MS - r->v) / T_MOTOR, -A_AGARRE, A_AGARRE);
            u.turbina = p->turbina * lim(r->t / T_SUAVE, 0, 1);
            return u;
        }
        if (r->invertido) for (i = 0; i < SL_SENSORES; i++) linea[i] = 1 - leido[i];
    }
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
    if (mejor < 1e8f && !ancha) {
        r->e = nuevo;
        if (r->e != 0) r->lado = r->e > 0 ? 1 : -1;
        r->t_perdida = r->hueco = 0;
    } else if (ancha) {
        r->e_ant = r->e;                 /* cruce: seguir como iba */
    } else if (r->hueco > 0 || (r->t_perdida == 0 && fabsf(r->e) < E_HUECO)) {
        r->hueco += dt;    /* línea punteada: seguir derecho */
        r->e *= 1 - lim(dt / 0.03f, 0, 1);
        r->e_ant = r->e;
        if (r->hueco > T_HUECO) r->detenido = 1;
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
        float w, v, k, sube, ciego = r->hueco > 0 || ancha;
        if (d != 0) r->v += lim(dt / 0.004f, 0, 1) * (d / dt - r->v);
        v = r->v > 0.3f ? r->v : 0.3f;
        k = r->giro / v;
        if (duda && CONSERVA) ;                                     /* cambio de color: conservar la curva */
        else if (ciego) r->k_guia *= 1 - lim(dt / p->t_h, 0, 1);         /* hueco: soltar la curva poco a poco */
        else r->k_guia += dt / ((p->t_g > 0 ? p->t_g : 0.02f) + dt) * (k - r->k_guia);
        w = ciego ? v * r->k_guia
                  : v * (p->kg * r->k_guia + p->ke * r->e * (1 + p->kq * (r->e / 33) * (r->e / 33))) + p->kde * r->de;
        previo = p->ka * lim((w - r->w_ref) / dt, -3000, 3000);
        r->w_ref = w;
        /* Curva supuesta: la que ya se siente o la que anuncia el error. Sube al instante, baja lento. */
        k = fmaxf(fabsf(r->k_guia), p->ce * fabsf(r->e) + p->cd * fabsf(r->de));
        r->k_freno = k > r->k_freno ? k : r->k_freno + dt / (p->t_k + dt) * (k - r->k_freno);
        v = sqrtf(p->a_lat / fmaxf(r->k_freno, 0.01f));
        /* Recta larga: acelerar. Al primer indicio de curva se vuelve a v_max y se frena a fondo. */
        r->d_recta = !ciego && !r->fig && fabsf(r->e) < p->e_r && fabsf(r->giro) < 0.6f * (r->v + 1) ? r->d_recta + r->v * dt
                   : ancha && fabsf(r->giro) < 1.0f ? r->d_recta : 0;
        sube = lim((r->d_recta - p->d_r) * p->g_r, 0, fmaxf(p->v_r - p->v_max, 0));
        if (v > p->v_max + sube) v = p->v_max + sube;
        /* En un punteado no se ve venir la curva: ir a v_h hasta 0.15 s después del último hueco */
        r->t_ciego = r->hueco > 0 ? 0.15f : r->t_ciego - dt;
        if (r->t_ciego > 0 && v > p->v_h) v = p->v_h;
        if (r->fig && v > p->vf) v = p->vf;
        sube = p->a_acel * dt;
        r->v_meta = v > r->v_meta + sube ? r->v_meta + sube : fmaxf(v, r->v_meta - p->a_freno * dt);
        base = r->v_meta * V_POR_MS + p->kv * (r->v_meta - r->v);
        dif = V_POR_MS * VIA / 2 * w + p->kw * (w - r->giro) + previo;
        if (r->v > v + 0.25f) {                          /* viene demasiado rápido: primero frenar */
            dif = lim(dif, -p->rp * V_MOTOR, p->rp * V_MOTOR); base = -V_MOTOR; r->v_meta = v;
        }
    } else dif = p->kp * r->e + p->kd * r->de + previo;
    /* Si se satura, primero se conserva el giro y se sacrifica velocidad */
    dif = lim(dif, -V_MOTOR, V_MOTOR);
    base = lim(base, -V_MOTOR + fabsf(dif), V_MOTOR - fabsf(dif));
    u.v_izq = base + dif;
    u.v_der = base - dif;
    if (r->modo == SL_GIRO && d == 0) r->v += dt * lim((base / V_POR_MS - r->v) / T_MOTOR, -A_AGARRE, A_AGARRE);
    u.turbina = p->turbina * lim(r->t / T_SUAVE, 0, 1);
    return u;
}
