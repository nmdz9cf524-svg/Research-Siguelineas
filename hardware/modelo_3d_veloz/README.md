# Modelo 3D del robot A (220 g de succión)

![Robot](robot_veloz.png)

> **Todavía no se arma.** Nada se ha construido ni medido. Alguien con experiencia debe revisar el diseño antes de fabricarlo o usarlo.

> **No imprimir todavía la jaula ni colocar la turbina como sale aquí.** La ficha de la QF1611 dice 50 mm de largo total y este modelo la supone de unos 28 mm: el motor no cabe en la jaula. En los robots B ya se corrigió; en el A falta. Además, a 7.4 V la turbina pide 19.3 A y la ficha permite 20 A solo por 10 segundos: probarla por debajo del tope.

Modelo interactivo (privado): <https://claude.ai/artifact/SuxBkTbkjFGxoYL6F4GiuJ>. Lista de compra: [`lista_robot_veloz.md`](../lista_robot_veloz.md).

## Qué trae

| Pedido | En el modelo |
|---|---|
| Una regleta de 16 sensores | TRACE PRO, curva, a 152 mm del eje y a 3 mm del piso |
| Lo más ligero posible | Placa de 0.8 mm, tornillos M3 de aluminio, cuna y tapa delgadas y en ABS. La jaula de la turbina no se adelgazó |
| Motores Silverback de E-Robots | Dos, directos a la batería 2S. Pesan 29 g cada uno: por eso subió el peso |
| Sin encoders | Dos drivers DRV8874 miden la corriente de cada motor y con eso se calcula la velocidad |
| PCB como chasis | FR4 de 0.8 mm; encima van Black Pill, dos drivers, giroscopio y regulador |
| Llantas más largas, diámetro igual o menor | JSumo JS2042: 40 mm de largo y 20 mm de diámetro |
| Turbina de 14,000 rpm por volt a 7.4 V | QX-Motor QF1611 de 30 mm |
| 220 g de succión | 2.16 N en la simulación. **Falta medirlo** |
| Orificio vacío | Ø33 mm, sin rejilla |
| Faldón de cinta americana | Cuadro pegado a la base, con 20 mm flexibles por lado. Las esquinas traseras van recortadas para no rozar las llantas |

Mide unos 178 mm de ancho y 230 mm de largo con la llave puesta. El modelo estima 229 g sin cables; la simulación usa 235 g. Pesar el robot real. Con la succión, la placa se dobla unos 0.8 mm según un cálculo sencillo.

## Archivos

- `robot_veloz.step`: robot completo.
- `placa.dxf`: contorno y barrenos de la PCB, en mm. No incluye las pistas. **Que la corte el fabricante de PCB, nunca con láser:** el FR4 suelta humo tóxico y puede arder.
- `stl/`: cuna, tapa de motores, jaula y `base_banco` (soporte con rejilla para probar la turbina), en ABS con ventilación al imprimir, o PETG con unos 5 g más. La jaula va maciza. La base de banco no está revisada junto con el robot: probar que asiente antes de encender nada.

## Conexiones

Son las del programa [`blackpill.ino`](../../sim/veloz/firmware/blackpill/blackpill.ino).

| Black Pill | Va a |
|---|---|
| PA1, PA2, PA3, PA4 | S0, S1, S2, S3 de la regleta |
| PA5 | ON de la regleta |
| PA0 | COM de la regleta, **con divisor**: 10 k en serie y 15 k a tierra |
| PB6 / PB7 | EN del driver derecho / izquierdo |
| PB12 / PB14 | PH (sentido) del driver derecho / izquierdo |
| PA7 / PA6 | CS (corriente) del driver derecho / izquierdo |
| PA8 | SLEEP de los dos drivers |
| PB0 | Señal del ESC de la turbina |
| PB3 / PB4 / PB5 / PA15 | SCK (SCL) / MISO (SDO) / MOSI (SDA) / CS del BMI270 |
| PB10 | Botón |
| PB13 / PB15 | Solo B2-14K: señal / positivo del [módulo de inicio](../modulo_inicio.md) |
| PA9 / PA10 | TX / RX hacia el Bluetooth |

