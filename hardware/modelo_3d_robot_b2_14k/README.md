# Modelo 3D del robot B2-14K (turbina de 14,000 KV, batería 2S)

![Robot B2-14K](robot_b2_14k.png)

> **Todavía no se arma.** Nada se ha construido ni medido. Alguien con experiencia debe revisar el diseño antes de fabricarlo o usarlo.

Es el [B2](../modelo_3d_robot_b2/) con otra turbina y otra batería. Modelo interactivo: <https://claude.ai/artifact/N995XAfg9VX83x21VvxfKA> (privado hasta que se comparta). **Build it** trae el armado paso a paso. En **Try it**, la escena "Pista complicada" repite una vuelta típica del simulador (20.2 s). Lista de compra: [`lista_robot_b.md`](../lista_robot_b.md#variante-b2-14k).

> **Nunca conectar una batería 3S.** La turbina es de 7.4 V; con 3S giraría a unas 176,000 rpm y podría reventar. El programa no puede detectarlo: no hay sensor de batería.

## Qué cambia contra el B2

| | B2 | B2-14K |
|---|---|---|
| Turbina QF1611 | 7,000 KV, 11.1 V | **14,000 KV, 7.4 V** |
| Empuje según su ficha | 220 g | 215 g |
| Corriente según su ficha | 11.2 A | **19.3 A** |
| Batería | 3S 400 mAh, 30 g | **2S 400 mAh, 21 g** |
| Voltaje máximo a la turbina | 11.1 V | **7.0 V**, limitado por programa |
| Voltaje máximo a los motores | 7.4 V | 6.8 V |
| Peso con alarma / sin ella | 230 / 221 g | **207 / 198 g** |
| Succión que se supuso | 500 g | unos 200 g |
| Pista más complicada, en simulación | 1723 de 2000, 17.1 s (con patín) | 1769 de 2000 (88 %), 20.9 s (con rueda loca y 13 g más) |
| Programa | `robot_b2` | **`robot_b2_14k`** |

La placa y las demás piezas impresas son las mismas, menos la tapa de la batería, que es más baja, y la cuna, que lleva el módulo de inicio.

## Arranque por infrarrojo

**Este robot no lleva llave de corte.** En su lugar tiene un [módulo de inicio JSumo MicroStart](../modulo_inicio.md) de 2 g. El robot quedó 13 g más ligero y centrado de lado a lado.

> **El infrarrojo no corta la corriente.** Con la batería conectada, la turbina puede arrancar. Antes de tocar el robot: detener, esperar a que pare el rotor y **desconectar el XT30**. Dejar unos 4 cm de cable libre y una pestaña de cinta roja en cada mitad para poder jalarlo.

Para cada carrera:

1. Botón del robot. La primera vez calibra 4 s; después solo prepara el módulo.
2. En el control: **1** desbloquear, **2** iniciar.
3. **3** detener. También se detiene con el botón, por Bluetooth o si se suelta el cable del módulo.

El Bluetooth sigue siendo obligatorio, como segundo paro: el infrarrojo necesita que el control "vea" al robot. Si el reglamento lo prohíbe, `PARO_REMOTO` en `blackpill.ino` lo quita, pero entonces el control sería el único paro a distancia.

## Medidas

| | |
|---|---|
| Motores | Pololu 10:1 HP de 6 V, 9.5 g cada uno |
| Peso estimado | **207 g** con alarma, **198 g** sin ella para competir. La simulación suma 8 g supuestos de cables y soldadura |
| Ancho | 159 mm |
| Largo | 214 mm con la regleta a 152 mm del eje; unos 185 mm con la regleta a 125 mm |
| Placa | FR4 de **0.8 mm**, 100 × 92.3 mm |
| Turbina | Centrada, 38 mm delante del eje |
| Giroscopio | 86 mm delante del eje y 14 mm a la derecha |

**Regleta ajustable.** Al moverla hay que cambiar `BRAZO` en `sim/veloz/sim/robots.py` y exportar de nuevo. Si el reglamento pide 20 × 20 cm, usar 125 mm.

## Corrección de la turbina (30 de diciembre de 2026)

La ficha de la QF1611 dice **50 mm de largo total**. El modelo anterior la suponía de unos 28 mm: la punta que gira habría pegado con la rejilla y el motor no cabía en la jaula. **No imprimir la jaula de versiones anteriores.**

