# Siguetetas ultraligero

> **Descartado.** Cambiaba componentes que el equipo ya había elegido. El diseño vigente es [Siguetetas V3](../modelo_3d_siguetetas_v3/). Esto se guarda como historia.

![Anterior y ultraligero a la misma escala](salida/comparacion.png)

> **Propuesta en computadora. Nada se ha construido ni medido.** Los pesos salen del CAD y de fichas; los tiempos son simulados; los márgenes son calculados. Alguien con experiencia debe revisarla antes de fabricar.

El diseño anterior sigue intacto en [`modelo_3d_siguetetas`](../modelo_3d_siguetetas/).

## Comparación

| Parámetro | Diseño anterior | Nuevo diseño |
|---|---|---|
| Peso total en CAD, sin alarma ni cables | 250 g | **159 g** (−36 %) |
| Peso con 8 g supuestos de cables, el que usa la simulación | 258.5 g | **167 g** |
| Peso del chasis (cuna o viga, placa y tubos) | 43 g | **19 g** |
| Peso de soportes (turbina, jaula, regleta, tubos, batería) | 22 g | **13 g** |
| Peso de tornillería y amarres | 5.6 g | **0.9 g** |
| Motores | 56 g | **19 g** |
| Centro de gravedad, adelante del eje y alto | 23.1 y 13.7 mm | 31.9 y 13.6 mm |
| Inercia de giro | 0.00127 kg·m² | **0.00075 kg·m²** (−41 %) |
| Materiales | ABS, PETG, FR4 de 0.8 mm, carbono 4 × 3, aluminio | PETG, ABS solo en la jaula, FR4 de 0.6 mm, carbono 4 × 3, nylon, PTFE |
| Piezas en el CAD | 72 | **49** |
| Piezas impresas del robot | 10 | **4** |
| Ancho × largo | 227 × 242 mm | 227 × 200 mm |

Con los **motores ya elegidos** (ProFast) la misma estructura queda en **198 g** en CAD, 206 g con cables.

El centro de gravedad se adelantó: la batería ya no va detrás del eje. La nariz carga más, pero cada gramo cerca del centro baja la inercia, y eso pesó más en la simulación.

## De dónde salen los 91 g

| Cambio | Ahorro |
|---|---|
| Motores Pololu 10:1 HPCB de 6 V, 9.5 g, en lugar de ProFast de 28 g | 37 g |
| Chasis: la batería sube al eje, entre los motores, y una sola viga hace de cuna, caja de batería y guía de tubos. Placa de 0.6 mm con ventanas | 24 g |
| Soportes: rejilla, tobera y asiento de la turbina en una pieza; jaula en rombos; puente de la regleta más chico | 9 g |
| Patín de PTFE en lugar de rueda loca | 5 g |
| Tornillería: nylon M2, 2 tornillos de aluminio y 4 cinchos | 5 g |
| Electrónica: Bluetooth y regulador chicos, fusible soldado. **Pesos estimados** | 11 g |

Motores, patín y electrónica **cambian piezas elegidas por el equipo: falta su aprobación**. El patín solo fue mejor que la rueda loca en vueltas terminadas y en peso, por poca diferencia.

## Distribución

- **Sobre el eje:** motores y batería. **De 2 a 9 cm adelante:** turbina y electrónica. **Nariz:** regleta y puente, unos 13 g.
- **La nariz es lo más caro.** Con 12 g más ahí la vuelta simulada sube 0.8 s. **Pesar la regleta**: la tienda dice 8 g en el texto y cerca de 20 g en otro campo.
- Peso de cada pieza, con su posición y de dónde sale: [`salida/masas_hpcb.csv`](salida/masas_hpcb.csv) y [`salida/masas_profast.csv`](salida/masas_profast.csv).

![Estructura sin electrónica](salida/estructura.png)

## Rendimiento simulado

Mismos supuestos para los cuatro y control reajustado para cada uno. 500 vueltas por condición en la pista del equipo.

| Robot | Normal | Terminadas | Malo | Terminadas |
|---|---|---|---|---|
| Anterior | 10.58 s | 493/500 | 11.41 s | 489/500 |
| Anterior con motores HPCB | 9.12 s | 500/500 | 10.38 s | 469/500 |
| Ultraligero con ProFast | 10.02 s | 500/500 | 10.90 s | 500/500 |
| **Ultraligero con HPCB** | **8.83 s** | 500/500 | **10.10 s** | 482/500 |

**El 9.5 s publicado del diseño anterior usaba supuestos más favorables.** No se compara con esta tabla.

