/* Simulador plano del robot: cuerpo rígido, dos llantas que patinan, rueda loca,
 * motores de CD, turbina, 8 sensores con mancha y ruido. SI en todo. */
#include "../firmware/core/siguelineas.h"
#include <math.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    double masa, inercia, com, loca, sensor, mu, mu_loca, empuje, com_turbina, altura;
    double par, ruido, desajuste, volt; /* par de arranque por rueda a 6 V */
} sim_robot;
typedef struct { double tiempo, e_max, avance, v_max; int completo, patina, levanta; } sim_res; /* levanta: ms seguidos con la nariz sin apoyo */

static float *DIST; static int NX, NY; static double X0, Y0; static const double G = 0.001;
static double *PX, *PY; static int NP; static double LARGO;

void sim_pista(const double *x, const double *y, int n, double largo) {
    int i, a, b, r = 16; double x1 = -1e9, y1 = -1e9; X0 = Y0 = 1e9;
    free(DIST); free(PX); free(PY);
    PX = malloc(n * sizeof(double)); PY = malloc(n * sizeof(double));
    memcpy(PX, x, n * sizeof(double)); memcpy(PY, y, n * sizeof(double)); NP = n; LARGO = largo;
    for (i = 0; i < n; i++) { X0 = fmin(X0, x[i]); Y0 = fmin(Y0, y[i]); x1 = fmax(x1, x[i]); y1 = fmax(y1, y[i]); }
    X0 -= 0.05; Y0 -= 0.05; NX = (int)((x1 - X0 + 0.05) / G); NY = (int)((y1 - Y0 + 0.05) / G);
    DIST = malloc(sizeof(float) * NX * NY);
    for (i = 0; i < NX * NY; i++) DIST[i] = 1;
    for (i = 0; i < n; i++) {
        int cx = (int)((x[i] - X0) / G), cy = (int)((y[i] - Y0) / G);
        for (b = -r; b <= r; b++) for (a = -r; a <= r; a++) {
            int ix = cx + a, iy = cy + b;
            if (ix < 0 || iy < 0 || ix >= NX || iy >= NY) continue;
            float d = (float)hypot(X0 + ix * G - x[i], Y0 + iy * G - y[i]);
            if (d < DIST[iy * NX + ix]) DIST[iy * NX + ix] = d;
        }
    }
}
static double negro(double x, double y) { /* mancha de ~6 mm sobre línea de 19 mm */
    int ix = (int)((x - X0) / G + 0.5), iy = (int)((y - Y0) / G + 0.5);
    double d = (ix < 0 || iy < 0 || ix >= NX || iy >= NY) ? 1 : DIST[iy * NX + ix];
    d = 0.5 - (d - 0.0095) / 0.006;
    return d < 0 ? 0 : d > 1 ? 1 : d;
}
static double azar(unsigned long long *s) { /* -1..1, tipo triangular */
    double r = 0; int i;
    for (i = 0; i < 2; i++) { *s = *s * 6364136223846793005ULL + 1442695040888963407ULL; r += (double)(*s >> 33) / 2147483648.0 - 0.5; }
    return r;
}

