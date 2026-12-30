# Modelo 3D del robot B2-E (motores 1020 con engranes 6.6:1)

![Robot B2-E](robot_b2_e.png)

> **Todavía no se arma.** Nada se ha construido ni medido. Alguien con experiencia debe revisar el diseño antes de fabricarlo o usarlo.

Es el [B2-14K](../modelo_3d_robot_b2_14k/) con otros motores: dos [1020 sin núcleo de 53,000 rpm](../motor_1020.md) a 7.4 V, dos pares de engranes por lado y llantas que giran libres sobre un eje fijo. Misma turbina de 14,000 KV y misma batería 2S.

Modelo interactivo: <https://claude.ai/artifact/3V9FB7cUZAMP14p5R79vG1> (privado hasta que se comparta). **Build it** trae el armado paso a paso. En **Try it**, la escena "Pista complicada" repite una vuelta típica del simulador.

> **Nunca conectar una batería 3S.** La turbina es de 7.4 V y los motores también.

## Resultado en simulación

| 2000 vueltas en la pista más complicada | B2-14K | B2-E |
|---|---|---|
| Termina | 1769 (88 %) | 1769 (88 %) |
| Tiempo promedio | **20.9 s** | 21.5 s |

**No es mejor: termina igual y tarda 0.7 s más.** Acelera más en rectas, pero la pista se decide en las curvas, donde manda el agarre, y pesa 16 g más. [Resultados completos](../../sim/veloz/README.md).

El torque del motor es estimado. La simulación usa el valor típico, no el peor caso.

## El mecanismo

| Etapa | Engranes | Módulo | Distancia entre centros |
|---|---|---|---|
| 1 | piñón del motor de **10** a **33** dientes | 0.3 | 6.45 mm |
| 2 | **16** a **32** dientes | 0.5 | 12.00 mm |
| Total | 3.3 × 2 = **6.6:1 exacto** | | |

**Por qué dos etapas.** Con una sola, el engrane de la llanta tendría 66 dientes y mediría 20.4 mm: más que la llanta de 20 mm. Rasparía la pista. Con dos etapas el engrane mide 17 mm y queda a 1.5 mm del piso.

- **Eje fijo:** una varilla de acero de 3 mm y 159 mm de largo cruza todo el robot. No gira. Las puntas llevan rosca M3 y tuerca con freno.
- **Llanta libre:** cada rin gira sobre dos baleros MR63ZZ (3 × 6 × 2.5 mm), separados 39 mm. Entre ellos va un separador para que al apretar no se aplasten.
- **Engrane doble (33 y 16):** gira sobre dos baleros MR52ZZ (2 × 5 × 2.5 mm) en un perno M2 fijo.
- **Placas de engranes:** aluminio de 3 mm, una por lado. Fijan las dos distancias entre centros. **Maquinarlas, no imprimirlas:** ±0.03 mm entre los tres centros.
- **Motores:** entran por los lados en la cuna. Uno es CW (modelo C) y el otro CCW (modelo D), porque uno gira al revés del otro.

| | |
|---|---|
| Velocidad de la llanta sin carga | unos 8 m/s |
| Torque en cada llanta con el límite de 2.4 A | unos 178 g·cm (17 mN·m) |
| Torque con el que la llanta patina | unos 160 g·cm |

## Qué cambió contra el B2-14K

| | B2-14K | B2-E |
|---|---|---|
| Motores | Pololu 10:1 de 6 V, 9.5 g | **1020 de 7.4 V, 8.5 g con piñón** |
| Reducción | dentro de la caja del motor | **dos pares de engranes a la vista, 6.6:1** |
| Rueda | fija al eje del motor | **libre sobre eje fijo, con dos baleros** |
| Rin | el de la rueda JSumo | **nuevo, torneado**; se aprovecha el silicón |
| Cuna | para motores con caja | **rediseñada**; ya no lleva tapas de motor |
| Alarma | sobre los motores | sobre la tapa de la batería |
| Peso con alarma / sin ella | 207 / 198 g | **223 / 214 g** |
| Corriente por motor | la limita el motor | **2.4 A, la limita el programa** |
| PWM | 20 kHz | **80 kHz** |
| Programa | `robot_b2_14k` | **`robot_b2_e`** |

La placa, la turbina, la jaula, la rejilla y el portasensor son los mismos. El faldón tiene las esquinas traseras más recortadas.

## Arranque por infrarrojo

**Este robot no lleva llave de corte.** En su lugar tiene un [módulo de inicio JSumo MicroStart](../modulo_inicio.md) de 2 g.

> **El infrarrojo no corta la corriente.** Con la batería conectada, la turbina puede arrancar. Antes de tocar el robot: detener, esperar a que pare el rotor y **desconectar el XT30**. Dejar unos 4 cm de cable libre y una pestaña de cinta roja en cada mitad para poder jalarlo.

Para cada carrera:

1. Botón del robot. La primera vez calibra 4 s; después solo prepara el módulo.
2. En el control: **1** desbloquear, **2** iniciar.
3. **3** detener. También se detiene con el botón, por Bluetooth o si se suelta el cable del módulo.

El Bluetooth sigue siendo obligatorio, como segundo paro: el infrarrojo necesita que el control "vea" al robot. Si el reglamento lo prohíbe, `PARO_REMOTO` en `blackpill.ino` lo quita, pero entonces el control sería el único paro a distancia.

## Medidas

| | |
|---|---|
| Peso estimado | **223 g** con alarma, **214 g** sin ella. La simulación suma 8 g supuestos de cables y soldadura |
| Ancho | 159 mm |
| Largo | 214 mm con la regleta a 152 mm del eje; unos 185 mm con la regleta a 125 mm |
| Llantas | 20 mm de diámetro, 40 mm de silicón |

De los 16 g de más, casi 9 son del eje de acero.

## Pruebas en computadora

Son cálculos: las piezas reales pueden aguantar mucho menos.

| Prueba | Margen | Se pedía |
|---|---|---|
| Golpe de 30 N en una rueda (se dobla el eje) | 2.1 | 1.5 |
| Golpe en el módulo de inicio, 20 N de lado y 20 N hacia arriba | 2.5 | 2 |
| Dedo que empuja la rejilla con 30 N (pieza sin cambios) | 2.4 | 2 |
| Golpe en la nariz (pieza sin cambios) | 2.8 | 2 |
| Golpe en la jaula (pieza sin cambios) | 2.6 | 2 |
| Choques entre piezas, con la regleta a 152 y 125 mm y con los engranes girando | Ninguno | |

La primera versión de la cuna no pasó el golpe en el módulo (0.24). Se reforzó y pesa 4 g más. El eje solo pasa con acero **4140 pretemplado** o mejor: uno de acero común se dobla.

No se calculó cuánto aguantan los dientes ni cuánto se desgastan.

## Archivos

- `robot_b2_e.step`: robot completo.
- `placa.dxf`: contorno, barrenos y ventanas, igual que en el B2-14K. **Faltan las pistas de cobre.**
- `stl/`: piezas impresas y base de banco. `placa_der` y `placa_izq` son para revisar o cotizar: van en aluminio. `intermedio_der` y `engrane_der` son los engranes; el engrane de la izquierda es el mismo.
- Programa: [`firmware/robot_b2_e/parametros.h`](../../sim/veloz/firmware/robot_b2_e/parametros.h).

![Robot en la base](robot_b2_e_en_base_banco.png)

## Falta antes de encender

1. **Medir el motor.** El vendedor no publica torque ni resistencia. [Cómo medirlo](../motor_1020.md#cómo-medirlo-en-10-minutos).
2. **Medir el piñón.** Se supone módulo 0.3 por la foto (3.5 mm de diámetro y 10 dientes). Si es otro, cambian las distancias.
3. **Probar los engranes en banco** antes de hacer todo el robot: una placa, un motor y una rueda.
4. **Calor.** A 2.4 A cada motor suelta de 3 a 4 W en un cuerpo de 8 g. Medir la temperatura después de cada vuelta. No hay sensor de temperatura.
5. **Driver.** El DRV8874 da 2.1 A continuos. El límite de 2.4 A es solo para acelerones.
6. **PWM de 80 kHz.** Está dentro de lo que recomienda el driver (hasta 100 kHz), pero no se ha probado. Con 20 kHz la corriente de estos motores brinca más.
7. **Polvo.** Los engranes van descubiertos y pegados al piso. Limpiarlos cada pocas carreras.
8. **Turbina, batería, fusible, jaula y paros:** los mismos pendientes del [B2-14K](../modelo_3d_robot_b2_14k/README.md#falta-antes-de-encender). La corriente de motores se suma a la de la turbina en el fusible de 20 A.

## Riesgos que siguen abiertos

1. **El robot no mide la batería.** Con una 3S por error, la turbina podría girar al doble y reventar. Si se corre sin alarma, la batería puede bajar de más y dañarse. Medirla con multímetro antes de cada conexión: entre 7.0 y 8.4 V.
2. **Engranes descubiertos a 1 cm del conector XT30.** Pueden atrapar dedos, la cinta para jalar o el cable, que en ese tramo no tiene fusible. Propuesta: una cubierta impresa por lado y amarrar el cable.
3. **La batería es la parte de atrás.** Un choque en reversa le pega casi directo; la tapa mide 0.6 mm. Propuesta: una costilla detrás de la batería, unos 2 g. Falta calcular ese golpe. No volver a usar una batería golpeada, abollada o inflada.

Los engranes van descubiertos: no acercar dedos, pelo ni cables. Desconectar el XT30 antes de tocar el robot.

Esta revisión puede haber pasado cosas por alto.
