# Simulación del robot veloz

Pista difícil de 24 m, vuelta rápida con memoria, 1000 robots distintos por caso.

| Caso | Agarre | Succión | Completan | Promedio | Peor |
|---|---|---|---|---|---|
| Robot anterior (llanta de 7 mm) | 0.9 | 214 g | 1000 | 19.18 s | 19.62 s |
| Llanta de 20 mm de largo | 0.9 | 220 g | 977 | 15.61 s | 17.51 s |
| **Llanta de 40 mm de largo** | 0.9 | 220 g | 986 | **15.64 s** | 17.19 s |
| Llanta de 40 mm | 1.3 | 220 g | 944 | 14.42 s | 15.40 s |
| Llanta de 40 mm | 0.9 | 610 g | 1000 | 14.25 s | 15.53 s |

- **No llega a la mitad del tiempo** (unos 11 s). Gana cerca de 18 %.
- **20 contra 40 mm:** el mismo tiempo. La de 40 mm falla un poco menos, pero la diferencia es pequeña.
- **Las fallas** no bajan al correr más lento: casi todas vienen de la vuelta de aprendizaje, que hay que mejorar.
- **Ver la carrera en 3D:** <https://claude.ai/artifact/HeeGrdxsTf5qrNU1B6k1C6> (privada), o descargar y abrir `resultados/carrera.html` en un navegador con internet.
- **Modelo 3D:** su pestaña "Pista difícil" usa un control más sencillo y un tope de 30 s: va más lento y se detiene cerca del final, sin cerrar la vuelta. No sirve para medir tiempos.
- **Supuestos sin medir:** agarre, succión, par de los motores y ruido.

`correr.sh` busca de nuevo los parámetros con `sim/top.py`. Ese programa además baja la velocidad si algún robot falla, y por eso reporta tiempos más lentos (19 s). Los parámetros de la tabla están en `resultados/resultados.json`.
