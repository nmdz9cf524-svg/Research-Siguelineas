/* Prueba por partes, desde el celular por Bluetooth (9600). SIN PROBAR EN HARDWARE.
 * Ruedas al aire. La primera vez, con el cable de señal del ESC (PB0) desconectado.
 *
 * d = motor derecho 1 s     i = motor izquierdo 1 s. Al final manda la corriente (mA) que ve el driver
 * t = turbina de 10 a 30 %, un escalón de 10 % cada segundo, y se apaga
 * s = lee los 16 sensores (0 a 4095), de canal 0 a 15. Sirve para comprobar VOLTEADA y NEGRO_ALTO
 *     de blackpill.ino: con el robot en el piso, tapar un extremo y luego poner la línea debajo.
 * m = dice 1 si el módulo de inicio infrarrojo está en iniciar y 0 si está en detener (robots B2-14K y Siguetetas, pin PB13).
 *     Con su cable suelto debe decir 0. Después de detener hay que reiniciarlo con la letra n (pin PB15).
 * Cualquier letra durante una prueba la detiene.
 */
#include <Servo.h>
#include <IWatchdog.h>

const int PWM_DER = PB6, PWM_IZQ = PB7, PH_DER = PB12, PH_IZQ = PB14, CS_IZQ = PA6, CS_DER = PA7; /* dos DRV8874 en modo PH/EN */
const int STBY = PA8, BOTON = PB10, ESC = PB0, IR_INICIO = PB13, IR_VCC = PB15;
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
  for (int p : {STBY, PH_DER, PH_IZQ, PWM_DER, PWM_IZQ}) pinMode(p, OUTPUT);
  pinMode(BOTON, INPUT_PULLUP);
  pinMode(IR_INICIO, INPUT_PULLDOWN);
  pinMode(IR_VCC, OUTPUT);
  digitalWrite(IR_VCC, HIGH);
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
  apagar();
  IWatchdog.begin(200000);
}

void loop() {
  IWatchdog.reload();
  int c = Serial1.available() ? Serial1.read() : 0;
  if (c == 'd' || c == 'i') {
    digitalWrite(c == 'd' ? PH_DER : PH_IZQ, HIGH);
    digitalWrite(STBY, HIGH);
    analogWrite(c == 'd' ? PWM_DER : PWM_IZQ, 240); /* de 2 a 3 V, según la batería */
    if (seguir(900)) {                         /* corriente en miliamperes, ya con velocidad pareja */
      long a = 0;
      for (int k = 0; k < 200; k++) a += analogRead(c == 'd' ? CS_DER : CS_IZQ);
      Serial1.print("mA: ");
      Serial1.println((int)(a / 200 * 3300.0f / 4095 / 1.1f));
    }
  } else if (c == 't') {
    for (int p = 10; p <= 30; p += 10) {
      esc.writeMicroseconds(1000 + 10 * p);
      if (!seguir(1000)) break;
    }
  } else if (c == 'm') {
    Serial1.println(digitalRead(IR_INICIO));
  } else if (c == 'n') {
    digitalWrite(IR_VCC, LOW);
    seguir(400);
    digitalWrite(IR_VCC, HIGH);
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
