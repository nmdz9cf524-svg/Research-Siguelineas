# Siguetetas V5: la PCB es el chasis

**Diseño final, calculado y simulado. Nada se ha construido ni medido.** Usa exactamente los componentes originales. Las ruedas se hacen en casa.

![Vista](salida/imagenes/vista.png)

| | Original | V4, anterior | **V5, vigente** |
|---|---|---|---|
| Peso para correr, sin alarma, con 8 g supuestos de cables | 258.5 g | 203.0 g | **206.3 g** (−20 %) |
| Par de ruedas | 28.8 g | 11.0 g | **11.0 g** |
| Carga sobre la rueda loca, sin contar la succión | — | 20 % | **11 %** |
| Centro de gravedad: adelante del eje / altura | 23.1 / 13.7 mm | 26.9 / 13.0 mm | **15.8 / 12.9 mm** |
| Inercia de giro | 0.00127 kg·m² | 0.00076 | 0.00085 kg·m² |
| Vuelta normal, 500 simuladas | 10.58 s, 493 completas | 9.60 s, 500 | **9.32 s, 500 completas** |
| Vuelta en día difícil³ | 11.41 s, 489 completas | 10.67 s, 499 | **10.18 s, 500 completas** |
| De 0 a 2 m/s | 0.69 s | 0.58 s | **0.57 s** |
| Frenar desde 2 m/s | 23.1 cm | 19.5 cm | **19.5 cm** |
| Curva de 20 cm antes de derrapar | 1.25 m/s | 1.33 m/s | **1.43 m/s** |
| Pasar a girar a 8 rad/s | 124 ms | 91 ms | **86 ms** |

**Qué cambió en la v5:** la turbina está sobre el eje de las ruedas y la batería atrás. La succión aprieta las llantas, no la rueda loca. Pesa 3.3 g más, porque la placa es más grande por atrás y lleva una diagonal entre los brazos, y aun así sale igual o mejor en todas las pruebas de la tabla, menos en inercia de giro.

³ Menos agarre, batería baja y sensores con más ruido. Mismas semillas y supuestos para los tres.

El peso original no contaba el cobre de la placa; el de V4 y V5 sí. Los tiempos sirven para **comparar**, no para prometer: dependen de valores sin medir.

## 1. Archivos

| Qué | Dónde |
|---|---|
| CAD editable (Partdown) | `fuente/`, y el artefacto privado del equipo |
| STEP del conjunto (el nombre del archivo no cambió; es la v5) | `salida/siguetetas_v3.step` |
| Impresiones | `salida/impresiones-plate-*.3mf` y `salida/stl/` |
| Placa: KiCad, contorno DXF, plano PDF, Gerber **con pistas** | `placa/fabricacion/` |
| Masas pieza por pieza | `salida/masas.csv` |
| Resistencia y vibraciones | `salida/resistencia/`, calculadas con `analisis/resistencia.py` |
| Simulación | `../../sim/veloz/ultraligero/` |
| Programa de la tarjeta | `../../sim/veloz/firmware/robot_siguetetas_v5/` |
| Versiones y respaldo | `REGISTRO.md`, `versiones/` |
| Comprobación de que todo es la misma revisión | `salida/verificacion.txt`, con `analisis/verificar.py` |

## 2. Componentes

