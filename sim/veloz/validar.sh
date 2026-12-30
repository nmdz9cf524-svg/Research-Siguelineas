#!/usr/bin/env bash
# validar.sh a|b1|b2|b2_14k|b2_e [ajustes.json] : prueba ese robot; resume en la pantalla cuántas vueltas termina y en cuánto tiempo
r=$1; a=$(realpath "${2:-$(dirname "$0")/resultados/ajustes_robot_$r.json}"); cd "$(dirname "$0")/sim"
eval "$(python3 robots.py "$r")"
export T=$(mktemp -d)
# PARTE=1 pista de la foto, 2 pistas al azar, 3 tramos blancos (línea invertida), 4 figuras sobre la línea, 5 figuras y tramos blancos. Cada una tarda menos de 2 minutos.
{ case ${PARTE:-1} in
  1) for k in 0 250 500 750; do echo foto:normal $k $((k+250)); done
     for k in 0 250; do echo foto:mal_dia $k $((k+250)); echo dificil:mal_dia $k $((k+250)); echo dificil:normal $k $((k+250)); done;;
  2) for k in 0 10 20 30; do echo azar $((${PISTAS:-900}+k)) $((${PISTAS:-900}+k+10)); done;;
  3) for k in 0 20 40 60; do echo blancos $((1200+k)) $((1220+k)); done; for k in 100 110 120 130; do echo blancos $k $((k+10)); done;;
  4) for c in triangulo triangulo_al_reves cuadrado rombo hexagono circulo; do for k in 700 708 716 724; do echo figuras:$c $k $((k+8)); done; done;;
  5) for c in triangulo triangulo_al_reves cuadrado rombo hexagono circulo; do for k in 800 810; do echo figuras_y_blancos:$c $k $((k+10)); done; done;;
  esac; } |
xargs -P "$(nproc)" -L1 sh -c 'python3 validar_azar.py "$0" "$@" > "$T/$(echo "$*" | tr " /" __)"' "$a"
cat "$T"/* | awk '{k=$1" "$2; n[k]++; if($4){c[k]++; t[k]+=$5} else f[k]=f[k]" "$3}
END{for(k in n) printf "%s: %d de %d, promedio %.2f %s, fallas:%s\n", k, c[k], n[k], t[k]/c[k], k~/trampa|regl/?"m/s":"s", f[k]}' | sort