**Regleta TRACE PRO.** Va a 5 V y se maneja con 6 pines: cuatro eligen el sensor, uno la enciende y uno lee. S0 a S3 y ON llevan una resistencia de 2.2 k a 5 V cada uno, porque la tienda no dice si acepta señales de 3.3 V. **COM nunca va directo:** ese pin no aguanta 5 V. Antes de correr hay que comprobar tres cosas que la tienda no publica: si el canal 0 es el de la izquierda (`VOLTEADA`), si la lectura sube en negro (`NEGRO_ALTO`) y si se enciende con ON en alto. La letra `s` de [`prueba.ino`](../../sim/veloz/firmware/prueba/prueba.ino) muestra las 16 lecturas.

**DRV8874 de Pololu, uno por motor.** PMODE va a tierra (modo PH/EN). VIN y GND a la batería después del fusible de 5 A; OUT1 y OUT2 al motor. CS entrega unos 1.1 V por amper. Con SLEEP a 3.3 V, la tarjeta limita la corriente a unos 2.9 A y CS no debería pasar de 3.3 V: **confirmarlo con multímetro antes de conectar CS a la Black Pill.** El programa nunca pide 100 % de PWM, porque la corriente se mide mejor cuando hay un momento de freno.

**BMI270 de UNIT.** VCC a **5 V**, no a 3.3: el módulo trae un regulador y su hoja de datos pide de 3.6 a 6 V, aunque su README diga 3.3. Las señales sí son de 3.3 V. Dejar abierto el puente SB1 para usar SPI. Más en [`esquematicos/`](../esquematicos/).

También se usa su acelerómetro: la corriente dice a qué velocidad giran las llantas, y el acelerómetro cuánto frena el robot de verdad cuando patinan. Por eso importa cómo va montado: **X hacia los sensores, Y a la izquierda**, a 81 mm del eje y 16 mm a la derecha del centro. Con el robot detenido, la letra `g` por Bluetooth muestra las lecturas: al levantar la nariz debe subir "adelante" y al levantar el lado derecho, "derecha". Si no, cambiar `A_ADELANTE` y `A_DERECHA` en `blackpill.ino`. El programa también lo revisa al arrancar y, si no cuadra, corre sin él.

**Batería.** El programa calcula su voltaje mientras corre, con la corriente y el giroscopio, pero solo para medir bien la velocidad: **no avisa ni protege.** Revisarla con multímetro antes de cada carrera y usar la alarma. Después de 20 s de uso ya no arranca y a los 45 s se detiene; al apagar y encender, la cuenta vuelve a cero.

## Falta antes de armar

1. **Dibujar las pistas de la PCB.** La corriente de la turbina (unos 20 A) va por cable grueso, no por la placa.
2. **Dedos en la turbina.** El orificio está abierto por debajo y los dedos alcanzan las aspas al levantar el robot. Quitar la llave roja y esperar a que el rotor pare antes de tocarlo. Una rejilla delgada sería lo más prudente, aunque reste succión.
3. **Batería.** Cambiar el XT30 por XT60 y poner el fusible principal, de 20 A, junto al positivo, y otro de 5 A para driver y regulador. Revisar que nada roce o pique la LiPo. No dejarla cargando sin vigilancia.
4. **La llave parece conector de batería.** Marcarla "NO BATERÍA".
5. **Lentes para todos** los que estén cerca: la turbina puede lanzar polvo y arena.
6. **Programa sin probar en hardware.** Empezar con las ruedas al aire y la turbina apagada. La turbina sale limitada a 30 % (`TURBINA_MAX`); subirla solo después de medir succión, corriente y temperatura.
7. **Placa delgada.** Si la rueda loca queda floja, calzarla 0.4 mm.
8. **Motores.** El Silverback es de 12 V y aquí va a 7.4 V: trabaja descansado, pero su fuerza real a ese voltaje no está medida. Su largo (40 mm) es supuesto.
9. **Resistencia del motor.** El programa supone 7.5 Ω (12 V entre 1.6 A). Medirla con multímetro y corregir `R_MOTOR`; si está mal, la velocidad calculada también.

Esta revisión puede haber pasado cosas por alto.

## Medir antes de fabricar

Turbina, regleta (su contorno sale de una foto y su peso, 6 g, es supuesto), rueda loca, llantas y motores: sus medidas salen de fichas o anuncios en línea, no de la pieza real.
