# Contexto técnico de Siguetetas

Punto de partida obligatorio de la siguiente sesión. Fecha: 1 de enero de 2027 (UTC). Rama: `claude/beautiful-babbage-2cflke`, que parte de `claude/intelligent-lamport-fhdg29`. La sección 0 describe el **diseño vigente (V5)**; la 0-B, una propuesta descartada; las secciones 1 a 14, el **diseño original**.

**Nada se ha construido ni medido.** No existe ningún resultado experimental. Todo tiempo de vuelta de este documento es simulado.

Etiquetas: **[C]** comprobado en archivos, CAD u hoja del fabricante · **[S]** resultado de simulación · **[E]** estimación calculada · **[H]** hipótesis sin medir.

## Lo más importante

1. El mejor tiempo publicado es **9.5 s** en la pista del equipo (13.74 m) [S]. **No es confiable como predicción.** Depende de valores que nadie midió.
2. Con valores más realistas de rotor, motor y batería [E/H] la vuelta sube a unos **11 s**, con 376 a 377 de 400 vueltas. Reajustar el control casi no lo recuperó.
3. La **inercia del rotor** (`J_RUEDA`) es la incógnita que más pesa. El valor actual se heredó de otro motor.
4. El "límite teórico" de 9.2 s que dan `informe.html` y el README **está mal planteado**: no es un límite (sección 9).
5. Antes de seguir optimizando conviene **medir**: inercia, torque, agarre, succión, batería y separación de sensores.

## 0. Diseño vigente: Siguetetas V5, la PCB es el chasis (1 de enero de 2027)

**Qué es.** Rediseño mecánico con **exactamente los componentes originales**. La PCB personalizada es el chasis y las ruedas se hacen en casa. Detalle, tablas e imágenes: `hardware/modelo_3d_siguetetas_v3/README.md`. Iteraciones y variantes: `REGISTRO.md` de esa carpeta.

| | Original | V5 |
|---|---|---|
| Peso para correr, con 8 g supuestos de cables [C, H] | 258.5 g | **206.3 g** |
| Centro de gravedad, adelante del eje / alto [C] | 23.1 / 13.7 mm | 15.8 / 12.9 mm |
| Inercia de giro [C] | 0.00127 kg·m² | **0.00085 kg·m²** |
| Vuelta normal, 500 simuladas [S] | 10.58 s, 493 | **9.32 s, 500** |
| Día difícil [S] | 11.41 s, 489 | **10.18 s, 500** |
| Peor factor de la placa ante 20 N [S] | no calculado | 3.4 |
| Primeras vibraciones, robot suelto y todos los pesos [S] | no calculadas | 36, 37 y 69 Hz |

**Decisiones del usuario, fijas:** no tocar componentes (motores ProFast, XLINE 16 V2, rueda loca, HC-05, regulador, fusibles, todo igual); la PCB personalizada es el chasis; las ruedas las fabrica el equipo; CAD, pruebas y simulaciones van en el artefacto.

**Ruedas:** núcleo de PETG, 2.2 mm de silicón espumado (Soma Foama 15) y piel de 0.8 mm (Dragon Skin 10 NV). 5.5 g cada una. Agarre **sin medir** [H].

**Qué falta:** la placa ya tiene todas sus pistas, pero nadie la ha revisado. Antes de pedirla hay que medir motores, regleta, turbina y módulos. Estado y pendientes al día: `CONTINUACION_PROYECTO.md`. Orden exacto en la sección 10 del README.

**Siguiente paso exacto:** medir con calibrador los barrenos y pines de la regleta y la caja del motor; corregir `tab_pitch` en `sensor.part.txt` y `box` en `abrazadera.part.txt`; regenerar STEP y placa; correr `analisis/verificar.py`.

