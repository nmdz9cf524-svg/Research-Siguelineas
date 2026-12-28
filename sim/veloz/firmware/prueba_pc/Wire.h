#pragma once
#include "Arduino.h"
struct I2C {
  int i = 0; uint8_t b[10];
  void setSCL(int) {} void setSDA(int) {} void begin() {} void setClock(int) {}
  void beginTransmission(int) {} void write(int) {}
  int endTransmission(bool = true) { M.avanza(60); return M.imu ? 0 : 2; }
  int requestFrom(int, int n) {
    M.avanza(230);
    int16_t a = (int16_t)(M.az * 8192), g = (int16_t)(M.gz * 16.4f);
    memset(b, 0, 10); b[0] = a >> 8; b[1] = a; b[8] = g >> 8; b[9] = g; i = 0;
    return M.imu ? n : 0;
  }
  int read() { return b[i++]; }
};
extern I2C Wire;