/* Corre una vuelta desde parado. traza: x, y, rumbo, v, e, turbina cada 10 ms */
static sim_res vuelta(sl_robot *c, const sim_robot *m, unsigned long long semilla, double limite, double *traza, int filas, int *usadas) {
    const double DT = 2e-4, R = 0.016, VIA = 0.080, J = 3.5e-6;
    unsigned long long s = semilla * 7919 + 17; int i, k, ci = 0, paso, fila = 0;
    double th = atan2(PY[1] - PY[0], PX[1] - PX[0]);
    /* el sensor arranca sobre la salida */
    double x = PX[0] - (m->sensor - m->com) * cos(th), y = PY[0] - (m->sensor - m->com) * sin(th);
    double u = 0, v = 0, w = 0, ol = 0, or_ = 0, al = 0, ar = 0, ax = 0, fan = 0;
    double av = 0, dl = 0, dr = 0; float adc[8], ant[8]; sl_salida z = {0, 0, 0};
    double gl = 1 + m->desajuste * azar(&s), gr = 1 + m->desajuste * azar(&s), gan[8];
    sim_res q = {0, 0, 0, 0, 0, 0, 0}; int pat = 0; double aire = 0;
    for (i = 0; i < 8; i++) { gan[i] = 1 + 0.1 * azar(&s); ant[i] = 0; }
    for (paso = 0; paso * DT < limite; paso++) {
        if (paso % 5 == 0) {
            double sx = x + (m->sensor - m->com) * cos(th), sy = y + (m->sensor - m->com) * sin(th), mej = 1e9; int bi = ci;
            for (i = 0; i < 8; i++) { /* izquierda a derecha */
                double o = (i - 3.5) * 0.009525;
                adc[i] = (float)fmin(1, fmax(0, gan[i] * negro(sx + o * sin(th), sy - o * cos(th)) + m->ruido * azar(&s)));
            }
            for (k = -10; k <= 25; k++) { int j = ((ci + k) % NP + NP) % NP; double d = hypot(sx - PX[j], sy - PY[j]); if (d < mej) { mej = d; bi = ci + k; } }
            ci = bi; av = ci * LARGO / NP;
            if (mej > q.e_max) q.e_max = mej;
            q.v_max = fmax(q.v_max, u);
            if (traza && paso % 50 == 0 && fila < filas) {
                double *t = traza + 6 * fila++;
                t[0] = x - m->com * cos(th); t[1] = y - m->com * sin(th); t[2] = th; t[3] = u; t[4] = mej; t[5] = z.turbina;
            }
            if (ci >= NP) { q.completo = 1; break; }
            if (mej > 0.045 || c->detenido) break; /* se salió */
            z = sl_paso(c, paso ? ant : adc, (float)dl, (float)dr, 0.001f); /* 1 ms de retraso */
            memcpy(ant, adc, sizeof adc); dl = dr = 0;
        }
        {
            double F = m->empuje * fan * fan, P = m->masa * 9.81;
            double batalla = m->loca, nl, nr, nc, dn;
            fan += DT / 0.15 * (z.turbina - fan);
            nc = P * m->com / batalla + F * m->com_turbina / batalla - m->masa * ax * m->altura / batalla;
            aire = nc <= 0 ? aire + DT * 1000 : 0;
            if (aire > q.levanta) q.levanta = (int)aire;
            if (nc < 0) nc = 0;
            nl = nr = 0.5 * (P + F - nc);
            dn = m->masa * u * w * m->altura / VIA; /* carga hacia la llanta de afuera */
            nl -= dn; nr += dn; if (nl < 0) nl = 0; if (nr < 0) nr = 0;
            double lim = m->volt, vl = fmax(-lim, fmin(lim, z.v_izq)), vr = fmax(-lim, fmin(lim, z.v_der));
            double tl = gl * m->par * (vl / 6 - ol / 314.16), tr = gr * m->par * (vr / 6 - or_ / 314.16);
            double lat = v - w * m->com; /* velocidad lateral en el eje */
            double sl = u - w * VIA / 2 - ol * R, sr = u + w * VIA / 2 - or_ * R;
            double hl = hypot(sl, lat), hr = hypot(sr, lat), V0 = 0.03;
            double fl = -m->mu * nl * tanh(hl / V0) / (hl + 1e-9), fr = -m->mu * nr * tanh(hr / V0) / (hr + 1e-9);
            double b = m->loca - m->com, lc = v + w * b, hc = hypot(u, lc);
            double fc = -m->mu_loca * nc * tanh(hc / V0) / (hc + 1e-9);
            double X = fl * sl + fr * sr + fc * u, Y = fl * lat + fr * lat + fc * lc;
            double M = (fr * sr - fl * sl) * VIA / 2 - (fl + fr) * lat * m->com + fc * lc * b;
            if (hl > 0.1 || hr > 0.1) pat++;
            ol += DT * (tl - fl * sl * R) / J; or_ += DT * (tr - fr * sr * R) / J;
            ax += DT / 0.005 * (X / m->masa - ax);
            double du = X / m->masa + v * w, dv = Y / m->masa - u * w;
            u += DT * du; v += DT * dv; w += DT * M / m->inercia;
            x += DT * (u * cos(th) - v * sin(th)); y += DT * (u * sin(th) + v * cos(th)); th += DT * w;
            al = ol * R * DT; ar = or_ * R * DT; dl += al; dr += ar;
        }
    }
    q.tiempo = paso * DT; q.avance = av / LARGO; q.patina = pat * 100 / (paso + 1);
    if (usadas) *usadas = fila;
    return q;
}

/* modo 0: reactivo. modo 2: una vuelta de reconocimiento con `lento` y otra con el mapa. */
sim_res sim_correr(const sl_param *p, const sl_param *lento, int modo, const sim_robot *m, unsigned long long semilla, double *traza, int filas, int *usadas) {
    static _Thread_local sl_robot c; sim_res r;
    if (modo == 2) {
        sl_iniciar(&c, lento, SL_APRENDER);
        r = vuelta(&c, m, semilla, 60, 0, 0, 0);
        if (!r.completo) { r.completo = 0; r.tiempo = 60; return r; }
        sl_planear(&c, p); sl_iniciar(&c, p, SL_MEMORIA);
        return vuelta(&c, m, semilla + 100003, 60, traza, filas, usadas);
    }
    sl_iniciar(&c, p, SL_REACTIVO);
    return vuelta(&c, m, semilla, 60, traza, filas, usadas);
}
