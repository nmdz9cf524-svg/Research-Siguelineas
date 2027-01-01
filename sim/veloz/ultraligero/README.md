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
