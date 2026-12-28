/* Aun quitando el límite de 30 %, la turbina no debe recibir más volts que los suyos. Ver correr.sh. */
#include "Arduino.h"
#include "../blackpill/blackpill.ino"
Mundo M; Serie Serial1; Perro IWatchdog; Bus SPI; void imuCS(int v) { SPI.cs(v); }
void Mundo::avanza(uint64_t d) { us += d; }
int main() {
  bool ok = true; float mx = 0;
  for (float bat = 0.7f * V_LLENA; bat <= V_LLENA + 0.001f; bat += 0.05f) {
    float v = (pulsoTurbina(1) - 1000) * 1e-3f * bat;
    if (v > mx) mx = v;
    ok = ok && pulsoTurbina(-1) == 1000 && pulsoTurbina(NAN) == 1000;
  }
  ok = ok && mx <= V_TURBINA + 0.01f && mx > V_TURBINA - 0.1f;
  printf("%s  tope de la turbina: %.2f V con batería de %.1f V (acelerador %d us)\n", ok ? "bien " : "FALLA", mx, V_LLENA, pulsoTurbina(1));
  return !ok;
}
