/* Siguelíneas CUCEI para STM32F411 Black Pill (núcleo Arduino "STM32duino").
 * SIN PROBAR EN HARDWARE: primero con las ruedas al aire y la turbina apagada.
 *
 * Copiar aquí ../core/siguelineas.h y .c, y parametros.h (lo genera sim/exportar.py).
 * Usa el modo sin memoria de pista, que no necesita encoders.
 *
 * Botón: primera pulsación calibra (mover el robot a mano sobre la línea 4 s),
 *        segunda arranca 1 s después, otra detiene.
 * Bluetooth a 9600: el celular debe mandar 'k' cada 0.2 s. Si deja de llegar 0.5 s, o llega
 * cualquier otra letra, todo se detiene. Sin esa señal no arranca.
 *
 * Antes de usar este programa, probar motores y turbina con ../prueba/prueba.ino.
 */
#include <Servo.h>
#include <IWatchdog.h>
extern "C" {
#include "siguelineas.h"
}
#include "parametros.h"

const int SENSOR[8] = {PA0, PA1, PA2, PA3, PA4, PA5, PA6, PA7}; /* izquierda a derecha */
const int PWM_DER = PB6, PWM_IZQ = PB7, DER1 = PB12, DER2 = PB13, IZQ1 = PB14, IZQ2 = PB15;
const int STBY = PA8, BOTON = PB10, ESC = PB0;
const float V_BATERIA = 8.4f;   /* peor caso: así nunca se pasan de 6 V los motores */
const float TURBINA_MAX = 0.5f; /* no subir sin medir temperatura del XT30 y del ESC */

const bool PARO_REMOTO = true;  /* false solo si el reglamento prohíbe Bluetooth */

Servo esc;
sl_robot robot;
sl_param par = SL_PARAMETROS;
float sMin[8], sMax[8];
bool calibrado = false, corriendo = false;
uint32_t antes, latido = 0;

void motor(int pwm, int a, int b, float v) {
  digitalWrite(a, v > 0);
  digitalWrite(b, v < 0);
  float d = fabsf(v) / V_BATERIA;
  analogWrite(pwm, (int)(1000.0f * (d > 0.71f ? 0.71f : d)));
}

void detener() {
  corriendo = false;
  esc.writeMicroseconds(1000);
  analogWrite(PWM_DER, 0);
  analogWrite(PWM_IZQ, 0);
  digitalWrite(STBY, LOW);
}

/* false si se pidió parar o se perdió el enlace */
bool enlace() {
  while (Serial1.available()) {
    int c = Serial1.read();
    if (c == '\r' || c == '\n') continue;
    if (c != 'k') { latido = 0; return false; }
    latido = millis();
  }
  return !PARO_REMOTO || (latido && millis() - latido < 500);
}

/* Pausa que alimenta al perro guardián y obedece el paro por Bluetooth */
bool esperar(uint32_t ms) {
  for (uint32_t t = millis(); millis() - t < ms;) {
    IWatchdog.reload();
    if (!enlace()) return false;
  }
  return true;
}

bool pulsado() {
  if (digitalRead(BOTON)) return false;
  delay(20);
  if (digitalRead(BOTON)) return false;
  while (!digitalRead(BOTON)) IWatchdog.reload();
  return true;
}

void calibrar() {
  for (int i = 0; i < 8; i++) sMin[i] = 4095, sMax[i] = 0;
  for (uint32_t t = millis(); millis() - t < 4000;) {
    IWatchdog.reload();
    for (int i = 0; i < 8; i++) {
      float x = analogRead(SENSOR[i]);
      if (x < sMin[i]) sMin[i] = x;
      if (x > sMax[i]) sMax[i] = x;
    }
  }
  calibrado = true;
  for (int i = 0; i < 8; i++) if (sMax[i] - sMin[i] < 400) calibrado = false;
  Serial1.println(calibrado ? "calibrado" : "sin contraste: repetir");
}

void setup() {
  pinMode(STBY, OUTPUT);
  digitalWrite(STBY, LOW);
  for (int p : {DER1, DER2, IZQ1, IZQ2, PWM_DER, PWM_IZQ}) pinMode(p, OUTPUT);
  pinMode(BOTON, INPUT_PULLUP);
  analogReadResolution(12);
  analogWriteFrequency(20000);
  analogWriteResolution(10);
  esc.attach(ESC, 1000, 2000);
  Serial1.setTx(PA9);
  Serial1.setRx(PA10);
  Serial1.begin(9600);
  detener();
  if (par.turbina > TURBINA_MAX) par.turbina = TURBINA_MAX;
  IWatchdog.begin(200000); /* si el programa se traba 0.2 s, reinicia y todo queda apagado */
}

void loop() {
  IWatchdog.reload();
  bool sigue = enlace();
  if (!sigue && corriendo) detener();
  if (!corriendo) {
    if (!pulsado()) return;
    if (!calibrado) { calibrar(); return; }
    if (!sigue || !esperar(1000)) { Serial1.println("sin enlace"); return; }
    sl_iniciar(&robot, &par, SL_REACTIVO);
    digitalWrite(STBY, HIGH);
    corriendo = true;
    antes = micros();
    return;
  }
  if (!digitalRead(BOTON) && robot.t > 0.5f) {
    detener();
    while (!digitalRead(BOTON)) IWatchdog.reload();
    delay(50);
    return;
  }
  if (micros() - antes < 1000) return; /* 1 kHz */
  float dt = (micros() - antes) * 1e-6f;
  antes = micros();
  float linea[8];
  for (int i = 0; i < 8; i++) { /* negro refleja menos: el QTR-8A da más voltaje */
    float x = (analogRead(SENSOR[i]) - sMin[i]) / (sMax[i] - sMin[i]);
    linea[i] = x < 0 ? 0 : (x > 1 ? 1 : x);
  }
  sl_salida u = sl_paso(&robot, linea, 0, 0, dt);
  if (robot.detenido) { detener(); return; }
  motor(PWM_IZQ, IZQ1, IZQ2, u.v_izq);
  motor(PWM_DER, DER1, DER2, u.v_der);
  esc.writeMicroseconds(1000 + (int)(1000 * u.turbina));
}
