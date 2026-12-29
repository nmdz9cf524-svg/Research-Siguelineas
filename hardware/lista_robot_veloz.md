# Lista de compra: robot A (220 g de succión)

El otro robot, con 500 g de succión, tiene su propia lista: [`lista_robot_b.md`](lista_robot_b.md).

Consulta: 28 de diciembre de 2026. Todo se consigue en línea. Los precios salen de **resúmenes de buscador**; no pude abrir las tiendas. **Confirmar precio, existencia y envío antes de comprar.** Dólares convertidos a $20 MXN, cerca del [FIX de Banxico](https://www.banxico.org.mx/apps/dao-web/4/52/Fix48.html?fecha=18-12-2026) del 18 de diciembre ($20.09).

Modelo 3D y pendientes: [`modelo_3d_veloz/`](modelo_3d_veloz/). **Leer los pendientes antes de comprar.**

## Piezas principales

| Componente | Cant. | Dónde | Subtotal (MXN) |
|---|---|---|---|
| Turbina QX-Motor QF1611 de 30 mm, **14000 KV** | 1 | [E-Robots](https://e-robots.com.mx/producto/turbina-30mm-seguidor-de-linea-14000kv/) | $1,300 |
| Llantas de silicón JSumo JS2042, 20 × 42 mm (par) | 1 | [JSumo](https://www.jsumo.com/js2042-silicone-wheel-set-20-x-42mm-pair), US$16.63 | $333 |
| Motor **Silverback 5:1**, 12 V, 5000 rpm, 29 g, directo a la 2S | 2 | [E-Robots](https://e-robots.com.mx/producto/motor-silverback-seguidor-de-linea/), $445 c/u. **Había 4 y el robot B usa otros 2** | $890 |
| Regleta **TRACE PRO de 16 sensores** (135 mm, multiplexada, 5 V) | 1 | [E-Robots](https://e-robots.com.mx/producto/regleta-trace-pro-de-16-sensores-para-robot-seguidor-de-linea/), había 26 | $785 |
| Resistencias: 5 de 2.2 k, 1 de 10 k y 1 de 15 k (para la regleta) | 1 | Cualquier electrónica | unos $10 |
| STM32F411 Black Pill | 1 | [UNIT](https://uelectronics.com/producto/tarjetas-de-desarrollo-stm32f401-y-stm32f411/), [Mercado Libre](https://listado.mercadolibre.com.mx/stm32f4) | $175–240 |
| Driver **DRV8874** de Pololu (núm. 4035), **uno por motor** | 2 | [Pololu](https://www.pololu.com/product/4035), US$11.94 c/u, envío internacional | $478 |
| Giroscopio **BMI270**, módulo UNIT DevLab UE0068 | 1 | [UNIT](https://uelectronics.com/producto/bmi270-sensor-inercial-imu-6dof-i2c-spi-unit-devlab/) | unos $90 |
| ESC de 35 A, 2–5S, 7 g | 1 | [E-Robots](https://e-robots.com.mx/producto/controlador-esc-35a-e-robots/) | $370 |
| LiPo **2S 400 mAh** 65C, 21 g, XT30 | 1 | [E-Robots](https://e-robots.com.mx/producto/bateria-lipo-7-4v-400mah/) | $340 |
| Tornillos y tuercas M3 de **aluminio 7075** (ahorran unos 8 g) | 1 juego | [Fastener Express](https://www.fastener-express.com/M3x.5x8mmBUTTONHeadCapScrews-BlackAluminumQty.aspx), US$14.95 por 25 | unos $300 |
| Conector XT60 (par), para cambiar el XT30 | 1 | [Sandorobotics](https://sandorobotics.com.mx/producto/hr0464/) | $35 |
| Cinta americana de 48 mm | 1 | [Mercado Libre](https://listado.mercadolibre.com.mx/duct-tape) | $52 |
| Rueda loca mini de bola | 1 | [UNIT](https://uelectronics.com/producto/mini-rueda-universal-con-bola-de-acero/) | $20–50 |
| **Subtotal, sin la PCB** | | | **$5,178–5,273** |

## Total por robot

| Concepto | Costo |
|---|---|
| Piezas principales | $5,178–5,273 |
| [Piezas menores](lista_comun.md#piezas-menores-por-robot) (Bluetooth, regulador, botón, llave, cables) | $241–315 |
| **Total sin envíos ni PCB** | **$5,419–5,588** |

**PCB que sirve de chasis:** FR4 de **0.8 mm** (antes 1.2, para bajar peso), 104 × 135 mm. No encontré un precio confirmado para ese tamaño; muchos fabricantes venden mínimo 5 piezas. Pedir cotización con `placa.dxf`. **Todavía no tiene las pistas de cobre dibujadas:** eso se hace antes de pedirla.

**Sin encoders ni memoria de pista.** JSumo y Pololu envían desde el extranjero: sumar envío e importación. Cargador, bolsa para LiPo, PETG y lentes son [compras compartidas](lista_comun.md#compras-que-se-comparten-entre-varios-robots).

## También hace falta, sin precio confirmado

- **Fusible principal de unos 20 A** con portafusible en línea y cable, junto al positivo de la batería: [Mercado Libre](https://listado.mercadolibre.com.mx/porta-fusibles).
- **Fusible de 5 A** para drivers y regulador.
- **Alarma de voltaje LiPo:** [E-Robots](https://e-robots.com.mx/producto/alarma-de-bajo-voltaje-lipo-2s-3s/), $260.
- **Cable de silicón calibre 14** para batería, llave y ESC.

## Por qué estos motores y estos drivers

- **Silverback a 7.4 V:** en la simulación salió más rápido que el micromotor Pololu HP y que el mismo Silverback con boost a 12 V. Los números están en [`convertidor_boost.md`](convertidor_boost.md).
- **DRV8874:** además de mover el motor, dice cuánta corriente toma. Con eso el programa calcula la velocidad **sin encoders** y el voltaje de la batería **sin sensor**. Un TB6612 no lo mide y no sirve con este programa.

## Silicón P-53

- **Dureza:** Shore A 18 ± 2, según la [ficha de Poliformas](https://www.poliformas.mx/front/files/pdf/Ficha_SILICONP-5339656.pdf). Las JS2042 anuncian Shore 15, muy parecido.
- **Fricción:** ninguna ficha del P-53 la publica. En pruebas de silicones parecidos hay valores de 0.6 a 1.3. La simulación usa **0.9** y también prueba 1.3.
- **Cómo medirla:** poner el robot con las ruedas bloqueadas sobre la lona e inclinarla hasta que resbale. El coeficiente es la tangente de ese ángulo.
- **Para colar llantas propias:** kit de 1 kg desde $499 en [Mercado Libre](https://articulo.mercadolibre.com.mx/MLM-819511568-caucho-de-silicon-p53-1kg-_JM). Alcanza para muchas; no está sumado al total.
- Limpiarlas con cinta o alcohol antes de cada vuelta. Con polvo pierden agarre.
