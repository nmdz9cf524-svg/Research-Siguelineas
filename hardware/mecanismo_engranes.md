# Rueda con engrane sobre un eje fijo

Cómo mover una llanta con un engrane cuando no va montada en el motor. Consulta: 30 de diciembre de 2026. **Es una propuesta calculada: no se ha construido.** El [robot B2-E](modelo_3d_robot_b2_e/) ya lleva una versión modelada en 3D, con motores 1020, dos pares de engranes (6.6:1) y un eje de lado a lado. La versión para micro ratón está en [su propia carpeta](../micro_raton/README.md).

## Respuesta corta

- **Mecanismo:** la llanta gira sobre **dos baleros de 3 × 6 × 2.5 mm**, y los baleros van en un **tornillo M3 de acero que no gira**. El engrane va pegado al rin.
- **Lo que quita la fricción** no es solo el balero: es un **separador entre los dos baleros**, para que al apretar el tornillo no se aplasten.
- **¿Hace más rápido al robot? En nuestra simulación, no.** Conviene probarlo en banco, pero no cambiar todavía los motores del B2.

## Por qué más velocidad de llanta no baja el tiempo

Lo que se gana en velocidad se pierde en fuerza. En esta pista el robot casi nunca llega a su velocidad máxima: el tiempo se va en frenar y volver a acelerar.

Robot B2, 100 vueltas por opción en la pista complicada:

| Opción | Velocidad de llanta a 6 V, sin carga | Terminó | Tiempo |
|---|---|---|---|
| Pololu 10:1 directo (actual) | 3.1 m/s | 86 | **17.3 s** |
| Pololu + engranes que aumentan 1.25 | 3.9 m/s | 82 | 17.9 s |
| Pololu + engranes que aumentan 1.5 | 4.7 m/s | 78 | 18.6 s |
| Pololu + engranes que reducen a 0.8 | 2.5 m/s | 87 | 17.2 s |
| Motor desnudo de 17 mm + reducción 3.4 | 4.3 m/s | 80 | 17.6 s |

Las diferencias de una o dos décimas y de pocas vueltas pueden ser azar. No se volvió a afinar el programa para cada opción ni se sumó el peso de los engranes. En una pista con rectas muy largas el resultado podría cambiar.

**Lo que hacen los robots rápidos** es lo contrario de aumentar: usan un motor sin caja, que gira a miles de rpm, y una sola pareja de engranes que **reduce** cerca de 4 a 1. Así evitan las varias etapas de una caja.

## El mecanismo

![Corte de la rueda con engrane](img/rueda_engrane_corte.svg)

Orden sobre el tornillo, de afuera hacia el robot: cabeza, arandela chica, balero, **separador**, balero, arandela chica, soporte.

Tres reglas:

1. **El tornillo solo toca la pista de adentro de cada balero.** Por eso las arandelas son chicas (4.4 mm por fuera). Una arandela normal roza la tapa del balero y frena.
2. **El separador mide 0.05 mm más que la distancia entre los topes del rin** (de 0 a 0.10). Si es más corto, los baleros quedan apretados y la rueda se frena. Si es mucho más largo, la rueda baila.
3. **Los baleros entran a mano o con una prensa suave.** Si entran a golpes, se marcan. No meterles pegamento.

### Medidas propuestas

| Pieza | Medida |
|---|---|
| Baleros | 2 por rueda, MR63ZZ, 3 × 6 × 2.5 mm |
| Eje | Tornillo M3 × 45, clase 12.9. Roscado en el soporte, con fijador de roscas |
| Soporte | Aluminio de 4 mm, una sola pieza para el eje y el motor |
| Engrane de la rueda | 34 dientes, módulo 0.5: 17 mm de paso, 18 mm por fuera, 3 mm de ancho |
| Piñón del motor | 10 dientes, módulo 0.5: 5 mm de paso |
| Relación | 34 / 10 = 3.4 |
| Distancia entre centros | (34 + 10) × 0.5 / 2 = 11.0; **montar a 11.1 mm** |
| Llanta | Ø20 × 40 mm. El engrane agrega unos 5 mm de ancho por lado |

- **La llanta de Ø20 limita el engrane.** Con 34 dientes queda 1 mm entre el engrane y el piso. Con 36 queda medio milímetro.
- **El motor debe ir más alto que la rueda.** De lado, uno de 17 mm quedaría a 1.5 mm del piso. Subido 30 grados, a unos 7 mm.
- **El tornillo no debe salir del soporte por el lado del motor.** Queda solo 1 mm entre ambos, así que ahí no cabe una tuerca.
- **Nuestra rueda JS2042 no sirve tal cual:** su agujero es de 3 mm. Hay que tornear dos asientos de 6 mm o hacer un rin nuevo con manga de silicón. Medir la rueda antes, porque no tenemos su plano.

### Cálculos

| | Resultado |
|---|---|
| Cuánto se dobla el eje con 3.5 N a 25 mm | 0.02 mm |
| Esfuerzo en la rosca con un golpe de 20 N | 373 MPa. Un tornillo 12.9 aguanta cerca de 1,080; uno común 4.8, menos que eso |
| Fuerza en los dientes con el motor trabado | 2.2 N |
| Fricción de los baleros por la carga | Cerca de 0.01 mN·m, contra 17 mN·m del motor. La grasa y las tapas frenan más que la carga |

