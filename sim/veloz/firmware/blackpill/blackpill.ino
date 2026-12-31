/* Siguelíneas veloz CUCEI para STM32F411 Black Pill (núcleo Arduino "STM32duino").
 * SIN PROBAR EN HARDWARE: primero con las ruedas al aire y la turbina apagada.
 *
 * Copiar aquí ../core/siguelineas.h y .c, y el parametros.h DE ESTE ROBOT: ../robot_a, ../robot_b1
 * (Silverback), ../robot_b2 (Pololu de 6 V, batería 3S), ../robot_b2_14k (Pololu de 6 V, turbina de 14,000 KV
 * y batería 2S) o ../robot_siguetetas (JSumo ProFast, regleta XLINE 16 V2, turbina de 14,000 KV y batería 2S). No mezclarlos: cambian la batería, el límite de la turbina y los
 * motores. Con el de B1, los motores del B2 recibirían casi 11 V y se quemarían. En el IDE,
 * parametros.h trae también las medidas del robot: el núcleo lo incluye solo.
 * Sin memoria de pista ni encoders. Usa un giroscopio BMI270 por SPI (bmi270_config.h va en esta carpeta).
 *
 * Botón: primera pulsación calibra (mover el robot a mano sobre la línea 4 s),
 *        segunda arranca 1 s después, otra detiene.
 * Robots con ARRANQUE_IR (B2-14K, Siguetetas): el botón calibra, prepara el módulo de inicio infrarrojo y detiene, pero
 *        solo arranca el control. Para cada carrera: botón, desbloquear, iniciar. El módulo no corta la
 *        corriente: antes de tocar el robot, desconectar la batería.
 * Bluetooth a 9600: el celular debe mandar 'k' cada 0.2 s. Si deja de llegar 0.5 s, o llega
 * cualquier otra letra, todo se detiene. Sin esa señal no arranca.
 *
 * También se detiene si: se levanta o pierde la línea, se inclina más de 25 grados,
 * no responde el giroscopio, el programa se traba o una llanta se atora 0.8 s.
 *
 * NO MIDE LA BATERÍA. Revisarla con multímetro antes de conectarla: con la 3S en el robot A o en el B2-14K o el Siguetetas la
 * turbina recibiría hasta 11 V y podría reventar. Para no vaciar la LiPo, después de T_ARRANQUE segundos de
 * carrera ya no arranca, y a los T_BATERIA se detiene: cargarla y volver a encender.
 * Esa cuenta se borra al desconectar la batería: NO basta para cuidarla. Medirla después de cada carrera.
 * El rotor tarda en parar: esto no sustituye sacar la llave roja, o desconectar la batería en el B2-14K y el Siguetetas, antes
 * de tocar el robot.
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
#ifdef SL_XLINE16
/* Regleta XLINE 16 V2: OUT2 (analógica, 0 a 5 V) va a PA0 con el mismo divisor. No tiene ON ni usa OUT1. Vista desde arriba,
 * su sensor 0 queda a la derecha. Gasta 240 mA siempre. El sensor 15 va atrás, en el centro: no guía. */
const bool VOLTEADA = true;
#else
const bool VOLTEADA = false;     /* true si el canal 0 queda a la derecha: comprobarlo tapando un sensor */
#endif
const bool NEGRO_ALTO = true;    /* true si COM sube en negro: comprobarlo al calibrar */
/* Dos DRV8874 de Pololu en modo PH/EN (PMODE a tierra): EN = PWM, PH = sentido, SLEEP de los dos a STBY.
 * CS da 1.1 V por cada ampere: con esa corriente el programa calcula la velocidad, sin encoders. */