| Ruta | Contenido |
|---|---|
| `hardware/modelo_3d_siguetetas_v3/fuente/` | CAD editable, pruebas y pestañas del artefacto |
| `hardware/modelo_3d_siguetetas_v3/placa/` | KiCad 7, panel, DXF, Gerber con pistas y los scripts que los generan del CAD |
| `hardware/modelo_3d_siguetetas_v3/analisis/` | Elementos finitos, masas y verificación |
| `sim/veloz/ultraligero/` | Simulación: diseño `siguetetas_v5.json`, ajustes, examen, maniobras y sensibilidad |
| `sim/veloz/firmware/robot_siguetetas_v5/parametros.h` | Programa de la tarjeta, **solo pista del equipo** |
| `hardware/modelo_3d_siguetetas/` | Diseño original, sin tocar: es el respaldo |

## 0-B. Propuesta descartada: ultraligero con otros componentes

**Descartada por el usuario: cambiaba componentes ya elegidos.** Se guarda como historia y por sus cálculos. Fue un rediseño mecánico completo. README con imágenes y tablas: `hardware/modelo_3d_siguetetas_ul/README.md`.

| Parámetro | Diseño anterior | Nuevo diseño |
|---|---|---|
| Peso total en CAD, sin alarma ni cables [C, E] | 250 g | **159 g** |
| Peso en la simulación, con 8 g de cables [H] | 258.5 g | **167 g** |
| Peso del chasis [C] | 43 g | **19 g** |
| Peso de soportes [C] | 22 g | **13 g** |
| Peso de tornillería y amarres [C] | 5.6 g | **0.9 g** |
| Centro de gravedad, adelante del eje / alto | 23.1 / 13.7 mm | 31.9 / 13.6 mm |
| Inercia de giro | 0.00127 kg·m² | **0.00075 kg·m²** |
| Materiales | ABS, PETG, FR4 0.8, carbono, aluminio | PETG, ABS en la jaula, FR4 0.6, carbono, nylon, PTFE |
| Número de piezas en el CAD | 72 | **49** |
| Vuelta normal, mismos supuestos [S] | 10.58 s, 493/500 | **8.83 s, 500/500** |
| Vuelta mala [S] | 11.41 s, 489/500 | **10.10 s, 482/500** |

Con los motores actuales (ProFast) la estructura nueva pesa 198 g en CAD y da 10.02 s, 500/500, y 10.90 s, 500/500 [S].

**Qué cambió y por qué**

| Cambio | Motivo |
|---|---|
| Batería sobre el eje, entre los motores; una viga hace de cuna, caja y guía de tubos | Quita piezas y masa lejos del centro |
| Motores Pololu 10:1 HPCB de 6 V, 9.5 g | El ProFast es de 12 V y con 2S da menos de la mitad del torque, con el triple de peso. Es lo que más baja el tiempo: de 1.2 a 1.5 s de los 1.7 |
| Patín de PTFE en lugar de rueda loca | 5 g menos en la punta. En dos búsquedas el patín terminó 195/200 en malo; la rueda loca, 179 y 199, con vueltas 0.2 a 0.3 s más lentas. Es casi empate: decidió el peso |
| Vía de 185 mm | 160 mm dio lo mismo dentro del ruido (8.93 s) y mide 202 mm de ancho: sirve si el reglamento pide robot angosto |
| PETG en viga y puente | Con ABS los márgenes quedaban cerca de 1.3 a 1.5. Cuesta 2.6 g |

**Supuestos nuevos [H]**, en `sim/veloz/ultraligero/modelo.py`: batería 7.6 V con carga y 0.06 Ω; roce de motor separado; rotor 5.9e-6 (ProFast) y 3.5e-6 kg·m² (HPCB); patín con fricción de 0.15. **No comparar 8.83 s con el 9.5 s publicado:** aquel usa supuestos más favorables.

**Archivos**

| Ruta | Contenido |
|---|---|
| `hardware/modelo_3d_siguetetas_ul/siguetetas_ul.py` | CAD paramétrico en CadQuery: geometría, masas, inercia y choques |
| `hardware/modelo_3d_siguetetas_ul/salida/` | STEP de las dos variantes, STL, DXF de placa, masas por pieza, imágenes, resistencia |
| `hardware/modelo_3d_siguetetas_ul/resistencia.py` | Elementos finitos |
| `hardware/modelo_3d_siguetetas/fuente/` | **Fuente editable del CAD anterior**, copiada del artefacto. Ya no vive solo ahí |
| `sim/veloz/ultraligero/` | Simulaciones, ajustes, maniobras y sensibilidad, con README |
| `sim/veloz/firmware/robot_siguetetas_ul/parametros.h` | Ajustes para la tarjeta, **solo para la pista del equipo y motores HPCB**. Generado con `exportar.py` |

