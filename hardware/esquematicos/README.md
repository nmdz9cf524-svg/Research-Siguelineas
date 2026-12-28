# Esquemático de la tarjeta

`blackpill_f411_v3.1.pdf` es el esquemático de la **Black Pill STM32F411CEU6 V3.1** de WeAct Studio, la tarjeta de los dos robots.

- Copiado sin cambios de [WeActStudio.MiniSTM32F4x1](https://github.com/WeActStudio/WeActStudio.MiniSTM32F4x1/tree/master/Hardware) (commit `6a7f7d4`). Los derechos son de WeAct Studio y su repositorio no indica licencia.
- Las tarjetas sin el logotipo de WeAct y la versión "V3.1" son copias y pueden cambiar.

## Lo que importa para el robot

- **Alimentación:** por el pin 5V. Un diodo (D4) evita que esos 5 V regresen al USB; no unir el puente SB1.
- **Pines y 5 V:** según la [hoja de datos](https://www.st.com/resource/en/datasheet/stm32f411ce.pdf), casi todos aguantan 5 V como entrada digital, pero **no en modo analógico**. PA0 y PB5 no los aguantan nunca.
- **Memoria opcional U3:** usa PA4 a PA7. Dejarla sin soldar si esos pines se ocupan.
- **PA11 y PA12** son del USB. **PC13** es el LED azul y **PA0** el botón KEY.

# Módulo del giroscopio BMI270

Es el [DevLab UE0068 de UNIT Electronics](https://github.com/UNIT-Electronics-MX/unit_devlab_i2c_bmi270_6_axis_imu_sensor). Ahí están su esquemático y su hoja de datos; no se copian aquí porque el esquemático prohíbe reproducirlo.

- **VCC a 5 V.** Trae un regulador AP2112K de 3.3 V; la hoja de datos pide de 3.6 a 6 V. El README del repositorio dice 3.3 V y no coincide con el esquemático.
- **Señales a 3.3 V.**
- **SB1 abierto** para usarlo por SPI.
