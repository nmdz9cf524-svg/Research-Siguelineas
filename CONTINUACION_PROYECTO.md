# Continuación del proyecto Siguetetas

Archivo permanente. Se actualiza en cada avance importante para poder seguir en otra sesión sin repetir trabajo.
Última actualización: 1 de enero de 2027, iteración 5 en curso.

## Objetivo
Seguidor de línea de carreras con el chasis hecho en la propia placa de circuito, el menor peso posible y la mayor velocidad real en pista, sin perder rigidez, estabilidad ni confiabilidad.

## Lo que no se negocia
- Todos los componentes originales se quedan: motores, ESC, sensores, microcontrolador, batería y turbina.
- El chasis es la placa a la medida. No hay chasis aparte.
- Las ruedas las fabrica el usuario.
- No sacrificar agarre por peso. No inventar medidas: lo que falta se marca como pendiente.
- Nunca sobrescribir una versión válida: cada una queda en `hardware/modelo_3d_siguetetas_v3/versiones/`.

## Componentes y de dónde sale cada dato
| Pieza | Dato | Origen |
|---|---|---|
| 2 motores JSumo ProFast 12 V | 5900 rpm, 12:1, 28 g, 48.7 mm de largo, 15 x 15 mm, eje 3 x 8.26 mm, 150 mA en vacío, 1200 mA detenido | Hoja de JSumo |
| Inercia del rotor | 5.1e-6 kg m2 por rueda, ya reflejada | **Supuesta**: JSumo no la publica. Se probó de 2.5e-6 a 7e-6 |
| Regleta JSumo XLINE 16 V2 | 139.3 x 37.1 x 5.9 mm, 7.2 g (la tienda dice 8 g), 5 V y 240 mA, tornillos M2 | Dibujo oficial de JSumo, 2026 |
| Pines de la regleta, vistos desde arriba | OUT2, S3, S2, S1, S0, OUT1, +, - | Dibujo oficial de JSumo |
| Separación entre sensores | 9.14 mm a lo ancho | Medida sobre el dibujo oficial a escala. El texto de la tienda dice 7 mm: **medir la pieza** |
| LiPo Nano-Tech 2S 400 mAh 65C | 21 g | Tienda |
| ESC 35 A | 7.9 g | Tienda |
| DRV8874 (2, tarjeta de Pololu) | 2.1 A continuos; PMODE a tierra = modo PH/EN | Pololu, leído en buscador |
| Turbina | 21.8 g, 180 g de empuje a 8.4 V | Tienda |

## Estado
- **Última versión publicada y validada en simulación: v4.** 203.0 g con cables supuestos, 9.60 s y 500/500 en normal, 10.67 s y 499/500 en día difícil.
- **En curso: v5, turbina sobre el eje de las ruedas y batería atrás.** 206.0 g, 9.30 s y 500/500 en normal, 10.16 s y 499/500 en día difícil. Supera a v4 por 0.30 y 0.51 s. Falta cerrar resistencia, pasos de armado y publicar.

## Iteración 5, cambios
1. Turbina al eje (antes 33.5 mm adelante): su succión cae en las llantas y no en la bola. La carga en la bola baja de 20 % a 11 %.
2. Batería de 34.6 mm atrás del eje; centro de masa a 15.6 mm (antes 26.8).
3. Medidas de la regleta corregidas con el dibujo oficial; conector a 17.05 mm y tornillos a 8.2 mm de la línea de sensores.
4. Placa con **todas las pistas**: cada módulo se une con cables cortos a una fila de pads, así que no hace falta conocer la posición de sus barrenos. 0 redes sin conectar y 0 errores de separación en KiCad. Ruteador propio en `placa/trazador.py`.
5. Franjas de soldadura de los brazos alineadas con sus ranuras: estaban 0.35 mm desviadas en la nariz.
6. Abrazadera de motor más gruesa: **descartada**. El pico de esfuerzo es del borde de la unión que impone el modelo; a 1.5 mm de ahí el margen es 2.0, igual que en v4.

## Resultados de v5 (calculados o simulados; nada construido)
| Prueba | v4 | v5 |
|---|---|---|
| Vuelta normal, 500 vueltas | 9.60 s, 500 | 9.30 s, 500 |
| Vuelta en día difícil | 10.67 s, 499 | 10.16 s, 499 |
| Curva de 15, 20 y 40 cm | 1.18, 1.33, 1.72 m/s | 1.26, 1.43, 1.88 m/s |
| De 0 a 2 m/s | 0.581 s | 0.569 s |
| Golpe en una rueda, margen de la placa | 3.94 | 4.07 |
| Primeras vibraciones | 38, 51, 81 Hz | 36, 37, 69 Hz |

## Pendientes, por prioridad
1. Subir la vibración lateral de la nariz de v5: se prueban una diagonal y una barra entre los brazos.
2. Repetir golpes de bola, nariz, atrás y carga con la geometría final.
3. Pasos de armado, pruebas de piezas y publicación de v5 en el artefacto.
4. STEP, STL, 3MF, Gerber con pistas y firmware de v5.
5. Bajar la inercia de giro: cada 12 % menos vale cerca de 0.1 s.

## Hipótesis abiertas
- Agarre 0.9, inercia del rotor, 8 g de cables y 180 g de empuje.
- Separación real de los sensores: 9.14 mm según el dibujo, 7 mm según el texto de la tienda.

## Medidas que faltan, con la pieza en la mano
Diámetro del labio de la turbina, caja del motor, regleta, bola y grueso de cada módulo. Antes de dar corriente, que alguien con experiencia revise la placa y el cableado.

## Siguiente paso exacto
Terminar los seis casos de `analisis/resistencia.py` sobre `salida/siguetetas_v3.step` (ya es la geometría de v5), grabar la prueba de golpes del artefacto, publicar v5 y cerrar `versiones/v5/`.

## Bitácora
- v1 a v4: ver `hardware/modelo_3d_siguetetas_v3/REGISTRO.md`.
- v5, 1 de enero de 2027: barrido de 15 arreglos en `sim/veloz/ultraligero/resultados/exploracion/v5/`. Ruedas de 18, 22, 24 y 26 mm: ninguna mejora a la de 20 mm.
