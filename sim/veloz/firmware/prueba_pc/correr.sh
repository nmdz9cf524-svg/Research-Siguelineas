#!/usr/bin/env bash
# Prueba el programa de la Black Pill sin tarjeta.
set -e
cd "$(dirname "$0")"; t=$(mktemp -d)
gcc -Wall -O2 -I../blackpill -c ../core/siguelineas.c -o "$t/s.o"
g++ -Wall -O2 -I. -I../blackpill -I../core prueba.cpp "$t/s.o" -o "$t/p"
"$t/p"
