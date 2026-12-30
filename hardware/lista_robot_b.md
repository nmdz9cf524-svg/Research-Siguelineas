# Lista de compra: robots B1 y B2 (500 g de succión)

Consulta: 28 al 30 de diciembre de 2026. **Confirmar precio, existencia y envío antes de comprar.** Dólares a $20 MXN.

Basado en robots de competencia: [`referencias_competencia.md`](referencias_competencia.md). Modelos 3D y pendientes: [B1](modelo_3d_robot_b1/) y [B2](modelo_3d_robot_b2/). **Leer los pendientes antes de comprar.**

Meta: **alrededor de $7,000 MXN**. ✔ = precio y existencia vistos en la tienda el 29 de diciembre de 2026.

| | B1, Silverback | B2, Pololu |
|---|---|---|
| Robot armado, con PCB y envíos | **$6,745–7,375** | **$6,455–7,485** |
| Con segunda batería (recomendada para competir) | **$7,135–7,765** | **$6,845–7,875** |

**Todo es igual en los dos, menos los motores.** Cambian también dos piezas impresas (cuna y tapas) y el programa.

| Motores (2) | Dónde | Subtotal |
|---|---|---|
| **B1:** Silverback 5:1, 12 V, 29 g. La tienda marca solo 4 y el robot A usa los mismos | [E-Robots](https://e-robots.com.mx/producto/motor-silverback-seguidor-de-linea/) ✔ | $890 |
| **B2:** Pololu 10:1 **HP de 6 V**, 3000–3100 rpm, 9.5 g, sin encoder | [MV Electrónica](https://mvelectronica.com/producto/micromotorreductor-10-1-6v-hp-pololu-3000-rpm-n20) $300 c/u o [Sandorobotics](https://sandorobotics.com.mx/producto/999/) $500 c/u. Vistos solo en el buscador, que da existencias distintas: **confirmar** | $600–1,000 |

En el B2, pedir la versión de **6 V**. La de 12 V tiene menos fuerza y en la simulación tardó más (20.2 s contra 17.5 s en una prueba corta).

Si hay que recortar: tornillos de acero en vez de aluminio (unos $100 menos y unos gramos más) o compartir los tubos de carbono con otro equipo. **No recortar en fusibles, alarma ni batería.**

**No incluye el envío internacional** de los drivers (Pololu, EUA) y las llantas (JSumo, Turquía). Antes de pedirlos fuera, cotizar los drivers en [Sandorobotics](https://sandorobotics.com), que [Pololu](https://www.pololu.com/product/4035/distributors) lista como distribuidor en México, y pedir junto con otros equipos.

## Componentes

| Componente | Cant. | Dónde | Subtotal (MXN) |
|---|---|---|---|
| Turbina de 30 mm **7000 KV** para 11.1 V, 21.8 g | 1 | [E-Robots](https://e-robots.com.mx/producto/turbina-30mm-seguidor-de-linea-7000kv/) ✔ | $1,200 |
| Motores | 2 | Ver la tabla de arriba. La suma usa los del B1 | $890 |
| Regleta **TRACE PRO** de 16 sensores | 1 | [E-Robots](https://e-robots.com.mx/producto/regleta-trace-pro-de-16-sensores-para-robot-seguidor-de-linea/) ✔ | $785 |
| Driver DRV8874 | 2 | ver [lista del A](lista_robot_veloz.md) | $478 |
| LiPo **3S 400 mAh** 65C, 30 g, XT30 | 1 | [E-Robots](https://e-robots.com.mx/producto/bateria-lipo-11-1v-drones-rc/) ✔ | $390 |
| Controlador ESC 35 A BLHeli_32 | 1 | [E-Robots](https://e-robots.com.mx/producto/controlador-esc-35a-e-robots/) ✔ | $370 |
| Llantas JS2042 (par) | 1 | ver [lista del A](lista_robot_veloz.md) | $333 |
| Black Pill | 1 | ver [lista del A](lista_robot_veloz.md) | $175–240 |
| BMI270 | 1 | ver [lista del A](lista_robot_veloz.md) | $90 |
| Alarma de voltaje LiPo | 1 | [E-Robots](https://e-robots.com.mx/producto/alarma-de-bajo-voltaje-lipo-2s-3s/) ✔ | $260 |
| Tornillos de aluminio M2 y M3, con tuercas. Que incluya 2 de M2 × 10 (llave), 1 de M3 × 25 (cuna), 2 de M3 × 12 de acero (base de banco) y M2 × 6 de nylon (regleta) | 1 juego | ver [lista del A](lista_robot_veloz.md) | $300 |
| Piezas menores: Bluetooth, regulador, botón, cables | 1 | [lista común](lista_comun.md) | $241–315 |
| Conector XT60, cinta americana, resistencias | 1 | ver [lista del A](lista_robot_veloz.md) | $117–147 |
| **Subtotal** | | | **$5,629–5,798** |

## Lo que se agregó en el rediseño

| Componente | Cant. | Dónde | Subtotal (MXN) |
|---|---|---|---|
| Tubo de carbono de 4 × 2 × 430 mm, para sostener la regleta (se usa un tubo; sobran 4) | 5 | [Amazon MX](https://www.amazon.com.mx/LUKYO-Cuadric%C3%B3ptero-Multicoptor-Aterrizaje-Impresora/dp/B08H1TZWSY) | $300 |
| Portafusible en línea con cable grueso. **Que acepte 20 A y el tamaño de los fusibles** | 1 | [Mercado Libre](https://listado.mercadolibre.com.mx/fusible-reforzado) | $67 |
| Fusibles de 20 A y de 5 A con su portafusible pequeño | 1 juego | [Mercado Libre](https://listado.mercadolibre.com.mx/fusible) | $59–100 |
| Cable de silicón **14 AWG**, rojo y negro (el de E-Robots llega solo a 16 AWG) | 1 m de cada uno | Tienda local (**estimado**) | $40–60 |
| PCB de **0.8 mm**, 5 piezas, con envío | 1 pedido | [JLCPCB](https://jlcpcb.com/) o [PCBWay](https://www.pcbway.com/) (**estimado, falta cotizar con `placa.dxf` e impuestos**) | $300–500 |
| Envíos nacionales | varios | **Estimado**; E-Robots lo calcula en el carrito | $200–300 |
| Mini rueda loca de bola metálica de 3/8" (alto de unos 10 mm), cincho de velcro (tapa de batería y alarma), cinta Kapton y botón de 6 × 6 mm | 1 | Tienda local o Mercado Libre (**estimado, sin cotizar**) | $150–250 |
| **Subtotal** | | | **$1,116–1,577** |

## Repuesto

| Componente | Cant. | Dónde | Subtotal (MXN) |
|---|---|---|---|
| Segunda batería 3S 400 mAh | 1 | [E-Robots](https://e-robots.com.mx/producto/bateria-lipo-11-1v-drones-rc/) ✔ | $390 |
| **Subtotal** | | | **$390** |

Si los rines no traen tornillo prisionero, hace falta fijador de retención tipo [Loctite 638](https://listado.mercadolibre.com.mx/loctite-638-10ml), unos $270–400 el frasco de 50 ml. Alcanza para muchos robots, así que no está sumado.

El filamento (la rejilla va en **PETG**), el cargador, la bolsa para LiPo y los lentes van aparte porque se comparten: [lista común](lista_comun.md).

## Variante B2-14K

Para quien ya tiene la turbina de 14,000 KV. Es la lista del B2 con estos cambios:

| Componente | En lugar de | Dónde | Precio (MXN) |
|---|---|---|---|
| Turbina de 30 mm **14000 KV**, 7.4 V | la de 7000 KV | [E-Robots](https://e-robots.com.mx/producto/turbina-30mm-seguidor-de-linea-14000kv/) | $1,300 |
| LiPo **2S 400 mAh** 65C, 21 g, XT30 | la 3S | [E-Robots](https://e-robots.com.mx/producto/bateria-lipo-7-4v-400mah/) | $340 |
| Módulo de inicio infrarrojo, 2 g | la llave de corte XT60 (unos $40) | [E-Robots](https://e-robots.com.mx/producto/modulo-de-inicio/), 4 disponibles el 30 de diciembre de 2026 | $280 |

Total con PCB y envíos: **$6,745–7,775**, o **$5,445–6,475** si ya se tiene la turbina. Con segunda batería, $340 más. Hace falta un control infrarrojo **Sony** (sin cotizar). [Guía del módulo](modulo_inicio.md).

El controlador (2S a 5S) y la alarma (2S-3S) sirven igual. **Nunca conectar una 3S a esta turbina.** [Modelo 3D y pendientes](modelo_3d_robot_b2_14k/).

## Variante B2-E (motores 1020 y engranes 6.6:1)

Es la lista del B2-14K con estos cambios:

| Componente | Cant. | Dónde | Precio (MXN) |
|---|---|---|---|
| Motor 1020 de 53,000 rpm, 7.4 V, con piñón de 10 dientes: uno **modelo C (CW)** y uno **modelo D (CCW)** | 2 | [Amazon](https://www.amazon.com.mx/KLHRKNDGGO-Coreless-53000RPM-Aircraft-Ultra-High/dp/B0DQW3NG5L), visto el 30 de diciembre de 2026 | $438.31 cada uno, más $80.35 de envío |
| Balero MR63ZZ, 3 × 6 × 2.5 mm | 4 | en línea, en paquetes de 10 | sin cotizar |
| Balero MR52ZZ, 2 × 5 × 2.5 mm | 4 | en línea, en paquetes de 10 | sin cotizar |
| Engrane doble de 33 (módulo 0.3) y 16 dientes (módulo 0.5) | 2 | mandar a hacer en POM, o resina para probar | sin cotizar |
| Engrane de 32 dientes, módulo 0.5, con barreno de 10 mm | 2 | mandar a hacer en POM, o resina para probar | sin cotizar |
| Placa de engranes de aluminio de 3 mm (derecha e izquierda) | 2 | maquinado CNC | sin cotizar |
| Rin y tapón de aluminio | 2 | torno | sin cotizar |
| Eje de acero 4140 pretemplado, 3 × 159 mm, con rosca M3 en las puntas | 1 | torno | sin cotizar |
| Tuercas M3 con freno, pernos M2 × 10 de cabeza plana, lainas de 2 × 3 mm, tubo de carbono de 3 × 4 mm | | en línea | sin cotizar |

Salen los dos motores Pololu y sus coples. **Los dos motores nuevos cuestan unos $877 más envío.** Lo caro puede ser el maquinado: hay que cotizarlo antes de decidir. Las ruedas JSumo se siguen comprando, por el silicón.

[Modelo 3D y pendientes](modelo_3d_robot_b2_e/) · [Datos y torque del motor](motor_1020.md)

## ¿Cuál conviene?

En la pista más complicada, en simulación:

| | A | B1 | B2 | B2-14K | B2-E |
|---|---|---|---|---|---|
| Termina, de 2000 | 1604 | 1706 | 1723 | **1769** | **1769** |
| Tiempo | 22.3 s | 17.9 s | **17.1 s** | 20.9 s | 21.5 s |
| Peso sin alarma ni cables | 229 g | 260 g | 221 g | **198 g** | 214 g |
| Succión que se supuso | 220 g | 500 g | 500 g | unos 200 g | unos 200 g |

**El B2 es más ligero y rápido.** A cambio, sus motores trabajan arriba de su voltaje (7.4 V en motores de 6 V), duran menos y dependen de cargar el programa correcto. **El B1 perdona más errores.** **El B2-E no mejora al B2-14K** y pide más maquinado: por ahora no conviene comprarlo. [Resultados completos](../sim/veloz/README.md).

Los tiempos de A, B1 y B2 son de versiones anteriores y los de B1 y B2, con patín; con la rueda loca que llevan ahora, tardaron 0.2–0.3 s más en una prueba más corta.

## Antes de comprar

- **Los 500 g de succión no están comprobados.** La ficha de la QF1611 da 220 g de **empuje** a la de 7000 KV (11.2 A) y 215 g a la de 14000 KV (19.3 A): empujan casi igual. La succión con faldón es otra cosa (presión por área), pero hay que medirla antes de contar con ella.
- **La turbina ya es de 11.1 V, igual que la batería.** Antes era de 7.4 V y dependía de que el programa la limitara.
- **El Silverback no publica su largo.** En el modelo del B1 es de 40 mm supuestos.
- **Cargador:** debe estar puesto en **3S**, a 0.4 A, con bolsa para LiPo y alguien vigilando.
