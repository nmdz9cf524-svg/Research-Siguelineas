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
equipo = f"{AQUI}/../resultados/ajustes_robot_{k}_equipo.json"    # tercer juego, para la pista acotada del equipo


def lista(q):
    return "#define SL_PARAMETROS { \\\n" + "".join(f"  {q.get(c, 0):.6f}f, /* {c} */ \\\n" for c in R.CAMPOS) + "}\n"


with open(f"{D}/parametros.h", "w") as f:
    f.write(f"/* ROBOT {k.upper()}. No usar en el otro robot: cambian la batería y los motores.\n"
            f" * Generado por sim/exportar.py. No editar a mano. */\n#ifndef PARAMETROS_H\n#define PARAMETROS_H\n#define ROBOT \"{k.upper()}\"\n#define SL_REGLETA16\n")
    f.write("".join(f"#define {n} {v}\n" for g in ("c", "placa") for n, v in ROBOTS[k][g].items()))
    if os.path.exists(otra):
        f.write("/* PISTA_ABIERTA 1: solo si TODAS las curvas tienen 40 cm de radio o más. En una pista común se sale. */\n"
                "/* PISTA_EQUIPO 1: la pista acotada del equipo (curvas de 15 y 20 cm, dos esquinas de 90 grados, huecos de 2 cm). No sirve con barras ni figuras. */\n"
                "#ifndef PISTA_EQUIPO\n#define PISTA_EQUIPO 0\n#endif\n#ifndef PISTA_ABIERTA\n#define PISTA_ABIERTA 0\n#endif\n#if PISTA_ABIERTA\n" + lista(json.load(open(otra))) + (
                    "#elif PISTA_EQUIPO\n#define SIN_REVERSA 1   /* en las esquinas de 90 grados gira avanzando */\n#define PWM_LLENO       /* 100 % de PWM al empujar, 95 % al frenar */\n#undef BRAZO\n#define BRAZO 0.180f    /* regleta a 180 mm del eje, con tubos de 102 mm */\n#undef V_SUPUESTA\n#define V_SUPUESTA 8.0f /* bateria recien cargada */\n#undef V_MOTOR\n#define V_MOTOR 8.0f\n" + lista(json.load(open(equipo))) if os.path.exists(equipo) else "") + "#else\n" + lista(p) + "#endif\n")
    else:
        f.write(lista(p))
    f.write("#endif\n")