También cambiaron, sin alterar los resultados viejos: `sim/sim.c` (opciones `ROCE`, `R_BAT`, `ESC_SX`, apagadas de fábrica), `siguelineas.h` (`SL_PASO16` se puede cambiar al compilar), `robots.py`, `robot.py` y `correr.sh`. Pruebas de PC: 240 "bien", 0 fallas, los siete robots.

**Problemas encontrados**

| Problema | Solución |
|---|---|
| El puente y la unión viga-tubo fallaban con golpes de 20 N | Cuello más largo y grueso, escuadra, puente más alto, PETG. Quedan en 1.8 y 1.9 (peor punto 1.5 y 1.1). **No llegan a 2** |
| El cálculo con ruedas empotradas exageraba el golpe | El robot se calcula suelto, con su propia inercia |
| La simulación del ProFast salía optimista | Roce y rotor aparte; se compara todo con los mismos supuestos |
| Torque del HPCB en el repositorio: 0.0216 N·m | Pololu publica 0.17 kg·cm (0.0167 N·m). El nuevo usa el publicado; los robots B2 siguen con el viejo |
| JSumo da dos pesos para la regleta, 8 y unos 20 g | Sin resolver. Con 20 g la vuelta sube a 9.6 s y en malo termina 108/150 |

## 1. Objetivo y filosofía

- Robot velocista seguidor de línea para la competencia de CUCEI, una sola categoría: velocista.
- Prioridad: **máxima velocidad de vuelta** sin perder la línea ni la estabilidad. No se quiere un robot conservador.
- Éxito: el menor tiempo de vuelta **físicamente viable**. No subir el agarre, no agrandar radios ni quitar ruido para mejorar números.
- La velocidad máxima debe salir del análisis, no de un tope arbitrario.
- El equipo pide respuestas en español, claras y cortas, y que se le diga todo lo que se modifica.

## 2. Arquitectura

```
Regleta (15 sensores al frente) -> Black Pill, ciclo de 1 kHz -> 2 DRV8874 -> 2 motores
BMI270 (giro, aceleración) ------^                            -> ESC -> turbina
Corriente de los DRV8874 --------^   Infrarrojo (arranque) y Bluetooth (paro)
```

- Control en `sim/veloz/firmware/core/siguelineas.c` y `.h`. Es **el mismo código** en el simulador y en la tarjeta.
- Modo `SL_GIRO`: la línea pide un giro, el giroscopio lo sigue. Sin encoders: la velocidad se estima con voltaje y corriente.
- Sin memoria de pista y sin sensor de batería, por decisión del equipo.
- Simulador: `sim/veloz/sim/sim.c`, plano, paso de 0.2 ms, control cada 1 ms, lectura de sensores con 1 ms de retraso.

## 3. Hardware

| Parte | Datos | Estado |
|---|---|---|
| Motores, 2 | JSumo ProFast 12 V, 5900 rpm a la salida, caja 12:1, 28 g, 150 mA en vacío, 1.2 A trabado, eje de 3 mm, 15 × 15 mm, 48.7 mm de largo total | [C] hoja de la tienda. **No publica torque ni inercia** |
| Ruedas | JSumo JS2042: 20 mm de diámetro, silicón de 40 mm de largo, Shore A 15, 14.4 g cada una | [C]. Agarre no publicado |
| Regleta | JSumo XLINE 16 V2: 138.75 × 36.75 mm, 8 g, 5 V, 240 mA. OUT2 analógica (la que se usa), OUT1 digital | [C] |
| Turbina | 30 mm, 14,000 KV, ya la tienen. 220 g a 7.4 V, 19.3 A | Dato del equipo y de la ficha, **sin medir** |
| Batería | LiPo 2S 400 mAh 65C, 7.4 V nominales, XT30, 21 g | [C] |
| ESC | 35 A, E-Robots | [C] |
| Drivers | 2 × DRV8874 de Pololu | [C]. Su corriente continua no está anotada en el repositorio: revisar la hoja de datos |
| Control | Black Pill STM32F411, BMI270 por SPI, Bluetooth, regulador de 5 V | [C] |
| Arranque | JSumo MicroStart infrarrojo. **No corta la corriente** | [C] |
| Otros | Fusible de 20 A y de 5 A, alarma de voltaje de 9 g, rueda loca de bola de 3/8" | [C] en el diseño |

