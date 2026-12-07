# Organización de una competencia de seguidores de línea de velocidad (velocistas): logística del evento

Notas de investigación para CUCEI (Universidad de Guadalajara), que planea su primera competencia de velocistas de nivel medio-alto. Fecha de la investigación: 2026-12-07.

**Nota de método y de limitaciones (importante para quien redacte el reporte):** en esta sesión la red bloqueó la descarga directa de casi todos los sitios de organizadores (oshwdem.org, rules.oshwdem.org, amuva.eii.uva.es [Robolid], robotchallenge.org.cn, robotex.international, ieee.tue.nl, malakabot.com, aindustriosa.org). Las fuentes primarias que sí se leyeron completas son los reglamentos de OSHWDem y de Open RoboSports publicados en GitHub (github.com/brico-labs/Regulamentos y github.com/open-robosports/normativa-velocistas) y los README de los proyectos de cronometraje en GitHub. Lo que se cita de los demás sitios viene de resúmenes de resultados de búsqueda, no de la lectura del documento entero; se marca "(vía snippet de búsqueda)" donde aplica. Para verificar esos puntos hay que permitir esos dominios en la configuración de red de la sesión y volver a consultarlos.

---

## 1. Construcción de la pista (materiales, trazado, radios, márgenes, iluminación, mantenimiento)

### Takeaway
La referencia española de velocistas (OSHWDem / Open RoboSports, de donde viene la modalidad de persecución) usa una **lona blanca de PVC** con línea negra de **20 ± 2 mm**, radio mínimo de **40 ± 2 cm**, margen libre de **10 cm** y circuito cerrado de unos **8–10 m**. Para persecución usa **dos líneas paralelas separadas 20 ± 1 cm**. Otras escuelas usan melamina blanca con cinta de aislar, banner impreso (Robomatrix, México) o PVC impreso (UKMARS). No encontré documentación pública de un sistema modular de baldosas de 50×50 o 60×60 cm en OSHWDem ni en Cosmobot.

