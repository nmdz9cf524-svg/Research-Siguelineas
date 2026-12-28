"""Medidas de los dos robots. Cada uno tiene su propia simulación, sus ajustes y su programa.
Uso en la terminal: eval "$(python3 robots.py a)"   (o b) antes de correr una prueba."""
import sys

ROBOTS = {
    # A: 220 g de succión, micromotor 10:1, batería 2S. B: 500 g, Silverback 5:1, batería 3S.
    "a": dict(cuerpo="a", par=.0167, volt=7.2,
              c=dict(VIA="0.117f", V_POR_MS="1.910f", V_MOTOR="7.2f", T_MOTOR="0.179f", A_AGARRE="16.0f", X_ADEL="-0.03f"), sim="",
              placa=dict(V_LLENA="8.4f", V_ARRANQUE="7.2f", V_MINIMO="6.4f", DIVISOR="3.0f", V_TURBINA="7.4f")),
    "b": dict(cuerpo="b", par=.0113, volt=11.1,
              c=dict(VIA="0.135f", V_POR_MS="2.292f", V_MOTOR="11.1f", T_MOTOR=f"{.2429 * 1e-4 * 261.8 / (2 * .0113):.3f}f", A_AGARRE="23.0f", X_ADEL="-0.01f"),
              sim="-DW0_6V=261.8 -DI0_6V=0.8",
              placa=dict(V_LLENA="12.6f", V_ARRANQUE="11.1f", V_MINIMO="10.2f", DIVISOR="4.3f", V_TURBINA="7.4f")),
}


def entorno(k):
    r = ROBOTS[k]
    d = "-DSALIDA=0.15 " + " ".join(f"-D{n}={v}" for n, v in r["c"].items()) + " " + r["sim"]
    return dict(CUERPO=r["cuerpo"], PAR=str(r["par"]), VOLT=str(r["volt"]), DEFS=d.strip())


if __name__ == "__main__":
    for n, v in entorno(sys.argv[1]).items():
        print(f'export {n}="{v}"')
