# Lista de compra: robot A (220 g de succión)

El otro robot, con 500 g de succión, tiene su propia lista: [`lista_robot_b.md`](lista_robot_b.md).

Consulta: 28 de diciembre de 2026. Todo se consigue en línea. Los precios salen de **resúmenes de buscador**; no pude abrir las tiendas. **Confirmar precio, existencia y envío antes de comprar.** Dólares convertidos a $20 MXN, cerca del [FIX de Banxico](https://www.banxico.org.mx/apps/dao-web/4/52/Fix48.html?fecha=18-12-2026) del 18 de diciembre ($20.09).

Modelo 3D y pendientes: [`modelo_3d_veloz/`](modelo_3d_veloz/). **Leer los pendientes antes de comprar.**

## Piezas principales

| Componente | Cant. | Dónde | Subtotal (MXN) |
|---|---|---|---|
| Turbina QX-Motor QF1611 de 30 mm, **14000 KV** | 1 | [E-Robots](https://e-robots.com.mx/producto/turbina-30mm-seguidor-de-linea-14000kv/) | $1,300 |
| Llantas de silicón JSumo JS2042, 20 × 42 mm (par) | 1 | [JSumo](https://www.jsumo.com/js2042-silicone-wheel-set-20-x-42mm-pair), US$16.63 | $333 |
| Micromotor 10:1 HP o HPCB de 6 V, **sin encoder** | 2 | [MV Electrónica](https://mvelectronica.com/producto/micromotorreductor-10-1-6v-hp-pololu-3000-rpm-n20), [Sandorobotics](https://sandorobotics.com.mx/producto/999/), $300–540 c/u | $600–1,080 |
| Regleta **TRACE PRO de 16 sensores** (135 mm, multiplexada, 5 V) | 1 | [E-Robots](https://e-robots.com.mx/producto/regleta-trace-pro-de-16-sensores-para-robot-seguidor-de-linea/), había 26 | $785 |
| Resistencias: 5 de 2.2 k, 1 de 10 k y 1 de 15 k (para la regleta) | 1 | Cualquier electrónica | unos $10 |
| STM32F411 Black Pill | 1 | [UNIT](https://uelectronics.com/producto/tarjetas-de-desarrollo-stm32f401-y-stm32f411/), [Mercado Libre](https://listado.mercadolibre.com.mx/stm32f4) | $175–240 |
| Driver TB6612FNG (un módulo mueve los dos motores) | 1 | [Sandorobotics](https://sandorobotics.com.mx/producto/hr0214-126a/), [Geek Factory](https://www.geekfactory.mx/producto/tb6612fng-puente-h-doble-controlador-de-motor/) | $50–63 |
| Giroscopio **BMI270**, módulo UNIT DevLab UE0068 | 1 | [UNIT](https://uelectronics.com/producto/bmi270-sensor-inercial-imu-6dof-i2c-spi-unit-devlab/) | unos $90 |
| ESC 30 A BLHeli_S, 2–4S | 1 | [Lumenier](https://www.lumenier.com/products/lumenier-30a-blheli-s-esc-opto-2-4s), US$19.49, o [paquete de 4 en Mercado Libre](https://listado.mercadolibre.com.mx/esc-30a-blheli) | $390–603 |
| LiPo Lumenier **2S 300 mAh** 75C, 18 g (antes 450 mAh, 30 g) | 1 | [GetFPV](https://www.getfpv.com/lumenier-300mah-2s-75c-lipo-battery-xt-30.html), envío internacional | por confirmar |
| Tornillos y tuercas M3 de **aluminio 7075** (ahorran unos 8 g) | 1 juego | [Fastener Express](https://www.fastener-express.com/M3x.5x8mmBUTTONHeadCapScrews-BlackAluminumQty.aspx), US$14.95 por 25 | unos $300 |
| Conector XT60 (par), para cambiar el XT30 | 1 | [Sandorobotics](https://sandorobotics.com.mx/producto/hr0464/) | $35 |
| Cinta americana de 48 mm | 1 | [Mercado Libre](https://listado.mercadolibre.com.mx/duct-tape) | $52 |
| Rueda loca mini de bola | 1 | [UNIT](https://uelectronics.com/producto/mini-rueda-universal-con-bola-de-acero/) | $20–50 |
| **Subtotal, sin la PCB ni la batería** | | | **$4,130–4,930** |

## Total por robot

| Concepto | Costo |
|---|---|
| Piezas principales, sin batería | $4,130–4,930 |
| [Piezas menores](lista_comun.md#piezas-menores-por-robot) (Bluetooth, regulador, botón, llave, cables) | $241–315 |
| **Total sin envíos, PCB ni batería** | **$4,371–5,245** |

**PCB que sirve de chasis:** FR4 de **0.8 mm** (antes 1.2, para bajar peso), 104 × 135 mm. No encontré un precio confirmado para ese tamaño; muchos fabricantes venden mínimo 5 piezas. Pedir cotización con `placa.dxf`. **Todavía no tiene las pistas de cobre dibujadas:** eso se hace antes de pedirla.

**Sin encoders ni memoria de pista.** JSumo y Lumenier envían desde el extranjero: sumar envío e importación. Cargador, bolsa para LiPo, PETG y lentes son [compras compartidas](lista_comun.md#compras-que-se-comparten-entre-varios-robots).

## También hace falta, sin precio confirmado

- **Fusible principal de unos 20 A** (la batería de 300 mAh anuncia 22 A como máximo) con portafusible en línea y cable, junto al positivo de la batería: [Mercado Libre](https://listado.mercadolibre.com.mx/porta-fusibles). Si la turbina pide más de 20 A al medirla, volver a la batería de 450 mAh.
- **Fusible de 5 A** para drivers y regulador.
- **Alarma de voltaje LiPo:** [UNIT](https://uelectronics.com/producto/medidor-de-voltaje-lipo-li-ion-fe-rc-1s-8s/).
- **Cable de silicón calibre 14** para batería, llave y ESC.

## Silicón P-53

- **Dureza:** Shore A 18 ± 2, según la [ficha de Poliformas](https://www.poliformas.mx/front/files/pdf/Ficha_SILICONP-5339656.pdf). Las JS2042 anuncian Shore 15, muy parecido.
- **Fricción:** ninguna ficha del P-53 la publica. En pruebas de silicones parecidos hay valores de 0.6 a 1.3. La simulación usa **0.9** y también prueba 1.3.
- **Cómo medirla:** poner el robot con las ruedas bloqueadas sobre la lona e inclinarla hasta que resbale. El coeficiente es la tangente de ese ángulo.
- **Para colar llantas propias:** kit de 1 kg desde $499 en [Mercado Libre](https://articulo.mercadolibre.com.mx/MLM-819511568-caucho-de-silicon-p53-1kg-_JM). Alcanza para muchas; no está sumado al total.
- Limpiarlas con cinta o alcohol antes de cada vuelta. Con polvo pierden agarre.
