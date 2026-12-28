/* gcc prueba_paro.c siguelineas.c -lm && ./a.out : el robot debe parar levantado y sin línea */
#include "siguelineas.h"
#include "../blackpill/parametros.h"
#include <stdio.h>
static float parar(float x0, float x3, float xr) {
    static sl_robot r; sl_param p = SL_PARAMETROS; float l[8] = {0}, dt = 0.001f; int i, k; sl_salida u = {0, 0, 0};
    sl_iniciar(&r, &p, SL_REACTIVO); l[3] = l[4] = 1;
    for (i = 0; i < 1000; i++) sl_paso(&r, l, 0, 0, dt);
    for (k = 0; k < 8; k++) l[k] = xr;
    l[0] = x0; l[3] = x3;
    for (i = 0; i < 5000; i++) { u = sl_paso(&r, l, 0, 0, dt); if (r.detenido) break; }
    if (r.detenido && (u.v_izq != 0 || u.v_der != 0 || u.turbina != 0)) return -1;
    return r.detenido ? i * dt : 99;
}
int main(void) {
    float negro = parar(1, 1, 1), blanco = parar(0, 0, 0), linea = parar(0, 1, 0);
    printf("todo negro: %.2f s, todo blanco: %.2f s, sobre la línea: %s\n", negro, blanco, linea > 50 ? "sigue" : "PARA");
    return !(negro >= 0 && negro < 0.2f && blanco >= 0 && blanco < 0.2f && linea > 50);
}
