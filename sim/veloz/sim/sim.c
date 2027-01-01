/* Simulador plano del robot: cuerpo rígido, dos llantas que patinan, rueda loca,
 * motores de CD, turbina, 8 sensores con mancha y ruido. SI en todo. */
#include "../firmware/core/siguelineas.h"
#ifndef X_IMU
#define X_IMU 0.081   /* m del eje al giroscopio: adelante y a la derecha */
#endif
#ifndef Y_IMU
#define Y_IMU 0.016
#endif
#ifndef V_POR_MS
#define V_POR_MS 1.194f
#endif
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef PWM_MAX
#define PWM_MAX 0.95
#endif
#ifndef PASO_S
#define PASO_S 0.009525
#endif
#ifndef W0_6V
#define W0_6V 314.16   /* rad/s en vacío a 6 V (3000 rpm) */
#endif
#ifndef I0_6V
#define I0_6V 1.5      /* A trabado a 6 V */
#endif
#ifndef J_RUEDA
#define J_RUEDA 3.5e-6 /* kg m2: rueda más el rotor visto desde la rueda */
#endif
#ifndef ROCE
#define ROCE 0.0       /* N m: roce constante de motor y caja, visto en la rueda (0 = modelo anterior) */
#endif
#ifndef R_BAT
#define R_BAT 0.0      /* ohms: batería y cables; baja el voltaje con la corriente de los motores (0 = modelo anterior) */
#endif
#ifndef SALIDA
#define SALIDA 0.045
#endif
#ifndef CUERPO_FUERA
#define CUERPO_FUERA 0.06
#endif
typedef struct {
    double masa, inercia, com, loca, sensor, mu, mu_loca, empuje, com_turbina, altura;
    double par, ruido, desajuste, volt, radio, ancho, via, encoder, faldon, mu_faldon; /* par de arranque por rueda a 6 V */
} sim_robot;
typedef struct { double tiempo, e_max, avance, v_max; int completo, patina, levanta; double amp; int motivo; } sim_res; /* levanta: ms seguidos con la nariz sin apoyo */

static float *DIST, *INV; static double BORDE = 0.03; /* INV: mm al eje en tramos invertidos */
void sim_borde(double b) { BORDE = b; }
static int NX, NY; static double X0, Y0; static const double G = 0.001;
static double *PX, *PY, *QX, *QY; /* Q: el mismo camino por el otro lado de las figuras */
static int NP; static double LARGO;

