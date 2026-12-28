# Modelo 3D del robot base (turbina al centro)

![Robot](robot_siguelineas_cucei.png)

> **No imprimir todavía.** Varias medidas salen de anuncios: hay que medir las piezas reales antes. Alguien con experiencia debe revisar el diseño antes de armarlo o usarlo.

- `robot_siguelineas_cucei.step`: robot completo.
- `stl/`: las cinco piezas impresas. Chasis, puente, jaula y parachoques en PETG; faldón en TPU.
- `*.3mf`: las mismas piezas acomodadas en cama de 256 mm.

Mide 100 × 227 × 47 mm con la llave puesta y pesa unos 248 g estimados.

## Lo que no pasa las pruebas simuladas (meta: factor 2)

| Prueba | Factor |
|---|---|
| Caída de cabeza desde 0.8 m | 1.5 |
| Choque de esquina a 3 m/s | 0.8, es probable que el chasis se rompa |

Usar bordes acolchados en la pista.

## Medir antes de imprimir

Turbina (labio, carcasa, largo), ESC (espesor), rueda loca (altura y barrenos), QTR-8A (barrenos y pines), base XT60, botón, driver, regulador y HC-05.

## Riesgos

- **Batería LiPo:** usar alarma de voltaje y no recargar una pila inflada, golpeada o abajo de 3.0 V por celda.
- **Base XT60:** solo la versión XT60E-**M**, rotulada "SOLO LLAVE, NO BATERÍA".
- **Primera energía:** revisar cortos con multímetro y usar una fuente limitada a 0.5 A.
- **Cables de la batería:** sujetarlos con cincho, lejos de la llanta.
- **Turbina:** lentes para todos los presentes; no pasar del 50 % sin medir temperatura. El XT30 aguanta unos 15 A continuos y la turbina pide 19 A a tope.
