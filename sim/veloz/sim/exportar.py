"""Pasa los ajustes y medidas de un robot a C.
Uso: python3 exportar.py a|b1|b2|b2_14k|b2_e|siguetetas   ->  ../firmware/robot_a|b/parametros.h (desde ../resultados/ajustes_robot_a|b.json)"""
import json
import os
import sys
import robot as R
from robots import ROBOTS

AQUI = os.path.dirname(os.path.abspath(__file__))
k = sys.argv[1]
p = json.load(open(f"{AQUI}/../resultados/ajustes_robot_{k}.json"))
D = f"{AQUI}/../firmware/robot_{k}"
os.makedirs(D, exist_ok=True)
otra = f"{AQUI}/../resultados/ajustes_robot_{k}_abierta.json"      # segundo juego, para pistas de curvas amplias


def lista(q):
    return "#define SL_PARAMETROS { \\\n" + "".join(f"  {q.get(c, 0):.6f}f, /* {c} */ \\\n" for c in R.CAMPOS) + "}\n"


with open(f"{D}/parametros.h", "w") as f:
    f.write(f"/* ROBOT {k.upper()}. No usar en el otro robot: cambian la batería y los motores.\n"
            f" * Generado por sim/exportar.py. No editar a mano. */\n#ifndef PARAMETROS_H\n#define PARAMETROS_H\n#define ROBOT \"{k.upper()}\"\n#define SL_REGLETA16\n")
    f.write("".join(f"#define {n} {v}\n" for g in ("c", "placa") for n, v in ROBOTS[k][g].items()))
    if os.path.exists(otra):
        f.write("/* PISTA_ABIERTA 1: solo si TODAS las curvas tienen 40 cm de radio o más. En una pista común se sale. */\n"
                "#ifndef PISTA_ABIERTA\n#define PISTA_ABIERTA 0\n#endif\n#if PISTA_ABIERTA\n" + lista(json.load(open(otra))) + "#else\n" + lista(p) + "#endif\n")
    else:
        f.write(lista(p))
    f.write("#endif\n")
