# Modelo 3D del robot B (500 g de succión)

![Robot B](robot_b.png)

> **Todavía no se arma.** Nada se ha construido ni medido. Alguien con experiencia debe revisar el diseño antes de fabricarlo o usarlo.

Modelo interactivo: <https://claude.ai/artifact/E6qPq77Y7bXesKtJxq3b26>. En **Try it**, la escena "Pista complicada" repite una vuelta típica del simulador (22.2 m en 18.1 s). Lista de compra: [`lista_robot_b.md`](../lista_robot_b.md). Robots en que se basa: [`referencias_competencia.md`](../referencias_competencia.md).

## Medidas

| | |
|---|---|
| Ancho | 178 mm |
| Largo | 214 mm con la regleta a 152 mm del eje; 187 mm con la regleta a 125 mm |
| Placa | FR4 de 1.0 mm, 100 × 92.3 mm |
| Peso estimado | **283 g** con alarma; la simulación usa 287 g por los cables que faltan contar |
| Turbina | Centrada, 38 mm delante del eje |
| Giroscopio | 86 mm delante del eje y 14 mm a la derecha |

**Regleta ajustable.** Corre sobre dos tubos de carbono de 4 mm. Al moverla hay que cambiar `BRAZO` en `sim/veloz/sim/robots.py` y exportar de nuevo. En la simulación, 152 mm fue lo mejor; a 125 mm terminó 5 de cada 100 vueltas menos. Medir con el reglamento en la mano: si piden 20 × 20 cm, usar 125 mm.

## Qué cambió en el rediseño

| Antes | Ahora |
|---|---|
| Placa larga con nariz | Placa corta y regleta sobre tubos, como los robots de competencia |
| Orificio de la turbina abierto por abajo | Rejilla desmontable con huecos de 5.9 mm, para que no entre un dedo. **Quita algo de succión:** falta medir cuánta |
| Batería expuesta | Tapa cerrada, con salida redondeada para los cables |
| Fusible de 30 A sobre la placa | Fusible de 20 A en línea, pegado a la batería, y lugar marcado para el de 5 A |
| Llave que parecía conector de batería | Capucha roja con "SOLO LLAVE", atornillada, que se jala hacia arriba |
| Base de banco suelta | El robot se atornilla a la base y la base a la mesa |
| Alarma sin lugar | Va sobre los motores, lejos de las llantas |

Pesa unos 38 g más que el modelo anterior. Unos 15 g son piezas que antes no se contaban, como la alarma y los conectores.

## En qué se distingue del robot A

| | Robot A | Robot B |
|---|---|---|
| Succión | 220 g | 500 g, **falta medirla** |
| Motores | Silverback 5:1, a 7.4 V | Silverback 5:1, a 11.1 V |
| Turbina | 14,000 rpm/V, para 7.4 V | 7,000 rpm/V, para 11.1 V |
| Batería | 2S 400 mAh, 21 g | 3S 400 mAh, 30 g |
| Programa | `firmware/robot_a/parametros.h` | `firmware/robot_b/parametros.h` |

**No intercambiar programas ni baterías: el programa no detecta el error.** Con la 3S en el robot A, la turbina recibiría hasta 11 V y podría reventar. Marcar cada batería y cada robot con A o B, y medir con multímetro antes de conectar.

## Archivos

- `robot_b.step`: robot completo.
- `placa.dxf`: contorno y barrenos. Sin pistas de cobre. **Que la corte el fabricante de PCB, nunca con láser.**
- `stl/`: 10 piezas, en ABS con ventilación al imprimir, o PETG con unos gramos más. La jaula, la rejilla y la tapa de la batería van macizas. La cuna y la rejilla necesitan soportes.
- Cortar los tubos de carbono en mojado, con guantes, lentes y cubrebocas para polvo.

## Conexiones

Las señales son las mismas del [robot A](../modelo_3d_veloz/README.md#conexiones), pero aquí el giroscopio va a 86 y 14 mm.

Corriente: **batería (+) → fusible de 20 A → llave → ESC**. Después de la llave sale el ramal del fusible de 5 A para drivers y regulador. Forrar con termofit cada terminal del XT60. **Con la llave afuera, comprobar con multímetro que no pasa corriente** antes de conectar la batería.

## Base de banco

![Robot en la base](robot_b_en_base_banco.png)

Fijar la base a la mesa y el robot a la base (2 tornillos M3 × 12) antes de encender la turbina. Lentes, protección para los oídos y nadie a la altura del rotor.

## Falta antes de encender

1. **Medir las piezas compradas** (turbina, XT60, XT30, portafusible, batería, alarma y tubos) antes de imprimir y pedir la placa. Varias holguras son de 0.1 a 0.2 mm.
2. **Jaula.** No está demostrado que detenga un aspa rota.
3. **Rejilla.** En el cálculo aguanta un dedo con 10 N (margen 2.2). Por sus huecos caben tuercas M2: revisar que no haya piezas sueltas en la pista.
4. **Capucha de la llave.** Limar las dos muescas del XT60 y jalarla con fuerza, sin batería, para ver que no se salga sola.
5. **Atasco.** Si una llanta o la turbina se atora, el programa no lo detecta: sacar la llave.
6. **Paro a distancia.** El programa se detiene si el celular deja de mandar señal por Bluetooth. Probarlo con las llantas al aire.
7. **Programa sin probar en hardware.** La turbina sale limitada a 30 %.
8. **LiPo.** Cargarla en 3S a 0.4 A, en su bolsa y con alguien vigilando. Desechar cualquiera golpeada o inflada.

Esta revisión puede haber pasado cosas por alto.
