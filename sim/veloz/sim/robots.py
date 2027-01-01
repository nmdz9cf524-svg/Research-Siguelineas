"""Medidas de los robots. Cada uno tiene su propia simulación, sus ajustes y su programa.
Uso en la terminal: eval "$(python3 robots.py a)"   (o b1, b2, b2_14k) antes de correr una prueba."""
import sys

ROBOTS = {
    # A: 220 g de succión, micromotor Pololu HP 10:1, batería 2S. B1: 500 g, Silverback 5:1, batería 3S. B2: igual, con Pololu 10:1 de 6 V limitados a 7.4 V.
    "h": dict(cuerpo="h", par=.0216, volt=7.2,
              c=dict(VIA="0.117f", V_POR_MS="1.910f", V_MOTOR="7.2f", T_MOTOR=f"{.196 * 1e-4 * 314.16 / (2 * .0216):.3f}f", A_AGARRE="16.0f", X_ADEL="0.005f", BRAZO="0.152f"), sim="-DI0_6V=1.6",
              placa=dict(V_LLENA="8.4f", V_SUPUESTA="7.6f", T_ARRANQUE="20", T_BATERIA="45", V_TURBINA="7.4f")),
    "b1": dict(cuerpo="b1", par=.0113, volt=11.1,
              c=dict(VIA="0.135f", V_POR_MS="2.292f", V_MOTOR="10.83f", T_MOTOR=f"{.2675 * 1e-4 * 261.8 / (2 * .0113):.3f}f", A_AGARRE="23.0f", X_ADEL="0.005f", BRAZO="0.152f", X_IMU="0.086f", Y_IMU="0.014f"),
              sim="-DW0_6V=261.8 -DI0_6V=0.8",
              placa=dict(V_LLENA="12.6f", V_SUPUESTA="11.4f", T_ARRANQUE="20", T_BATERIA="45", V_TURBINA="11.1f")),
    "b2": dict(cuerpo="b2", par=.0216, volt=11.1,
              c=dict(R_MOTOR="3.75f", VIA="0.117f", V_POR_MS="1.910f", V_MOTOR="7.4f", T_MOTOR=f"{.2289 * 1e-4 * 314.16 / (2 * .0216):.3f}f", A_AGARRE="25.0f", X_ADEL="0.005f", BRAZO="0.152f", X_IMU="0.086f", Y_IMU="0.014f"),
              sim="-DI0_6V=1.6",
              placa=dict(V_LLENA="12.6f", V_SUPUESTA="11.4f", T_ARRANQUE="20", T_BATERIA="45", V_TURBINA="11.1f")),
    "b2_14k": dict(cuerpo="b2_14k", par=.0216, volt=7.2,
              c=dict(R_MOTOR="3.75f", VIA="0.117f", V_POR_MS="1.910f", V_MOTOR="6.8f", T_MOTOR=f"{.2060 * 1e-4 * 314.16 / (2 * .0216):.3f}f", A_AGARRE="16.0f", X_ADEL="0.005f", BRAZO="0.152f", X_IMU="0.086f", Y_IMU="0.014f"),
              sim="-DI0_6V=1.6",
              placa=dict(V_LLENA="8.4f", V_SUPUESTA="7.6f", T_ARRANQUE="20", T_BATERIA="45", V_TURBINA="7.0f", ARRANQUE_IR="1")),
    # B2-E: el B2-14K con motores 1020 sin caja y engranes 6.6:1. Motor de 7.4 V: 51,500 rpm, 0.5 ohms, 1.32 mN·m/A (ficha NFP-D1020T-1437-C);
    # más 0.2 ohms supuestos de driver y cables. Dos etapas de engranes con 90 % de eficiencia supuesta. I_DRIVER: recorte del DRV8874 a 3.3 V.
    "b2_e": dict(cuerpo="b2_e", par=.0674, volt=7.2,
              c=dict(R_MOTOR="0.70f", I_MAX="2.4f", VIA="0.117f", V_POR_MS="0.906f", V_MOTOR="6.8f", T_MOTOR=f"{.2220 * 1e-4 * 662.5 / (2 * .0674):.3f}f", A_AGARRE="16.0f", X_ADEL="0.005f", BRAZO="0.152f", X_IMU="0.086f", Y_IMU="0.014f"),
              sim="-DW0_6V=662.5 -DI0_6V=8.57 -DI_DRIVER=2.9 -DJ_RUEDA=2.6e-6",
              placa=dict(V_LLENA="8.4f", V_SUPUESTA="7.6f", T_ARRANQUE="20", T_BATERIA="45", V_TURBINA="7.0f", ARRANQUE_IR="1", PWM_HZ="80000")),
    # Siguetetas: B2-14K con motores JSumo ProFast de 12 V y 5900 rpm (a 7.4 V, unas 3,600) y regleta XLINE 16 V2. R = 12 V / 1.2 A.
    # PISTA_COMUN: es para pista de velocista normal, con pocos cruces y sin figuras.
    # par: la tienda no lo publica. Supuesto: 1.2 A de bloqueo, 0.0170 N·m/A y caja de 83 %. Entre .0072 y .0099 según la caja: medirlo.
    "siguetetas": dict(cuerpo="siguetetas", par=.0085, volt=7.2,
              c=dict(SL_XLINE16="1", PISTA_COMUN="1", R_MOTOR="10.0f", VIA="0.185f", V_POR_MS="1.942f", V_MOTOR="7.4f", T_MOTOR=f"{.2581 * 1e-4 * 308.9 / (2 * .0085):.3f}f", A_AGARRE="16.0f", X_ADEL="0.005f", BRAZO="0.152f", X_IMU="0.086f", Y_IMU="0.014f"),
              sim="-DW0_6V=308.9 -DI0_6V=0.6",
              placa=dict(V_LLENA="8.4f", V_SUPUESTA="7.6f", T_ARRANQUE="20", T_BATERIA="45", V_TURBINA="7.4f", ARRANQUE_IR="1")),
    # Siguetetas ultraligero, solo para la pista acotada del equipo. Motor 10:1 HPCB de 6 V: 1.5 A trabado, 0.15 A y 3300 rpm en vacío (ficha de Pololu).
    # par: 0.0185 N·m eléctricos menos 0.00185 de roce = 0.17 kg·cm publicados. Mismos supuestos que ultraligero/modelo.py.
    "siguetetas_ul": dict(cuerpo="siguetetas_ul", par=.01852, volt=7.6,
              c=dict(SL_XLINE16="1", PISTA_COMUN="1", SIN_REVERSA="1", PWM_LLENO="1", R_MOTOR="4.0f", VIA="0.185f", V_POR_MS="1.563f", V_MOTOR="7.6f", T_MOTOR="0.246f", A_AGARRE="17.3f", X_ADEL="0.005f", BRAZO="0.180f", X_IMU="0.084f", Y_IMU="0.014f"),
              sim="-DW0_6V=384.0 -DI0_6V=1.5 -DJ_RUEDA=3.5e-6 -DROCE=0.00185 -DR_BAT=0.06",
              placa=dict(V_LLENA="8.4f", V_SUPUESTA="7.6f", T_ARRANQUE="20", T_BATERIA="45", V_TURBINA="7.4f", ARRANQUE_IR="1")),
    # Siguetetas v3: los componentes originales sobre la PCB-chasis, solo para la pista acotada del equipo. ProFast con hoja de JSumo; eficiencia 0.88 supuesta (ultraligero/modelo.py).
    "siguetetas_v3": dict(cuerpo="siguetetas_v3", par=.00897, volt=7.6,
              c=dict(SL_XLINE16="1", PISTA_COMUN="1", SIN_REVERSA="1", PWM_LLENO="1", R_MOTOR="10.0f", VIA="0.190f", V_POR_MS="1.699f", V_MOTOR="7.6f", T_MOTOR="0.631f", A_AGARRE="15.2f", X_ADEL="0.005f", BRAZO="0.180f", X_IMU="0.066f", Y_IMU="-0.009f"),
              sim="-DW0_6V=353.1 -DI0_6V=0.6 -DJ_RUEDA=5.465e-6 -DROCE=0.00224 -DR_BAT=0.06",
              placa=dict(V_LLENA="8.4f", V_SUPUESTA="7.6f", T_ARRANQUE="20", T_BATERIA="45", V_TURBINA="7.4f", ARRANQUE_IR="1")),
    # Siguetetas v5: turbina sobre el eje y batería atrás, mismas piezas, solo para la pista acotada del equipo. ProFast con hoja de JSumo; eficiencia 0.88 supuesta (ultraligero/modelo.py).
    "siguetetas_v5": dict(cuerpo="siguetetas_v5", par=.00897, volt=7.6,
              c=dict(SL_XLINE16="1", PISTA_COMUN="1", SIN_REVERSA="1", PWM_LLENO="1", R_MOTOR="10.0f", VIA="0.190f", V_POR_MS="1.699f", V_MOTOR="7.6f", T_MOTOR="0.638f", A_AGARRE="18.0f", X_ADEL="0.005f", BRAZO="0.180f", X_IMU="0.033f", Y_IMU="-0.009f", ATASCO_CLARO="0.92f", ATASCO_DUDA="0.4f"),
              sim="-DW0_6V=353.1 -DI0_6V=0.6 -DJ_RUEDA=5.465e-6 -DROCE=0.00224 -DR_BAT=0.06",
              placa=dict(V_LLENA="8.4f", V_SUPUESTA="7.6f", T_ARRANQUE="20", T_BATERIA="45", V_TURBINA="7.4f", ARRANQUE_IR="1")),
    "c": dict(cuerpo="c", par=.0216, volt=11.1,
              c=dict(VIA="0.117f", V_POR_MS="1.910f", V_MOTOR="7.4f", T_MOTOR=f"{.212 * 1e-4 * 314.16 / (2 * .0216):.3f}f", A_AGARRE="23.0f", X_ADEL="0.005f", BRAZO="0.152f"), sim="-DI0_6V=1.6",
              placa=dict(V_LLENA="12.6f", V_SUPUESTA="11.4f", T_ARRANQUE="20", T_BATERIA="45", V_TURBINA="11.1f")),
    # d: Silverback a 12 V con convertidor boost, batería 2S. e: Silverback directo a la 2S.
    "d": dict(cuerpo="d", par=.0113, volt=12.0, fijo=12.0,
              c=dict(VIA="0.135f", V_POR_MS="2.292f", V_MOTOR="12.0f", T_MOTOR=f"{.241 * 1e-4 * 261.8 / (2 * .0113):.3f}f", A_AGARRE="16.0f", X_ADEL="0.005f", BRAZO="0.152f"),
              sim="-DW0_6V=261.8 -DI0_6V=0.8", placa=dict(V_LLENA="8.4f", V_SUPUESTA="12.0f", T_ARRANQUE="20", T_BATERIA="45", V_TURBINA="7.4f")),
    "a": dict(cuerpo="a", par=.0113, volt=7.2,
              c=dict(VIA="0.135f", V_POR_MS="2.292f", V_MOTOR="7.22f", T_MOTOR=f"{.235 * 1e-4 * 261.8 / (2 * .0113):.3f}f", A_AGARRE="16.0f", X_ADEL="0.005f", BRAZO="0.152f"),
              sim="-DW0_6V=261.8 -DI0_6V=0.8", placa=dict(V_LLENA="8.4f", V_SUPUESTA="7.6f", T_ARRANQUE="20", T_BATERIA="45", V_TURBINA="7.4f")),
}


def entorno(k):
    r = ROBOTS[k]
    d = "-DSALIDA=0.20 -DSL_REGLETA16 -DV_SUPUESTA=" + r["placa"]["V_SUPUESTA"] + " " + " ".join(f"-D{n}={v}" for n, v in r["c"].items()) + " " + r["sim"]
    if 'fijo' in r: d += " -DBOOST"
    return dict(FIJO=str(r.get('fijo', '')), CUERPO=r["cuerpo"], PAR=str(r["par"]), VOLT=str(r["volt"]), LLENA=r["placa"]["V_LLENA"].rstrip("f"), DEFS=d.strip())


if __name__ == "__main__":
    for n, v in entorno(sys.argv[1]).items():
        print(f'export {n}="{v}"')
