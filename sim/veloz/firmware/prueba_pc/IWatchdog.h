#pragma once
#include "Arduino.h"
struct Perro { void begin(int) { M.us_perro = M.us; } void reload() { M.us_perro = M.us; } };
extern Perro IWatchdog;
