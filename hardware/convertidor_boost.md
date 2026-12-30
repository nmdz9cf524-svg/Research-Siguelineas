# Convertidor boost: qué es y si conviene

**Recomendación: no ponerlo.** Se comparó en la simulación y salió peor.

| Robot A con… | Vueltas completas (de 96) | Tiempo promedio |
|---|---|---|
| Micromotor Pololu HP 10:1 a 7.4 V | 96 | 20.15 s |
| Silverback con boost a 12 V | 67 | 18.66 s |
| **Silverback directo a 7.4 V** (elegido) | 92 | **17.91 s** |

Cada opción se afinó por separado y corrió en las mismas pistas. Fue una comparación para elegir motor, no la validación final.

## Cómo funciona

Sube el voltaje de la batería con una bobina, un interruptor, un diodo y un capacitor:

1. **Interruptor cerrado:** la corriente llena la bobina de energía. El capacitor alimenta la carga.
2. **Interruptor abierto:** la bobina suelta esa energía y su voltaje se suma al de la batería. Pasa por el diodo y carga el capacitor.

Esto se repite miles de veces por segundo. Cuanto más tiempo pasa cerrado, más sube el voltaje. Si *D* es la parte del tiempo que está cerrado ([Texas Instruments, SLVA372](https://www.ti.com/lit/SLVA372)):

`D = 1 − (Ventrada × eficiencia) / Vsalida`

**No regala energía:** si sube el voltaje, pide más corriente. De 7.4 a 9 V con 90 % de eficiencia, cada amper de salida son 1.35 A de la batería.

## Para qué serviría aquí

La batería baja de voltaje al gastarse y el robot corre distinto al final. Con un boost, los motores reciben siempre lo mismo. Aquí el programa ya compensa eso calculando el voltaje. El Pololu 3pi lo hace: sus motores van a [9.25 V fijos](https://www.pololu.com/docs/0J21/5.b).

| Uso | ¿Conviene? | Por qué |
|---|---|---|
| Motores del robot A | No | Pesa más y en la simulación falló más (tabla de arriba) |
| Motores de los robots B1 y B2 | No | La 3S ya da hasta 12.6 V: el B1 los usa casi directos y el B2 los limita a 7.4 V |
| Turbina | **No** | Pide cerca de 20 A, demasiado para estos módulos. Más voltaje del suyo puede reventarla |
| Tarjeta y sensores | No | Necesitan bajar voltaje, no subirlo. Eso ya lo hace el MP1584 |

## Si aun así lo prueban en el robot A

- **Salida arriba de 8.4 V:** un boost no puede dar menos que la batería llena.
- **Módulos:** [XL6009](https://uelectronics.com/producto/xl6009-elevador-de-voltaje-boost-step-up-10w-3a/) (4 A de entrada anunciados) o [Pololu U3V70A](https://www.pololu.com/product/2890) (3.9 g). El [MT3608](https://uelectronics.com/producto/modulo-regulador-mt3608-step-up-5-28v-2a/), de 2 A, queda corto para dos motores.
- **Al frenar, los motores devuelven corriente** y el boost no la deja pasar a la batería. Hace falta un capacitor grande y un diodo TVS en su salida.
- **Ajustarlo con multímetro antes de conectar el driver.**
