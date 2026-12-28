/* Siguelíneas veloz CUCEI para STM32F411 Black Pill (núcleo Arduino "STM32duino").
 * SIN PROBAR EN HARDWARE: primero con las ruedas al aire y la turbina apagada.
 *
 * Copiar aquí ../core/siguelineas.h y .c, y el parametros.h DE ESTE ROBOT: ../robot_a o ../robot_b.
 * No mezclarlos: cambian la batería, el límite de la turbina y los motores. En el IDE,
 * parametros.h trae también las medidas del robot: el núcleo lo incluye solo.
 * Sin memoria de pista ni encoders. Usa un giroscopio MPU-6050.
 *
 * Botón: primera pulsación calibra (mover el robot a mano sobre la línea 4 s),
 *        segunda arranca 1 s después, otra detiene.
 * Bluetooth a 9600: el celular debe mandar 'k' cada 0.2 s. Si deja de llegar 0.5 s, o llega
 * cualquier otra letra, todo se detiene. Sin esa señal no arranca.
 *
 * También se detiene si: se levanta o pierde la línea, se inclina más de 25 grados, la batería
 * baja de V_MINIMO, no responde el giroscopio o el programa se traba.
 * El rotor tarda en parar: esto no sustituye sacar la llave roja antes de tocar el robot.
 *
 * Antes de usar este programa, probar motores y turbina con ../prueba/prueba.ino.
 */
#include <Servo.h>
#include <Wire.h>
#include <IWatchdog.h>
#include "parametros.h"
extern "C" {
#include "siguelineas.h"
}

const int SENSOR[8] = {PA0, PA1, PA2, PA3, PA4, PA5, PA6, PA7}; /* izquierda a derecha */
const int PWM_DER = PB6, PWM_IZQ = PB7, DER1 = PB12, DER2 = PB13, IZQ1 = PB14, IZQ2 = PB15;
const int STBY = PA8, BOTON = PB10, ESC = PB0;
const int BATERIA = PB1;         /* divisor. Robot A: 20 k / 10 k. Robot B: 33 k / 10 k (12.6 V -> 2.9 V) */
const int IMU = 0x68;            /* MPU-6050 en PB8 (SCL) y PB9 (SDA), eje Z hacia arriba */
#ifndef TURBINA_PRUEBA
#define TURBINA_PRUEBA 0.3f
#endif
const float TURBINA_MAX = TURBINA_PRUEBA; /* subir solo tras medir empuje, corriente y temperatura */

const bool PARO_REMOTO = true;  /* false solo si el reglamento prohíbe Bluetooth */

Servo esc;
sl_robot robot;
sl_param par = SL_PARAMETROS;
float sMin[8], sMax[8];
float sesgo = 0, bat = V_ARRANQUE, tBaja = 0, tInclinado = 0;
int fallas = 0;
bool calibrado = false, corriendo = false;
uint32_t antes, latido = 0;

void motor(int pwm, int a, int b, float v) {
  digitalWrite(a, v > 0);
  digitalWrite(b, v < 0);
  float d = fabsf(v) / (bat > V_MINIMO ? bat : V_MINIMO);   /* compensa la batería */
  analogWrite(pwm, (int)(1023.0f * (d > 1 ? 1 : d)));
}

void imuEscribe(uint8_t r, uint8_t v) {
  Wire.beginTransmission(IMU);
  Wire.write(r);
  Wire.write(v);
  Wire.endTransmission();
}

/* giro en rad/s (positivo a la derecha) y aceleración vertical en g. false si no responde. */
bool imuDatos(float &giro, float &az) {
  uint8_t b[10];
  Wire.beginTransmission(IMU);
  Wire.write(0x3F);
  if (Wire.endTransmission(false) != 0 || Wire.requestFrom(IMU, 10) != 10) return false;
  for (int i = 0; i < 10; i++) b[i] = Wire.read();
  az = (int16_t)(b[0] << 8 | b[1]) / 8192.0f;                      /* 4 g */
  giro = -(int16_t)(b[8] << 8 | b[9]) / 16.4f * 0.0174533f;        /* 2000 grados/s */
  return true;
}

