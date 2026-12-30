# Micro ratón: ruedas y engranes

Notas aparte de los seguidores de línea. Consulta: 30 de diciembre de 2026. **Es investigación: no hay un micro ratón diseñado aquí.**

## Lo que se repite en casi todos

1. Motor sin caja, de 6 a 17 mm de diámetro.
2. **Una sola pareja de engranes** que reduce cerca de 4 a 1.
3. La rueda gira sobre un **eje fijo con dos baleros**, o el eje gira dentro de dos baleros en el soporte.
4. El engrane va pegado a la rueda.
5. Con cuatro ruedas, un piñón al centro mueve las dos de su lado.

## Ejemplos

| Robot | Motor | Engranes | Eje y baleros |
|---|---|---|---|
| [Decimus 2](https://micromouseonline.com/2008/01/10/wheel-assemblies-for-decimus-2/) | — | 12 y 48 dientes, 4:1 | Balero con ceja en cada lado y separador que recibe el empuje |
| [RT, micro ratón clásico](https://rt-net.jp/mobility/archives/19920) | — | 11 y 45 dientes, M0.5, 4.1:1 | Centros a 14.0 + 0.1 mm |
| [Mushak](https://github.com/gautam-dev-maker/mushak) | 6 × 12 mm | 9 y 47 dientes de servo MG90S, módulo 0.195, 5.2:1. Centros a 5.80 mm | Eje de 1.5 × 15 mm que **gira** en dos baleros de 1.5 × 4 mm |
| [ZAIR](https://github.com/zischl/zair) | 17 × 18 mm | Un piñón mueve dos ruedas de 22 mm | Cuatro ruedas y succión con motor de 10 × 20 mm |
| [Rueda de t-mpi](https://t-mpi.hatenablog.com/entry/Micromouse-DC-wheel-1) | — | 36 dientes, 1 mm de grueso | Dos baleros |

Mushak y ZAIR se revisaron en sus repositorios. Los demás se leyeron en resúmenes del buscador, porque sus páginas no abrieron desde aquí.

## Dos formas de sostener la rueda

| | Eje fijo, baleros en la rueda | Eje que gira, baleros en el soporte |
|---|---|---|
| Ejemplo | Decimus 2 | Mushak |
| Ventaja | Angosto: los baleros quedan dentro de la rueda | La rueda puede ser muy chica |
| Desventaja | La rueda necesita lugar para baleros de 6 mm | El soporte queda más ancho y el eje va a presión |
| Conviene | Ruedas de unos 12 mm o más | Ruedas muy chicas |

## Lecciones útiles

- **El balero y el motor pueden chocar.** En Mushak estaban tan cerca que la pared impresa quedaba de menos de 1 mm. Lo resolvieron desfasando el motor respecto al eje.
- **Los engranes de un servo MG90S sirven** para motores muy chicos y son fáciles de conseguir. Su módulo, 0.195, no combina con engranes de 0.2 o 0.5 de otra marca.
- **Un piñón para dos ruedas** ahorra motores, pero las dos distancias deben quedar bien a la vez.
- **El separador entre baleros** evita aplastarlos al apretar. Es el mismo detalle que en [la rueda para seguidor](../hardware/mecanismo_engranes.md), donde están el armado y las fallas comunes.

## Diferencias con el seguidor de línea

| | Micro ratón | Seguidor veloz |
|---|---|---|
| Medir la posición | Necesita encoders para saber en qué celda está | Los nuestros no llevan |
| Ruedas | Angostas y chicas | Anchas: 40 mm en los nuestros |
| Carga en el eje | Baja | Más alta, por la succión y la llanta ancha |
| Eje | 1.5 a 3 mm | 3 mm como mínimo |

## Falta

- Definir medidas del laberinto y reglamento antes de elegir motor.
- Cotizar motores sin caja en México: no encontré vendedor confirmado.
- Los repositorios citados son de sus autores. Aquí solo se enlazan; revisar su licencia antes de copiar piezas.