- Compra y precios: `hardware/lista_siguetetas.md`. Total aproximado de $5,910 a $6,540 MXN, sin turbina.
- Pines: inicio de `sim/veloz/firmware/blackpill/blackpill.ino`.
- **Nunca conectar una batería 3S:** la turbina podría reventar.

## 4. Diseño mecánico actual

Valores del CAD [C], salvo donde se indica.

| Dato | Valor |
|---|---|
| Masa en el CAD | 0.259 kg con alarma, 0.250 kg sin ella |
| Masa en la simulación | 0.2585 kg: sin alarma, más 8 g supuestos de cables [H] |
| Ancho × largo | 0.227 × 0.242 m |
| Entre centros de ruedas | 0.185 m |
| Eje a sensores | **0.180 m** para la pista del equipo; 0.152 m con los otros ajustes |
| Centro de masa | 0.0231 m adelante del eje y 0.0137 m de alto (simulación) |
| Centro de la turbina | 0.038 m adelante del eje |
| Rueda loca | 0.193 m adelante del eje |
| Inercia de giro | 0.00127 kg·m² (simulación) |
| Tubos de carbono | 2, de 4 mm de diámetro y 0.102 m de largo |

- La PCB de 0.8 mm es el chasis. Faldón cuadrado de cinta americana con 2 cm flexibles por lado. El hueco de la turbina va libre.
- Las guías de los tubos tienen base de 3 mm y se imprimen **paradas**; acostadas se despegan entre capas.

Pruebas de resistencia calculadas, margen pedido de 2 [S]: rejilla 2.39, nariz 2.12, guías 2.09, atrás 3.55, módulo de inicio 2.02, rueda 2.37, jaula 2.63. Sin choques entre piezas. No demuestran que la jaula detenga un aspa rota.

## 5. CAD y STEP

| Ruta | Contenido |
|---|---|
| `hardware/modelo_3d_siguetetas/siguetetas.step` | Robot completo, versión de 180 mm |
| `hardware/modelo_3d_siguetetas/placa.dxf` | Contorno y barrenos. **Faltan las pistas de cobre** |
| `hardware/modelo_3d_siguetetas/stl/` | 11 piezas para imprimir |
| `hardware/modelo_3d_siguetetas/README.md` | Medidas, pruebas y riesgos |
| `hardware/modelo_3d_siguetetas/siguetetas_en_base_banco.png` | **Imagen vieja**, con las ruedas más juntas |

**La fuente editable del CAD anterior** está en `hardware/modelo_3d_siguetetas/fuente/`, copiada del artefacto privado <https://claude.ai/artifact/WeGbFoNqgJZXwN4h7FjcmM>, carpeta `project/` (`main.asm.txt`, `*.part.txt`). Versión al cerrar: `1798764206-e4ce`. El parámetro `alcance` mueve la regleta (0.138 a 0.180 m).

Otros STEP, de robots distintos: `hardware/modelo_3d_veloz/robot_veloz.step`, `modelo_3d_robot_b1/robot_b1.step`, `modelo_3d_robot_b2/robot_b2.step`, `modelo_3d_robot_b2_14k/robot_b2_14k.step`, `modelo_3d_robot_b2_e/robot_b2_e.step`.

## 6. Parámetros y ecuaciones

### Parámetros del simulador

