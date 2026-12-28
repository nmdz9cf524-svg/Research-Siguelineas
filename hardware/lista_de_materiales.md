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

No incluyen envíos. El total completo está más abajo, en "Total por robot".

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

## Piezas menores por robot

| Componente | Cant. | Dónde | Subtotal |
|---|---|---|---|
| Bluetooth HC-05 | 1 | [UNIT](https://uelectronics.com/categoria-producto/modulos/inalambricos/), [Geek Factory](https://www.geekfactory.mx/tienda/radiofrecuencia/hc-05-modulo-bluetooth-maestro-esclavo/), [MV Electrónica](https://mvelectronica.com/producto/modulo-bluetooth-hc-05-hc05-maestro-esclavo), [HeTPro](https://hetpro-store.com/hc-05/) | $83–120 |
| Regulador MP1584 3 A (ajustarlo a 5 V **antes** de conectarlo) | 1 | [Sandorobotics](https://sandorobotics.com.mx/producto/hr0041/), [UNIT](https://uelectronics.com/producto/mp1584en-modulo-step-down-3a-dc-dc/), [Geek Factory](https://www.geekfactory.mx/producto/regulador-de-voltaje-step-down-mp1584-3a/) | $18–29 |
| Botón de arranque | 1 | [MV Electrónica](https://mvelectronica.com/producto/push-button-o-boton-circular-abierto-de-12mm-de-diametro-y-3a-rojo), [UNIT](https://uelectronics.com/producto/pbs-33b-mini-push-button-contra-agua-12mm/). El precio es de uno de 12 mm; el modelo usa rosca de 7 mm | $10–14 |
| Llave de corte: base XT60E-**M** para panel y conector XT60 hembra | 1 | Referencia de precio: [Amazon MX](https://www.amazon.com.mx/XT60E-F-conector-enchufe-bater%C3%ADa-cuadric%C3%B3ptero/dp/B0BC5TK8FT), 5 pares por $199.60, pero es la versión **F** y **no sirve**: con ella, la llave pondría en corto cualquier batería XT60. Pedir la M | $40 (aprox.) |
| Conector XT30 (par; usar la mitad que entra en la batería, normalmente la macho) | 1 | [UNIT](https://uelectronics.com/producto/conector-xt30-par-macho-hembra/), [Sandorobotics](https://sandorobotics.com.mx/producto/hs1510/) | $15 |
| Cable de silicón 16 AWG, rojo y negro | 2 m | [UNIT](https://uelectronics.com/producto/cables-de-silicona-flexibles-color-negro-1-metro/), $17 por metro | $34 |
| Cable 22 AWG | 4 m | [Sandorobotics](https://sandorobotics.com.mx/categoria-producto/componentes/cables/rollos-de-cable/awg-22/), [AG Electrónica](https://agelectronica.com/detalle?busca=CABLE-22-BLANCO) | $18–24 |
| Cables Dupont hembra para señales | 2 juegos | [UNIT](https://uelectronics.com/categoria-producto/componentes/pasivos/cables/) | $18–34 |
| Tira de pines y 2 capacitores de 0.1 µF | 1 | [UNIT](https://uelectronics.com/producto/capacitor-ceramico-100nf-0-1uf-104/) | $5 |
| **Subtotal** | | | **$241–315** |

## Total por robot

| Versión | Piezas principales | Piezas menores | **Total** |
|---|---|---|---|
| Sin turbina | $1,265–2,271 | $241–315 | **$1,506–2,586** |
| Con turbina | $2,862–3,868 | $241–315 | **$3,103–4,183** |
| Sin turbina, con encoders | $2,060–2,781 | $241–315 | **$2,301–3,096** |
| Con turbina y encoders | $3,657–4,378 | $241–315 | **$3,898–4,693** |

## Encoders (para correr con memoria de pista)

El robot da una vuelta lenta para aprender la pista y otra rápida, frenando antes de cada curva. Sin encoders no sabe en qué parte va.

| Componente | Cant. | Dónde | Precio unitario | Subtotal |
|---|---|---|---|---|
| Micromotor 10:1 HPCB 6 V **con eje extendido** (sustituye a los dos de la lista) | 2 | [Sandorobotics](https://sandorobotics.com.mx/producto/3071/) | $600 | $1,200 |
| Encoder magnético para micromotor N20 | 2 | [Geek Factory](https://www.geekfactory.mx/producto/encoder-para-micro-motorreductor-metalico-n20/) | desde $195 | $195–390 |
| **Subtotal** | | | | **$1,395–1,590** |

- **$195 o $390:** no pude confirmar si el precio de $195 es por pieza o por par. Preguntar a la tienda.
- **Costo extra real:** entre $510 y $795 por robot, porque ya no se compran los motores normales ($600–1,080).
- **Si ya tienen los motores:** un micromotor sin eje trasero no acepta encoder.
- **Par:** la tienda publica 0.17 kg·cm para este motor, menos que los 0.22 usados en la simulación.
- **Espacio:** el modelo 3D todavía no incluye los encoders. Hay que revisar los topes detrás de los motores antes de imprimir.

## Compras que se comparten entre varios robots

| Componente | Dónde | Costo |
|---|---|---|
| Surtido de tornillos y tuercas M2/M3 | [Mercado Libre](https://listado.mercadolibre.com.mx/kit-tornillos-m3); revisar que traiga M2 × 8 y 12, M3 × 10 y 16 | $150–222 |
| PETG, 1 kg | [Impresiones Captis](https://impresionescaptis.com/products/filamento-petg-1-75mm), [Creality MX](https://store.creality.com/mx/products/hyper-petg-filamento-1-75mm-1kg) | $320–360 |
| TPU, 1 kg (se usa muy poco: mejor pedirlo prestado) | [Creality MX](https://store.creality.com/mx/products/hp-tpu-filamento-fdm-de-1-75-mm-1kg), [Mercado Libre](https://listado.mercadolibre.com.mx/filamento-tpu) | $498–604 |
| Cargador balanceador 2S | iMAX B3 en [Mercado Libre](https://listado.mercadolibre.com.mx/cargador-imax); iMAX B6 en [A Electronics](https://aelectronics.com.mx/home/3478-cargador-de-baterias-lipo-imax-b6.html), revisar si incluye fuente | $268–990 |
| Bolsa ignífuga para LiPo | [Amazon MX](https://www.amazon.com.mx/Ign%C3%ADfuga-Bater%C3%ADa-Prueba-Explosiones-Bater%C3%ADas/dp/B0DT7DQVS7) | $118–187 |
| Lentes de seguridad (por persona) | [Incom](https://incom.mx/products/lentes-de-seguridad-transparentes-marca-truper-lenlt), [Walmart](https://www.walmart.com.mx/ip/lentes-de-seguridad-mica-transparente-vision-truper-truper-lede-st/00750120662828) | $34–100 |
| **Total** | | **$1,388–2,463** |

## Sin precio todavía

**Necesarias por seguridad:**

- **Alarma de voltaje LiPo 1–8S** para el conector de balance, ajustada a 3.5 V por celda. Ni el ESC ni el regulador protegen la batería de descargarse de más. Preguntar en UNIT, que lista un medidor de voltaje 1–8S.
- **Fusible de 5 A con portafusible en línea**, para el positivo que va al driver y al regulador.
- **2 tornillos M2 × 8 y 2 tuercas M2** más, para la base de la llave (salen del surtido).

**Consumibles:** cinchos de 2.5 mm, velcro de 12 mm, termofit, cinta doble cara y soldadura: no encontré precio confiable de esas medidas. Los envíos tampoco están incluidos.

## Opcionales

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
