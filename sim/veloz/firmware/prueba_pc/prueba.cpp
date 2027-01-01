/* Compila blackpill.ino en la PC y revisa el arranque y cada paro. Ver correr.sh. */
#include <cstring>
#include "Arduino.h"
#include "../blackpill/blackpill.ino"
Mundo M; Serie Serial1; Perro IWatchdog; Bus SPI; void imuCS(int v) { SPI.cs(v); }
static bool colgado = false;
void Mundo::avanza(uint64_t d) {
  us += d;
  if (boton && us > suelta) boton = false;
  if (ir && us > ir_baja) ir = false, ir_baja = ~0ull;
  if (latir && us - us_k > 200000) { us_k = us; rx.push_back('k'); }
  if (us_perro && us - us_perro > 200000) colgado = true;
}
static float empuje = 3;   /* m/s2 al arrancar; negativo = sensor montado al revés */
static void correr(float s) { for (uint64_t f = M.us + (uint64_t)(s * 1e6); M.us < f;) { M.ax = corriendo && robot.t < 0.3f ? empuje : 0; loop(); } M.ax = 0; }
static bool apagado() { return M.pwm[PB6] == 0 && M.pwm[PB7] == 0 && M.esc == 1000 && M.dig[PA8] == LOW; }
static int izq() { return M.dig[PB14] ? M.pwm[PB7] : -M.pwm[PB7]; }   /* con sentido */
static int der() { return M.dig[PB12] ? M.pwm[PB6] : -M.pwm[PB6]; }
static int malas = 0;
static void revisa(const char *n, bool ok) { printf("%s  %s\n", ok ? "bien " : "FALLA", n); malas += !ok; }
/* c: lugar de la línea contado cada 9.525 mm; 3.5 es el centro */
/* mm(canal): lugar de lado; atras_real(x): metros que ese lugar va atrás del centro */
#ifdef SL_XLINE16   /* el canal 0 queda a la derecha y el 15 atrás, en el centro */
static float mm(int i) { return i == 15 ? 0 : (7 - i) * SL_PASO16; }
static float atras_real(float x) { x = fabsf(x) - 0.02715f; return x > 0 ? 0.57f * x : 0; }
#else
static float mm(int i) { return (i - 7.5f) * SL_PASO16; }
static float atras_real(float x) { return 3.25f * x * x; }   /* curva de la TRACE PRO medida en la foto */
#endif
static void linea(float c) { for (int i = 0; i < 16; i++) { float d = 0.5f - (fabsf(mm(i) - (c - 3.5f) * 9.525f) - 9.5f) / 6; M.negro[i] = d < 0 ? 0 : d > 1 ? 1 : d; } }
static void blanca(float c) {   /* tramo invertido: línea blanca con bordes negros de 30 mm */
  linea(c); for (int i = 0; i < 16; i++) M.negro[i] = fabsf(mm(i) - (c - 3.5f) * 9.525f) > 39.5f ? 0 : 1 - M.negro[i];
}
static void aprieta() { M.boton = true; M.suelta = M.us + 60000; }
static void toca() {   /* pide arrancar: con el control si el robot lo usa; si no, con el botón */
  if (!ARRANQUE_IR) { aprieta(); loop(); return; }
  aprieta(); loop(); M.ir = true; loop();
}
static void calibra() { aprieta(); loop(); }
int main() {
  linea(3.5f); setup();
  revisa("enciende apagado", apagado());
  revisa("el BMI270 acepta su configuración", imuListo);
  M.mover = true; if (ARRANQUE_IR) { M.ir = irListo = true; correr(0.5f); revisa("sin calibrar, el control no arranca", !corriendo && !calibrado && apagado()); irListo = false; } calibra(); M.mover = false;
  revisa("calibra", calibrado);
  if (ARRANQUE_IR) {
    M.ir = true; irListo = false; correr(0.3f); revisa("sin prepararlo con el botón, el control no arranca", !corriendo && apagado());
    M.ir = false; correr(0.1f); aprieta(); correr(0.3f); revisa("el botón no lo arranca", !corriendo && apagado());
    { bool nunca = true; M.ir = true; M.ir_baja = M.us + 10000; for (uint64_t a = M.us; M.us - a < 1000000;) { loop(); nunca = nunca && !corriendo; } revisa("un pico de ruido de 10 ms no lo arranca", nunca && apagado()); }
    { bool nunca = true; M.ir = true; M.ir_baja = M.us + 300000; for (uint64_t a = M.us; M.us - a < 1500000;) { loop(); nunca = nunca && !corriendo; } revisa("si se pide detener mientras se prepara, no arranca", nunca && apagado()); }
    toca(); correr(0.7f); bool iba = corriendo; uint64_t a = M.us; M.ir = false; while (corriendo && M.us - a < 1000000) loop();
    char b[120]; snprintf(b, sizeof b, "para con el control o si se suelta su cable: %.3f s", (M.us - a) * 1e-6f); revisa(b, iba && apagado() && M.us - a < 20000);
    M.ir = true; correr(0.5f); revisa("después de parar, iniciar sin el botón no arranca", !corriendo && apagado());
    toca(); correr(0.7f); iba = corriendo; M.ir = false; { uint64_t c = M.us; while (M.us - c < 2000) loop(); } M.ir = true; correr(0.1f); revisa("un pico de ruido de 2 ms no lo para", iba && corriendo);
    aprieta(); correr(1.0f); revisa("tras parar con el botón no vuelve a arrancar solo", !corriendo && apagado()); correr(0.3f);
  }
  M.latir = false; M.rx.clear(); correr(0.6f); toca(); revisa("sin Bluetooth no arranca", !corriendo && apagado()); M.latir = true; correr(0.5f);
  M.az = 0.5f; toca(); revisa("inclinado no arranca", !corriendo && apagado()); M.az = 1;
  M.imu = false; toca(); revisa("sin giroscopio no arranca", !corriendo && apagado()); M.imu = true;
  struct { const char *n; int k; float max; } T[] = {{"para si se pierde el Bluetooth", 0, 0.75f}, {"para con el botón", 1, 0.20f}, {"para si lo levantan (todo negro)", 2, 0.15f},
    {"para sin línea (todo blanco)", 3, 0.60f}, {"para si se inclina", 4, 0.12f}, {"para si falla el giroscopio", 5, 0.05f}, {"para si el giroscopio se congela", 8, 0.05f}, {"para al acabarse el tiempo de batería", 6, 0.05f}, {"para con otra letra", 7, 0.01f}};
  for (auto &t : T) {
    toca(); correr(0.7f);
    bool iba = corriendo && M.pwm[PB6] > 0 && M.pwm[PB7] > 0 && M.esc > 1000 && M.esc <= 1300;
    uint64_t a = M.us;
    if (t.k == 0) M.latir = false;
    if (t.k == 1) aprieta();
    if (t.k == 2) for (float &x : M.negro) x = 1;
    if (t.k == 3) for (float &x : M.negro) x = 0;
    if (t.k == 4) M.az = 0.7f;
    if (t.k == 5) M.imu = false;
    if (t.k == 8) M.congelado = true;
    if (t.k == 6) usado = T_BATERIA;
    if (t.k == 7) M.rx.push_back('x');
    while (corriendo && M.us - a < 2000000) loop();
    float s = (M.us - a) * 1e-6f;
    char b[120]; snprintf(b, sizeof b, "%s: %.2f s", t.n, s);
    revisa(b, iba && apagado() && s <= t.max);
    M.latir = true; M.boton = false; M.az = 1; M.imu = true; M.congelado = false; usado = 0; linea(3.5f); correr(0.6f);
  }
  toca(); correr(0.7f); M.traba = true; { bool iba = corriendo; uint64_t a = M.us; while (corriendo && M.us - a < 3000000) loop();
    char b[120]; snprintf(b, sizeof b, "para si se atora una llanta: %.2f s", (M.us - a) * 1e-6f); revisa(b, iba && apagado() && robot.atasco && M.us - a > 500000 && M.us - a < 1200000); }
  M.traba = false; linea(3.5f); correr(0.6f);
  toca(); correr(0.7f); M.traba = true; M.lee = 0.84f; { bool iba = corriendo; uint64_t a = M.us; while (corriendo && M.us - a < 3000000) loop();   /* el driver mide hasta 7.5 % de menos, y la batería puede venir baja */
    char b[120]; snprintf(b, sizeof b, "también si el driver mide 16 %% de menos: %.2f s", (M.us - a) * 1e-6f); revisa(b, iba && apagado() && robot.atasco && M.us - a < 2300000); }
  M.traba = false; M.lee = 1; linea(3.5f); correr(0.6f);
  usado = T_ARRANQUE + 1; toca(); revisa("con la batería ya usada no arranca", !corriendo && apagado()); usado = 0; correr(0.3f);
  uint64_t a; char b[120];
#ifdef PISTA_COMUN   /* no reconoce colores al revés: debe detenerse */
  toca(); correr(0.5f); blanca(3.5f); correr(1.0f); revisa("tramo con los colores al revés: se detiene", apagado());
#else
  toca(); correr(0.5f); blanca(3.5f); correr(0.8f);
  revisa("tramo de línea blanca con bordes negros: sigue", corriendo && robot.invertido);
  for (float c = 3.5f; c < 4.8f; c += 0.1f) { blanca(c); correr(0.004f); }   /* la línea no brinca */
  correr(0.03f); revisa("línea blanca a la derecha: la llanta izquierda empuja más", izq() > der());
  linea(4.8f); correr(0.1f); revisa("regresa a la línea negra", corriendo && !robot.invertido);
  linea(3.5f); correr(0.1f); blanca(3.5f); correr(0.2f);
  a = M.us; for (float &x : M.negro) x = 1;
  while (corriendo && M.us - a < 2000000) loop();
  snprintf(b, sizeof b, "para si lo levantan en un tramo blanco: %.2f s", (M.us - a) * 1e-6f); revisa(b, apagado() && M.us - a < 150000);
#endif
  linea(3.5f); correr(0.6f); toca(); correr(0.7f); a = M.us; for (int i = 0; i < 16; i++) M.negro[i] = i < 10;
  while (corriendo && M.us - a < 2000000) loop();
  snprintf(b, sizeof b, "para si ve algo raro (media barra negra): %.2f s", (M.us - a) * 1e-6f); revisa(b, apagado() && M.us - a < 1300000);
  linea(3.5f); correr(0.6f); toca(); correr(0.5f); linea(5.5f); correr(0.05f);
  revisa("línea a la derecha: la llanta izquierda empuja más", izq() > der());
  linea(3.5f); correr(0.1f); M.gz = -60; correr(0.05f);
  revisa("si gira solo a la derecha, corrige a la izquierda", der() > izq());
  { static sl_robot q; float r[16], n[SL_SENSORES]; memset(&q, 0, sizeof q); uint64_t a0 = M.us; linea(4.5f); leerRegleta(r); a0 = M.us - a0;
    for (float &x : r) x = (x - 600) / 2800;
    sl_regleta(&q, r, n, 0.001f);
    float w = 0, m = 0; for (int i = 0; i < SL_SENSORES; i++) { w += n[i]; m += n[i] * (i - (SL_SENSORES - 1) * 0.5f) * 9.525f; }
    printf("   lectura de la regleta: %.2f ms\n", a0 * 1e-3f); revisa("la regleta ubica bien la línea", fabsf(m / w - 9.525f) < 1.5f);
    /* franja atravesada, a 1 m/s: el centro del arco la pisa 3.6 ms antes que el sensor a 33 mm */
    memset(&q, 0, sizeof q); q.v = 1; int t0 = 0, t1 = 0;
    for (int t = 1; t < 60 && !t1; t++) {
      for (int i = 0; i < SL_FISICOS; i++) { float x = (i - (SL_FISICOS - 1) * 0.5f) * SL_PASO16 * 0.001f; r[i] = t * 0.001f - atras_real(x) > 0.020f; }
      sl_regleta(&q, r, n, 0.001f);
      int c = 0; for (float x : n) c += x > 0.5f;
      if (c && !t0) t0 = t;
      if (c == SL_SENSORES) t1 = t;
    }
    snprintf(b, sizeof b, "una franja atravesada llega pareja: %d ms", t1 - t0); revisa(b, t1 && t1 - t0 <= SL_FISICOS / 16 + 2 * (SL_FISICOS < 16)); }
  M.gz = 0.5f; linea(3.5f); if (corriendo) aprieta(); correr(0.6f); toca(); correr(0.7f);
  revisa("usa el acelerómetro y la corriente de los motores", corriendo && robot.mide_a && robot.mide_i && robot.corriente[0] > 0.1f && robot.corriente[0] < 0.2f);
  aprieta(); correr(0.6f); empuje = -3; toca(); correr(0.7f);
  revisa("acelerómetro montado al revés: lo nota y sigue sin él", corriendo && !robot.mide_a); aprieta(); correr(0.6f); empuje = 3;
  revisa("el perro guardián nunca se quedó sin comer", !colgado);
  printf(malas ? "%d FALLAS\n" : "todo bien\n", malas);
  return malas;
}
