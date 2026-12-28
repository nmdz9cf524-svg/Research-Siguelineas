# Modelo 3D del robot veloz

![Robot](robot_veloz.png)

> **Todavía no se arma.** Nada se ha construido ni medido. Alguien con experiencia debe revisar el diseño antes de fabricarlo o usarlo.

Modelo interactivo (privado): <https://claude.ai/artifact/SuxBkTbkjFGxoYL6F4GiuJ>. Lista de compra: [`lista_robot_veloz.md`](../lista_robot_veloz.md).

## Qué trae

| Pedido | En el modelo |
|---|---|
| Llantas más largas, diámetro igual o menor | JSumo JS2042: 40 mm de largo de silicón y 20 mm de diámetro (antes 7 y 32 mm) |
| Turbina de 14,000 rpm por volt a 7.4 V | QX-Motor QF1611 de 30 mm; en vacío, unas 103,600 rpm |
| 220 g de succión | 2.16 N en la simulación. **Falta medirlo** con una báscula |
| Orificio vacío | Ø33 mm, sin rejilla ni cinta en el hueco |
| Faldón de cinta americana | Cuadro de 55 mm pegado a la base, con 20 mm flexibles por lado. Las esquinas traseras van recortadas para no rozar las llantas |

Mide unos 160 mm de ancho y pesa unos 247 g estimados, con 10 g de cables. La turbina queda al centro, que fue lo mejor en la [comparación](../comparacion_turbina.md).

## Archivos

- `robot_veloz.step`: robot completo.
- `placa.dxf`: contorno de la placa FR4 de 1.6 mm. **Cortar con CNC o pedirla a un fabricante de PCB. Nunca con láser:** el FR4 suelta humo tóxico y puede arder. Al lijar o cortar, usar respirador y extracción. La página del modelo todavía dice "láser" en esa pieza; es un error.
- `stl/`: cuna, tapa de motores y jaula, en PETG.

## Falta corregir antes de armar

1. **Dedos en la turbina.** El orificio está abierto por debajo. Al levantar el robot, los dedos alcanzan las aspas. Quitar la llave roja y esperar a que el rotor pare antes de tocarlo. Lo más prudente es una rejilla delgada, aunque reste algo de succión.
2. **No hay firmware para este robot.** El de la Black Pill no sirve para la Teensy, los 16 sensores ni estos drivers. Tampoco hay todavía paro al levantarlo ni paro por Bluetooth.
3. **La tapa de banco no sirve.** No asienta ni se sujeta, por eso no se incluye el STL.
4. **Batería.** El conector XT30 se queda corto para la turbina al 100 % (unos 20 A). Falta usar XT60, un fusible principal y un corte por bajo voltaje.
5. **Cuna.** Tiene ventanas que dejan la batería expuesta por debajo, y las terminales de la llave quedan a unos 5 mm de ella.
6. **La llave parece conector de batería.** Marcarla "NO BATERÍA".
7. **Lentes para todos** los que estén cerca: la turbina puede lanzar polvo y arena hacia arriba.

Esta revisión puede haber pasado cosas por alto.

## Medir antes de fabricar

Turbina, barra de sensores (barrenos), llantas y motores: sus medidas salen de fichas en línea, no de la pieza real.
