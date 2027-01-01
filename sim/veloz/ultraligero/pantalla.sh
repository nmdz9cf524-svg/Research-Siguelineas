#!/bin/bash
# pantalla.sh segundos semilla sigma inicio.json diseno... : reajusta y examina cada diseño con 200 vueltas nuevas. 4 a la vez.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PY=${PY:-python3} SEG=$1 SEM=$2 SIG=$3 INI=$4; shift 4
printf '%s\n' "$@" | xargs -P4 -I{} bash -c 'o=resultados/exploracion/v5/{}_s$SEM.json; $PY afinar.py disenos/{}.json $SEG $SEM $INI $o && $PY examen.py disenos/{}.json $o 200 71 | sed "s/^/s$SEM /"'
