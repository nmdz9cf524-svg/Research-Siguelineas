# Banco de simulación del Siguetetas ultraligero

Todo lo de esta carpeta es **simulado o calculado**. Nada se ha medido en un robot.

Compara el diseño anterior y los nuevos con **los mismos supuestos**, más realistas que los del resultado publicado de 9.5 s:

- Batería de 7.6 V con la turbina encendida (±0.15 V) y 0.06 Ω para la corriente de los motores. Supuesto.
- Roce del motor separado del par (`ROCE` en `sim/sim.c`). Sale de la corriente en vacío publicada.
- Rotor con inercia propia de cada motor. Supuesta: 5.9e-6 kg·m² el ProFast y 3.5e-6 el HPCB, vistas desde la rueda.
- Pista del equipo `reto:150`, 13.74 m. "Normal" y "malo" varían agarre, par, peso, succión y ruido como siempre (`sim/robot.py`).

| Archivo | Qué hace |
|---|---|
| `modelo.py` | Motores, batería y armado del simulador para un diseño |
| `disenos/*.json` | Masa, centro de masa, inercia y medidas. Los `ul*` salen del CAD con `hardware/modelo_3d_siguetetas_ul/a_disenos.py` |
| `afinar.py`, `lote.sh` | Reajustan el control de cada diseño con CMA-ES y lo examinan con vueltas nuevas |
| `examen.py` | Examen con semillas que la búsqueda no vio |
| `maniobras.py` | Aceleración, tope, frenado, curvas, giro y pérdida de agarre, con un control ideal |
| `sensibilidad.sh` | Cambia un supuesto a la vez, sin reajustar |
| `resultados/` | Ajustes y salidas. `exploracion/` guarda las rondas previas |

```
PY=python3 bash lote.sh 420 "11 12" "ul:inicio/ul.json anterior:inicio/anterior.json"
python3 maniobras.py anterior ul
bash sensibilidad.sh ul resultados/ul_final.json 200
```

Requiere `numpy`, `cma` y `gcc`. `inicio/` guarda el punto de arranque de cada búsqueda.

## Siguetetas V5 (diseño vigente)

Turbina sobre el eje y batería atrás, mismas piezas. `disenos/siguetetas_v5.json` sale del CAD final.

| | Normal | Malo |
|---|---|---|
| **V5**, 500 vueltas, semilla 501 | **9.32 s, 500/500** | **10.18 s, 500/500** |

| Archivo | Qué trae |
|---|---|
| `resultados/siguetetas_v5_final.json` | Ajustes elegidos, semilla 3 |
| `resultados/examen_v5.txt` | Examen de 500 vueltas |
| `resultados/maniobras_v5.json`, `trazo_v5.txt`, `vuelta_v5.png` | Maniobras y vuelta típica |
| `resultados/sensibilidad_v5.txt` | Un supuesto a la vez, con `sensibilidad_v5.sh` |
| `resultados/escenarios_v5.txt`, `escenarios_v5_antes.txt` | 12 escenarios, 3600 vueltas, después y antes de corregir el paro por llanta atorada |
| `limite.py`, `donde.py`, `fallas.py` | Cota ideal por la línea; tiempo por tramo; dónde y por qué falla |
| `afinar_robusto.py`, `afinar_rectas.py`, `barrido_freno.py` | Búsquedas de la iteración 7; ninguna mejoró |
| `resultados/exploracion/v5/` | 15 acomodos, diámetros de rueda y tres búsquedas de ajustes |

```
python3 examen.py disenos/siguetetas_v5.json resultados/siguetetas_v5_final.json 500 501
SALIDA=maniobras_v5 python3 maniobras.py siguetetas_v3 siguetetas_v5
```

## Siguetetas V3 y V4 (anterior)

Componentes originales sobre la PCB-chasis. `disenos/siguetetas_v3.json` sale del CAD final con `hardware/modelo_3d_siguetetas_v3/analisis/masas.py`.

| | Normal | Malo |
|---|---|---|
| Original (`anterior`), 500 vueltas, semilla 501 | 10.58 s, 493/500 | 11.41 s, 489/500 |
| **V3**, las mismas | **9.60 s, 500/500** | **10.67 s, 499/500** |

| Archivo | Qué trae |
|---|---|
| `resultados/siguetetas_v3_final.json` | Ajustes elegidos |
| `resultados/examen_v3_rev4.txt` | Las mismas 500 vueltas con la masa de la v4 del CAD, la vigente |
| `resultados/examen_v3.txt` | Examen de 500 vueltas, con los ajustes que no se eligieron |
| `resultados/maniobras_v3.json`, `trazo_v3.txt`, `vuelta_v3.png` | Maniobras y vuelta típica |
| `resultados/sensibilidad_v3.txt` | Un supuesto a la vez, 200 vueltas, con `sensibilidad_v3.sh` |
| `traza_pagina.py` | Tabla de la vuelta para la pestaña Try it del artefacto |
| `resultados/exploracion/siguetetas_v3_*` | Seis búsquedas |

La V3 usa `J` propio en su diseño: 5.9e-6 kg·m² supuesto menos lo que bajó la rueda según el CAD (7.74e-7 a 3.39e-7).

```
PY=python3 bash lote.sh 540 "5" "siguetetas_v3:inicio/siguetetas_v3.json"
python3 examen.py disenos/siguetetas_v3.json resultados/siguetetas_v3_final.json 500 501
SALIDA=maniobras_v3 python3 maniobras.py anterior siguetetas_v3
```
