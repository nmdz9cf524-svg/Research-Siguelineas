# Lista de compra: robot B (500 g de succión)

Consulta: 28 de diciembre de 2026. **Confirmar precio, existencia y envío antes de comprar.** Dólares a $20 MXN.

Modelo 3D y pendientes: [`modelo_3d_robot_b/`](modelo_3d_robot_b/). **Leer los pendientes antes de comprar.**

## Lo que cambia contra el robot A

| Componente | Cant. | Dónde | Subtotal (MXN) |
|---|---|---|---|
| Motor Silverback 5:1, 12 V, 5000 rpm, 29 g | 2 | [E-Robots](https://e-robots.com.mx/producto/motor-silverback-seguidor-de-linea/), $445 c/u (había 4) | $890 |
| LiPo Lumenier **3S 300 mAh** 75C, 26 g, 48 × 17 × 17 mm | 1 | [GetFPV](https://www.getfpv.com/lumenier-300mah-3s-75c-lipo-battery-xt-30.html), envío internacional | por confirmar |
| Respaldo nacional: LiPo 3S 500 mAh 65C, 41 g (15 g más) | 1 | [E-Robots](https://e-robots.com.mx/producto/bateria-lipo-500mah-11-1v-65c/) | $390 |
| ESC de 35 A | 1 | [E-Robots](https://e-robots.com.mx/producto/controlador-esc-35a-e-robots/) | $370 |
| Placa FR4 de **1.0 mm** | 1 | Cotizar con `modelo_3d_robot_b/placa.dxf` | por confirmar |
| Resistencias de 33 k y 10 k (medir batería) | 1 | Cualquier electrónica | unos $5 |
| Alarma de voltaje LiPo | 1 | [E-Robots](https://e-robots.com.mx/producto/alarma-de-bajo-voltaje-lipo-2s-3s/) | por confirmar |

**Igual que en el [robot A](lista_robot_veloz.md):** turbina de 14000 KV ($1,300), llantas JS2042 ($333), QTR-8A ($61–360), Black Pill ($175–240), TB6612 ($50–63), MPU-6050 ($95), XT60 ($35), cinta americana ($52), rueda loca ($20–50), tornillos de aluminio (unos $300) y piezas menores ($241–315).

**Total aproximado, con la batería nacional y sin envíos ni PCB: $4,320–4,800.**

## Antes de comprar

- **Los 500 g de succión no están comprobados.** La tienda no publica el empuje de la turbina. Medirla primero en el robot A.
- **La turbina es de 7.4 V y la batería de 11.1 V.** El programa le baja el acelerador. Si a 7.4 V no llega a 500 g, hay que cambiar de turbina, no subirle el voltaje.
- **El motor no publica su largo.** En el modelo es de 40 mm supuestos.
- **Driver:** el TB6612 da 1 A continuo por motor y el Silverback pide hasta 1.6 A si se atora. Vigilar temperatura o usar un driver más grande.
- **Cargador:** debe estar puesto en **3S**, a 0.3 A, con bolsa para LiPo y alguien vigilando.
