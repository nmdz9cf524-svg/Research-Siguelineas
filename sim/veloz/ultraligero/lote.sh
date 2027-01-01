#!/bin/bash
# lote.sh segundos "semillas" "diseno:inicio ..." : afina cada diseño con cada semilla y lo examina con 200 vueltas nuevas. 4 a la vez.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; export PY=${PY:-python3}; seg=$1
for s in $2; do for d in $3; do echo "$s ${d%%:*} ${d##*:}"; done; done | xargs -P4 -L1 bash -c \
 '$PY afinar.py disenos/$1.json '$seg' $0 $2 resultados/$1_s$0.json && $PY examen.py disenos/$1.json resultados/$1_s$0.json 200 71 | sed "s/^/s$0 /"; :' 2>&1 | cat
