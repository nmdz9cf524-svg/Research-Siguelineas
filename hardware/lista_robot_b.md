# Lista de compra: robot B (500 g de succión)

Consulta: 28 de diciembre de 2026. **Confirmar precio, existencia y envío antes de comprar.** Dólares a $20 MXN.

Modelo 3D y pendientes: [`modelo_3d_robot_b/`](modelo_3d_robot_b/). **Leer los pendientes antes de comprar.**

## Lo que cambia contra el robot A

| Componente | Cant. | Dónde | Subtotal (MXN) |
|---|---|---|---|
| Turbina de 30 mm **7000 KV** para 11.1 V, 21.8 g | 1 | [E-Robots](https://e-robots.com.mx/producto/turbina-30mm-seguidor-de-linea-7000kv/) | $1,200 |
| LiPo **3S 400 mAh** 65C, 30 g, XT30 | 1 | [E-Robots](https://e-robots.com.mx/producto/bateria-lipo-11-1v-drones-rc/) | $390 |
| Placa FR4 de **1.0 mm** | 1 | Cotizar con `modelo_3d_robot_b/placa.dxf` | por confirmar |
| Alarma de voltaje LiPo | 1 | [E-Robots](https://e-robots.com.mx/producto/alarma-de-bajo-voltaje-lipo-2s-3s/) | $260 |

**Igual que en el [robot A](lista_robot_veloz.md):** 2 motores Silverback ($890; **entre los dos robots son 4, justo los que había**), 2 drivers DRV8874 ($478), ESC de 35 A ($370), llantas JS2042 ($333), regleta TRACE PRO ($785) con sus resistencias ($10), Black Pill ($175–240), BMI270 (unos $90), XT60 ($35), cinta americana ($52), rueda loca ($20–50), tornillos de aluminio (unos $300) y piezas menores ($241–315).

**Total aproximado, sin envíos ni PCB: $5,629–5,798.**

## Por qué conviene más que el A

En la pista más complicada, en simulación, termina 1732 de 2000 vueltas en 18.3 s; el A, 1604 en 22.3 s. Con la alarma sumada en los dos, el B cuesta unos $50 menos. Aun con solo 220 g reales de succión sigue siendo más rápido (20.0 s), aunque termina menos vueltas. [Resultados completos](../sim/veloz/README.md).

## Antes de comprar

- **Los 500 g de succión no están comprobados.** La tienda anuncia 220 g de **empuje** para esta turbina. La succión con faldón es otra cosa (presión por área), pero hay que medirla antes de contar con ella.
- **La turbina ya es de 11.1 V, igual que la batería.** Antes era de 7.4 V y dependía de que el programa la limitara.
- **El motor no publica su largo.** En el modelo es de 40 mm supuestos.
- **Cargador:** debe estar puesto en **3S**, a 0.4 A, con bolsa para LiPo y alguien vigilando.