## Cómo armarlo

1. Tornear o imprimir el rin y medir la distancia entre sus dos topes.
2. Cortar el separador de tubo de 3 × 4 mm y lijarlo hasta esa distancia más 0.05 mm.
3. Pegar el engrane al rin, centrado con el mismo tornillo. Un engrane descentrado suena y se traba en cada vuelta.
4. Meter los baleros empujando la pista de **afuera**.
5. Atornillar al soporte. **Antes de acercar el motor**, girar la rueda con el dedo: debe seguir sola varios segundos y no moverse de lado a lado.
6. Hacer ovalados los agujeros del motor. Acercarlo con una tira de papel entre los dientes, apretar y sacar el papel: ese es el juego.
7. Usar muy poca grasa en los dientes. Nada de aceite cerca del silicón.
8. Con lentes, correrlo despacio en el banco. Tapar los engranes: atrapan cables, pelo y dedos.

| Si pasa esto | Revisar |
|---|---|
| Gira bien suelta y se frena al apretar | Separador corto o arandela grande |
| Se traba una vez por vuelta | Engrane descentrado |
| Zumba y calienta | Engranes muy juntos |
| Salta dientes | Muy separados o soporte flojo |

## Si de todos modos quieren aumentar la velocidad

Con un motor que ya trae caja, el engrane **grande va en el motor** y el chico en la rueda:

| Aumento | Motor | Rueda | Distancia entre centros |
|---|---|---|---|
| 1.25 | 30 dientes | 24 dientes | 13.5 + 0.1 mm |
| 1.5 | 36 dientes | 24 dientes | 15.0 + 0.1 mm |

La fuerza baja en la misma proporción, más lo que se pierda en los dientes. **Es más ligero y simple comprar el mismo motor con otra caja**, si existe esa relación.

## Piezas

| Pieza | Dónde | Precio |
|---|---|---|
| Baleros MR63ZZ, 10 piezas | [Mercado Libre](https://listado.mercadolibre.com.mx/mr63zz), [Amazon México](https://www.amazon.com.mx/Rodamientos-Miniatura-3x6x2-5mm-Blindados-Impresoras/dp/B07PYX7LD8) | $250 a $300, sin confirmar |
| Piñones de latón M0.5 | [Amazon México](https://www.amazon.com.mx/XvuaTeIw-Engranaje-engranaje-dientes-compatible/dp/B0DM1X2G85) | Sin confirmar |
| Engrane de 34 dientes M0.5 | No lo encontré en tienda mexicana. Mandarlo cortar, o imprimirlo en resina para la prueba | Sin cotizar |
| Motor desnudo de 17 mm (Faulhaber 1717, 6 V) | No encontré vendedor en México | Sin cotizar |
| Tornillo M3 × 45 12.9, tubo de latón 3 × 4 mm | Tornillería y modelismo | Sin cotizar |

JSumo vende un [juego ligero de latón de 16 y 80 dientes](https://www.jsumo.com/ultra-light-gear-bundle-04-module-5-1-reduction-brass) (5:1, 8.4 g, US$19.50) pensado para seguidores de línea. **No cabe en nuestra llanta**: su engrane mide 32.9 mm. Pediría ruedas de unos 35 mm o más. También tiene un [balero con ceja de 3 × 10 × 4](https://www.jsumo.com/f-623-zz-flange-type-bearing-3x10x4mm-3mm-hole) por US$2.10.

## De dónde sale

- **Seguidor de línea:** el [PX-01 de OPRobots](https://www.pcbway.com/project/shareproject/PX_01_OPRobots_Linefollower_KIT_b15659f3.html) usa dos baleros por rueda, engranes de módulo 0.5, 16 sensores y turbina de 30 mm. El [Semreh](https://hackaday.io/project/202208-semreh-advanced-line-follower-robot) usa motores de 10 × 20 mm y engranes de nylon pegados a piezas impresas.
- **Separador, arandelas chicas y tornillo M3:** armados de rueda de [makerobot25](http://makerobot25.blogspot.com/2016/09/dc.html), [xfa273](https://xfa273-backofchirashi.hatenablog.com/entry/2024/05/09/025442) y [Decimus 2](https://micromouseonline.com/2008/01/10/wheel-assemblies-for-decimus-2/).
- **Sumar 0.1 mm entre centros y usar agujeros ovalados:** [RT, distancia](https://rt-net.jp/mobility/archives/19920) y [RT, ajuste](https://rt-net.jp/mobility/archives/13587).
- **Motor de 17 mm:** 14,000 rpm y 5.38 mN·m según un [revendedor](https://www.im-tek.com/es/faulhaber-1717t006sr-dc-micromotor-amp.html). Falta confirmarlo con la hoja del fabricante.

Varias de estas páginas no abrieron desde aquí y se leyeron en resúmenes del buscador: revisarlas antes de copiar una medida. Los cálculos son nuestros.

## Siguiente paso

Hacer **una sola rueda de prueba** y medir dos cosas: cuánto tarda en pararse sola y cuánta corriente pide el motor con y sin engranes. Si gira libre y no calienta, entonces vale la pena pasarla al modelo 3D.
