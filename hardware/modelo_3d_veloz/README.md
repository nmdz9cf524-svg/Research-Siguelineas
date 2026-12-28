# Modelo 3D del robot A (220 g de succión)

![Robot](robot_veloz.png)

> **Todavía no se arma.** Nada se ha construido ni medido. Alguien con experiencia debe revisar el diseño antes de fabricarlo o usarlo.

Modelo interactivo (privado): <https://claude.ai/artifact/SuxBkTbkjFGxoYL6F4GiuJ>. Lista de compra: [`lista_robot_veloz.md`](../lista_robot_veloz.md).

## Qué trae

| Pedido | En el modelo |
|---|---|
| Una regleta de 16 sensores | TRACE PRO, curva, a 152 mm del eje y a 3 mm del piso |
| Lo más ligero posible | De 229 a 193 g con cables: placa de 0.8 mm, batería de 300 mAh, tornillos M3 de aluminio, cuna y tapa más delgadas y en ABS. La jaula de la turbina no se adelgazó |
| PCB como chasis | FR4 de 0.8 mm; encima van Black Pill, driver, giroscopio y regulador |
| Llantas más largas, diámetro igual o menor | JSumo JS2042: 40 mm de largo y 20 mm de diámetro |
| Turbina de 14,000 rpm por volt a 7.4 V | QX-Motor QF1611 de 30 mm |
| 220 g de succión | 2.16 N en la simulación. **Falta medirlo** |
| Orificio vacío | Ø33 mm, sin rejilla |
| Faldón de cinta americana | Cuadro pegado a la base, con 20 mm flexibles por lado. Las esquinas traseras van recortadas para no rozar las llantas |

Mide unos 160 mm de ancho y 230 mm de largo con la llave puesta. El modelo estima 186 g sin cables; pesar el robot real. Con la succión, la placa se dobla unos 0.8 mm según un cálculo sencillo.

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
| PB6 / PB7 | PWM motor derecho / izquierdo |
| PB12, PB13 / PB14, PB15 | Dirección derecho / izquierdo |
| PA8 | STBY del driver |
| PB0 | Señal del ESC de la turbina |
| PB3 / PB4 / PB5 / PA15 | SCK (SCL) / MISO (SDO) / MOSI (SDA) / CS del BMI270 |
| PB10 | Botón |
| PA9 / PA10 | TX / RX hacia el Bluetooth |

**Regleta TRACE PRO.** Va a 5 V y se maneja con 6 pines: cuatro eligen el sensor, uno la enciende y uno lee. S0 a S3 y ON llevan una resistencia de 2.2 k a 5 V cada uno, porque la tienda no dice si acepta señales de 3.3 V. **COM nunca va directo:** ese pin no aguanta 5 V. Antes de correr hay que comprobar tres cosas que la tienda no publica: si el canal 0 es el de la izquierda (`VOLTEADA`), si la lectura sube en negro (`NEGRO_ALTO`) y si se enciende con ON en alto. La letra `s` de [`prueba.ino`](../../sim/veloz/firmware/prueba/prueba.ino) muestra las 16 lecturas.

**BMI270 de UNIT.** VCC a **5 V**, no a 3.3: el módulo trae un regulador y su hoja de datos pide de 3.6 a 6 V, aunque su README diga 3.3. Las señales sí son de 3.3 V. Dejar abierto el puente SB1 para usar SPI. Más en [`esquematicos/`](../esquematicos/).

**Sin medir la batería.** Revisarla con multímetro antes de cada carrera. El programa solo cuenta el tiempo: después de 40 s de uso ya no arranca y a los 65 s se detiene. Al apagar y encender, la cuenta vuelve a cero.

## Falta antes de armar

1. **Dibujar las pistas de la PCB.** La corriente de la turbina (unos 20 A) va por cable grueso, no por la placa.
2. **Dedos en la turbina.** El orificio está abierto por debajo y los dedos alcanzan las aspas al levantar el robot. Quitar la llave roja y esperar a que el rotor pare antes de tocarlo. Una rejilla delgada sería lo más prudente, aunque reste succión.
3. **Batería.** Cambiar el XT30 por XT60 y poner el fusible principal, de 20 A, junto al positivo, y otro de 5 A para driver y regulador. Revisar que nada roce o pique la LiPo. No dejarla cargando sin vigilancia.
4. **La llave parece conector de batería.** Marcarla "NO BATERÍA".
5. **Lentes para todos** los que estén cerca: la turbina puede lanzar polvo y arena.
6. **Programa sin probar en hardware.** Empezar con las ruedas al aire y la turbina apagada. La turbina sale limitada a 30 % (`TURBINA_MAX`); subirla solo después de medir succión, corriente y temperatura.
7. **Placa delgada.** Si la rueda loca queda floja, calzarla 0.4 mm.
8. **Motores.** Son de 6 V y la simulación los usa a 7.2 V: se gastan más rápido. El TB6612 da 1 A continuo y la simulación pide 0.77 A en promedio (RMS): vigilar su temperatura.

Esta revisión puede haber pasado cosas por alto.

## Medir antes de fabricar

Turbina, regleta (su contorno sale de una foto y su peso, 6 g, es supuesto), rueda loca, llantas y motores: sus medidas salen de fichas o anuncios en línea, no de la pieza real.
