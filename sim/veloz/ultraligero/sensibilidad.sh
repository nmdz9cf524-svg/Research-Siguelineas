#!/bin/bash
# sensibilidad.sh diseno ajustes.json vueltas : cambia un supuesto a la vez SIN reajustar el control. 4 a la vez.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 D=$1 A=$2 N=$3 PY=${PY:-python3}
while IFS='|' read -r t dx x dv; do printf '%s\0%s\0%s\0%s\0' "$t" "$dx" "$x" "$dv"; done <<'L' | xargs -0 -P4 -n4 bash -c 'DX="$1" X="$2" DV="$3" $PY examen.py disenos/$D.json $A $N 92 | sed "s/^[^ ]*/$0;/"'
base|{}||0
rotor 2.5e-6|{}|-UJ_RUEDA -DJ_RUEDA=2.5e-6|0
rotor 5e-6|{}|-UJ_RUEDA -DJ_RUEDA=5e-6|0
rotor 7e-6|{}|-UJ_RUEDA -DJ_RUEDA=7e-6|0
agarre 0.7|{"mu":0.7}||0
agarre 1.1|{"mu":1.1}||0
succion -30 %|{"f_empuje":0.7}||0
sin turbina|{"f_empuje":0.001}||0
bateria 7.2 V|{}||-0.4
bateria 8.0 V|{}||0.4
par de motor -20 %|{"f_par":0.8}||0
patin 0.05|{"mu_loca":0.05}||0
patin 0.30|{"mu_loca":0.30}||0
regleta de 20 g (+12 g en la nariz)|{"masa":0.1791,"com":0.0418,"inercia":0.00101}||0
robot 15 g mas pesado|{"masa":0.1821,"inercia":0.00082}||0
sensores a 7 mm|{}|-DESC_SX=.773 -USL_PASO16 -DSL_PASO16=7.0f|0
L
