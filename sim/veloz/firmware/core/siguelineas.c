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
#define T_PERDIDA 0.15f      /* s sin línea antes de detenerse, si se fue por un lado */
#define T_HUECO 0.25f        /* s que sigue derecho en un tramo punteado (no usa encoders) */
#define E_HUECO 30.0f        /* mm: si la línea se pierde estando centrada, es un hueco */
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
    r->modo = modo;
    r->e = r->e_ant = r->de = r->t = r->t_perdida = r->t_negro = r->s = r->s_curva = r->hueco = r->k_med = r->d_acum = r->g_acum = 0;
    r->base = p->v_curva;
    r->giro = r->v = r->w_ref = r->k_freno = r->k_guia = r->v_meta = r->t_ciego = r->tras_cruce = 0;
    r->lado = r->detenido = r->en_curva = 0;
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

sl_salida sl_paso(sl_robot *r, const float linea[SL_SENSORES], float d_izq, float d_der, float dt) {
    const sl_param *p = &r->p;
    sl_salida u = {0, 0, 0};
    float suma = 0, mom = 0, dif, base, previo = 0, d = 0.5f * (d_izq + d_der);
    int i;

    /* Se separa lo negro en franjas y se sigue la más cercana a donde iba la línea */
    float mejor = 1e9f, nuevo = 0; int ancha = 0, j;
    for (i = 0; i < SL_SENSORES; i++) suma += linea[i] > UMBRAL ? linea[i] : 0;
    for (i = 0; i < SL_SENSORES; i = j + 1) {
        float w = 0; mom = 0;
        for (j = i; j < SL_SENSORES && linea[j] > UMBRAL; j++) { w += linea[j]; mom += linea[j] * ((float)j - CENTRO) * PASO_MM; }
        if (w < 0.3f) continue;
        mom /= w;
        if (fabsf(mom - r->e) < mejor) { mejor = fabsf(mom - r->e); nuevo = mom; ancha = w * PASO_MM > ANCHO_CRUCE; }
    }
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
    r->t_negro = suma > 0.75f * SL_SENSORES ? r->t_negro + dt : 0;
    if (r->t_negro > T_NEGRO) r->detenido = 1;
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
        if (ciego) r->k_guia *= 1 - lim(dt / p->t_h, 0, 1);         /* hueco: soltar la curva poco a poco */
        else r->k_guia += dt / (0.02f + dt) * (k - r->k_guia);
        w = ciego ? v * r->k_guia : v * p->ke * r->e + p->kde * r->de;
        r->w_ref = w;
        /* Curva supuesta: la que ya se siente o la que anuncia el error. Sube al instante, baja lento. */
        k = fmaxf(fabsf(r->k_guia), p->ce * fabsf(r->e) + p->cd * fabsf(r->de));
        r->k_freno = k > r->k_freno ? k : r->k_freno + dt / (p->t_k + dt) * (k - r->k_freno);
        v = sqrtf(p->a_lat / fmaxf(r->k_freno, 0.01f));
        if (v > p->v_max) v = p->v_max;
        /* En un punteado no se ve venir la curva: ir a v_h hasta 0.15 s después del último hueco */
        r->t_ciego = r->hueco > 0 ? 0.15f : r->t_ciego - dt;
        if (r->t_ciego > 0 && v > p->v_h) v = p->v_h;
        sube = p->a_acel * dt;
        r->v_meta = v > r->v_meta + sube ? r->v_meta + sube : fmaxf(v, r->v_meta - p->a_freno * dt);
        base = r->v_meta * V_POR_MS + p->kv * (r->v_meta - r->v);
        dif = V_POR_MS * VIA / 2 * w + p->kw * (w - r->giro);
    } else dif = p->kp * r->e + p->kd * r->de + previo;
    /* Si se satura, primero se conserva el giro y se sacrifica velocidad */
    dif = lim(dif, -V_MOTOR, V_MOTOR);
    base = lim(base, -V_MOTOR + fabsf(dif), V_MOTOR - fabsf(dif));
    u.v_izq = base + dif;
    u.v_der = base - dif;
    if (r->modo == SL_GIRO && d == 0) r->v += dt / T_MOTOR * (base / V_POR_MS - r->v);
    u.turbina = p->turbina * lim(r->t / T_SUAVE, 0, 1);
    return u;
}
