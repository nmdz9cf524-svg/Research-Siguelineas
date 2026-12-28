#!/usr/bin/env bash
# Solo para la versión anterior (16 sensores, sin giroscopio). La actual se prueba con validar.sh.
# Sin memoria ni encoders: ajusta con la pista de la foto, la difícil y 4 al azar.
cd "$(dirname "$0")/sim"
D="-DV_POR_MS=1.910f -DSL_SENSORES=16 -DPASO_MM=8.0f -DPASO_S=0.008 -DE_LIBRE=30.0f -DSALIDA=0.075"
DEFS="$D -DVIA=0.117f" python3 azar.py r40 &
DEFS="$D -DVIA=0.097f" python3 azar.py r20 &
wait
