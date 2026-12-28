#pragma once
#include "Arduino.h"
struct Servo { void attach(int, int, int) {} void writeMicroseconds(int u) { M.esc = u; } };
