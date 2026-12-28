/* Compila blackpill.ino en la PC y revisa el arranque y cada paro. Ver correr.sh. */
#include "Arduino.h"
#include "../blackpill/blackpill.ino"
Mundo M; Serie Serial1; Perro IWatchdog; Bus SPI; void imuCS(int v) { SPI.cs(v); }
static bool colgado = false;
void Mundo::avanza(uint64_t d) {
  us += d;
  if (boton && us > suelta) boton = false;
  if (latir && us - us_k > 200000) { us_k = us; rx.push_back('k'); }
  if (us_perro && us - us_perro > 200000) colgado = true;
}
static void correr(float s) { for (uint64_t f = M.us + (uint64_t)(s * 1e6); M.us < f;) loop(); }
static bool apagado() { return M.pwm[PB6] == 0 && M.pwm[PB7] == 0 && M.esc == 1000 && M.dig[PA8] == LOW; }
static int izq() { return M.dig[PB14] ? M.pwm[PB7] : -M.pwm[PB7]; }   /* con sentido */
static int der() { return M.dig[PB12] ? M.pwm[PB6] : -M.pwm[PB6]; }
static int malas = 0;
static void revisa(const char *n, bool ok) { printf("%s  %s\n", ok ? "bien " : "FALLA", n); malas += !ok; }
static void linea(float c) { for (int i = 0; i < 8; i++) { float d = 1.5f - fabsf(i - c); M.negro[i] = d < 0 ? 0 : d > 1 ? 1 : d; } }
static void blanca(float c) { linea(c); for (float &x : M.negro) x = 1 - x; }   /* tramo invertido */
static void aprieta() { M.boton = true; M.suelta = M.us + 60000; }
static void toca() { aprieta(); loop(); }
int main() {
  linea(3.5f); setup();
  revisa("enciende apagado", apagado());
  revisa("el BMI270 acepta su configuración", imuListo);
  M.mover = true; toca(); M.mover = false;
  revisa("calibra", calibrado);
  M.latir = false; M.rx.clear(); correr(0.6f); toca(); revisa("sin Bluetooth no arranca", !corriendo && apagado()); M.latir = true; correr(0.5f);
  M.volt = V_ARRANQUE - 0.3f; correr(0.5f); toca(); revisa("con batería baja no arranca", !corriendo && apagado()); M.volt = V_NORMAL; correr(0.5f);
  M.volt = V_LLENA > 9 ? 8.0f : 12.0f; correr(1.0f); toca(); revisa("con la batería del otro robot no arranca", !corriendo && apagado()); M.volt = V_NORMAL; correr(1.0f);
  M.az = 0.5f; toca(); revisa("inclinado no arranca", !corriendo && apagado()); M.az = 1;
  M.imu = false; toca(); revisa("sin giroscopio no arranca", !corriendo && apagado()); M.imu = true;
  struct { const char *n; int k; float max; } T[] = {{"para si se pierde el Bluetooth", 0, 0.75f}, {"para con el botón", 1, 0.20f}, {"para si lo levantan (todo negro)", 2, 0.15f},
    {"para sin línea (todo blanco)", 3, 0.30f}, {"para si se inclina", 4, 0.12f}, {"para si falla el giroscopio", 5, 0.05f}, {"para si el giroscopio se congela", 8, 0.05f}, {"para con batería baja", 6, 0.8f}, {"para con otra letra", 7, 0.01f}};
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
    if (t.k == 6) M.volt = V_MINIMO - 0.4f;
    if (t.k == 7) M.rx.push_back('x');
    while (corriendo && M.us - a < 2000000) loop();
    float s = (M.us - a) * 1e-6f;
    char b[120]; snprintf(b, sizeof b, "%s: %.2f s", t.n, s);
    revisa(b, iba && apagado() && s <= t.max);
    M.latir = true; M.boton = false; M.az = 1; M.imu = true; M.congelado = false; M.volt = V_NORMAL; linea(3.5f); correr(0.6f);
  }
  toca(); correr(0.5f); blanca(3.5f); correr(0.8f);
  revisa("tramo de línea blanca con bordes negros: sigue", corriendo && robot.invertido);
  for (float c = 3.5f; c < 4.8f; c += 0.1f) { blanca(c); correr(0.004f); }   /* la línea no brinca */
  correr(0.03f); revisa("línea blanca a la derecha: la llanta izquierda empuja más", izq() > der());
  linea(4.8f); correr(0.1f); revisa("regresa a la línea negra", corriendo && !robot.invertido);
  linea(3.5f); correr(0.1f); blanca(3.5f); correr(0.2f);
  uint64_t a = M.us; for (float &x : M.negro) x = 1;
  while (corriendo && M.us - a < 2000000) loop();
  char b[120]; snprintf(b, sizeof b, "para si lo levantan en un tramo blanco: %.2f s", (M.us - a) * 1e-6f); revisa(b, apagado() && M.us - a < 150000);
  linea(3.5f); correr(0.6f); toca(); correr(0.7f); a = M.us; for (int i = 0; i < 8; i++) M.negro[i] = i < 5;
  while (corriendo && M.us - a < 2000000) loop();
  snprintf(b, sizeof b, "para si ve algo raro (media barra negra): %.2f s", (M.us - a) * 1e-6f); revisa(b, apagado() && M.us - a < 1300000);
  linea(3.5f); correr(0.6f); toca(); correr(0.5f); linea(5.5f); correr(0.05f);
  revisa("línea a la derecha: la llanta izquierda empuja más", izq() > der());
  linea(3.5f); correr(0.1f); M.gz = -60; correr(0.05f);
  revisa("si gira solo a la derecha, corrige a la izquierda", der() > izq());
  revisa("el perro guardián nunca se quedó sin comer", !colgado);
  printf(malas ? "%d FALLAS\n" : "todo bien\n", malas);
  return malas;
}
