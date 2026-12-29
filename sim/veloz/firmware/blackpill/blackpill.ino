/* Siguelíneas veloz CUCEI para STM32F411 Black Pill (núcleo Arduino "STM32duino").
 * SIN PROBAR EN HARDWARE: primero con las ruedas al aire y la turbina apagada.
 *
 * Copiar aquí ../core/siguelineas.h y .c, y el parametros.h DE ESTE ROBOT: ../robot_a o ../robot_b.
 * No mezclarlos: cambian la batería, el límite de la turbina y los motores. En el IDE,
 * parametros.h trae también las medidas del robot: el núcleo lo incluye solo.
 * Sin memoria de pista ni encoders. Usa un giroscopio BMI270 por SPI (bmi270_config.h va en esta carpeta).
 *
 * Botón: primera pulsación calibra (mover el robot a mano sobre la línea 4 s),
 *        segunda arranca 1 s después, otra detiene.
 * Bluetooth a 9600: el celular debe mandar 'k' cada 0.2 s. Si deja de llegar 0.5 s, o llega
 * cualquier otra letra, todo se detiene. Sin esa señal no arranca.
 *
 * También se detiene si: se levanta o pierde la línea, se inclina más de 25 grados,
 * no responde el giroscopio o el programa se traba.
 *
 * NO MIDE LA BATERÍA. Revisarla con multímetro antes de conectarla: con la 3S en el robot A la turbina
 * recibiría hasta 11 V y podría reventar. Para no vaciar la LiPo, después de T_ARRANQUE segundos de
 * carrera ya no arranca, y a los T_BATERIA se detiene: cargarla y volver a encender.
 * El rotor tarda en parar: esto no sustituye sacar la llave roja antes de tocar el robot.
 *
 * Antes de usar este programa, probar motores y turbina con ../prueba/prueba.ino.
 */
#include <Servo.h>
#include <SPI.h>
#include <IWatchdog.h>
#include "parametros.h"
#include "bmi270_config.h"
extern "C" {
#include "siguelineas.h"
}

/* Regleta TRACE PRO a 5 V. S0..S3 y ON: salidas de drenaje abierto con resistencia de 2.2 k a 5 V.
 * COM pasa por un divisor de 10 k y 15 k: los pines no aguantan 5 V en modo analógico. */
const int SEL[4] = {PA1, PA2, PA3, PA4}, IR_ON = PA5, COM = PA0;
const bool VOLTEADA = false;     /* true si el canal 0 queda a la derecha: comprobarlo tapando un sensor */
const bool NEGRO_ALTO = true;    /* true si COM sube en negro: comprobarlo al calibrar */
const int PWM_DER = PB6, PWM_IZQ = PB7, DER1 = PB12, DER2 = PB13, IZQ1 = PB14, IZQ2 = PB15;
const int STBY = PA8, BOTON = PB10, ESC = PB0;
/* Módulo BMI270 de UNIT: VCC a 5 V (trae su regulador), señales a 3.3 V, puente SB1 abierto, eje Z hacia arriba. */
const int IMU_CS = PA15, IMU_SCK = PB3, IMU_MISO = PB4, IMU_MOSI = PB5;
#ifndef TURBINA_PRUEBA
#define TURBINA_PRUEBA 0.3f
#endif
const float TURBINA_MAX = TURBINA_PRUEBA; /* subir solo tras medir empuje, corriente y temperatura */

const bool PARO_REMOTO = true;  /* false solo si el reglamento prohíbe Bluetooth */

Servo esc;
sl_robot robot;
sl_param par = SL_PARAMETROS;
float sMin[16], sMax[16];
float sesgo = 0, usado = 0, tInclinado = 0;    /* usado: segundos de carrera desde que se encendió */
int fallas = 0;
bool calibrado = false, corriendo = false, imuListo = false;
uint32_t antes, latido = 0;

void motor(int pwm, int a, int b, float v) {
  digitalWrite(a, v > 0);
  digitalWrite(b, v < 0);
  float d = fabsf(v) / V_SUPUESTA;
  analogWrite(pwm, (int)(1023.0f * (d > 1 ? 1 : d)));
}

