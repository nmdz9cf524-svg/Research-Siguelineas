#!/bin/bash
# sensibilidad_v3.sh vueltas : cambia un supuesto a la vez SIN reajustar el control. 4 a la vez. Semilla 92.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 N=$1 PY=${PY:-python3}
while IFS='|' read -r t dx x dv; do printf '%s\0%s\0%s\0%s\0' "$t" "$dx" "$x" "$dv"; done <<'L' | xargs -0 -P4 -n4 bash -c 'DX="$1" X="$2" DV="$3" $PY examen.py disenos/siguetetas_v3.json resultados/siguetetas_v3_final.json $N 92 | sed "s/^[^ ]*/$0;/"'
base|{}||0
agarre 0.7|{"mu":0.7}||0
agarre 0.8|{"mu":0.8}||0
agarre 1.1|{"mu":1.1}||0
succion -30 %|{"f_empuje":0.7}||0
sin turbina|{"f_empuje":0.001}||0
bateria 7.2 V|{}||-0.4
bateria 8.0 V|{}||0.4
par de motor -20 %|{"f_par":0.8}||0
rotor 2.5e-6|{}|-UJ_RUEDA -DJ_RUEDA=2.5e-6|0
rotor 7e-6|{}|-UJ_RUEDA -DJ_RUEDA=7e-6|0
bola con mas roce 0.15|{"mu_loca":0.15}||0
robot 10 g mas pesado|{"masa":0.2127,"inercia":0.00080}||0
robot 8 g mas ligero (sin cables)|{"masa":0.1947,"inercia":0.00075}||0
sensores a 7 mm|{}|-DESC_SX=.773 -USL_PASO16 -DSL_PASO16=7.0f|0
L