void sim_pista(const double *x, const double *y, const int *pinta, int n, double largo) {
    int i, a, b, r = 16; double x1 = -1e9, y1 = -1e9; X0 = Y0 = 1e9;
    free(DIST); free(INV); free(PX); free(PY); free(QX); free(QY); QX = QY = 0;
    PX = malloc(n * sizeof(double)); PY = malloc(n * sizeof(double));
    memcpy(PX, x, n * sizeof(double)); memcpy(PY, y, n * sizeof(double)); NP = n; LARGO = largo;
    for (i = 0; i < n; i++) { X0 = fmin(X0, x[i]); Y0 = fmin(Y0, y[i]); x1 = fmax(x1, x[i]); y1 = fmax(y1, y[i]); }
    X0 -= 0.3; Y0 -= 0.3; NX = (int)((x1 - X0 + 0.3) / G); NY = (int)((y1 - Y0 + 0.3) / G);  /* margen para las figuras */
    DIST = malloc(sizeof(float) * NX * NY);
    INV = malloc(sizeof(float) * NX * NY);
    for (i = 0; i < NX * NY; i++) DIST[i] = INV[i] = 1;
    for (i = 0; i < n; i++) if (pinta[i]) {
        int inv = pinta[i] == 2, j = (i + 1) % n; double l = hypot(x[j] - x[i], y[j] - y[i]), tx = (x[j] - x[i]) / l, ty = (y[j] - y[i]) / l;
        r = inv ? (int)((0.0095 + BORDE + 0.004) / G) : 16;
        int cx = (int)((x[i] - X0) / G), cy = (int)((y[i] - Y0) / G);
        for (b = -r; b <= r; b++) for (a = -r; a <= r; a++) {
            int ix = cx + a, iy = cy + b;
            if (ix < 0 || iy < 0 || ix >= NX || iy >= NY) continue;
            float d = (float)hypot(X0 + ix * G - x[i], Y0 + iy * G - y[i]);
            if (inv) { /* franja negra con la línea blanca en medio, de orillas rectas */
                double p = X0 + ix * G - x[i], o = Y0 + iy * G - y[i];
                if (fabs(p * tx + o * ty) < 0.0021) { float h = (float)fabs(o * tx - p * ty); if (h < INV[iy * NX + ix]) INV[iy * NX + ix] = h; }
            } else if (d < DIST[iy * NX + ix]) DIST[iy * NX + ix] = d;
        }
    }
}
void sim_camino_b(const double *x, const double *y) {
    int i, a, b, r = 16; QX = malloc(NP * sizeof(double)); QY = malloc(NP * sizeof(double));
    memcpy(QX, x, NP * sizeof(double)); memcpy(QY, y, NP * sizeof(double));
    for (i = 0; i < NP; i++) if (hypot(QX[i] - PX[i], QY[i] - PY[i]) > 1e-6) {
        int cx = (int)((x[i] - X0) / G), cy = (int)((y[i] - Y0) / G);
        for (b = -r; b <= r; b++) for (a = -r; a <= r; a++) {
            int ix = cx + a, iy = cy + b; float d;
            if (ix < 0 || iy < 0 || ix >= NX || iy >= NY) continue;
            d = (float)hypot(X0 + ix * G - x[i], Y0 + iy * G - y[i]);
            if (d < DIST[iy * NX + ix]) DIST[iy * NX + ix] = d;
        }
    }
}
static double linea_(double x, double y) { /* mancha de ~6 mm sobre línea de 19 mm */
    int ix = (int)((x - X0) / G + 0.5), iy = (int)((y - Y0) / G + 0.5);
    double d = (ix < 0 || iy < 0 || ix >= NX || iy >= NY) ? 1 : DIST[iy * NX + ix];
    if (d < 1 || ix >= 0) {
        double v = (ix < 0 || iy < 0 || ix >= NX || iy >= NY) ? 1 : INV[iy * NX + ix];
        if (v < 0.0095 + BORDE) return fmin(fmin(1, fmax(0, 0.5 + (v - 0.0095) / 0.006)), fmax(0, 0.5 - (v - 0.0095 - BORDE) / 0.006));
    }
    d = 0.5 - (d - 0.0095) / 0.006;
    return d < 0 ? 0 : d > 1 ? 1 : d;
}
/* Figuras pintadas (triángulos, cuadrados...): negrura de 0 a 1 por cada mm, encima de la línea */
static float *FIG;
void sim_medidas(double *m) { m[0] = X0; m[1] = Y0; m[2] = NX; m[3] = NY; }
void sim_figuras(const float *f) { free(FIG); FIG = malloc(sizeof(float) * NX * NY); memcpy(FIG, f, sizeof(float) * NX * NY); }
static double negro_(double x, double y) {
    double v = linea_(x, y); int ix = (int)((x - X0) / G + 0.5), iy = (int)((y - Y0) / G + 0.5);
    return FIG && ix >= 0 && iy >= 0 && ix < NX && iy < NY ? fmax(v, FIG[iy * NX + ix]) : v;
}
/* Mapa final: negrura de 0 a 255 por cada mm. Libera los demás, que pesan 12 veces más. */
static unsigned char *MAPA;
void sim_listo(void) {
    int i, j; free(MAPA); MAPA = malloc((size_t)NX * NY);
    for (j = 0; j < NY; j++) for (i = 0; i < NX; i++) MAPA[j * NX + i] = (unsigned char)(255 * negro_(X0 + i * G, Y0 + j * G) + 0.5);
    free(DIST); free(INV); free(FIG); DIST = INV = FIG = 0;
}
void sim_libera(void) { free(MAPA); free(PX); free(PY); free(QX); free(QY); MAPA = 0; PX = PY = QX = QY = 0; }
static double negro(double x, double y) {
    int ix = (int)((x - X0) / G + 0.5), iy = (int)((y - Y0) / G + 0.5);
    return ix < 0 || iy < 0 || ix >= NX || iy >= NY ? 0 : MAPA[iy * NX + ix] * (1 / 255.0);
}
double sim_ver(double x, double y) { return negro(x, y); }   /* para dibujar la pista */
#ifndef ESC_SX
#define ESC_SX 1.0   /* separación real de sensores entre la supuesta */
#endif
#ifndef CURVA
#define CURVA 1.0
#endif
#ifdef SL_XLINE16        /* XLINE 16 V2: medida en la foto de la tienda (error de 1 pixel), a escala de sus 138.75 x 36.75 mm. Del centro a la orilla */
static const double SX_[8] = {0, .00905, .0181, .02715, .0362, .04525, .0543, .06335}, SY_[8] = {0, 0, 0, 0, .00515, .0103, .01545, .0206};
#elif defined(SL_REGLETA16)      /* TRACE PRO: posiciones medidas en la foto de la tienda, a escala de sus 135 mm */
static const double SX_[8] = {.0036, .0109, .0186, .0258, .0334, .0410, .0489, .0563}, SY_[8] = {.0001, .0005, .0012, .0023, .0037, .0054, .0078, .0103};
#endif
#ifndef VIBRA
#define VIBRA 5.0   /* m/s2: azar() llega a +-1 y su valor eficaz es 0.41 */
#endif
static double azar(unsigned long long *s) { /* -1..1, tipo triangular */
    double r = 0; int i;
    for (i = 0; i < 2; i++) { *s = *s * 6364136223846793005ULL + 1442695040888963407ULL; r += (double)(*s >> 33) / 2147483648.0 - 0.5; }
    return r;
}