void leerBateria() { bat += 0.02f * (analogRead(BATERIA) * 3.3f / 4095 * DIVISOR - bat); }

/* La turbina es de V_TURBINA volts: con más batería se le da menos acelerador.
 * Supone un ESC calibrado de 1000 a 2000 us y que su salida es proporcional: comprobarlo midiendo rpm. */
int pulsoTurbina(float u) {
  float tope = V_TURBINA / (bat > V_TURBINA ? bat : V_TURBINA);
  if (tope > TURBINA_MAX) tope = TURBINA_MAX;
  if (!(u > 0)) u = 0;
  return 1000 + (int)(1000 * (u < tope ? u : tope));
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

/* Promedia el giroscopio 0.5 s; falla si el robot se mueve, no está plano o no hay respuesta. */
bool cero() {
  float g = 0, a = 0, s = 0, z = 0, mn = 1e9f, mx = -1e9f;
  for (int i = 0; i < 500; i++) {
    IWatchdog.reload();
    if (!imuDatos(g, a)) return false;
    s += g;
    z += a;
    if (g < mn) mn = g;
    if (g > mx) mx = g;
    delay(1);
  }
  sesgo = s / 500;
  return mx - mn < 0.3f && fabsf(sesgo) < 0.3f && z / 500 > 0.9f && z / 500 < 1.1f;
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
  Wire.setSCL(PB8);
  Wire.setSDA(PB9);
  Wire.begin();
  Wire.setClock(400000);
  delay(50);
  imuEscribe(0x6B, 0x01);   /* despertar */
  imuEscribe(0x1A, 0x01);   /* filtro de 188 Hz: 2 ms de retraso */
  imuEscribe(0x1B, 0x18);   /* 2000 grados/s */
  imuEscribe(0x1C, 0x08);   /* 4 g */
  for (int i = 0; i < 300; i++) leerBateria();
  IWatchdog.begin(200000); /* si el programa se traba 0.2 s, reinicia y todo queda apagado */
}

void loop() {
  IWatchdog.reload();
  leerBateria();
  bool sigue = enlace();
  if (!sigue && corriendo) detener();
  if (!corriendo) {
    if (!pulsado()) return;
    if (!calibrado) { calibrar(); return; }
    if (!sigue || !esperar(1000)) { Serial1.println("sin enlace"); return; }
    if (bat < V_ARRANQUE) { Serial1.println("cargar bateria"); return; }
    if (bat > V_LLENA + 0.4f) { Serial1.println("bateria equivocada para este robot"); return; }
    if (!cero()) { Serial1.println("giroscopio: dejarlo quieto y plano"); return; }
    if (!enlace()) { Serial1.println("sin enlace"); return; }
    sl_iniciar(&robot, &par, SL_GIRO);
    tBaja = tInclinado = 0;
    fallas = 0;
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
  float linea[8], giro, az;
  if (imuDatos(giro, az)) {
    fallas = 0;
    robot.giro = giro - sesgo;
    tInclinado = az < 0.9f ? tInclinado + dt : 0;                  /* cos 25 grados */
  } else fallas++;
  tBaja = bat < V_MINIMO ? tBaja + dt : 0;
  if (fallas > 5 || tInclinado > 0.08f || tBaja > 0.3f) {
    detener();
    Serial1.println(fallas > 5 ? "falla el giroscopio" : tBaja > 0.3f ? "bateria baja" : "inclinado");
    return;
  }
  for (int i = 0; i < 8; i++) { /* negro refleja menos: el QTR-8A da más voltaje */
    float x = (analogRead(SENSOR[i]) - sMin[i]) / (sMax[i] - sMin[i]);
    linea[i] = x < 0 ? 0 : (x > 1 ? 1 : x);
  }
  sl_salida u = sl_paso(&robot, linea, 0, 0, dt);
  if (robot.detenido) { detener(); return; }
  motor(PWM_IZQ, IZQ1, IZQ2, u.v_izq);
  motor(PWM_DER, DER1, DER2, u.v_der);
  esc.writeMicroseconds(pulsoTurbina(u.turbina));
}
