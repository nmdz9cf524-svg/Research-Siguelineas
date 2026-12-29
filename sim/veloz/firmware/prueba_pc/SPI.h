/* BMI270 de mentira: habla SPI como el real en lo que usa blackpill.ino. */
#pragma once
#include "Arduino.h"
#include "../blackpill/bmi270_config.h"
enum { MSBFIRST, SPI_MODE0 };
struct SPISettings { SPISettings(int, int, int) {} };
struct Bus {
  uint8_t r[128] = {0}, conf[8192] = {0};
  int n = -1, dir = 0; bool lee = false, bien = false;
  uint32_t t0 = 0; float ns = 0;
  void reinicia() { memset(r, 0, sizeof r); memset(conf, 0, sizeof conf); r[0] = 0x24; r[0x7C] = 3; r[0x21] = 0; }
  void setSCLK(int) {} void setMISO(int) {} void setMOSI(int) {} void begin() { reinicia(); }
  void beginTransaction(SPISettings) {} void endTransaction() {}
  void cs(int v) {
    n = v == LOW ? 0 : -1;
    if (v == LOW && r[0x7D] & 2) {   /* datos y reloj solo si está encendido */
      int16_t a = (int16_t)(M.az * 8192), g = (int16_t)(M.gz * 16.384f);
      if (!M.congelado) { uint32_t t = (uint32_t)(M.us / 39); r[0x18] = t; r[0x19] = t >> 8; r[0x1A] = t >> 16; }
      int16_t x = (int16_t)(M.ax * 8192 / 9.807f), y = (int16_t)(-M.ay * 8192 / 9.807f); r[0x0C] = x; r[0x0D] = x >> 8; r[0x0E] = y; r[0x0F] = y >> 8;
      r[0x10] = a; r[0x11] = a >> 8; r[0x16] = g; r[0x17] = g >> 8;
    }
  }
  uint8_t transfer(uint8_t x) {
    ns += 1000; if (ns >= 1000) { M.avanza(1); ns -= 1000; }
    if (!M.imu) return 0xFF;           /* desconectado: la línea se queda en alto */
    if (n < 0) return 0xFF;
    int k = n++;
    if (k == 0) { dir = x & 0x7F; lee = x & 0x80; return 0; }
    if (lee) return k == 1 ? 0xA5 : r[(dir + k - 2) & 127];
    if (dir == 0x5E) { int p = 2 * ((r[0x5B] & 15) | r[0x5C] << 4) + k - 1; if (p < 8192 && r[0x7C] == 0) conf[p] = x; return 0; }
    int d = (dir + k - 1) & 127;
    if (d == 0x7E && x == 0xB6) { reinicia(); return 0; }
    r[d] = x;
    if (d == 0x59 && x == 1) r[0x21] = !memcmp(conf, BMI270_CONFIG, 8192) ? 1 : 2;
    return 0;
  }
};
extern Bus SPI;
