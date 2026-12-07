# CUCEI puede encender la escena velocista tapatía

CUCEI puede organizar una competencia de velocistas de nivel medio-alto y ocupar el hueco que deja Talent Land al salir de Guadalajara en 2026. La vía más rápida y legítima tiene tres pasos. Primero, adaptar los reglamentos abiertos de Open RoboSports (CC BY-SA) y OSHWDem (CC BY 4.0). Segundo, añadir la división latinoamericana "sin turbina / con turbina" y una categoría de Iniciación con kit estándar. Tercero, fijar un **envolvente compatible**: robot de ≤ 25 × 20 × 13 cm y ≤ 1 kg, línea negra de 19 ± 1 mm sobre lona blanca mate y llantas sin aditivos. Con eso, un robot legal en CUCEI también lo es en MECAMEX/Robochallenge (Rumania), en RoboCore y en OSHWDem. Al estudiante que no sabe por dónde empezar, la evidencia le da buenas noticias. Un robot de 100–150 g con 16 sensores analógicos, STM32 o RP2040, dos micromotores Pololu 10:1, batería 2S y un control PD a 1 kHz llega a unos 2–3 m/s. Cuesta del orden de 3,000–6,000 MXN (estimación) y la turbina se puede añadir después como módulo. HyperLine V3, un robot rumano de ~100 g sin turbina, ganó la final mundial de InfoMatrix por más de 2 s. La turbina sí multiplica el agarre: en teoría da ~1.7× de velocidad en curva con 300 g de succión sobre un robot de 150 g. Pero cuánto pesa esa ventaja depende sobre todo del radio mínimo que fije el reglamento, y esa es la palanca principal del organizador. El software abierto (FujitoraBot, Kwark, DragonBot2, Pololu) cubre todo el camino, del PD al mapeo tipo Robotrace. Sin embargo, varias bases populares no tienen licencia o son GPL o no comerciales, así que CUCEI debe escribir su propio núcleo MIT inspirado en ellas. Una advertencia de método: la red de la investigación bloqueó muchos sitios oficiales. Buena parte de las cifras de reglamentos viene de fragmentos de buscador, y la sección final las lista para verificarlas.

## Tres familias de reglamento definen al velocista moderno