Los componentes son los mismos del diseño original. De las 18 piezas compradas, 17 tienen el archivo idéntico; `verificar.py` los compara. La regleta es la misma pieza, con sus medidas corregidas según el [dibujo oficial de JSumo](https://www.jsumo.com/xline-16-line-sensor-board-digital-v2).

La turbina va sobre el eje, entre los motores. La batería, el fusible principal y el XT30 van atrás, con el XT30 a la mano. Los 16 sensores siguen a 180 mm.

La alarma de voltaje (9 g) va sobre la batería en las pruebas y se quita para correr.

## 3. La placa como chasis

![Placa](salida/imagenes/placa.png)

- **Una sola PCB** de FR4, 0.8 mm, dos caras, 140 × 202 mm. Sustituye al chasis, la cuna, las guías, los tubos de carbono y el portasensor.
- Los motores entran en dos ranuras; la placa queda a la altura de su costado.
- Dos brazos llegan a la regleta, que se atornilla y se **suelda por sus pines** directo a la placa. No lleva cable ni soporte.
- **Cinco refuerzos** de la misma placa, de 5 mm de alto, soldados de canto. Salen del mismo panel. Pesan 3.3 g y suben la segunda y tercera vibración de la estructura sola de 35 y 49 Hz a 88 y 104 Hz.
- Una **diagonal** de 3.2 mm une los brazos: quita el meneo de lado de la nariz.
- 64 barrenos, 15 ranuras con cobre y 16 ventanas.
- **Pistas completas:** 815 tramos y 73 vías. KiCad no encuentra redes sin conectar ni errores de separación. Quedan avisos de serigrafía y 9 de máscara, que son las franjas de los refuerzos y van así a propósito.
- Cada módulo se une con cables cortos a una fila de pads con nombre (J2 a J10). Así no importa dónde tenga sus barrenos.
- Tierra por abajo; la batería entra a los drivers por una pista de 1.6 mm.
- La corriente de la turbina, de hasta unos 20 A, va por cable 14 AWG. **No** pasa por la placa.

**Antes de pedirla:** comparar la regleta y la Black Pill con el plano impreso a tamaño real, y que alguien con experiencia revise el circuito. Nadie la ha revisado ni probado.

## 4. Ruedas hechas en casa

Tres capas, 20 mm de diámetro y 40 mm de llanta, igual que las originales. **5.5 g cada una** contra 14.4 g.

| Capa | Material | Peso | Por qué |
|---|---|---|---|
| Núcleo de 14 mm, pared de 0.6 mm y cono hacia el eje | PETG impreso | 2.35 g | Une mejor sus capas que el PLA |
| Espuma de 2.2 mm | Silicón espumado Soma Foama 15, 0.24 g/cm³ | 1.07 g | Se aplasta de forma controlada con la cuarta parte del peso del silicón |
| Piel de 0.8 mm | Silicón Dragon Skin 10 NV, dureza 10A, 1.07 g/cm³ | 2.07 g | Blanda y lisa: es la que agarra |

- El eje de 3 mm entra 6.8 mm a presión ligera, sin tornillo.
- Estimación a mano: con la carga de correr, la llanta se aplasta 0.2 a 0.3 mm.
- Se vacían en moldes impresos (`salida/stl/molde_*`), primero 18.4 mm y luego 20 mm. Los pasos están en Build it.

| Otra opción | Por qué no |
|---|---|
| Silicón macizo sobre aluminio (JS2042) | 14.4 g |
| Unicel o espuma rígida como núcleo | Más ligera, pero se marca con el eje y cuesta hacerla redonda |
| PLA espumado (LW-PLA) | Ahorraría cerca de 1 g por rueda; su fabricante no publica resistencia. Probarlo después |
| Hule espuma sin piel | Muy ligera, se desgasta rápido y suelta pedazos |

**El agarre no se encontró publicado para estos silicones.** La simulación usa 0.9 para los dos diseños. Con 0.8 la vuelta sube a 9.47 s; con 0.7, a 9.79 s y en día difícil se pierden 3 de 200. Hay concursos que prohíben llantas pegajosas: revisar el reglamento.

## 5. Materiales

| Pieza | Material | Motivo |
|---|---|---|
| Placa y refuerzos | FR4 de 0.8 mm | Es la PCB; rígida y resistente |
| Abrazaderas, soporte con rejilla, asiento | PETG macizo | Aguanta golpes sin astillarse |
| Jaula | ABS macizo | Más ligera que en PETG, y aguanta calor |
| Tornillos y tuercas | Nylon M2 | 20 tornillos pesan 0.8 g y no hacen corto |
| Faldón | Cinta americana | Lo pidió el equipo; 2 cm flexibles por lado |

## 6. Peso

| Grupo | Gramos |
|---|---|
| Motores | 56.0 |
| Batería, XT30 y fusibles | 30.5 |
| Turbina | 21.8 |
| Electrónica (7 tarjetas y módulos, y botón) | 27.1 |
| Regleta y rueda loca | 13.0 |
| **Componentes fijos** | **148.4** |
| Placa 18.1 y refuerzos 3.3 | 21.4 |
| Ruedas | 11.0 |
| Soporte con rejilla 4.4 y jaula 4.6 | 9.0 |
| Abrazaderas | 5.8 |
| Faldón, cinta, asiento y tornillería | 2.7 |
| **Total en CAD** | **198.3** |
| Cables y soldadura, **supuesto** | 8.0 |
| **Total simulado** | **206.3** |

Detalle y posición de cada pieza: `salida/masas.csv`. El 11 % del peso cae en la rueda loca.

## 7. Resistencia y vibración

Golpes de 20 N con el robot suelto, y dedo de 30 N. Meta: factor de 2.

| Prueba | Dónde | Factor | Resultado estimado |
|---|---|---|---|
| Golpe en una rueda | Placa y refuerzos | 3.9 | Pasa |
| Golpe bajo la rueda loca | Placa y refuerzos | 3.4 | Pasa |
| Golpe en la nariz / por atrás | Placa y refuerzos | 22 / 29 | Pasa |
| Golpe en la rueda | Núcleo, capa por capa | 2.5 | Pasa |
| Rueda contra un tope | Abrazadera, capa por capa | 2.2 | Pasa |
| Golpe en la jaula, ya apretada | Jaula, capa por capa | 2.2 | Pasa |
| Apriete de la turbina, supuesto de 40 N en total | Jaula / soporte | 4.1 / 5.1 | Pasa |
| Dedo de 30 N en la rejilla | Soporte, capa por capa | 2.1 | Pasa, justo |

- **Rigidez:** con la succión de la turbina, 2.5 N, nada se mueve más de 0.03 mm.
- **Vibración** con el robot suelto y todos los pesos: 36 y 37 Hz (se mecen las puntas de la regleta, que es pieza comprada), 69 y 98 Hz. En la v4 eran 38, 51 y 81 Hz: la v5 quedó algo menos rígida. Sin la diagonal, además, la nariz se meneaba de lado a 36 Hz.
- En el cálculo del conjunto hay picos muy chicos bajo la meta: 0.45 en la orilla de la abrazadera derecha y 1.5 en la punta del asiento de la rueda loca. Están donde el modelo supone las piezas pegadas; a 1.5 mm de ahí la abrazadera da 2.0. Engrosarla no cambió el pico, lo que apunta a un efecto del modelo. Conviene romper una de prueba.
- **No se revisó:** impacto real, soldaduras, tornillos, pegamento, cansancio ni calor. Son valores típicos de material, no medidos.

## 8. Simulación

Se corrió el programa real de la tarjeta dentro del simulador, con ruido, huecos de 2 cm en la línea y pista de 13.74 m. Se probaron 15 acomodos de turbina, batería y electrónica y cuatro diámetros de rueda. El control se reajustó desde tres inicios; los tres dieron de 9.30 a 9.32 s. El examen usa 500 vueltas con semillas que la búsqueda no vio.

![Vuelta](../../sim/veloz/ultraligero/resultados/vuelta_v5.png)

| Si cambia esto, sin reajustar | Normal | Día difícil |
|---|---|---|
| Base | 9.31 s, 200/200 | 10.19 s, 200/200 |
| Motor con menos inercia (2.5e-6) / más (7e-6) | 8.68 / 9.96 s | 9.57 / 10.79 s |
| Par de motor −20 % | 10.52 s | 11.26 s |
| Batería a 7.2 V | 9.66 s | 10.55 s, 199/200 |
| Batería a 8.0 V | 9.02 s | 9.86 s, 198/200 |
| Succión −30 % | 9.54 s | 10.56 s, 198/200 |
| **Sin turbina** | 89 de 200 completas | 107 de 200 |
| Rueda loca con el triple de roce | 9.36 s | 10.23 s |
| Sensores a 7 mm, como dice el texto de la tienda | 9.44 s | 10.26 s |
| 10 g más | 9.42 s | 10.30 s |

**Cuánto falta para el límite.** Siguiendo la línea, sin errores ni retrasos, estos motores darían cerca de 9.0 s (`limite.py`). Con puro agarre serían 6.3 s: lo que limita es el motor. Cambiar radio de rueda, ancho o inercia 10 % mueve menos de 0.05 s.

**Error corregido en el programa.** El paro por llanta atorada se disparaba con el robot sobre la línea, al salir despacio de una esquina con motor débil. Ahora corta en 0.8 s si el atasco es claro y en unos 2 s si es dudoso. En 12 escenarios y 3600 vueltas, las perdidas bajaron de 12 a 3.

El programa pasó las pruebas de PC. Estos ajustes son **solo para la pista del equipo**.

## 9. Qué comprar y qué hacer

- **Comprar:** los componentes de siempre, el panel de PCB ya revisado, Soma Foama 15, Dragon Skin 10 NV, 20 tornillos y 12 tuercas M2 de nylon. Ya no hacen falta tubos de carbono, tornillos M3 ni ruedas JS2042. Ver [la lista](../lista_siguetetas.md).
- **Imprimir:** 2 abrazaderas, 2 núcleos, soporte, asiento (PETG, unos 16 g), jaula (ABS, unos 5 g), moldes y base de banco. Las dos abrazaderas son iguales. El soporte y las abrazaderas llevan apoyos.
- **Hacer a mano:** ruedas, faldón, soldadura de refuerzos y cableado.

## 10. Falta, en este orden

1. **Medir** motor (caja, eje), regleta (barrenos, pines y separación de sensores), labio de la turbina, rueda loca y módulos.
2. Que alguien con experiencia revise la placa y el cableado.
3. Hacer una rueda de prueba: peso, redondez y agarre jalándola con una báscula.
4. Imprimir y romper una abrazadera y un núcleo.
5. Medir inercia y par del motor, succión y corriente. Luego repetir la simulación.

**Revisión de seguridad del diseño (hecha en papel, puede omitir riesgos).** Encontró dos fallas, corregidas en el modelo con la v4 y sin comprobar en físico:

- **XT30, único corte de corriente:** lo tapaba la alarma. Ahora va parado en la orilla de atrás y nada lo cubre en el modelo. Practicar el desconectarlo antes de la primera prueba.
- **Turbina suelta en su asiento:** la jaula ahora debe apretarla con seis costillas al atornillarla, y quedan unos 5 mm dibujados sobre su motor. El ajuste depende del diámetro real del labio (`lip_d` en `jaula.part.txt`, 38.5 mm según la ficha): medirlo antes de imprimir. Ya armada y sin batería, no debe girar ni subir con la mano, el rotor debe girar libre y deben quedar al menos 2 mm arriba. El plástico cede con el tiempo: revisar el apriete antes de cada sesión.

**Seguridad:** la jaula, la rejilla, los fusibles, la alarma y el paro remoto se conservan. Nunca usar una batería 3S. Turbina al 30 % hasta medir corriente. Alguien con experiencia debe revisar el robot antes de encenderlo.

## Repetir los cálculos

```
python3 analisis/resistencia.py salida/siguetetas_v3.step modos bola rueda     # Gmsh y CalculiX
J_RUEDA_ANTERIOR=7.74e-7 python3 analisis/masas.py salida/siguetetas_v3.step d.json m.csv
python3 placa/geometria.py salida/siguetetas_v3.step placa/geometria.json && python3 placa/panel.py placa/geometria.json placa/panel.json && python3 placa/kicad.py placa/geometria.json placa/panel.json placa/fabricacion && python3 placa/rutear.py placa/fabricacion/siguetetas_v3.kicad_pcb placa/panel.json placa/geometria.json
python3 analisis/verificar.py
```
