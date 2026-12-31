# ¿Cuánto se gana con piezas como las del FujitoraBot?

Referencia: [OPRobots/FujitoraBot](https://github.com/OPRobots/FujitoraBot) (GPL-3). Aquí no hay código suyo, solo se estudió cómo está hecho.

**De su repositorio:** 2 motores 1306 de 2700 KV, ventilador centrífugo con motor 1104 de 4000 KV, ESC 4 en 1 de 14 A, LiPo 3S de 380 mAh, 16 sensores QRE1113,
STM32F405, encoders AS5040, 11.7 cm entre llantas. Control a unos 1000 Hz con PID de la línea y PID de velocidad. Su menú tiene velocidades de 0.5 a 5 m/s;
eso es lo que se le puede pedir, no una velocidad medida.

**Supuestos nuestros, sin confirmar:** succión de 500 g y 1 kg, peso de 200 g, engranes 5:1, llanta de 25.5 mm, agarre de 0.9 y sensores a 13 cm del eje.
El simulador usa nuestro programa, sin encoders. No es una copia del FujitoraBot ni su velocidad real.

| Pista | Siguetetas (220 g) | Piezas tipo Fujitora, 500 g | Piezas tipo Fujitora, 1 kg |
|---|---|---|---|
| Común (curvas de 15 a 40 cm) | 6.7 s | 5.87 s, 999 de 1000 | 4.98 s, 1000 de 1000 |
| Abierta (curvas de 40 a 60 cm) | 8.96 s | 7.76 s, 997 de 1000 | 6.34 s, 1000 de 1000 |

Con esos motores y solo 220 g de succión: 6.77 s en la común (160 de 160) y 9.21 s en la abierta (159 de 160), sin afinar para esa succión.
Es casi lo mismo que el Siguetetas: **sin más succión, cambiar motores casi no ayuda.**

Los tiempos del Siguetetas son de otras pistas al azar del mismo tipo.

Repetir: `SUC=1000 python3 examen.py comun_1000g.json vel 8000 8250 4`
