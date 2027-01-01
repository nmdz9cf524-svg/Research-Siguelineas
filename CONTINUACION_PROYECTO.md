# Continuación del proyecto Siguetetas

Archivo permanente. Se actualiza en cada avance importante para poder seguir en otra sesión sin repetir trabajo.
Última actualización: 1 de enero de 2027, v5 publicada.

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
- **Última versión publicada y validada en simulación: v5.** 206.3 g con cables supuestos; 9.32 s y 10.18 s en día difícil, 500/500 en las dos. Está en el artefacto y en `hardware/modelo_3d_siguetetas_v3/versiones/v5/`.
- **Respaldo: v4**, en `versiones/v4/`. Nada se ha construido.

## Iteración 5, cambios
1. Turbina al eje (antes 33.5 mm adelante): la carga en la bola baja de 20 % a 11 %.
2. Batería 34.6 mm atrás del eje; centro de masa a 15.8 mm (antes 26.9).
3. Medidas de la regleta según el dibujo oficial.
4. Placa con todas las pistas, con ruteador propio (`placa/trazador.py`). Módulos unidos con cables cortos a filas de pads.
5. Franjas de soldadura de los brazos alineadas: estaban 0.35 mm desviadas en la nariz.
6. Diagonal entre los brazos: quita el meneo de lado de 36 Hz.
7. Asiento de la rueda loca más largo: su factor sube de 0.94 a 1.47.
8. Programa propio en `sim/veloz/firmware/robot_siguetetas_v5/`; pasa las pruebas de PC.
9. Abrazadera de motor más gruesa: **descartada**, mismo pico.

## Resultados (calculados o simulados)
| Prueba | v4 | v5 |
|---|---|---|
| Vuelta normal, 500 vueltas | 9.60 s, 500 | 9.32 s, 500 |
| Vuelta en día difícil | 10.67 s, 499 | 10.18 s, 500 |
| Curva de 15, 20 y 40 cm | 1.18, 1.33, 1.72 m/s | 1.26, 1.43, 1.88 m/s |
| De 0 a 2 m/s | 0.58 s | 0.57 s |
| Peor factor de la placa, 20 N | 3.7 | 3.4 |
| Primeras vibraciones | 38, 51, 81 Hz | 36, 37, 69 Hz |
| Inercia de giro | 0.00076 | 0.00085 kg m2 |

## Problemas conocidos
- Dos picos chicos bajo la meta en el cálculo del conjunto: 0.45 en la orilla de la abrazadera derecha (a 1.5 mm da 2.0) y 1.47 en la punta del asiento. Parecen efecto de suponer las piezas pegadas; romper una de prueba.
- Las primeras vibraciones son de las puntas de la regleta, que es comprada.
- La resistencia con 2.2 mm de malla y todos los pesos usa unos 6 GB: correr **un caso a la vez**.

## Pendientes, por prioridad
1. Medir piezas (abajo) y repetir simulación con esos valores.
2. Que alguien con experiencia revise la placa y el cableado antes de pedirla.
3. Bajar la inercia de giro: cada 12 % menos vale cerca de 0.1 s. Ideas: ESC y regulador más cerca del centro; recortar la orilla de atrás de la placa.
4. Agrandar ventanas de la placa donde no pasan pistas, sin bajar del factor de 3.

## Hipótesis abiertas
- Agarre 0.9, inercia del rotor, 8 g de cables y 180 g de empuje.
- Separación real de los sensores: 9.14 mm según el dibujo, 7 mm según el texto de la tienda.

## Medidas que faltan, con la pieza en la mano
Diámetro del labio de la turbina, caja del motor, regleta, bola y grueso de cada módulo. Antes de dar corriente, que alguien con experiencia revise la placa y el cableado.

## Siguiente paso exacto
**Medir.** La búsqueda con estas piezas está agotada: v5 queda a unas 0.2 s de la cota ideal (9.0 s) y ningún cambio de radio, ancho, inercia, nariz o ajustes da más de unas centésimas. Con las medidas: corregir `tab_pitch` en `sensor.part.txt`, `box` en `abrazadera.part.txt` y `lip_d` en `jaula.part.txt`; con la inercia y el par reales, cambiar `J` en `disenos/siguetetas_v5.json` y reajustar.

## Bitácora
- v1 a v4: ver `hardware/modelo_3d_siguetetas_v3/REGISTRO.md`.
- v5, 1 de enero de 2027, publicada en el artefacto: barrido de 15 arreglos en `sim/veloz/ultraligero/resultados/exploracion/v5/`. Ruedas de 18, 22, 24 y 26 mm: ninguna mejora a la de 20 mm.
- Iteración 6, 1 de enero de 2027: largo de nariz con v5. 150, 165, 190 y 200 mm no mejoran a 180 mm (`resultados/exploracion/v6/`). **No cambia el diseño.** Turbina, batería, ruedas y nariz ya están en su mejor punto dentro del ruido de la simulación; mover ESC y regulador valdría unas 3 centésimas.
- Iteración 7, 1 de enero de 2027: **error corregido** en `firmware/core/siguelineas.c`: paro falso por llanta atorada (`ATASCO_CLARO`, `ATASCO_DUDA`; los demás robots siguen igual de fábrica, y conviene revisarlos). Vueltas perdidas en 12 escenarios: de 12 a 3 de 3600. Prueba nueva en `prueba_pc`. Mismo tiempo: 9.32 y 10.18 s, 500/500. Descartado: impulso en rectas, freno anticipado, ajuste robusto, más ventanas.