/* Lee los 16 sensores, de izquierda a derecha. Tarda unos 0.3 ms. */
void leerRegleta(float *x) {
  for (int i = 0; i < 16; i++) {
    int c = VOLTEADA ? 15 - i : i;
    for (int b = 0; b < 4; b++) digitalWrite(SEL[b], c >> b & 1);
    delayMicroseconds(8);                      /* que se asiente la señal */
    int a = analogRead(COM);
    x[i] = NEGRO_ALTO ? a : 4095 - a;
  }
}

/* BMI270 por SPI. Al leer, el primer byte después de la dirección no sirve. */
void imuEscribe(uint8_t r, const uint8_t *d, int n) {
  SPI.beginTransaction(SPISettings(8000000, MSBFIRST, SPI_MODE0));
  digitalWrite(IMU_CS, LOW);
  SPI.transfer(r);
  for (int i = 0; i < n; i++) SPI.transfer(d[i]);
  digitalWrite(IMU_CS, HIGH);
  SPI.endTransaction();
  delayMicroseconds(2);
}

void imuPone(uint8_t r, uint8_t v) { imuEscribe(r, &v, 1); }

void imuLee(uint8_t r, uint8_t *d, int n) {
  SPI.beginTransaction(SPISettings(8000000, MSBFIRST, SPI_MODE0));
  digitalWrite(IMU_CS, LOW);
  SPI.transfer(r | 0x80);
  SPI.transfer(0);
  for (int i = 0; i < n; i++) d[i] = SPI.transfer(0);
  digitalWrite(IMU_CS, HIGH);
  SPI.endTransaction();
}

/* Enciende el sensor y le carga su configuración. false si no está o no la aceptó. */
bool imuInicia() {
  uint8_t x;
  imuLee(0x00, &x, 1);                         /* la primera lectura lo pasa a modo SPI */
  delay(1);
  imuPone(0x7E, 0xB6);                         /* reiniciar */
  delay(3);
  imuLee(0x00, &x, 1);
  delay(1);
  imuLee(0x00, &x, 1);
  if (x != 0x24) return false;                 /* no es un BMI270 */
  imuPone(0x7C, 0x00);                         /* sin ahorro de energía */
  delay(1);
  imuPone(0x59, 0x00);
  for (int i = 0; i < 8192; i += 32) {
    uint8_t dir[2] = {(uint8_t)(i / 2 & 0x0F), (uint8_t)(i / 2 >> 4)};
    imuEscribe(0x5B, dir, 2);
    imuEscribe(0x5E, BMI270_CONFIG + i, 32);
  }
  imuPone(0x59, 0x01);
  delay(25);
  imuLee(0x21, &x, 1);
  if ((x & 0x0F) != 1) return false;           /* no aceptó la configuración */
  imuPone(0x7D, 0x0E);                         /* giroscopio, acelerómetro y temperatura */
  delay(1);
  imuPone(0x40, 0xAC);                         /* acelerómetro: 1600 Hz */
  imuPone(0x41, 0x01);                         /* 4 g */
  imuPone(0x42, 0xDC);                         /* giroscopio: 1600 Hz, filtro OSR2, poco ruido */
  imuPone(0x43, 0x00);                         /* 2000 grados/s */
  delay(60);
  uint8_t v[4];
  imuLee(0x40, v, 4);
  return v[0] == 0xAC && (v[1] & 3) == 1 && v[2] == 0xDC && (v[3] & 7) == 0;
}

/* giro en rad/s (positivo a la derecha) y aceleración vertical en g.
 * false si el sensor se desconectó o si su reloj interno no avanza (se congeló o se reinició). */
