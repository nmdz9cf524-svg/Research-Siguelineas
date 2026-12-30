# Modelo 3D del robot B2 (500 g de succión, motores Pololu)

![Robot B2](robot_b2.png)

> **Todavía no se arma.** Nada se ha construido ni medido. Alguien con experiencia debe revisar el diseño antes de fabricarlo o usarlo.

Modelo interactivo: <https://claude.ai/artifact/Bg8CF1duhUKTN1rgzuBwtD> (privado hasta que se comparta). **Build it** trae las instrucciones de armado paso a paso. En **Try it**, la escena "Pista complicada" repite una vuelta típica del simulador (22.2 m en 16.5 s; se grabó con patín en vez de rueda loca). Lista de compra: [`lista_robot_b.md`](../lista_robot_b.md). Los otros: [`B1`](../modelo_3d_robot_b1/) y [`B2-14K`](../modelo_3d_robot_b2_14k/), igual que este pero con turbina de 14,000 KV.

## Medidas

| | |
|---|---|
| Motores | Pololu 10:1 HP de 6 V, 9.5 g cada uno |
| Peso estimado | **230 g** con alarma, **221 g** sin ella para competir. La simulación suma 8 g supuestos de cables y soldadura |
| Ancho | 159 mm |
| Largo | 213 mm con la regleta a 152 mm del eje; unos 185 mm con la regleta a 125 mm |
| Placa | FR4 de **0.8 mm**, 100 × 92.3 mm |
| Turbina | Centrada, 38 mm delante del eje |
| Giroscopio | 86 mm delante del eje y 14 mm a la derecha |

**Regleta ajustable.** Al moverla hay que cambiar `BRAZO` en `sim/veloz/sim/robots.py` y exportar de nuevo. Si el reglamento pide 20 × 20 cm, usar 125 mm.

## Qué cambió para bajar de peso (antes 283 g)

| Pieza | Antes | Ahora |
|---|---|---|
| Motores, cada uno | 29 g | 9.5 g |
| Placa | 15 g, de 1.0 mm | 10.5 g, de 0.8 mm con ventanas |
| Rueda loca | 5 g | 5 g (la misma; por decisión del equipo no se usa patín) |
| Portasensor y guías | 10.9 g | 6.0 g |
| Tapas de motores y batería, capucha | 12.3 g | 5.8 g |
| Black Pill | 9 g, con tiras | 6 g, soldada directo |
| Botón | 2 g | 0.4 g, de 6 × 6 mm |
| Tornillos | unos 10 g | unos 6 g |
| Cuna de motores y batería | 15 g | **18.5 g:** la anterior no aguantaba el jalón de la llave |
| Rejilla | 1 g | **2.2 g:** la anterior se habría roto al apretarla con fuerza |

No se tocaron los fusibles, la llave ni el Bluetooth.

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
| Jalar la llave con 60 N | 2.42 |
| Golpe en la jaula, 20 N de lado y 20 N desde arriba | 2.63 |
| Choques entre piezas, regleta a 152 y 125 mm | Ninguno |

**Con una impresión mal pegada entre capas, la cuna se rompería al jalar la llave.** Por eso Build it pide jalarla a 60 N sin batería antes de usarla.

## Qué cambia entre B1 y B2

Cambian los motores, la cuna, las dos tapas de motores y el programa. Lo demás es igual, también la placa.

> **Nunca intercambiar los programas.** Los motores del B2 son de 6 V y la batería da hasta 12.6 V. Solo `robot_b2` los limita a 7.4 V; con `robot_b1` se queman. Marcar cada robot y cada Black Pill.

## Archivos

- `robot_b2.step`: robot completo.
- `placa.dxf`: contorno, barrenos y ventanas. **Faltan las pistas de cobre.** Que la corte el fabricante de PCB, nunca con láser.
- `stl/`: 12 piezas, con la base de banco. La **rejilla va en PETG macizo**; las demás en ABS con ventilación, o PETG. La cuna va maciza y sus huecos cerrados deben quedar vacíos. La cuna y la rejilla necesitan soportes.
- Programa: [`firmware/robot_b2/parametros.h`](../../sim/veloz/firmware/robot_b2/parametros.h).

Las conexiones están en Build it y en el [robot A](../modelo_3d_veloz/README.md#conexiones).

## Base de banco

![Robot en la base](robot_b2_en_base_banco.png)

Fijar la base a la mesa y el robot a la base (2 tornillos M3 × 12) antes de encender la turbina. Lentes, protección para los oídos y nadie a la altura del rotor.

## Falta antes de encender

1. **Medir las piezas compradas** antes de imprimir y pedir la placa. El segundo motor entra con 0.7 mm de sobra.
2. **Rejilla.** Deja libre 61 % del orificio (antes 77 %). Falta medir cuánta succión queda.
3. **Jaula.** No está demostrado que detenga un aspa rota.
4. **Batería.** La ficha de la turbina marca 11.2 A a 11.1 V y la batería es de 400 mAh. El programa se detiene a los 45 s de uso y después de 20 s ya no arranca otra vuelta. **Apagar y prender borra esa cuenta:** cargar la batería cada vez. No hay sensor de batería.
5. **Fusible de 20 A.** Medir la corriente con turbina y motores juntos. Si se funde, bajar la turbina; no poner uno mayor.
6. **Atasco.** El programa se detiene si una llanta se atora 0.8 s. Funcionó en la computadora; falta probarlo en el robot. No detecta un atasco de la turbina.
7. **Alarma.** Si se quita para correr, cubrir con Kapton el conector del balanceador y pegarlo lejos de las llantas.
8. **Paro a distancia.** Probarlo con las llantas al aire.
9. **Programa sin probar en hardware.** La turbina sale limitada a 30 % hasta medir su corriente.
10. **LiPo.** Cargarla en 3S a 0.4 A, en su bolsa y con alguien vigilando. Desechar cualquiera golpeada o inflada.
11. **Eje del motor.** La llanta de 42 mm cuelga de una caja de engranes chica. Evitar golpes de lado y fijar bien el rin.

- **Rueda loca.** Medirla antes de imprimir: el modelo supone 10 mm de alto y 18 mm entre tornillos. Lleva 2 tornillos M2 × 6 y sus tuercas. Limpiar la bola antes de cada carrera.

Esta revisión puede haber pasado cosas por alto.