- **Aro de entrada (nuevo):** levanta la turbina 7 mm. Quedan 2 mm entre la punta y la rejilla.
- **Jaula:** ahora mide 57 mm de alto y cubre todo el motor. Arriba tiene ventanas para que salga el aire.
- **Medir antes de imprimir:** cuánto sale la punta (se supone 5 mm) y cuánto sale el motor (se supone 23 mm). La ficha no los da.

## Pruebas en computadora

El margen pedido es 2. Son cálculos: la impresión real puede aguantar mucho menos.

| Prueba | Margen |
|---|---|
| Dedo que empuja la rejilla con 30 N | 2.39 |
| Golpe en la nariz, 20 N hacia atrás y 20 N hacia arriba | 2.77 |
| Golpe en el módulo de inicio, 20 N de lado y 20 N hacia arriba | 2.73 |
| Golpe en la jaula, 20 N de lado y 20 N desde arriba | 2.63 |
| Choques entre piezas, regleta a 152 y 125 mm | Ninguno |

En el golpe de lado la charola se doblaba (margen 1.2). Se reforzó donde no estorba, y ahora ningún margen baja de 2.

## No intercambiar programas

> `robot_b2` y `robot_b1` son para batería 3S: con ellos esta turbina recibiría casi todo el voltaje de la 2S llena. Marcar este robot, su Black Pill y su batería como **B2-14K**.

## Archivos

- `robot_b2_14k.step`: robot completo.
- `placa.dxf`: contorno, barrenos y ventanas. **Faltan las pistas de cobre.** Que la corte el fabricante de PCB, nunca con láser.
- `stl/`: 11 piezas, con la base de banco. La **rejilla va en PETG macizo**; las demás en ABS con ventilación, o PETG. La cuna va maciza y sus huecos cerrados deben quedar vacíos. La cuna y la rejilla necesitan soportes.
- Programa: [`firmware/robot_b2_14k/parametros.h`](../../sim/veloz/firmware/robot_b2_14k/parametros.h).

Las conexiones están en Build it y en el [robot A](../modelo_3d_veloz/README.md#conexiones).

## Base de banco

![Robot en la base](robot_b2_14k_en_base_banco.png)

Fijar la base a la mesa y el robot a la base (2 tornillos M3 × 12) antes de encender la turbina. Lentes, protección para los oídos y nadie a la altura del rotor.

## Falta antes de encender

1. **Medir las piezas compradas** antes de imprimir y pedir la placa. El segundo motor entra con 0.7 mm de sobra.
2. **Rejilla.** Deja libre 61 % del orificio (antes 77 %). Falta medir cuánta succión queda.
3. **Jaula.** No está demostrado que detenga un aspa rota.
4. **Batería.** La ficha marca 19.3 A a 7.4 V, y permite 20 A solo por 10 segundos. Por eso el programa la deja en 7.0 V como máximo. **Medir corriente y temperatura antes de pasar de 30 %.** El programa se detiene a los 45 s de uso y después de 20 s ya no arranca otra vuelta. **Apagar y prender borra esa cuenta:** cargar la batería cada vez. No hay sensor de batería.
5. **Fusible de 20 A.** Con la turbina a tope y los motores puede fundirse. No poner uno mayor: bajar la turbina.
6. **Atasco.** El programa se detiene si una llanta se atora 0.8 s. Funcionó en la computadora; falta probarlo en el robot. No detecta un atasco de la turbina.
7. **Alarma.** Si se quita para correr, cubrir con Kapton el conector del balanceador y pegarlo lejos de las llantas.
8. **Paros a distancia.** Probar el infrarrojo y el Bluetooth con las llantas al aire, desde varios lados y con la luz del lugar.
9. **Programa sin probar en hardware.** La turbina sale limitada a 30 % hasta medir su corriente.
10. **LiPo.** Cargarla en modo **2S** a 0.4 A, en su bolsa y con alguien vigilando. Medir su alto antes de imprimir la tapa: se supone 14 mm. Desechar cualquiera golpeada o inflada.
11. **Eje del motor.** La llanta de 42 mm cuelga de una caja de engranes chica. Evitar golpes de lado y fijar bien el rin.

- **Rueda loca.** Medirla antes de imprimir: el modelo supone 10 mm de alto y 18 mm entre tornillos. Lleva 2 tornillos M2 × 6 y sus tuercas. Limpiar la bola antes de cada carrera.

Esta revisión puede haber pasado cosas por alto.