### Cited Findings
**Especificación OSHWDem "Velocistas" (Revisión 2, 2018, vigente desde OSHWDem 2018)**
- Superficie de lona blanca con línea negra de 20 mm. La iluminación puede variar, así que los sensores deben poder configurarse en sitio. — [OSHWDem, Reglamento de Velocistas (GitHub brico-labs)](https://github.com/brico-labs/Regulamentos/blob/gh-pages/velocistas_es.md)
- Longitud aproximada de 8 a 10 m, con rectas y curvas de radios variados y radio mínimo de 40 cm. — [OSHWDem Velocistas](https://github.com/brico-labs/Regulamentos/blob/gh-pages/velocistas_es.md)
- Al menos 10 cm sin obstáculos entre el borde de la lona y la línea. Circuito cerrado con salida y meta en el mismo punto. La superficie puede tener pequeñas irregularidades, que la organización intentará minimizar. — [OSHWDem Velocistas](https://github.com/brico-labs/Regulamentos/blob/gh-pages/velocistas_es.md)

**Especificación Open RoboSports / OSHWDem "Velocistas de Persecución" (Revisión 1, 2019)**
- Circuito cerrado sobre **lona blanca de PVC** con una o dos líneas negras. El organizador elige el número de líneas y el sentido de giro, y puede no revelarlos hasta el día de la competencia. — [Open RoboSports, circuito.md](https://github.com/open-robosports/normativa-velocistas/blob/master/circuito.md); [OSHWDem Persecución](https://github.com/brico-labs/Regulamentos/blob/gh-pages/persecucion_velocistas_es.md)
- Línea de **20 ± 2 mm**. Con dos líneas, sus centros están a **20 ± 1 cm**. Radio mínimo de **40 ± 2 cm**. — [Open RoboSports circuito.md](https://github.com/open-robosports/normativa-velocistas/blob/master/circuito.md)
- Margen mínimo libre de obstáculos de **10 cm** entre el borde de la lona y la pista, y **10 cm** entre la pista y cualquier obstáculo o impresión (incluida la publicidad impresa en la lona). Fondo blanco homogéneo. — [Open RoboSports circuito.md](https://github.com/open-robosports/normativa-velocistas/blob/master/circuito.md)
- Dos marcas de salida en lados opuestos del circuito, a **10 cm** de las líneas, que lo dividen en dos mitades iguales. En persecución cada robot sale detrás de una de ellas. — [Open RoboSports circuito.md](https://github.com/open-robosports/normativa-velocistas/blob/master/circuito.md)
- Se permiten peraltes, puentes y cambios de rasante si se avisa antes. Deben ser suaves, sin escalones y con pendiente máxima de **25°**. — [Open RoboSports circuito.md](https://github.com/open-robosports/normativa-velocistas/blob/master/circuito.md)
- La iluminación puede variar de nivel pero debe ser "no agresiva" y uniforme. No se garantiza que el público no use flashes. — [Open RoboSports circuito.md](https://github.com/open-robosports/normativa-velocistas/blob/master/circuito.md)
- La pista debe mantenerse lo más limpia posible. Se puede penalizar a quien pise o ensucie las líneas. — [Open RoboSports circuito.md](https://github.com/open-robosports/normativa-velocistas/blob/master/circuito.md)
- El reglamento abierto de Open RoboSports dice basarse en trabajo previo de OSHWDem, Granabot, Malakabot, Robolid y LNRC, y tiene licencia CC BY-SA. — [Open RoboSports README](https://github.com/open-robosports/normativa-velocistas)

**Otras competencias (para comparar)**
- **Robolid 2026 (AMUVA, Universidad de Valladolid):** circuito cerrado con una línea negra sobre superficie blanca, radio de curva siempre mayor a 20 ± 5 cm, superficie "no perfectamente lisa" y posibles distintos niveles de luz. Bases sujetas a cambio hasta el 9/03/2026 (vía snippet de búsqueda). — [AMUVA Robolid competiciones](https://amuva.eii.uva.es/competiciones/competition)
- **Robomatrix (México, actualización 18 nov 2018):** línea negra sobre fondo blanco de 2 cm (20 mm) ± 5 %, pista de **banner** de 10 a 25 m con inicio y final marcados (vía snippet de búsqueda). — [Robomatrix, Reglamento Seguidor de Línea Velocista](http://robomatrix.org/wp-content/uploads/2016/08/ReglamentoSeguidordeLinea.pdf)
- Otro reglamento mexicano pide pista de **melamina blanca** con línea negra de 2.0 cm ± 5 %. Otro usa **cinta aislante negra** de unos 15 mm sobre fondo blanco (vía snippet de búsqueda). — [TecNM Tijuana, Categoría Seguidor de línea](https://www.tijuana.tecnm.mx/wp-content/uploads/2019/04/Categor%C3%ADa-Seguidor-de-l%C3%ADnea.pdf); [La Salle Cuernavaca, Reglamento seguidor de línea](https://lasallecuernavaca.edu.mx/coremei/wp-content/uploads/2017/03/Reglamento_seguidor_linea.pdf)
- Guía de construcción con cinta (Pascual Bravo, Colombia): trazar a lápiz y pegar la cinta aislante del color opuesto al fondo por el exterior de la silueta (vía snippet de búsqueda). — [Pascual Bravo, Reglamento Robot Velocista](https://expotecnologica.pascualbravo.edu.co/wp-content/uploads/2024/10/Robot_Velocista.pdf)
- Concurso estatal de Michoacán: línea negra **mate** sobre superficie blanca, de 15–18 mm (vía snippet de búsqueda). — [ICTI Michoacán, Carrera de Seguidores de Línea](https://icti.michoacan.gob.mx/wp-content/uploads/2025/09/B.-Carrera-de-Seguidores-De-Linea.pdf)
- **RobotChallenge:** campo blanco con línea negra de **15 mm**. La categoría Lego usa un tapete de 2.8 × 4.5 m (vía snippet de búsqueda; el texto extraído del PDF estaba corrupto). — [RobotChallenge RC-LineFollower.pdf](https://www.robotchallenge.org.cn/doc/en/RC-LineFollower.pdf)
- **Robotex:** "línea negra sobre campo sintético blanco" de 15 mm. La pista puede ser abierta o cerrada (vía snippet de búsqueda). — [Robotex Line following ENG (2025)](https://robotex.international/wp-content/uploads/2025/10/Line-following-ENG.pdf)
- **UK Micromouse / UKMARS:** las pistas pueden ser "pequeñas baldosas, tableros grandes o impresas en una lámina de vinilo". UKMARS imprime sus pistas en **lámina de PVC** de tamaño A0 (84.1 × 118.9 cm) o doble A0 (118.9 × 168.2 cm). — [UKMARS Line Follower Tracks](https://ukmars.org/resources/line-follower-tracks/); [UKMARS Line Follower Rules](https://ukmars.org/contests/contest-rules/line-follower/)
- Reglas UK de 2009: cinta blanca de **19 mm** sobre base negra mate, "típicamente MDF y pintura de pizarrón", con arcos de radio fijo de 15, (19), 30 y 45 cm. Las reglas actuales piden línea de 10 mm. — [UK Micromouse Line Follower Rules 2009 (York)](https://www-users.york.ac.uk/~mjf5/micro_mouse/Docs/Line_Follower_Rules.pdf)
- IEEE (TU/e) especifica una línea de 19 mm (vía snippet de búsqueda). — [IEEE TU/e Linefollower Rules v1.1](https://ieee.tue.nl/wp-content/uploads/2024/04/IEEE__Linefollwer_Competition_Rules_v1_1.pdf)
- **Baldosas modulares:** hay baldosas imprimibles gratuitas (RobotSquare). Los comentaristas reportaron problemas de alineación entre baldosas y una baldosa de curva doble desalineada. — [RobotSquare, line following tiles](https://robotsquare.com/?p=1581)
- Existe un modelo paramétrico OpenSCAD de baldosas tipo rompecabezas impresas en 3D para pistas de seguidor de línea, compatibles entre sí en cualquier rotación. — [kreuzlin/line-follower-tiles (GitHub)](https://github.com/kreuzlin/line-follower-tiles)
- Hay pistas comerciales de PVC para seguidor de línea, pensadas sobre todo para educación. — [Vittascience, PVC track](https://en.vittascience.com/shop/276/piste-en-pvc-pour-robot-suiveur-de-ligne)
- Formato estándar de tablero de melamina en México: 1.22 × 2.44 m, disponible en 16 mm de espesor. — [Arauco, ficha melamina](https://tablered.mx.arauco.com/fichas/arauco-melamina.pdf)

### Inferences
- Para un evento de nivel medio-alto que siga la escuela hispana (Open RoboSports/OSHWDem), la opción más compatible y transportable es una **lona/banner de PVC impreso con acabado mate** de una sola pieza. Cumple los 20 ± 2 mm de línea, no tiene juntas, se enrolla para guardarla y permite imprimir la marca de patrocinadores fuera del margen de 10 cm. La melamina con cinta tiene juntas entre tableros (1.22 × 2.44 m) y la cinta se levanta con robots de succión. Esto se deduce de la tolerancia a "pequeñas irregularidades" que admiten los reglamentos y de los problemas de alineación reportados con baldosas; no está documentado como lección explícita de un organizador.
- Un circuito de 8–10 m de línea con radio mínimo de 40 cm cabe, a grandes rasgos, en una lona de unos 3 × 2 m a 4 × 2.5 m. Esto es una estimación propia y debe verificarse con el trazado concreto.
- Imprimir dos pistas (una de competencia y otra de práctica o "segunda pista", como Robolid) ayuda con la calibración y con el formato de no revelar la pista hasta el día del evento.
- Conviene pegar la lona al piso o tensarla sobre una base rígida para evitar arrugas, aunque no encontré una guía publicada al respecto.

### Gaps
- No encontré documentación pública de un **sistema modular de baldosas** (50×50 o 60×60 cm con piezas de curva estándar) en OSHWDem o Cosmobot. Los reglamentos de OSHWDem leídos no mencionan baldosas, y la página de OSHWDem y las bases de Cosmobot no se pudieron descargar. De Cosmobot solo encontré una edición de 2009 en CosmoCaixa Madrid, con 29 participantes (vía snippet).
- No encontré guías publicadas sobre limpieza, adherencia homogénea, almacenamiento o transporte de la lona.
- No hay mediciones de lux recomendadas: los reglamentos solo piden iluminación "uniforme y no agresiva".

---

## 2. Sistemas de cronometraje (barreras láser/IR, ToF, módulos de arranque, precisión)

### Takeaway
Los velocistas de nivel suelen cronometrarse con **barreras de luz o sensores de distancia láser (ToF)** en la línea de salida/meta. Hay varios proyectos abiertos y baratos: ESP8266 con láser y web de resultados, Arduino Nano con VL53L0X, Pololu A-Star con VL6180X, y software Java para RobotChallenge. La resolución documentada de los proyectos DIY ronda los **50 ms**. En persecución el resultado lo decide el alcance entre robots, no el reloj. El arranque normalizado en la escuela hispana es una **espera obligatoria de 5 s** tras activar el robot.

### Cited Findings
- **BlueAndi/RacingLapTimer:** cronómetro "basado en un sensor láser", hecho para competencias de seguidores de línea. Usa un Wemos D1 Mini (ESP8266) y un sensor láser Waveshare. Muestra los tiempos en una interfaz web con tabla de resultados automática, tiene PCB en KiCad 6 y licencia MIT. Su README lo marca como trabajo en progreso y no indica precisión. — [GitHub BlueAndi/RacingLapTimer](https://github.com/BlueAndi/RacingLapTimer)
- **EEI-Stopwatch (UVigo, VI edición 2023):** Arduino Nano con sensor láser ToF VL53L0X (sustituyó a un sensor IR anterior), display de 7 segmentos TM1637, batería 18650 y carcasa impresa en 3D. Detecta un paso a menos de 20 cm, con ventana anti-rebote de 1.9 s y 4 vueltas por defecto. Su **resolución máxima configurada es de unos 5 centésimas (50 ms)**. Licencia GPL-3.0. — [GitHub mgesteiro/EEI-Stopwatch](https://github.com/mgesteiro/EEI-Stopwatch)
- **LVBots (Pololu, mayo 2018):** construyeron dos cronómetros con A-Star 32U4 Prime LV + microSD + LCD y un sensor de distancia VL6180X (máx. 60 cm), con estructura de acrílico cortado con láser. Los archivos están en Thingiverse y el sketch Arduino en GitHub. — [Pololu Blog, LVBots May 2018](https://www.pololu.com/blog/776/video-lvbots-may-2018-line-following-competition)
- **derheimel/RobotTimer:** se describe como "el software de cronometraje para los Line Followers de RobotChallenge". Es un proyecto Maven (probablemente Java) con licencia GPL-3.0. — [GitHub derheimel/RobotTimer](https://github.com/derheimel/RobotTimer)
- Otros repositorios de cronómetros para seguidores de línea: sddinc/LineFollowerTimer, formesean/line-follower-timer (RoboCon 2025), feztromo/Line-follower_Lap_Timer, andreipopescufilimon/Line-Follower-Timer-V1, santt-i/velocistas ("cronómetro para velocistas") y fazle-elahi-tonmoy/Wireless-Stopwatch-Timer (pantalla grande). No se revisó su calidad. — búsqueda en GitHub: [sddinc/LineFollowerTimer](https://github.com/sddinc/LineFollowerTimer), [formesean/line-follower-timer](https://github.com/formesean/line-follower-timer), [santt-i/velocistas](https://github.com/santt-i/velocistas), [fazle-elahi-tonmoy/Wireless-Stopwatch-Timer](https://github.com/fazle-elahi-tonmoy/Wireless-Stopwatch-Timer)
- Bricolabs (organizadores de OSHWDem) publicaron una "WebApp para gestionar puntuaciones de competiciones de robots y mostrarlas mediante un overlay de croma", útil para streaming. — [GitHub brico-labs/oshwdem-robots-overlay](https://github.com/brico-labs/oshwdem-robots-overlay)
- Instructables tiene un contador/cronómetro de vueltas basado en Arduino para seguidores de línea. — [Instructables, Line Follower Robot Lap Counter/Timer](https://www.instructables.com/Line-Follower-Robot-Lap-CounterTimer-Based-in-Ardu)
- **Reglas de disparo:** en Robotex, el cuerpo del robot debe interrumpir el haz de luz del cronometraje a **3 cm** de altura (vía snippet de búsqueda). — [Robotex Line following ENG](https://robotex.international/wp-content/uploads/2025/10/Line-following-ENG.pdf)
- Nitroclubs coloca un haz de inicio **30 cm antes** de la línea de salida, y el tiempo empieza cuando cualquier parte del robot lo interrumpe (vía snippet de búsqueda). — [Nitroclubs, rules / playing area](https://contests.nitroclubs.eu/2022/11/03/rules-playing-area/)
- RobotChallenge usa cronometraje electrónico desde que el robot cruza la salida hasta que completa una vuelta (vía snippet de búsqueda). — [RobotChallenge RC-LineFollower.pdf](https://www.robotchallenge.org.cn/doc/en/RC-LineFollower.pdf)
- IEEE TU/e (v1.3, dic 2024): el tiempo corre desde que el sensor de salida detecta al robot hasta que lo detecta el de meta, con hasta **5 intentos en 4 minutos** (vía snippet de búsqueda). — [IEEE TU/e Rules v1.3](https://ieee.tue.nl/wp-content/uploads/2024/12/IEEE__Linefollwer_Competition_Rules_v1_3.pdf)
- **Open RoboSports:** "un cronómetro detecta automáticamente el paso por la línea de salida/meta". El robot debe salir "inmediatamente detrás de la línea de salida", sin salida lanzada. — [Open RoboSports competicion.md](https://github.com/open-robosports/normativa-velocistas/blob/master/competicion.md)
- **OSHWDem 2018:** el cronómetro arranca con el primer movimiento del robot y para al completar la tercera vuelta. No especifica el hardware. — [OSHWDem Velocistas](https://github.com/brico-labs/Regulamentos/blob/gh-pages/velocistas_es.md)
- Pololu sugiere usar **dos cronómetros** por robot para tres vueltas. — [Pololu, About Line Following and Maze Solving](https://www.pololu.com/docs/0J22/1)
- **Arranque:** tras conectar o pulsar el botón, el robot debe esperar **5 s** antes de moverse, o queda descalificado. En eliminatorias, el juez da la señal, los participantes activan y los robots salen 5 s después. — [OSHWDem Persecución](https://github.com/brico-labs/Regulamentos/blob/gh-pages/persecucion_velocistas_es.md). Robolid 2026 también exige 5 s estáticos tras la activación, sin tocar el robot (vía snippet). — [AMUVA Robolid](https://amuva.eii.uva.es/competiciones/competition)
- **Módulo de arranque MicroStart (JSumo):** módulo de start/stop por control remoto Sony, compatible con 5 V y 3.3 V. Precio de lista de JSumo de unos **6.95 USD**; RobotShop lo lista a **8.41 USD** (consultado dic 2026). Pensado para sumo y minisumo; JSumo afirma que lo usan, entre otros, el All Japan Robot Sumo y CIRC. — [JSumo MicroStart](https://jsumo.com/microstart-sumo-minisumo-robot-start-module); [RobotShop MicroStart](https://www.robotshop.com/products/microstart-sumo-minisumo-robot-start-module); [JSumo PDF](https://jsumo.com/Data/EditorFiles/additional/microstart-eng.pdf)
- Las reglas FSI All Japan aceptan un módulo propio o el de JSumo, y exigen que el estado de "stop" sea permanente hasta apagar y encender la electrónica. — [FSI All Japan, Auto](https://fsi.co.jp/sumo/robot/en/Auto.html)

### Inferences
- En contrarreloj, una barrera láser o ToF en la línea de salida/meta con resolución de unos 10–50 ms parece suficiente para distinguir puestos en eventos universitarios, porque los proyectos usados en competencias reales (UVigo) documentan unos 50 ms. Para nivel alto conviene apuntar a una resolución de 1–10 ms con barrera óptica de haz cortado más que con ToF. Esta recomendación es mía, no cita a un organizador.
- En persecución (formato OSHWDem/Open RoboSports) el reloj solo se usa en la clasificación (1 vuelta, 2 intentos). Los duelos se deciden por alcance o permanencia en pista, así que hacen falta jueces atentos más que un cronómetro preciso.
- Ningún reglamento de velocistas leído exige el MicroStart. La práctica documentada es "activar y esperar 5 s". Exigir MicroStart sería una decisión propia del organizador, útil para que ambos robots arranquen a la vez en persecución.
- Material base de un cronómetro DIY: ESP8266/ESP32 o Arduino Nano, sensor VL53L0X o láser con receptor, display y carcasa impresa. No encontré un BOM con precios.

### Gaps
- No encontré sistemas comerciales de cronometraje específicos para seguidores de línea, ni sus precios.
- No encontré un análisis publicado de la precisión necesaria. Tampoco pude leer los textos completos de RobotChallenge y Robotex sobre su barrera de luz (dominios bloqueados).
- No encontré cronometraje por cámara documentado para seguidores de línea.

---

## 3. Formatos y arbitraje (contrarreloj vs. persecución, intentos, homologación, disputas, jueces)

### Takeaway
Hay dos modelos de referencia. El primero es la **contrarreloj** de OSHWDem 2018: 2 intentos de 3 vueltas seguidas, cuenta el mejor. El segundo es la **persecución** de Open RoboSports/OSHWDem desde 2019: clasificación con 2 intentos de 1 vuelta y luego eliminatorias directas al mejor de 3 duelos, con robots saliendo de puntos opuestos y victoria por alcance, mayor permanencia en pista o más distancia ganada en 3 minutos. Ambos usan verificación previa, **parque cerrado**, prueba de ruedas con papel blanco y un **juez principal** con decisión final.

### Cited Findings
**Contrarreloj (OSHWDem Velocistas, Rev. 2, 2018)**
- 2 intentos por robot y cuenta el mejor tiempo. Cada intento son **3 vueltas consecutivas** sin pausa. Se compite en orden de inscripción y los tres mejores tiempos ganan. Saltarse parte del recorrido o salirse de la línea anula el intento. — [OSHWDem Velocistas](https://github.com/brico-labs/Regulamentos/blob/gh-pages/velocistas_es.md)
- Homologación: masa menor a **2000 g**, planta que no exceda un A4 (**210 × 297 mm**), altura máxima de **130 mm**, control totalmente a bordo y solo baterías integradas. — [OSHWDem Velocistas](https://github.com/brico-labs/Regulamentos/blob/gh-pages/velocistas_es.md)
- Ruedas: solo adhesivos específicos de modelismo o slot. Si el exceso de adhesivo ensucia la pista, el intento se anula. Antes de cada intento un juez revisa las ruedas con una hoja blanca, que no debe pegarse ni mancharse. — [OSHWDem Velocistas](https://github.com/brico-labs/Regulamentos/blob/gh-pages/velocistas_es.md)
- El firmware no se puede reprogramar una vez iniciada la competencia. Se permiten ajustes menores (baterías, potenciómetros, sensores) de **menos de 20 s**. El aprendizaje de la pista solo se permite de forma autónoma una vez iniciada la competencia. — [OSHWDem Velocistas](https://github.com/brico-labs/Regulamentos/blob/gh-pages/velocistas_es.md)
- Los jueces están presentes todo el evento. Un **juez principal** comunica las decisiones finales e interpreta el reglamento. Las reclamaciones se dirigen a él y su decisión es inapelable. — [OSHWDem Velocistas](https://github.com/brico-labs/Regulamentos/blob/gh-pages/velocistas_es.md)

**Persecución (OSHWDem / Open RoboSports, Rev. 1, 2019)**
- OSHWDem adoptó la modalidad de persecución en su edición 2019: dos robots salen a la vez desde extremos opuestos de un circuito de dos carriles e intentan alcanzarse (vía snippet). — [OSHWDem, página de autor](https://www.oshwdem.org/author/scrawnygz/)
- Homologación: **2 kg** máximo en orden de marcha y **30 × 20 × 13 cm** (largo × ancho × alto). Puede usarse una caja de verificación. Se permiten turbinas, alerones móviles y suspensiones. Los aditivos se permiten si no degradan ni ensucian la pista: la primera vez hay aviso (que puede anular una clasificación o dar el punto al rival) y la reincidencia puede llevar a descalificación. Las ruedas se prueban rodándolas sobre papel blanco. — [OSHWDem Persecución](https://github.com/brico-labs/Regulamentos/blob/gh-pages/persecucion_velocistas_es.md)
- El aprendizaje autónomo de la pista se permite durante la competencia, pero no antes ni en las sesiones de prueba de pista. — [OSHWDem Persecución](https://github.com/brico-labs/Regulamentos/blob/gh-pages/persecucion_velocistas_es.md)
- Tras la verificación, el robot pasa a **parque cerrado**. Los cambios de hardware o software requieren aprobación de los jueces, salvo mantenimiento (limpiar ruedas, cargar o cambiar baterías). — [Open RoboSports competicion.md](https://github.com/open-robosports/normativa-velocistas/blob/master/competicion.md)
- **Clasificación:** 2 intentos de 1 vuelta cronometrada, cuenta la más rápida y no se reprograma entre intentos. Atajar anula el intento. Salirse y reincorporarse sin atajar no lo anula, porque el tiempo perdido ya es la penalización. Si el robot no termina, clasifica por distancia recorrida. Si no arranca por fallo, puede repetir una vez. Clasifican **4, 8 o 16** robots según se anuncie. Con poco tiempo se puede saltar la clasificación y usar el ranking ORS. — [Open RoboSports competicion.md](https://github.com/open-robosports/normativa-velocistas/blob/master/competicion.md)
- **Eliminatorias:** cuadro 1.º vs. último, 2.º vs. penúltimo, etc. Los "byes" avanzan solos. Cada ronda es al mejor de 3 duelos, con un cuarto si hay empate. Los robots salen de marcas opuestas mirando en el mismo sentido. Gana quien alcanza al rival, quien permanece más en pista o, pasados **3 minutos**, quien haya recortado más distancia. Si ninguno arranca, se repite. Un atajo, o salir de la pista hacia una sección donde no se permite reentrar (riesgo de choque frontal), anula el duelo y da el punto al rival. Hay final por el 3.er puesto y final por el 1.º. — [Open RoboSports competicion.md](https://github.com/open-robosports/normativa-velocistas/blob/master/competicion.md); [OSHWDem Persecución](https://github.com/brico-labs/Regulamentos/blob/gh-pages/persecucion_velocistas_es.md)

**Reglas generales de OSHWDem (verificación, inscripción, autoría)**
- Los jueces pueden pedir en cualquier momento el repositorio, el esquemático o la documentación de un robot, entrevistar al equipo y revisar registros de ediciones anteriores. El juez principal decide y comunica su decisión de forma motivada. — [OSHWDem Reglas generales](https://github.com/brico-labs/Regulamentos/blob/gh-pages/reglas_xerais_es.md)
- Un robot por equipo y competencia, y una persona solo puede estar en un equipo por competencia. Falsear datos de autoría o inscripción supone la exclusión de todas las competencias de la edición. — [OSHWDem Reglas generales](https://github.com/brico-labs/Regulamentos/blob/gh-pages/reglas_xerais_es.md)
- La verificación se hace antes de cada prueba, en hora y lugar anunciados, y luego el robot queda en parque cerrado. — [OSHWDem Reglas generales](https://github.com/brico-labs/Regulamentos/blob/gh-pages/reglas_xerais_es.md)
- Las reglas generales leídas **no incluyen un procedimiento formal de apelaciones**. La única vía es la comunicación motivada del juez principal. — [OSHWDem Reglas generales](https://github.com/brico-labs/Regulamentos/blob/gh-pages/reglas_xerais_es.md)

**Otros formatos de referencia**
- LVBots (EE. UU.): históricamente, eliminación doble cara a cara a 3 vueltas. En 2018 añadieron un curso "avanzado" con huecos, intersecciones, curvas más cerradas y atajos. — [Pololu Blog LVBots 2018](https://www.pololu.com/blog/776/video-lvbots-may-2018-line-following-competition)
- Pololu: si en algún momento ninguna parte del robot está sobre la línea, o si salta una sección, queda descalificado de esa carrera. — [Pololu, About Line Following](https://www.pololu.com/docs/0J22/1)
- Robotex permite salirse de la línea un máximo de **3 s** si el robot vuelve en la dirección correcta (vía snippet). — [Robotex Line following ENG](https://robotex.international/wp-content/uploads/2025/10/Line-following-ENG.pdf)
- IEEE TU/e: ancho máximo de 25 cm sin límite de largo, equipos de hasta 5 personas y 5 intentos en 4 minutos (vía snippet). — [IEEE TU/e Rules v1.3](https://ieee.tue.nl/wp-content/uploads/2024/12/IEEE__Linefollwer_Competition_Rules_v1_3.pdf)
- Liga Velocistas BRC (Chile, 2025): equipos de 2 o 3 personas, todos los robots de una categoría en la misma pista, y no se toca el robot durante la ronda sin autorización del juez (vía snippet). — [GitHub BeauchefRoboticsChallenge/RuleBook_velocistas](https://github.com/BeauchefRoboticsChallenge/RuleBook_velocistas)
- Una actividad educativa recomienda dar 20–30 minutos de prueba en pista para ajustar programas (contexto escolar, no de alto nivel). — [TeachEngineering, Line-Follower Challenge](https://www.teachengineering.org/activities/view/umo_challenges_lesson02_activity3)

### Inferences
- **Checklist de homologación** sacado de los reglamentos citados: (1) dimensiones con caja de verificación, 30 × 20 × 13 cm o A4 × 130 mm según la modalidad; (2) peso ≤ 2 kg; (3) autonomía a bordo y declaración de cualquier enlace inalámbrico; (4) prueba de papel blanco en ruedas; (5) prueba de arranque con espera de 5 s; (6) declaración de turbina, que determina la categoría; (7) foto o registro del robot y paso a parque cerrado.
- **Personal mínimo por pista** (estimación propia, sin fuente): 1 juez principal, 1 juez de pista por robot en persecución (2), 1 operador de cronómetro y registro, y 1 persona de homologación. Unas 4–5 personas por pista, más logística.
- El formato de persecución es más espectacular para el público, pero más exigente de arbitrar. Para una primera edición, un esquema híbrido sería: clasificación contrarreloj y luego eliminatorias de persecución, como en Open RoboSports.
- Conviene redactar un procedimiento de reclamaciones explícito, con plazo y evidencia en video, porque el reglamento de referencia no lo trae.

### Gaps
- No encontré las reglas completas de RobotChallenge (número de intentos, tiempo de calibración) por bloqueo del dominio.
- No encontré cifras publicadas de cuántos jueces o voluntarios usa cada evento.
- No encontré reglas documentadas sobre el tiempo de calibración en pista antes de competir, salvo la prohibición de aprender la pista en las sesiones de prueba de OSHWDem.

---

## 4. Categorías por nivel (novatos/kit, open/pro, con/sin turbina)

### Takeaway
En Latinoamérica es habitual separar **"con turbina"** y **"sin turbina"**, y muchas veces también **Jr/kit** y **Master/Pro**. La regla clave es que cualquier robot que lleve turbina, encendida o no, compite en "con turbina". OSHWDem/Open RoboSports permite turbinas en una sola categoría abierta.

### Cited Findings
- Anáhuac Mayab (Mérida, reglamento 2026): categorías Seguidor de Líneas **Jr** y **Master**, ambas con y sin turbina. Las restricciones de batería y motores solo aplican a **Jr Kit**; en Master no hay restricciones de batería ni motores (vía snippet). — [Anáhuac Mayab, Reglamento 2026](https://merida.anahuac.mx/hubfs/ANAHUAC%20-%20Templates/Eventos/Concurso%20de%20rob%C3%B3tica/Concurso%20de%20rob%C3%B3tica_Reglamento_2026.pdf?hsLang=es-mx); [Anáhuac Mayab, Concurso de robótica](https://merida.anahuac.mx/concurso-de-robotica)
- Copol Robotics Competition 2024 (Ecuador): en "sin turbina" no se permite ninguna turbina ni soporte extra de succión, y "todo seguidor de línea que traiga una turbina, así la active o no", va a "con turbina". Hay etapa preliminar y final por llaves, e incluye persecución (vía snippet). — [Copol CRC 2024, Seguidor de línea con y sin turbina / persecución](https://www.copol.edu.ec/pdf/crc2024/categorias_es/15_16_17_18_Seguidor_Li%CC%81nea_con_y_sin_turbina_persecucio%CC%81n.pdf)
- Roboticpeople: en la categoría **PRO sin turbina** el robot no puede usar turbina de succión (vía snippet). — [Roboticpeople, Velocistas](https://roboticpeople.com/cat-racer)
- Killtronic (UPS, Ecuador): categorías separadas con y sin turbina sobre la misma pista (vía snippet). — [Killtronic 7.0, categorías avanzadas](https://killtronic.ups.edu.ec/categorias-avanzadas/)
- OSHWDem Persecución permite "ayudas a la tracción (turbinas, alerones móviles, suspensiones)". — [OSHWDem Persecución](https://github.com/brico-labs/Regulamentos/blob/gh-pages/persecucion_velocistas_es.md)
- Robot CITCA (CENIDET, México): seguidor de línea en categorías **profesional** y **amateur** (vía snippet). — [CENIDET Robot CITCA, convocatoria](https://robotcitca.cenidet.tecnm.mx/docs/convocatoria.pdf)
- El Torneo Nacional de Robótica (UTT, 2026) incluye "Seguidor de Línea Cazador", para bachillerato y universidad (vía snippet). — [UT Tijuana, Convocatoria TNRYA 2026](https://uttijuana.edu.mx/wp-content/uploads/2026/02/Convocatoria-General-TNRYA-2026-1.pdf)
- OSHWDem exige al menos 3 equipos inscritos para celebrar una competencia. Si no se alcanzan, se ofrece estatus de exhibición. — [OSHWDem Reglas generales](https://github.com/brico-labs/Regulamentos/blob/gh-pages/reglas_xerais_es.md)

### Inferences
- Estructura sugerida para CUCEI, derivada de los ejemplos anteriores: (a) **Novatos/Kit**, sin turbina y con lista de componentes o kit cerrado; (b) **Pro sin turbina**; (c) **Pro con turbina** u **Open**, posiblemente en formato persecución. Aplicar la regla de Copol: turbina instalada = categoría con turbina.
- Fijar un mínimo de inscritos por categoría (OSHWDem usa 3) y fusionar o declarar exhibición si no se alcanza.
- Para atraer novatos: talleres previos y premio por mejor equipo debutante. Esto es una inferencia; no encontré datos sobre su efecto.

### Gaps
- No encontré estructuras de premios en efectivo publicadas ni montos. Las fuentes mexicanas mencionan reconocimiento a los tres primeros, premios en especie y acreditaciones a otros eventos (Robot CITCA, RoboSTEM México 2024, vía snippet), sin cifras.

---

## 5. Calendario (anuncio, talleres, días de prueba, publicación de la pista)

### Takeaway
Encontré poca información publicada sobre calendarios de organización. Los reglamentos fijan algunas reglas de tiempo: inscripción que cierra a más tardar 7 días antes, formato publicado tras cerrar inscripciones, posibilidad de no revelar la pista hasta el día del evento, y bases "congeladas" unas semanas antes (Robolid). BRC (Chile) acompaña su liga con talleres documentados.

### Cited Findings
- El organizador fija el cierre de inscripción a más tardar **7 días naturales antes** del evento. Si una competencia no alcanza el mínimo, avisa a los inscritos dentro de las **48 h** posteriores al cierre. — [OSHWDem Reglas generales](https://github.com/brico-labs/Regulamentos/blob/gh-pages/reglas_xerais_es.md)
- El formato final se publica, preferentemente, tras cerrar inscripciones, y puede cambiarse el mismo día por fuerza mayor, retrasos o ausencias. — [OSHWDem Reglas generales](https://github.com/brico-labs/Regulamentos/blob/gh-pages/reglas_xerais_es.md)
- El número de líneas y el sentido de giro pueden no revelarse hasta el día de la competencia. Los elementos elevados se avisan con antelación. — [Open RoboSports circuito.md](https://github.com/open-robosports/normativa-velocistas/blob/master/circuito.md)
- Robolid 2026: bases fechadas el 04/02/2026 y sujetas a cambio hasta el 9/03/2026 (vía snippet). — [AMUVA Robolid](https://amuva.eii.uva.es/competiciones/competition)
- BRC (Beauchef Robotics Challenge, Universidad de Chile) publica, junto al reglamento, un documento de "reglas y recomendaciones de talleres" (workshops.tex) y tiene versiones por año (BRC'18, BRC'19 Liga Velocistas). — [GitHub BeauchefRoboticsChallenge/RuleBook_velocistas](https://github.com/BeauchefRoboticsChallenge/RuleBook_velocistas)
- BRC publicó además un robot velocista de referencia, "BRCito", para BRC 2022. — [GitHub BeauchefRoboticsChallenge/BRCito](https://github.com/BeauchefRoboticsChallenge/BRCito)
- OSHWDem avisa a los participantes de cambios en la normativa entre ediciones (vía snippet). — [OSHWDem Competiciones 2024](https://www.oshwdem.org/competiciones-2024/)

### Inferences
- Cronograma sugerido para una primera edición (inferencia, sin fuente directa): T-6 meses, reglamento borrador y búsqueda de patrocinio; T-5, publicar reglamento y abrir preinscripción; T-4 a T-2, talleres (por ejemplo, un robot de referencia tipo BRCito) y "días de pista abierta"; T-1 mes, congelar bases (como Robolid, unas 4 semanas antes); T-7 días, cierre de inscripción (regla OSHWDem); día D, homologación, parque cerrado y competencia.
- Usar una pista de práctica pública distinta de la de competencia y revelar el trazado final solo el día del evento, siguiendo la práctica de Open RoboSports.

### Gaps
- No encontré guías de organizadores con un cronograma de meses ni datos sobre la asistencia a talleres.

---

## 6. Presupuesto y patrocinio

### Takeaway
No hay presupuestos de organizadores publicados en las fuentes accesibles. Los únicos precios verificables son: módulo MicroStart de unos 7–8.5 USD, banners impresos de cerca de 1 m² a 145–209 MXN en Mercado Libre (sin fecha) y una lona en Cosmos a 2,570 MXN + IVA (tamaño no indicado). CUCEI tiene precedente de patrocinio corporativo (Bosch Day 2018) y en Guadalajara Intel y HPE han apoyado equipos de robótica.

### Cited Findings
- MicroStart: unos **6.95 USD** (JSumo) y **8.41 USD** (RobotShop), consultado en 2026. — [JSumo](https://jsumo.com/microstart-sumo-minisumo-robot-start-module); [RobotShop](https://www.robotshop.com/products/microstart-sumo-minisumo-robot-start-module)
- Banners/lonas impresas de cerca de 1 m² en Mercado Libre México a **145–209 MXN**. No es un precio específico de Guadalajara y la fecha no aparece (vía snippet). — [Mercado Libre, lona publicitaria](https://listado.mercadolibre.com.mx/lona-publicitaria)
- Cosmos (México) lista una lona impresa a **2,570.00 MXN + 16 % IVA**, con 15 días de entrega, sin tamaño indicado (vía snippet). — [Cosmos, Lonas con calidad impresas](https://www.cosmos.com.mx/producto/lonas-con-calidad-impresas-1sd4/)
- El precio de la lona depende del número de tintas y de acabados como perforado u ojillos (vía snippet). — [Cosmos foro](https://www.cosmos.com.mx/foros/pregunta/que-precio-tiene-una-lona-impresa-de-6x2-con-mo-107308.html)
- Tablero de melamina de 1.22 × 2.44 m en 16 mm (formato Arauco). No encontré precio. — [Arauco melamina](https://tablered.mx.arauco.com/fichas/arauco-melamina.pdf); [Home Depot México, tableros de melamina](https://www.homedepot.com.mx/b/materiales-de-construccion/melamina/tableros-de-melamina)
- **Precedente de patrocinio en CUCEI:** CUCEI fue sede por primera vez del **Bosch Day-México 2018**, un reto donde estudiantes desarrollan proyectos con tecnología de la empresa. — [UdeG Comsoc, Bosch Day CUCEI 2018](https://comsoc.udg.mx/print/60602)
- En 2024 el equipo de robótica PrepaTec Guadalajara (FIRST) tuvo apoyo de empresas como Mido Group, **Intel** y **HPE**, que cubrieron inscripción y ayudaron a revisar el diseño (vía snippet; el buscador lo atribuyó a una nota de Conecta Tec, pero no pude identificar la URL exacta entre los resultados de conectastg.tec.mx, así que hay que verificarlo). — [Conecta Tec, etiqueta FIRST Robotics Competition](https://conecta.tec.mx/es/noticias/etiqueta/first-robotics-competition)
- La UdeG organizó un concurso de robótica en CUCiénega en octubre de 2024. La convocatoria no menciona patrocinadores (vía snippet). — [Convocatoria concurso de robótica CUCiénega 2024](https://cuci.udg.mx/sites/default/files/convocatorias/convocatoria_para_el_concurso_de_robotica_cucienega_2024.pdf)
- En RoboSTEM México 2024 los tres primeros de cada competencia recibieron premios físicos de organizadores y **patrocinadores**. Robot CITCA ofrece acreditaciones a eventos y premios en especie (vía snippet). — [IEEE vTools, RoboSTEM México](https://events.vtools.ieee.org/event_media/download/35617); [CENIDET Robot CITCA](https://robotcitca.cenidet.tecnm.mx/docs/convocatoria.pdf)
- El reglamento de Open RoboSports prevé publicidad impresa en la lona, a 10 cm o más de la pista, lo que permite vender espacio a patrocinadores. — [Open RoboSports circuito.md](https://github.com/open-robosports/normativa-velocistas/blob/master/circuito.md)

### Inferences
- **Estimación orientativa (2026, MXN), basada parcialmente en los precios citados y con supuestos propios que deben cotizarse:**
  - Lona de competencia de unos 3 × 2 m (6 m²): a 145–209 MXN/m², unos 870–1,250 MXN. Dos lonas (competencia + práctica): unos 1,700–2,500 MXN. Una lona de mayor calidad (mate, gramaje alto, sin brillo) puede costar más; hay que cotizar con impresoras de gran formato de Guadalajara y pedir explícitamente acabado mate y negro sólido.
  - Cronómetro DIY (ESP32/Arduino + sensor láser o ToF + display + carcasa): no encontré BOM con precio. Cotizar con distribuidores locales.
  - MicroStart opcional: unos 7–8.5 USD por unidad (más envío e importación).
- Patrocinadores potenciales: Bosch, por su precedente directo en CUCEI; Intel y HPE, por apoyos documentados a robótica en Guadalajara. De Continental, Flex, Jabil, Oracle o HP no encontré evidencia de patrocinio de robótica en Guadalajara, así que serían prospectos sin precedente verificado.
- Contrapartidas posibles: logos en la lona (fuera del margen de 10 cm), nombre de categoría ("Copa X Pro con turbina"), stand de reclutamiento y premios en especie (componentes, tarjetas de desarrollo).

### Gaps
- No encontré presupuestos reales de organizadores (OSHWDem, Robolid, Cosmobot, RobotChallenge) ni montos de premios.
- No encontré el precio actual de melamina de 16 mm en Guadalajara ni el precio por m² de lona mate de alta calidad.
- No encontré campañas de crowdfunding para competencias de seguidores de línea.
- No encontré evidencia de patrocinio de robótica de Continental, Jabil, Flex, Oracle, HP ni de distribuidores de electrónica mexicanos (UNIT Electronics, AG Electrónica); la búsqueda no los vincula a ningún torneo.

---

## 7. Seguridad (LiPo, turbinas, ESD)

### Takeaway
Las prácticas estándar de otras competencias de robótica son: cargar las LiPo solo dentro de **bolsas ignífugas**, en una **zona de carga designada** y **siempre supervisadas**, no cargar baterías calientes, y tener un **cubo con agua o arena** para incidentes. No encontré reglas específicas de turbinas ni de ESD para velocistas, más allá de prohibir dañar la pista.

### Cited Findings
- Student Robotics: toda batería en carga debe estar dentro de una bolsa de carga ignífuga. Ante un incidente, la batería se mete con su bolsa en un cubo de agua y no se saca. — [Student Robotics, battery charging](https://studentrobotics.org/runbook/competition/team-support/battery-charging/)
- BattleBots/NHRL: las baterías de litio se cargan en bolsa ignífuga específica y en zona de carga o almacenamiento designada, nunca en el área de pits. Nunca cargar una batería caliente o tibia. — [NHRL Safety wiki](https://nhrl.io/wiki/index.php/Safety); [Duke Combat Robotics, Battery management](https://combatrobotics.wiki.duke.edu/index.php/Battery_management)
- Nunca cargar sin supervisión. — [BYU Combat Robotics, LiPo safety](https://combatrobotics.byu.edu/getting-started/lipo-safety)
- RoboNation (RoboSub/RoboBoat) exige que los equipos traigan bolsas LiPo-safe y tiene bolsas disponibles en sitio. — [RoboNation, 5.2 Safety Requirements](https://robonation.gitbook.io/robosub-resources/section-5-rules-and-requirements/5.2-safety-requirements); [RoboNation Battery Safety Requirements](https://robonation.org/app/uploads/sites/4/2020/02/Battery-Safety-Requirements_RS19.pdf)
- Guías universitarias de LiPo y litio: [UMD Robotics drone lab, Li-Po](https://facilities.robotics.umd.edu/droneLab/safety/batteries.html); [CMU EHS, lithium ion battery best practices](https://www.cmu.edu/ehs/Guidelines/lithium-ion-battery-best-practices.pdf); [Robohub, battery safety and fire handling](https://robohub.org/battery-safety-and-fire-handling/)
- En velocistas, los robots "no deben dañar la pista ni a otros robots", y los robots de exhibición deben cumplir las normas de seguridad de la competencia equivalente y responder por la seguridad del público. — [OSHWDem Persecución](https://github.com/brico-labs/Regulamentos/blob/gh-pages/persecucion_velocistas_es.md); [OSHWDem Reglas generales](https://github.com/brico-labs/Regulamentos/blob/gh-pages/reglas_xerais_es.md)

### Inferences
- Para CUCEI: una mesa de carga única con regletas, bolsas LiPo-safe obligatorias, cubo de arena o agua y extintor (lo debe validar Protección Civil de la UdeG), y prohibición de cargar en pits sin bolsa. Las turbinas son ventiladores pequeños de alta velocidad, así que conviene exigir carcasa o protección de la hélice y separar al público de la pista con una valla de al menos 1 m. Estas son recomendaciones propias, no citadas de reglamentos de velocistas.
- Para ESD, basta con recomendaciones generales (pulsera antiestática en la mesa de reparación); no encontré reglas de eventos.

### Gaps
- No encontré reglas de seguridad de turbinas ni de ESD en reglamentos de velocistas.
- No encontré la normativa de Protección Civil de Jalisco o de la UdeG para eventos con baterías de litio.

---

## 8. Lecciones aprendidas y problemas comunes; guías y plantillas de reglamento publicadas

### Takeaway
Los reglamentos de referencia muestran, en las propias reglas, los problemas que los organizadores ya tuvieron: **ruedas con adhesivo que ensucian la pista** (de ahí la prueba de papel blanco y la sanción progresiva), **variaciones de iluminación y flashes** (de ahí la calibración en sitio), **pistas irregulares**, **atajos**, **choques frontales en persecución** y **robots que no arrancan**. Hay plantillas reutilizables con licencia abierta (Open RoboSports CC BY-SA y OSHWDem CC BY 4.0). No encontré post-mortems narrativos de organizadores en las fuentes accesibles.

### Cited Findings
- Problema de adhesivos en las ruedas: OSHWDem solo permite adhesivos de modelismo y anula el intento si el exceso ensucia la pista. En persecución, la primera falta es un aviso y la reincidencia puede llevar a descalificación. Los jueces revisan las ruedas con papel blanco. — [OSHWDem Velocistas](https://github.com/brico-labs/Regulamentos/blob/gh-pages/velocistas_es.md); [OSHWDem Persecución](https://github.com/brico-labs/Regulamentos/blob/gh-pages/persecucion_velocistas_es.md)
- Iluminación: los reglamentos avisan que la luz puede variar y que no se garantizan condiciones sin flashes, y piden que los sensores se puedan configurar en sitio. Robolid también avisa de distintos niveles de luz (vía snippet). — [OSHWDem Velocistas](https://github.com/brico-labs/Regulamentos/blob/gh-pages/velocistas_es.md); [Open RoboSports circuito.md](https://github.com/open-robosports/normativa-velocistas/blob/master/circuito.md); [AMUVA Robolid](https://amuva.eii.uva.es/competiciones/competition)
- Superficie: OSHWDem y Robolid admiten que la pista "no es perfectamente lisa" y tiene pequeñas irregularidades. — [OSHWDem Velocistas](https://github.com/brico-labs/Regulamentos/blob/gh-pages/velocistas_es.md); [AMUVA Robolid](https://amuva.eii.uva.es/competiciones/competition)
- Choques frontales en persecución: un duelo se anula si un robot sale a una sección donde reentrar implicaría riesgo de choque frontal. — [Open RoboSports competicion.md](https://github.com/open-robosports/normativa-velocistas/blob/master/competicion.md)
- Robots que no arrancan: se permite una repetición por fallo de arranque, y si ninguno arranca en el duelo, se repite. — [Open RoboSports competicion.md](https://github.com/open-robosports/normativa-velocistas/blob/master/competicion.md)
- Autoría y "robots comprados": OSHWDem dio a los jueces la potestad de pedir el repositorio o esquemático y excluye a quien falsee la autoría. — [OSHWDem Reglas generales](https://github.com/brico-labs/Regulamentos/blob/gh-pages/reglas_xerais_es.md)
- Baldosas modulares: los usuarios de RobotSquare reportaron problemas de alineación y una baldosa de curva doble desalineada. — [RobotSquare](https://robotsquare.com/?p=1581)
- Cronómetro: UVigo pasó de un sensor IR a un ToF láser VL53L0X y documenta el balance entre precisión, inmunidad a interferencias y respuesta. — [EEI-Stopwatch](https://github.com/mgesteiro/EEI-Stopwatch)
- Pololu (LVBots) recomienda cables M-F en lugar de los F-F que se ven en las fotos de su cronómetro. — [Pololu Blog LVBots 2018](https://www.pololu.com/blog/776/video-lvbots-may-2018-line-following-competition)
- **Plantillas y reglamentos reutilizables:**
  - Open RoboSports, *Normativa abierta para competiciones de robots velocistas* (CC BY-SA; archivos robots.md, circuito.md, competicion.md). — [GitHub open-robosports/normativa-velocistas](https://github.com/open-robosports/normativa-velocistas)
  - Reglamentos de OSHWDem en ES/GL: velocistas, persecución de velocistas, siguelíneas, reglas generales y más (contenido CC BY 4.0, según el pie del documento de persecución). — [GitHub brico-labs/Regulamentos](https://github.com/brico-labs/Regulamentos); sitio publicado: [brico-labs.github.io/Regulamentos](http://brico-labs.github.io/Regulamentos)
  - Beauchef Robotics Challenge (Chile): RuleBook en LaTeX más guía de talleres. — [GitHub BeauchefRoboticsChallenge/RuleBook_velocistas](https://github.com/BeauchefRoboticsChallenge/RuleBook_velocistas)
  - IEEE Student Branch TU/e: reglas v1.1 (abr 2024) y v1.3 (dic 2024), y página del comité organizador. — [IEEE TU/e v1.3](https://ieee.tue.nl/wp-content/uploads/2024/12/IEEE__Linefollwer_Competition_Rules_v1_3.pdf); [IEEE TU/e wiki, Line Follower committee](https://ieee.tue.nl/wiki/general/committees-general-2/line-follower)
  - Robotex International, Line following (2025). — [Robotex PDF](https://robotex.international/wp-content/uploads/2025/10/Line-following-ENG.pdf); [Robotex Line Following](https://robotex.international/line-following/)
  - Mexicanos: Robomatrix (2018), Anáhuac Mayab (2026), ICTI Michoacán (2025). — [Robomatrix](http://robomatrix.org/wp-content/uploads/2016/08/ReglamentoSeguidordeLinea.pdf); [Anáhuac Mayab 2026](https://merida.anahuac.mx/hubfs/ANAHUAC%20-%20Templates/Eventos/Concurso%20de%20rob%C3%B3tica/Concurso%20de%20rob%C3%B3tica_Reglamento_2026.pdf?hsLang=es-mx); [ICTI Michoacán](https://icti.michoacan.gob.mx/wp-content/uploads/2025/09/B.-Carrera-de-Seguidores-De-Linea.pdf)
  - Software de marcador con overlay para streaming (Bricolabs). — [brico-labs/oshwdem-robots-overlay](https://github.com/brico-labs/oshwdem-robots-overlay)

### Inferences
- La forma más rápida y legítima de tener un reglamento de nivel medio-alto es **adaptar Open RoboSports/OSHWDem**, que tienen licencia abierta y atribución, añadiendo: categorías por nivel y por turbina (estilo latinoamericano), procedimiento de reclamaciones, reglas de seguridad LiPo y la especificación de la lona local. Esto además hace la pista compatible con la escuela hispana.
- Hay que prever el desgaste de la lona por robots con turbina y adhesivo: tener lona de repuesto, limpiar entre rondas (paño seco o alcohol isopropílico, según el material) y aplicar la prueba de papel blanco. Es una inferencia a partir de las reglas, no un post-mortem citado.

### Gaps
- No encontré post-mortems narrativos de organizadores (blogs de OSHWDem, Cosmobot, Robolid, RobotChallenge) sobre daños a la pista por succión, problemas de iluminación o disputas de cronometraje. Los blogs de OSHWDem y A Industriosa (por ejemplo, "Ratibroombroom rises!") aparecieron en la búsqueda pero sus dominios estaban bloqueados.
- No encontré una guía formal de organizador de RobotChallenge, Robotex ni de una rama estudiantil IEEE (fuera del reglamento de TU/e).
- No pude leer el detalle de Cosmobot ni de Robolid (dominios bloqueados o sin documentación encontrada).
