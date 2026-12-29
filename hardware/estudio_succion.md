# Estudio: cómo estimar la succión de la turbina y cómo generar más

**Es un cálculo, no una medición.** El modelo es sencillo y supone un ventilador ideal. El valor bueno es el que se mida con la turbina real. Los artículos citados no se pudieron abrir completos: lo que se dice de ellos sale del resumen del buscador.

## Respuesta corta

1. **La succión es presión por área.** No es el empuje que anuncia la tienda.
2. **El mejor cambio es cerrar la fuga del faldón.** No cuesta ni pesa.
3. **Después, agrandar la cámara.** De 90 a 100 mm por lado da cerca de 23 % más, si la presión no cambia.
4. **Se mide con una manguera y agua.** 500 g equivalen a 62 mm de diferencia.

"Al vacío" aquí quiere decir bajar un poco la presión debajo del robot: 500 g piden 606 Pa, el 0.6 % de la presión del aire. No hay vacío completo.

## Cuánta presión hace falta

`succión (g) = presión (Pa) × área (m²) / 0.00981`

Con la cámara de 90 × 90 mm (0.0081 m²):

| Succión | Presión | Agua en la manguera |
|---|---|---|
| 220 g | 266 Pa | 27 mm |
| 350 g | 424 Pa | 43 mm |
| 500 g | 606 Pa | 62 mm |

## Por qué el empuje no es la succión

La tienda mide el empuje con la turbina soplando libre: mucho aire y poca presión. En el robot pasa lo contrario: poco aire y más presión. El empuje solo sirve para estimar el tope:

`presión tope ≈ empuje / (2 × área de paso del aire)`

Con 220 g de empuje, 30 mm de diámetro y un centro **supuesto** de 12 mm, salen unos 1,800 Pa. Es un límite ideal. Con poco aire las aspas pueden entrar en pérdida y dar bastante menos.

## Cuánto quita la fuga

El aire que se cuela por el borde crece con la rendija. Juntando el ventilador ideal con esa fuga:

`presión = presión tope / (1 + (0.6 × perímetro × rendija / área de paso)²)`

El 0.6 es un valor usual para una rendija; también es un supuesto.

| Rendija promedio | Presión que queda | Succión ideal | Si la turbina da 30 % de lo ideal |
|---|---|---|---|
| 0.5 mm | 97 % | 1,450 g | 440 g |
| 1 mm | 88 % | 1,330 g | 400 g |
| 2 mm | 65 % | 980 g | 290 g |
| 3 mm | 46 % | 690 g | 210 g |
| 4 mm | 32 % | 480 g | 140 g |
| 5 mm | 23 % | 350 g | 100 g |

**No tomar estos gramos como promesa.** El 30 % es un ejemplo, no un dato medido. Lo útil es la forma: hasta 1 mm casi no se pierde; de 2 mm en adelante se cae rápido.

La experiencia publicada apunta a lo mismo:
- Un robot trepador perdía adherencia sobre todo por los bordes, y el tamaño de la rendija importó más que la altura de las aspas ([Applied Sciences](https://mdpi.com/2076-3417/15/1/80)).
- Un seguidor de línea con rotor de 30 mm compitió con unos 1.3 mm de rendija ([Pololu](https://www.pololu.com/blog/491/nathans-line-following-robot-suckbot)).
- Constructores de micromouse reportan 150 a 200 g extra ([micromouseonline](https://micromouseonline.com/2018/02/18/more-suck-less-slip/)).

Por eso **500 g es una meta ambiciosa**, no algo seguro.

## Cómo generar más succión, en orden

| Cambio | Qué se gana | Costo |
|---|---|---|
| 1. Pegar bien el faldón: esquinas traslapadas, sin arrugas, tocando parejo | De 3 a 1 mm, cerca del doble de presión | Casi nada |
| 2. Sellar tornillos, cables y la unión de la turbina con la placa | Quita fugas que no se ven | Silicón o cinta |
| 3. Dejar vacíos la cámara y el orificio, con entrada redondeada | Menos pérdida de aire | Rediseño chico |
| 4. Agrandar la cámara, a la misma presión | 100 mm: +23 %. 110 mm: +49 % | Peso y espacio. También crece el borde por donde se fuga |
| 5. Turbina centrífuga, hecha para presión | Puede ser la mejor opción para una cámara cerrada | Hay que fabricarla y probarla. Diseño abierto: [EVA-RT](https://github.com/exotic-team-mx/eva-rt) |
| 6. Más velocidad | La presión sube con el cuadrado: +10 % de vueltas da +21 % ([leyes de ventiladores](https://www.engineeringtoolbox.com/fan-affinity-laws-d_196.html)) | El consumo sube cerca de 33 %. **No pasar del voltaje de la turbina** |

**Dos turbinas** ayudan si hay mucha fuga, porque suman aire. Con el faldón ya sellado casi no suben la presión, y pesan. No conviene empezar por ahí.

**Demasiado sello también falla:** el faldón se pega al piso, frena y le quita peso a las llantas. Lo que sirve es la fuerza **sobre las llantas**.

## Cómo medirla

Material: manguera transparente en U con agua, regla, báscula y amperímetro. La turbina debe ir fija en la base de banco.

1. **Con el robot apagado y sin llave**, conectar una punta de la manguera a un barreno chico y sellado de la cámara. La otra punta queda abierta.
2. Poner el robot sobre un pedazo de la lona real. Sujetarlo para que no avance.
3. Encender la turbina por pasos: 25, 50, 75 y 100 %. Anotar la diferencia de altura del agua, los amperes y el voltaje.
4. `succión estimada (g) = milímetros de agua × 8.1`, para la cámara de 90 × 90 mm. Mantener el agua lejos de la turbina y la electrónica, con el nivel más bajo que el robot.
5. **Comprobar con una báscula de gancho:** jalar el robot derecho hacia arriba, desde un punto firme y lejos de la turbina, hasta que se despegue. La lectura menos el peso del robot es la succión. Poner el robot sobre una báscula de cocina no sirve: jala el plato hacia arriba con la misma fuerza y se cancela.
6. Repetir con el borde del faldón sellado con cinta al piso. Esa es la presión tope real.

Con las presiones de los pasos 3 y 6 se calcula la rendija equivalente:

`rendija = área de paso / (0.6 × perímetro) × √(presión sellada / presión normal − 1)`

- **Si sale más de 1 mm**, trabajar en el faldón.
- **Si sale menos y aun así falta succión**, hace falta más área u otra turbina.

En la prueba sellada, encender solo unos segundos: con poco aire el motor puede calentarse más.

## Cuidados

Lentes para todos, nadie a la altura del rotor, y sacar la llave y esperar a que pare antes de levantar el robot o acercar los dedos. No está demostrado que la jaula detenga un aspa rota. Alguien con experiencia debe revisar el montaje antes de encenderlo.

## Qué decidir con el resultado

En la simulación, el robot B con 350 g rinde casi igual que con 500 g, y con 220 g sigue siendo más rápido que el A. **La meta práctica es 350 g reales, 43 mm de agua.** Con eso ya no urge otra turbina. [Pruebas](../sim/veloz/README.md#si-la-turbina-jala-menos).