Los reglamentos del mundo caben en tres familias, y conocerlas evita diseñar un robot que solo sirva en un torneo. La **familia europea/internacional** (RobotChallenge, Robotex, Robochallenge de Bucarest, Robotic Day de Praga) usa **línea negra de 15 mm sobre blanco**, robots de 25–32 cm, mejor tiempo de 2–3 intentos y un límite de 2–3 min por intento. La **familia ibérica/latinoamericana** (OSHWDem, Robolid, Colombia, Ecuador, México) usa líneas de **18–20 mm**, radios generosos (OSHWDem: **40 cm**), la modalidad de **persecución** en dos carriles y categorías separadas con y sin turbina. La **familia Robotrace** japonesa (NTF, All Japan Micromouse), que copian RoboCore en Brasil y UKMARS en Reino Unido, usa **línea blanca de 19 mm sobre negro**, radio mínimo de **10 cm**, marcadores laterales de curva, salida y meta, cruces a 90° y cursos de hasta **60 m** con 3 min para hasta 5 carreras ([NTF Robotrace](https://www.ntf.or.jp/mouse/rt_kitei.html); [OSHWDem velocistas](https://rules.oshwdem.org/velocistas_es); [RC-LineFollower.pdf](https://www.robotchallenge.org.cn/doc/en/RC-LineFollower.pdf)).

### Especificaciones de pista comparadas

| Competencia (año) | Superficie / línea | Ancho | Radio mínimo | Longitud / campo | Extras | Fuente |
|---|---|---|---|---|---|---|
| RobotChallenge Line Follower | blanco / negra | 15 mm | no obtenido (se permiten giros cerrados) | campo 2.8 × 4.5 m | sin intersecciones; tramos paralelos a ≥ 15 cm | [RC PDF](https://www.robotchallenge.org.cn/doc/en/RC-LineFollower.pdf) |
| RobotChallenge LF Enhanced | idem | 15 mm | — | — | hueco de 10 cm (nunca en curva), ladrillo ≈ 25 × 12 × 6.5 cm, balancín ≥ 50 cm con eje < 12 cm | [RC PDF](https://www.robotchallenge.org.cn/doc/en/RC-LineFollower.pdf) |
| Robotex LF (2025/26) | blanco / tinta negra | 15 mm (LEGO: 20 mm) | 0 (esquinas vivas) | — | 25 cm libres a cada lado salvo en cruces | [Robotex 2026](https://robotex.international/wp-content/uploads/2026/02/Line-following-ENG-1.pdf); [LEGO](https://robotex.international/lego-line-following/) |
| Robotex Enhanced (2026) | idem | 15 mm | — | — | esquinas de 90°, intersecciones, cortes, balancines, colinas; retomar la línea ≤ 30 cm tras un obstáculo | [Robotex Enh.](https://robotex.international/wp-content/uploads/2026/02/Line-Following-Enhanced-ENG-1.pdf) |
| RoboGames (EE. UU.) | — / negra | ≈ ½" (12.7 mm) | — | "111 × 2448 cm" (cifra dudosa) | tramos adyacentes a ≥ 15 cm | [RoboGames](https://robogames.net/rules/line-following.php) |
| OSHWDem Velocistas (Rev. 2, 2018) | lona blanca / negra | 20 mm | 40 cm | 8–10 m, cerrado | margen ≥ 10 cm al borde | [OSHWDem](https://rules.oshwdem.org/velocistas_es); [GitHub brico-labs](https://github.com/brico-labs/Regulamentos/blob/gh-pages/velocistas_es.md) |
| OSHWDem / Open RoboSports Persecución (Rev. 1, 2019) | lona PVC blanca, 1 o 2 líneas | 20 ± 2 mm | 40 ± 2 cm | cerrado | carriles a 20 ± 1 cm entre centros; marcas de salida opuestas a 10 cm; rampas suaves ≤ 25° si se avisan | [Open RoboSports circuito.md](https://github.com/open-robosports/normativa-velocistas/blob/master/circuito.md) |
| Robotrace NTF (rev. 2024) | madera negro mate / cinta blanca | 19 mm | 10 cm (15 cm en 2006) | ≤ 60 m | cruces a 90° ± 5°; peralte ≤ 5°; meta 1 m detrás de la salida; marcadores de salida/meta a la derecha y de curva a la izquierda | [NTF](https://www.ntf.or.jp/mouse/rt_kitei.html); [NTF EN](https://www.ntf.or.jp/mouse/rule/kitei_trace-EN.html) |
| RoboCore Seguidor de Linha (03/09/2024) | mantas de goma negras / blanca | 19 ± 1 mm | 100 mm | ≤ 60 m Pro, ≤ 20 m Júnior | cruces a 90 ± 5° con 250 mm rectos a cada lado; ≥ 200 mm entre tramos y al borde; inclinación ≤ 5°; juntas ±3 mm | [RoboCore 2024](https://robocore-eventos.s3.sa-east-1.amazonaws.com/public/Regras+-+Seguidor+de+Linha.pdf) |
| Robochallenge Line Follower (Bucarest) | blanco / negra | 15 mm | — | línea a ≥ 15 cm del borde | tramos a ≥ 15 cm; si pierde la línea, reinicia desde la salida | [robochallenge.ro LF](https://robochallenge.ro/regulation/line-follower) |
| Robochallenge Line Follower Turbo | blanco / negra | 15 mm | 75 mm | — | loops sin intersecciones; ángulo agudo mínimo de 70° (otra página dice 90°) | [RO Turbo](https://robochallenge.ro/regulation/line-follower-turbo) |
| Robotic Day (Praga, 2018–24) | blanco / negra | ≈ 15 mm | diámetro 10 cm | — | huecos de hasta 20 cm; detector de cronometraje a 4 cm de altura | [Robotic Day 2024](https://robotickyden.cz/2024/rules/2024-Line_Follower-ENv1.pdf) |
| MEB Hızlı Çizgi İzleyen (Turquía, 2026) | dekota negra mate de 5 mm | — | — | ancho 1560 mm, carriles de 390 mm | carriles paralelos | [MEB 2026](https://robot.meb.gov.tr/yukleme/Robot2026/6_hizli_cizgi_izleyen_V1.pdf) |
| Robotic People Velocista PRO (Colombia, 2023) | negro / blanca | 15 ± 5 mm | 12 cm interno | — | líneas a ≥ 18 cm | [UTB/RPF 202301](https://www.utb.edu.co/wp-content/uploads/2023/10/3.-Seguidor-Velocista-PRO-UTBot-RPF.pdf) |
| Runibot velocista turbinado (Bogotá) | blanco / negra | 18 mm | > 10 cm (reglamentos derivados) | — | sin cruces; una versión permite pendientes de hasta 20° | [U. América](https://repository.uamerica.edu.co/server/api/core/bitstreams/6aa9f685-c5aa-4fb7-b5f2-6f5161238c14/content) |
| UKMARS | negro / blanca | 19 mm | 100 mm | lámina PVC A0 o doble A0 | — | [UKMARS](https://registration.ukmars.org/challenges); [UKMARS tracks](https://ukmars.org/resources/line-follower-tracks/) |
| Robomatrix (IPN, México, 2018) | banner blanco / negra | 20 mm ± 5 % | — | 10–25 m | variante con obstáculos | [Robomatrix](http://robomatrix.org/wp-content/uploads/2016/08/ReglamentoSeguidordeLinea.pdf) |
| COPOL CRC 2024 (Ecuador) | blanco / cinta negra | — | 30 cm (fragmento) | — | con y sin turbina; persecución | [COPOL](https://www.copol.edu.ec/pdf/crc2024/categorias_es/15_16_17_18_Seguidor_Li%CC%81nea_con_y_sin_turbina_persecucio%CC%81n.pdf) |
| Robolid 2026 (Valladolid) | blanco / negra | 2 ± 0.5 cm | > 20 ± 5 cm | circuito 4 × 6 m (2024) | margen blanco ≥ 13 ± 0.5 cm por lado; luz variable | [AMUVA](https://amuva.eii.uva.es/competiciones/competition); [UVa 2024](https://comunicacion.uva.es/en/detalle/Cerca-de-80-personas-participan-en-las-jornadas-de-robotica-Robolid-2024/) |

La tabla muestra dos convenciones de línea, **15 mm negra** y **19–20 mm** (blanca en Robotrace/RoboCore y negra en OSHWDem/México). El radio mínimo es la variable que más cambia: va de **0** (Robotex) y **7.5 cm** (Robochallenge Turbo) a **10 cm** (Robotrace/RoboCore), **12 cm** (Robotic People), **20 cm** (Robolid), **30 cm** (COPOL) y **40 cm** (OSHWDem). Ningún reglamento revisado define un estándar de "pistas modulares" con baldosas. OSHWDem imprime lona, Robotrace pinta tableros de madera y pega cinta, RoboCore usa mantas de goma y MEB usa dekota de 5 mm.

### Envolventes, peso y aditamentos permitidos

| Competencia | Dimensiones máx. | Masa máx. | Succión | Otras restricciones | Fuente |
|---|---|---|---|---|---|
| RobotChallenge LF | 30 × 30 cm | 3 kg | sin regla explícita | inspección con contenedor; autonomía total desde la salida | [RC PDF](https://www.robotchallenge.org.cn/doc/en/RC-LineFollower.pdf) |
| Robotex LF / Enhanced | 25 × 25 × 25 cm / 30 × 30 × 30 cm | 1 kg / 3 kg | — | texto de LF sin fecha | [Robotex LF](https://robotex.international/line-following/) |
| RoboGames | 25 × 25 × 7 cm | 500 g | — | "strictly enforced" | [RoboGames](https://robogames.net/rules/line-following.php) |
| OSHWDem Velocistas | huella A4 (210 × 297 mm) × 130 mm | < 2000 g | — | sin reprogramar firmware una vez iniciada la competición; calibración en sitio | [OSHWDem](https://rules.oshwdem.org/velocistas_es) |
| OSHWDem Persecución | 30 × 20 × 13 cm (cajón) | 2 kg | **permitida** (turbinas, alerones móviles, suspensiones) | aditivos solo si no ensucian; prueba de papel blanco | [OSHWDem persec.](https://github.com/brico-labs/Regulamentos/blob/gh-pages/persecucion_velocistas_es.md) |
| Robotrace NTF | 25 × 25 × 20 cm | — | una versión la prohibía; el texto 2024 consultado no la menciona | en 2010 no se permitía cambiar baterías | [NTF](https://www.ntf.or.jp/mouse/rt_kitei.html); [NTF 2011](https://ntf.or.jp/mouse/micromouse2011/rulerobotrace-EN.html) |
| RoboCore 2024 | 250 × 250 × 200 mm, fijas durante la carrera | — | **permitida** (turbinas, hélices) si no daña la pista | prohibido añadir productos a las llantas; solo se limpian con cinta adhesiva; parámetros ajustables entre intentos por botones o de forma remota | [RoboCore 2024](https://robocore-eventos.s3.sa-east-1.amazonaws.com/public/Regras+-+Seguidor+de+Linha.pdf) |
| Robochallenge Turbo | marco sin fondo de 250 × 250 mm | 1000 g | **EDF obligatorio**, se prueba con el robot boca abajo | — | [RO Turbo](https://robochallenge.ro/regulation/line-follower-turbo) |
| Robotic Day 2024 | sección 32 × 32 cm, largo libre, altura ≥ 4 cm | — | — | interruptor de emergencia visible arriba; espacio para pegatina de 10 × 7 cm | [Robotic Day](https://robotickyden.cz/2024/rules/2024-Line_Follower-ENv1.pdf) |
| MEB Hızlı (2026) | caja de 250 × 250 × 60 mm | sin límite | — | — | [MEB](https://robot.meb.gov.tr/yukleme/Robot2026/6_hizli_cizgi_izleyen_V1.pdf) |
| Pascual Bravo (Medellín, 2024) | 30 × 20 cm, alto libre | — | en "sin turbina" debe ir apagada (descalificación si se activa) | prohibido el control y la calibración inalámbricos en carrera (RC, BT, Wi-Fi, IR) | [Pascual Bravo](https://expotecnologica.pascualbravo.edu.co/wp-content/uploads/2024/10/Robot_Velocista.pdf) |
| COPOL 2024 | 30 × 30 cm × 10 cm de alto | — | todo robot que traiga turbina, "así la active o no", va a "con turbina" | — | [COPOL](https://www.copol.edu.ec/pdf/crc2024/categorias_es/15_16_17_18_Seguidor_Li%CC%81nea_con_y_sin_turbina_persecucio%CC%81n.pdf) |
| España (resumen IEEE Uniovi, 2012) | 20 × 30 cm × 15 cm | — | — | activación tirando de un cordón de 50 cm | [ieeesb-uniovi](http://ieeesb-uniovi.es/noticias/2012/03/reglamentacion-velocistas-rastreadores/) |
| IPN TRyTA 2019 (con turbina) | — | — | permitida | sin partes móviles antes de la señal | [TRyTA](https://www.tryta.ipn.mx/2019seguidor%20clasico%20con%20turbina.pdf) |

Un cruce útil para el organizador: un robot de **≤ 25 cm de largo × 20 cm de ancho × 13 cm de alto y ≤ 1 kg** cabe a la vez en RoboCore, Robotrace, Robotex LF, Robochallenge Turbo, OSHWDem velocistas y persecución, Pascual Bravo y Robotic Day. Solo quedan fuera los límites atípicos de RoboGames (7 cm de alto, 500 g) y MEB (6 cm de alto). Es un cálculo propio sobre las tablas anteriores, y es la base del envolvente que se propone más abajo. Ningún reglamento principal regula de forma explícita los neumáticos pegajosos ni la telemetría inalámbrica de un solo sentido. Las únicas pistas al respecto son la prueba de papel blanco de OSHWDem, la prohibición de aditivos de RoboCore y la prohibición total de enlaces inalámbricos en carrera de los reglamentos colombianos.

### Formatos: contrarreloj domina y la persecución da espectáculo

El formato dominante es la **contrarreloj al mejor de N intentos**. RobotChallenge da 3 intentos de hasta 3 min, y un intento no terminado se registra como 03:00:01. Robotex Cyprus da 2 intentos no consecutivos, con ajustes entre ellos, arranque ≤ 3 s tras la orden y vuelta máxima de 2 min. OSHWDem da **2 intentos de 3 vueltas seguidas**: el cronómetro arranca con el primer movimiento y para al cerrar la tercera vuelta. Robotrace da 3 min para hasta 5 carreras. RoboCore da hasta 5 min por turno con 3 intentos consecutivos, y la vuelta solo vale si el robot se detiene solo en la zona de llegada y permanece ahí ≥ 2 s ([CY ROB LF](https://robotex.org.cy/assets/files/Regulations/Regulations%20in%20English/CY%20ROB-Rules-LINE%20FOLLOWING%28English%29.pdf); [OSHWDem](https://rules.oshwdem.org/velocistas_es); [NTF](https://www.ntf.or.jp/?page_id=68); [RoboCore 2024](https://robocore-eventos.s3.sa-east-1.amazonaws.com/public/Regras+-+Seguidor+de+Linha.pdf)). Cada torneo castiga distinto perder la línea. Robochallenge reinicia desde la salida y en Turbo pone 3:00 a la segunda pérdida. Robotex tolera hasta 3 s fuera si el robot vuelve en el sentido correcto. Robotic Day y UTB Robogames aceptan la recuperación siempre que no se acorte camino ([RO Turbo](https://robochallenge.ro/regulation/line-follower-turbo); [Robotex 2026](https://robotex.international/wp-content/uploads/2026/02/Line-following-ENG-1.pdf); [robogames.utb.cz](https://robogames.utb.cz/pravidla/)). El **cara a cara** mejor documentado es la persecución de OSHWDem/Open RoboSports. Tiene una clasificación de 2 intentos de 1 vuelta cronometrada y luego eliminatorias al mejor de 3. Los robots salen desde puntos opuestos 5 s después de activarse, y gana quien alcanza al rival, quien permanece más en pista o, tras 3 min, quien recortó más distancia ([Open RoboSports competicion.md](https://github.com/open-robosports/normativa-velocistas/blob/master/competicion.md)). Talent Land 2018 en Guadalajara ya usó persecución, con una variante con loop vertical de 360° ([TecNM/DGEST](http://www.dgest.gob.mx/ciencia-y-tecnologia/arrasan-estudiantes-del-tecnm-en-talent-land)).

### RobotChallenge y Robochallenge son organizadores distintos

En la prensa mexicana se confunden dos marcas. **RobotChallenge** publica su reglamento en robotchallenge.org.cn, con categorías LEGO Line Follower, Line Follower y Line Follower Enhanced (revisadas el 15-sep-2025), y su edición 2026 fue en Pekín. Ahí compitió el Tec de Zacatepec en "Seguidor de Línea Profesional con Turbina" y ganó HyperLine Robotics en Enhanced Adult ([RC-LineFollower.pdf](https://www.robotchallenge.org.cn/doc/en/RC-LineFollower.pdf); [Diario de Morelos](https://www.diariodemorelos.com/noticias/estudiantes-tecnologico-zacatepec-representaran-mexico-en-competencia-mundial-robotica); [HyperLine Robotics](https://hyperlinerobotics.com/competitions)). **Robochallenge** es el evento de Bucarest (robochallenge.ro), con Line Follower, Enhanced, Kids, Drag Race y **Turbo**. Es al que dan pase MECAMEX ("RobochallengeMx") y Robot Games Zero Latitud ([robochallenge.ro](https://robochallenge.ro/regulation/line-follower-turbo); [MECAMEX](https://www.mecamex.org/events/3er-robochallengemx-jueves-16)). Hay incluso un tercer organizador, International Robot Challenge ([international-robotchallenge.org](https://www.international-robotchallenge.org/competition/line-follower)). Para alinear a CUCEI con "RoboChallenge Rumania", la referencia correcta es robochallenge.ro: **línea de 15 mm**, Turbo con **EDF obligatorio, ≤ 1000 g, 250 × 250 mm y radio ≥ 75 mm**.

### Robotrace premia mapear primero y correr después

Robotrace es la disciplina más sofisticada del género. Desde 2018 el All Japan la corre como evento único, sin preliminares. El cronometraje va del sensor de salida al de meta, y el robot debe detenerse solo en la zona de meta (±20 cm) al menos 2 s. Las puertas miden 40 × 25 cm y hay ≥ 25 cm de recta antes y después de la salida y la meta ([NTF page_id=948](https://www.ntf.or.jp/?page_id=948); [NTF 2018](https://ntf.or.jp/mouse/micromouse2018/index_EN.html)). El ganador de 2023 registró 19.700 s en la primera carrera (exploración), luego 5.166 s, dos retiros y finalmente 4.846 s. Es el patrón de mapear lento y luego optimizar ([NTF 2023](https://www.ntf.or.jp/alljapan2023/%E5%A4%A7%E4%BC%9A%E7%B5%90%E6%9E%9C/)). Una versión del reglamento NTF prohibía el "mecanismo de succión para aumentar la adherencia", pero no se encontró esa cláusula en el texto 2024. Un blog afirma que la prohibición se impuso en 2011 por seguridad, aunque es fuente única ([micromouseonline 2011](https://micromouseonline.com/2011/11/21/all-japan-micromouse-2011-finals/)). Los ganadores actuales sí usan succión (ver la sección de turbina), así que la cláusula probablemente ya no rige. No se encontraron las dimensiones exactas de los marcadores. El dato de 80 × 19 mm a 40 mm del centro corresponde a otra competencia japonesa, y el reglamento IEEE TU/e usa marcas de 19 × 40 mm a 40 mm de la pista ([熱田の森](https://www.denpa.ac.jp/course/robot/upload/20191220/guide24.pdf); [IEEE TU/e v1.3](https://ieee.tue.nl/wp-content/uploads/2024/12/IEEE__Linefollwer_Competition_Rules_v1_3.pdf)).

### La turbina pasó de prohibida a categoría propia

La tendencia de 2018 a 2026 es **institucionalizar la turbina en categorías separadas** en lugar de prohibirla o permitirla sin más. Colombia (Robotic People, Pascual Bravo), Ecuador (COPOL 2024, Robot & Science Challenger) y México (MECAMEX, IPN-TRyTA, UPY, UTCH, ROBOTECPA, Anáhuac Mayab) separan "sin turbina" y "con turbina". Robochallenge creó Line Follower Turbo con EDF **obligatorio**. OSHWDem permite turbinas en una sola categoría abierta de persecución ([Robotic People](https://roboticpeople.com/cat-racer); [RO news](https://robochallenge.ro/news/robochallenge-new-challenge-line-follower-turbo); [UTCH 2025](https://www.utch.edu.mx/wp-content/uploads/2025/09/Reglamento-Seguidor.pdf); [ROBOTECPA 2026](https://robotecpa.com/wp-content/uploads/2026/03/ROBOTECPA-2026-SEGUIDOR-DE-LINEA.pdf)). La regla de verificación más limpia viene de COPOL: **turbina instalada = categoría con turbina**, la active o no. La prueba física más clara viene de Rumania: el robot boca abajo con el EDF encendido.

## México compite fragmentado y Guadalajara se quedó sin escenario

El circuito mexicano está repartido en torneos institucionales con reglas heterogéneas. Hay líneas de 18–20 mm y otras de 50 mm, y robots que van de 10 × 10 cm a 25 × 20 cm. Aun así, desde ~2019 hay una convergencia clara hacia "Clásico/sin turbina" frente a "Profesional/con turbina", el mismo esquema que usa Rumania. El **Torneo Mexicano de Robótica** (TMR 2025 en la UAM Iztapalapa, 7–9 de mayo, con ~20–30 categorías) no parece tener categoría universitaria de seguidor de velocidad. Solo aparece "RoboLine Kids" para niños de 6 a 11 años en 2026 ([FMR TMR2025](https://femexrobotica.org/tmr2025/en/torneo-mexicano-de-robotica/); [RoboLine Kids](https://femexrobotica.org/tmr2026/index.php/categorias/categorias-fmr/roboline-kids/)). **MECAMEX** (Querétaro) es la vía mexicana más visible hacia Bucarest. Tiene "Seguidor de Línea sin Turbina (Clásico)" y "Seguidor de Línea Profesional (Con turbina)", equipos de hasta 3 integrantes más 1 asesor y cuotas de **$350–750 MXN por robot**. El seguidor de línea costó **$550 MXN en 2026**. La edición 2026 fue del 22 al 24 de octubre en UVM Querétaro, con tope de 152 robots. En 2025 hubo ~30 equipos de seguidores y >60 de minisumo, y CETYS obtuvo pase a Rumania al quedar 2.º ([MECAMEX 2026](https://www.mecamex.org/events/mecamex-2026); [con turbina](https://www.mecamex.org/events/seguidor-de-linea-profesional-con-turbina); [sin turbina](https://www.mecamex.org/events/seguidor-de-linea-sin-turbina-clasico); [CETYS](https://www.cetys.mx/noticias/competiran-en-rumania-sociedad-de-robotica-cetys-obtiene-pasea-robochallenge/)). **No se pudo leer el reglamento técnico de MECAMEX.** Su pista, ancho de línea y radios deben confirmarse antes de declarar compatibilidad.

Fuera de MECAMEX hay mucha actividad. **Robomatrix (IPN/UPIITA)** fija línea de 20 mm ± 5 % y trayectorias de 10 a 25 m sobre banner ([Robomatrix 2018](http://robomatrix.org/wp-content/uploads/2016/08/ReglamentoSeguidordeLinea.pdf)). El IPN publicó en 2019 reglamentos separados con y sin turbina ([TRyTA con](https://www.tryta.ipn.mx/2019seguidor%20clasico%20con%20turbina.pdf); [sin](https://www.tryta.ipn.mx/2019seguidor%20clasico%20sin%20turbina.pdf)), y UPIITA ganó cinco medallas en Robochallenge 2025 ([Gaceta Politécnica](https://www.ipn.mx/gacetapolitecnica/ver-detalle.html?g=360)). La **UPY (RoboKaan)** llevó a Rumania 2025 los seguidores "Tron" y "Tormenta". En su Semana de la Ingeniería 2025 ganaron "Velocifero" (con turbina) y "Nano Killer" (sin turbina), y en 2026 tiene acreditación a Rumania junto con el equipo femenil del Instituto México Toluca ([Gob. Yucatán](https://yucatan.gob.mx/saladeprensa/ver_nota.php?id=9249); [IMT](https://institutomexicotoluca.maristas.edu.mx/imt-presente-en-el-robochallenge-2026-en-rumania/); [Jhonny Oliver Quintal](https://www.jhonnyoliverquintal.com/2025/10/el-chato-representara-mexico-en-rumania.html)). El concurso estatal de Yucatán 2026 tuvo **27 inscripciones** en seguidor de línea ([Heraldo Yucatán](https://yucatan.heraldodemexico.com.mx/nacional/2026/10/28/robotica-en-yucatan-premian-a-jovenes-por-sus-proyectos-tecnologicos-en-concurso-estatal-6563.html)). Otros reglamentos nacionales:

- UTCH 2025: línea de 1.8 cm ±5 %, turbina solo en categoría universitaria.
- ICTI Michoacán: robot de 250 × 200 mm y ≤ 3 kg, línea mate de 15–18 mm.
- BUAP SIRO: línea blanca de ~2 cm sobre negro, con cruces y bifurcaciones.
- UV/IEEE Veracruz 2025 y 2026: un reglamento usa línea de 2 cm y otro de 5 cm.
- TecNM Tijuana, CENIDET Robot CITCA (3 vueltas, profesional/amateur), Anáhuac Mayab 2026 (Jr Kit con restricciones y Master libre, ambos con y sin turbina), ROBOTECPA 2026 (PRO/MEDIO/BÁSICO, este último solo con motores TT amarillos) y UNISON 2025 ("el seguidor más pequeño").

Fuentes: [UTCH](https://www.utch.edu.mx/wp-content/uploads/2025/09/Reglamento-Seguidor.pdf); [ICTI](https://icti.michoacan.gob.mx/wp-content/uploads/2025/09/B.-Carrera-de-Seguidores-De-Linea.pdf); [BUAP](https://siro.cs.buap.mx/GDD/docs/seguidor_de_lineas.pdf); [UV 2025](https://www.uv.mx/veracruz/uv-ca501/files/2025/04/Reglamento_Seguidor_de_Linea_2025.pdf); [UV 2026](https://www.uv.mx/veracruz/uv-ca501/files/2026/05/Reglamento_Seguidor_de_Linea_20226.pdf); [CENIDET](https://robotcitca.cenidet.tecnm.mx/docs/convocatoria.pdf); [Anáhuac Mayab 2026](https://merida.anahuac.mx/hubfs/ANAHUAC%20-%20Templates/Eventos/Concurso%20de%20rob%C3%B3tica/Concurso%20de%20rob%C3%B3tica_Reglamento_2026.pdf?hsLang=es-mx); [UNISON](https://ite.unison.mx/wp-content/uploads/2025/03/ReglamentoConcursoRobotSeguidorDeLineaMasPequeno.pdf).

También hay "Seguidor de Línea Velocista Master (Con Turbina y Loop)" en Space Invader Games III de Michoacán, un torneo en Oaxaca 2026 con categoría con turbina (el Club de Robótica Sucre de Bolivia quedó 3.º) y "Seguidor de Línea Cazador" en el Torneo Nacional de la UT Tijuana 2026 ([YouTube SIG III](https://www.youtube.com/watch?v=ax1yDKzoTss); [El Día Bolivia](https://www.eldia.com.bo/2026-10-18/tecnologia/-club-de-robotica-sucre-dejo-en-alto-el-nombre-de-bolivia-en-torneo-internacional-disputado-en-mexico.html); [UTT TNRYA 2026](https://uttijuana.edu.mx/wp-content/uploads/2026/02/Convocatoria-General-TNRYA-2026-1.pdf)). Un dato que conviene destacar ante los alumnos: el equipo mexicano **EXOTIC-TEAM-MX** publicó **EVA-RT**, un robotracer con ATmega328P, 12 sensores de línea y 2 laterales, y turbina. Ganó 1.º y 2.º en el All Chile Robot Contest 2025, lo que prueba que un MCU barato bien programado puede ganar en el extranjero ([EVA-RT](https://github.com/EXOTIC-TEAM-MX/EVA-RT)).

**Guadalajara perdió su escaparate.** Talent Land 2018 tuvo Line Follower en persecución y una variante "Loop", y el TecNM Phoenix Team ganó los tres primeros lugares. El reglamento de Talent Robotics 2020 lista un monto de $14,000 MXN asociado a "Line Follower Zero" (lectura ambigua). Talent Land 2024 aún incluía retos de Line Follower ([TecNM/DGEST](http://www.dgest.gob.mx/ciencia-y-tecnologia/arrasan-estudiantes-del-tecnm-en-talent-land); [TR2020](https://robotics.talent-network.org/wp-content/uploads/2020/01/TR2020-Reglamento-general.pdf); [Talent Land 2024](https://2024.talent-land.mx/land/talent-world-space/)). Pero **Talent Land 2026 se mudó a la Ciudad de México** ([Líder Empresarial](https://www.liderempresarial.com/talent-land-ya-no-sera-en-guadalajara-2026/)). CUCEI ya tiene la estructura para ocupar ese hueco. En septiembre de 2025 la Sección IEEE Guadalajara aprobó el **Capítulo Estudiantil de Robótica y Automatización (RAS) de la Rama CUCEI**, que el 21-nov-2025 organizó el **Torneo Mini-Sumo CUCEI 2025** en el auditorio Antonio Alatorre, con premios tecnológicos ([IEEE GDL RAS](https://www.ieeegdl.org/noticia/elementor-1697/); [Mini-Sumo 2025](https://www.ieeegdl.org/noticia/torneo-mini-sumo-cucei-2025-emocion-estrategia-y-adrenalina/)). CUCEI tiene además el equipo del rover "Maya" en el University Rover Challenge y una maestría en Robótica e IA ([Notisistema](https://www.notisistema.com/noticias/destacan-estudiantes-de-cucei-en-competencia-de-robotica-internacional/); [UdeG](https://www.udg.mx/sites/default/files/maestria_en_ciencias_en_robotica_e_inteligencia_artificial_cucei.pdf)). Dentro de la UdeG, la Prepa 14 ya tiene un reglamento de seguidor velocista, y la tienda tapatía Tostatronic vende un "Kit Seguidor de Línea Tapatío" que, según la tienda, se usa en clubes de CETI, CUCEI, ITESO y Tec ([Prepa 14](http://prepa14.sems.udg.mx/sites/default/files/adjuntos/reglamento_seguidor_de_linea_velocista.pdf); [Tostatronic](https://www.tostatronic.com/product/kit-seguidor-de-linea-tapatio-arduino/)). **No se encontró evidencia de que CUCEI haya organizado antes un concurso de seguidores.**

### Latinoamérica ofrece el modelo técnico y los pases internacionales

El reglamento de **RoboCore (Brasil)** fue el único de la región que se leyó completo y es el más preciso. Tiene clases Pro y Júnior (menores de 18 años fuera de educación superior), robot de 250 × 250 × 200 mm, succión permitida, llantas sin aditivos, línea blanca de 19 ± 1 mm sobre goma, ≤ 60 m, radio ≥ 100 mm, marcas de curvatura a la izquierda y de inicio/fin a la derecha, e inclinaciones ≤ 5°. Los robots Pro pueden inscribirse también en "Perseguidor de Linha" ([RoboCore 2024](https://robocore-eventos.s3.sa-east-1.amazonaws.com/public/Regras+-+Seguidor+de+Linha.pdf); [Copa Pinhão](https://copapinhao.com.br/regras/RegrasPerseguidor.pdf)). Ojo: un reglamento derivado del IFBA **prohíbe** la succión, así que la regla depende de qué versión se adopte ([IFBA](https://portal.ifba.edu.br/conquista/noticias-2/1deg-competicao-baiana-de-veiculos-autonomos-em-escala-e-2deg-mostra-e-competicao-de-robotica/Regrasseguidordelinha.pdf)). En **Ecuador**, Robot Games Zero Latitud tiene velocidad y obstáculos y otorga pases a Rumania. En 2026, en Guayaquil, NovaTech UNI (Perú) quedó 2.º a **0.022 s** del 1.º con un robot de 12 sensores y ESP32 ([Andina](https://andina.pe/agencia/noticia-estudiantes-de-uni-logran-segundo-puesto-competencia-robots-ecuador-1092347.aspx); [RGZL7](https://www.scribd.com/document/656976654/SEGUIDOR-DE-LINEA-VELOCIDAD-RGZL7)). En **Colombia**, Runibot 2023 combina contrarreloj y persecución. Robotic People separa PRO sin y con turbina, y en 2018 penalizaba con 30 cm al robot que perdía la pista en el primer metro ([Runibot](https://impactotic.co/noticias-tic/runibot-2023-el-torneo-de-robotica/); [UMNG 2018](https://mecatronica.umng.edu.co/seminario/docs/5-Seguidor-Velocista.pdf)). En **Perú**, el V Concurso Nacional de Robótica de la UNI tuvo 187 inscritos y velocista Amateur/Senior/Master en persecución con límite de 2 min ([Andina CNR](https://andina.pe/agencia/noticia-estudiantes-uni-logran-segundo-puesto-el-v-concurso-nacional-robotica-990536.aspx)). En **Chile**, la Liga Velocistas del Beauchef Robotics Challenge usa 25 × 25 × 20 cm y publica reglamento en LaTeX, guía de talleres y un robot de referencia (BRCito) ([BRC RuleBook](https://github.com/BeauchefRoboticsChallenge/RuleBook_velocistas); [BRCito](https://github.com/BeauchefRoboticsChallenge/BRCito)). En **Argentina**, la Liga Nacional de Robótica corre duelos de seguidor ([UTN San Francisco](https://sanfrancisco.utn.edu.ar/noticia/se-viene-el-encuentro-de-robotica-utn-2025)). En España, Cybertech Pro (UPM) publica bases anuales de velocistas ([Cybertech Pro 2025](https://www.reset.etsii.upm.es/wp-content/uploads/2025/03/Bases-Cybertech-Pro-2025-rev1.pdf)).

### Comprar piezas en México es posible, pero intermitente

El sensor **Pololu QTR-8RC** se consigue en México entre **$289 y $430 MXN** con IVA: Tienda de Electrónica $289, Orgontec $299, Sandorobotics $360, Hello World $382.71 y AG Electrónica $430. Varias tiendas lo marcan "sin existencias", y en Mercado Libre aparece a ~$228 sin garantía de originalidad ([Sandorobotics](https://sandorobotics.com.mx/producto/961/); [AG Electrónica](https://agelectronica.com/detalle?busca=QTR-8RC); [Tienda de Electrónica](https://tiendadeelectronica.mx/tienda/qtr-8rc-sensor-de-lineas-infrarrojo/); [Orgontec](https://www.orgontec.mx/product-page/barra-de-sensores-pololu-qtr-8a-8rc); [Mercado Libre](https://articulo.mercadolibre.com.mx/MLM-650843436-sensor-qtr-8rc-infrarojo-seguidor-de-linea-pololu-_JM)). Los micromotores Pololu HPCB suelen importarse de RobotShop o Pololu en USD, y hay genéricos 10:1 a ~US$6.95–7.50 ([RobotShop 10:1 HPCB](https://www.robotshop.com/es/products/micromotorreductor-metal-pololu-101-hpcb-6v-c-encoder-12-cpr-conector-lateral); [genérico](https://www.robotshop.com/es/products/e-s-motor-101-micro-metal-gearmotor-hp-6v-3200rpm)). Las turbinas de 30 mm de 7000 y 14000 KV se venden en e-robots.com.mx, pero no se pudo leer su precio ([e-robots 7000KV](https://e-robots.com.mx/producto/turbina-30mm-seguidor-de-linea-7000kv/)). Como la disponibilidad local es intermitente, conviene publicar la convocatoria con **≥ 3 meses de anticipación** para dar tiempo a importar.

## Dos a tres metros por segundo ganan regionales; los récords japoneses llevan asterisco

Hay pocos datos de rendimiento verificados, y algunos de los más citados no resisten un cálculo básico. Las referencias de velocidad media para velocistas de élite sin turbina rondan los **3–4 m/s**. Un video muestra 11.2 m en 3.572 s (**3.13 m/s de media**), "Thunderstorm" ganó en 2013 con 3.1 m/s de media y una guía de diseño hispana dice que las competencias mundiales "rondan los 4 m/s en el mejor de los casos" ([YouTube](https://www.youtube.com/watch?v=hXYSwcCTHSE); [Arduino Forum](https://forum.arduino.cc/t/44-8km-h-straight-line-following-robot/383167); [Rachingeniería](https://rachingenieria.com/2020/07/16/10_tips_diseno_velocistas/)). Los robots polacos documentados dan una escala realista. GreenNight, sin turbina y con 230 g, promedia **1.8 m/s**. Impact, con EDF y 105 g, promedia **2.3–2.5 m/s** (máx. ~3). El robot del SKN, con turbina y ~130 g, promedia **~2.5 m/s** ([Forbot GreenNight](https://forbot.pl/forum/topic/3471-greennight/); [Forbot Impact v2](https://forbot.pl/forum/topic/4897-impact-wersja-druga/); [par.pl](https://www.par.pl/Forum-mlodych/Studenckie-Kolo-Naukowe-Inzynierii-Mechatronicznej/line-follower-autonomiczny-robot-sledzacy-trase)). El reglamento de persecución de OSHWDem habla de velocistas a 3–4 m/s. Una tesis ecuatoriana reporta 2.23 m/s de punta en un circuito con radio de 10 cm ([ESPOL](https://www.dspace.espol.edu.ec/bitstream/123456789/31112/1/Dise%C3%B1o%20e%20Implementaci%C3%B3n%20de%20un%20Robot%20Velocista%20de%20Competencia%20sobre%20Plataforma%20FPGA.pdf)). En tiempos de vuelta, el mejor adulto de Robotex Cyprus registró 13.753 s y Turrabot hizo ~12 s en OSHWDem 2014 ([Robotex Cyprus](https://robotex.org.cy/el/results/show/profile/best-of-the-best/challenge/1/levelgroup/ALL); [OSHWDem](https://www.oshwdem.org/page/2/)). En la cima japonesa, APOLLON 2025 declara **6 m/s en recta, 20 m/s² de aceleración (≈ 2 g) y 2 m/s en giro**, con 180 g y succión ([ak-rcroom 2025](http://ak-rcroom.com/sakuhin/robotrace/robotrace_2025/robotrace_2025/)).

**Los tiempos ganadores de Robotrace deben tratarse con cautela.** Los registros oficiales de NTF dan para 2024 a APOLLON (Akihiro Fujisawa) con **0:04.489**, único robot por debajo de 5 s, con 61 inscritos y 47 que completaron. Para 2023 dan a Aegis2024 con **0:04.846**, y para 2013 a Cartis03 con 17.997 s ([NTF MM2024](https://www.ntf.or.jp/mouse/micromouse2024/AllJapan/recode.html); [NTF MM2023](https://www.ntf.or.jp/mouse/micromouse2023/AllJapan/recode.html); [micromouseonline 2013](https://micromouseonline.com/2013/11/27/japan-micromouse-contest-2013/)). Pero el curso puede medir hasta 60 m. En 4.489 s, un robot cuya velocidad máxima en recta es 6 m/s recorre como máximo **~27 m** aunque fuera todo en recta, y con una media realista de 3–4 m/s recorre unos 13–18 m. Si el curso de 2024 se acercara a los 40–60 m, la media sería de 9–13 m/s, lo cual es implausible. Caben tres explicaciones: (a) los cursos recientes son mucho más cortos que el máximo reglamentario, (b) la cifra es otra métrica (un tramo, una vuelta parcial o un formato de registro mal interpretado por el extracto), o (c) es un error de transcripción. Lo mismo vale para el **2.889 s** de APOLLON en el regional de Kansai ([mmk.rulez.jp](https://mmk.rulez.jp/?p=3029)). **No deben citarse como tiempos de vuelta comparables** hasta conocer la longitud real de cada curso. Lo que sí muestran es el patrón mapeo→optimización: 19.7 s en exploración frente a ~5 s en la mejor carrera, una mejora de ~4×. No existe un "récord mundial" oficial de velocistas.

## Un robot de 100–150 g con 16 sensores ya es competitivo

La ingeniería del velocista converge en una arquitectura bastante estable: barra de sensores analógicos al frente, MCU con ADC rápido, dos micromotores con encoder, batería LiPo 2S/3S y PCB que hace de chasis. Lo que cambia entre niveles es la calidad de cada pieza.

**Sensores.** El estándar de entrada es el **Pololu QTR-8A/8RC**: 8 sensores con paso de 9.525 mm, tarjeta de 2.95" × 0.5", 3.3–5 V, ~100 mA y distancia óptima de 3 mm (máx. 6 mm el 8A y 9.5 mm el 8RC). El 8A da salida analógica y el 8RC da un tiempo de descarga ([Pololu 0J12](https://www.pololu.com/docs/0J12/1)). Cuesta US$12.95 en Pololu ([#960](https://www.pololu.com/product/960)). El nivel medio usa **16 canales**. El QTR-MD-16A tiene paso de 8 mm, mide 125 × 16.5 mm y consume 30 mA por LED (250 mA máx.), con óptimo a 5 mm. El QTRX-MD-16A pesa 7.5 g, consume 3.5 mA por LED, tiene óptimo a 10 mm y trabaja a 940 nm. El JSumo XLine 16 tiene paso de 7 mm, funciona a 5 V y cuesta **US$19.50 (V1) / US$22.80 (V2)**, pero con una ESP32-S3 necesita cambio de nivel lógico ([Pololu #4256](https://www.pololu.com/product/4256/specs); [#4456](https://www.pololu.com/product/4456/specs); [RobotShop XLine](https://www.robotshop.com/products/jsumo-xline-16-sensor-array-board); [robotRacers2026](https://github.com/Robotica-UDD/robotRacers2026)). Los robots top hacen arreglos propios:

- Kwark: 12 × KTIR0711S.
- GreenNight: 15 KTIR0711S en arco + 2 adelantados.
- FujitoraBot: 16 × QRE1113.
- FujitoraBot2: 24 IR multiplexados 3 × 8:1.
- DragonBot2: 24 × ITR8307 con 3 × CD4051 + 4 laterales para marcas.

Fuentes: [Kwark](https://github.com/konrad1s/LineFollower-Kwark); [GreenNight](https://forbot.pl/forum/topic/3471-greennight/); [FujitoraBot](https://github.com/OPRobots/FujitoraBot); [DragonBot2](https://github.com/OPRobots/DragonBot2). La regla de diseño que se deduce es que el **paso entre sensores sea menor que el ancho de línea**, para que siempre haya dos sensores sobre ella y se pueda interpolar. Con 8 sensores a 9.5 mm el ancho útil es de ~67 mm, y con 16 a 8 mm, de ~120 mm, lo que ayuda a recuperar la línea en curvas cerradas. La lectura RC del QTR-8RC es lenta (timeout por defecto de 2500 µs en la librería de Pololu), así que para lazos de 1 kHz conviene usar analógico con ADC y DMA ([QTRSensors.h](https://github.com/pololu/qtr-sensors-arduino/blob/master/QTRSensors.h)). Contra la luz ambiente sirven las cubiertas, calibrar con la iluminación real y la altura correcta. No se encontraron velocistas top con IR modulado ([ResearchGate](https://www.researchgate.net/publication/328793372_Optical_Line_Recognition_Sensors_for_Line_Follower)).

**Microcontrolador.** Los principiantes usan Arduino Nano/ATmega328P o el Baby Orangutan B-328 con QTR-8A y dos micromotores 10:1 ([Pololu Forum](https://forum.pololu.com/t/line-follower-with-baby-orangutan-qtr-8a/1884)). Los robots polacos y españoles migran a **STM32**: F103 en Bolt (69 g) e Impact, F405 a 168 MHz en FujitoraBot y DragonBot2, y F722 en Kwark. El motivo son sus temporizadores con modo encoder por hardware, el ADC multicanal con DMA y el PWM avanzado. En Japón, APOLLON usa Renesas RX66T ([Forbot Bolt](https://forbot.pl/forum/index.php?app=forums&controller=topic&id=8828&module=forums); [ak-rcroom](http://ak-rcroom.com/sakuhin/robotrace/robotrace_2025/robotrace_2025/)). La **ESP32** aparece en equipos nuevos por su Bluetooth y Wi-Fi (NovaTech UNI, RobotRacers 2026, Semreh), pero su ADC tiene **DNL ±7 LSB e INL ±12 LSB** y rinde peor con Wi-Fi activo. Semreh lo resuelve con un ADC externo MCP3008 ([Espressif ADC FAQ](https://docs.espressif.com/projects/esp-faq/en/latest/software-framework/peripherals/adc.html); [Hackaday.io Semreh](https://hackaday.io/project/202208-semreh-advanced-line-follower-robot)). El **RP2040** tuvo el ADC más lineal en una comparación con ESP32 y ATmega, aunque con pocas entradas, así que requiere multiplexor. Es el corazón del Pololu 3pi+ 2040 ([Hackaday ADC-off](https://hackaday.com/2024/03/07/rp2040-esp32-and-an-atmega-have-an-adc-off); [Pololu #5000](https://www.pololu.com/product/5000)). Una lección práctica del equipo CASE: quemaron su primera STM32 cuando el voltaje de batería llegó al pin VB ([CASE](https://github.com/caselabbet/robotsm19-linefollower)).

**Motores.** El motor de batalla es el **Pololu Micro Metal Gearmotor HPCB 6V 10:1** (#3061): 3300 rpm sin carga, 1.5 A de stall, 0.17 kg·cm. Pololu recomienda no pasar en continuo del 25 % del stall. Las versiones de 12 V rinden igual a su voltaje nominal con la mitad de corriente. El 5:1 da ~6500 rpm y el 30:1 da 1100 rpm ([Pololu #3061](https://pololu.com/product/3061/specs); [#3060](https://www.pololu.com/product/3060/specs); [#3062](https://www.pololu.com/product/3062/specs); [categoría](https://www.pololu.com/category/60/micro-metal-gearmotors)). La velocidad sin carga se calcula con v = rpm·π·D/60:

| Motor | Rueda | Velocidad sin carga | Uso |
|---|---|---|---|
| 10:1, 3300 rpm | 32 mm | 5.5 m/s | — |
| 10:1, 3300 rpm | 25 mm | 4.3 m/s | — |
| 30:1, 1100 rpm | 32 mm | 1.8 m/s | Iniciación |
| 5:1, 6500 rpm | 25 mm | 8.5 m/s | exige agarre/succión |

Bajo carga se obtiene ~70–80 % de esas cifras. Sobrevoltar el 10:1 con 2S lo lleva a ~4100–4600 rpm a costa de vida útil (estimación). El Pololu 3pi+ Hyper, con 15:1, llega a ~4 m/s, aunque el propio Pololu advierte que es muy difícil de controlar ([Pololu #5000](https://www.pololu.com/product/5000)). Otras opciones:

- JSumo ProFast (N20 de alto rendimiento): 3600 rpm a 3S, o 12 V/5900 rpm con 1.2 A de stall ([XPULSE](https://www.jsumo.com/xpulse-advanced-line-follower-robot-assembled-16-sensored-with-start-stop-module-fan)).
- Coreless 7.4 V "tetra" con reducción 5:1 en DragonBot2.
- Brushless 1306 de 2700 KV con ESC BLHeli 4-en-1 de 14 A en FujitoraBot.
- Maxon ECX Speed en APOLLON (13M según el blog y 8M según NTF; las fuentes no coinciden).

Fuentes: [DragonBot2](https://github.com/OPRobots/DragonBot2); [FujitoraBot](https://github.com/OPRobots/FujitoraBot); [NTF TechRT21](https://www.ntf.or.jp/mouse/micromouse2025/Robot/hokushinetsu/TechRT21.html). Como encoders, los Pololu de 12 CPR en un 10:1 dan ~120 cuentas por vuelta de rueda (~480 en cuadratura completa). Los magnéticos AS5145B dan 4096 directas.

**Drivers.** El **TB6612FNG** es el estándar de entrada: 1 A continuo y 3 A de pico por canal en el carrier de Pololu, 2 A con canales en paralelo ([Pololu #713](https://pololu.com/product/713/specs)). El DRV8833 da 1.5 A continuo y 2 A de pico entre 2.7 y 10.8 V ([Robocraze](https://robocraze.com/blogs/post/drv8833-vs-l298n-vs-tb6612fng-motor-driver-comparison)). El **DRV8874** (4.5–37 V, 6 A de pico; ~2.1 A continuo en el carrier #4035) es el salto lógico, porque un 10:1 a 8.4 V puede pedir ~2 A en arranques y frenadas ([TI DRV8874](https://ti.com/product/DRV8874); [Pololu #4035](https://www.pololu.com/product/4035)). DragonBot2 usa MP6615 con sensado de corriente integrado. Medir corriente permite limitar el par para que el robot no patine.

**Energía.** **2S (7.4 V)** es el estándar con micromotores de 6 V. 3S (11.1–12.6 V) se usa con turbina, brushless o motores de 12 V, y los japoneses top llegan a **4S de 300 mAh**. Las capacidades típicas son de 300–450 mAh ([FujitoraBot 3S 380 mAh](https://github.com/OPRobots/FujitoraBot); [JSUMO_LF 3S 450 mAh](https://github.com/andreipopescufilimon/line-follower-robochallenge-2024); [ak-rcroom](http://ak-rcroom.com/sakuhin/robotrace/robotrace_2025/robotrace_2025/)). RobotRacers 2026 separa los rieles VBAT, 3V3_MAIN, 5V_SENSOR y **FAN_V**, este último con un buck dedicado para que la turbina no tire abajo el MCU. FujitoraBot2 detecta 2S o 3S de forma automática con un divisor ([robotRacers2026](https://github.com/Robotica-UDD/robotRacers2026); [FujitoraBot2](https://github.com/OPRobots/FujitoraBot2)).

**Ruedas.** La norma es la silicona blanda: JSumo de 33 mm, Sumozade Bond de 30 × 23 mm y Linebond de 25 mm, Pololu de 32 × 7 mm a presión en eje D de 3 mm ([RobotShop JSumo](https://uk.robotshop.com/products/jsumo-dark-silicone-wheel-set-33mm-diameter-pair); [Sumozade](https://sumozade.com/linebond-silicone-wheel-set-25-mm)). Los top usan otras soluciones: neumáticos de slot Scaleauto Procomp (FujitoraBot), espuma con piel de silicona sobre llanta de PLA de Ø ≈ 23 mm (DragonBot2) o Kyosho Mini-Z de 20 a 60 Shore, donde más blando agarra más ([HobbyEtc](https://store.hobbyetc.com/parts/view/172995)). La silicona colada en casa es una vía barata. Se usa silicona de ferretería con glicerina y pintura acrílica, o Mold Star 31T (Shore 30A), y no se debe usar vaselina como desmoldante ([Hackaday 2021](https://hackaday.com/2021/04/05/solid-tips-for-casting-colored-silicone-tires); [Instructables](https://instructables.com/Casting-Grippy-Silicone-Tyres)). Suckbot logró más tracción con pulseras de silicona que con ruedas inyectadas ([Pololu blog 491](https://www.pololu.com/blog/491/nathans-line-following-robot-suckbot)).

**Chasis y peso.** El PCB que hace de chasis domina los niveles medio y alto. Los pesos documentados son:

- Bolt: 69 g.
- Robotracer japonés: 77 g.
- HyperLine V3: ~100 g sin EDF.
- Impact: 105 g.
- SKN: ~130 g.
- APOLLON: 180 g.
- GreenNight: 230 g.

Fuentes: [hayabusa0213](https://hayabusa0213.hatenablog.com/entry/2023/12/12/235823); [HyperLine V3](https://github.com/andreipopescufilimon/HyperLine-Robotics-Line-Follower-V3). Pasarse de peso es un error frecuente. Spark concluyó que **250 g era demasiado** porque patinaba en curvas. Un robotracer japonés con ducted fan llegó a 330 g, se quedó sin par, y la placa bajo el ventilador bloqueaba el flujo ([Forbot Spark](https://forbot.pl/forum/topic/13627-spark-robot-typu-linefollower/); [つぬがぶろぐ](http://robotore.blogspot.com/)). La guía de Forbot "8 secretos del linefollower rápido" insiste en tres cosas: ruedas, masa baja y centro de gravedad cerca de las ruedas motrices ([Forbot](https://forbot.pl/blog/poznaj-8-sekretow-szybkiego-linefollowera-id5482)). No se encontraron estudios cuantitativos sobre el largo óptimo del brazo de sensores.

**Telemetría, IMU y arranque.** El nivel medio-alto usa Bluetooth serie (HC-05/JDY-31) o ESP32 para ajustar el PID. Kwark tiene una app Qt y actualiza el firmware por Bluetooth (OTA). Los robots que mapean llevan IMU (MPU-6500, LSM6DSR a 833 Hz) y registro en SRAM de 512 KB. OPRobots publica IRStart (ATtiny13) y TelemetryStudio, una app Electron+React que sincroniza la telemetría con video ([Kwark](https://github.com/konrad1s/LineFollower-Kwark); [OPRobots](https://github.com/oprobots)). El módulo de arranque **MicroStart** de JSumo cuesta **US$6.95** (US$8.41 en RobotShop) ([JSumo MicroStart](https://jsumo.com/microstart-sumo-minisumo-robot-start-module)).

### Construcciones de referencia

| Robot (país) | MCU | Sensores | Tracción | Driver | Succión | Batería | Peso | Desempeño | Fuente |
|---|---|---|---|---|---|---|---|---|---|
| Pololu 3pi+ 2040 Hyper (comercial) | RP2040 | integrados | 15:1 HPCB + encoders | integrado | no | 4 × AAA | 100 g sin pilas | ~4 m/s; US$193.95 kit / US$208.95 armado | [Pololu #5003](https://www.pololu.com/product/5003) |
| Kwark (Polonia) | STM32F722 | 12 × KTIR0711S | 2 × 10:1 HPCB, AS5040 | 2 × TB6612 | no | 2S | — | — | [GitHub](https://github.com/konrad1s/LineFollower-Kwark) |
| Bolt (Polonia) | STM32F103C8 | KTIR0711 | — | TB6612 | no | — | 69 g | — | [Forbot](https://forbot.pl/forum/index.php?app=forums&controller=topic&id=8828&module=forums) |
| GreenNight (Polonia) | — | 15 + 2 KTIR | — | — | no | — | 230 g sin batería | 1.8 m/s media | [Forbot](https://forbot.pl/forum/topic/3471-greennight/) |
| Impact (Polonia) | STM32F103RB | 14 × KTIR | — | TB6612 | EDF en túnel | — | 105 g | 2.3–2.5 m/s media | [elektroda](https://www.elektroda.com/rtvforum/topic2325660.html) |
| HyperLine V3 (Rumania) | JSumo XMotion | 16 propios | ProFast | — | **no** | — | ~100 g | ganó la final mundial de InfoMatrix por > 2 s | [GitHub](https://github.com/andreipopescufilimon/HyperLine-Robotics-Line-Follower-V3) |
| JSUMO_LF (Robochallenge 2024) | XMotion | QTR16A + mux | JSumo | — | EDF QX 30 mm + BLHeli 30 A | 3S 450 mAh | — | 6.º de 41 en Enhanced | [GitHub](https://github.com/andreipopescufilimon/line-follower-robochallenge-2024) |
| FujitoraBot (España) | STM32F405 | 16 × QRE1113 | 2 × brushless 1306 | ESC 4-en-1 14 A | centrífugo 1104 4000 KV | 3S 380 mAh | — | "el más rápido de España" (autodeclarado) | [GitHub](https://github.com/OPRobots/FujitoraBot) |
| DragonBot2 (España) | STM32F405 | 24 × ITR8307 + 4 marcas | 4 × coreless, 5:1, AS5145B | 2 × MP6615 | 2 coreless con doble centrífugo | 3S | — | presets de 2–4 m/s | [GitHub](https://github.com/OPRobots/DragonBot2) |
| EVA-RT (México) | ATmega328P | 12 + 2 laterales | — | — | ventilador | — | — | 1.º y 2.º en el All Chile 2025 | [GitHub](https://github.com/EXOTIC-TEAM-MX/EVA-RT) |
| APOLLON 2025 (Japón) | Renesas RX66T | — | Maxon ECX Speed | ROHM BD63003 | Maxon ECX Speed 8M | 4S 300 mAh | 180 g | 6 m/s en recta, 20 m/s² | [ak-rcroom](http://ak-rcroom.com/sakuhin/robotrace/robotrace_2025/robotrace_2025/) |
| RobotRacers 2026 (Chile, en desarrollo) | ESP32-S3 | XLine 16 V2 | ProFast 12 V 5900 rpm | 2 × DRV8874 | coreless 1020 + centrífugo de 32 mm | 3S | — | sin mediciones | [GitHub](https://github.com/Robotica-UDD/robotRacers2026) |
| JSumo XPULSE (comercial) | — | XLine 16 | ProFast 3600 rpm | — | ventilador incluido | 3S | — | US$290 armado | [JSumo](https://www.jsumo.com/xpulse-advanced-line-follower-robot-assembled-16-sensored-with-start-stop-module-fan) |
| Suckbot (EE. UU., 2015) | — | 6 × QTR-1RC | — | — | EDF de 30 mm | — | ~300 g | 0.93 m/s media | [Pololu blog](https://www.pololu.com/blog/491/nathans-line-following-robot-suckbot) |

## La turbina multiplica el agarre, pero no debe ser la primera compra

Este es el punto que más preocupa a los alumnos, y la evidencia permite responderlo con precisión. La física es simple. La velocidad máxima en una curva de radio r es v = √(μ·g·r·(1 + F/(m·g))), donde F es la fuerza de succión. Un robot de 150 g con 300 g de succión triplica su fuerza normal. Eso le da **~1.73× más velocidad en la misma curva** y hasta ~3× más aceleración y frenado, si el límite es la tracción. Con μ ≈ 1 (supuesto idealizado), un robot sin succión llega a ~1.0 m/s en una curva de **10 cm** y a ~2.0 m/s en una de **40 cm**. Con esa succión pasaría a ~1.7 y ~3.4 m/s. Así se explica que APOLLON alcance 20 m/s². La consecuencia para el organizador es directa: **el radio mínimo que fije el reglamento decide cuánto importa la turbina**. Con radios OSHWDem de 40 cm, un buen robot sin turbina ya cruza las curvas a ~2 m/s. Con los 7.5 cm de Robochallenge Turbo, la succión se vuelve casi indispensable. Este cálculo es inferencia propia; no hay una comparación controlada (mismo robot, misma pista) publicada.

La evidencia empírica apunta en la misma dirección. Los datos polacos sugieren **+30–40 % de velocidad media** con EDF (1.8 → 2.3–2.5 m/s), aunque comparan robots distintos. HyperLine V3, de ~100 g y **sin turbina**, dice correr como un robot de 300 g con EDF, y ganó la final de InfoMatrix ([HyperLine V3](https://github.com/andreipopescufilimon/HyperLine-Robotics-Line-Follower-V3)). El autor del worklog Lilith advierte que **la turbina sola no garantiza ganar** y recomienda condensadores grandes por el consumo ([Forbot Lilith](https://forbot.pl/forum/topic/4351-linefollower-lilith-worklog/)). El autor de Suckbot pensaba que a ~0.93 m/s el ventilador no hacía falta ([Pololu blog 491](https://www.pololu.com/blog/491/nathans-line-following-robot-suckbot)). Una tesis de la Universidad de Ibagué recurrió a la succión porque el robot se volvía inestable a alta velocidad, y operaba la turbina al ~70 % con ~50 g de empuje ([Unibagué](https://repositorio.unibague.edu.co/server/api/core/bitstreams/b36551a3-e1f1-48cc-959b-4e813f6019e4/content)).

Hay dos familias de turbina, y la diferencia importa para el bolsillo. La **EDF axial** de 27–30 mm es la "turbina" típica latinoamericana. Un QX-Motor de 30 mm con QF1611 de 14000 KV da **215 g de empuje a 7.4 V, pero consume 19.3 A (142.8 W)** ([racer.lt](https://racer.lt/lt/catalog/item/qx-motor-30mm-6-blades-edf-unit-with-qf1611-14000kv-brushless-motor-7183.html)). Con ese consumo, a pleno vacía una 2S de 450 mAh en ~1.4 min. La EDF de Murcia et al. daba 0.7 N de downforce consumiendo 5.2 A ([HaroldMurcia](https://github.com/HaroldMurcia/Line_Follower)). En Latinoamérica la venden JA-Bots (Colombia) y e-robots (México) ([JA-Bots](https://ja-bots.com/producto/turbina-edf-30-esc-20a/); [e-robots 14000KV](https://e-robots.com.mx/producto/turbina-30mm-seguidor-de-linea-14000kv/)). El **ventilador centrífugo bajo el chasis con faldón** es lo que prefieren los equipos top, porque genera presión diferencial con mucha menos corriente. El repositorio Centrifugal-Suction-Fan de OPRobots da la receta:

- Motor: brushless 1404 de 3500–4500 KV (≈ 28–36 mil rpm a 2S). Prefieren uno brushless lento con palas inclinadas antes que un coreless a ~52 mil rpm.
- Impulsor: Ø ≈ 38 mm, 6–8 palas a ~45° con ligera curvatura.
- Agujero en el chasis: ≈ 28 mm, es decir, 60–70 % del diámetro del impulsor.
- Faldón: cinta Scotch Magic doblada, con todos los agujeros tapados. Según el autor, "la falda es sin lugar a dudas un 80 % de la eficiencia del sistema".

([OPRobots Centrifugal-Suction-Fan](https://github.com/OPRobots/Centrifugal-Suction-Fan)). La opción más barata es el coreless 8520 de dron (3.7–7.4 V, 35–50 mil rpm, ~5 g, hasta 1.75 A) o el 1020 que eligió RobotRacers 2026, con un impulsor impreso de ~32 mm y un MOSFET de lado bajo con diodo ([Probots 8520](https://probots.co.in/coreless-motor-for-micro-quadcopters-8520.html); [robotRacers2026](https://github.com/Robotica-UDD/robotRacers2026); [Thingiverse impulsor](https://www.thingiverse.com/thing:6483197)). Las cifras de 600–650 g de downforce de vendedores como TechGeeks o Photon Turbo V3 (este último cita 4.85 m/s) son marketing sin prueba independiente ([TechGeeks](https://techgeeks.store/blogs/building-a-suction-line-follower); [APEX](https://00gus.github.io/APEX-ROBOTICS/)). Para medir de verdad basta una báscula de cocina. Un autor japonés construyó un medidor de carga porque con motor de escobillas su ventilador "aspira pero no agarra" ([ak-rcroom 2023](http://www.ak-rcroom.com/sakuhin/robotrace/robotrace_2023/)).

La recomendación que se deriva es **diseñar el robot de nivel medio "listo para turbina" desde el principio**: un recorte en el PCB de 28–34 mm, un riel FAN_V y la huella para un MOSFET. Así la turbina pasa a ser un módulo de bajo costo y no un robot nuevo. Además, hay que pedir protección o rejilla para impulsores que giran a 30–50 mil rpm, algo que RobotRacers 2026 tiene listado como pendiente.

## Todo el software competitivo corre el mismo lazo de 1 kHz

Casi todos los robots abiertos usan la misma tubería, desde la librería QTR de Pololu hasta los campeones españoles. Primero se calibran el mínimo y el máximo de cada sensor y se normaliza a 0–1000. Después se aplica un umbral de ruido y se calcula un **promedio ponderado (centroide)**, con memoria del último lado si la línea se pierde. En la librería de Pololu, un sensor cuenta como "en línea" con más de 200, solo los valores de más de 50 entran al promedio, y la posición es Σ(v·i·1000)/Σv ([QTRSensors.cpp](https://github.com/pololu/qtr-sensors-arduino/blob/master/QTRSensors.cpp)). Los robots mejores añaden una **ventana alrededor de la última posición**. FujitoraBot promedia solo 4 sensores centrados en la posición previa, lo que ignora las marcas laterales y los cruces. Marca intersección si hay más de 3 sensores activos, descarta sensores con un rango menor de 1000 cuentas, guarda la calibración en EEPROM y hace un paro de emergencia si pasa demasiado tiempo fuera de pista. DragonBot2 detecta de forma automática si la línea es blanca o negra, algo que permite usar el mismo robot en RoboCore y en OSHWDem ([FujitoraBot](https://github.com/OPRobots/FujitoraBot); [DragonBot2](https://github.com/OPRobots/DragonBot2)). La interpolación cuadrática con 3 puntos es más precisa: un artículo reporta 33.2449 mm estimados contra 33.25 mm reales. Sin embargo, no se halló en firmware de competencia ([EMO](https://www.emo.org.tr/ekler/715e50cd216c231_ek.pdf)). El **1 kHz es la norma** documentada (TIM5 en FujitoraBot y SysTick de 8 kHz con 8 ranuras en DragonBot2). El autor de Kwark, que procesa a 200 Hz, reconoce que subir la frecuencia mejoraría el control ([Kwark](https://github.com/konrad1s/LineFollower-Kwark)).

**Control.** Los robots sencillos usan PD sobre la posición de la línea, sumado y restado a un PWM base, sin término integral. FujitoraBot usa KP = 0.045 y KD = 2.85 en unidades de ±1000. Su lazo de velocidad, con encoders, ramplea el setpoint con un límite de aceleración de 8 m/s² y de frenado de 10 m/s² ([FujitoraBot](https://github.com/OPRobots/FujitoraBot)). Los top usan una **cascada**. En DragonBot2, el voltaje lineal sale de un PID sobre el error de velocidad, y el voltaje angular sale de un PID sobre el error de ω del giroscopio más un PID sobre la posición de la línea. Luego V_izq = lineal + angular y V_der = lineal − angular. El robot divide entre el voltaje de batería medido para compensar la descarga y **escala las ganancias ∝ 1/v** en presets de 2000–4000 mm/s. Además incluye herramientas Python de ajuste ([DragonBot2 tools](https://github.com/OPRobots/DragonBot2/tree/main/source_code/tools)). El control basado en modelo existe en abierto: LQR y Kalman diseñados en MATLAB y generados con MATLAB Coder en el robotracer de shimotoriharuki (BSD-3), y Pure Pursuit sobre odometría encoder+IMU en TrackBalance (MIT) ([shimotoriharuki](https://github.com/shimotoriharuki/2024_robotracer); [TrackBalance](https://github.com/Lin-Decai/TrackBalance)). No se encontró MPC corriendo en el MCU de un velocista real. La práctica japonesa usa perfiles trapezoidales, de jerk mínimo o sinusoidales con feedforward proporcional a la aceleración ([cpu4edu](https://cpu4edu.net/articles/26004.shtml); [学ロボの制御](https://www.slideshare.net/slideshow/ss-126596414/126596414)). La receta manual de ajuste es: subir KP hasta que siga la línea, subir KD hasta que deje de temblar, subir la velocidad base y repetir ([RobotShop](https://community.robotshop.com/blog/show/pid-tutorials-for-line-following)). Rara vez se filtra la derivada de forma explícita. Un pasabajos en D es una mejora sensata para el curso.

**Mapeo y perfil de velocidad.** El método estándar estilo Robotrace guarda un segmento en cada marca lateral o cada distancia fija durante la primera vuelta. Cada segmento lleva su distancia de encoder y su radio, R = (sep/2)·(dL+dR)/(dL−dR). FujitoraBot trata |R| > 100 cm como recta y fija la velocidad de curva en 3.6·√(a·|R|), con a_turn = 0.8038 y recta a 4.0 m/s. Pasa al siguiente segmento al cubrir el 80 % de sus ticks y ajusta la turbina por tramo (35 % al mapear, 40 % en recta, 75 % en curva) ([FujitoraBot robotracer.c](https://github.com/OPRobots/FujitoraBot)). Semreh V2 guarda el mapa en SPIFFS y lo imprime por Bluetooth ([Semreh V2](https://github.com/Tamandutech/LineFollower_SemrehV2_Code)). DragonBot2 lleva una odometría EKF de 6 estados [x, y, θ, v, ω, sesgo del giroscopio] y registra cada 10 mm. Sus rutinas de calibración miden el offset del giroscopio, la separación de ruedas girando 2π y la escala de rueda. Para el curso se propone este algoritmo, de elaboración propia a partir de lo anterior:

1. Construir la lista de segmentos {L_i, R_i}.
2. Calcular v_max,i = min(v_recta, √(a_lat·R_i)).
3. Hacer una pasada hacia atrás con v_i ≤ √(v_{i+1}² + 2·a_fren·L_i) y una hacia adelante con v_{i+1} ≤ √(v_i² + 2·a_acel·L_i).
4. En carrera, buscar el setpoint por distancia recorrida y resincronizar en cada marca.

No se encontró código abierto que haga las dos pasadas a bordo; FujitoraBot confía en las rampas.

**Control de turbina.** La turbina se controla en lazo abierto por PWM (MOSFET para coreless, ESC BLHeli para brushless), con rampa al arrancar. FujitoraBot usa media potencia hasta pasar de 0.5 m/s. DragonBot2 calcula la rampa para llegar al objetivo en un tiempo dado y apaga la turbina por saturación o al terminar la carrera. La turbina se modula por tramo, y cada nivel de succión exige reajustar a_lat y las ganancias PD, por lo que conviene guardar el duty de la turbina junto con los presets de velocidad.

**Telemetría y simuladores.** Las herramientas de ajuste más comunes son:

- PIDfromBT: app Android GPL-2.0 de 2018 con "agitar para paro de emergencia".
- GRUZIK2.0: apps de MIT App Inventor.
- Kwark: protocolo con CRC y bootloader Bluetooth.
- pid-tuning-gui (MIT).
- Kageyana/robotracelogviewer (MATLAB).

Fuentes: [PIDfromBT](https://github.com/robotaleh/PIDfromBT); [GRUZIK2.0](https://github.com/NYDEREK/LineFollower_GRUZIK2.0-light); [pid-tuning-gui](https://github.com/VedantParanjape/pid-tuning-gui); [robotracelogviewer](https://github.com/Kageyana/robotracelogviewer). Los simuladores disponibles son:

- team-raiju (Python/pygame, con mapeo y Pure Pursuit, **sin licencia**).
- Koyoman/robotrace_Sim (PySide6, MIT, 2026).
- yanvgf/line-follower-simulator.
- line-follower-rs (Rust, MIT).
- bots2d (C++/Box2D, MIT): el control se escribe en C portable al MCU.
- gym-line-follower (PyBullet, MIT).
- RadonUlzer (Webots, MIT) más un generador de pistas.
- robotracer Gazebo (GPL-3.0).
- ros2-line-follower (MIT).
- En el navegador, "PID racerbot" de SFU y "Line sim 3d".

Fuentes: [team-raiju](https://github.com/team-raiju/line-follower-simulator); [robotrace_Sim](https://github.com/Koyoman/robotrace_Sim); [yanvgf](https://github.com/yanvgf/line-follower-simulator); [line-follower-rs](https://github.com/vini-fda/line-follower-rs); [bots2d](https://github.com/artfulbytes/bots2d); [gym-line-follower](https://github.com/nplan/gym-line-follower); [RadonUlzer](https://github.com/BlueAndi/RadonUlzer); [track generator](https://github.com/BlueAndi/pyLineFollowerTrackGenerator); [Gazebo](https://github.com/shimotoriharuki/robotracer_simulation_with_gazebo); [ros2-line-follower](https://github.com/gabrielnhn/ros2-line-follower); [SFU](https://www.sfu.ca/~bma103/resources/PID-racerbot/index.html); [line-sim-3d](https://omareq.github.io/line-sim-3d). **No hay un proyecto maduro que compile el mismo código de control para el PC y el robot en un velocista.** AccelRanger lo intenta, pero tiene 0 estrellas y no tiene licencia. Ese hueco lo puede llenar CUCEI.

**Arquitectura de firmware.** Los robots maduros comparten una estructura:

- Una ISR de temporizador a 1 kHz que hace sensores → posición → PID → motores.
- Un bucle principal con máquina de estados: arranque → carga de EEPROM → menú → calibración → espera → carrera → paro.
- Parámetros en EEPROM emulada en flash, a veces con CRC.
- Protecciones por línea perdida, saturación y paro temporizado de la turbina.

FujitoraBot (2,988 líneas de C, libopencm3 y PlatformIO) se divide en buttons, config, control, eeprom, encoders, menu, motors, robotracer, sensors y usart. Kwark usa eventos y una cola de señales con NVM verificada por CRC. El micromouse ukmars/mazerunner-core (MIT) es una buena plantilla de configuración por robot y de CLI serie ([mazerunner-core](https://github.com/ukmars/mazerunner-core)). Existe incluso una opción en Rust: RustyBugA (MIT), de A Industriosa en Vigo, la ciudad sede de OSHWDem ([RustyBugA](https://github.com/aindustriosa/RustyBugA)).

## La licencia decide qué código pueden heredar los alumnos

Ningún repositorio es una base universitaria perfecta, y varios de los más vistosos **no se pueden bifurcar legalmente**. Sin licencia, todos los derechos quedan reservados. El código GPL obliga a que el derivado también sea GPL, y DragonBot2 usa PolyForm Noncommercial, que no es una licencia OSI. Datos de la API de GitHub del 2026-12-07 ([GitHub topic robotracer](https://github.com/topics/robotracer)):

| Repositorio | Plataforma | Licencia | ★ | Último push | ¿Se puede copiar código al repo MIT de CUCEI? | Para qué sirve |
|---|---|---|---|---|---|---|
| [pololu/qtr-sensors-arduino](https://github.com/pololu/qtr-sensors-arduino) | Arduino C++ | estilo MIT | 150 | 2020-03 | **Sí** (con atribución) | calibración y centroide de referencia |
| [pololu/pololu-3pi-2040-robot](https://github.com/pololu/pololu-3pi-2040-robot) | RP2040 C/MicroPython | MIT | 22 | 2026-02 | **Sí** | mejor base para principiantes (PD, giroscopio, encoders) |
| [pololu/zumo-2040-robot](https://github.com/pololu/zumo-2040-robot), [3pi+ 32U4](https://github.com/pololu/pololu-3pi-plus-32u4-arduino-library) | RP2040 / ATmega32U4 | MIT | 6 / 18 | 2026 / 2022 | **Sí** | ejemplos |
| [konrad1s/LineFollower-Kwark](https://github.com/konrad1s/LineFollower-Kwark) | STM32F722 C | MIT | 15 | 2024-11 | **Sí** | la arquitectura más limpia: NVM+CRC, protocolo, app Qt, bootloader |
| [NYDEREK/LineFollower_GRUZIK2.0-light](https://github.com/NYDEREK/LineFollower_GRUZIK2.0-light) | STM32F103 HAL | MIT | 105 | 2024-11 | **Sí** | PD, KiCad, apps App Inventor; deriva de [sametoguten](https://github.com/sametoguten/STM32-Line-Follower-with-PID) (MIT) |
| [trteodor/LineFollower_Light](https://github.com/trteodor/LineFollower_Light) | STM32 | MIT | 22 | 2025-07 | **Sí** | clase polaca LF Light |
| [shimotoriharuki/2024_robotracer](https://github.com/shimotoriharuki/2024_robotracer) | STM32F4 C++/MATLAB | BSD-3 | 12 | 2025-08 | **Sí** (BSD-3) | LQR y Kalman con MATLAB Coder |
| [Lin-Decai/TrackBalance](https://github.com/Lin-Decai/TrackBalance) | STM32F103 | MIT | 10 | 2026-12 | **Sí** | Pure Pursuit sobre mapa, panel web-Bluetooth |
| [aindustriosa/RustyBugA](https://github.com/aindustriosa/RustyBugA) | STM32F1 Rust | MIT | 6 | 2025-08 | **Sí** | opción en Rust |
| [ukmars/mazerunner-core](https://github.com/ukmars/mazerunner-core) | Arduino/PlatformIO | MIT | 44 | 2026-05 | **Sí** | plantilla de configuración y CLI |
| [enkhbold470/enkhtrace](https://github.com/enkhbold470/enkhtrace), [leonas-kratos/LineFollower-Robot](https://github.com/leonas-kratos/LineFollower-Robot) | STM32 + KiCad | MIT | — | — | **Sí** | PCB de ejemplo |
| [OPRobots/FujitoraBot](https://github.com/OPRobots/FujitoraBot) | STM32F405 libopencm3 | GPL-3.0 | 74 | 2024-08 | **No** sin hacer GPL el repo; sí para estudiar | mapeo, succión, menú y EEPROM completos |
| [OPRobots/KizaruBot](https://github.com/OPRobots/KizaruBot), [PX-01](https://github.com/OPRobots/PX-01), [DragonBot](https://github.com/OPRobots/DragonBot) | — | GPL-3.0 / GPL-2.0 | 5–8 | 2023–24 | **No** (copyleft) | KizaruBot es un "primer robot fácil de replicar" |
| [EXOTIC-TEAM-MX/EVA-RT](https://github.com/EXOTIC-TEAM-MX/EVA-RT) | ATmega328P | AGPL-3.0 | 102 | 2025-05 | **No** (copyleft fuerte) | referente mexicano de robotracer con turbina |
| [Bulebots/bulebule](https://github.com/Bulebots/bulebule) | STM32F1 | GPL-3.0 | 92 | 2021-12 | **No** | control de movimiento y documentación en [Read the Docs](https://bulebule.readthedocs.io/) |
| [OPRobots/DragonBot2](https://github.com/OPRobots/DragonBot2) | STM32F405 | PolyForm Noncommercial 1.0 | 6 | 2026-11 | **No** (no OSI; no se puede relicenciar) | EKF, planificador, registro; en desarrollo |
| [Tamandutech/LineFollower_SemrehV2_Code](https://github.com/Tamandutech/LineFollower_SemrehV2_Code) | ESP32 FreeRTOS | **ninguna** | 22 | 2025-02 | **No** (pedir permiso) | mapeo en SPIFFS + BT |
| [andreipopescufilimon/HyperLine-Robotics-Line-Follower-V3](https://github.com/andreipopescufilimon/HyperLine-Robotics-Line-Follower-V3) | XMotion | **ninguna** | 46 | 2025-05 | **No** | diseño sin turbina campeón |
| [HaroldMurcia/Line_Follower](https://github.com/HaroldMurcia/Line_Follower), [team-raiju simulator](https://github.com/team-raiju/line-follower-simulator), [kyamashita5/robotrace-shortcut-path](https://github.com/kyamashita5/robotrace-shortcut-path), [AccelRanger](https://github.com/AccelRanger/line-follower-simulator), [careyi3/line_follower](https://github.com/careyi3/line_follower) | varios | **ninguna** | — | — | **No** | ideas y lectura |
| [BeauchefRoboticsChallenge/BRCito](https://github.com/BeauchefRoboticsChallenge/BRCito) | Arduino Nano | "other" | 8 | 2023-05 | revisar la licencia | robot educativo de referencia para una liga |
| [thar/velocistaEdu](https://github.com/thar/velocistaEdu), [4m1g0/siguelineas](https://github.com/4m1g0/siguelineas), [PIDfromBT](https://github.com/robotaleh/PIDfromBT) | Arduino / Android | GPL-2.0 | — | — | **No** (copyleft) | kit educativo de velocista; siguelíneas de OSHWDem 2013 |

Los reglamentos también tienen licencia. Open RoboSports es **CC BY-SA**, así que un reglamento CUCEI derivado de él debe publicarse también como CC BY-SA. Los reglamentos de OSHWDem son **CC BY 4.0** y solo exigen atribución ([Open RoboSports](https://github.com/open-robosports/normativa-velocistas); [brico-labs/Regulamentos](https://github.com/brico-labs/Regulamentos)). Otros repositorios en español que vale la pena leer son XLR8-Code, Velocista-Marrajo y Maquiavelo (UC3M). Entre los de bitácora o PCB sin verificar están "MictlanTeam – Ehecatl", de nombre aparentemente mexicano ([MictlanTeam](https://github.com/parkourlrc/pcb-MictlanTeam--Ehecatl-145661311e)), y el Patreon "Sandevistan V1", que es una fuente promocional ([Patreon](https://www.patreon.com/posts/sandevistan-v1-148416522)).

## Videos, bitácoras y foros para enganchar y enseñar

Para una charla de reclutamiento conviene combinar tres tipos de video:

- **La meta mundial:** las transmisiones de Robotrace japonés. Está la de 2023 ([YouTube](https://www.youtube.com/watch?v=2jyPIHV24DY)) y el directo de 2025 enlazado desde NTF ([YouTube live](https://www.youtube.com/live/pUNHXwaAkx8); [NTF 2025](https://www.ntf.or.jp/mouse/micromouse2025/); [All Japan 2025](https://www.youtube.com/watch?v=0xZYN4PxBbg)). Entre los clásicos, el video del atajo tras el mapeo de Cartis03 ilustra muy bien la estrategia ([YouTube](https://www.youtube.com/watch?v=SjhFngmN8RU); [CartisX04 2014](https://www.youtube.com/watch?v=60VOCc0wTmQ); [Umemoto](https://www.youtube.com/watch?v=HDaVXKglwDg); [Villagestone](https://www.youtube.com/watch?v=qRkBa-cUeOM)).
- **La meta regional:** "Velocista Master (Con Turbina)" en Quito ([YouTube](https://www.youtube.com/watch?v=th7XlgtqO6M)), "Velocista Pro Con Turbina – Robotic People Fest 2020" ([YouTube](https://www.youtube.com/watch?v=q3S72brEO2E)), el CNR UNI de Perú en categorías Senior y Master ([Senior](https://www.youtube.com/watch?v=PPEmt0CL5nI); [Master](https://www.youtube.com/watch?v=YgLUwztM6Go)), RGZL 8 ([YouTube](https://www.youtube.com/watch?v=rQ-MYNgZrcY)) y Space Invader Games III ([YouTube](https://www.youtube.com/watch?v=ax1yDKzoTss)).
- **Historias accesibles:** Jet de RobotRoom, de 2004, a 104 cm/s ([RobotRoom](https://robotroom.com/Jet.html)), Suckbot, y la competencia LVBots de Pololu ([Pololu blog 493](https://pololu.com/blog/493)).

Otros videos útiles son el de 11.2 m a 3.13 m/s con Teensy ([YouTube](https://www.youtube.com/watch?v=hXYSwcCTHSE)), RobotChallenge 2013 ([YouTube](https://www.youtube.com/watch?v=ll58FqzlDIU)), TechnoXian ([YouTube](https://www.youtube.com/watch?v=DApiKk_ofpE)) y las demos de Kwark, EVA-RT, HyperLine V3 y el robot con turbina de Murcia ([Kwark](https://www.youtube.com/watch?v=Kh0NfI-lTgY); [EVA-RT](https://youtu.be/mkbgixV5h3M); [HyperLine](https://www.youtube.com/watch?v=Agkfs_FI15A); [Murcia](https://www.youtube.com/watch?v=WEFnlVYAbBk)). Para enseñar, la serie en español mejor estructurada es **#MiPrimerVelocista** (WitTech-UPAO, Perú), con T01 "¿Qué es un Velocista?", T03 "Motores y PWM" y T04 "Diagrama y conexiones" ([T01](https://www.youtube.com/watch?v=Y_RnVyGpXwM); [T03](https://www.youtube.com/watch?v=3zhZESEX7x8); [T04](https://www.youtube.com/watch?v=Rvb62hkztro)). Para quien prefiera inglés y Simulink está el curso de MathWorks para competencias estudiantiles ([MathWorks](https://de.mathworks.com/videos/student-competition-mobile-robotics-training-part-3-designing-line-following-algorithms-1498677757283.html)). Ningún video ni canal se reprodujo para confirmar vistas o fechas, y no se hallaron videos indexados de las finales de velocistas de OSHWDem ni de torneos mexicanos como el TMR o Robomatrix.

Las mejores bitácoras de velocistas con turbina están en **Forbot.pl** (Polonia; se leen con traductor):

- MacLiner 2.0: Pololu HP 10:1, ESC de 6 A, 7.4 V.
- Bortak: EDF27, ESC de 10 A, TB6612.
- GreenNight, Turbinowiec, Venom Turbo y Spark.
- Un hilo sobre la posición de la toma de aire, ligeramente delante del eje y con faldón.

Fuentes: [MacLiner](https://forbot.pl/forum/topic/5560-macliner-20/); [Bortak](https://forbot.pl/forum/index.php?app=forums&controller=topic&id=5484&module=forums); [Turbinowiec](https://forbot.pl/forum/topic/4792-turbinowiec/); [hilo de tracción](https://forbot.pl/forum/topic/11882-linefollower-konstrukcja-naped/). Le siguen los PDF del club KoNaR de la Politécnica de Wrocław ([Raptor](https://konarch.konar.pwr.edu.pl/download/linefollower/lf_raptor.pdf); [Dewastator](https://konarch.konar.pwr.edu.pl/download/linefollower/linefollower_dewastator.pdf)) y los proyectos de Hackaday.io: un robot con 32 sensores y ESP32 que explica por qué 2 sensores no sirven para velocidad, y "Beginner H2", de 250 g ([hackaday.io 196619](https://hackaday.io/project/196619-advanced-line-follower-robot); [H2](https://hackaday.io/project/206126-beginner-h2-line-follower)). También sirven el proyecto LFLotus de PCBWay, con tutoriales de PID para 16 sensores en español ([PCBWay](https://www.pcbway.com/project/shareproject/LFLotus_Seguidor_de_L_nea.html)), y las fichas técnicas con fotos de NTF ([NTF MM2024](https://www.ntf.or.jp/entry/2024/RobotEnt01.php)). En foros están el de Pololu ([1207](https://forum.pololu.com/t/fast-line-follower-with-products-from-pololu/1207); [11956](https://forum.pololu.com/t/fast-line-follower-build/11956)), micromouseonline, que cubre la escena japonesa ([micromouseonline](https://micromouseonline.com/?p=3514)), y la comunidad Bricolabs/OSHWDem ([wiki](https://wiki.bricolabs.cc/es/proyectos/trofeos_oshwdem_2019); [podcast](https://www.ivoox.com/en/podcast-entrevistas-oshwdem_sq_f1321148_1.html)). Hay tutoriales escritos en español: "Aprendiendo Fácil Electrónica", con PID desde cero subiendo primero Kp y luego Kd ([blog](http://aprendiendofacilelectronica.blogspot.com/2014/12/robot-velocista-de-competencia-parte.html)), "Lycan" ([Scribd](https://es.scribd.com/document/420855495/Robot-Velocista-Lycan)), tesis de la UCSG y de la U. América ([UCSG](http://repositorio.ucsg.edu.ec/bitstream/3317/14301/1/T-UCSG-PRE-TEC-ITEL-376.pdf)), el manual del mbed Robotracer ([PDF](https://os.mbed.com/media/uploads/hayama/mbedrobotracer-manual-english.pdf)), Electrónica DIY V4 ([blog](https://www.electronicadiy.com/blogs/tutoriales-y-blog/robot-seguidor-de-linea-de-velocidad-v4)) y el libro "Robot Velocista con y sin Turbina" ([Amazon MX](https://www.amazon.com.mx/Robot-Velocista-sin-Turbina-electr%C3%B3nica-ebook/dp/B08H88T4PH)). **No se encontraron grupos verificables de Facebook, Discord o Telegram** de velocistas mexicanos. Los buscadores no indexan esos grupos, así que el capítulo RAS debe buscarlos a mano o crear el suyo.

## Una escalera de categorías y un banco de piezas vencen el miedo a gastar

La evidencia más sólida sobre cómo incorporar principiantes es estructural: **las competencias que crecen separan niveles y limitan el hardware de entrada**. ROBOTECPA 2026 tiene PRO, MEDIO y BÁSICO, y en BÁSICO solo admite motores TT amarillos, con el objetivo de completar el recorrido sobre línea negra de 2 cm en un máximo de 5 min. OSHWDem 2026 reserva "Siguelíneas Iniciación" a quienes **no** presentan robot en Velocistas. Anáhuac Mayab limita batería y motores solo en "Jr Kit". MEB (Turquía) separa básico de avanzado, y RobotChallenge separa LEGO ([ROBOTECPA](https://robotecpa.com/wp-content/uploads/2026/03/ROBOTECPA-2026-SEGUIDOR-DE-LINEA.pdf); [planomato OSHWDem 2026](https://www.planomato.com/es/a-coruna/n/feria-tecnologica-robotica-oshwdem); [MEB Temel](https://robot.meb.gov.tr/yukleme/Robot2023/11_Cizgi_izleyen_Temel_en.pdf)). Un artículo de ASEE ("A Fair Game") sostiene que una competencia de bajo costo diseñada para estudiantes sin formación previa amplía quién participa. Solo se leyó su resumen ([ASEE](https://peer.asee.org/a-fair-game-a-low-cost-easily-implemented-robotics-competition-leads-to-diverse-entrants.pdf)). Las guías de organizadores recomiendan **kits idénticos de bajo costo** para nivelar el terreno, aunque vienen de vendedores ([keyirobot](https://keyirobot.com/blogs/buying-guide/how-to-host-a-successful-stem-robotics-competition-for-beginners)). Un relato de primera competencia cifra el costo en ~25–40 USD y señala el ajuste del PID como factor clave ([techedubyte](https://www.techedubyte.com/zero-line-follower-first-robotics-competition-journey/)).

Los precios de entrada documentados anclan la escalera:

| Opción | Precio | Fuente |
|---|---|---|
| Olimex analógico | 6 EUR | [Olimex](https://olimex.com/Products/Robot-CNC-Parts/KITS/ROBOT-LINE-FOLLOW) |
| Kits genéricos Arduino + TCRT5000/L298 en Mercado Libre | $229.99–398 MXN | [Mercado Libre](https://listado.mercadolibre.com.mx/l298) |
| Kit básico Arduino Nano + QRE1113 | ~$1,490 MXN | [OCompra](https://www.ocompra.com/mexico/item/kit-basico-seguidor-de-linea-673906554/) |
| Pololu 3pi+ 32U4 OLED armado | US$194.95 (US$165.01 por 25 unidades) | [Pololu #4975](https://www.pololu.com/product/4975/specs) |
| 3pi+ 2040 Hyper | US$193.95–208.95 | [Pololu #5003](https://www.pololu.com/product/5003) |
| JSumo XPULSE con ventilador | US$290 | [JSumo](https://www.jsumo.com/xpulse-advanced-line-follower-robot-assembled-16-sensored-with-start-stop-module-fan) |

Megatrónica vende un kit velocista con Nano, QTR-8A y Bluetooth, pero sin código ([megatronica](https://megatronica.cc/producto/kit-seguidor-linea-profesional-arduino-qtr8a-bluetooth/)). Los consejos que más frustración evitan son tres: pasar de bang-bang a PID exige ≥ 3 sensores y para velocidad se usan de 8 en adelante, hay que revisar el signo de la corrección cuando se cambia de línea negra a blanca, y conviene **leer el reglamento antes de comprar** ([microcontrollerslab](https://microcontrollerslab.com/best-line-follower-robot-kits-buying-guide/)).

De esto sale una estrategia para el miedo a invertir. Es una inferencia, porque no hay estudios rigurosos sobre motivación por nivel de kit. Tiene cuatro piezas:

- **Un nivel 0 gratuito:** simulador en el navegador o en Python.
- **Una categoría "spec"** donde todos usan los mismos motores y sensor, para que gane el código y no la cartera.
- **Un banco de componentes del club** con préstamo registrado de LiPo, cargadores balanceadores, motores Pololu y módulos de turbina, de modo que nadie compre una turbina antes de saber si la necesita.
- **Robots 3pi+ compartidos de laboratorio** (~US$195), donde varios alumnos programan el mismo hardware.

A eso se suma mostrar videos de Robotrace y de torneos latinoamericanos con turbina como meta visible, pero empezar en Iniciación para que la primera experiencia sea un éxito. El cuaderno polaco del CEO es un guion de mini concurso escolar replicable ([CEO PDF](https://fizyka.ceo.org.pl/sites/fizyka.ceo.org.pl/files/piotr_kazmierczak_mini_konkurs_robotow_typu_line_follower.pdf)), y BRC (Chile) muestra el modelo de liga con talleres y robot de referencia.

## Organizar el evento: lona mate, haz láser y parque cerrado

**Pista.** La escuela hispana usa **lona blanca de PVC** con línea negra de 20 ± 2 mm, radio ≥ 40 cm y margen ≥ 10 cm entre el borde, la línea y cualquier impresión, incluida la publicidad. En persecución usa dos líneas a 20 ± 1 cm y dos marcas de salida opuestas a 10 cm, que dividen el circuito en mitades. Permite peraltes y puentes de hasta 25° si se avisan, pide iluminación "no agresiva" y uniforme, y no garantiza que el público no use flash. El organizador puede no revelar el número de líneas ni el sentido de giro hasta el día del evento ([Open RoboSports circuito.md](https://github.com/open-robosports/normativa-velocistas/blob/master/circuito.md)). Las alternativas también están documentadas. Una es la melamina blanca con cinta; en México el tablero mide 1.22 × 2.44 m y 16 mm ([Arauco](https://tablered.mx.arauco.com/fichas/arauco-melamina.pdf); [TecNM Tijuana](https://www.tijuana.tecnm.mx/wp-content/uploads/2019/04/Categor%C3%ADa-Seguidor-de-l%C3%ADnea.pdf)). Otras son el banner impreso de Robomatrix y el PVC A0 de UKMARS. Las baldosas modulares dieron problemas de alineación ([RobotSquare](https://robotsquare.com/?p=1581)), aunque existen baldosas tipo rompecabezas en OpenSCAD ([kreuzlin](https://github.com/kreuzlin/line-follower-tiles)). La conclusión práctica es una **lona de una pieza con acabado mate** para la competencia: sin juntas y fácil de enrollar, porque la cinta se levanta con robots de succión y las juntas entre tableros generan escalones. A esa lona se suma **una segunda lona de práctica**. Un circuito de 8–10 m con radio ≥ 40 cm cabe aproximadamente en 3 × 2 a 4 × 2.5 m (estimación propia).

**Cronometraje.** Hay proyectos abiertos y baratos:

| Proyecto | Hardware | Licencia | Notas | Fuente |
|---|---|---|---|---|
| BlueAndi/RacingLapTimer | Wemos D1 Mini (ESP8266) + sensor láser | MIT | web con tabla automática; PCB KiCad 6; trabajo en progreso | [GitHub](https://github.com/BlueAndi/RacingLapTimer) |
| EEI-Stopwatch (UVigo) | Arduino Nano + ToF VL53L0X + TM1637 + 18650 | GPL-3.0 | detecta < 20 cm; antirrebote de 1.9 s; resolución de ~**50 ms**; reemplazó a un sensor IR | [GitHub](https://github.com/mgesteiro/EEI-Stopwatch) |
| LVBots (Pololu) | A-Star 32U4 + VL6180X + microSD + LCD | — | archivos en Thingiverse; recomiendan cables M-F | [Pololu blog 776](https://www.pololu.com/blog/776/video-lvbots-may-2018-line-following-competition) |
| derheimel/RobotTimer | Java/Maven | GPL-3.0 | "software de cronometraje de RobotChallenge" | [GitHub](https://github.com/derheimel/RobotTimer) |
| brico-labs/oshwdem-robots-overlay | WebApp | — | marcador con overlay de croma para streaming | [GitHub](https://github.com/brico-labs/oshwdem-robots-overlay) |

Hay otros proyectos sin evaluar: [sddinc](https://github.com/sddinc/LineFollowerTimer), [formesean](https://github.com/formesean/line-follower-timer), [santt-i/velocistas](https://github.com/santt-i/velocistas) y [Instructables](https://www.instructables.com/Line-Follower-Robot-Lap-CounterTimer-Based-in-Ardu). La geometría del disparo también está regulada en algunos torneos. Robotex exige que el cuerpo del robot corte el haz a **3 cm** de altura. Robotic Day pone el detector a **4 cm** y exige robots de al menos esa altura. Nitroclubs pone un haz 30 cm antes de la salida ([Robotex](https://robotex.international/wp-content/uploads/2025/10/Line-following-ENG.pdf); [Nitroclubs](https://contests.nitroclubs.eu/2022/11/03/rules-playing-area/)). Una resolución de 50 ms basta para torneos universitarios. Para nivel alto conviene apuntar a 1–10 ms con una barrera óptica de haz cortado (recomendación propia). En persecución, el reloj solo cuenta en la clasificación. El arranque normalizado en la escuela hispana es **esperar 5 s tras la activación** (OSHWDem, Robolid). El MicroStart (US$6.95–8.41) es opcional y sirve para sincronizar duelos. Las reglas de sumo FSI exigen que su estado de "stop" sea permanente hasta reiniciar ([FSI](https://fsi.co.jp/sumo/robot/en/Auto.html)).

**Arbitraje y homologación.** OSHWDem resume la práctica madura ([OSHWDem velocistas](https://github.com/brico-labs/Regulamentos/blob/gh-pages/velocistas_es.md); [reglas generales](https://github.com/brico-labs/Regulamentos/blob/gh-pages/reglas_xerais_es.md); [competicion.md](https://github.com/open-robosports/normativa-velocistas/blob/master/competicion.md)):

- **Verificación** antes de cada prueba y luego **parque cerrado**. Los cambios requieren aprobación del juez, salvo limpiar ruedas o cargar baterías.
- **Prueba de papel blanco** en las ruedas antes de cada intento.
- **Sin reprogramar el firmware** una vez iniciada la competición. Se permiten ajustes de menos de 20 s.
- **Aprendizaje de pista** solo de forma autónoma y solo en competición, nunca en las sesiones de prueba.
- Si el robot no arranca por fallo, repite una vez.
- Si no termina, clasifica por distancia recorrida.
- **Juez principal** con decisión inapelable y motivada.
- Los jueces pueden pedir el repositorio o el esquemático y entrevistar al equipo. Falsear la autoría excluye de todas las competencias de la edición.
- **Mínimo de 3 inscritos** por competencia; si no se alcanza, pasa a exhibición.
- La clasificación lleva a 4, 8 o 16 robots a un cuadro 1.º contra último. Se compite al mejor de 3, con un cuarto duelo si hay empate, y hay final por el 3.er puesto.
- Un atajo, o salir hacia una sección con riesgo de choque frontal, da el punto al rival.

Esas reglas codifican problemas que los organizadores ya vivieron: llantas con adhesivo que ensucian la pista, luz y flashes variables, pistas irregulares, atajos, choques frontales y robots que no arrancan. Lo que **no** traen es un procedimiento formal de apelaciones, así que conviene redactar uno con plazo y evidencia en video. Para el personal se estiman 4–5 personas por pista (estimación propia): 1 juez principal, 2 jueces de pista en persecución, 1 operador de cronómetro y registro, y 1 persona de homologación.

**Calendario.** OSHWDem cierra la inscripción a más tardar **7 días** antes del evento, avisa en **48 h** si una categoría no llega al mínimo y publica el formato final tras el cierre. Robolid fechó sus bases el 04/02/2026 y las congeló el 9/03/2026, un mes antes del evento ([AMUVA](https://amuva.eii.uva.es/competiciones/competition)). BRC publica, junto con el reglamento, una guía de talleres ([BRC](https://github.com/BeauchefRoboticsChallenge/RuleBook_velocistas)). No se encontraron guías de cronograma de meses, así que el de la propuesta es inferencia.

**Presupuesto y patrocinio.** No hay presupuestos de organizadores publicados. Los anclajes verificables son pocos. Hay lonas impresas de ~1 m² a **$145–209 MXN** en Mercado Libre, sin fecha ni calidad mate garantizada ([Mercado Libre](https://listado.mercadolibre.com.mx/lona-publicitaria)). Cosmos lista una lona en **$2,570 MXN + IVA** sin tamaño indicado; el precio depende de tintas y acabados ([Cosmos](https://www.cosmos.com.mx/producto/lonas-con-calidad-impresas-1sd4/)). El MicroStart cuesta US$6.95–8.41. Los precedentes de patrocinio son el **Bosch Day-México 2018** con sede en CUCEI y el apoyo de **Intel y HPE** al equipo FIRST de PrepaTec Guadalajara en 2024, este último por verificar ([UdeG Comsoc](https://comsoc.udg.mx/print/60602); [Conecta Tec](https://conecta.tec.mx/es/noticias/etiqueta/first-robotics-competition)). Open RoboSports prevé publicidad en la lona fuera del margen de 10 cm, que es un espacio vendible. De Continental, Jabil, Flex, Oracle o HP no se halló precedente en robótica local. El campo realista para una primera edición es de **20–40 robots**, en línea con MECAMEX 2025 (~30) y Yucatán 2026 (27).

**Seguridad LiPo.** La práctica de otras ligas es consistente:

- Cargar **solo dentro de bolsas ignífugas**, en una **zona de carga designada** fuera de pits y **siempre con supervisión**.
- No cargar baterías calientes.
- Tener un cubo de agua o arena. Ante un incidente, la batería se mete con su bolsa en el cubo y no se saca.
- RoboNation, además, exige bolsas propias y tiene repuestos en sitio.

Fuentes: [Student Robotics](https://studentrobotics.org/runbook/competition/team-support/battery-charging/); [NHRL](https://nhrl.io/wiki/index.php/Safety); [BYU](https://combatrobotics.byu.edu/getting-started/lipo-safety); [RoboNation](https://robonation.gitbook.io/robosub-resources/section-5-rules-and-requirements/5.2-safety-requirements); [CMU EHS](https://www.cmu.edu/ehs/Guidelines/lithium-ion-battery-best-practices.pdf). No hay reglas específicas de turbinas ni de ESD en reglamentos de velocistas, más allá de no dañar la pista. Exigir protección del impulsor y una valla de ≥ 1 m para el público es recomendación propia, que Protección Civil de la UdeG debe validar.

## Propuesta concreta para CUCEI

La lógica de diseño es **adoptar en cada parámetro la opción más estricta de las referencias**, para que un robot legal en CUCEI lo sea también en MECAMEX/Robochallenge, RoboCore y OSHWDem. La base textual se adapta de Open RoboSports (CC BY-SA) y OSHWDem (CC BY 4.0), con atribución. Todo lo que sigue es propuesta de este reporte, construida sobre las fuentes citadas arriba.

### Categorías recomendadas

| Categoría | Para quién | Idea central | Referente |
|---|---|---|---|
| **Iniciación / Kit estándar** | estudiantes sin robot previo; no pueden inscribir robot en las otras categorías ese año | hardware "spec" limitado, radio amplio; el objetivo es terminar y aprender el PID | OSHWDem Siguelíneas Iniciación, ROBOTECPA BÁSICO, Anáhuac Jr Kit |
| **Velocista sin turbina** | nivel medio | libre en electrónica y motores; prohibido cualquier dispositivo de succión o empuje, incluso apagado | MECAMEX Clásico, Robotic People PRO sin turbina, COPOL |
| **Velocista Pro con turbina** | nivel alto | succión permitida, no obligatoria; pista técnica; final de persecución | MECAMEX Profesional, Robochallenge Turbo, RoboCore Pro, OSHWDem persecución |
| *Exhibición Robotrace* (edición 2) | equipos avanzados | línea blanca de 19 mm sobre negro, marcadores laterales, mapeo | NTF, RoboCore |

### Parámetros clave del reglamento (borrador)

| Parámetro | Iniciación | Sin turbina | Pro con turbina | Alineación y justificación |
|---|---|---|---|---|
| Superficie | lona PVC blanca mate de una pieza | idem | idem | OSHWDem / Open RoboSports |
| Línea | negra, 19 ± 1 mm (cabe en 20 ± 2) | idem | idem; se publicarán prácticas con 15 mm | OSHWDem 20 ± 2; Robomatrix 20 ± 5 %; UTCH 18; RoboCore 19 (blanca). Se recomienda que el firmware detecte el color de línea (como DragonBot2) para ir también a RoboCore, y que el paso de sensores sea ≤ 8 mm para la línea de 15 mm de Rumania |
| Radio mínimo | 40 cm | 20 cm | 10 cm | 40 = OSHWDem; 20 ≈ Robolid; 10 = RoboCore/NTF. Robochallenge Turbo baja a 7.5 cm, así que se publica una curva de práctica de 7.5 cm |
| Longitud de línea | 6–10 m, cerrado | 10–20 m, cerrado | 15–25 m, cerrado | OSHWDem 8–10 m; Robomatrix 10–25 m |
| Separación | ≥ 20 cm entre tramos; ≥ 15 cm al borde | idem | idem | RoboCore 200 mm; Robochallenge 15 cm; OSHWDem 10 cm |
| Cruces / pendientes | no | no | no en ed. 1; peralte ≤ 5° en ed. 2 | RoboCore / NTF |
| Marcas laterales | no | no | opcionales estilo RoboCore (curva a la izquierda, inicio/fin a la derecha) | incentiva el mapeo sin afectar a quien las ignora con centroide de ventana |
| Envolvente | ≤ 25 × 20 × 13 cm (largo × ancho × alto) | idem | idem | cabe en RoboCore, NTF, Robotex LF, RO Turbo, OSHWDem velocistas y persecución, Pascual Bravo y Robotic Day |
| Masa | ≤ 1 kg | ≤ 1 kg | ≤ 1 kg | RO Turbo y Robotex LF (1 kg) son los más estrictos |
| Hardware | lista cerrada: ≤ 8 sensores, motores N20/TT o 30:1 de catálogo, LiPo ≤ 2S, sin turbina; costo declarado ≤ ~$2,000 MXN | libre, sin succión | libre | ROBOTECPA BÁSICO / Anáhuac Jr Kit |
| Turbina | prohibida | prohibida; turbina instalada = Pro | permitida. Sello opcional "RO-Turbo ready" si el robot pasa la prueba boca abajo, pesa ≤ 1000 g y mide 250 × 250 mm | COPOL; Robochallenge Turbo |
| Llantas | sin aditivos; limpieza solo con cinta; prueba de papel blanco | idem | idem | RoboCore (lo más estricto) + OSHWDem |
| Arranque | botón con 5 s estático | idem; MicroStart recomendado | MicroStart recomendado (obligatorio en persecución si el capítulo lo provee) | OSHWDem / Robolid; JSumo |
| Inalámbrico | prohibido durante el intento | ajuste de parámetros solo entre intentos; durante el intento solo un comando de paro | idem | RoboCore permite ajustes remotos entre intentos; Pascual Bravo prohíbe todo enlace en carrera; la telemetría de un solo sentido queda como decisión del comité |
| Firmware | sin reprogramar tras la homologación; menú y parámetros permitidos | idem | idem | OSHWDem |
| Formato | 3 intentos de 1 vuelta en ≤ 5 min; cuenta la mejor vuelta válida | 2 intentos de 3 vueltas consecutivas; cuenta el mejor; luego final de persecución del top 4/8 | clasificación de 2 intentos (3 vueltas) en la pista técnica + persecución al mejor de 3 en la lona de 2 carriles | OSHWDem; RoboCore; Open RoboSports |
| Pérdida de línea | se permite volver sin atajar; atajo = intento nulo | idem; > 3 s fuera = nulo | idem | Robotex (3 s), Robotic Day |
| Tiempo máximo | 3 min por intento | 3 min | 3 min | RobotChallenge / Robochallenge |
| Mínimo de inscritos | 3 | 3 | 3 (si no, fusión o exhibición) | OSHWDem |

Hacen falta **tres lonas**. La lona A, compatible con OSHWDem, tiene 2 carriles a 20 cm y radio ≥ 40 cm: en ella corre Iniciación por un carril y se disputan las finales de persecución. La lona B es la técnica, con radios de hasta 10 cm, para la contrarreloj de Sin turbina y Pro. La tercera es de práctica, con trazado público y una curva de 7.5 cm, mientras que el trazado de competencia se revela el día del evento, como en Open RoboSports. Se propone una cuota de $350–550 MXN por robot, como MECAMEX, con Iniciación gratuita o simbólica. También se propone un premio de "mejor equipo debutante", aunque no hay datos sobre su efecto. Un paso adicional es explorar con Robochallenge si CUCEI puede ser clasificatorio, como MECAMEX, porque el pase a Rumania es el premio más valorado de la región.

### Robots base por nivel (BOM orientativo, MXN, tipo de cambio 18–20)

Las cifras marcadas con "est." son estimaciones sin fuente verificada y deben cotizarse. Las demás llevan su anclaje citado en el cuerpo del reporte.

**Nivel 0: simulador (0 MXN).** Navegador (SFU, Line sim 3d) y luego el `sim/` del repositorio.

**Nivel 1: Iniciación "Kit Tapatío CUCEI"** (objetivo 1–1.5 m/s).

| Componente | Elección | Costo MXN |
|---|---|---|
| MCU | Arduino Nano (clon) o Raspberry Pi Pico (RP2040) | 100–200 (est.) |
| Sensores | Pololu QTR-8RC/8A (8 × 9.525 mm) | 289–430 (tiendas MX) |
| Motores | 2 × micromotor N20 6 V de 1000–1500 rpm o Pololu 30:1 | 200–600 (est.) |
| Driver | TB6612FNG (módulo) | 60–150 (est.) |
| Batería | LiPo 2S de 300–500 mAh (préstamo del banco del club) | 150–300 (est.) |
| Ruedas y apoyo | silicona de 30–34 mm + ball caster de 3/8" | 100–300 (est.) |
| Chasis | PCB de 2 capas en lote del club | 50–150 (est.) |
| Varios | regulador, interruptor, conectores | 100 (est.) |
| **Total** | | **~1,050–2,230** (rango de la nota de hardware: 750–1,600); kit comercial de referencia: ~1,490 |

**Nivel 2: Velocista sin turbina "listo para turbina"** (objetivo 2–3 m/s).

| Componente | Elección | Costo MXN |
|---|---|---|
| MCU | STM32F103/F405 o RP2040 en PCB propio | 100–300 (est.) |
| Sensores | 16 canales: JSumo XLine 16 (US$19.50–22.80 ≈ 350–460), QTR-MD-16A o 16 × QRE1113 + 2 × CD4051 en el PCB | 350–700 |
| Motores | 2 × Pololu 10:1 HPCB 6 V con encoder de 12 CPR | 1,000–1,500 (est.; precio no verificado) |
| Driver | 2 × DRV8874 o TB6612 en paralelo | 150–500 (est.) |
| Batería | 2S de 450 mAh + cargador balanceador (banco del club) | 200–350 (est.) |
| Ruedas | silicona o Mini-Z de 25–30 mm, o coladas en casa | 150–500 (est.) |
| Comunicación | HC-05/JDY-31 | 100–200 (est.) |
| Arranque | MicroStart (US$6.95–8.41) | 125–170 |
| IMU (huella opcional) | LSM6DSx | 0–200 (est.) |
| PCB | 2–4 capas con **recorte de 28–34 mm, riel FAN_V y huella de MOSFET** | 200–600 (est.) |
| **Total** | | **~2,700–5,400** (rango de la nota de hardware: 2,800–6,000) |

**Nivel 3: Pro con turbina** (objetivo 3–6 m/s en recta). Se parte del nivel 2 y se elige un módulo de succión:

| Módulo | Contenido | Costo MXN | Comentario |
|---|---|---|---|
| T1 económico | coreless 8520 o 1020 + impulsor impreso de ~32 mm + MOSFET (AO3400A) + diodo + faldón de cinta | 150–400 (est.) | ~5 g y ≤ 1.75 A; ideal para aprender el faldón ("80 % de la eficiencia") |
| T2 centrífugo brushless | 1104/1404 de 3500–4500 KV + ESC BLHeli + impulsor de 38 mm | 600–1,200 (est.) | la elección de FujitoraBot y OPRobots |
| T3 EDF | QX 30 mm QF1611 de 7000/14000 KV + ESC de 20 A | por cotizar en e-robots / JA-Bots | 215 g de empuje pero ~19 A a 2S; exige 3S y riel dedicado |

Las mejoras posteriores serían STM32F405, 24 sensores con mux, encoders AS5145/AS5040, 3S de 300–450 mAh, ProFast de 12 V o coreless, piezas en PLA-CF o SLS y neumáticos Mini-Z o de slot. Con ellas, el total queda en **~6,000–16,000+ MXN**. Como alternativa de laboratorio, un 3pi+ 2040 Hyper compartido cuesta ~3,500–4,200 MXN (US$193.95–208.95).

### Estructura del repositorio inicial

```
cucei-velocistas/
├── README.md                  # "Empieza aquí": ruta de 0 a Pro, cómo contribuir
├── LICENSE                    # MIT (firmware, sim, tools)
├── LICENSE-hardware           # CERN-OHL-P-2.0 (o -S si se quiere copyleft de hardware)
├── LICENSE-docs               # CC BY 4.0; reglamento/ en CC BY-SA 4.0 por derivar de Open RoboSports
├── docs/
│   ├── curso/                 # semanas 1–12: sensores, PD, encoders, cascada, mapeo, turbina
│   ├── reglamento/            # reglamento CUCEI + atribución a Open RoboSports / OSHWDem
│   ├── bom/                   # nivel1.csv, nivel2.csv, modulo-turbina.csv, proveedores-mx.md
│   ├── seguridad-lipo.md
│   └── referencias.md         # videos, foros, repos con su LICENCIA y si se puede copiar
├── hardware/                  # KiCad
│   ├── nivel1-iniciacion/
│   ├── nivel2-velocista/      # recorte 28–34 mm, riel FAN_V, huella MOSFET, UART BT, IMU SPI
│   ├── sensores-16ch/         # QRE1113/ITR8307 + CD4051, paso ≤ 8 mm
│   ├── modulo-turbina/        # T1 coreless / T2 brushless
│   ├── mecanica/              # STEP/STL: soportes de motor, llantas, moldes de silicona, impulsor
│   └── lib/                   # símbolos y huellas propios
├── firmware/
│   ├── core/                  # C99 portable SIN dependencias de hardware
│   │   ├── line_estimator.c   # calibración, centroide con ventana, último lado, color automático
│   │   ├── pid.c              # PD/PID con filtro en D, anti-windup
│   │   ├── speed_profile.c    # pasadas adelante/atrás sobre segmentos {L,R}
│   │   ├── mapping.c          # segmentos por marca o distancia, R = (b/2)(dL+dR)/(dL−dR)
│   │   ├── odometry.c
│   │   └── tests/             # pruebas unitarias en PC
│   ├── app/                   # máquina de estados, menú, presets (velocidad + duty de turbina)
│   ├── comm/                  # protocolo con tramas + CRC, streaming de log
│   ├── storage/               # struct de parámetros versionada con CRC en flash
│   └── platforms/             # hal + drivers por placa
│       ├── rp2040/  stm32f1/  stm32f4/  esp32/  arduino-nano/
├── sim/                       # Python: llama firmware/core vía ctypes (mismo código que el robot)
│   ├── tracks/                # pistas reglamento CUCEI, OSHWDem, RoboCore, RO Turbo
│   └── notebooks/             # ajuste de PID y perfiles
├── tools/                     # app de telemetría, visor de logs, tuner
├── track/                     # SVG/PDF a escala para imprimir lonas + generador de trazados
└── timing/                    # cronómetro del evento (diseño propio o referencia a RacingLapTimer, MIT)
```

La integración continua (`.github/workflows`) debe compilar todas las plataformas, correr las pruebas de `core/` y revisar ERC/DRC de KiCad. Es recomendación propia. **De dónde aprender** y **qué se puede copiar**:

- **Se puede copiar con atribución:** Pololu (QTR, 3pi 2040), Kwark, GRUZIK2.0, LineFollower_Light, ukmars/mazerunner-core, shimotoriharuki (BSD-3), TrackBalance, RustyBugA, bots2d y RacingLapTimer.
- **Solo se puede estudiar y reimplementar con código propio:** FujitoraBot, KizaruBot, PX-01, EVA-RT, Bulebule, PIDfromBT y EEI-Stopwatch (copyleft), y DragonBot2 (no comercial).
- **No se puede usar sin permiso escrito del autor:** Semreh V2, HyperLine V3, el simulador de team-raiju, Line_Follower de Murcia y robotrace-shortcut-path (sin licencia).

El valor diferencial de CUCEI sería ser el primero en ofrecer un **núcleo de control que corre igual en el simulador y en el robot**.

### Calendario y presupuesto del evento

El cronograma propuesto es inferencia a partir de OSHWDem, Robolid y BRC:

| Plazo | Acciones |
|---|---|
| **T−6 meses** | borrador del reglamento, prospección de patrocinio (Bosch, Intel, HPE) y elección de lonas |
| **T−5** | publicar el reglamento, el repositorio y la preinscripción. Así hay ≥ 3 meses para importar piezas |
| **T−4 a T−2** | talleres semanales con el kit de Iniciación y "días de pista abierta" con la lona de práctica |
| **T−1 mes** | congelar las bases |
| **T−7 días** | cerrar la inscripción, avisar en 48 h si una categoría no llega a 3 y publicar el formato |
| **Día D** | homologación, parque cerrado, contrarreloj, persecución y premiación, con transmisión usando el overlay de Bricolabs |

| Rubro | Base de cálculo | Estimado MXN |
|---|---|---|
| Lona A (2 carriles, ~10 m²) | 145–209 MXN/m² (Mercado Libre; la mate de calidad será más cara) | 1,450–2,100+ |
| Lona B técnica (~12 m²) | idem | 1,750–2,500+ |
| Lona de práctica | idem | 900–1,250+ |
| 2 cronómetros DIY (ESP32/Nano + láser o ToF + display + carcasa) | sin BOM publicado | cotizar |
| MicroStart para persecución (2–4 piezas) | US$6.95–8.41 c/u | 250–700 |
| Seguridad: bolsas LiPo, cubo de arena, extintor | — | cotizar con Protección Civil UdeG |
| Premios | en especie, de patrocinadores | — |
| Ingreso por inscripciones | 20–40 robots × $350–550 | 7,000–22,000 |

## Datos a verificar antes de publicar el reglamento

| Dato | Por qué dudar | Fuente original |
|---|---|---|
| Tiempos ganadores de Robotrace: 4.489 s (2024), 4.846 s (2023) y 2.889 s (Kansai 2025) | Implican > 9 m/s de media si el curso se acerca a los 60 m reglamentarios, y APOLLON declara 6 m/s de punta. Puede ser otra métrica, un curso corto o un error de extracto. Confirmar la longitud de cada curso | [NTF 2024](https://www.ntf.or.jp/mouse/micromouse2024/AllJapan/recode.html); [NTF 2023](https://www.ntf.or.jp/mouse/micromouse2023/AllJapan/recode.html); [mmk.rulez.jp](https://mmk.rulez.jp/?p=3029) |
| Reglamento técnico de MECAMEX (línea, radio, dimensiones) y su equivalencia con Robochallenge | No se leyó; todo proviene de fragmentos de buscador | [MECAMEX](https://www.mecamex.org/events/seguidor-de-linea-profesional-con-turbina) |
| Radio mínimo de Robochallenge Line Follower (no Turbo) y ángulo agudo de Turbo (70° vs 90°) | No obtenido / páginas contradictorias | [RO Turbo](https://robochallenge.ro/regulation/line-follower-turbo); [Relativity](https://challenge.relativity.ro/regulation/line-follower-turbo) |
| Si NTF 2024 mantiene la prohibición de succión | La cláusula aparece en una versión antigua; el blog de 2011 es fuente única | [NTF](https://www.ntf.or.jp/mouse/rt_kitei.html) |
| Succión en RoboCore: permitida (reglamento oficial 2024) frente a prohibida (derivado IFBA) | Diferencia entre versiones | [RoboCore](https://robocore-eventos.s3.sa-east-1.amazonaws.com/public/Regras+-+Seguidor+de+Linha.pdf); [IFBA](https://portal.ifba.edu.br/conquista/noticias-2/1deg-competicao-baiana-de-veiculos-autonomos-em-escala-e-2deg-mostra-e-competicao-de-robotica/Regrasseguidordelinha.pdf) |
| Robotex: radio 0 frente a "hasta 3 s fuera de pista"; robot de 25 cm y 1 kg sin fecha | Versiones contradictorias | [Robotex 2026](https://robotex.international/wp-content/uploads/2026/02/Line-following-ENG-1.pdf) |
| Arena de RoboGames "111 × 2448 cm" | Cifra rara, posible error | [RoboGames](https://robogames.net/rules/line-following.php) |
| Marcadores IEEE TU/e de 19 × 40 mm a 40 mm; equipos de 5; 5 intentos en 4 min | PDF no leído | [IEEE TU/e v1.3](https://ieee.tue.nl/wp-content/uploads/2024/12/IEEE__Linefollwer_Competition_Rules_v1_3.pdf) |
| COPOL: 30 × 30 × 10 cm y radio de 30 cm | Atribución por fragmento | [COPOL](https://www.copol.edu.ec/pdf/crc2024/categorias_es/15_16_17_18_Seguidor_Li%CC%81nea_con_y_sin_turbina_persecucio%CC%81n.pdf) |
| Fechas del TMR 2025 (7–9 frente a 3–7 de mayo) | Fuentes discrepantes | [physios.mx](https://www.physios.mx/articulos/xvi-torneo-mexicano-de-robotica-2025) |
| $14,000 MXN de "Line Follower Zero" (Talent Robotics 2020) | Lectura ambigua del extracto | [TR2020](https://robotics.talent-network.org/wp-content/uploads/2020/01/TR2020-Reglamento-general.pdf) |
| ¿Cuál reglamento TecNM fija 100 × 100 mm y 3 min? ¿Quién usa línea de 50 mm? | Atribución incierta | [TecNM Tijuana](https://www.tijuana.tecnm.mx/wp-content/uploads/2019/04/Categor%C3%ADa-Seguidor-de-l%C3%ADnea.pdf) |
| Motor de tracción de APOLLON: Maxon ECX Speed 13M frente a 8M | Blog del autor frente a ficha NTF | [ak-rcroom](http://ak-rcroom.com/sakuhin/robotrace/robotrace_2025/robotrace_2025/); [NTF](https://www.ntf.or.jp/mouse/micromouse2025/Robot/hokushinetsu/TechRT21.html) |
| Downforce de Photon Turbo V3 (650 g, 4.85 m/s) y de TechGeeks (600 g) | Marketing autodeclarado | [APEX](https://00gus.github.io/APEX-ROBOTICS/); [TechGeeks](https://techgeeks.store/mark-2-line-following-robot) |
| Fila de 11.1 V del QX QF1611 (¿7000 o 14000 KV?) | Tabla ambigua | [racer.lt](https://racer.lt/item/qx-motor-30mm-6-blades-edf-unit-with-qf1611-7000kv-brushless-motor-3331.html) |
| Precios en MXN de micromotores Pololu, QTR-MD-16A, turbinas de e-robots, melamina y lona mate | No encontrados; los costos marcados "est." son supuestos | — |
| Dimensiones del JSumo XLine 16 (117.8 × 23 frente a 138.75 × 36.75 mm) | Listados contradictorios | [RobotShop](https://www.robotshop.com/products/jsumo-xline-16-sensor-array-board) |
| Patrocinio de Intel y HPE a PrepaTec GDL 2024 | No se identificó la nota exacta | [Conecta Tec](https://conecta.tec.mx/es/noticias/etiqueta/first-robotics-competition) |
| Resultado de Semreh "1.º en RoboChallenge" | Fecha inconsistente en la página | [Hackaday.io](https://hackaday.io/project/202208-semreh-advanced-line-follower-robot) |
| Fechas de las notas de NovaTech UNI / RGZL 2026 | Inconsistentes entre medios | [Gaceta Perú TV](https://www.gacetaperutv.pe/2026/09/con-un-robot-autonomo-estudiantes-de-la-uni-brillan-en-guayaquil.html) |
| Existencia de grupos de Facebook, Discord o Telegram de velocistas mexicanos | No indexados | búsqueda manual pendiente |
| Si CUCEI organizó antes un concurso de seguidores | cucei.udg.mx e ieeegdl.org no abrieron | [CUCEI](https://www.cucei.udg.mx/es/noticia/cucei-consolida-liderazgo-en-robotica-con-nuevo-capitulo-estudiantil-de-la-ieee) |
| Normativa de Protección Civil de UdeG/Jalisco para baterías de litio | No encontrada | — |

## Conclusión

Los reglamentos internacionales ya resuelven casi todos los problemas técnicos del organizador. Lo que le queda a CUCEI son tres decisiones de política, y cada una tiene un efecto medible. El **radio mínimo** decide si la turbina es una ventaja marginal o indispensable. El **envolvente estricto común** (25 × 20 × 13 cm, 1 kg, sin aditivos) decide si los robots tapatíos pueden viajar a Querétaro, Bucarest, São Paulo o A Coruña sin rediseñarse. La **licencia del repositorio** decide si el trabajo de una generación de alumnos se puede heredar, mejorar y publicar. La conclusión menos obvia de la investigación es que el miedo a "gastar en turbinas" se resuelve más en el PCB que en la tienda. Un robot de nivel medio diseñado con el recorte y el riel para la turbina convierte la succión en un módulo de cientos de pesos, que además se puede pedir prestado al banco del club. El dato de HyperLine V3 recuerda que el primer multiplicador de velocidad sigue siendo un robot ligero bien controlado.

El momento también juega a favor. Talent Land dejó Jalisco, MECAMEX demostró que un torneo regional puede ser la puerta a Rumania y el capítulo IEEE RAS de CUCEI ya organizó su primer torneo. A la vez, la escena abierta tiene un hueco claro: no existe un núcleo de control para velocistas que corra igual en simulador y en robot, con licencia permisiva y documentación en español. Si CUCEI publica ese núcleo junto con su reglamento, puede convertirse en la referencia de una región que hoy depende de repositorios polacos, españoles y japoneses, muchos de ellos imposibles de reutilizar legalmente. Antes de publicar el reglamento conviene cerrar la lista de datos a verificar, sobre todo el reglamento técnico de MECAMEX y los tiempos de Robotrace.