| Parámetro | Valor | Estado |
|---|---|---|
| Agarre de llanta, `mu` | 0.9 | **[H]** |
| Agarre de rueda loca, `mu_loca` | 0.05 | [H] |
| Torque de arranque por rueda a 6 V, `par` | 0.0085 N·m, a la salida de la caja | [H], cercano al máximo que permite la hoja |
| Velocidad en vacío a 6 V, `W0_6V` | 308.9 rad/s (proporcional a 5900 rpm a 12 V) | [E], optimista |
| Corriente trabado a 6 V, `I0_6V` | 0.6 A | [C], escalada |
| Inercia por rueda con rotor, `J_RUEDA` | 3.5e-6 kg·m² | **[H], heredada de otro motor** |
| Empuje a 8.4 V en el modelo, `empuje` | 2.157 N, baja con el cuadrado del voltaje | [H] |
| Empuje a 7.98 V en el modelo | 1.95 N | [E] |
| Voltaje de batería con carga | 7.90 a 8.06 V, "recién cargada" | **[H], optimista** |
| Separación de sensores | 9.05 mm, medida en una foto | **[H], contradice los 7 mm de la tienda** |

Las condiciones "normal" varían agarre ±10 %, par ±10 %, masa ±5 % y empuje de 90 a 100 %. "Malo" además baja agarre (75 a 100 %) y empuje (60 a 100 %) y sube ruido y desajuste de motores. Código: `variado()` y `duro()` en `sim/veloz/sim/robot.py`.

### Ecuaciones

- Motor: `i = I0_6V · (V/6 − ω/W0_6V)`; `T = par · i / I0_6V`.
- Carga en llantas: `N = m·g + F − N_loca`; `N_loca = (m·g·com + F·com_turbina − m·a·h) / loca`.
- Llanta: cada una en 3 franjas; fuerza `mu·N·tanh(s/V0)`, con `V0 = 0.03 + 0.05·v`.
- Giro pedido: `w = v·(kg·k_guia + ke·e·(1 + kq·(e/33)²)) + kde·de`.
- Velocidad pedida: `v = raíz(a_lat · agarre / k_freno)`, con tope `v_max`.
- Agarre lateral máximo con 7.98 V: `mu·(m·g + F − N_loca)/m ≈ 13.2 m/s²` [E].
- Vuelco: haría falta cerca de 99 m/s² de lado [E]. No es un límite.

### Motor derivado de la hoja [E]

Con 12 V, 1.2 A y 0.15 A: `R = 10 Ω`; `ke = (12 − 1.5)/617.8 = 0.0170 V·s/rad`, a la salida. El roce en vacío no baja con el voltaje, así que a 8 V salen unos **382 rad/s, no 412**. Torque de arranque a 6 V: 0.0077 N·m antes de contar pérdidas de la caja al cargarla.

### Inercia del rotor [E/H]

Rueda: cerca de 0.8e-6 kg·m². Rotor supuesto de 3.5 g y 9 mm de diámetro: 3.5e-8 kg·m², por 12² = 5.1e-6. Total cercano a **5.9e-6**, con un margen amplio.

### Ajustes de control

`sim/veloz/resultados/ajustes_robot_siguetetas_equipo.json`. Principales: `v_max` 1.700 m/s, `v_h` 1.340, `a_lat` 52.4, `a_acel` 38.5, `a_freno` 150, `ke` 0.0808, `kde` 0.0180, `kw` 6.60, `kv` 20, `wg` 8.58.
`sim/veloz/sim/exportar.py` los escribe en `sim/veloz/firmware/robot_siguetetas/parametros.h`. **No editar ese archivo a mano.**

`v_max` sí es un tope, pero no arbitrario: la búsqueda podía subirlo hasta 3.6 y no le convino.

## 7. Simulaciones y resultados

### Pista del equipo

`pista.reto(150)` en `sim/veloz/sim/pista.py`: 13.74 m, curvas de 0.15 y 0.20 m, dos esquinas de 90° y siete huecos de 2 cm. La cota de 150 cm la confirmó el equipo. El ancho de línea, 19 mm, es supuesto [H].

| Caso [S] | Tiempo | Media / máxima | Terminadas |
|---|---|---|---|
| Recién cargada, normal | **9.5 s** | 1.45 / 1.68 m/s | 999 de 1000 |
| Recién cargada, malo | 10.1 s | 1.36 / 1.68 m/s | 995 de 1000 |
| 7.4 V exactos, normal | 9.9 s | 1.39 / 1.59 m/s | 300 de 300 |
| Sensores a 165 mm, normal | 9.7 s | 1.42 / 1.72 m/s | 498 de 500 |
| Sensores a 152 mm, 7.2 a 8.06 V, normal | 10.2 s | 1.35 / 1.68 m/s | 500 de 500 |

