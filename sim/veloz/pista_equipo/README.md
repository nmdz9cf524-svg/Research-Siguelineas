# Siguetetas en la pista acotada del equipo

**Todo es simulación. El robot no se ha construido ni medido.** Informe con animación y gráficas: [`informe.html`](informe.html) (abrir en un navegador).

Batería 2S de 7.4 V y 220 g de succión. Pista de 13.74 m, con la cota vertical de 150 cm confirmada por el equipo.

| | Tiempo | Velocidad |
|---|---|---|
| **A. Máximo teórico**, batería recién cargada (8.0 V con carga), cálculo ideal sin retrasos | 9.2 s | 2.8 m/s en la recta más larga; 1.27 m/s en curva de 15 cm y 1.45 m/s en la de 20 cm |
| **B. Máximo práctico**, día normal, recién cargada | **9.5 s**, 999 de 1000 | 1.45 m/s promedio, 1.68 m/s máximo |
| B, día malo (llanta sucia, menos succión, más ruido) | 10.1 s, 995 de 1000 | 1.36 m/s promedio |
| B, día normal con la batería en 7.4 V exactos | 9.9 s, 300 de 300 | 1.39 m/s promedio |
| Versión con sensores a 165 mm | 9.7 s | 1.42 m/s promedio |
| Versión con sensores a 152 mm | 10.2 s | 1.35 m/s promedio |

No incluye caída de voltaje en driver, cables y batería. Con 5 % de caída tarda unos 0.2 s más.

## Pista
13.74 m, curvas de 15 y 20 cm, dos esquinas de 90 grados y siete huecos de 2 cm. En código: `pista.reto(150)` en `sim/pista.py`.
**Sin confirmar:** el ancho de la línea; se usó 19 mm.

## Qué cambió en el programa
- Ajustes nuevos en `resultados/ajustes_robot_siguetetas_equipo.json`. Se activan con `PISTA_EQUIPO` en `1` en `firmware/robot_siguetetas/parametros.h`. De fábrica está en `0` y las otras pistas corren igual que antes.
- `SIN_REVERSA`: en una esquina de 90 grados gira avanzando y no la confunde con una barra. **No sirve en pistas con barras o figuras.**
- `SL_PID`: PID clásico opcional, solo para comparar. Hizo casi el mismo tiempo, pero terminó 727 de 800 contra 796. Sus ajustes: `ajustes_pid_clasico.json`.

- `PWM_LLENO`: 100 % de PWM al empujar; al frenar sigue en 95 %.
- `V_SUPUESTA` y `V_MOTOR` en 8.0 V: el programa supone la batería recién cargada.

## Qué cambió en el robot
Los sensores van a **180 mm** del eje, antes 152: los dos tubos de carbono miden 102 mm en vez de 74. Más lejos empeora: a 210 mm pierde la línea más seguido. Las guías de los tubos tienen base de 3 mm y se imprimen paradas, porque con la base de 2 mm no llegaban al margen de resistencia. **Con los otros ajustes (`PISTA_EQUIPO` en 0) hay que regresarlos a 152 mm.** Los ajustes para 152 mm en esta pista están en `ajustes_sensores_152mm.json`.

## Supuestos sin medir
Agarre de 0.9, torque del motor (8.5 mN·m a 6 V en la rueda), roce del faldón, 8 g de cables e inercia de la rueda.

## Repetir los cálculos
Requiere `numpy`, `scipy` y `cma`.

| Archivo | Qué hace |
|---|---|
| `limites.py` | Velocidad máxima sostenida por radio de curva |
| `vuelta_ideal.py` | Resultado A |
| `optimizar.py nombre segundos semilla inicio.json` | Búsqueda CMA-ES de ajustes |
| `examen.py /ruta/completa/ajustes.json vueltas semilla` | Examen; el final está en `examen_final.txt` |
| `maximo.sh vueltas semilla` | Examen del resultado B |
| `sensibilidad.py 0 1` | Cambia una cosa a la vez; resultado en `sensibilidad.txt`, hecho con la versión anterior |
