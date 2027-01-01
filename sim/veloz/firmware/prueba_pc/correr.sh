#!/usr/bin/env bash
# Prueba el programa de la Black Pill sin tarjeta, con los ajustes de cada robot.
set -e
cd "$(dirname "$0")"; t=$(mktemp -d)
for r in ${@:-a b1 b2 b2_14k b2_e siguetetas siguetetas_ul siguetetas_v3 siguetetas_v5}; do
  echo "== Robot $r"; I="-I../robot_$r"
  gcc -Wall -O2 $I -I../core -c ../core/siguelineas.c -o "$t/s.o"
  g++ -Wall -O2 -I. $I -I../core prueba.cpp "$t/s.o" -o "$t/p"
  "$t/p"
  g++ -Wall -O2 -DTURBINA_PRUEBA=1.0f -I. $I -I../core tope.cpp "$t/s.o" -o "$t/q"   # sin el límite de 30 %
  "$t/q"
done