| Maniobra, con control ideal (calculada) | Anterior | Ultraligero ProFast | Ultraligero HPCB |
|---|---|---|---|
| 0 a 1 m/s | 0.27 s | 0.24 s | **0.07 s** |
| 0 a 2 m/s | 0.69 s | 0.63 s | **0.17 s** |
| Velocidad tope en recta larga | 3.3 m/s | 3.2 m/s | 4.3 m/s |
| Frenar desde 2 m/s | 23 cm | 20 cm | **14 cm** |
| Curva de 15 cm | 1.11 m/s | 1.11 m/s | **1.25 m/s** |
| Curva de 20 cm | 1.25 m/s | 1.24 m/s | **1.45 m/s** |
| Curva de 40 cm | 1.64 m/s | 1.63 m/s | **2.03 m/s** |
| Llegar al 90 % de un giro de 8 rad/s | 124 ms | 109 ms | **41 ms** |
| Se abre si el agarre baja a la mitad 0.15 s, a 1.05 m/s en curva de 20 cm | 8 mm | 8 mm | 8 mm |

En la vuelta la velocidad máxima es de 1.8 m/s: la limitan las curvas, no los motores.

Qué tan firme es el resultado del HPCB, sin reajustar (150 vueltas): agarre 0.7 en vez de 0.9, 10.3 s; succión 30 % menor, 9.6 s; sensores a 7 mm, 9.3 s; batería a 7.2 V, 9.1 s; motor 20 % más débil, 8.8 s; rotor al doble, 8.9 s. **Sin turbina casi nunca termina** con este ajuste. Detalle: [`sim/veloz/ultraligero`](../../sim/veloz/ultraligero/).

## Resistencia calculada

Elementos finitos con el robot suelto. Resistencias supuestas de impresión: PETG 40 MPa, ABS 30 MPa. Se pide margen de 2. "Punto peor" es el máximo de la malla; "99.9 %" descarta el 0.1 % de los nodos, que suelen ser picos en la orilla del pegamento.

| Prueba | Margen 99.9 % | Punto peor |
|---|---|---|
| Dedo de 30 N en la rejilla | 3.8 | 3.8 |
| Golpe por atrás, 20 N | 3.1 | 2.5 |
| Nariz, 20 N atrás y 20 N arriba: viga | 3.6 | 2.1 |
| El mismo golpe: **puente** | **1.8** | **1.5** |
| Rueda, 20 N atrás y 10 N arriba: **viga** | **1.9** | **1.1** |
| Jaula, 20 N de lado y 20 N abajo | 2.6 | 1.5 |
| Tubos de carbono | 6.2 o más | 4.8 |

**Puente y unión viga-tubo no llegan al margen pedido.** En la versión ProFast, una esquina de la viga baja a 0.7. Un choque fuerte puede agrietarlos. Son piezas de 4 y 11 g: llevar repuesto. Primer modo de vibración: 76 Hz, muy por arriba de lo que se mueve el control.

Sin choques entre piezas, aparte de las roscas. No está demostrado que la jaula detenga un aspa rota.

## Fabricación

- `salida/siguetetas_ul_hpcb.step` y `salida/siguetetas_ul_profast.step`: robot completo.
- `salida/stl/`: viga, puente y soporte de turbina en **PETG macizo**; jaula en ABS o PETG. `viga_profast.stl` si se quedan los motores actuales. Ya van en posición sugerida; revisar soportes en el laminador.
- `salida/placa_0.6mm.dxf`: contorno y ventanas. **Faltan las pistas de cobre.** Pedirla de 0.6 mm al fabricante.
- Tubos de 4 × 3 mm, 186 mm: entran por la nariz, cruzan la viga y van pegados con epóxico. Se cortan con agua, guantes y mascarilla.
- El patín es cinta de PTFE de 0.3 mm en el pie del puente. Se gasta: revisarla antes de cada sesión.
- Cubrir con Kapton las ventanas del piso de la batería, a 6 mm de la pista.

Compra, respecto a la [lista actual](../lista_siguetetas.md): quitar ProFast y rueda loca; agregar 2 motores [Pololu 10:1 HPCB 6 V](https://pololu.com/product/3061/specs) (unos $300 c/u según la [lista del B2](../lista_robot_b.md), confirmar), Bluetooth y regulador chicos, tornillos M2 × 6 de nylon, cinta de PTFE y placa de 0.6 mm. El motor de 6 V trabajaría a 7.6 V: **vive menos y se calienta**. Medir temperatura.

## Medir antes de imprimir

1. Cuerpo y largo de los motores, rines y batería con calibrador.
2. **Peso y barrenos de la regleta**, y separación de sensores (9.05 o 7 mm).
3. Labio, punta y barrenos de la turbina.
4. Agarre de la llanta y succión: son lo que más mueve el tiempo.

Siguen vigentes los pendientes de seguridad del [diseño anterior](../modelo_3d_siguetetas/README.md#falta-antes-de-encender): alarma en pruebas, nunca 3S, desconectar antes de tocar, lentes y turbina al 30 % hasta medir.

## Repetir

```
pip install cadquery gmsh numpy          # y el programa ccx (CalculiX)
python exportar_cad.py hpcb salida       # o profast
python resistencia.py marco_nariz marco_rueda atras jaula dedo modos
python a_disenos.py ul=hpcb ul_pf=profast
xvfb-run -a python imagenes.py salida
```

Las medidas viven en `siguetetas_ul.py`; `PARAM='{"via":160}'` cambia una sin editarlo.
