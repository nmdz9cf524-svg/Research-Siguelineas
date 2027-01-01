#!/bin/bash
# Examen de los ajustes al máximo: maximo.sh vueltas semilla   (USADA=1 para batería ya usada)
cd "$(dirname "$0")"
export CARGA=1 PIS=reto:150 BRAZO_MM=180 CU='{"masa":0.258525,"com":0.023075,"loca":0.193,"inercia":0.001274}'
exec python3 examen.py "$PWD/../resultados/ajustes_robot_siguetetas_equipo.json" "${1:-100}" "${2:-92}"
