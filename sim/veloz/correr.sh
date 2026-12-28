#!/usr/bin/env bash
# Prueba el robot veloz: llanta de 20 y 40 mm, más agarre y más succión. Tarda unos 15 minutos.
cd "$(dirname "$0")/sim"
D="-DV_POR_MS=1.910f -DSL_SENSORES=16 -DPASO_MM=8.0f -DPASO_S=0.008 -DE_LIBRE=30.0f -DSALIDA=0.075"
export E_OK=.035 HILOS=1
DEFS="$D -DVIA=0.097f" python3 top.py r20 &
for c in r40 r40mu r40suc; do DEFS="$D -DVIA=0.117f" python3 top.py $c & done
wait
