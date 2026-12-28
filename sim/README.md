# Pista difícil y simulador

![Vuelta con memoria: azul lento, rojo rápido](pistas/vuelta.svg)

Pista cerrada de 23.9 m en 3.6 × 2.4 m, con línea negra de 19 mm sobre blanco: horquillas, zigzag, serpentina y chicana. Radio mínimo de 10 cm, al menos 20 cm entre tramos y 20 cm al borde. `pistas/pista_dificil.svg` está a escala 1:1 para imprimir en lona.

## Resultados

Turbina al centro, 1000 robots simulados por versión. Cada uno cambia agarre, par, peso, fuerza de la turbina y ruido de los sensores.

| Versión | Terminan | Vuelta promedio | Peor vuelta |
|---|---|---|---|
| Con memoria de pista, turbina 100 % (necesita encoders) | 1000 | 22.0 s | 22.4 s |
| Sin memoria, turbina 100 % | 1000 | 26.8 s | 27.9 s |
| Sin memoria, turbina 50 % (**la del programa del robot**) | 1000 | 31.7 s | 32.6 s |
| Sin memoria, sin turbina | 1000 | 34.2 s | 37.2 s |

- Con memoria, 1 de los 1000 se separó 38 mm de la línea por un momento, más que el último sensor (33 mm), y la recuperó. Por eso `probar.py` termina con aviso.
- La vuelta con memoria se cuenta después de una vuelta lenta de reconocimiento de unos 35 s.
- Son los mejores tiempos que encontró la búsqueda con ese margen, no un óptimo demostrado.
- En un segundo simulador (página del modelo 3D), un control sin memoria parecido, con la turbina a 100 %, terminó en 26.9 s.

**Nada de esto está medido en un robot real.** Supuestos principales: fricción de llanta 0.9, 2.1 N de la turbina a tope (sin contar vacío bajo el faldón), chasis macizo (278 g), par de motor 0.022 N·m, o 0.0167 en el de eje extendido. El modelo no incluye topes, baches ni caída de voltaje.

## Usar

Requiere Python 3 con numpy y gcc.

```
python3 pista.py                 # genera y revisa la pista
python3 probar.py                # prueba de 1000 robots
python3 optimizar.py reactivo    # vuelve a buscar parámetros
python3 exportar.py              # pasa los parámetros al programa del robot
```

El control está en `../firmware/core/` y es el mismo archivo en el simulador y en el robot.

## Programa del robot

`../firmware/blackpill/` es para la Black Pill con el núcleo Arduino STM32duino. Copiar ahí los dos archivos de `../firmware/core/`. Revisé su sintaxis, pero **no está compilado para la tarjeta ni probado en hardware**.

1. Primero con las ruedas al aire y la turbina desconectada.
2. Confirmar que PA0 es el sensor del extremo izquierdo y PA7 el derecho. Si están al revés, el robot se aleja de la línea.
3. La turbina está limitada al 50 % para no pasar la corriente del conector XT30.
4. Tener a la mano la llave roja y el paro por Bluetooth.
