# Motor coreless 1020 de 53,000 rpm: qué se sabe y cuánto torque da

Motor del robot B2-E: [KLHRKNDGGO 1020, 3.7 a 7.4 V, 53,000 rpm, con piñón de 10 dientes](https://www.amazon.com.mx/KLHRKNDGGO-Coreless-53000RPM-Aircraft-Ultra-High/dp/B0DQW3NG5L).

**El vendedor no publica torque ni corriente de trabado.** Lo de abajo es una estimación con motores del mismo tamaño y velocidad. Varias fichas las leí por el resumen del buscador, no en su página. Hay que medir el motor real antes de confiar en estos números.

Estudio completo, con engranes, arranque y temperatura: [estudio_transmision_1020.md](estudio_transmision_1020.md).

## Torque aproximado, por motor, a 7.4 V

| Situación | Corriente | Motor solo | En la llanta con 6.6:1 | Empuje con llanta de 20 mm |
|---|---|---|---|---|
| Trabado, máximo teórico | 10 a 16 A | 135 a 210 g·cm (13 a 21 mN·m) | 800 a 1,250 g·cm (79 a 123 mN·m) | no se puede usar |
| Límite del driver (DRV8874, unos 3 A) | 3 A | 38 g·cm (3.7 mN·m) | 225 g·cm (22 mN·m) | 225 g |
| **Límite del programa** | 2.4 A | **30 g·cm (2.9 mN·m)** | **178 g·cm (17 mN·m)** | 178 g |
| Continuo | ~1.1 a 1.2 A | ~13 g·cm (1.3 mN·m) | ~80 g·cm (8 mN·m) | 80 g |
| Sin carga | 0.17 A | 0 | 0 | 53,000 rpm; ~8,000 rpm en la llanta |

Las cuentas usan 90 % de eficiencia en los engranes, que es un supuesto. Torque en la llanta = torque del motor × 6.6 × 0.90.

- **El torque de trabado no sirve para correr.** Son más de 10 A: quemaría el motor, el driver no los da y la llanta patina antes.
- **Lo que limita es el agarre.** En la simulación, con unos 200 g de succión, cada llanta aguanta cerca de 16 mN·m (160 g·cm) antes de patinar. Por eso 2.4 A alcanzan.
- **El calor sube con el cuadrado de la corriente.** A 2.4 A son de 3 a 4 W dentro de un motor de 8 g. Solo sirve en acelerones cortos.

## De dónde sale

Torque por amper: `k = (7.4 V − pérdidas) / velocidad = 7.3 / 5,550 rad/s ≈ 1.31 mN·m/A`. Depende casi solo de las rpm del anuncio, y coincide con la ficha NFP (13.5 g·cm/A). Lo que más cambia entre fabricantes es la resistencia, de 0.47 a 0.73 Ω, y de ella depende el torque de trabado.

| Motor 1020 a 7.4 V | rpm sin carga | Corriente sin carga | Trabado | Otros datos |
|---|---|---|---|---|
| [El mismo modelo con otro vendedor](https://www.amazon.com/Coreless-53000RPM-Aircraft-Ultra-high-Magnetic/dp/B0F837NYYW) | 53,000 (26,000 a 3.7 V) | 170 mA | no dice | 8.5 g |
| [NFP-D1020T-1437-C](https://nfpshop.com/product/10mm-dc-motor-20-8mm-length-7-4v-dc-model-nfp-d1020t-1437-c) | 51,500 | 180 mA | 209.55 g·cm, 15.74 A | 0.5 Ω, 27.7 W máximo, eficiencia de 78 % |
| [Micro-BLDC 1020](https://www.micro-bldcmotor.com/china-7-4v-10mm-brushed-coreless-motor-1020-dc-vibration-pmdc-electric-motor-14007983.html) | 50,300 | no dice | 159.2 g·cm, 10.13 A | nominal: 1.07 A y 13.45 (dice N·m; por tamaño debe ser g·cm o mN·m mal escrito) |
| [RIC-1020DT](https://www.ricmotor.com/details/1020-coreless-motor) | no encontrado | no encontrado | ~153 g·cm, 8.9 A | nominal ~15.8 g·cm |
| [NFP-D1020R, versión lenta](https://nfpmotor.com/products/premium-servo-brush-motor/10mm-hq-coreless-dc-motor-20mm-type-motor-nfp-d1020r.html) | 35,500 | 70 mA | 8.8 mN·m (90 g·cm), 4.43 A | 1.67 Ω |

**Cuidado: "1020" solo es el tamaño.** Hay versiones de 24,000 a 53,000 rpm con menos de la mitad del torque de trabado. Revisa que lleguen las de 53,000.

No encontré pruebas de banco confiables de este motor. Un [blog de AliExpress](https://www.aliexpress.com/s/wiki-ssr/article/1020-corel-motor-brushed-or-brushless) dice 182 g de empuje con hélice, pero es publicidad. Tampoco hallé vida útil ni temperatura máxima.

## Cómo medirlo en 10 minutos

1. **Resistencia:** con fuente limitada a 0.5 A y el eje detenido, mide el voltaje en las terminales. Dura 2 segundos. Resistencia = voltaje / 0.5. Repite en tres posiciones del eje y promedia.
2. **Velocidad y corriente sin carga:** a 7.4 V, con tacómetro óptico o con el sonido en una app de espectro.
3. **Torque por amper:** `k = (7.4 − corriente × resistencia) / (rpm × 0.1047)`, en N·m/A.
4. Pon los valores en `sim/veloz/sim/robots.py`, entrada `b2_e`, y vuelve a exportar.

Usa lentes: el motor pasa de 50,000 rpm.
