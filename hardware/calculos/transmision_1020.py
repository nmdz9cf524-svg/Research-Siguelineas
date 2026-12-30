"""Cálculos de hardware/estudio_transmision_1020.md. Uso: python3 transmision_1020.py  (sin librerías extra)
Robot del estudio: 200 g, turbina que suma 200 g de carga, dos motores 1020, reducción 6.6:1."""
from math import pi
g = 9.81
KGCM = 0.0980665                      # N·m por kg·cm
VN, RPM0, I0 = 7.4, 53000, 0.17       # anuncio y otro vendedor del mismo modelo
W0 = RPM0 * 2 * pi / 60
RES = dict(minimo=0.73, tipico=0.60, maximo=0.47)   # ohms: Micro-BLDC (7.4/10.13) y NFP (7.4/15.74); típico = promedio
kt = lambda R: (VN - I0 * R) / W0     # N·m/A
i, REX = 6.6, 0.2                     # reducción; ohms supuestos de batería, driver y cables
M, CARGA, JR = 0.200, 0.200, 2.6e-6   # kg, kg, kg·m2 por lado visto en la rueda (rotor supuesto x 6.6^2 + rin)
N = (M + CARGA) * g


def corre(D, V, Ilim, mu, eta=0.90, R=0.60, i=i, dt=1e-4, vmeta=None, xmeta=None, tmax=6):
    """Arranque en recta: motor con límite de corriente, llanta con límite de agarre. Devuelve v final, t y x."""
    k, r, v, x, t = kt(R), D / 2, 0.0, 0.0, 0.0
    meq = M + 2 * JR * (i / 6.6) ** 2 / r ** 2
    vf = V / (V if V else 1) * (V - I0 * (R + REX)) / k / i * r
    vmeta = vmeta if vmeta else (None if xmeta else 0.95 * vf)
    pico = 0
    while t < tmax:
        I = (V - k * v / r * i) / (R + REX)
        if Ilim: I = min(I, Ilim)
        F = min(2 * max(k * (I - I0), 0) * i * eta / r, mu * N)
        if xmeta and x >= xmeta or vmeta and v >= vmeta: break
        pico = max(pico, I); v += F / meq * dt; x += v * dt; t += dt
    return vf, v, t, x, pico


