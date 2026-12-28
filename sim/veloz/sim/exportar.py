"""Pasa los ajustes y medidas a C. Uso: python3 exportar.py ../resultados/ajustes_veloz.json  ->  ../firmware/blackpill/parametros.h"""
import json
import os
import sys
import robot as R

AQUI = os.path.dirname(os.path.abspath(__file__))
p = json.load(open(sys.argv[1]))
MEDIDAS = dict(SL_SENSORES="8", VIA="0.117f", V_POR_MS="1.910f", V_MOTOR="7.2f", T_MOTOR="0.215f")
os.makedirs(f"{AQUI}/../firmware/blackpill", exist_ok=True)
with open(f"{AQUI}/../firmware/blackpill/parametros.h", "w") as f:
    f.write(f"/* Generado por sim/exportar.py desde {os.path.basename(sys.argv[1])}. No editar a mano. */\n#ifndef PARAMETROS_H\n#define PARAMETROS_H\n")
    f.write("".join(f"#define {k} {v}\n" for k, v in MEDIDAS.items()) + "#define SL_PARAMETROS { \\\n")
    f.write("".join(f"  {p.get(c, 0):.6f}f, /* {c} */ \\\n" for c in R.CAMPOS) + "}\n#endif\n")
