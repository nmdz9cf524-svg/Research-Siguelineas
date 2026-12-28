#!/usr/bin/env bash
# validar.sh ajustes.json : resume en la pantalla cuántas vueltas termina y en cuánto tiempo
a=$(realpath "$1"); cd "$(dirname "$0")/sim"
export T=$(mktemp -d) VOLT=7.2 DEFS="-DV_POR_MS=1.910f -DSALIDA=0.055 -DV_MOTOR=7.2f -DVIA=0.117f -DT_MOTOR=0.215f"
# PARTE=1 pista de la foto, 2 pistas al azar, 3 tramos blancos (línea invertida). Cada una tarda menos de 2 minutos.
{ case ${PARTE:-1} in
  1) for k in 0 250 500 750; do echo foto:normal $k $((k+250)); done
     for k in 0 250; do echo foto:mal_dia $k $((k+250)); echo dificil:mal_dia $k $((k+250)); echo dificil:normal $k $((k+250)); done;;
  2) for k in 0 10 20 30; do echo azar $((${PISTAS:-900}+k)) $((${PISTAS:-900}+k+10)); done;;
  3) for k in 0 20 40 60; do echo blancos $((1200+k)) $((1220+k)); done; for k in 100 110 120 130; do echo blancos $k $((k+10)); done;;
  esac; } |
xargs -P "$(nproc)" -L1 sh -c 'python3 validar_azar.py "$0" "$@" > "$T/$(echo "$*" | tr " " _)"' "$a"
cat "$T"/* | awk '{k=$1" "$2; n[k]++; if($4){c[k]++; t[k]+=$5} else f[k]=f[k]" "$3}
END{for(k in n) printf "%s: %d de %d, promedio %.2f %s, fallas:%s\n", k, c[k], n[k], t[k]/c[k], k~/trampa|regl/?"m/s":"s", f[k]}' | sort
