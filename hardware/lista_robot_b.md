# Lista de compra: robot B (500 g de succión)

Consulta: 28 y 29 de diciembre de 2026. **Confirmar precio, existencia y envío antes de comprar.** Dólares a $20 MXN.

Basado en robots de competencia: [`referencias_competencia.md`](referencias_competencia.md). Modelo 3D y pendientes: [`modelo_3d_robot_b/`](modelo_3d_robot_b/). **Leer los pendientes antes de comprar.**

Meta: **alrededor de $7,000 MXN**. ✔ = precio y existencia vistos en la tienda el 29 de diciembre de 2026.

| | MXN |
|---|---|
| Robot armado, con PCB y envíos | **$6,595–7,125** |
| Con segunda batería (recomendada para competir) | **$6,985–7,515** |

Si hay que recortar: tornillos de acero en vez de aluminio (unos $100 menos y unos gramos más) o compartir los tubos de carbono con otro equipo. **No recortar en fusibles, alarma ni batería.**

**No incluye el envío internacional** de los drivers (Pololu, EUA) y las llantas (JSumo, Turquía). Antes de pedirlos fuera, cotizar los drivers en [Sandorobotics](https://sandorobotics.com), que [Pololu](https://www.pololu.com/product/4035/distributors) lista como distribuidor en México, y pedir junto con otros equipos.

## Componentes

| Componente | Cant. | Dónde | Subtotal (MXN) |
|---|---|---|---|
| Turbina de 30 mm **7000 KV** para 11.1 V, 21.8 g | 1 | [E-Robots](https://e-robots.com.mx/producto/turbina-30mm-seguidor-de-linea-7000kv/) ✔ | $1,200 |
| Motor **Silverback** (piden 2; la tienda marca **solo 4 en existencia**) | 2 | [E-Robots](https://e-robots.com.mx/producto/motor-silverback-seguidor-de-linea/) ✔ | $890 |
| Regleta **TRACE PRO** de 16 sensores | 1 | [E-Robots](https://e-robots.com.mx/producto/regleta-trace-pro-de-16-sensores-para-robot-seguidor-de-linea/) ✔ | $785 |
| Driver DRV8874 | 2 | ver [lista del A](lista_robot_veloz.md) | $478 |
| LiPo **3S 400 mAh** 65C, 30 g, XT30 | 1 | [E-Robots](https://e-robots.com.mx/producto/bateria-lipo-11-1v-drones-rc/) ✔ | $390 |
| Controlador ESC 35 A BLHeli_32 | 1 | [E-Robots](https://e-robots.com.mx/producto/controlador-esc-35a-e-robots/) ✔ | $370 |
| Llantas JS2042 (par) | 1 | ver [lista del A](lista_robot_veloz.md) | $333 |
| Black Pill | 1 | ver [lista del A](lista_robot_veloz.md) | $175–240 |
| BMI270 | 1 | ver [lista del A](lista_robot_veloz.md) | $90 |
| Alarma de voltaje LiPo | 1 | [E-Robots](https://e-robots.com.mx/producto/alarma-de-bajo-voltaje-lipo-2s-3s/) ✔ | $260 |
| Tornillos de aluminio M2 y M3, con tuercas. Que incluya 2 de M2 × 10 (llave) y 2 de M3 × 12 (base de banco) | 1 juego | ver [lista del A](lista_robot_veloz.md) | $300 |
| Piezas menores: Bluetooth, regulador, botón, cables | 1 | [lista común](lista_comun.md) | $241–315 |
| Conector XT60, cinta americana, rueda loca, resistencias | 1 | ver [lista del A](lista_robot_veloz.md) | $117–147 |
| **Subtotal** | | | **$5,629–5,798** |

## Lo que se agregó en el rediseño

| Componente | Cant. | Dónde | Subtotal (MXN) |
|---|---|---|---|
| Tubo de carbono de 4 × 2 × 430 mm, para sostener la regleta (se usa un tubo; sobran 4) | 5 | [Amazon MX](https://www.amazon.com.mx/LUKYO-Cuadric%C3%B3ptero-Multicoptor-Aterrizaje-Impresora/dp/B08H1TZWSY) | $300 |
| Portafusible en línea con cable grueso. **Que acepte 20 A y el tamaño de los fusibles** | 1 | [Mercado Libre](https://listado.mercadolibre.com.mx/fusible-reforzado) | $67 |
| Fusibles de 20 A y de 5 A con su portafusible pequeño | 1 juego | [Mercado Libre](https://listado.mercadolibre.com.mx/fusible) | $59–100 |
| Cable de silicón **14 AWG**, rojo y negro (el de E-Robots llega solo a 16 AWG) | 1 m de cada uno | Tienda local (**estimado**) | $40–60 |
| PCB de 1.0 mm, 5 piezas, con envío | 1 pedido | [JLCPCB](https://jlcpcb.com/) o [PCBWay](https://www.pcbway.com/) (**estimado, falta cotizar con `placa.dxf` e impuestos**) | $300–500 |
| Envíos nacionales | varios | **Estimado**; E-Robots lo calcula en el carrito | $200–300 |
| **Subtotal** | | | **$966–1,327** |

## Repuesto

| Componente | Cant. | Dónde | Subtotal (MXN) |
|---|---|---|---|
| Segunda batería 3S 400 mAh | 1 | [E-Robots](https://e-robots.com.mx/producto/bateria-lipo-11-1v-drones-rc/) ✔ | $390 |
| **Subtotal** | | | **$390** |

El filamento, el cargador, la bolsa para LiPo y los lentes van aparte porque se comparten: [lista común](lista_comun.md).

## Por qué conviene más que el A

En la pista más complicada, en simulación, termina 1732 de 2000 vueltas en 18.3 s; el A, 1604 en 22.3 s. Con las mismas piezas comunes, el B cuesta unos $50 menos. Aun con solo 220 g reales de succión sigue siendo más rápido (20.0 s), aunque termina menos vueltas. [Resultados completos](../sim/veloz/README.md).

## Antes de comprar

- **Los 500 g de succión no están comprobados.** La tienda anuncia 220 g de **empuje** para esta turbina. La succión con faldón es otra cosa (presión por área), pero hay que medirla antes de contar con ella.
- **La turbina ya es de 11.1 V, igual que la batería.** Antes era de 7.4 V y dependía de que el programa la limitara.
- **El motor no publica su largo.** En el modelo es de 40 mm supuestos.
- **Cargador:** debe estar puesto en **3S**, a 0.4 A, con bolsa para LiPo y alguien vigilando.
