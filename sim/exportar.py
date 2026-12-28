"""Pasa los parámetros a C. Uso: python3 exportar.py [parametros_x.json]  ->  ../firmware/blackpill/parametros.h"""
import json
import os
import sys
import robot as R

AQUI = os.path.dirname(os.path.abspath(__file__))
nombre = sys.argv[1] if len(sys.argv) > 1 else "parametros_turbina50.json"
p = json.load(open(f"{AQUI}/{nombre}"))
with open(f"{AQUI}/../firmware/blackpill/parametros.h", "w") as f:
    f.write(f"/* Generado por sim/exportar.py desde {nombre}. No editar a mano. */\n#define SL_PARAMETROS {{ \\\n")
    f.write("".join(f"  {p[c]:.6f}f, /* {c} */ \\\n" for c in R.CAMPOS) + "}\n")
