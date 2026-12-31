# Siguetetas en la pista acotada del equipo

**Todo es simulación. El robot no se ha construido ni medido.** Informe con animación y gráficas: [`informe.html`](informe.html) (abrir en un navegador).

| | Tiempo | Velocidad |
|---|---|---|
| **A. Máximo teórico**, batería recién cargada (8.0 V), cálculo ideal sin retrasos | 8.9 s | 2.5 m/s en la recta más larga; 1.27 m/s en curva de 15 cm y 1.46 m/s en la de 20 cm |
| **B. Máximo práctico**, día normal | **9.2 s**, 499 de 500 | 1.41 m/s promedio, 1.72 m/s máximo |
| B, día malo (llanta sucia, menos succión, más ruido), también recién cargada | 10.0 s, 499 de 500 | 1.29 m/s promedio |
| B, día normal con la batería ya usada (7.2 a 8.06 V) | 9.4 s, 250 de 250 | 1.38 m/s promedio |
| Versión anterior, sensores a 152 mm | 9.7 s, 499 de 500 | 1.34 m/s promedio |
| Ajustes originales en esta pista | 10.5 s, 48 de 100 | |

Con la cota vertical de 150 cm (13.74 m de pista): 9.7 s en día normal. En total terminó 1994 de 2000 vueltas entre las dos pistas.
No incluye caída de voltaje en driver, cables y batería. Con 5 % de caída tarda unos 0.2 s más.

## Pista
12.94 m, curvas de 15 y 20 cm, dos esquinas de 90 grados y siete huecos de 2 cm. En código: `pista.reto(110)` en `sim/pista.py`.
**Sin confirmar:** la cota de "150 cm" mide unos 110 cm a la escala de las demás. El dibujo tampoco dice el ancho de la línea; se usó 19 mm.

## Qué cambió en el programa
- Ajustes nuevos en `resultados/ajustes_robot_siguetetas_equipo.json`. Se activan con `PISTA_EQUIPO` en `1` en `firmware/robot_siguetetas/parametros.h`. De fábrica está en `0` y las otras pistas corren igual que antes.
- `SIN_REVERSA`: en una esquina de 90 grados gira avanzando y no la confunde con una barra. **No sirve en pistas con barras o figuras.**
- `SL_PID`: PID clásico opcional, solo para comparar. Hizo casi el mismo tiempo, pero terminó 727 de 800 contra 796. Sus ajustes: `ajustes_pid_clasico.json`.

- `PWM_LLENO`: 100 % de PWM al empujar; al frenar sigue en 95 %.
- `V_SUPUESTA` y `V_MOTOR` en 8.0 V: el programa supone la batería recién cargada.

## Qué cambió en el robot
Los sensores van a **165 mm** del eje, antes 152: los dos tubos de carbono miden 87 mm en vez de 74. **Con los otros ajustes (`PISTA_EQUIPO` en 0) hay que regresarlos a 152 mm.** Los ajustes para 152 mm en esta pista están en `ajustes_sensores_152mm.json`.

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
