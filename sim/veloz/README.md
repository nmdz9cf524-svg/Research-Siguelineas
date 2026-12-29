# Simulación de los robots A y B

**Todo esto es simulación. Ningún robot se ha construido ni medido.**

> **No cargar el programa en la tarjeta todavía.** Pasa las pruebas en computadora (`firmware/prueba_pc`), pero nunca ha corrido en una tarjeta real. Alguien con experiencia debe revisarlo antes. Las pruebas pueden no detectar errores.

Los dos usan una regleta de 16 sensores, giroscopio BMI270 y la corriente de los motores para calcular la velocidad. **Sin memoria de pista, sin encoders y sin sensor de batería.**

## Resultados

> Los resultados del robot B son con su forma nueva, de 287 g con cables. La anterior pesaba menos y rendía un poco más: 1732 de 2000 en 18.3 s. El peso extra es de la rejilla, la tapa de la batería, el fusible y otras piezas que faltaba contar.

La mitad de las vueltas son en "mal día": llanta sucia, batería baja, turbina floja y más ruido. El tiempo es el promedio de las vueltas terminadas.

| Prueba | Robot A | Robot B |
|---|---|---|
| **La más complicada:** figuras que se rodean y que estorban, tramos blancos, punteadas y cruces | **1604 de 2000** (80 %), 22.3 s | **1689 de 2000** (84 %), 18.6 s |
| Pista de la foto: cruces y punteadas | 498 de 500, 19.4 s | 498 de 500, 16.3 s |
| Pista difícil | 500 de 500, 20.1 s | 500 de 500, 17.7 s |
| Pistas al azar, con huecos cerca de curvas | 134 de 160 | 140 de 160 |

**Ninguno llegó a 2000 de 2000.** Las 500 pistas del examen no se usaron para afinar.

### Cuándo se anula una vuelta

- La nariz se aleja más de 20 cm de la línea.
- Ninguna parte del centro del robot, de la nariz al eje, queda a menos de 6 cm del trazo.
- El robot se detiene o pasan 60 s.

Con 15 cm en vez de 20 terminan menos: A 260 de 400 (65 %) y B 252 de 400 (63 %). Con ese límite conviene usar en el B los ajustes `ajustes_robot_b_15cm.json`: 288 de 400 (72 %) en 18.8 s. Hay que fijarse en este límite al escribir el reglamento.

### Si la turbina jala menos

160 vueltas por caso, en 40 pistas complicadas nuevas:

| Robot | Succión real | Termina | Tiempo |
|---|---|---|---|
| B | 500 g | 130 | 18.6 s |
| B | 425 g | 133 | 18.9 s |
| B | 350 g | 133 | 19.1 s |
| B | 220 g | 106 | 19.8 s |
| A | 286 g | 124 | 22.2 s |
| A | 220 g | 128 | 22.3 s |
| A | 154 g | 122 | 22.4 s |
| A | 110 g | 108 | 22.7 s |

La ventaja del B viene sobre todo de sus motores a 11.1 V. Diferencias de 5 o menos vueltas pueden ser casualidad.

## Lo que todavía falla

- **Curva cerrada seguida de una figura:** el A se abre en la curva y llega chueco. Es su falla más común.
- **Figura rellena pegada a un lado de la línea:** a veces jala al robot hacia ella.
- **Círculos chicos**, si llega chueco después de una curva.
- **Dos trampas a menos de 10 cm** una de otra.
- A veces se queda dando vueltas a un cuadrado o círculo.

## Sin medir

Agarre de la llanta (0.9 supuesto), succión, par de los motores a 7.4 V, resistencia de los motores, ruido de la corriente y vibración sobre el acelerómetro. Si cambian, hay que ajustar de nuevo.

Si el robot no ve nada, se detiene a los 0.5 s.

## Archivos

| Archivo | Qué es |
|---|---|
| `firmware/core/` | El control, igual en el simulador y en la tarjeta |
| `firmware/blackpill/` | Programa de la Black Pill |
| `firmware/robot_a/`, `firmware/robot_b/` | Valores de cada robot. **No intercambiarlos** |
| `resultados/ajustes_robot_a.json`, `ajustes_robot_b.json` | Los ajustes examinados |
| `resultados/ajustes_robot_b_15cm.json` | Ajustes del B si la vuelta se anula a los 15 cm |
| `resultados/validacion_robot_a.txt`, `validacion_robot_b.txt` | Resultados completos |
| `resultados/carrera.html` | Carrera en 3D y comparación (necesita internet). También [en línea](https://claude.ai/artifact/HeeGrdxsTf5qrNU1B6k1C6), privada |

## Repetir las pruebas

```
cd sim
python3 validar_todo.py a ../resultados/ajustes_robot_a.json todo 1200 1700 2   # 2000 vueltas
python3 validar_todo.py a ../resultados/ajustes_robot_a.json foto,dificil 3000 3250 1
X=-DSALIDA=0.15 python3 validar_todo.py a ../resultados/ajustes_robot_a.json todo 1200 1300 2
../firmware/prueba_pc/correr.sh                                                 # programa del robot en la computadora
```
