# Registro de iteraciones

El diseño original está en `../modelo_3d_siguetetas/` y no se tocó. Sus huellas SHA-256 están en `versiones/respaldo_original.sha256`. La propuesta con otros componentes (`../modelo_3d_siguetetas_ul/`) se descartó.

Todo es cálculo o simulación. Nada se ha construido.

## Antes del CAD: dónde poner las cosas

Cada arreglo se reajustó y corrió 200 vueltas nuevas. Pesos estimados, no de CAD.

| Arreglo | Normal | Día difícil | Decisión |
|---|---|---|---|
| Vía 190, sensores a 180 mm | 9.63 s, 200/200 | 10.67 s, 200/200 | **Elegido** |
| Vía 130, motores espalda con espalda | 9.77 s, 200/200 | 10.93 s, 197/200 | Ahorra 2 g y es más lento |
| Sensores a 160 mm | 9.93 s | 11.02 s, 199/200 | Más lento |
| Sensores a 195 mm | 9.56 s, 200/200 | 10.46 s, 199/200 | Gana centésimas y pierde una vuelta |
| Sensores a 210 mm | 9.52 s, 200/200 | 10.37 s, 198/200 | Gana centésimas y pierde dos vueltas |
| Vía 205 | 9.67 s | 10.71 s | Sin ganancia |
| Rueda loca al frente | 9.61 s | 10.58 s | Empate; atrás deja la nariz más corta |

## Versiones

| Versión | Peso en CAD¹ | Primeras vibraciones | Qué mejoró | Qué empeoró | Destino |
|---|---|---|---|---|---|
| v1 | 192.6 g | 32, 35, 49 Hz | Una sola placa de 1.0 mm sustituye chasis, cuna, guías, tubos y portasensor | Los brazos y la zona de motores se doblan; abrazadera con margen 0.4 | Descartada |
| v2 | 192.2 g | 39, 90, 105 Hz | Placa de 0.8 mm con refuerzos de canto: el doble de rígida con el mismo peso | Cinco piezas más que soldar | Base de la v3 |
| **v3** | **194.7 g**² | 38, 88, 104 Hz | Piezas impresas que pasan la prueba por capas; cobre contado; ranuras fabricables | 2.5 g más, de los que 2.1 son cobre que antes no se contaba | Sustituida por la v4 |
| **v4** | **195.0 g**² | 38, 88, 104 Hz; con todos los pesos³, 38, 51, 81 Hz | La jaula aprieta la turbina; 5 mm libres sobre su motor; XT30 atrás y destapado | 0.3 g más; en día difícil completa 499 de 500, antes 500 | Sustituida por la v5 |
| **v5** | **198.3 g**² | 36, 37, 69 Hz³ | Turbina sobre el eje y batería atrás: 9.32 s y 10.18 s, 500 de 500 en las dos. Placa con todas las pistas. Regleta con medidas oficiales. Asiento de la rueda loca más largo | 3.3 g más; 12 % más inercia de giro; la primera vibración baja 2 Hz | **Vigente** |

¹ Sin alarma ni cables. ² Con cobre en la placa; las otras no lo cuentan. ³ Las vibraciones de v1 a v3 y de las variantes son de la estructura sola: sirven para compararlas entre sí. Solo la v4 se calculó también con batería, turbina, tarjetas y cables.

## Variantes probadas y desechadas

| Variante | Resultado | Por qué no |
|---|---|---|
| Placa de 0.6 mm | −4.5 g, 29 Hz | 4.5 g valen unas 5 centésimas; la nariz vibraría más |
| Placa de 1.0 mm | +4.6 g, 48 Hz | La resistencia ya sobra con 0.8 |
| Refuerzos de brazo de 7.5 mm y más largos | +1.3 g, 39.8 Hz | Casi no cambia la primera vibración |
| Brazos abiertos sin refuerzo en la nariz | 33 Hz | Peor que antes: la barra delantera se torcía |
| Núcleo de PLA con tres costillas, 2.2 g | Factor 0.81, con el golpe en un solo punto | Se separan las capas junto al eje |
| Rejilla con barras de 1.0 mm | Factor 1.4 | No aguanta un dedo de 30 N con margen de 2 |
| Abrazadera de 0.9 mm con ventanas largas | Factor 1.6 | Se abre junto a la ventana |
| v5 sin diagonal entre los brazos | 36 Hz de lado | La nariz se menea de lado; la diagonal lo quita |
| v5 con sensores a 150, 165, 190 o 200 mm | 9.65, 9.43, 9.34 y 9.35 s | 180 mm da 9.32 s. Más largo no gana y en día difícil pierde de 3 a 4 vueltas de 200 en una de dos búsquedas |
| v5 con impulso extra en rectas (`v_r`) | 9.40 s | Llega pasado a la curva |
| v5 frenando antes de las curvas, con o sin anticipar la salida | 9.34 y 9.36 s | Dos búsquedas desde otra zona llegan al mismo tiempo |
| v5 con ajustes buscados para 12 escenarios a la vez | Centésimas; 5 vueltas perdidas de 3600 contra 3 | Empate; se quedan los de antes |
| v5 con más ventanas en la placa | Cerca de 1 g | Lo que carga poco está dentro del faldón o lleva pistas |
| v5 con abrazadera más gruesa | Mismo pico de esfuerzo | El pico es del borde que el modelo pega; solo sumaba peso |
| v5 con ruedas de 18, 22, 24 o 26 mm | Ninguna baja el tiempo de la de 20 mm | Sin ganancia |
| v5 con asiento de la rueda loca corto | Factor 0.94 en su esquina | Con 23 mm entre centros y 7 mm de ancho sube a 1.47 por 0.05 g |
| Jaula con tiras de 2.0 mm | Factor 3.0 | Con 1.7 mm pesa 0.2 g menos y sigue arriba de 2 |

## Por qué ya no se trata de aligerar

Quitar 10 g más vale unas 0.1 s por vuelta (`sim/veloz/ultraligero/resultados/sensibilidad_v5.txt`). De los 198.3 g, 148.4 son componentes que no se tocan y 11 son ruedas. Lo que queda por quitar son décimas de gramo. En cambio, la inercia del motor, el agarre y el par, que nadie ha medido, mueven de 0.4 a 1.2 s. **Lo siguiente útil es medir, no aligerar.**
