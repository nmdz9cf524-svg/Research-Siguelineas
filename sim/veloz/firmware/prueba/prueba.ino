/* Prueba por partes, desde el celular por Bluetooth (9600). SIN PROBAR EN HARDWARE.
 * Ruedas al aire. La primera vez, con el cable de señal del ESC (PB0) desconectado.
 *
 * d = motor derecho 1 s     i = motor izquierdo 1 s
 * t = turbina de 10 a 50 %, un escalón de 10 % cada segundo, y se apaga
 * s = lee los 16 sensores (0 a 4095), de canal 0 a 15. Sirve para comprobar VOLTEADA y NEGRO_ALTO
 *     de blackpill.ino: con el robot en el piso, tapar un extremo y luego poner la línea debajo.
 * Cualquier letra durante una prueba la detiene.
 */
#include <Servo.h>
#include <IWatchdog.h>

const int PWM_DER = PB6, PWM_IZQ = PB7, DER1 = PB12, DER2 = PB13, IZQ1 = PB14, IZQ2 = PB15;
const int STBY = PA8, BOTON = PB10, ESC = PB0;
/* Regleta TRACE PRO: mismas conexiones que en blackpill.ino */
const int SEL[4] = {PA1, PA2, PA3, PA4}, IR_ON = PA5, COM = PA0;
Servo esc;

void apagar() {
  esc.writeMicroseconds(1000);
  analogWrite(PWM_DER, 0);
  analogWrite(PWM_IZQ, 0);
  digitalWrite(STBY, LOW);
}

/* true si se cumplió el tiempo sin que pidieran parar */
bool seguir(uint32_t ms) {
  for (uint32_t t = millis(); millis() - t < ms;) {
    IWatchdog.reload();
    int c = Serial1.available() ? Serial1.read() : -1;
    if (c >= 0 && c != '\r' && c != '\n') return false;
    if (!digitalRead(BOTON)) return false;
  }
  return true;
}

void setup() {
  for (int p : {STBY, DER1, DER2, IZQ1, IZQ2, PWM_DER, PWM_IZQ}) pinMode(p, OUTPUT);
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
  apagar();
  IWatchdog.begin(200000);
}

void loop() {
  IWatchdog.reload();
  int c = Serial1.available() ? Serial1.read() : 0;
  if (c == 'd' || c == 'i') {
    digitalWrite(c == 'd' ? DER1 : IZQ1, HIGH);
    digitalWrite(c == 'd' ? DER2 : IZQ2, LOW);
    digitalWrite(STBY, HIGH);
    analogWrite(c == 'd' ? PWM_DER : PWM_IZQ, 240); /* de 2 a 3 V, según la batería */
    seguir(1000);
  } else if (c == 't') {
    for (int p = 10; p <= 50; p += 10) {
      esc.writeMicroseconds(1000 + 10 * p);
      if (!seguir(1000)) break;
    }
  } else if (c == 's') {
    for (int i = 0; i < 16; i++) {
      for (int b = 0; b < 4; b++) digitalWrite(SEL[b], i >> b & 1);
      delayMicroseconds(8);
      Serial1.print(analogRead(COM));
      Serial1.print(i < 15 ? ' ' : '\n');
      IWatchdog.reload();
    }
  }
  apagar();
}
