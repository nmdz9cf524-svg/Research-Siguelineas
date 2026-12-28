# Comparación: turbina al centro o en la cola

**Conviene la turbina al centro.** Fue más rápida y más confiable en las cuatro pruebas de la pista difícil.

| | Centro | Cola |
|---|---|---|
| | ![Centro](modelo_3d/robot_siguelineas_cucei.png) | ![Cola](modelo_3d_cola/robot_siguelineas_cola.png) |
| Archivos | [modelo_3d](modelo_3d/) | [modelo_3d_cola](modelo_3d_cola/) |
| Peso estimado | 247.8 g | 249.1 g |
| Largo | 227 mm | 197 mm |
| Centro de masa, adelante del eje | 28.9 mm | 35.9 mm |
| Resistencia a girar (inercia) | 799 × 10⁻⁶ kg·m² | 893 × 10⁻⁶ (+12 %) |
| Carga en las dos llantas, turbina a tope | 3.08 N | 4.39 N |
| Apoyo de la nariz, turbina a tope | 1.46 N | 0.16 N |

## Vuelta promedio en la pista difícil (23.9 m)

| Prueba | Centro | Cola | Sin falla, centro | Sin falla, cola |
|---|---|---|---|---|
| Sin turbina | **33.3 s** | 43.1 s | 1000 de 1000 | 995 |
| Turbina 50 % | **31.1 s** | 38.6 s | 1000 de 1000 | 1000 |
| Turbina 100 % | **26.4 s** | 30.6 s | 1000 de 1000 | 999 |
| Turbina 100 % y memoria de pista | **19.2 s** | 23.5 s | 1000 de 1000 | 996 |

"Sin falla" es terminar sin que el último sensor pierda la línea ni la nariz se quede en el aire más de 20 ms. Los dos terminaron todas las vueltas.

## Por qué gana el centro

Con la turbina en la cola las llantas cargan más, pero el peso que pasó al frente (batería, llave y botón) aleja el centro de masa del eje. En cada curva las llantas gastan agarre en girar esa masa, y el robot se vuelve más difícil de controlar. Además, la nariz casi se despega.

La cola sí ganó en un caso: en la pista sencilla de la página 3D, a 1.6 m/s, hizo 3.65 s contra 3.82 s.

## Cómo se comparó

`sim/comparar.py` buscó un control para cada chasis con el mismo procedimiento. Después redujo la velocidad hasta que pasaran 300 de 300 robots, y probó con 1000 robots nuevos. Los datos están en `sim/comparacion_centro.json` y `sim/comparacion_cola.json`.

## Límites

- Son simulaciones; no hay ningún robot armado.
- El margen influye: el de la cola necesitó bajar más su velocidad (de 12 a 30 %) para no fallar; el del centro, 3 % como máximo. Antes de ese margen, la cola también era más lenta sin turbina (40.1 contra 33.8 s) y al 50 % (34.0 contra 31.2 s).
- No se simula el vacío bajo el faldón, solo el empuje de la turbina (2.1 N supuestos). Un vacío fuerte en la cola levantaría aún más la nariz.
- Hoy la turbina debe quedarse al 50 % por la corriente del conector XT30.