const int PWM_DER = PB6, PWM_IZQ = PB7, PH_DER = PB12, PH_IZQ = PB14, CS_IZQ = PA6, CS_DER = PA7;
const float AMPERES = 3.3f / 4095 / 1.1f;
const int STBY = PA8, BOTON = PB10, ESC = PB0;
/* Módulo BMI270 de UNIT: VCC a 5 V (trae su regulador), señales a 3.3 V, puente SB1 abierto, eje Z hacia arriba. */
const int IMU_CS = PA15, IMU_SCK = PB3, IMU_MISO = PB4, IMU_MOSI = PB5;
#ifndef TURBINA_PRUEBA
#define TURBINA_PRUEBA 0.3f
#endif
const float TURBINA_MAX = TURBINA_PRUEBA; /* subir solo tras medir empuje, corriente y temperatura */

/* Módulo de inicio infrarrojo JSumo MicroStart. Según su manual da 1 al iniciar y 0 al detener, y después de detener
 * hay que quitarle la corriente para volver a usarlo. Por eso su positivo va a un pin: gasta 3 mA y el programa lo
 * reinicia con el botón. Si se suelta un cable, la señal queda en 0 y el robot se detiene. */
#ifndef ARRANQUE_IR
#define ARRANQUE_IR 0
#endif
const int IR_INICIO = PB13, IR_VCC = PB15;

const bool PARO_REMOTO = true;  /* false solo si el reglamento prohíbe Bluetooth */

Servo esc;
sl_robot robot;
sl_param par = SL_PARAMETROS;
float sMin[16], sMax[16];
float sumaA = 0, sumaL = 0; bool ejesBien = true, verEjes = false;  /* revisan en marcha que el BMI270 no esté montado al revés */
float sesgo = 0, sesgoX = 0, sesgoY = 0, usado = 0, tInclinado = 0;    /* usado: segundos de carrera desde que se encendió */
int fallas = 0;
bool irListo = false;   /* el botón ya preparó el módulo: el siguiente inicio sí cuenta */
bool calibrado = false, corriendo = false, imuListo = false;
uint32_t antes, latido = 0;

/* rueda: m/s a los que va esa rueda, según el programa */
void motor(int pwm, int ph, float v, float rueda) {
  digitalWrite(ph, v > 0);
  float d = fabsf(v) / V_SUPUESTA, tope = 0.95f;   /* al frenar nunca 100 %: también se mide la corriente */
#ifdef PWM_LLENO
  if (v * rueda > 0) tope = 1;                     /* al empujar sí */
#endif
  analogWrite(pwm, (int)(1023.0f * (d > tope ? tope : d)));
}

/* Corriente promedio de cada motor durante un ciclo de PWM (50 us) */
void leerCorriente(float *i) {
  long a = 0, b = 0;
  for (int k = 0; k < 6; k++) { a += analogRead(CS_IZQ); b += analogRead(CS_DER); }
  i[0] = a * AMPERES / 6; i[1] = b * AMPERES / 6;
}

