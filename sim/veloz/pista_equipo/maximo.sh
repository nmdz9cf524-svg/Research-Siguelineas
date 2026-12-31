#!/bin/bash
# Examen de los ajustes al máximo: maximo.sh vueltas semilla   (USADA=1 para batería ya usada)
cd "$(dirname "$0")"
export CARGA=1 BRAZO_MM=165 CU='{"masa":0.2583,"com":0.0221,"loca":0.178,"inercia":0.00119}'
exec python3 examen.py "$PWD/../resultados/ajustes_robot_siguetetas_equipo.json" "${1:-100}" "${2:-92}"
