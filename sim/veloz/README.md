# Simulación del robot veloz

## En proceso: 8 sensores y giroscopio

**Sin terminar.** La lista de compra y el modelo 3D todavía muestran la barra de 16 sensores y la Teensy.

El robot pasa a una sola fila de 8 sensores, Black Pill y giroscopio MPU-6050, sin memoria ni encoders. "Mal día" es llanta sucia, batería baja, turbina floja y más ruido.

| Robot | Pista de la foto | Terminan | En mal día |
|---|---|---|---|
| 16 sensores, control anterior | 18.4 s | 100 de 100 | **70 de 100** |
| 8 sensores a 100 mm del eje, giroscopio | 18.4 s | 100 de 100 | 89 de 100 |
| 8 sensores a 116 mm | 17.2 s | 100 de 100 | 94 de 100 |
| 8 sensores a 130 mm | 16.6 s | 100 de 100 | 97 de 100 |

- Son 100 vueltas por caso; falta repetir con 1000 y con pistas al azar. Siguen en prueba 150, 170 y 190 mm.
- Los de 8 sensores suponen 221 g y motores a 7.2 V (son de 6 V, así que se gastan más rápido). El de 16 iba a 6 V y 247 g: la mejora no viene solo del control.
- `firmware/blackpill/` no se ha compilado ni probado, y falta generar su `parametros.h`.

## Versión actual: sin memoria ni encoders

El robot solo reacciona a sus sensores, así que sirve para pistas que nunca ha visto.

| Robot | Pista de la foto (21.7 m) | Terminan | Pista difícil (23.9 m) | 30 pistas al azar |
|---|---|---|---|---|
| Anterior (llanta de 7 mm) | 23.2 s | 974 de 1000 | 24.4 s | 596 de 600 |
| Veloz, llanta de 20 mm | 18.4 s | 1000 de 1000 | 19.6 s | 600 de 600 |
| **Veloz, llanta de 40 mm** | **18.4 s** | 1000 de 1000 | 19.6 s | 600 de 600 |

- **Pista de la foto:** tres cruces y dos tramos punteados con huecos de 9 y 11 cm. Se corrigió la perspectiva sobre una lona **supuesta** de 3.60 × 2.40 m.
- **Cruces:** si aparece una franja más ancha que la línea, el robot sigue como iba.
- **Punteadas:** si pierde la línea estando centrado, sigue derecho hasta 0.25 s. Por eso ahora tarda 0.25 s en parar si se queda sin línea (antes 0.15 s).
- **Límite:** un hueco dentro de una curva cerrada no está probado.
- **Ajuste:** `correr_azar.sh` usa la foto, la pista difícil y 4 al azar. Después se bajó 10 % la velocidad en rectas (`v_recta`), porque algunos se salían al entrar al punteado de abajo; ese paso no está en el programa.
- **Carrera en 3D:** <https://claude.ai/artifact/HeeGrdxsTf5qrNU1B6k1C6> (privada), o abrir `resultados/carrera.html` con internet.
- **Modelo 3D:** la pestaña "Pista con cruces" usa un control más sencillo a 0.7 m/s y se corta a los 30 s. No sirve para medir tiempos.
- **Supuestos sin medir:** agarre 0.9, succión de 220 g, par de los motores y ruido. No hay firmware para la tarjeta de este robot todavía.

## Referencia: con memoria de pista (necesita encoders)

Medido con la versión anterior del control.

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
- **Supuestos sin medir:** agarre, succión, par de los motores y ruido.

`correr.sh` busca de nuevo los parámetros con `sim/top.py`. Ese programa además baja la velocidad si algún robot falla, y por eso reporta tiempos más lentos (19 s). Los parámetros de la tabla están en `resultados/resultados.json`.
