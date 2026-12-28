# Modelo 3D del robot B (500 g de succión)

![Robot B](robot_b.png)

> **Todavía no se arma.** Nada se ha construido ni medido. Alguien con experiencia debe revisar el diseño antes de fabricarlo o usarlo.

Modelo interactivo (privado): <https://claude.ai/artifact/E6qPq77Y7bXesKtJxq3b26>. Lista de compra: [`lista_robot_b.md`](../lista_robot_b.md).

## En qué se distingue del robot A

| | Robot A | Robot B |
|---|---|---|
| Succión | 220 g | 500 g, **falta medirla** |
| Motores | Micromotor 10:1, 6 V | Silverback 5:1, 12 V |
| Batería | 2S 300 mAh, 18 g | 3S 300 mAh, 26 g |
| Placa | FR4 de 0.8 mm | FR4 de 1.0 mm |
| Ancho entre llantas | 117 mm | 135 mm |
| Peso estimado, con cables | 193 g | 245 g |
| Programa | `firmware/robot_a/parametros.h` | `firmware/robot_b/parametros.h` |

**No intercambiar programas ni baterías: el programa no mide la batería y no puede detectar el error.** Con la 3S en el robot A, la turbina recibiría hasta 11 V y podría reventar. Marcar cada batería y cada robot con A o B, y medir con multímetro antes de conectar.

## Archivos

- `robot_b.step`: robot completo.
- `placa.dxf`: contorno y barrenos. Sin pistas de cobre. **Que la corte el fabricante de PCB, nunca con láser.**
- `stl/`: cuna, tapa de motores, jaula y base de banco. En ABS pesan menos; el PETG también sirve y suma unos 5 g. El ABS se imprime con ventilación. La jaula va maciza.

## Conexiones

Las mismas del [robot A](../modelo_3d_veloz/README.md#conexiones).

## Falta antes de encender

1. **Dedos en la turbina.** El orificio está abierto por debajo y las aspas quedan a 6 o 7 mm. Sacar la llave y esperar a que pare antes de levantarlo. Una rejilla delgada con huecos de 6 mm o menos sería lo más prudente, aunque reste succión.
2. **Turbina a más voltaje del suyo.** Calibrar el ESC de 1000 a 2000 µs y medir rpm: si no es proporcional, el límite del programa no protege. Probarla en la base de banco, con lentes y nadie a la altura del rotor. No está demostrado que la jaula detenga un aspa rota.
3. **Fusibles.** Uno principal de 20 A en línea, junto al positivo de la batería (en el modelo está sobre la placa: hay que moverlo), y otro de 5 A para driver y regulador.
4. **Batería expuesta.** Ponerle una tapa ligera. Desechar cualquier LiPo golpeada o inflada.
5. **La llave parece conector de batería.** Marcarla "SOLO LLAVE, NO BATERÍA".
6. **Atasco.** Si una llanta se atora, el programa no lo detecta: sacar la llave de inmediato.
7. **Programa sin probar en hardware.** La turbina sale limitada a 30 %.

Esta revisión puede haber pasado cosas por alto.