Detalle: `sim/veloz/pista_equipo/examen_final.txt`.

### Auditoría del 1 de enero de 2027

Cada fila cambia un supuesto **sin reajustar el control** (salvo donde se dice), sobre la base de 9.46 s. Son de 100 a 200 vueltas por condición, [S].

| Cambio | Normal | Terminadas | Malo | Terminadas |
|---|---|---|---|---|
| Base | 9.46 s | 150/150 | 10.15 s | 150/150 |
| `J_RUEDA` = 2e-6 | 9.16 s | 99/100 | 9.96 s | 100/100 |
| **`J_RUEDA` = 6.6e-6** | **10.39 s** | 142/150 | 10.87 s | 140/150 |
| **`J_RUEDA` = 1e-5** | **11.72 s** | 112/150 | 12.00 s | 81/150 |
| `J_RUEDA` = 5.9e-6, reajustado | 10.17 s | 197/200 | 10.61 s | 199/200 |
| Motor con roce en vacío (286.5 rad/s, 0.0083 N·m) | 9.69 s | 150/150 | 10.17 s | 150/150 |
| Además, caja con más pérdidas (0.0070 N·m) | 10.28 s | 150/150 | 10.58 s | 149/150 |
| Batería a 7.6 V | 9.72 s | 150/150 | 10.37 s | 149/150 |
| **Sensores a 7 mm en vez de 9.05** | 10.20 s | **133/150** | 10.97 s | **119/150** |
| Agarre 1.1 | 9.28 s | 100/100 | 9.54 s | 100/100 |
| Agarre 0.7 | 10.16 s | 100/100 | 11.55 s | 92/100 |
| Succión 30 % menor | 9.68 s | 100/100 | 10.70 s | 100/100 |
| Sin turbina | 11.69 s | 99/100 | 13.26 s | 65/100 |
| `v_max` 1.9 | 9.65 s | 96/100 | 10.49 s | 97/100 |
| `v_max` 2.1 | 10.04 s | 90/100 | 10.35 s | 59/100 |
| `v_max` 2.4 | 10.23 s | 7/100 | 10.14 s | 1/100 |
| 1 ms más de retraso | 9.51 s | 142/150 | 10.20 s | 150/150 |
| 2 ms más de retraso | 9.54 s | 149/150 | 10.22 s | 150/150 |
| **Caso central**: 7.6 V, 5.9e-6, 286.5 rad/s, 0.0075 N·m | **11.07 s** | 189/200 | 11.36 s | 188/200 |
| Caso central, reajustado (dos búsquedas de 7 min) | 10.95 y 11.06 s | 194 y 191/200 | 11.18 y 11.31 s | 181 y 182/200 |

- El caso central es una combinación razonada, **no una medición**.
- Paso de integración 4 veces menor: 9.52 s contra 9.47 s. El resultado no depende del paso.
- El eje recorre **12.5 m**, no 13.74: las ruedas recortan las curvas.

### Otros estudios

- Sensibilidad con la versión de 152 mm: `sim/veloz/pista_equipo/sensibilidad.txt`.
- Distancia de sensores, ya reajustada, normal: 165 mm 9.66 s, 180 mm 9.51 s, 195 mm 9.44 s, 210 mm 9.76 s y más fallas.
- Llanta de 25 mm con ruedas a 170 mm: 9.28 s, 397 de 400. **No aplicada.** El modelo no cuenta que menos goma puede dar menos agarre.
- Piezas tipo FujitoraBot: `sim/veloz/estudio_fujitora/README.md`. Sin más succión, cambiar motores casi no ayudó.
- Pista común y abierta: `sim/veloz/README.md` y `resultados/validacion_robot_siguetetas.txt`.
- PID clásico: tiempo parecido y menos vueltas terminadas. `pista_equipo/ajustes_pid_clasico.json`.

## 8. Decisiones y motivos