/* Registro detallado de una vuelta, una fila por milisegundo (solo para estudiar: no cambia nada). Columnas en pista_equipo/det.py */
#define NDET 41
static double *DET; static int DETN, DETI;
void sim_detalle(double *b, int filas) { DET = b; DETN = filas; DETI = 0; }
int sim_detalle_n(void) { return DETI; }

/* Corre una vuelta desde parado. traza: x, y, rumbo, v, e, turbina cada 10 ms */
static sim_res vuelta(sl_robot *c, const sim_robot *m, unsigned long long semilla, double limite, double *traza, int filas, int *usadas) {
    const double DT = 2e-4, R = m->radio, VIA_R = m->via, J = J_RUEDA;
    unsigned long long s = semilla * 7919 + 17; int i, k, ci = 0, paso, fila = 0;
    double th = atan2(PY[1] - PY[0], PX[1] - PX[0]);
    /* el sensor arranca sobre la salida */
    double x = PX[0] - (m->sensor - m->com) * cos(th), y = PY[0] - (m->sensor - m->com) * sin(th);
    double u = 0, v = 0, w = 0, ol = 0, or_ = 0, al = 0, ar = 0, ax = 0, fan = 0;
    double av = 0, dl = 0, dr = 0; float adc[SL_SENSORES], ant[SL_SENSORES]; sl_salida z = {0, 0, 0};
    double gl = 1 + m->desajuste * azar(&s), gr = 1 + m->desajuste * azar(&s), gan[16];
    sim_res q = {0}; double i2 = 0; int pat = 0; double aire = 0;
    double gir = 0, gesc = 1 + 0.02 * azar(&s), gsesgo = 0.02 * azar(&s); int ENCODER = c->modo != SL_GIRO || m->encoder > 0.5;
    double D_[13] = {0}, ibat = 0;
    double sax = 0, say = 0, ac1 = 0.4 * azar(&s), acb = 1 + 0.02 * azar(&s), ac0 = 0.4 * azar(&s), il_ = 0, ir_ = 0, cg[2] = {1 + 0.075 * azar(&s), 1 + 0.075 * azar(&s)}, cz[2] = {0.03 * azar(&s), 0.03 * azar(&s)};
    for (i = 0; i < 16; i++) gan[i] = 1; for (i = 0; i < SL_SENSORES; i++) ant[i] = 0;
#ifdef SL_REGLETA16
    for (i = 0; i < 16; i++) gan[i] = 1 + 0.1 * azar(&s);
#endif
    for (i = 0; i < SL_SENSORES && SL_SENSORES == 8; i++) { gan[i] = 1 + 0.1 * azar(&s); ant[i] = 0; }
    for (paso = 0; paso * DT < limite; paso++) {
        if (paso % 5 == 0) {
            double sx = x + (m->sensor - m->com) * cos(th), sy = y + (m->sensor - m->com) * sin(th), mej = 1e9; int bi = ci;
#ifdef SL_REGLETA16
            float f16[SL_FISICOS];
            for (i = 0; i < SL_FISICOS; i++) { /* izquierda a derecha; las puntas del arco quedan atrás */
                int h = i < 8 ? 7 - i : i - SL_FISICOS / 2; double o = (i < 8 ? -SX_[h] : SX_[h]) * ESC_SX, b = -SY_[h] * CURVA;
                f16[i] = (float)fmin(1, fmax(0, gan[i] * negro(sx + b * cos(th) + o * sin(th), sy + b * sin(th) - o * cos(th)) + m->ruido * azar(&s)));
            }
            sl_regleta(c, f16, adc, 0.001f);
#else
            for (i = 0; i < SL_SENSORES; i++) { /* izquierda a derecha */
                double o = (i - (SL_SENSORES - 1) * 0.5) * PASO_S;
                adc[i] = (float)fmin(1, fmax(0, gan[i] * negro(sx + o * sin(th), sy - o * cos(th)) + m->ruido * azar(&s)));
            }
#endif
            for (k = -10; k <= 25; k++) { int j = ((ci + k) % NP + NP) % NP; double d = hypot(sx - PX[j], sy - PY[j]); if (QX) d = fmin(d, hypot(sx - QX[j], sy - QY[j])); if (d < mej) { mej = d; bi = ci + k; } }
            ci = bi; av = ci * LARGO / NP;
            if (mej > q.e_max) q.e_max = mej;
            q.v_max = fmax(q.v_max, u);
            if (traza && paso % 50 == 0 && fila < filas) {
                double *t = traza + 6 * fila++;
                t[0] = x - m->com * cos(th); t[1] = y - m->com * sin(th); t[2] = th; t[3] = u; t[4] = mej; t[5] = z.turbina;
            }
            if (ci >= NP) { q.completo = 1; break; }
            /* Se salió: ninguna parte del cuerpo (de los sensores al eje) está sobre el camino, o el sensor se fue muy lejos */
            { double cu = mej; int l; for (l = 0; l < 2; l++) { double f = l ? m->com : 0.5 * (m->com - (m->sensor - m->com)), bx = x - f * cos(th), by = y - f * sin(th);
                for (k = -(int)(0.5 * NP / LARGO); k <= 0.5 * NP / LARGO; k += 3) { int j = ((ci + k) % NP + NP) % NP; cu = fmin(cu, hypot(bx - PX[j], by - PY[j])); if (QX) cu = fmin(cu, hypot(bx - QX[j], by - QY[j])); } }
              if (cu > CUERPO_FUERA) c->detenido = 1; }
            if (mej > SALIDA || c->detenido) { q.motivo = c->detenido ? 2 : 1; break; } /* se salió */
            { static const double RET = 0.003; gir += 0.001 / (RET + 0.001) * (-w * gesc + gsesgo + 0.03 * azar(&s) - gir); }
#ifndef SIN_CORRIENTE
            /* DRV8874: +-7.5 % por canal y +-0.03 A de cero; sin signo (el PWM nunca llega a 100 %, así siempre hay un momento de freno en que se ve) */
            c->mide_i = 1; c->corriente[0] = (float)fmax(0, fabs(il_) * cg[0] + cz[0] + 0.02 * azar(&s)); c->corriente[1] = (float)fmax(0, fabs(ir_) * cg[1] + cz[1] + 0.02 * azar(&s));
#endif
#ifndef SIN_ACEL
            /* acelerómetro del BMI270: vibración, error de cero y de escala; va 81 mm adelante y 16 mm a la derecha del eje */
            c->mide_a = 1; c->acel = (float)(sax / 5 * acb + ac0 + VIBRA * azar(&s));
#endif
            c->acel_y = (float)(-say / 5 * acb + ac1 + VIBRA * azar(&s));
            sax = say = 0; c->giro = (float)gir; if (!ENCODER) dl = dr = 0;
            z = sl_paso(c, paso ? ant : adc, (float)dl, (float)dr, 0.001f); /* 1 ms de retraso */
#ifdef DEPURA
            { fprintf(stderr, "%6.2fm %5d e%6.1f real%5.1f hue%.3f per%.3f v%.2f/%.2f g%6.1f fig%d fz%2d th%6.2f th0%6.2f y%.2f dI%.2f dD%.2f inv%d |", av, paso / 5, c->e, mej * 1000, c->hueco, c->t_perdida, u, c->v, w, c->fig, c->forz, c->th, c->th0, c->y, c->d_izq, c->d_der, c->invertido); fprintf(stderr, " at%d ba%d sa%d tf%.2f do%d cex%.0f es%d", c->atras, c->barra, c->sal, c->t_forz, c->dos, c->c_ex, c->esquina); fprintf(stderr, " lat%.2f/%.2f ag%.2f arco%d visto%d x%.2f Y%.3f wa%.1f va%.2f bat%.2f/%.2f uL%.1f uR%.1f iL%.2f iR%.2f cL%.2f cR%.2f wL%.2f wR%.2f |", c->v_lat, -(v - w * m->com), c->agarre, c->arco, c->visto, c->x, c->y, c->w_arco, c->v_arco, c->bat, m->volt / V_SUPUESTA, c->u_ant[0], c->u_ant[1], il_, ir_, c->corriente[0], c->corriente[1], ol * R, or_ * R); for (i = 0; i < SL_SENSORES; i++) fprintf(stderr, " %.1f", ant[i]); fprintf(stderr, "\n"); }
#endif
            if (DET && DETI < DETN) { double *q_ = DET + NDET * DETI++; double z_[NDET] = {paso * DT, av, x - m->com * cos(th), y - m->com * sin(th), th, u, v, w, mej,
                D_[0], D_[1], ol, or_, D_[2], D_[3], D_[4], D_[5], D_[6], D_[7], D_[8], D_[9], D_[10], D_[11], D_[12], c->v, c->v_meta, c->k_freno, c->w_ref, c->e, c->de, c->k_guia, c->giro,
                z.v_izq, z.v_der, c->hueco, c->t_perdida, z.turbina,
#ifdef SL_PID
                c->pid[0], c->pid[1], c->pid[2],
#else
                V_POR_MS * m->via / 2 * c->w_ref, c->p.kw * (c->w_ref - c->giro), 0,
#endif
                c->agarre}; memcpy(q_, z_, sizeof z_); }
            memcpy(ant, adc, sizeof adc); dl = dr = 0;
        }
        {
            double F = m->empuje * fan * fan, P = m->masa * 9.81;
            double NF = m->faldon * F; F -= NF;   /* parte de la succión que carga el faldón: aplasta la cinta y no las llantas */
            double batalla = m->loca, nl, nr, nc, dn;
            fan += DT / 0.15 * (z.turbina - fan);
            nc = P * m->com / batalla + F * m->com_turbina / batalla - m->masa * ax * m->altura / batalla;
            aire = nc <= 0 ? aire + DT * 1000 : 0;
            if (aire > q.levanta) q.levanta = (int)aire;
            if (nc < 0) nc = 0;
            nl = nr = 0.5 * (P + F - nc);
            dn = m->masa * u * w * m->altura / VIA_R; /* carga hacia la llanta de afuera */
            nl -= dn; nr += dn; if (nl < 0) nl = 0; if (nr < 0) nr = 0;
            const double VB = m->volt - R_BAT * ibat;
            double lim = PWM_MAX * VB, li, ld;  /* PWM de 95 % como máximo, para poder medir la corriente al frenar */
#ifdef V_SUPUESTA      /* el programa no mide la batería: supone este voltaje */
            double kb = VB / V_SUPUESTA;
#else
            double kb = 1;
#endif
            li = ld = lim;
#ifdef PWM_LLENO       /* 100 % al empujar; el tope de 95 % solo al frenar */
            if (z.v_izq * ol > 0) li = VB;
            if (z.v_der * or_ > 0) ld = VB;
#endif
            double vl = fmax(-li, fmin(li, kb * z.v_izq)), vr = fmax(-ld, fmin(ld, kb * z.v_der));
            double il = I0_6V * (vl / 6 - ol / W0_6V), ir = I0_6V * (vr / 6 - or_ / W0_6V);
#ifdef I_DRIVER   /* el driver recorta la corriente: el motor no da más par que ese */
            il = fmax(-I_DRIVER, fmin(I_DRIVER, il)); ir = fmax(-I_DRIVER, fmin(I_DRIVER, ir));
#endif
            double tl = gl * m->par * il / I0_6V, tr = gr * m->par * ir / I0_6V;
            if (ROCE > 0) { tl -= ROCE * tanh(ol / 2); tr -= ROCE * tanh(or_ / 2); }
            ibat = fmax(0, (il * vl + ir * vr) / m->volt);
            { i2 += fmax(il * il, ir * ir); il_ += DT / 0.0005 * (il - il_) * 0.3; ir_ += DT / 0.0005 * (ir - ir_) * 0.3; }
            double lat = v - w * m->com; /* velocidad lateral en el eje */
            /* Cada llanta se parte en 3 franjas a lo largo: al girar, las de los extremos
             * patinan aunque el centro ruede limpio. El deslizamiento tolerado crece con la velocidad. */
            double V0 = 0.03 + 0.05 * fabs(u), XL = 0, XR = 0, YT = 0, MZ = 0, hl = 0, hr = 0;
            for (k = 0; k < 3; k++) {
                double o = (k - 1) * m->ancho / 3, yl = VIA_R / 2 + o, yr = -VIA_R / 2 + o;
                double s1 = u - w * yl - ol * R, s2 = u - w * yr - or_ * R, h1 = hypot(s1, lat), h2 = hypot(s2, lat);
                double f1 = -m->mu * nl / 3 * tanh(h1 / V0) / (h1 + 1e-9), f2 = -m->mu * nr / 3 * tanh(h2 / V0) / (h2 + 1e-9);
                XL += f1 * s1; XR += f2 * s2; YT += (f1 + f2) * lat; MZ -= f1 * s1 * yl + f2 * s2 * yr;
                if (k == 1) { hl = h1; hr = h2; }
            }
            double b = m->loca - m->com, lc = v + w * b, hc = hypot(u, lc);
            double fc = -m->mu_loca * nc * tanh(hc / V0) / (hc + 1e-9);
            double X = XL + XR + fc * u, Y = YT + fc * lc;
            double M = MZ - YT * m->com + fc * lc * b;
            { /* roce del faldón contra el piso, en el centro de la turbina */
                double bf = m->com_turbina - m->com, lf = v + w * bf, hf = hypot(u, lf), fr = -m->mu_faldon * NF * tanh(hf / 0.05) / (hf + 1e-9);
                X += fr * u; Y += fr * lf; M += fr * lf * bf - m->mu_faldon * NF * 0.035 * tanh(w * 0.035 / 0.05);
            }
            if (hl > 0.1 || hr > 0.1) pat++;
            ol += DT * (tl - XL * R) / J; or_ += DT * (tr - XR * R) / J;
            ax += DT / 0.005 * (X / m->masa - ax);
            double du = X / m->masa + v * w, dv = Y / m->masa - u * w;
            if (DET) { double k_ = m->mu * nl + 1e-9, r_ = m->mu * nr + 1e-9; D_[0] = vl; D_[1] = vr; D_[2] = il; D_[3] = ir; D_[4] = hl; D_[5] = hr; D_[6] = nl; D_[7] = nr; D_[8] = nc;
                D_[9] = X / m->masa; D_[10] = Y / m->masa; D_[11] = hypot(XL, YT * nl / (nl + nr + 1e-9)) / k_; D_[12] = hypot(XR, YT * nr / (nl + nr + 1e-9)) / r_; }
            sax += X / m->masa - (X_IMU - m->com) * w * w + Y_IMU * M / m->inercia; say += Y / m->masa + (X_IMU - m->com) * M / m->inercia + Y_IMU * w * w;   /* w es positivo a la izquierda */
            u += DT * du; v += DT * dv; w += DT * M / m->inercia;
            x += DT * (u * cos(th) - v * sin(th)); y += DT * (u * sin(th) + v * cos(th)); th += DT * w;
            al = ol * R * DT; ar = or_ * R * DT; dl += al; dr += ar;
        }
    }
    q.tiempo = paso * DT; q.avance = av / LARGO; q.patina = pat * 100 / (paso + 1);
    q.amp = sqrt(i2 / (paso + 1));                 /* A eficaces del motor más cargado (1.5 A trabado a 6 V) */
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
    sl_iniciar(&c, p, modo == 3 ? SL_GIRO : SL_REACTIVO);
    return vuelta(&c, m, semilla, 60, traza, filas, usadas);
}
