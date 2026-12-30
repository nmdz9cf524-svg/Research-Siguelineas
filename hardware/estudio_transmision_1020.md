# Estudio: dos motores 1020 a 7.4 V con reducción 6.6:1

Robot del estudio: **200 g, 12 × 7 cm, turbina que suma 200 g de carga, batería 2S (7.4 V)**. Es más chico que el [B2-E](modelo_3d_robot_b2_e/), que mide 21 × 16 cm y pesa 223 g; al final se comparan.

> Todo es cálculo. Nada se ha construido ni medido. **S** marca un valor supuesto. Alguien con experiencia debe revisarlo antes de fabricar.

Los números salen de [`calculos/transmision_1020.py`](calculos/transmision_1020.py): `python3 transmision_1020.py`.

## Veredicto

**Viable solo con límite de corriente. Sin él, es demasiado agresiva: el motor puede quemarse en menos de un segundo si se atora.**

- **Con llanta de 22 mm está bien equilibrada.** Con 2.4 A por motor llega justo al límite de agarre (μ = 0.8).
- **Con llanta de 29 mm es subóptima.** Pierde 24 % de fuerza y gana una velocidad (12 m/s) que no cabe en ninguna pista.
- **6.6:1 es algo corta.** Con 22 mm conviene **8:1 a 9:1**; con 29 mm, **10:1**.
- **Los 7.4 V casi no ayudan debajo de 3 m/s.** Sirven para seguir empujando arriba de eso.

---

## Fase 1. El motor

### Qué es

