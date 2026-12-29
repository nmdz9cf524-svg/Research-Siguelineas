# Simulación del robot veloz

**Todo esto es simulación. El robot no se ha construido.**

> **En proceso, sin validar.** El programa actual es para los robots A y B: regleta de 16 sensores, BMI270 (giroscopio y acelerómetro) y corriente de los motores. Todavía falla parte de las vueltas con figuras sobre la línea. Pasa las pruebas de `firmware/prueba_pc`, pero **no cargarlo en la tarjeta**. Las tablas de abajo son de una versión anterior, de 8 sensores (commit `ba5016b`), y se van a reemplazar.
>
> Cambió un límite de paro: si el robot no ve nada, ahora se detiene a los 0.5 s y no a los 0.3 s, porque necesita ese tiempo para regresar a buscar la línea.

## Versión anterior: 8 sensores y giroscopio

Una fila de 8 sensores, Black Pill y giroscopio MPU-6050. Sin memoria de pista ni encoders: solo reacciona a lo que ve. "Mal día" es llanta sucia, batería baja, turbina floja y más ruido.

| Prueba | Terminan | Tiempo | En mal día |
|---|---|---|---|
| Pista de la foto (3 cruces, 2 punteadas, 21.7 m) | 1000 de 1000 | 17.2 s | 499 de 500, 18.4 s |
| Pista difícil (23.9 m) | 500 de 500 | 18.9 s | 500 de 500, 19.9 s |
| Pistas al azar que nunca vio, huecos lejos de curvas | 160 de 160 | 1.27 m/s | 160 de 160 |
| Pistas al azar, con huecos a menos de 10 cm de una curva o cruzados por otra línea | 149 de 160 | 1.27 m/s | 152 de 160 |
| Foto con tramos blancos que empiezan y acaban en recta | 397 de 400 | 17.3 s | 397 de 400, 18.4 s |
| Foto con tramos blancos en **cualquier** punto | **113 de 200** | 17.3 s | **127 de 200** |

- **Tramos blancos:** borde negro a los lados y línea blanca en medio. El robot busca las dos orillas y sigue lo blanco; al volver la línea negra, cambia de nuevo. Se probaron bordes de 10 a 50 mm, en la misma pista con cruces y punteadas.
- **Límite de los tramos blancos:** si el cambio de color cae dentro de una horquilla o del zigzag cerrado, falla cerca de 4 de cada 10 veces. Ir más lento no lo arregla.
- **Cruces:** si aparece una franja más ancha que la línea, sigue como iba.
- **Punteadas:** si pierde la línea estando centrado, sigue derecho.
- **Se detiene** si pasa 25 cm sin reconocer una línea.
- **Turbina floja:** con 30 % de la succión terminó 80 de 80, en unos 19 s. Sin succión, solo 33 de 80 a toda velocidad. Con 2.8 veces la succión prevista no terminó ninguna. Hay que medirla y reajustar.
- **Supuestos sin medir:** agarre 0.9, succión de 220 g, par de los motores y ruido. Los motores son de 6 V y van a 7.2 V: se gastan más rápido.
- **Carrera en 3D:** <https://claude.ai/artifact/HeeGrdxsTf5qrNU1B6k1C6> (privada), o abrir `resultados/carrera.html` con internet. En esa pista el robot anterior tarda 23.4 s y el nuevo 17.2 s.
- **Modelo 3D:** la pestaña "Pista con cruces" usa un control más sencillo, va a 0.8 m/s como máximo, se corta a los 30 s y no trae tramos blancos. No sirve para medir tiempos.

### Repetir las pruebas

```
PARTE=1 ./validar.sh resultados/ajustes_veloz.json   # foto y difícil
PARTE=2 ./validar.sh resultados/ajustes_veloz.json   # pistas al azar
PARTE=3 ./validar.sh resultados/ajustes_veloz.json   # tramos blancos
firmware/prueba_pc/correr.sh                         # programa del robot, en la computadora
```

El resultado guardado está en `resultados/validacion_veloz.txt`. `ajustes_veloz_rapido.json` baja a 16.6 s, pero en mal día solo termina 331 de 400: no conviene.

`firmware/blackpill/` es el programa para la tarjeta. Pasó pruebas en computadora con piezas simuladas; **no se ha probado en la tarjeta real**.

## Versión anterior: 16 sensores, sin giroscopio

El robot solo reacciona a sus sensores, así que sirve para pistas que nunca ha visto.

| Robot | Pista de la foto (21.7 m) | Terminan | Pista difícil (23.9 m) | 30 pistas al azar |
|---|---|---|---|---|
| Anterior (llanta de 7 mm) | 23.2 s | 974 de 1000 | 24.4 s | 596 de 600 |
| Veloz, llanta de 20 mm | 18.4 s | 1000 de 1000 | 19.6 s | 600 de 600 |
| Veloz, llanta de 40 mm | 18.4 s | 1000 de 1000 | 19.6 s | 600 de 600 |

- **Pista de la foto:** tres cruces y dos tramos punteados con huecos de 9 y 11 cm. Se corrigió la perspectiva sobre una lona **supuesta** de 3.60 × 2.40 m.
- **Cruces:** si aparece una franja más ancha que la línea, el robot sigue como iba.
- **Punteadas:** si pierde la línea estando centrado, sigue derecho hasta 0.25 s. Por eso ahora tarda 0.25 s en parar si se queda sin línea (antes 0.15 s).
- **Límite:** un hueco dentro de una curva cerrada no está probado.
- **Ajuste:** `correr_azar.sh` (solo para esta versión) usa la foto, la pista difícil y 4 al azar. Después se bajó 10 % la velocidad en rectas (`v_recta`), porque algunos se salían al entrar al punteado de abajo; ese paso no está en el programa.
- **Supuestos sin medir:** agarre 0.9, succión de 220 g, par de los motores y ruido.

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
