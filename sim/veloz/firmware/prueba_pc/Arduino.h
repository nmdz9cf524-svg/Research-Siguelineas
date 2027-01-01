/* Tarjeta de mentira para compilar y probar blackpill.ino en una PC. */
#pragma once
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <deque>
#include "parametros.h"
#ifndef R_MOTOR
#define R_PRUEBA 7.5f
#else
#define R_PRUEBA R_MOTOR
#endif
enum { PA0, PA1, PA2, PA3, PA4, PA5, PA6, PA7, PA8, PA9, PA10, PA15, PB0, PB1, PB3, PB4, PB5, PB6, PB7, PB8, PB9, PB10, PB12, PB13, PB14, PB15, N_PINES };
enum { LOW, HIGH, OUTPUT, INPUT_PULLUP, INPUT_PULLDOWN, OUTPUT_OPEN_DRAIN };
struct Mundo {
  uint64_t us = 0, us_k = 0, us_perro = 0, suelta = 0, ir_baja = ~0ull;   /* ir_baja: cuándo se acaba la señal del control */
  int pwm[N_PINES] = {0}, dig[N_PINES] = {0}, esc = 0;
  float az = 1.0f, ax = 0, ay = 0, gz = 0.5f, negro[16] = {0};
  bool ir = false, boton = false, imu = true, congelado = false, latir = true, mover = false, traba = false; float lee = 1;   /* lee: cuánto de la corriente real mide el driver */
  std::deque<int> rx;
  void avanza(uint64_t d);
};
extern Mundo M;
inline uint32_t micros() { M.avanza(20); return (uint32_t)M.us; }
inline uint32_t millis() { M.avanza(20); return (uint32_t)(M.us / 1000); }
inline void delay(int ms) { M.avanza(ms * 1000ull); }
inline void pinMode(int, int) {}
void imuCS(int v);
inline void digitalWrite(int p, int v) { M.dig[p] = v; if (p == PB15 && !v) M.ir = false;   /* sin corriente, el módulo de inicio se reinicia */
  if (p == PA15) imuCS(v); }
inline void delayMicroseconds(int us) { M.avanza(us); }
inline int digitalRead(int p) { M.avanza(5); return p == PB10 ? !M.boton : p == PB13 ? M.ir : M.dig[p]; }
inline void analogWrite(int p, int v) { M.pwm[p] = v; }
inline void analogReadResolution(int) {}
inline void analogWriteFrequency(int) {}
inline void analogWriteResolution(int) {}
inline int analogRead(int p) {
  M.avanza(4);
  if (M.traba && p == PA6) return (int)(M.pwm[PB7] / 1023.0f * M.lee * V_SUPUESTA / R_PRUEBA * 1.1f / 3.3f * 4095);   /* llanta izquierda atorada: no gira y toda la corriente pasa */
  if (p == PA6 || p == PA7) return 200;   /* 0.15 A en cada motor */
  if (p != PA0) return 0;
  p = M.dig[PA1] | M.dig[PA2] << 1 | M.dig[PA3] << 2 | M.dig[PA4] << 3;   /* el multiplexor de la regleta */
  float x = !M.dig[PA5] ? 0.0f : M.mover ? (float)((M.us / 100000 + p) % 2) : M.negro[p];
  return 600 + (int)(2800 * x);
}
struct Serie {
  void setTx(int) {} void setRx(int) {} void begin(int) {}
  int available() { return (int)M.rx.size(); }
  int read() { int c = M.rx.front(); M.rx.pop_front(); return c; }
  void print(int) {}
  void print(char) {}
  void print(const char *) {}
  void println(const char *s) { printf("   robot dice: %s\n", s); }
};
extern Serie Serial1;