| Decisión | Motivo |
|---|---|
| Motores, regleta, batería, ESC y turbina | Los eligió el equipo |
| 7.4 V nominales y 220 g de succión | Los fijó el equipo. **No proponer 12 V ni 500 g como si fueran del robot** |
| Ruedas a 185 mm | Obligan los motores largos, y dan más palanca para girar |
| Sensores a 180 mm | Ven antes la curva; más lejos ya falla más o no pasa el margen de las guías |
| PWM de 100 % al empujar y 95 % al frenar | Da más empuje; al frenar hace falta medir la corriente |
| `SIN_REVERSA` en la pista del equipo | La reversa de esquina hacía perder la línea. **No sirve con barras ni figuras** |
| Sin encoders ni memoria | Decisión del equipo. Limita las rectas: ve la curva solo 0.18 m antes |
| BMI270, Black Pill y rueda loca | Los eligió el equipo |
| Llantas de 40 mm | El equipo pidió llantas largas |

## 9. Errores detectados

**Sin corregir en los archivos:**

1. **Límite teórico mal calculado.** `pista_equipo/vuelta_ideal.py` ignora la inercia de rotor y ruedas y obliga a ir sobre la línea, sin recortar curvas. Hubo vueltas simuladas de 8.9 s, menores que ese "límite" de 9.2 s. Afecta a `pista_equipo/README.md` e `informe.html`.
2. **`J_RUEDA` heredada** del motor anterior, en `sim/veloz/sim/sim.c`.
3. **Velocidad en vacío** escalada en proporción al voltaje, sin contar el roce.
4. **Voltaje optimista.** La turbina pide unos 19 A a una batería de 400 mAh; la caída puede ser mayor a la supuesta.
5. **Separación de sensores:** la tienda dice 7 mm y el código usa 9.05 (`SL_PASO16` en `siguelineas.h`, `SX_` en `sim.c`).
6. **Tiempo de lectura:** el programa espera 8 µs por sensor y la tienda habla de "decenas de microsegundos". Puede mezclar sensores vecinos. El simulador no lo modela.
7. `sim/veloz/README.md` todavía dice 9.7 s y 1989 de 2000 para la pista del equipo.
8. La sección "Supuestos sin medir" de `pista_equipo/README.md` no menciona la separación de sensores, el rotor ni la batería como riesgos principales.

**Ya corregidos:** confundir la línea con una barra al pasarse de largo; guías que no llegaban al margen; restar la alarma dos veces; proponer mover el peso 8 mm atrás con la batería (habría que moverla cerca de 10 cm).

## 10. Problemas pendientes

- Medir todo lo marcado [H].
- PCB sin pistas de cobre: falta esquemático y ruteo propios.
- Programa nunca probado en la tarjeta real. Solo pasa pruebas en PC.
- Turbina limitada a 30 % (`TURBINA_PRUEBA` en `blackpill.ino`) hasta medir corriente y temperatura. **La simulación usa 100 %.**
- Fusible de 20 A casi igual a los 19.3 A de la turbina.
- El programa no mide la batería. Supone 8.0 V con `PISTA_EQUIPO` en 1.
- Paro por Bluetooth obligatorio: el robot no arranca sin él.
- Motores a 2.5 mm del piso.
- Sin resolver por el equipo: llanta de 25 o 40 mm, ancho real de la línea, fecha y reglamento final.

## 11. Último estado funcional

- Commit `5bcd84c`, subido a la rama.
- Pruebas del programa en PC: 204 "bien" y 0 fallas para todos los robots; 36 y 0 con `PISTA_EQUIPO=1`. Comando: `sim/veloz/firmware/prueba_pc/correr.sh`.
- `PISTA_EQUIPO` vale **0** de fábrica en `parametros.h`: hay que ponerlo en 1 para la pista del equipo y llevar los sensores a 180 mm.
- Informe: `sim/veloz/pista_equipo/informe.html`, también en <https://claude.ai/artifact/EGTMbcm6Gu7VJrK9wZ1KeB> (privado).

Repetir (requiere `numpy`, `scipy`, `cma` y un compilador de C):

