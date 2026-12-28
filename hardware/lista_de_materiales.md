# Lista de materiales: robot base de costo medio

Consulta: 28 de diciembre de 2026. Los precios salen de **resúmenes de buscador**, no de las páginas abiertas una por una, y algunas fichas tienen más de un año. **Confirmar precio y existencia antes de comprar.** Todo en MXN.

## Lista elegida (un robot)

| # | Componente | Cant. | Dónde | Precio unitario | Subtotal |
|---|---|---|---|---|---|
| 1 | Sensor QTR-8A, 8 canales analógicos | 1 | [UNIT Electronics](https://uelectronics.com/producto/qtr-8a-modulo-de-seguimiento-8-canales/) (compatible, 806 en existencia) o [Sandorobotics](https://sandorobotics.com.mx/producto/960/) (Pololu) | $61 / $360 | $61–360 |
| 2 | STM32F411 Black Pill | 1 | [UNIT](https://uelectronics.com/producto/tarjetas-de-desarrollo-stm32f401-y-stm32f411/), [Amazon MX (UNIT)](https://amazon.com.mx/UNIT-ELECTRONICS-STM32F411-Tarjeta-de-Desarrollo/dp/B09MRDXTGV), [Mercado Libre](https://listado.mercadolibre.com.mx/stm32f4) | $175–240 | $175–240 |
| 3 | Módulo driver TB6612FNG | 1 | [Sandorobotics](https://sandorobotics.com.mx/producto/hr0214-126a/), [Geek Factory](https://www.geekfactory.mx/producto/tb6612fng-puente-h-doble-controlador-de-motor/) | $50–63 | $50–63 |
| 4 | Micromotor 10:1 HP/HPCB 6 V, 3000 rpm | 2 | [MV Electrónica](https://mvelectronica.com/producto/micromotorreductor-10-1-6v-hp-pololu-3000-rpm-n20), [Sandorobotics](https://sandorobotics.com.mx/producto/999/) | $300–540 | $600–1,080 |
| 5 | Llantas Pololu 32 × 7 mm (par) | 1 | [Robtech](https://robtech.com.mx/producto/par-de-llantas-32-x-7-mm/), [iPower](https://ipowerelectronics.com.mx/robotica/153-par-llantas-ruedas-pololu-32x7mm-robotica-arduino.html), [Sandorobotics](https://sandorobotics.com.mx/producto/1087/) | $90–189 | $90–189 |
| 6 | LiPo Tattu 2S 450 mAh (XT30) | 1 | [Flydonkeydrone](https://www.flydonkeydrone.com/collections/2s) | $259 (la de 550 mAh, $279) | $259–279 |
| 7 | Rueda loca mini de bola | 1 | [UNIT](https://uelectronics.com/producto/mini-rueda-universal-con-bola-de-acero/) | $20–50 | $20–50 |
| 8 | Soporte para motor N20 (opcional si el chasis lo integra) | 2 | [UNIT](https://uelectronics.com/producto/soporte-para-motorreductor-n20-n30/) | $5 | $10 |
| | **Subtotal sin turbina** | | | | **$1,265–2,271** |
| 9 | Turbina EDF QX-Motor de 30 mm, QF1611 **14000 KV** (versión 2S) | 1 | [E-Robots, México](https://e-robots.com.mx/producto/turbina-30mm-seguidor-de-linea-14000kv/), en línea | $1,300 | $1,300 |
| 10 | ESC mini BLHeli_S 20 A, 2–4S | 1 | [Mercado Libre](https://articulo.mercadolibre.com.mx/MLM-746244738-esc-20a-blheli-s-mini-micro-racer-mini-robots-avion-_JM) | $297 | $297 |
| | **Subtotal con turbina** | | | | **$2,862–3,868** |

Los subtotales no incluyen envíos ni lo que aparece en "Falta cotizar".

## Turbina elegida

| Dato | Valor publicado por vendedores |
|---|---|
| Carcasa / labio de entrada / largo | Ø35 / Ø38 / 22 mm |
| Rotor | 30 mm, 6 palas |
| Peso | 21.8 g (otras fichas dicen de 19.5 a 34 g) |
| A 7.4 V (2S) | unos 215 g de empuje y 19.3 A |

- **Por qué 14000 KV:** el fabricante la especifica para 2S, la misma batería del robot. La de [7000 KV](https://e-robots.com.mx/producto/turbina-30mm-seguidor-de-linea-7000kv/) cuesta $1,200, pero está especificada para 3S.
- **Consumo:** a tope pide casi todo lo que da el ESC de 20 A y vaciaría la batería de 450 mAh en menos de minuto y medio. Limitarla por firmware, encenderla con rampa y usarla solo en la vuelta.
- **Medir antes de imprimir:** las medidas salen de resúmenes de buscador.
- **Seguridad:** gira a decenas de miles de rpm. Usar rejilla y lentes, y no probarla en la mano.
- **Categoría:** con la turbina instalada, el robot compite en "Pro con turbina". Sin ella, en "Sin turbina".
- **Alternativa en línea:** [BLS30 de 30 mm con ESC de 6.5 A](https://www.aliexpress.us/item/3256809222059087.html), US$19 en AliExpress, sin envío incluido. Anuncia 130 g a 3S, así que pide otra batería.

## Falta cotizar

| Componente | Nota |
|---|---|
| Bluetooth HC-05 | [UNIT](https://uelectronics.com/producto/bluetooth-hc-05-maestro-esclavo-6-pines/) lo tiene en catálogo, sin precio visible. En [Mercado Libre](https://listado.mercadolibre.com.mx/hc06) vi uno en $111.25 con envío desde China. |
| Regulador buck mini de 5 V | Solo vi importados caros (más de $300). Preguntar en mostrador. |
| Interruptor, botón, cable, conector XT30, tornillos M2/M3 | Tienda local. |
| Filamento PETG | Depende de la impresora del club. |
| Cargador balanceador 2S y bolsa ignífuga | Conviene que sean del club, compartidos. |

## Opcionales

- **Encoder magnético:** [Geek Factory](https://www.geekfactory.mx/producto/encoder-para-micro-motorreductor-metalico-n20/), desde $195. Exige un motor con eje trasero extendido; confirmarlo con la tienda.
- **Llantas de velocista de 20 mm:** [Sandorobotics](https://sandorobotics.com.mx/producto/sd-vel20/), $310 el par, sin existencias al consultar.

## Tiendas físicas en Guadalajara

Llamar antes de ir; no confirmé horarios ni qué hay en mostrador.

| Tienda | Dirección encontrada |
|---|---|
| [UNIT Electronics](https://uelectronics.com/tienda-de-electronica-guadalajara/) | Huerto 87, Zona Centro. Su página indica [3 sucursales](https://uelectronics.com/unit-sucursales-tienda-de-electronica/) en la ciudad. |
| [HeTPro](https://hetpro-store.com/) | Marcelino García Barragán 1613, planta alta |
| [Tostatronic](https://www.tostatronic.com/) | Calle Tejedores 680, La Paz |
| [Elementos Electrónicos Industriales](http://www.elementoselectronicos.com.mx/) | José Guadalupe Montenegro 978-1, Centro |

## No confundir: no son tiendas mexicanas

- **JA-Bots** y **Mecabot**: Colombia, precios en COP.
- **Electrostore** (grupoelectrostore.com): Ecuador, precios en USD. **Megatrónica** muestra los mismos precios en ese orden y no confirmé que sea mexicana.
- La regleta de 16 sensores solo apareció en esas tiendas (unos US$58–63). Por eso el robot base usa 8 sensores.

## Notas técnicas

- Los motores son de 6 V y una LiPo 2S llega a 8.4 V: limitar el PWM por firmware a cerca del 70 %.
- El TB6612FNG da 1 A continuo por canal. Un motor 10:1 HPCB trabado pide alrededor de 1.5 A, así que hay que cortar si el robot se atora.
- Velocidad teórica en vacío: 3000 rpm × π × 32 mm ≈ 5 m/s. En pista será bastante menor.
