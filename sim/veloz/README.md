# Simulación de los robots A, B1, B2, B2-14K, B2-E y Siguetetas

**Todo esto es simulación. Ningún robot se ha construido ni medido.**

> **No cargar el programa en la tarjeta todavía.** Pasa las pruebas en computadora (`firmware/prueba_pc`), pero nunca ha corrido en una tarjeta real. Alguien con experiencia debe revisarlo antes. Las pruebas pueden no detectar errores.

Todos usan una regleta de 16 sensores, giroscopio BMI270 y la corriente de los motores para calcular la velocidad. **Sin memoria de pista, sin encoders y sin sensor de batería.**

- **A:** 220 g de succión, Silverback a 7.4 V.
- **B1:** 500 g de succión, Silverback a 11.1 V, 268 g con cables.
- **B2:** 500 g de succión, Pololu 10:1 de 6 V limitados a 7.4 V, 229 g con cables.
- **B2-14K:** el B2 con turbina de 14,000 KV y batería 2S. Unos 200 g de succión, motores a 6.8 V, 206 g con cables (219 g en el examen). Arranca con [control infrarrojo](../../hardware/modulo_inicio.md).
- **B2-E:** el B2-14K con motores 1020 de 7.4 V y engranes 6.6:1. Corriente limitada a 2.4 A por motor, 222 g con cables. [Modelo](../../hardware/modelo_3d_robot_b2_e/).
- **Siguetetas:** motores JSumo ProFast, regleta XLINE 16 y turbina de 14,000 KV con batería 2S. 258 g con cables. **Solo para pista común.** [Modelo](../../hardware/modelo_3d_siguetetas/).

## Siguetetas, pista común

El programa trae dos juegos de ajustes. Se elige con `PISTA_ABIERTA` en [`parametros.h`](firmware/robot_siguetetas/parametros.h).

| Pista | Ajuste | Terminadas | Tiempo | Versión anterior |
|---|---|---|---|---|
| 500 al azar, curvas de 15 a 40 cm | normal (`0`) | **1000 de 1000** | **6.7 s** | 7.0 s, 999 |
| La de 15.65 m, con una curva de 15 cm | normal (`0`) | **1000 de 1000** | **10.2 s** | 10.65 s, 998 |
| 500 abiertas de unos 18 m, curvas de 40 a 60 cm | abierta (`1`) | 999 de 1000 | **9.0 s** | 11.7 s, 200 de 200 |

**Pista acotada del equipo** (`PISTA_EQUIPO` en `1`): 9.7 s, 1989 de 2000 vueltas. [Informe, límites y sensibilidad](pista_equipo/).

**Nunca usar el ajuste abierto en una pista común:** solo terminó 17 de 200. Úsenlo solo si todas las curvas tienen 40 cm de radio o más.

La mitad de las vueltas son "malos días": llanta sucia, menos succión y más ruido.

**Qué cambió:** ruedas a 185 mm entre centros en vez de 135, turbina a 7.4 V en vez de 7.0, motores hasta 7.4 V en vez de 6.8 y ajustes nuevos. Las piezas compradas son las mismas.

**Qué lo limita:** fuerza para girar y agarre, no las revoluciones. El tope es de 1.71 m/s en la pista común y 2.28 en la abierta. Con 1.76 m/s en la pista común terminó 1984 de 2000.

**El torque y la succión son supuestos.** Con otros valores, sin cambiar los ajustes de la pista común:

| Si en realidad… | Terminadas |
|---|---|
| el torque es 15 % menor | 298 de 300 |
| el torque es 16 % mayor | 300 de 300 |
| la succión es 30 % menor | 297 de 300 |
| la succión es la mitad | 285 de 300 |

Si la succión real sale baja, reducir `v_max`. No sirve para pistas con figuras, tramos punteados o colores al revés.

## Resultados

Los demás robots, en la pista complicada.

La mitad de las vueltas son en "mal día": llanta sucia, batería baja, turbina floja y más ruido. El tiempo es el promedio de las vueltas terminadas.

| Prueba | Robot A | Robot B1 | Robot B2 | Robot B2-14K | Robot B2-E |
|---|---|---|---|---|---|
| **La más complicada:** figuras que se rodean y que estorban, tramos blancos, punteadas y cruces | **1604 de 2000** (80 %), 22.3 s | **1706 de 2000** (85 %), 17.9 s | **1723 de 2000** (86 %), 17.1 s | **1769 de 2000 (88 %)**, 20.9 s | **1769 de 2000 (88 %)**, 21.5 s |
| Pista de la foto: cruces y punteadas | 498 de 500, 19.4 s | 500 de 500, 15.7 s | 500 de 500, 15.0 s | 499 de 500, 18.8 s | 499 de 500, 19.1 s |
| Pista difícil | 500 de 500, 20.1 s | 500 de 500, 16.9 s | 500 de 500, 16.0 s | 500 de 500, 20.3 s | 500 de 500, 20.3 s |
| Pistas al azar, con huecos cerca de curvas | 134 de 160 | 136 de 160 | 126 de 160 | 127 de 160 | 122 de 160 |

**Ninguno llegó a 2000 de 2000.** Las 500 pistas del examen no se usaron para afinar.

**El examen se hizo con un patín en la nariz.** Esto vale para B1 y B2; el del B2-14K ya es con rueda loca. Los robots ahora llevan rueda loca, que pesa 4.5 g más. En una comparación con las mismas 100 pistas complicadas (400 vueltas), con rueda loca el B1 terminó 343 en 18.1 s y el B2 345 en 17.4 s; con patín, 349 en 17.8 s y 351 en 17.0 s. El examen completo no se repitió.

Después se corrigió la jaula de la turbina, que subió unos gramos el peso y la altura. En 160 vueltas el B1 terminó 139 en 18.2 s y el B2 132 en 17.5 s.

