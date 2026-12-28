#!/usr/bin/env bash
# validar.sh ajustes.json : resume en la pantalla cuántas vueltas termina y en cuánto tiempo
a=$(realpath "$1"); cd "$(dirname "$0")/sim"
export T=$(mktemp -d) VOLT=7.2 DEFS="-DV_POR_MS=1.910f -DSALIDA=0.055 -DV_MOTOR=7.2f -DVIA=0.117f -DT_MOTOR=0.215f"
{ for k in 0 250 500 750; do echo foto:normal $k $((k+250)); done
  for k in 0 250; do echo foto:mal_dia $k $((k+250)); echo dificil:mal_dia $k $((k+250)); echo dificil:normal $k $((k+250)); done
  for k in ${PISTAS:-400 420 440 460}; do echo azar $k $((k+20)); done; } |
xargs -P "$(nproc)" -L1 sh -c 'python3 validar_azar.py "$0" "$@" > "$T/$(echo "$*" | tr " " _)"' "$a"
cat "$T"/* | awk '{k=$1" "$2; n[k]++; if($4){c[k]++; t[k]+=$5} else f[k]=f[k]" "$3}
END{for(k in n) printf "%s: %d de %d, promedio %.2f %s, fallas:%s\n", k, c[k], n[k], t[k]/c[k], k~/trampa|regl/?"m/s":"s", f[k]}' | sort