bool imuDatos(float &giro, float &az) {
  static uint32_t reloj = 0;
  uint8_t b[27];                               /* registros 0x00 a 0x1A, todos del mismo instante */
  imuLee(0x00, b, 27);
  uint32_t t = b[24] | b[25] << 8 | (uint32_t)b[26] << 16;
  bool avanza = t != reloj;
  reloj = t;
  if (b[0] != 0x24 || !avanza) return false;
  az = (int16_t)(b[0x11] << 8 | b[0x10]) / 8192.0f;                  /* 4 g */
  giro = -(int16_t)(b[0x17] << 8 | b[0x16]) / 16.384f * 0.0174533f;  /* 2000 grados/s */
  return true;
}

/* La turbina es de V_TURBINA volts: con más batería se le da menos acelerador.
 * Supone un ESC calibrado de 1000 a 2000 us y que su salida es proporcional: comprobarlo midiendo rpm. */
int pulsoTurbina(float u) {
  float tope = V_TURBINA / V_LLENA;            /* como si la batería siempre estuviera llena */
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
  float x[16];
  for (int i = 0; i < 16; i++) sMin[i] = 4095, sMax[i] = 0;
  for (uint32_t t = millis(); millis() - t < 4000;) {
    IWatchdog.reload();
    leerRegleta(x);
    for (int i = 0; i < 16; i++) {
      if (x[i] < sMin[i]) sMin[i] = x[i];
      if (x[i] > sMax[i]) sMax[i] = x[i];
    }
  }
  calibrado = true;
  for (int i = 0; i < 16; i++) if (sMax[i] - sMin[i] < 400) calibrado = false;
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
  for (int p : SEL) pinMode(p, OUTPUT_OPEN_DRAIN);
  pinMode(IR_ON, OUTPUT_OPEN_DRAIN);
  digitalWrite(IR_ON, HIGH);
  analogReadResolution(12);
  analogWriteFrequency(20000);
  analogWriteResolution(10);
  esc.attach(ESC, 1000, 2000);
  Serial1.setTx(PA9);
  Serial1.setRx(PA10);
  Serial1.begin(9600);
  detener();
  pinMode(IMU_CS, OUTPUT);
  digitalWrite(IMU_CS, HIGH);
  SPI.setSCLK(IMU_SCK);
  SPI.setMISO(IMU_MISO);
  SPI.setMOSI(IMU_MOSI);
  SPI.begin();
  delay(50);
  imuListo = imuInicia();
  if (!imuListo) Serial1.println("no responde el BMI270");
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
    if (usado > T_ARRANQUE) { Serial1.println("cargar bateria y reencender"); return; }
    if (!imuListo) imuListo = imuInicia();                          /* por si se conectó después */
    if (!imuListo) { Serial1.println("no responde el BMI270"); return; }
    if (!cero()) { Serial1.println("giroscopio: dejarlo quieto y plano"); return; }
    if (!enlace()) { Serial1.println("sin enlace"); return; }
    sl_iniciar(&robot, &par, SL_GIRO);
    tInclinado = 0;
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
  usado += dt;
  float crudo[16], linea[SL_SENSORES], giro, az;
  if (imuDatos(giro, az)) {
    fallas = 0;
    robot.giro = giro - sesgo;
    tInclinado = az < 0.9f ? tInclinado + dt : 0;                  /* cos 25 grados */
  } else fallas++;
  if (fallas > 5 || tInclinado > 0.08f || usado > T_BATERIA) {
    detener();
    if (fallas > 5) imuListo = false;                              /* volver a configurarlo antes de arrancar */
    Serial1.println(fallas > 5 ? "falla el giroscopio" : usado > T_BATERIA ? "cargar bateria" : "inclinado");
    return;
  }
  leerRegleta(crudo);
  for (int i = 0; i < 16; i++) {
    float x = (crudo[i] - sMin[i]) / (sMax[i] - sMin[i]);
    crudo[i] = x < 0 ? 0 : (x > 1 ? 1 : x);
  }
  sl_regleta(&robot, crudo, linea, dt);
  sl_salida u = sl_paso(&robot, linea, 0, 0, dt);
  if (robot.detenido) { detener(); return; }
  motor(PWM_IZQ, IZQ1, IZQ2, u.v_izq);
  motor(PWM_DER, DER1, DER2, u.v_der);
  esc.writeMicroseconds(pulsoTurbina(u.turbina));
}
