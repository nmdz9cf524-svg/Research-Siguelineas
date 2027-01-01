# Modelo 3D del Siguetetas

> Este es el **diseño original**, guardado como respaldo. El vigente es [Siguetetas V3](../modelo_3d_siguetetas_v3/): mismos componentes, con la PCB como chasis.

![Siguetetas](siguetetas.png)

> **Todavía no se arma.** Nada se ha construido ni medido. Alguien con experiencia debe revisar el diseño antes de fabricarlo o usarlo.

Robot para **pista común de velocista**: línea negra continua, curvas de 15 a 40 cm y de 0 a 2 cruces. No lee figuras, tramos punteados ni colores al revés: si se acaba la línea, se detiene.

Usa las piezas elegidas por el equipo. Modelo interactivo: <https://claude.ai/artifact/WeGbFoNqgJZXwN4h7FjcmM> (privado hasta que se comparta). **Build it** trae el armado paso a paso y **Try it** repite una vuelta del simulador en la pista acotada del equipo (9.4 s). Lista de compra: [`lista_siguetetas.md`](../lista_siguetetas.md).

> **Nunca conectar una batería 3S.** La turbina es de 7.4 V y podría reventar. El programa no puede detectarlo: no hay sensor de batería.

## Qué lleva

| | |
|---|---|
| Motores | 2 JSumo ProFast 12 V, 5900 rpm, 28 g. Con 2S dan unas 3,600 rpm sin carga: 3.8 m/s con la rueda al aire |
| Regleta | JSumo XLINE 16 V2, 8 g |
| Turbina | 30 mm, 14,000 KV, a 7.4 V como máximo |
| Batería | LiPo 2S 400 mAh 65C, 21 g |
| ESC | 35 A |
| Arranque | [Módulo infrarrojo MicroStart](../modulo_inicio.md) |
| Control | Black Pill, BMI270, 2 DRV8874, Bluetooth |
| Peso | **258 g** con alarma, **249 g** sin ella. La simulación suma 8 g supuestos de cables |
| Ancho y largo | 227 × 242 mm con la regleta a 180 mm del eje, para la pista del equipo. **Para los otros ajustes va a 152 mm** |

La placa es la misma del [B2-14K](../modelo_3d_robot_b2_14k/).

## Qué cambia contra el B2-14K

- **Motores más grandes** (cuerpo de 15 × 15 mm, 40.4 mm de largo). La cuna es nueva y las ruedas quedan más separadas: **185 mm entre centros**. Así los mismos motores giran el robot con más palanca.
- **Regleta en V.** Quince sensores van adelante y uno atrás, cerca de la cola. El de atrás se lee y se calibra, pero no dirige.
- **Defensa trasera nueva** para que un golpe por atrás no llegue a la batería.
- **Faldón** con otro doblez atrás, para librar los motores.
- **Programa** con modo de pista común: no busca figuras ni regresa a buscar la línea.
- La regleta no se puede acercar a menos de 138 mm del eje: su cola choca con la placa. **Si el reglamento limita el robot a 20 × 20 cm, este no cabe.**

## Pruebas en computadora

El margen pedido es 2. Son cálculos: la impresión real puede aguantar mucho menos.

| Prueba | Margen |
|---|---|
| Dedo que empuja la rejilla con 30 N | 2.39 |
| Golpe en la nariz, 20 N hacia atrás y 20 N hacia arriba | 2.12 |
| El mismo golpe en las guías de los tubos | 2.09 |
| Golpe por atrás, 20 N | 3.55 |
| Golpe en el módulo de inicio, 20 N de lado y 20 N hacia arriba | 2.02 |
| Golpe en una rueda, 20 N hacia atrás y 10 N hacia arriba | 2.37 |
| Golpe en la jaula, 20 N de lado y 20 N desde arriba | 2.63 |
| Choques entre piezas | Ninguno |

Una caída de una mesa puede superar estas fuerzas. Después de cualquier golpe, revisar batería, jaula y rejilla; si hay una grieta, no usarlas.

Resultados en pista: [simulación](../../sim/veloz/README.md#siguetetas-pista-común).

## Medir antes de imprimir

Estas medidas salieron de fotos o se supusieron:

1. **Motor:** esquinas del cuerpo y largo. JSumo no publica el torque; se supuso.
2. **Regleta:** barrenos y separación de sensores (9.05 mm en el modelo). Confirmar también qué pin es cada salida.
3. **Turbina:** cuánto sale la punta (se supone 5 mm) y cuánto el motor (se supone 23 mm).
4. **Batería, rines y rueda loca.**

## Falta antes de encender

1. **Batería, el riesgo principal.** Nada mide la batería y el programa olvida lo gastado al desconectarla. Usar la alarma en 3.5 V por celda en todas las pruebas, medir antes de cada uso (7.6 a 8.4 V) y no dejarla conectada: la regleta sola consume 240 mA. **No cargar** una con menos de 6.0 V, con una celda bajo 3.0 V, inflada o golpeada.
2. **El infrarrojo no corta la corriente.** Antes de tocar el robot: detener, esperar a que pare el rotor y desconectar el XT30.
3. **Grabar botones propios** en el módulo de inicio. Con los de fábrica, el control de otro equipo podría arrancar el robot.
4. **El celular es obligatorio:** el programa no arranca si no recibe `k` cada 0.2 s por Bluetooth. No desactivar `PARO_REMOTO`.
5. **USB solo con la batería desconectada.**
6. **Turbina limitada a 30 %** hasta medir corriente y temperatura. La ficha marca 19.3 A a 7.4 V, casi lo mismo que el fusible de 20 A. Si se calienta o se funde, bajar `V_TURBINA` a 7.0. No poner uno mayor.
7. **Jaula.** No está demostrado que detenga un aspa rota.
8. **Motores a 2.5 mm del piso.** Revisar que la pista no tenga bordes.
9. **Programa sin probar en hardware.** Marcar robot, Black Pill y batería como **Siguetetas** y no intercambiar programas.

## Archivos

- `siguetetas.step`: robot completo.
- `placa.dxf`: contorno, barrenos y ventanas. **Faltan las pistas de cobre.** Que la corte el fabricante de PCB, nunca con láser.
- `stl/`: 11 piezas, con la base de banco. La **rejilla va en PETG macizo**; las demás en ABS con ventilación, o PETG. Las **guías van paradas** sobre su cara de atrás: acostadas se despegan entre capas. La cuna va maciza y sus huecos cerrados deben quedar vacíos.
- Programa: [`firmware/robot_siguetetas/parametros.h`](../../sim/veloz/firmware/robot_siguetetas/parametros.h).

![Siguetetas en la base de banco](siguetetas_en_base_banco.png)

La imagen es de la versión anterior, con las ruedas más juntas. La base es la misma.

Fijar la base a la mesa y el robot a la base antes de encender la turbina. Lentes, protección para los oídos y nadie a la altura del rotor.

Esta revisión puede haber pasado cosas por alto.