/* Lee los 16 sensores, de izquierda a derecha. Tarda unos 0.3 ms. */
void leerRegleta(float *x) {
  for (int i = 0; i < 16; i++) {
    int c = VOLTEADA && i < SL_FISICOS ? SL_FISICOS - 1 - i : i;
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

/* Ejes del módulo como va montado: su X hacia los sensores y su Y hacia la izquierda. Si queda girado, cambiar
 * estas dos líneas. Comprobarlo con la prueba 'g': al levantar la nariz sube "adelante"; al levantar el lado
 * derecho sube "derecha". */
#define A_ADELANTE(x, y) (x)
#define A_DERECHA(x, y) (-(y))

/* giro en rad/s (positivo a la derecha), aceleración vertical en g, y hacia adelante y a la derecha en m/s2.
 * false si el sensor se desconectó o si su reloj interno no avanza (se congeló o se reinició). */
bool imuDatos(float &giro, float &az, float &ade, float &der) {
  static uint32_t reloj = 0;
  uint8_t b[27];                               /* registros 0x00 a 0x1A, todos del mismo instante */
  imuLee(0x00, b, 27);
  uint32_t t = b[24] | b[25] << 8 | (uint32_t)b[26] << 16;
  bool avanza = t != reloj;
  reloj = t;
  if (b[0] != 0x24 || !avanza) return false;
  az = (int16_t)(b[0x11] << 8 | b[0x10]) / 8192.0f;                  /* 4 g */
  float x = (int16_t)(b[0x0D] << 8 | b[0x0C]) * (9.807f / 8192), y = (int16_t)(b[0x0F] << 8 | b[0x0E]) * (9.807f / 8192);
  ade = A_ADELANTE(x, y);
  der = A_DERECHA(x, y);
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
  bool iba = corriendo;
  corriendo = false;
  esc.writeMicroseconds(1000);
  analogWrite(PWM_DER, 0);
  analogWrite(PWM_IZQ, 0);
  digitalWrite(STBY, LOW);
  if (iba && !ejesBien) Serial1.println("acelerometro mal orientado: no se uso");
}

/* false si se pidió parar o se perdió el enlace */
bool enlace() {
  while (Serial1.available()) {
    int c = Serial1.read();
    if (c == '\r' || c == '\n') continue;
    if (c == 'g' && !corriendo) { verEjes = true; continue; }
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

/* true si la señal de iniciar se mantiene ms milisegundos seguidos */
bool irActivo(uint32_t ms) {
  uint32_t t = millis();
  do {
    IWatchdog.reload();
    if (!digitalRead(IR_INICIO)) return false;
  } while (millis() - t < ms);
  return true;
}

/* Quita y regresa la corriente al módulo: queda esperando desbloquear e iniciar. */
void irPrepara() {
  for (int k = 0; k < 2; k++) {
    digitalWrite(IR_VCC, k);
    for (uint32_t t = millis(); millis() - t < 400;) IWatchdog.reload();
  }
  irListo = !digitalRead(IR_INICIO);           /* si sigue en 1 después de reiniciarlo, algo está mal conectado */
  Serial1.println(irListo ? "con el control: desbloquear e iniciar" : "revisar el modulo de inicio");
}

/* true una vez por cada inicio del control. Sin prepararlo antes con el botón, no cuenta. */
bool irPide() {
  if (!irListo || !irActivo(30)) return false;
  irListo = false;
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

/* Promedia el giroscopio y el acelerómetro 0.5 s; falla si el robot se mueve, no está plano o no hay respuesta. */
bool cero() {
  float g = 0, a = 0, x = 0, y = 0, s = 0, z = 0, sx = 0, sy = 0, mn = 1e9f, mx = -1e9f;
  for (int i = 0; i < 500; i++) {
    IWatchdog.reload();
    if (!imuDatos(g, a, x, y)) return false;
    s += g;
    sx += x;
    sy += y;
    z += a;
    if (g < mn) mn = g;
    if (g > mx) mx = g;
    delay(1);
  }
  sesgo = s / 500;
  sesgoX = sx / 500;                           /* lo que marca quieto: inclinación y error del sensor */
  sesgoY = sy / 500;
  return mx - mn < 0.3f && fabsf(sesgo) < 0.3f && z / 500 > 0.9f && z / 500 < 1.1f;
}

void setup() {
  pinMode(STBY, OUTPUT);
  digitalWrite(STBY, LOW);
  for (int p : {PH_DER, PH_IZQ, PWM_DER, PWM_IZQ}) pinMode(p, OUTPUT);
  pinMode(BOTON, INPUT_PULLUP);
  if (ARRANQUE_IR) { pinMode(IR_INICIO, INPUT_PULLDOWN); pinMode(IR_VCC, OUTPUT); digitalWrite(IR_VCC, HIGH); }
  for (int p : SEL) pinMode(p, OUTPUT_OPEN_DRAIN);
  pinMode(IR_ON, OUTPUT_OPEN_DRAIN);
  digitalWrite(IR_ON, HIGH);
  analogReadResolution(12);
#ifdef PWM_HZ
  analogWriteFrequency(PWM_HZ);   /* motor sin núcleo: a 20 kHz la corriente brincaría mucho */
#else
  analogWriteFrequency(20000);
#endif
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
    if (verEjes) {                                                  /* prueba 'g': giro en grados/s y aceleraciones en cm/s2 */
      float g, z, x, y;
      verEjes = false;
      if (!imuListo) imuListo = imuInicia();
      if (!imuListo || !imuDatos(g, z, x, y)) { Serial1.println("no responde el BMI270"); return; }
      Serial1.print("giro a la derecha ");
      Serial1.print((int)(g * 57.3f));
      Serial1.print(", adelante ");
      Serial1.print((int)(x * 100));
      Serial1.print(", derecha ");
      Serial1.print((int)(y * 100));
      Serial1.println(" (al levantar la nariz sube adelante; al levantar el lado derecho sube derecha)");
    }
    bool pide = ARRANQUE_IR && irPide(), boton = pulsado();
    if (boton && !calibrado) { calibrar(); if (ARRANQUE_IR && calibrado) irPrepara(); return; }
    if (ARRANQUE_IR && boton) { irPrepara(); return; }
    if (ARRANQUE_IR ? !pide : !boton) return;
    if (!calibrado) { Serial1.println("falta calibrar"); return; }
    if (!sigue || (!ARRANQUE_IR && !esperar(1000))) { Serial1.println("sin enlace"); return; }
    if (usado > T_ARRANQUE) { Serial1.println("cargar bateria y reencender"); return; }
    if (!imuListo) imuListo = imuInicia();                          /* por si se conectó después */
    if (!imuListo) { Serial1.println("no responde el BMI270"); return; }
    if (!cero()) { Serial1.println("giroscopio: dejarlo quieto y plano"); return; }
    if (!enlace()) { Serial1.println("sin enlace"); return; }
    if (ARRANQUE_IR && !irActivo(0)) return;                        /* pidieron detener mientras se preparaba */
    sl_iniciar(&robot, &par, SL_GIRO);
    tInclinado = sumaA = sumaL = 0;
    ejesBien = true;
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
  if (ARRANQUE_IR) {
    static uint32_t irVisto = 0;                                    /* 5 ms seguidos sin señal: un pico de ruido no lo para */
    if (robot.t == 0 || digitalRead(IR_INICIO)) irVisto = millis();
    else if (millis() - irVisto > 5) { detener(); Serial1.println("detenido con el control"); return; }
  }
  if (micros() - antes < 1000) return; /* 1 kHz */
  float dt = (micros() - antes) * 1e-6f;
  antes = micros();
  usado += dt;
  float crudo[16], linea[SL_SENSORES], giro, az, ade, der;
  robot.mide_a = 0;
  if (imuDatos(giro, az, ade, der)) {
    fallas = 0;
    robot.giro = giro - sesgo;
    robot.acel = ade - sesgoX;                                     /* con esto sabe cuánto frena de verdad aunque patinen las llantas */
    robot.acel_y = der - sesgoY;
    robot.mide_a = ejesBien;
    if (robot.t < 0.3f) sumaA += robot.acel * dt;                  /* al arrancar tiene que sentir que va hacia adelante */
    else if (sumaA < 0.2f) ejesBien = false;
    sumaL += robot.acel_y * robot.giro * dt;                       /* en una curva a la derecha siente el empuje a la derecha */
    if (sumaL < -5) ejesBien = false;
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
  leerCorriente(robot.corriente);
  robot.mide_i = 1;
  sl_regleta(&robot, crudo, linea, dt);
  sl_salida u = sl_paso(&robot, linea, 0, 0, dt);
  if (robot.detenido) { detener(); if (robot.atasco) Serial1.println("llanta atorada: cortar la corriente y revisar"); return; }
  motor(PWM_IZQ, PH_IZQ, u.v_izq, robot.v + VIA / 2 * robot.giro);
  motor(PWM_DER, PH_DER, u.v_der, robot.v - VIA / 2 * robot.giro);
  esc.writeMicroseconds(pulsoTurbina(u.turbina));
}
