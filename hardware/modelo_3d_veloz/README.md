# Modelo 3D del robot A (220 g de succión)

![Robot](robot_veloz.png)

> **Todavía no se arma.** Nada se ha construido ni medido. Alguien con experiencia debe revisar el diseño antes de fabricarlo o usarlo.

Modelo interactivo (privado): <https://claude.ai/artifact/SuxBkTbkjFGxoYL6F4GiuJ>. Lista de compra: [`lista_robot_veloz.md`](../lista_robot_veloz.md).

## Qué trae

| Pedido | En el modelo |
|---|---|
| Una fila de 8 sensores | QTR-8A debajo de la punta |
| Lo más ligero posible | De 229 a 190 g con cables: placa de 0.8 mm, batería de 300 mAh, tornillos M3 de aluminio, cuna y tapa más delgadas y en ABS. La jaula de la turbina no se adelgazó |
| PCB como chasis | FR4 de 0.8 mm; encima van Black Pill, driver, giroscopio y regulador |
| Llantas más largas, diámetro igual o menor | JSumo JS2042: 40 mm de largo y 20 mm de diámetro |
| Turbina de 14,000 rpm por volt a 7.4 V | QX-Motor QF1611 de 30 mm |
| 220 g de succión | 2.16 N en la simulación. **Falta medirlo** |
| Orificio vacío | Ø33 mm, sin rejilla |
| Faldón de cinta americana | Cuadro pegado a la base, con 20 mm flexibles por lado. Las esquinas traseras van recortadas para no rozar las llantas |

Mide unos 160 mm de ancho y 230 mm de largo con la llave puesta. El modelo estima 185 g sin cables; pesar el robot real. Con la succión, la placa se dobla unos 0.8 mm según un cálculo sencillo.

## Archivos

- `robot_veloz.step`: robot completo.
- `placa.dxf`: contorno y barrenos de la PCB, en mm. No incluye las pistas. **Que la corte el fabricante de PCB, nunca con láser:** el FR4 suelta humo tóxico y puede arder.
- `stl/`: cuna, tapa de motores, jaula y `base_banco` (soporte con rejilla para probar la turbina), en ABS con ventilación al imprimir, o PETG con unos 5 g más. La jaula va maciza. La base de banco no está revisada junto con el robot: probar que asiente antes de encender nada.

## Conexiones

Son las del programa [`blackpill.ino`](../../sim/veloz/firmware/blackpill/blackpill.ino).

| Black Pill | Va a |
|---|---|
| PA0 a PA7 | Sensores 1 a 8, de izquierda a derecha |
| PB6 / PB7 | PWM motor derecho / izquierdo |
| PB12, PB13 / PB14, PB15 | Dirección derecho / izquierdo |
| PA8 | STBY del driver |
| PB0 | Señal del ESC de la turbina |
| PB1 | Batería, con divisor de 20 k y 10 k |
| PB8 / PB9 | SCL / SDA del MPU-6050 |
| PB10 | Botón |
| PA9 / PA10 | TX / RX hacia el Bluetooth |

**Alimentar el QTR-8A a 3.3 V.** A 5 V sus salidas pueden dañar las entradas de la tarjeta. La versión de Pololu lleva un puente "3.3V BYPASS" que hay que soldar para usarla así.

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

Turbina, barra de sensores (barrenos), rueda loca, llantas y motores: sus medidas salen de fichas o anuncios en línea, no de la pieza real.