if __name__ == "__main__":
    print("Kv %.0f rpm/V   Kt ideal 1/Kv %.3f mN·m/A" % (RPM0 / VN, VN / W0 * 1e3))
    for n, R in RES.items():
        k = kt(R)
        for V in (7.4, 3.7):
            Is = V / R; T = k * Is; w = (V - I0 * R) / k
            print(f"{n:7s} R {R:.2f} Kt {k*1e3:.3f} | {V} V: Is {Is:5.1f} A  T {T:.4f} N·m = {T*1e3:5.1f} mN·m = {T/KGCM:.3f} kg·cm  rpm0 {w*30/pi:6.0f}  Pmax {T*w/4:4.1f} W  V²/R {V*V/R:5.1f} W")
    print("\nCon 6.6:1"); R = .60; k = kt(R)
    for V in (7.4, 3.7):
        T = k * V / R
        print(f"{V} V trabado", *(f"eta {e}: {T*i*e*1e3:.1f} mN·m = {T*i*e/KGCM:.3f} kg·cm;" for e in (.85, .90, .92)), "rpm rueda", round((V - I0 * R) / k * 30 / pi / i))
    print("rango 7.4 V trabado", [round(kt(RES[n]) * 7.4 / RES[n] * i * e * 1e3, 1) for n, e in (("minimo", .85), ("tipico", .9), ("maximo", .92))])
    for I in (1.1, 2.4, 3.0):
        T = k * (I - I0); print(f"I {I} A: motor {T*1e3:.2f} mN·m = {T/KGCM:.4f} kg·cm; rueda {T*i*.9*1e3:.1f} mN·m = {T*i*.9/KGCM:.3f} kg·cm; calor {I*I*.47:.1f} a {I*I*.73:.1f} W")
    print("\nN = %.2f N; agarre:" % N, {mu: (round(mu * N, 2), round(mu * N / M, 1)) for mu in (.8, 1.2)})
    for D in (.020, .022, .029):
        r = D / 2
        print(f"\nD {D*1e3:.0f} mm")
        for V in (7.4, 3.7): print(f"  {V} V: F trabado {2*k*V/R*i*.9/r:.1f} N  v sin carga {(V-I0*(R+REX))/k/i*r:.2f} m/s")
        for I in (2.4, 3.0): print(f"  {I} A: F dos llantas {2*k*(I-I0)*i*.9/r:.2f} N  a ideal {2*k*(I-I0)*i*.9/r/M:.1f}")
        for mu in (.8, 1.2): print(f"  corriente para llegar al agarre mu {mu}: {mu*N*r/2/(i*.9)/k+I0:.2f} A por motor")
        print("  masa equivalente %.0f g" % ((M + 2 * JR / r ** 2) * 1e3))
        for V, L in ((7.4, None), (7.4, 3.0), (7.4, 2.4), (3.7, None), (3.7, 2.4)):
            for mu in (.8, 1.2):
                a = corre(D, V, L, mu); b = corre(D, V, L, mu, vmeta=3.0); c = corre(D, V, L, mu, xmeta=1.0)
                print(f"  {V} V lim {L} mu {mu}: vmax {a[0]:.2f}; 95% en {a[2]:.2f} s y {a[3]:.2f} m; 3 m/s en {b[2]:.3f} s y {b[3]:.2f} m; 1 m en {c[2]:.3f} s, sale a {c[1]:.2f} m/s; pico {a[4]:.1f} A")
    print("\nRelación: tiempo en 1 m / 3 m, 7.4 V, 2.4 A, mu 1.2")
    for D in (.022, .029):
        print(D, [(x, round(corre(D, 7.4, 2.4, 1.2, i=x, xmeta=1)[2], 3), round(corre(D, 7.4, 2.4, 1.2, i=x, xmeta=3)[2], 3), round(corre(D, 7.4, 2.4, 1.2, i=x)[0], 1)) for x in (4, 5, 6.6, 8, 9, 10, 12)])
    print("\nCalor: ciclo de trabajo máximo a rotor parado para 2.4 A:", [round(2.4 * (r_ + REX) / 7.4, 2) for r_ in RES.values()], " corriente con 50 % y rotor parado:", [round(3.7 / (r_ + REX), 1) for r_ in RES.values()])
    print("calentamiento del cobre (1 g supuesto) trabado, °C/s:", [round(7.4 ** 2 / r_ / (.001 * 385)) for r_ in RES.values()], " a 2.4 A:", [round(5.76 * r_ / .385, 1) for r_ in RES.values()])
    print("continua con 67 °C/W (como el Faulhaber 1024) y 75 °C:", [round((75 / 67 / r_) ** .5, 2) for r_ in RES.values()])
    print("\nEngranes")
    for m, a, b in ((.3, 10, 33), (.5, 16, 32), (.3, 10, 66)):
        print(m, a, b, "i", b / a, "dp", round(m*a, 2), round(m*b, 2), "de", round(m*(a+2), 2), round(m*(b+2), 2), "a", round(m*(a+b)/2, 3), "contacto con el piso 22/29:", [round(D/2 - m*(b+2)/2, 2) for D in (22, 29)])
    for n, T in (("2.4 A", kt(.6)*2.4), ("trabado", kt(.6)*7.4/.6)):
        F1 = T/.0015; F2 = T*3.3*.95/.004
        print("dientes", n, "fuerza", round(F1, 1), round(F2, 1), "N; Lewis MPa: piñon/33T", round(F1/(2.4*.3*.37), 1), "16T", round(F2/(3*.5*.295), 1), "66T cara 3", round(F1/(3*.3*.42), 1))
