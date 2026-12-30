# Módulo de inicio infrarrojo (JSumo MicroStart)

Lo usa el robot [B2-14K](modelo_3d_robot_b2_14k/). Consulta: 30 de diciembre de 2026.

Es el [módulo que vende E-Robots](https://e-robots.com.mx/producto/modulo-de-inicio/) en $280 MXN. La tienda lo marca como JSumo y coincide en fotos y medidas con el [MicroStart](https://www.jsumo.com/microstart-sumo-minisumo-robot-start-module). Datos del [manual del fabricante (PDF, inglés)](https://jsumo.com/Data/EditorFiles/additional/microstart-eng.pdf).

| | |
|---|---|
| Voltaje y corriente | 3.3 a 5 V, 3 mA |
| Tamaño y peso | 12.6 × 15.4 × 8 mm, 2 g. La versión de 2026 mide 12.1 × 14.3 mm |
| Salida | Digital: **0 V detenido, sube al iniciar**. Resistencia de 1 k en serie |
| Control | **Sony.** E-Robots dice que sirve cualquiera de TV; el fabricante solo asegura los Sony. JSumo vende [uno](https://www.jsumo.com/sony-remote-for-microstart-start-module) en US$5.95 más envío |
| De fábrica | Botón 1 desbloquear, 2 iniciar, 3 detener |

## Conexión

| Módulo | Black Pill |
|---|---|
| **+** | **PB15** (no a 3.3 V) |
| GND | GND |
| **S** (señal) | PB13 |

**Por qué el positivo va a un pin.** El manual dice que después de detener hay que quitarle y regresarle la corriente. Como gasta 3 mA, un pin alcanza, y el botón del robot lo reinicia sin desconectar la batería.

## Qué hace en cada momento

| Botón del control | Señal | LED |
|---|---|---|
| Nada | 0 | Apagados |
| Desbloquear | 0 | Rojo |
| Iniciar | **1** | Azul |
| Detener | 0 | Los dos parpadean |

Las versiones nuevas traen un LED verde: si se queda prendido, hay interferencia.

## Grabar otros botones

1. Botón blanco 1 segundo: los LED parpadean lento 3 veces.
2. Presionar el botón para desbloquear. Esperar 1 o 2 segundos.
3. Presionar el de iniciar. Esperar igual.
4. Presionar el de detener. Los LED parpadean rápido 4 veces.

Se guarda aunque se apague. Probar siempre después: puede grabar un reflejo.

## Interferencia

El sol, los focos halógenos y los sensores infrarrojos de otros robots lo pueden cegar. El fabricante pide **forrar los costados con cinta** y dejar abierta solo la parte de arriba. Nuestra regleta también usa infrarrojo: probar el paro con la regleta encendida.

**Si algo lo ciega, no recibe "detener".** Por eso el robot conserva el paro por Bluetooth.

## Prueba antes de conectar la turbina

Con [`prueba.ino`](../sim/veloz/firmware/prueba/prueba.ino): la letra `m` dice 1 o 0 y la `n` reinicia el módulo. Con el cable S suelto debe decir 0.

## Videos

El fabricante enlaza tres en YouTube ([1](https://www.youtube.com/watch?v=J1liSEkVleA), [2](https://www.youtube.com/watch?v=Flb-zMf609k), [3](https://www.youtube.com/watch?v=yb8Buvjdq7s)) y [uno en Instagram](https://www.instagram.com/reel/DgIvnQKRx7O/). **No se revisaron**: esta guía sale solo del manual, la página y las fotos.