```
cd sim/veloz/pista_equipo
./maximo.sh 100 92                          # examen actual
X="-DJ_RUEDA=5.9e-6" ./maximo.sh 100 92     # con rotor más pesado
X="-DW0_6V=286.5" ./maximo.sh 100 92        # con roce en vacío
```

`X` agrega o reemplaza constantes. El par y el voltaje fijo de la auditoría se cambiaron en una copia temporal que **no se guardó**: para repetirlos hay que cambiar `par` en `sim/veloz/sim/robots.py` y el voltaje en `lap()` de `optimizar.py`.

## 12. Modificaciones recientes

| Commit | Cambio | Archivos principales |
|---|---|---|
| `4fce213` | Pista del equipo, auditoría, `SIN_REVERSA`, `SL_PID` | `sim/pista.py`, `sim/sim.c`, `firmware/core/siguelineas.c`, `pista_equipo/` |
| `5c53513` | Sensores a 165 mm, `PWM_LLENO`, 8.0 V supuestos | `firmware/blackpill/blackpill.ino`, `sim/exportar.py`, `sim/sim.c` |
| `38c0817` | Datos del informe | `pista_equipo/informe.html` |
| `5bcd84c` | Cota de 150 cm, sensores a 180 mm, guías nuevas, ajustes nuevos | `resultados/ajustes_robot_siguetetas_equipo.json`, `parametros.h`, STEP y STL de guías |
| Este documento | Solo agrega `CONTEXTO_SIGUETETAS.md` | — |

Las rutas cortas de la tabla parten de `sim/veloz/`. La auditoría no modificó ningún archivo.

## 13. Próximas tareas, por prioridad

1. **Medir sin armar el robot.**
   - Separación de sensores, con regla. Cinco minutos y decide si la regleta alcanza a ver la curva.
   - Arranque del motor en vacío con rueda puesta: tiempo al 63 % de la velocidad final. Cerca de 0.13 s apoya 3.5e-6 kg·m²; cerca de 0.2 s apoya 5.9e-6 [E].
   - Velocidad en vacío a 7.4 V. La hoja predice unas 3,300 rpm con roce o 3,640 sin él.
   - Torque trabado a bajo voltaje y por poco tiempo.
   - Agarre: jalar la llanta cargada sobre el material real de la pista.
   - Succión, corriente y caída de la batería, con la guía `hardware/estudio_succion.md` y sus precauciones.
2. **Corregir el modelo** con esas medidas: `J_RUEDA`, motor con roce, batería con resistencia interna, separación y tiempo de lectura de sensores.
3. **Rehacer el límite teórico** con rotor y trayectoria libre.
4. **Reoptimizar** control y diseño juntos. Revisar entonces la reducción: la inercia del rotor crece con su cuadrado, así que una menor a 12:1 podría convenir [H].
5. Explorar menos masa e inercia, y la llanta de 25 mm con agarre medido.
6. Esquemático y ruteo de la PCB.
7. Corregir los documentos de la sección 9.
8. Armar, probar por partes y comparar telemetría con la simulación.

## 14. Restricciones

**No cambiar sin que el equipo lo apruebe:** motores, batería de 7.4 V, turbina de 220 g, regleta única de 16, BMI270, Black Pill, rueda loca, llantas de 40 mm, hueco de turbina libre, faldón de cinta de 2 cm, PCB como chasis, arranque infrarrojo, sin encoders, sin memoria y sin sensor de batería. Presupuesto cercano a $7,000 MXN. Piezas que se compren en línea.

**No hacer sin justificarlo:**

- Editar `parametros.h` a mano o intercambiarlo entre robots.
- Usar los ajustes de `PISTA_EQUIPO` o `PISTA_ABIERTA` en otro tipo de pista.
- Cambiar `siguelineas.c` sin repetir las pruebas de PC: lo comparten todos los robots.
- Subir `TURBINA_PRUEBA` sin medir, quitar jaula, rejilla, alarma o paro remoto.
- Presentar una cifra simulada como velocidad real.
- Agregar datos personales o claves: el repositorio es público.

Antes de encender: seguir "Falta antes de encender" en `hardware/modelo_3d_siguetetas/README.md`. Alguien con experiencia debe revisar el diseño; las comprobaciones hechas pueden haber pasado cosas por alto.