El B2-14K después cambió la llave de corte por un módulo infrarrojo y bajó 13 g. En 160 vueltas de esa pista terminó 141 en 21.0 s: igual que en el examen, dentro del azar.

**El B2-14K falla menos, pero tarda casi 4 s más que el B2.** Se le supone menos succión y, con 2S, sus motores reciben menos voltaje; por eso su programa va más despacio. Con más succión y el mismo programa no fue más rápido: habría que afinarlo de nuevo. Según la ficha, su turbina empuja casi lo mismo que la del B2 (215 contra 220 g), así que falta medir la succión de las dos.

**El B2-E empata con el B2-14K y tarda 0.7 s más.** Es más rápido en rectas, pero la pista se decide en las curvas, donde manda el agarre, y pesa 16 g más. Su torque es estimado: el vendedor no lo publica. En el examen se usó la resistencia típica que calculé, no el peor caso.

El B anterior pesaba 287 g con cables: 1689 de 2000 en 18.6 s.

### Cuándo se anula una vuelta

- La nariz se aleja más de 20 cm de la línea.
- Ninguna parte del centro del robot, de la nariz al eje, queda a menos de 6 cm del trazo.
- El robot se detiene o pasan 60 s.

Con 15 cm en vez de 20 terminan menos: A 260 de 400 (65 %), B1 300 de 400 (75 %) en 17.7 s, B2 218 de 400 (54 %) en 16.9 s y B2-14K 353 de 400 (88 %) en 20.8 s. Con los ajustes `ajustes_robot_b_15cm.json`: B1 326 de 400 (82 %) en 18.0 s y B2 304 de 400 (76 %) en 17.2 s. Hay que fijarse en este límite al escribir el reglamento.

### Si la turbina jala menos

160 vueltas por caso, en 40 pistas complicadas. Las del A son otras pistas, así que no se comparan vuelta por vuelta con los B:

| Robot | Succión real | Termina | Tiempo |
|---|---|---|---|
| B1 | 500 g | 131 | 17.7 s |
| B1 | 350 g | 134 | 17.9 s |
| B1 | 220 g | 132 | 18.6 s |
| B2 | 500 g | 138 | 16.9 s |
| B2 | 350 g | 133 | 17.2 s |
| B2 | 220 g | 113 | 18.2 s |
| B2-14K | 490 g | 140 | 20.6 s |
| B2-14K | 200 g | 151 | 20.8 s |
| B2-14K | 140 g | 141 | 21.3 s |
| B2-14K | 100 g | 128 | 21.9 s |
| A | 220 g | 128 | 22.3 s |
| A | 154 g | 122 | 22.4 s |
| A | 110 g | 108 | 22.7 s |

La rejilla nueva deja libre 61 % del orificio, así que conviene medir la succión real. Diferencias de 5 o menos vueltas pueden ser casualidad.

## Lo que todavía falla

- **Curva cerrada seguida de una figura:** el A se abre en la curva y llega chueco. Es su falla más común.
- **Figura rellena pegada a un lado de la línea:** a veces jala al robot hacia ella.
- **Círculos chicos**, si llega chueco después de una curva.
- **Dos trampas a menos de 10 cm** una de otra.
- A veces se queda dando vueltas a un cuadrado o círculo.

## Sin medir

Agarre de la llanta (0.9 supuesto), succión, par de los motores a 7.4 V, resistencia de los motores, ruido de la corriente y vibración sobre el acelerómetro. Si cambian, hay que ajustar de nuevo.

Si el robot no ve nada, se detiene a los 0.5 s. Si una llanta se atora, a los 0.8 s.

## Archivos

| Archivo | Qué es |
|---|---|
| `firmware/core/` | El control, igual en el simulador y en la tarjeta |
| `firmware/blackpill/` | Programa de la Black Pill |
| `firmware/robot_a/`, `robot_b1/`, `robot_b2/`, `robot_b2_14k/`, `robot_b2_e/`, `robot_siguetetas/` | Valores de cada robot. **No intercambiarlos** |
| `resultados/ajustes_robot_a.json`, `ajustes_robot_b1.json`, `ajustes_robot_b2.json` | Los ajustes examinados. B1 y B2 usan los mismos: afinarlos por separado no mejoró |
| `resultados/ajustes_robot_b2_14k.json` | Los del B2-14K, afinados aparte |
| `resultados/ajustes_robot_b2_e.json` | Los del B2-E, afinados aparte |
| `resultados/ajustes_robot_siguetetas.json`, `ajustes_robot_siguetetas_abierta.json`, `validacion_robot_siguetetas.txt` | Ajustes y examen del Siguetetas |
| `resultados/ajustes_robot_b_15cm.json` | Otros ajustes para B1 y B2 si la vuelta se anula a los 15 cm |
| `resultados/validacion_robot_a.txt`, `validacion_robot_b1.txt`, `validacion_robot_b2.txt`, `validacion_robot_b2_14k.txt`, `validacion_robot_b2_e.txt` | Resultados completos |
| `resultados/carrera.html` | Carrera en 3D de B1, B2 y B2-14K, y comparación (necesita internet). También [en línea](https://claude.ai/artifact/HeeGrdxsTf5qrNU1B6k1C6), privada |

## Repetir las pruebas

```
cd sim
python3 validar_todo.py a ../resultados/ajustes_robot_a.json todo 1200 1700 2   # 2000 vueltas
python3 validar_todo.py a ../resultados/ajustes_robot_a.json foto,dificil 3000 3250 1
X=-DSALIDA=0.15 python3 validar_todo.py a ../resultados/ajustes_robot_a.json todo 1200 1300 2
../firmware/prueba_pc/correr.sh                                                 # programa del robot en la computadora
```
