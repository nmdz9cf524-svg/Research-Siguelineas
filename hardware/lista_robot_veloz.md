# Lista de compra: robot veloz

Consulta: 28 de diciembre de 2026. Todo se consigue en línea. Los precios salen de **resúmenes de buscador**; no pude abrir las tiendas. **Confirmar precio, existencia y envío antes de comprar.** Dólares convertidos a $20 MXN, cerca del [FIX de Banxico](https://www.banxico.org.mx/apps/dao-web/4/52/Fix48.html?fecha=18-12-2026) del 18 de diciembre ($20.09).

Modelo 3D y pendientes: [`modelo_3d_veloz/`](modelo_3d_veloz/). **Leer los pendientes antes de comprar.**

## Piezas principales

| Componente | Cant. | Dónde | Subtotal (MXN) |
|---|---|---|---|
| Turbina QX-Motor QF1611 de 30 mm, **14000 KV** | 1 | [E-Robots](https://e-robots.com.mx/producto/turbina-30mm-seguidor-de-linea-14000kv/) | $1,300 |
| Llantas de silicón JSumo JS2042, 20 × 42 mm (par) | 1 | [JSumo](https://www.jsumo.com/js2042-silicone-wheel-set-20-x-42mm-pair), US$16.63 | $333 |
| Micromotor 10:1 HP o HPCB de 6 V, **sin encoder** | 2 | [MV Electrónica](https://mvelectronica.com/producto/micromotorreductor-10-1-6v-hp-pololu-3000-rpm-n20), [Sandorobotics](https://sandorobotics.com.mx/producto/999/), $300–540 c/u | $600–1,080 |
| Barra QTR-8A de 8 sensores analógicos | 1 | [UNIT](https://uelectronics.com/producto/qtr-8a-modulo-de-seguimiento-8-canales/) (compatible, $61) o [Sandorobotics](https://sandorobotics.com.mx/producto/960/) (Pololu, $360) | $61–360 |
| STM32F411 Black Pill | 1 | [UNIT](https://uelectronics.com/producto/tarjetas-de-desarrollo-stm32f401-y-stm32f411/), [Mercado Libre](https://listado.mercadolibre.com.mx/stm32f4) | $175–240 |
| Driver TB6612FNG (un módulo mueve los dos motores) | 1 | [Sandorobotics](https://sandorobotics.com.mx/producto/hr0214-126a/), [Geek Factory](https://www.geekfactory.mx/producto/tb6612fng-puente-h-doble-controlador-de-motor/) | $50–63 |
| Giroscopio MPU-6050 (módulo GY-521) | 1 | [Mercado Libre](https://listado.mercadolibre.com.mx/mpu-6050) | unos $95 |
| ESC 30 A BLHeli_S, 2–4S | 1 | [Lumenier](https://www.lumenier.com/products/lumenier-30a-blheli-s-esc-opto-2-4s), US$19.49, o [paquete de 4 en Mercado Libre](https://listado.mercadolibre.com.mx/esc-30a-blheli) | $390–603 |
| LiPo Tattu 2S 450 mAh | 1 | [Flydonkeydrone](https://www.flydonkeydrone.com/collections/2s) | $259 |
| Conector XT60 (par), para cambiar el XT30 | 1 | [Sandorobotics](https://sandorobotics.com.mx/producto/hr0464/) | $35 |
| Cinta americana de 48 mm | 1 | [Mercado Libre](https://listado.mercadolibre.com.mx/duct-tape) | $52 |
| Rueda loca mini de bola | 1 | [UNIT](https://uelectronics.com/producto/mini-rueda-universal-con-bola-de-acero/) | $20–50 |
| **Subtotal, sin la PCB** | | | **$3,370–4,470** |

## Total por robot

| Concepto | Costo |
|---|---|
| Piezas principales | $3,370–4,470 |
| [Piezas menores](lista_de_materiales.md#piezas-menores-por-robot) (Bluetooth, regulador, botón, llave, cables) | $241–315 |
| **Total sin envíos ni PCB** | **$3,611–4,785** |
| Versión anterior, con 16 sensores y Teensy | $5,183–6,671 |

**PCB que sirve de chasis:** FR4 de 1.2 mm, 104 × 139 mm. No encontré un precio confirmado para ese tamaño; muchos fabricantes venden mínimo 5 piezas. Pedir cotización con `placa.dxf`. **Todavía no tiene las pistas de cobre dibujadas:** eso se hace antes de pedirla.

**Sin encoders ni memoria de pista.** JSumo y Lumenier envían desde el extranjero: sumar envío e importación. Cargador, bolsa para LiPo, PETG y lentes son [compras compartidas](lista_de_materiales.md#compras-que-se-comparten-entre-varios-robots).

## También hace falta, sin precio confirmado

- **Fusible principal de unos 30 A** con portafusible en línea y cable, junto al positivo de la batería: [Mercado Libre](https://listado.mercadolibre.com.mx/porta-fusibles). Revisar que el portafusible aguante 30 A.
- **Fusible de 5 A** para drivers y regulador.
- **Alarma de voltaje LiPo:** [UNIT](https://uelectronics.com/producto/medidor-de-voltaje-lipo-li-ion-fe-rc-1s-8s/).
- **Cable de silicón calibre 14** para batería, llave y ESC.

## Silicón P-53

- **Dureza:** Shore A 18 ± 2, según la [ficha de Poliformas](https://www.poliformas.mx/front/files/pdf/Ficha_SILICONP-5339656.pdf). Las JS2042 anuncian Shore 15, muy parecido.
- **Fricción:** ninguna ficha del P-53 la publica. En pruebas de silicones parecidos hay valores de 0.6 a 1.3. La simulación usa **0.9** y también prueba 1.3.
- **Cómo medirla:** poner el robot con las ruedas bloqueadas sobre la lona e inclinarla hasta que resbale. El coeficiente es la tangente de ese ángulo.
- **Para colar llantas propias:** kit de 1 kg desde $499 en [Mercado Libre](https://articulo.mercadolibre.com.mx/MLM-819511568-caucho-de-silicon-p53-1kg-_JM). Alcanza para muchas; no está sumado al total.
- Limpiarlas con cinta o alcohol antes de cada vuelta. Con polvo pierden agarre.