| Dato | Valor | Fuente |
|---|---|---|
| Tamaño | **1020** (Ø10 × 20.7 mm), no 720 ni 8520 | [anuncio](https://www.amazon.com.mx/KLHRKNDGGO-Coreless-53000RPM-Aircraft-Ultra-High/dp/B0DQW3NG5L) |
| Eje y piñón | Ø1.4 mm; 10 dientes, Ø3.5 mm | anuncio |
| Voltaje | **3.7 a 7.4 V** | anuncio |
| Velocidad sin carga | 53,000 rpm a 7.4 V; 26,000 a 3.7 V | [mismo modelo, otro vendedor](https://www.amazon.com/Coreless-53000RPM-Aircraft-Ultra-high-Magnetic/dp/B0F837NYYW) |
| Corriente sin carga | 170 mA a 7.4 V; 100 mA a 3.7 V | mismo |
| Peso | 8.5 g | mismo |
| Resistencia | **no publicada**; 0.47 a 0.73 Ω por equivalentes | abajo |
| Corriente y torque de trabado | **no publicados**; estimados abajo | |

**Sobre el voltaje:** la mayoría de estos motores son de 3.7 V, pero este se anuncia hasta 7.4 V. Es su máximo, sin margen: la batería 2S recién cargada da 8.4 V (13 % arriba, unas 60,000 rpm).

### Motores equivalentes

| Motor 1020 a 7.4 V | rpm | Trabado | Resistencia (V / I) |
|---|---|---|---|
| [NFP-D1020T-1437-C](https://nfpshop.com/product/10mm-dc-motor-20-8mm-length-7-4v-dc-model-nfp-d1020t-1437-c) | 51,500 | 209.55 g·cm, 15.74 A | 0.47 Ω |
| [Micro-BLDC 1020](https://www.micro-bldcmotor.com/china-7-4v-10mm-brushed-coreless-motor-1020-dc-vibration-pmdc-electric-motor-14007983.html) | 50,300 | 159.2 g·cm, 10.13 A | 0.73 Ω |
| [RIC-1020DT](https://www.ricmotor.com/details/1020-coreless-motor) (rpm no encontradas; solo para comparar) | – | ~153 g·cm, 8.9 A | 0.83 Ω |

Leí estas fichas por el resumen del buscador. Uso las dos primeras porque giran casi igual que el nuestro: mínimo = 0.73 Ω, máximo = 0.47 Ω, típico = 0.60 Ω (promedio).

### Torque sin reducción

$$\omega_0 = 53000 \cdot \frac{2\pi}{60} = 5550\ \text{rad/s}$$

$$K_t = \frac{V - I_0 R}{\omega_0} = \frac{7.4 - 0.17 \cdot 0.60}{5550} = 1.31\ \text{mN·m/A}$$

Comprobación: la ficha NFP da 13.5 g·cm/A = 1.32 mN·m/A.

$$I_s = \frac{V}{R} = \frac{7.4}{0.60} = 12.3\ \text{A} \qquad \tau_s = K_t I_s = 16.2\ \text{mN·m}$$

| Trabado | Voltaje | Corriente | N·m | mN·m | kg·cm |
|---|---|---|---|---|---|
| Mínimo | 7.4 V | 10.1 A | 0.0133 | 13.3 | 0.136 |
| **Típico** | **7.4 V** | **12.3 A** | **0.0162** | **16.2** | **0.165** |
| Máximo | 7.4 V | 15.7 A | 0.0208 | 20.8 | 0.212 |
| Mínimo | 3.7 V | 5.1 A | 0.0066 | 6.6 | 0.068 |
| Típico | 3.7 V | 6.2 A | 0.0081 | 8.1 | 0.083 |
| Máximo | 3.7 V | 7.9 A | 0.0104 | 10.4 | 0.106 |

### Con reducción 6.6:1

$$\tau_{rueda} = \tau_{motor} \cdot 6.6 \cdot \eta \qquad n_{rueda} = \frac{n_{motor}}{6.6}$$

| Por motor | Motor solo | Rueda, η = 0.85 | Rueda, η = 0.90 | Rueda, η = 0.92 | rpm en la rueda, sin carga |
|---|---|---|---|---|---|
| Trabado, 7.4 V | 16.2 mN·m | 91.0 mN·m | **96.3 mN·m (0.98 kg·cm)** | 98.5 mN·m | **8,030** |
| Trabado, 3.7 V (PWM 50 %) | 8.1 mN·m | 45.5 mN·m | 48.2 mN·m (0.49 kg·cm) | 49.2 mN·m | 3,960 |
| **Útil: límite de 2.4 A** | 2.9 mN·m | 16.4 mN·m | **17.4 mN·m (0.18 kg·cm)** | 17.8 mN·m | |
| Continuo: 1.1 A | 1.2 mN·m | 6.9 mN·m | 7.3 mN·m (0.07 kg·cm) | 7.4 mN·m | |

Rango completo de trabado a 7.4 V: de 75 a 126 mN·m (0.76 a 1.29 kg·cm).

**La eficiencia puede ser menor.** Las [cajas miniatura de engranes rectos de Orbray](https://orbray.com/en/product/dccorelessmotor/gearhead_ssg10.html) dan 73 % con 3 etapas, cerca de 90 % por etapa. Con dos etapas serían 81 %: 10 % menos torque que en la tabla.

**3.7 V por PWM al 50 % no protege al motor:** trabado, todavía pasan 6.2 A.

---

## Fase 2. Los engranes

### ¿Una o dos etapas?

El piñón de 10 dientes ya viene puesto. Para 6.6:1 en una etapa, el engrane de la llanta necesita 66 dientes.

| Opción | Engranes | Diámetro del engrane de la llanta | Libra el piso, llanta 22 mm | Libra el piso, llanta 29 mm |
|---|---|---|---|---|
| Una etapa | 10 → 66, m 0.3 | 20.4 mm | 0.8 mm: **no**, muy poco | **4.3 mm: sí** |
| Dos etapas | 10 → 33, m 0.3 y 16 → 32, m 0.5 | 17.0 mm | **2.5 mm: sí** | 6.0 mm |

**Llanta de 22 mm: dos etapas. Llanta de 29 mm: una sola**, que es más simple, ligera y eficiente.

### Geometría

$$d_p = m Z \qquad d_e = m (Z + 2) \qquad a = \frac{d_{p1} + d_{p2}}{2}$$

| Engrane | m | Z | Primitivo | Exterior | Ancho | Material |
|---|---|---|---|---|---|---|
| Piñón del motor | 0.3 | 10 | 3.0 | 3.6 | 4.0 | latón, incluido |
| Intermedio, grande | 0.3 | 33 | 9.9 | 10.5 | 2.4 | POM |
| Intermedio, chico | 0.5 | 16 | 8.0 | 9.0 | 3.5 | POM, una pieza con el anterior |
| Corona de la rueda | 0.5 | 32 | 16.0 | 17.0 | 3.0 | POM |
| *Una etapa: corona* | *0.3* | *66* | *19.8* | *20.4* | *3.0* | *POM* |

Medidas en mm. El anuncio muestra el piñón de 3.5 mm: por eso se supone módulo 0.3 (**S**). **Medirlo antes de mandar a hacer los engranes.**

$$i = \frac{33}{10} \cdot \frac{32}{16} = 3.3 \cdot 2 = 6.6 \qquad\qquad i = \frac{66}{10} = 6.6$$

| Par | Distancia entre centros |
|---|---|
| 10 y 33, m 0.3 | (3.0 + 9.9) / 2 = **6.45 mm** |
| 16 y 32, m 0.5 | (8.0 + 16.0) / 2 = **12.00 mm** |
| 10 y 66, m 0.3 | (3.0 + 19.8) / 2 = **11.40 mm** |

**Fuerza en los dientes** (Lewis, sin factores de servicio):

$$\sigma = \frac{F}{b\,m\,Y}$$

| | A 2.4 A | Trabado, 12.3 A |
|---|---|---|
| Engrane de 33 | 8 MPa | **41 MPa** |
| Engrane de 16 | 6 MPa | 29 MPa |
| Corona de 66 (una etapa) | 6 MPa | 29 MPa |

Para dientes de POM tomé un límite de 20 a 30 MPa (**S**). Con límite de corriente trabajan holgados; con el motor trabado a 7.4 V podrían romperse. Es otra razón para limitar la corriente.

### Rueda, eje y baleros

- **Eje fijo** de acero 4140 pretemplado de 3 mm, de lado a lado. No gira.
- **Rueda libre** sobre dos baleros **MR63ZZ** (3 × 6 × 2.5 mm), lo más separados posible.
- **La corona va pegada al rin.** El giro pasa del engrane al rin; el eje no transmite torque.
- **Engrane intermedio** sobre dos baleros **MR52ZZ** (2 × 5 × 2.5 mm) y un perno M2 fijo.
- **Juego axial:** un tubo separador entre las pistas de adentro, 0 a 0.10 mm más largo que la distancia entre los asientos. Se aprieta tuerca, balero, separador, balero y tope. Así el balero no se aplasta. Lainas de 0.1 mm para ajustar.
- **Juego radial:** asiento del balero en el rin con ajuste H7. Separar los baleros al menos 1.5 veces su diámetro (9 mm) para que la rueda no cabecee.
- **Placa de aluminio** por lado con los tres centros maquinados a ±0.03 mm. Dejar 0.03 a 0.05 mm de juego entre dientes.

**¿Cabe en 7 cm de ancho?** Los dos motores en línea ocupan 42 mm; con placas y dos etapas quedan solo unos 4 mm por llanta. Hay que **escalonarlos**: un motor delante del eje y otro detrás, traslapados. Así ocupan unos 22 mm:

$$70 - 22 - 2\,(3 + 6.5) = 29\ \text{mm} \Rightarrow \text{unos 14 mm por llanta}$$

Con una etapa (llanta de 29 mm) quedan unos 17 mm por llanta. Esto es un cálculo de espacio, no un modelo 3D.

---

## Fase 3. Rendimiento en recta a 7.4 V

### Agarre

$$N = (0.200 + 0.200) \cdot 9.81 = 3.92\ \text{N} \qquad F_{max} = \mu N$$

| μ | Fuerza máxima | Aceleración máxima (F / 0.200 kg) |
|---|---|---|
| 0.8 | 3.14 N | 15.7 m/s² (1.6 g) |
| 1.2 | 4.71 N | 23.5 m/s² (2.4 g) |

Supone que todo el peso cae en las llantas. La rueda loca carga una parte, así que el agarre real es menor.

### Fuerza de los motores

$$F_t = \frac{2\,\tau_{rueda}}{r}$$

| | Llanta 22 mm | Llanta 29 mm |
|---|---|---|
| Fuerza trabado (teórica) | 17.5 N: patina | 13.3 N: patina |
| **Fuerza a 2.4 A** | **3.17 N** | **2.40 N** |
| Aceleración ideal a 2.4 A | 15.8 m/s² | 12.0 m/s² |
| Corriente para llegar al agarre, μ = 0.8 | 2.4 A | 3.1 A |
| Corriente para llegar al agarre, μ = 1.2 | 3.5 A | 4.5 A |
| **Velocidad máxima teórica, 7.4 V** | **9.2 m/s** | **12.1 m/s** |
| Velocidad máxima teórica, 3.7 V | 4.5 m/s | 6.0 m/s |

$$v_{max} = \frac{V - I_0 R_{total}}{K_t \cdot 6.6} \cdot r$$

$R_{total}$ incluye 0.2 Ω de batería, driver y cables (**S**).

### Arranque simulado

Paso a paso cada 0.1 ms, con límite de agarre y de corriente. Suma la inercia de rotores y ruedas: el robot se siente de 243 g con llanta de 22 mm y de 225 g con la de 29 (**S**; es un valor conservador). No incluye la resistencia del aire ni del faldón.

| Llanta | Voltaje | Límite | μ | 0 a 3 m/s | 1 m desde parado | 95 % de la máxima |
|---|---|---|---|---|---|---|
| **22 mm** | 7.4 V | 2.4 A | 0.8 | **0.23 s, 0.35 m** | **0.39 s** | 0.81 s, 4.1 m |
| 22 mm | 7.4 V | 2.4 A | 1.2 | 0.23 s, 0.35 m | 0.39 s | 0.81 s, 4.1 m |
| 22 mm | 7.4 V | 3.0 A | 1.2 | 0.18 s, 0.27 m | 0.35 s | 0.70 s, 3.7 m |
| 22 mm | 3.7 V | 2.4 A | 0.8 | 0.24 s, 0.38 m | 0.42 s | 0.57 s, 1.7 m |
| 29 mm | 7.4 V | 2.4 A | 0.8 | 0.28 s, 0.42 m | 0.43 s | 1.30 s, 8.7 m |
| 29 mm | 3.7 V | 2.4 A | 0.8 | 0.28 s, 0.42 m | 0.44 s | 0.92 s, 3.5 m |

- **A 3 m/s se llega casi igual con 3.7 que con 7.4 V.** Lo que manda es la corriente, no el voltaje.
- **La velocidad máxima no se alcanza:** pide 4.1 m de recta, sin contar el frenado.
- **En curva manda el agarre.** Con μ = 0.8 y radio de 10 cm: √(15.7 × 0.10) = 1.25 m/s, con cualquier motor.

### ¿Qué relación conviene?

Tiempo desde parado, 7.4 V, 2.4 A, μ = 1.2:

| Relación | 22 mm: 1 m | 22 mm: 3 m | 22 mm: máxima | 29 mm: 1 m | 29 mm: 3 m | 29 mm: máxima |
|---|---|---|---|---|---|---|
| 5 | 0.433 s | 0.750 s | 12.2 m/s | 0.485 s | 0.840 s | 16.0 m/s |
| **6.6** | 0.392 s | 0.682 s | 9.2 m/s | 0.432 s | 0.749 s | 12.1 m/s |
| 8 | 0.370 s | **0.667 s** | 7.6 m/s | 0.403 s | 0.698 s | 10.0 m/s |
| 9 | 0.360 s | 0.675 s | 6.8 m/s | 0.387 s | 0.677 s | 8.9 m/s |
| 10 | **0.357 s** | 0.697 s | 6.1 m/s | 0.376 s | **0.668 s** | 8.0 m/s |
| 12 | 0.384 s | 0.784 s | 5.1 m/s | **0.359 s** | 0.677 s | 6.7 m/s |

La mejora llega a 9 % en 1 m, siempre que las llantas tengan μ cercano a 1.2. Con μ = 0.8 y llanta de 22 mm, la fuerza ya está al límite y cambiar la relación solo baja la corriente.

### ¿Aguanta el motor 7.4 V?

$$P = \frac{V^2}{R}$$

| | 3.7 V | 7.4 V |
|---|---|---|
| Corriente trabado, típica | 6.2 A | 12.3 A |
| **Calor trabado** | 23 W (19 a 29) | **91 W (75 a 117)** |
| Velocidad sin carga | 26,100 rpm | 53,000 rpm |
| Potencia mecánica máxima teórica | 5.5 W | 22.5 W |

El doble de voltaje da el doble de torque, pero **cuatro veces más calor**.

- **Trabado a 7.4 V:** con 1 g de cobre (**S**), el devanado sube 200 a 300 °C por segundo. Puede quemarse en menos de un segundo.
- **A 2.4 A:** suelta 2.7 a 4.2 W y el cobre sube 7 a 11 °C por segundo. Sirve para acelerones de décimas.
- **Continuo:** el [Faulhaber 1024](https://www.im-tek.com/docs/faulhaber-1024k003sr-dc-micromotor-505630.pdf), también de 10 mm, tiene 16 + 51 K/W. Con 75 °C de aumento permitido (**S**):

$$I_{cont} = \sqrt{\frac{75 / 67}{R}} = 1.2\ \text{a}\ 1.5\ \text{A}$$

Coincide con los 1.07 A nominales del Micro-BLDC. Recomiendo **1.1 A de promedio**.

- **Escobillas:** se gastan más rápido por la chispa a alta corriente y por girar a 53,000 rpm. No encontré vida útil publicada: llevar motores de repuesto.
- **Imanes:** los de neodimio comunes pierden fuerza de forma permanente cerca de los 80 °C. Que el bote no pase de 60 °C. Si después de enfriarse gira más rápido sin carga que cuando era nuevo, el imán ya se debilitó.

### Cómo hacer que sobreviva

1. **Limitar la corriente, no el PWM.** Un PWM fijo de 50 % deja pasar 4 a 5.5 A con el rotor parado. El límite debe crecer con la velocidad:

$$D_{max} = \frac{K_t\,\omega + I_{lim}\,(R + 0.2)}{V_{bat}}$$

   Parado y con 2.4 A: 22 a 30 % de PWM. Cerca de la velocidad máxima: 100 %.

2. **Dos límites:** pico de 2.4 A y promedio de 1.1 A.
3. **PWM de 80 kHz.** Con unos 20 µH de inductancia (**S**), la corriente brinca 4.6 A a 20 kHz y 1.2 A a 80 kHz. El [DRV8874](https://ti.com/document-viewer/DRV8874/datasheet/recommended-operating-conditions-md-roc-sf1-sf2-sf1) admite hasta 100 kHz.
4. **Paro por atasco:** cortar si hay corriente máxima sin giro. El B2-E corta a los 0.8 s: a 2.4 A son unos 9 °C.
5. **Medir la temperatura** del bote después de cada vuelta de prueba.

El programa del B2-E ya hace 1 (pico de 2.4 A), 3 y 4. **No lleva la cuenta del promedio de corriente**, y no se ha probado en una tarjeta.

---

## Fase 4. Comparación y recomendaciones

| | Motor solo, 7.4 V | Con 6.6:1, 7.4 V | Con 6.6:1, 3.7 V |
|---|---|---|---|
| Velocidad sin carga | 53,000 rpm | 8,030 rpm | 3,960 rpm |
| Torque trabado | 16.2 mN·m | 96.3 mN·m | 48.2 mN·m |
| Torque a 2.4 A | 2.9 mN·m | 17.4 mN·m | 17.4 mN·m |

| | Llanta 22 mm | Llanta 29 mm |
|---|---|---|
| Etapas | 2 | **1** |
| Fuerza a 2.4 A | **3.17 N** | 2.40 N |
| 1 m desde parado (μ = 0.8) | **0.39 s** | 0.43 s |
| Velocidad máxima teórica | 9.2 m/s | 12.1 m/s |
| Relación recomendada | 8:1 a 9:1 | 10:1 |

### Qué haría yo

1. **Llanta de 22 mm**, dos etapas, a 7.4 V con límite de 2.4 A.
2. **Subir la relación a 8.25:1** si las llantas agarran bien: 10 → 33 (m 0.3) y 14 → 35 (m 0.5). La corona mediría 18.5 mm y libraría el piso por 1.75 mm.
3. **Si se queda la llanta de 29 mm:** una etapa y 9:1, 10 → 90 con m 0.25, **solo si se cambia el piñón**. La corona mediría 23 mm.
4. **Medir primero** resistencia, rpm y piñón: [cómo hacerlo](motor_1020.md#cómo-medirlo-en-10-minutos).

### Contra la simulación completa del B2-E

Este estudio solo mira una recta. El B2-E ya corre en la pista complicada del simulador, con curvas, figuras y sensores: [resultados](modelo_3d_robot_b2_e/#resultado-en-simulación). Ahí el cuello de botella son las curvas, donde manda el agarre y no el motor.

Esta revisión puede haber pasado cosas por alto.
