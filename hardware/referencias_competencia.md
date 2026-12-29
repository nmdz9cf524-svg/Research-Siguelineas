# Robots de competencia que tomamos de referencia

Consulta: 29 de diciembre de 2026. Solo tomamos ideas y proporciones; **no copiamos archivos** de ninguno. Los logros son los que publica cada equipo, no los comprobé.

| Robot | Qué publica | Medidas y piezas | Qué usamos en el B |
|---|---|---|---|
| [EVA-RT](https://github.com/EXOTIC-TEAM-MX/eva-rt), Exotic Team MX (México) | 1.º y 2.º lugar en All Chile Robot Contest 2025 | 117 × 146 × 38 mm, 89 g, placa de 1 mm, 12 sensores, turbina centrífuga, 2S | Regleta sobre dos varillas con abrazaderas; faldón de película con esquinas dobladas; batería atravesada atrás |
| [FujitoraBot](https://github.com/OPRobots/FujitoraBot), OPRobots (España) | Se presenta como "el más rápido de España" | Placa principal de 99.6 × 100 mm y 0.8 mm; 16 sensores en arco; motores sin escobillas; 3S 380 mAh | Placa corta que sirve de chasis; regleta de 16 adelante |
| [DragonBot](https://github.com/OPRobots/DragonBot), OPRobots | Velocista con succión centrífuga | Placa de 137 × 117 mm y 1.6 mm con soportes impresos; 12 sensores | Soportes impresos atornillados a la placa |
| [HyperTwo](https://github.com/vxksnz/seguidorlinea_hypertwo) | Diseño completo abierto | Placa de 120 × 90 mm, turbina EDF centrada, 16 sensores, 3S | Turbina centrada justo delante del eje; brazos con ajuste. Es el más parecido al nuestro |
| [HyperLine V3](https://github.com/andreipopescufilimon/HyperLine-Robotics-Line-Follower-V3), equipo JSumo | Dice que ganó InfoMatrix por más de 2 s | Unos 100 g, 16 sensores, varillas de carbono de 2 mm, sin turbina | Menos peso antes que más piezas |
| [JSUMO_LF 2024](https://github.com/andreipopescufilimon/line-follower-robochallenge-2024) | Lugar 20 de 56 en Turbo, RoboChallenge 2024 | EDF de 30 mm, ESC de 30 A, 3S 450 mAh, 16 sensores | Confirma nuestra combinación de turbina, ESC y batería |
| [robotRacers2026](https://github.com/Robotica-UDD/robotracers2026) | Guía de diseño | 3S, 2 DRV8874, 16 sensores | Mismos drivers; giroscopio lejos de la turbina |
| [Micromouse VIT](https://github.com/n0tRoshan/Micromouse) | Diseño de estudiantes basado en ganadores de APEC 2026 | Faldón a 1.3 mm del piso, succión centrada cerca del eje | La succión debe caer sobre las llantas, no sobre la rueda loca |
| [LFR Suction Chassis](https://github.com/gsgaurav0/line-follower-cad-model) | Chasis imprimible | Brazos con barrenos cada 10 mm | Distancia de la regleta ajustable |

También revisamos [Scorpion](https://github.com/d4emond/scorpion-line), [Yantrika](https://github.com/yantrika/OpenSource_PCB_Yantrika) y [line_follower de Harold Murcia](https://github.com/HaroldMurcia/line_follower).

## Lo que tienen en común

1. Motores hasta atrás y turbina centrada justo delante del eje.
2. La placa electrónica **es** el chasis, de 0.8 a 1.6 mm.
3. La regleta va sola adelante, con muy poco peso, y casi siempre se puede acercar o alejar.
4. 12 a 16 sensores y llantas anchas de silicón o esponja.
5. Los ganadores más ligeros usan **turbina centrífuga** en lugar de EDF. No encontré una lista para comprar en México, así que el B sigue con la EDF de 30 mm. Es la mejora natural para una segunda versión.

## Licencias

HyperTwo: CERN-OHL-S (hardware) y GPL-3.0 (código). EVA-RT: AGPL-3.0. FujitoraBot: GPL-3.0. DragonBot: GPL-2.0. JSUMO_LF, robotRacers, Micromouse y Yantrika: MIT. HyperLine V3, Scorpion, LFR Suction Chassis y line_follower no traen licencia: se pueden mirar, no copiar.
