# Reglamentos internacionales de siguelíneas de velocidad (velocistas, line follower, Robotrace)

> **Nota metodológica (importante para el redactor):** En esta sesión el acceso directo a las páginas estaba bloqueado por la red del entorno de trabajo. Fallaron WebFetch y curl a robotchallenge.org, robotex.international, ntf.or.jp, ieee.tue.nl y otros. Por eso **todos los datos vienen de fragmentos y resúmenes del buscador web** sobre las páginas o PDFs oficiales citados. Las cifras se dan tal como aparecen en esas fuentes, pero conviene verificarlas abriendo el documento original antes de copiarlas a un reglamento. Si una cifra viene de una sola fuente o de una versión antigua, se indica. Fecha de la investigación: 2026-12-07.

---

## 1. Reglas exactas por competencia / categoría

### Takeaway
Hay tres "familias" de reglamento:
- **Line follower europeo/internacional** (RobotChallenge, Robotex, Robochallenge RO, Robotic Day). Línea negra de 15 mm sobre fondo blanco, robot ≤ 25–32 cm, mejor tiempo de 2–3 intentos, límite de 2–3 min.
- **Velocistas ibéricos/latinoamericanos** (OSHWDem, Robolid, Colombia/Runibot/Robotic People, México). Líneas de 18–20 mm, radios grandes (OSHWDem: 40 cm), modalidad "persecución" en dos carriles y categorías separadas con o sin turbina.
- **Robotrace japonés** (NTF / All Japan Micromouse, copiado por RoboCore "Line Chaser/Seguidor de Linha"). Línea **blanca de 19 mm sobre negro**, radio mínimo 10 cm, marcadores laterales de inicio, meta y curva, cruces a 90°, curso ≤ 60 m, 3 min / 5 carreras.

### Cited Findings

#### 1.1 RobotChallenge (Line Follower / Line Follower Enhanced). Documento en espejo chino; la versión oficial de robotchallenge.org no fue accesible.
- Campo de 2.8 m de ancho × 4.5 m de largo, superficie blanca, línea negra de 15 mm. Sin intersecciones. Se permiten zigzags y giros cerrados, pero los segmentos paralelos deben estar a ≥ 15 cm — [RC-LineFollower.pdf](https://www.robotchallenge.org.cn/doc/en/RC-LineFollower.pdf)
- Robot máx. 30 cm × 30 cm (debe caber en el contenedor de inspección), masa máx. 3 kg. Inspección/homologación obligatoria previa; un robot fuera de medida tiene un tiempo limitado para modificarse — [RC-LineFollower.pdf](https://www.robotchallenge.org.cn/doc/en/RC-LineFollower.pdf)
- 3 intentos en pista cerrada; cuenta el mejor tiempo. Hasta 3 minutos por intento. Un intento no terminado se registra como 03:00:01. Solo vale el resultado si el robot completa todo el recorrido sin salirse de la línea; tiempo electrónico — [RC-LineFollower.pdf](https://www.robotchallenge.org.cn/doc/en/RC-LineFollower.pdf) (resumen del buscador)
- Autonomía: al cruzar la línea de salida debe ser totalmente autónomo, o queda descalificado — [RC-LineFollower.pdf](https://www.robotchallenge.org.cn/doc/en/RC-LineFollower.pdf)
- **Line Follower Enhanced:** obstáculos. Puede salirse de la línea para esquivar, pero debe reincorporarse al trazado previsto. Interrupción de **10 cm** en un punto fijo, nunca en curva. Obstáculo tipo **ladrillo ≈ 25 × 12 × 6.5 cm**, que se rodea para volver a la línea. **Balancín (seesaw)** de ≥ 50 cm de largo, con eje a < 12 cm de altura, y la línea negra continúa sobre él — [RC-LineFollower.pdf](https://www.robotchallenge.org.cn/doc/en/RC-LineFollower.pdf); límite 30 × 30 cm / 3 kg para Enhanced según [International Robot Challenge](https://www.international-robotchallenge.org/competition/line-follower) (otro organizador; verificar)
- No se encontró regla explícita sobre succión/turbina en RobotChallenge (vacío).
- Resultado autodeclarado: HyperLine Robotics reporta 1.º en "Line Follower Enhanced Adult" en RobotChallenge China 2026 (Beijing) y 4.º en Line Follower Adult — [HyperLine Robotics](https://hyperlinerobotics.com/competitions)

#### 1.2 Robotex International (Estonia). PDFs 2024, oct-2025 y feb-2026, todos en robotex.international.
- Line Following: línea de **15 mm** impresa en tinta negra. En la clase LEGO la línea es de **20 mm** — [Line-following-ENG (2025)](https://robotex.international/wp-content/uploads/2025/10/Line-following-ENG.pdf); [Line Following page](https://robotex.international/line-following/); [LEGO Line Following](https://robotex.international/lego-line-following/)
- Según fragmentos de los PDF 2025/2026: **radio mínimo de giro de la línea = 0** (se permiten esquinas vivas). La línea está rodeada de **25 cm de espacio libre** a cada lado, salvo en cruces. En una versión posterior el robot puede salirse de la pista **máx. 3 s** y debe retomar la línea en el sentido correcto — [Line-following-ENG-1 (feb-2026)](https://robotex.international/wp-content/uploads/2026/02/Line-following-ENG-1.pdf); [Line-following-2024-ENG](https://robotex.international/wp-content/uploads/2024/07/Line-following-2024-ENG.pdf). Hay contradicción entre versiones; verificar.
- Robot (página Line Following): debe caber en **25 × 25 × 25 cm** y pesar **≤ 1 kg** — [Robotex Line Following](https://robotex.international/line-following/) (no se pudo fechar el texto)
- Clases 2026: solo "OPEN – categoría abierta sin restricción de edad"; antes había clases LEGO y otras separadas — [Robotex (?p=1142)](https://robotex.international/?p=1142)
- **Enhanced Line Following:** línea de 15 mm; curvas, esquinas de 90°, intersecciones, cortes de línea, balancines (swings) y colinas. Robot máx. **30 × 30 × 30 cm, 3 kg**. Tras un obstáculo debe retomar la línea dentro de **30 cm**. El balancín debe cruzarse, no rodearse — [Line-Following-Enhanced-ENG-1 (2026)](https://robotex.international/wp-content/uploads/2026/02/Line-Following-Enhanced-ENG-1.pdf); [Enhanced Line Following](https://robotex.international/joonejargimine-takistusega/)
- Regional derivado (Robotex Cyprus): 2 intentos de clasificación no consecutivos, con ajustes permitidos entre intentos. El robot debe arrancar ≤ 3 s después de la orden. **Tiempo máximo de vuelta: 2 min**; fallo = DNF — [CY ROB Line Following rules](https://robotex.org.cy/assets/files/Regulations/Regulations%20in%20English/CY%20ROB-Rules-LINE%20FOLLOWING(English).pdf)

#### 1.3 RoboGames (EE. UU.)
- Peso máx. **500 g**; dimensiones máx. **25 × 25 × 7 cm** ("strictly enforced"). Arena ≈ 111 cm × 2448 cm (cifra rara, posiblemente un error de la página o del extracto); línea negra de **≈ ½ pulgada (~12.7 mm)**. Tramos adyacentes a ≥ 15 cm entre centros. Autonomía obligatoria tras cruzar la salida — [RoboGames Line Following Rules](https://robogames.net/rules/line-following.php) (año del texto no confirmado)
- Hay una categoría aparte, LEGO Line Follow — [RoboGames LEGO](http://robogames.net/rules/lego-linefollow.php)

#### 1.4 OSHWDem (A Coruña, España). rules.oshwdem.org.
- **Velocistas, Rev. 2 (2018), vigente desde OSHWDem 2018:** circuito cerrado con rectas y curvas de varios radios. Pista negra sobre lona blanca (línea negra sobre fondo blanco). Longitud **≈ 8–10 m**; **línea de 20 mm**; **radio mínimo de curva 40 cm** — [velocistas_es](https://rules.oshwdem.org/velocistas_es)
- Robot: masa **< 2000 g**; huella **≤ A4** (210 × 297 mm); altura máx. **130 mm** — [velocistas_es](https://rules.oshwdem.org/velocistas_es)
- Formato: **2 intentos de 3 vueltas seguidas** cada uno; cuenta el menor tiempo. El cronómetro arranca con el primer movimiento del robot y para al terminar la 3.ª vuelta. Ganan los 3 mejores tiempos. Los sensores deben poder calibrarse en sitio porque la iluminación varía. **No se puede reprogramar el firmware** una vez empezada la competición. Se permite aprender el circuito de forma autónoma — [velocistas_es](https://rules.oshwdem.org/velocistas_es); en 2017 se anunció una pista "el doble de grande" y se permitieron estrategias de memorización — [OSHWDem 2017](https://www.oshwdem.org/2017/09/competicion-de-sigue-lineas-y-velocistas-2017/)
- **Velocistas de persecución, Rev. 1 (2019):** dos carriles; líneas de **20 ± 2 mm**, **20 ± 1 cm entre centros**, **radio mínimo 40 ± 2 cm**. Robot **≤ 30 cm largo × 20 cm ancho × 13 cm alto, ≤ 2 kg**, verificable en cajón. Se permiten **ayudas a la tracción como turbinas** — [persecucion_velocistas_es](https://rules.oshwdem.org/persecucion_velocistas_es)
- Persecución, formato: clasificación de **2 intentos de 1 vuelta cronometrada**, con sensor en la línea de salida/meta. Eliminatorias al mejor de 3 (gana quien suma 2 victorias). Los robots salen desde **puntos opuestos** del circuito, marcados por líneas de salida. Tras la orden del juez se activan y **arrancan 5 s después**. El participante elige carril y el robot puede **cambiar de carril de forma autónoma**. Salirse no anula el intento (el tiempo perdido ya es castigo). Ensuciar la pista puede llevar a descalificación tras una advertencia — [persecucion_velocistas_es](https://rules.oshwdem.org/persecucion_velocistas_es); formato confirmado en [Competiciones 2019](https://www.oshwdem.org/2019/10/competiciones-2019/)
- Hay también un reglamento de siguelíneas clásico (seguelinhas) aparte — [seguelinhas_es](https://rules.oshwdem.org/seguelinhas_es); y uno histórico de 2014 — [Line-Follower-Rulebook-Simple-Rev.1-ESP.pdf](https://www.oshwdem.org/wp-content/uploads/2014/09/Line-Follower-Rulebook-Simple-Rev.1-ESP.pdf)

#### 1.5 Otras competiciones españolas (Robolid, Cosmobot, Robocampeones, Robomaticon, Campeonato de España)
- Robolid 2026 (AMUVA, Univ. de Valladolid), 9–11 abr 2026, categorías velocistas, minisumo y battlebots. En las bases (rev. 04/02/2026, sujetas a cambios hasta el 9/03/26) el robot debe quedar **totalmente estático 5 s tras la activación**, sin manipulación — [amuva.eii.uva.es competition](https://amuva.eii.uva.es/competiciones/competition); [Ingenieros Valladolid](https://www.ingenierosvalladolid.es/robolid-2026-reunira-a-estudiantes-y-robots-del-9-al-11-de-abril-con-el-apoyo-de-la-catedra-ingenierosva/)
- Robolid 2024: circuito de **4 × 6 m** para velocistas — [Comunicación UVa 2024](https://comunicacion.uva.es/en/detalle/Cerca-de-80-personas-participan-en-las-jornadas-de-robotica-Robolid-2024/)
- Resumen "no oficial" de los campeonatos españoles (IEEE SB Uniovi, 2012): son "muy similares entre sí". Robot máx. **20 × 30 cm y 15 cm de alto**; líneas oscuras sobre fondo claro; activación tirando de un **cordón de 50 cm** — [ieeesb-uniovi.es](http://ieeesb-uniovi.es/noticias/2012/03/reglamentacion-velocistas-rastreadores/)
- Crumble Robotics Competition 2016 (Complubot) tiene reglamento de velocistas; permite cualquier material y lenguaje — [Complubot 2016](https://www.complubot.com/docu/Crumble/Crumble_Robotics_Competition/Crumble_Robotics_Competition_2016_Reglamento_Velocistas.pdf)
- Cosmobot, Robocampeones, Robomaticon y el Campeonato de España de Robótica: **no se localizó su reglamento oficial** (ver Gaps).

#### 1.6 Robotrace (All Japan Micromouse Contest, NTF, Japón)
- Reglamento vigente: **revisión del 1 jun 2024**. **Tiempo asignado 3 min, hasta 5 carreras**; cuenta la más corta — [ロボトレース競技規程 NTF](https://www.ntf.or.jp/?page_id=68); notas del All Japan (rev. ene-2024): "持ち時間3分／走行回数5回" — [NTF page_id=137](https://www.ntf.or.jp/?page_id=137). En concursos regionales (Este de Japón 2024) se usaron **3 min / 3 carreras** — [東日本支部 2024](https://sites.google.com/site/mouse3216east/%E3%83%88%E3%83%83%E3%83%97%E3%83%9A%E3%83%BC%E3%82%B8/%E5%9C%B0%E5%8C%BA%E5%A4%A7%E4%BC%9A/%E5%9C%B0%E5%8C%BA%E5%A4%A7%E4%BC%9A2024)
- Robot: **largo 25 cm, ancho 25 cm, alto 20 cm** como máximo. Autónomo. Un robot por operador — [NTF ロボトレース競技規定](https://www.ntf.or.jp/mouse/rt_kitei.html); [NTF EN rules](https://ntf.or.jp/mouse/rule/kitei_trace-EN.html)
- Curso: tablero de madera pintado de **negro mate**; **línea blanca de 1.9 cm** (cinta de vinilo). Tan plano como sea posible, pero **puede tener peralte de hasta 5° en partes** (texto de 2019). **Longitud total ≤ 60 m**. **Radio mínimo 10 cm** (desde 2010; en 2006 eran 15 cm). Distancia mínima entre puntos de cambio de curvatura: 10 cm. Se pueden encadenar arcos de distinta curvatura — [NTF EN rules](https://www.ntf.or.jp/mouse/rule/kitei_trace-EN.html); [kitei_trace_since2014-EN](https://www.ntf.or.jp/mouse/micromouse2017/kitei_trace_since2014-EN.html); [2006 rules](https://www.ntf.or.jp/archives/directory/en/game/27mmdata/27-rule-rt.html)
- **Cruces:** a **90° ± 5°**, con tramos rectos antes y después del cruce (en 2010: 25 cm rectos a cada lado del cruce) — [NTF rt_kitei](https://www.ntf.or.jp/mouse/rt_kitei.html); [2010 rules](https://www.ntf.or.jp/mouse/micromouse2010/rulerobotrace-EN.html)
- **Salida/meta:** en rectas; la **meta está 1 m detrás de la salida**. ≥ 25 cm de recta antes y después de las líneas de salida y meta (versiones antiguas: 10 cm). Zona de salida/meta: 20 cm a cada lado. Puertas (gates) de **40 cm de ancho × 25 cm de alto** — [NTF EN rules](https://www.ntf.or.jp/mouse/rule/kitei_trace-EN.html); [NTF page_id=948](https://www.ntf.or.jp/?page_id=948)
- **Marcadores:** los de salida y meta van a la **derecha** de la línea según el sentido de marcha. Los **marcadores de curva (corner markers)** van a la **izquierda** en cada punto de cambio de curvatura. Las reglas de marcadores de curva se revisaron en 2008 — [NTF page_id=948](https://www.ntf.or.jp/?page_id=948); [熱田の森 guía](https://www.denpa.ac.jp/course/robot/upload/20191220/guide24.pdf)
- **Cronometraje:** desde el sensor de salida hasta el de meta. Solo cuenta si todo el robot cruza la meta, y debe **detenerse solo dentro de la zona de salida/meta al menos 2 s** — [NTF page_id=948](https://www.ntf.or.jp/?page_id=948)
- **Succión:** una versión del reglamento NTF decía "no se debe equipar mecanismo de succión para aumentar la adherencia" (接地力を増すための吸引機構を装備してはならない), con 3 carreras. **En el texto vigente (2024) no se encontró esa cláusula** — [NTF rt_kitei](https://www.ntf.or.jp/mouse/rt_kitei.html). Un blog afirma que se prohibieron los ventiladores de succión en 2011 por seguridad — [micromouseonline 2011](https://micromouseonline.com/2011/11/21/all-japan-micromouse-2011-finals/) (fuente única)
- Histórico 2010: no se permite cambiar baterías durante la competición de Robotrace — [NTF 2011 notice](https://ntf.or.jp/mouse/micromouse2011/rulerobotrace-EN.html)
- Desde 2018 se abolieron las preliminares: el All Japan corre la Robotrace como evento único — [NTF 2018](https://ntf.or.jp/mouse/micromouse2018/index_EN.html)

#### 1.7 RoboCore (Brasil): Seguidor de Linha y Line Chaser
- "Seguidor de Linha", rev. **03/09/2024**: superficie de una o más **mantas de goma negras**; **línea blanca de 19 ± 1 mm** de rectas y arcos; **la línea puede cruzarse**; va de una marca de salida a una de llegada, y la **meta está 1 m detrás de la salida**. Longitud máx. **60 m (Pro)** y **20 m (Junior)** — [RoboCore Regras Seguidor de Linha 2024](https://robocore-eventos.s3.sa-east-1.amazonaws.com/public/Regras+-+Seguidor+de+Linha.pdf); adoptado en [IFTO Chamada 11/2025](https://www.ifto.edu.br/ifto/reitoria/pro-reitorias/propi/editais/editais-1/chamada-publica-11-2025-desafio-robotica-jice/chamada-publica-11-2025-desafio-robotica-jice)
- Robot: **≤ 250 mm largo, 250 mm ancho, 200 mm alto**; no puede cambiar de dimensiones durante la carrera — [IFTO 2025](https://www.ifto.edu.br/ifto/reitoria/pro-reitorias/propi/editais/editais-1/chamada-publica-11-2025-desafio-robotica-jice/chamada-publica-11-2025-desafio-robotica-jice); [IFBA (basado en RoboCore)](https://portal.ifba.edu.br/conquista/noticias-2/1deg-competicao-baiana-de-veiculos-autonomos-em-escala-e-2deg-mostra-e-competicao-de-robotica/Regrasseguidordelinha.pdf)
- Un reglamento derivado de RoboCore **prohíbe cualquier mecanismo de succión**. El cronometraje va del sensor de salida al de llegada — [IFBA Regras](https://portal.ifba.edu.br/conquista/noticias-2/1deg-competicao-baiana-de-veiculos-autonomos-em-escala-e-2deg-mostra-e-competicao-de-robotica/Regrasseguidordelinha.pdf) (verificar en la versión oficial 2024)
- **Line Chaser** (rev. 12/12/2023): línea blanca de 19 ± 1 mm sobre manta de goma. 250 mm rectos antes y después de los puntos de salida. Radio de arco ≥ 100 mm — [RoboCore Line Chaser Rules](https://robocore-eventos.s3.sa-east-1.amazonaws.com/public/RoboCore_Line_Chaser_Rules.pdf); variante "Perseguidor de Linha" — [Copa Pinhão](https://copapinhao.com.br/regras/RegrasPerseguidor.pdf)
- Versión antigua (2009): línea negra sobre blanco — [RoboCore 2009](https://www.robocore.net/upload/attachments/robocore__regras_seguidor_de_linha_988.pdf)

#### 1.8 Robochallenge (Bucarest, Rumanía)
- Line Follower: línea negra de **15 mm** sobre rectángulo blanco. La línea pasa a **≥ 15 cm** del borde de la arena (medido desde el centro). Se permiten zigzags y horquillas; tramos adyacentes a ≥ 15 cm entre centros. Si pierde la línea, reinicia desde la salida. Elegibilidad contradictoria entre versiones (graduados de secundaria vs. > 18 años) — [robochallenge.ro line-follower](https://robochallenge.ro/regulation/line-follower); [bfrz.ro histórico](http://bfrz.ro/en/regulations/view/id/28)
- Line Follower Enhanced: línea continua más **línea discontinua**, **obstáculo (ladrillo)** y **puente**. Hueco de línea de **100 mm**; hay que rodear el ladrillo — [line-follower-enhanced](https://robochallenge.ro/regulation/line-follower-enhanced)
- **Line Follower Turbo:** **EDF obligatorio**, verificado en inspección poniendo el robot **boca abajo** con el EDF encendido. Robot en marco sin fondo de **250 × 250 mm**, **≤ 1000 g**. Línea negra de **15 mm**, con **loops** continuos sin intersecciones. **Radio mínimo de curva 75 mm**. Ángulo agudo mínimo **70°** (una página derivada dice 90°). **Máx. 3:00 min**; si pierde la línea por segunda vez recibe 3:00 — [robochallenge.ro line-follower-turbo](https://robochallenge.ro/regulation/line-follower-turbo); [noticia nueva categoría](https://robochallenge.ro/news/robochallenge-new-challenge-line-follower-turbo); [Relativity Challenge (inspirado)](https://challenge.relativity.ro/regulation/line-follower-turbo)
- Line Follower Kids: < 18 años, sin dispositivos externos de ayuda — [line-follower-kids](https://robochallenge.ro/regulation/line-follower-kids)
- Categoría afín: Line Follower Drag Race — [RoboTEC](https://robotec.ligaac.ro/challenge/line-follower-drag-race)

#### 1.9 Robotic Day (Praga, Chequia)
- 2024 (v2024/1): robot máx. **32 cm × 32 cm de sección** (ancho × alto), **largo libre**. Altura ≥ 4 cm sobre el suelo, porque el detector de la puerta de cronometraje está a **4 cm** de la pista (se recomienda más alto). **Interruptor de emergencia** visible arriba. Espacio para pegatina de **10 × 7 cm**. Diámetro mínimo de curva **10 cm**. Clasificación por tiempo de salida a meta — [Robotic Day 2024 Line Follower EN](https://robotickyden.cz/2024/rules/2024-Line_Follower-ENv1.pdf); [2022 CZ](http://robotickyden.cz/2022/rules/2022-Line_Follower-CZv1.pdf)
- Línea negra de **≈ 1.5 cm** (2018/2022). Hueco de hasta **20 cm** posible. Si pasa de 3 min o sale de la arena, el juez termina el intento. Tras perder la línea debe volver sin acortar camino — [Robotic Day 2018 EN](http://roboticday.org/2018/rules/2018-Line_Follower-ENv1.pdf); [2022 CZ](http://robotickyden.cz/2022/rules/2022-Line_Follower-CZv1.pdf). La versión inglesa prevalece sobre la checa — [Pravidla 2024](https://robotickyden.cz/2024/souteze/pravidla/)
- Otros checos: UTB Robogames, pista **280 × 200 cm**, línea **15 mm**, radio mínimo **10 cm**, intento ≤ 3 min. Si recupera la línea sin acortar, vale; si acorta, es inválido — [robogames.utb.cz](https://robogames.utb.cz/pravidla/). JedoBot 2024 — [Line_Followers_Rules_2024](https://robotikahrave.cz/wp-content/uploads/2023/10/Line_Followers_Rules_2024.pdf)

#### 1.10 Istrobot (Bratislava, Eslovaquia)
- Hay categoría Linefollower (velocidad) y "Stopár", con trazado desconocido de antemano, cortes de línea y ladrillos; la pista se puede imprimir en A0 para practicar — [ISTROBOT '25](https://robotika.sk/contest/2023/). **No se obtuvieron cifras del reglamento de velocidad** (ver Gaps).

#### 1.11 Turquía: MEB Uluslararası Robot Yarışması
- **Hızlı Çizgi İzleyen (2026, V1):** pista de **1560 mm** de ancho en **dekota negra mate de 5 mm**. **Carril por robot de 390 mm**. El robot debe caber en caja de prueba de **250 × 250 × 60 mm**. **No se considera el peso** — [6_hizli_cizgi_izleyen_V1.pdf (2026)](https://robot.meb.gov.tr/yukleme/Robot2026/6_hizli_cizgi_izleyen_V1.pdf). Una página antigua del sitio da 1500 mm y carriles de 300 mm — [robot.meb.gov.tr pist](https://robot.meb.gov.tr/hizlicizgiizleyen/pist)
- **Temel Seviye (básico, 2026):** camino de **720 mm** de ancho; líneas de **20 ± 2 mm** de **folio blanco mate**; robot ≤ 220 mm (el resto del límite no se leyó) — [1_cizgi_izleyen_temel_seviye_v1.pdf](https://robot.meb.gov.tr/yukleme/Robot2026/1_cizgi_izleyen_temel_seviye_v1.pdf). Según un tercero: ≤ 220 × 180 mm y ≤ 500 g — [robotzade](https://www.robotzade.com/blog/icerik/meb-robot-yarismasi)
- Existen además Line Follower Drag y Line Follower Junior (2025) — [6_Line_Follower_Drag.pdf](https://robot.meb.gov.tr/yukleme/Robot2025/6_Line_Follower_Drag.pdf); [1_Line_follower_Junior.pdf](https://robot.meb.gov.tr/yukleme/Robot2025/1_Line_follower_Junior.pdf); e İleri Seviye (avanzado) regional — [ROBOSAM Samsun 2026](https://samsunarge.meb.gov.tr/meb_iys_dosyalar/2026_01/6977573faa01f149576843_%C4%B0leri_Seviye_%C3%87izgi_%C4%B0zleyen.pdf)

#### 1.12 IEEE (TU/e Eindhoven) y otros IEEE
- Existen "IEEE Linefollower Competition Rules" v1.1 (abr-2024) y v1.3 (dic-2024) de IEEE Student Branch TU/e — [v1.3](https://ieee.tue.nl/wp-content/uploads/2024/12/IEEE__Linefollwer_Competition_Rules_v1_3.pdf); [v1.1](https://ieee.tue.nl/wp-content/uploads/2024/04/IEEE__Linefollwer_Competition_Rules_v1_1.pdf). **No se pudo leer su contenido.**
- México (IEEE Veracruz / UV 2025 y 2026): reglamentos de seguidor de línea; uno usa línea de 2 cm ± 5 % y otro de 5 cm ± 5 % — [UV 2025](https://www.uv.mx/veracruz/uv-ca501/files/2025/04/Reglamento_Seguidor_de_Linea_2025.pdf); [UV 2026](https://www.uv.mx/veracruz/uv-ca501/files/2026/05/Reglamento_Seguidor_de_Linea_20226.pdf)

#### 1.13 Colombia / Latinoamérica (Runibot, Robotic People, RoboMatrix, Ecuador)
- **Robotic People League, Velocista PRO, v202301:** mesa(s) rectangular(es) de **fondo negro con línea blanca**, línea de **1.5 cm (± 0.5 cm)**, **radio interno mínimo 12 cm**, distancia mínima entre líneas **18 cm** — [UTB / RPF 202301](https://www.utb.edu.co/wp-content/uploads/2023/10/3.-Seguidor-Velocista-PRO-UTBot-RPF.pdf). Categorías separadas: **Velocista PRO sin turbina** (prohibida la succión) y **con turbina** — [roboticpeople.com/cat-racer](https://roboticpeople.com/cat-racer)
- Robotic People Fest 2018: si pierde la pista en el **primer metro**, vuelve a la zona de arranque con **penalización de 30 cm** detrás de la línea de inicio — [UMNG RPF 2018](https://mecatronica.umng.edu.co/seminario/docs/5-Seguidor-Velocista.pdf)
- Runibot (Bogotá), velocista turbinado: fondo blanco, línea negra de **18 mm**. Reglamentos derivados: radio > 10 cm, 15 cm entre carriles. Una versión describe pista de 30 cm de ancho, sin bifurcaciones ni cruces y con **pendientes de hasta 20°** — [U. América tesis](https://repository.uamerica.edu.co/server/api/core/bitstreams/6aa9f685-c5aa-4fb7-b5f2-6f5161238c14/content); [Unicentro Yopal 2024](https://www.unicentroyopal.com.co/wp-content/uploads/2024/04/REGLAMENTO-OFICIAL-TORNEO-DE-ROBOTICA.pdf); [RoboMatrix 2018](http://robomatrix.org/wp-content/uploads/2016/08/ReglamentoSeguidordeLinea.pdf)
- Pascual Bravo (Medellín) 2024: robot ≤ 30 cm largo × 20 cm ancho, sin límite de alto. Prohibido el control o la calibración inalámbrica durante la carrera (RC, Bluetooth, Wi-Fi, IR). En la categoría sin turbina, la turbina debe ir apagada, con descalificación si se activa — [Robot_Velocista.pdf](https://expotecnologica.pascualbravo.edu.co/wp-content/uploads/2024/10/Robot_Velocista.pdf)
- ETITC (Bogotá): carreras cronometradas de máx. 2 min — [etitc reglamentovelocista](https://etitc.edu.co/archives/reglamentovelocista.pdf)
- Ecuador, COPOL CRC 2024: seguidor de línea de velocidad **con y sin turbina** y **persecución**. Cinta negra sobre fondo blanco, 3 min máx. por robot, 3 oportunidades — [COPOL CRC2024](https://www.copol.edu.ec/pdf/crc2024/categorias_es/15_16_17_18_Seguidor_Li%CC%81nea_con_y_sin_turbina_persecucio%CC%81n.pdf); [COPOL Steel Challenge](https://www.copol.edu.ec/pdf/steel-challenge/es/13_Seguidor_Linea_Velocidad.pdf)

#### 1.14 México (referencia local)
- IPN (TRyTA 2019): "Seguidor clásico **con turbina**"; turbina permitida, pero el robot no debe tener partes móviles antes de la señal de salida — [tryta.ipn.mx](https://www.tryta.ipn.mx/2019seguidor%20clasico%20con%20turbina.pdf)
- UTCH 2025: turbina de succión **solo en la categoría Universitaria** — [UTCH Reglamento-Seguidor 2025](https://www.utch.edu.mx/wp-content/uploads/2025/09/Reglamento-Seguidor.pdf)
- BUAP (SIRO): fondo negro con línea blanca de ~2 cm ± 5 %; curvas de 90° o más, cruces y bifurcaciones; robot ≤ 25 × 30 cm sin límite de alto — [siro.cs.buap.mx](https://siro.cs.buap.mx/GDD/docs/seguidor_de_lineas.pdf)
- ICTI Michoacán (2021): robot 250 × 200 mm, ≤ 3 kg — [ICTI Michoacán](https://icti.michoacan.gob.mx/wp-content/uploads/2022/11/B_Carrera-de-Seguidores-De-Linea.pdf)
- ROBOTECPA 2026 (Pánuco): categoría PRO con turbina como "componente especializado para altas velocidades" — [ROBOTECPA 2026](https://robotecpa.com/wp-content/uploads/2026/03/ROBOTECPA-2026-SEGUIDOR-DE-LINEA.pdf)
- Prepa 14 UdeG tiene un reglamento de seguidor de línea velocista (antecedente local en la UdeG) — [prepa14.sems.udg.mx](http://prepa14.sems.udg.mx/sites/default/files/adjuntos/reglamento_seguidor_de_linea_velocista.pdf)

#### 1.15 Otros de referencia
- UKMARS line follower: línea blanca de 19 mm sobre negro, radio mínimo 100 mm (formato estilo Robotrace) — [UKMARS challenges](https://registration.ukmars.org/challenges)
- Robofinist (Rusia), Line Follower v4.2 (2015) — [robofinist](https://robofinist.org/files/16095/filename/line_follower_4_2_2_en-3.pdf)
- WRG 2023 PLT Senior: línea de ≈ 18–25 mm — [WRG2023](https://wrgrobotgames.com/download/rule/WRG2023-PLT-SeniorRule_EN.pdf); WIRC 2026 Line Tracer (Indonesia): 2 cm ± 10 % — [WIRC 2026](http://wirc.or.id/wp-content/uploads/2026/05/WIRC-2026_Line-Tracer.pdf)
- TSI Riga (Letonia): polígono de 3060 × 1530 mm, línea de 15 mm, centro de línea ≥ 20 cm del borde — [robotic.tsi.lv](https://robotic.tsi.lv/robotic/rules/linefollower)

### Inferences
- Para un reglamento universitario de "nivel medio-alto" hay dos plantillas limpias. (a) **Estilo OSHWDem**: línea negra de 20 mm, radio ≥ 40 cm, 2 intentos × 3 vueltas, robot A4 × 130 mm × 2 kg. Favorece la velocidad pura y es fácil de fabricar. (b) **Estilo Robotrace/RoboCore**: línea blanca de 19 mm sobre negro, radio ≥ 10 cm, marcadores laterales, cruces a 90°, ≤ 60 m, 3 min/5 carreras. Premia el mapeo y la optimización.
- La "persecución" OSHWDem (dos carriles a 20 cm, salidas opuestas, mejor de 3) es la referencia más documentada para un formato cara a cara.

### Gaps
- No se pudo leer el texto completo de: RobotChallenge (sitio oficial), Robotex 2026, IEEE TU/e v1.3, NTF 2024 en inglés, Robolid 2026, Istrobot, Robotic Day 2024 (ancho de línea), RoboCore 2024 (intentos/succión). Motivo: bloqueo de red en el entorno; solo hubo fragmentos del buscador.
- No se encontraron reglamentos oficiales de **Cosmobot, Robocampeones, Robomaticon, Campeonato de España de Robótica, CER, ni de las competencias de Argentina/Perú**.
- No se encontraron reglamentos de **Robo-Tracer Taiwán/Singapur/Malasia** (sí existe Robotrace japonés; en el buscador no apareció la versión taiwanesa).
- No se encontraron las **dimensiones exactas de los marcadores** de Robotrace (largo/ancho/distancia a la línea). Un dato de 80 × 19 mm a 40 mm del centro corresponde a otra competencia japonesa (no Robotrace) — [熱田の森 guía](https://www.denpa.ac.jp/course/robot/upload/20191220/guide24.pdf).

---

## 2. Especificaciones de pista (comparativa)

### Takeaway
Hay dos convenciones de línea: **15 mm negra sobre blanco** (RobotChallenge, Robotex, Robochallenge, checos) y **19–20 mm** (19 mm blanca sobre negro en Robotrace/RoboCore/UKMARS; 20 mm negra en OSHWDem y en Robotex LEGO; 18 mm en Runibot). El radio mínimo varía de **0** (Robotex, esquinas vivas) y **7.5 cm** (Robochallenge Turbo) a **10 cm** (Robotrace, RoboCore, checos), **12 cm** (Robotic People) y **40 cm** (OSHWDem).

### Cited Findings
| Competición (año) | Superficie / línea | Ancho línea | Radio mín. | Longitud / campo | Cruces / extras | Fuente |
|---|---|---|---|---|---|---|
| RobotChallenge LF | blanco / negra | 15 mm | no obtenido (se permiten giros cerrados) | campo 2.8 × 4.5 m | sin intersecciones; tramos paralelos ≥ 15 cm | [RC PDF](https://www.robotchallenge.org.cn/doc/en/RC-LineFollower.pdf) |
| RobotChallenge LF Enhanced | idem | 15 mm | — | — | hueco 10 cm (no en curva), ladrillo ≈ 25 × 12 × 6.5 cm, balancín ≥ 50 cm, eje < 12 cm | [RC PDF](https://www.robotchallenge.org.cn/doc/en/RC-LineFollower.pdf) |
| Robotex LF (2025/26) | blanco / tinta negra | 15 mm (LEGO 20 mm) | 0 | — | 25 cm libres a cada lado salvo en cruces | [Robotex 2026](https://robotex.international/wp-content/uploads/2026/02/Line-following-ENG-1.pdf) |
| Robotex Enhanced (2026) | idem | 15 mm | — | — | esquinas de 90°, intersecciones, cortes, balancines, colinas; retomar línea ≤ 30 cm tras obstáculo | [Robotex Enh. 2026](https://robotex.international/wp-content/uploads/2026/02/Line-Following-Enhanced-ENG-1.pdf) |
| RoboGames | — / negra | ≈ ½" (12.7 mm) | — | "111 × 2448 cm" (dudoso) | tramos adyacentes ≥ 15 cm | [RoboGames](https://robogames.net/rules/line-following.php) |
| OSHWDem velocistas (Rev. 2, 2018) | lona blanca / negra | 20 mm | 40 cm | 8–10 m, cerrado | — | [OSHWDem](https://rules.oshwdem.org/velocistas_es) |
| OSHWDem persecución (Rev. 1, 2019) | dos carriles | 20 ± 2 mm | 40 ± 2 cm | cerrado | carriles a 20 ± 1 cm entre centros; cambio de carril permitido | [OSHWDem persec.](https://rules.oshwdem.org/persecucion_velocistas_es) |
| Robotrace NTF (rev. 2024) | madera negro mate / blanca | 19 mm | 10 cm | ≤ 60 m | cruces 90° ± 5°; peralte ≤ 5°; meta 1 m detrás de salida; marcadores salida/meta a la derecha y de curva a la izquierda | [NTF](https://www.ntf.or.jp/mouse/rt_kitei.html) |
| RoboCore Seguidor (2024) | manta de goma negra / blanca | 19 ± 1 mm | 100 mm (doc. derivado/Line Chaser) | ≤ 60 m Pro, ≤ 20 m Junior | la línea puede cruzarse; meta 1 m detrás | [RoboCore 2024](https://robocore-eventos.s3.sa-east-1.amazonaws.com/public/Regras+-+Seguidor+de+Linha.pdf) |
| Robochallenge LF | blanco / negra | 15 mm | — | borde ≥ 15 cm | tramos adyacentes ≥ 15 cm | [RO LF](https://robochallenge.ro/regulation/line-follower) |
| Robochallenge Turbo | blanco / negra | 15 mm | 75 mm | — | loops sin intersecciones; ángulo agudo mín. 70° | [RO Turbo](https://robochallenge.ro/regulation/line-follower-turbo) |
| Robotic Day (2018–24) | blanco / negra | ≈ 15 mm | diámetro 10 cm | — | hueco ≤ 20 cm; puerta de cronometraje con detector a 4 cm | [Robotic Day 2024](https://robotickyden.cz/2024/rules/2024-Line_Follower-ENv1.pdf) |
| MEB Hızlı Çizgi (2026) | dekota negra mate 5 mm | — | — | ancho 1560 mm, carriles de 390 mm | carriles paralelos | [MEB 2026](https://robot.meb.gov.tr/yukleme/Robot2026/6_hizli_cizgi_izleyen_V1.pdf) |
| MEB Temel (2026) | — / folio blanco mate | 20 ± 2 mm | — | camino de 720 mm | — | [MEB Temel](https://robot.meb.gov.tr/yukleme/Robot2026/1_cizgi_izleyen_temel_seviye_v1.pdf) |
| Robotic People PRO (2023) | negro / blanca | 15 ± 5 mm | 12 cm interno | — | líneas a ≥ 18 cm | [RPF 202301](https://www.utb.edu.co/wp-content/uploads/2023/10/3.-Seguidor-Velocista-PRO-UTBot-RPF.pdf) |
| Runibot (velocista turbinado) | blanco / negra | 18 mm | > 10 cm (derivados) | — | pendientes hasta 20° (una versión); sin cruces | [U. América](https://repository.uamerica.edu.co/server/api/core/bitstreams/6aa9f685-c5aa-4fb7-b5f2-6f5161238c14/content) |
| UKMARS | negro / blanca | 19 mm | 100 mm | — | — | [UKMARS](https://registration.ukmars.org/challenges) |
| Robolid 2024 | — | — | — | circuito de 4 × 6 m | — | [UVa](https://comunicacion.uva.es/en/detalle/Cerca-de-80-personas-participan-en-las-jornadas-de-robotica-Robolid-2024/) |

- Robotrace exige ≥ 25 cm de recta antes y después de salida/meta. Zona de salida/meta ± 20 cm; puertas de 40 × 25 cm — [NTF EN](https://www.ntf.or.jp/mouse/rule/kitei_trace-EN.html)

### Inferences
- **Pistas modulares:** ningún reglamento encontrado (OSHWDem incluido) describe "pistas modulares" ni losetas estándar. OSHWDem usa **lona** impresa, Robotrace **tableros de madera pintados con cinta**, RoboCore **mantas de goma** y MEB **dekota de 5 mm**.
- Si el CUCEI quiere admitir turbinas, el sustrato importa. Lona o vinilo sobre suelo da mal sellado; los tableros rígidos lisos (MDF lacado, dekota) favorecen la succión y la repetibilidad.

### Gaps
- No se hallaron especificaciones de **pistas modulares** (Cosmobot/OSHWDem "pistas modulares" mencionadas en la consulta). No se confirmó su existencia como estándar.
- No se hallaron datos de rampas para velocistas puros, salvo Runibot (20°, una sola fuente) y el peralte de 5° de Robotrace.

---

## 3. Restricciones del robot

### Takeaway
Límites típicos: **25 × 25 cm** (Robotrace, RoboCore, Robotex, Robochallenge Turbo, MEB), **30 × 30 cm / 3 kg** (RobotChallenge y variantes Enhanced) y **30 × 20 × 13 cm / 2 kg** (OSHWDem persecución; A4 × 13 cm en velocistas). La succión está **prohibida** en algunos (versión NTF antigua, derivados de RoboCore, categorías "sin turbina"), **permitida** en otros (OSHWDem persecución) y **obligatoria** en Robochallenge Turbo.

### Cited Findings
- RobotChallenge LF: 30 × 30 cm, ≤ 3 kg, autonomía total tras la salida — [RC PDF](https://www.robotchallenge.org.cn/doc/en/RC-LineFollower.pdf)
- Robotex LF: 25 × 25 × 25 cm, ≤ 1 kg; Enhanced: 30 × 30 × 30 cm, ≤ 3 kg — [Robotex LF](https://robotex.international/line-following/); [Robotex Enhanced 2026](https://robotex.international/wp-content/uploads/2026/02/Line-Following-Enhanced-ENG-1.pdf)
- RoboGames: 25 × 25 × 7 cm, ≤ 500 g — [RoboGames](https://robogames.net/rules/line-following.php)
- OSHWDem velocistas: < 2000 g, huella ≤ A4, altura ≤ 130 mm. Sin reprogramar firmware durante la competición; calibración en sitio permitida — [OSHWDem](https://rules.oshwdem.org/velocistas_es)
- OSHWDem persecución: 30 × 20 × 13 cm, ≤ 2 kg, cajón de verificación; turbinas permitidas; control y alimentación integrados — [OSHWDem persec.](https://rules.oshwdem.org/persecucion_velocistas_es)
- Robotrace NTF: 25 × 25 × 20 cm (L × A × H). Una versión prohíbe el "mecanismo de succión para aumentar adherencia"; no se halló en el texto 2024. No se permite cambiar baterías (2010) — [NTF rt_kitei](https://www.ntf.or.jp/mouse/rt_kitei.html); [NTF 2011](https://ntf.or.jp/mouse/micromouse2011/rulerobotrace-EN.html)
- Robotrace 2010: sensores de tipo no infrarrojo, con eje óptico horizontal a ≈ 1 cm de la superficie (texto ambiguo del extracto) — [NTF 2010](https://ntf.or.jp/mouse/micromouse2010/rulerobotrace-EN.html)
- RoboCore: 250 × 250 × 200 mm, dimensiones fijas durante la carrera; succión prohibida en un derivado — [IFTO 2025](https://www.ifto.edu.br/ifto/reitoria/pro-reitorias/propi/editais/editais-1/chamada-publica-11-2025-desafio-robotica-jice/chamada-publica-11-2025-desafio-robotica-jice); [IFBA](https://portal.ifba.edu.br/conquista/noticias-2/1deg-competicao-baiana-de-veiculos-autonomos-em-escala-e-2deg-mostra-e-competicao-de-robotica/Regrasseguidordelinha.pdf)
- Robochallenge Turbo: marco de 250 × 250 mm, ≤ 1000 g, EDF obligatorio (prueba boca abajo) — [RO Turbo](https://robochallenge.ro/regulation/line-follower-turbo)
- Robochallenge Kids: sin dispositivos externos de ayuda — [RO Kids](https://robochallenge.ro/regulation/line-follower-kids)
- Robotic Day 2024: sección de 32 × 32 cm, largo libre, ≥ 4 cm de alto, interruptor de emergencia arriba, espacio de 10 × 7 cm para pegatina — [Robotic Day 2024](https://robotickyden.cz/2024/rules/2024-Line_Follower-ENv1.pdf)
- MEB Hızlı (2026): caja de 250 × 250 × 60 mm, sin límite de peso — [MEB 2026](https://robot.meb.gov.tr/yukleme/Robot2026/6_hizli_cizgi_izleyen_V1.pdf)
- Colombia: Pascual Bravo, 30 × 20 cm sin límite de alto, prohibido todo control inalámbrico (RC, BT, Wi-Fi, IR) y la calibración inalámbrica en carrera; en categoría sin turbina debe ir apagada, con descalificación si se activa — [Pascual Bravo 2024](https://expotecnologica.pascualbravo.edu.co/wp-content/uploads/2024/10/Robot_Velocista.pdf). Robotic People: sin turbina = "no puede utilizar turbina de succión a la pista" — [roboticpeople](https://roboticpeople.com/cat-racer)
- España (resumen IEEE Uniovi 2012): 20 × 30 cm, 15 cm de alto; arranque por cordón de 50 cm — [ieeesb-uniovi](http://ieeesb-uniovi.es/noticias/2012/03/reglamentacion-velocistas-rastreadores/)
- Robolid 2026: 5 s estático tras la activación — [amuva](https://amuva.eii.uva.es/competiciones/competition)
- OSHWDem: ensuciar o dañar la pista puede llevar a descalificación tras advertencia — [OSHWDem persec.](https://rules.oshwdem.org/persecucion_velocistas_es)
- IPN 2019 (con turbina): sin partes móviles antes de la señal de salida — [IPN](https://www.tryta.ipn.mx/2019seguidor%20clasico%20con%20turbina.pdf)

### Inferences
- Para que una categoría "con turbina" sea verificable, conviene copiar la prueba de Robochallenge Turbo (robot boca abajo con el EDF encendido) o una prueba de despegue/adherencia. Además hay que definir "succión": turbina centrífuga, EDF, faldones.
- **Neumáticos adhesivos:** no apareció ninguna regla explícita sobre neumáticos pegajosos o adhesivos. La única restricción relacionada es "no ensuciar/dañar la pista" (OSHWDem).

### Gaps
- No se encontraron reglas explícitas sobre **neumáticos adhesivos/siliconas pegajosas**, ni regulación de **comunicación inalámbrica unidireccional** (telemetría) en las competencias internacionales principales. Solo apareció en reglamentos colombianos.
- No se confirmó si la NTF 2024 mantiene la prohibición de succión.

---

## 4. Formato de carrera (intentos, tiempos, puntuación, eliminatorias)

### Takeaway
El formato dominante es la **contrarreloj al mejor de N intentos**: RobotChallenge 3 intentos/3 min; Robotex 2 intentos/2 min por vuelta; OSHWDem 2 × 3 vueltas; Robotrace 3 min/5 carreras; Robochallenge Turbo 3 min. **Cara a cara** solo aparece en la persecución de OSHWDem (clasificación de 2 × 1 vuelta y luego al mejor de 3, salidas opuestas) y en los carriles paralelos MEB/drag. Robotrace añade parar en la zona de meta ≥ 2 s.

### Cited Findings
- RobotChallenge: 3 rondas, cuenta la mejor; ≤ 3 min por intento; DNF = 03:00:01; salirse de la línea invalida el intento — [RC PDF](https://www.robotchallenge.org.cn/doc/en/RC-LineFollower.pdf)
- Robotex (Cyprus, derivado): 2 intentos no consecutivos, con ajustes entre ellos; arranque ≤ 3 s tras la orden; vuelta máx. 2 min; DNF — [CY ROB LF](https://robotex.org.cy/assets/files/Regulations/Regulations%20in%20English/CY%20ROB-Rules-LINE%20FOLLOWING(English).pdf); Robotex Int'l 2025/26: fuera de pista ≤ 3 s permitido — [Robotex 2026](https://robotex.international/wp-content/uploads/2026/02/Line-following-ENG-1.pdf)
- OSHWDem velocistas: 2 intentos de 3 vueltas, cuenta el menor; el cronómetro arranca con el primer movimiento — [OSHWDem](https://rules.oshwdem.org/velocistas_es)
- OSHWDem persecución: clasificación de 2 intentos de 1 vuelta (sensor en salida/meta); eliminatorias al mejor de 3; salidas opuestas; arranque 5 s después de activar; elección de carril; salirse no anula — [OSHWDem persec.](https://rules.oshwdem.org/persecucion_velocistas_es)
- Robotrace: 3 min / hasta 5 carreras (2024); tiempo del sensor de salida al de meta; parada automática ≥ 2 s en la zona de salida/meta; un solo evento sin preliminares desde 2018 — [NTF](https://www.ntf.or.jp/?page_id=68); [NTF ?page_id=948](https://www.ntf.or.jp/?page_id=948); [NTF 2018](https://ntf.or.jp/mouse/micromouse2018/index_EN.html)
- Ejemplo real Robotrace 2023: 5 carreras = 19.700 s (1.ª, exploración), 5.166 s, 2 retiros, 4.846 s. Muestra la estrategia de mapear primero y luego optimizar — [NTF All Japan 2023 resultados](https://www.ntf.or.jp/alljapan2023/%E5%A4%A7%E4%BC%9A%E7%B5%90%E6%9E%9C/); [TechRT68](https://www.ntf.or.jp/mouse/micromouse2023/Robot/AllJapan/TechRT68.html)
- Robochallenge LF: si pierde la línea, reinicia desde la salida. Turbo: 3:00 máx.; perder la línea por 2.ª vez = 3:00 — [RO LF](https://robochallenge.ro/regulation/line-follower); [RO Turbo](https://robochallenge.ro/regulation/line-follower-turbo)
- Robotic Day: > 3 min o salirse de la arena = fin del intento; debe volver a la línea sin acortar camino; la clasificación es salida→meta con puerta de cronometraje — [Robotic Day 2022](http://robotickyden.cz/2022/rules/2022-Line_Follower-CZv1.pdf); [2024](https://robotickyden.cz/2024/rules/2024-Line_Follower-ENv1.pdf)
- UTB Robogames (CZ): recuperar la línea sin acortar vale; acortar invalida; ≤ 3 min — [robogames.utb.cz](https://robogames.utb.cz/pravidla/)
- Colombia: perder la pista en el primer metro = volver a salir con penalización de 30 cm (RPF 2018); ETITC ≤ 2 min por carrera; otros formatos, 3 intentos × 3 vueltas con descalificación al perder la línea 2 veces — [UMNG](https://mecatronica.umng.edu.co/seminario/docs/5-Seguidor-Velocista.pdf); [ETITC](https://etitc.edu.co/archives/reglamentovelocista.pdf); [academia.edu 2018](https://www.academia.edu/40563055/Actualizada_18_noviembre_2018_Reglamento_Seguidor_de_L%C3%ADnea_Velocista)
- Homologación: RobotChallenge exige inspección previa con contenedor de medida; OSHWDem usa cajón de verificación; Robochallenge Turbo comprueba el EDF — fuentes arriba.
- Pista conocida o desconocida: Istrobot "Stopár" usa trazado desconocido de antemano — [ISTROBOT](https://robotika.sk/contest/2023/). OSHWDem permite aprender el circuito de forma autónoma — [OSHWDem](https://rules.oshwdem.org/velocistas_es).

### Inferences
- Robotrace se basa en el aprendizaje: la 1.ª carrera es lenta para mapear, y las siguientes son 3–4 veces más rápidas. Un formato con 5 carreras en 3 min lo incentiva; un formato de 2 intentos × 3 vueltas consecutivas (OSHWDem) lo permite dentro de un mismo intento.
- Para un torneo universitario cara a cara, la persecución OSHWDem ofrece una mecánica probada: clasificación por tiempo, siembra del cuadro y eliminatorias al mejor de 3.

### Gaps
- No se obtuvieron detalles de **tiempo de calibración**, **regla de reinicio/reparación** ni **si la pista se revela el día del evento** para RobotChallenge, Robotex u OSHWDem.
- No se obtuvo el formato de eliminación (cuadros) de RobotChallenge ni de Robotex (solo existe la referencia a semifinal/"Best of the Best" en Robotex Cyprus).

---

## 5. Rendimiento: tiempos ganadores, velocidades y tendencia de turbinas (2018–2026)

### Takeaway
Hay pocos datos verificados. Robotrace All Japan: **4.846 s (2023)** y **4.489 s (2024)**, frente a 17.997 s en 2013, una mejora enorme pero en pistas distintas. Las velocidades medias citadas para velocistas de élite sin turbina rondan los **3–4 m/s**, y con turbina un fabricante autodeclara **4.85 m/s**. No se halló un "récord mundial" oficial.

### Cited Findings
- Robotrace All Japan 2024 (45.º): ganó Akihiro Fujisawa con **APOLLON, 4.489 s** (único en 4 s) — [NTF MM2024 records](https://www.ntf.or.jp/mouse/micromouse2024/AllJapan/recode.html)
- Robotrace All Japan 2023 (44.º): ganó Fujisawa con **Aegis2024, 4.846 s** (carreras: 19.700 / 5.166 / R / R / 4.846) — [NTF 2023 resultados](https://www.ntf.or.jp/alljapan2023/%E5%A4%A7%E4%BC%9A%E7%B5%90%E6%9E%9C/)
- Robotrace 2013: ganó Cartis03 (Hirai), **17.997 s**, con ≈ 5 s de ventaja — [micromouseonline 2013](https://micromouseonline.com/2013/11/27/japan-micromouse-contest-2013/)
- Robotex Cyprus "Best of the Best" LF: mejor adulto EANTAS III, **13.753 s** (año no indicado); semifinales LEGO de 16 a 23 s — [Robotex Cyprus final](https://robotex.org.cy/el/results/show/profile/best-of-the-best/challenge/1/levelgroup/ALL)
- OSHWDem 2014: Turrabot completó el recorrido en ~12 s. Ganadores de 2017: Pumatrón, Pimenton Bot, MK6. Persecución 2019: FujitoraBot, Pumatrón, MK6 — [OSHWDem](https://www.oshwdem.org/page/2/); [Competiciones 2017](https://www.oshwdem.org/competiciones-2017/)
- Referencias de velocidad (no oficiales): video con 11.2 m en 3.572 s = **3.13 m/s de media** — [YouTube](https://www.youtube.com/watch?v=hXYSwcCTHSE). "Thunderstorm" (2013) ganó con 3.1 m/s de media — [Arduino Forum](https://forum.arduino.cc/t/44-8km-h-straight-line-following-robot/383167). Guía de diseño: las competencias mundiales "rondan los 4 m/s en el mejor de los casos" — [Rachingeniería 2020](https://rachingenieria.com/2020/07/16/10_tips_diseno_velocistas/). Tesis: 2.23 m/s de punta en un circuito con radio de 10 cm — [ESPOL FPGA](https://www.dspace.espol.edu.ec/bitstream/123456789/31112/1/Dise%C3%B1o%20e%20Implementaci%C3%B3n%20de%20un%20Robot%20Velocista%20de%20Competencia%20sobre%20Plataforma%20FPGA.pdf)
- Turbina: el fabricante del Photon Turbo V3 declara **≈ 650 g de downforce** con turbina centrífuga y cita **4.85 m/s** — [APEX ROBOTICS](https://00gus.github.io/APEX-ROBOTICS/) (autodeclarado)
- Tendencia: (a) categorías "con/sin turbina" separadas en Colombia (Robotic People, Pascual Bravo), Ecuador (COPOL 2024) y México (UTCH 2025, IPN, ROBOTECPA 2026); (b) Robochallenge creó **Line Follower Turbo** con EDF **obligatorio**; (c) OSHWDem persecución permite turbinas; (d) NTF prohibió la succión en algún momento (≈ 2011 según blog) — fuentes en secciones 1 y 3; [RO news Turbo](https://robochallenge.ro/news/robochallenge-new-challenge-line-follower-turbo)

### Inferences
- Robotrace 2024 en 4.489 s: si el circuito tuviera ~40–60 m (máx. 60 m), la media sería > 9 m/s, lo cual es improbable. Lo más probable es que el curso sea más corto. **No usar sin la longitud real del curso.**
- La tendencia 2018–2026 es institucionalizar la turbina en categorías separadas, en lugar de prohibirla o permitirla sin más.

### Gaps
- No se encontraron tiempos ganadores oficiales de RobotChallenge, Robotex International, Robochallenge RO, Robotic Day, Istrobot ni OSHWDem recientes, ni la longitud del curso Robotrace 2023/2024 para calcular m/s.
- No hay datos verificados de "récord mundial" de velocista.

---

## 6. Diferencias entre categorías: clásico/rastreador vs velocista vs Robotrace

### Takeaway
- **Velocista:** circuito cerrado sin decisiones, radios grandes (OSHWDem 40 cm) y velocidad pura; a veces en persecución.
- **Siguelíneas clásico / rastreador / Enhanced:** cruces, bifurcaciones, cortes, obstáculos y balancines; radios cerrados o 0; se premia la robustez (Robotex/RobotChallenge Enhanced, BUAP).
- **Robotrace:** circuito abierto de salida a meta con cruces a 90° y **marcadores laterales** que codifican la geometría. Se permite y se incentiva **memorizar/mapear** en varias carreras dentro de 3 min.

### Cited Findings
- OSHWDem separa "velocistas" (circuito cerrado, radio ≥ 40 cm) del "seguelinhas" (siguelíneas) — [rules.oshwdem.org](https://rules.oshwdem.org/); [velocistas](https://rules.oshwdem.org/velocistas_es); [seguelinhas](https://rules.oshwdem.org/seguelinhas_es)
- El rastreador/Enhanced incluye esquinas de 90°, intersecciones, cortes, balancines y colinas (Robotex), o hueco de 10 cm, ladrillo y balancín (RobotChallenge) — [Robotex Enhanced](https://robotex.international/joonejargimine-takistusega/); [RC PDF](https://www.robotchallenge.org.cn/doc/en/RC-LineFollower.pdf)
- El IEEE SB Uniovi agrupa "Velocistas/Rastreadores" como dos pruebas de los campeonatos españoles — [ieeesb-uniovi](http://ieeesb-uniovi.es/noticias/2012/03/reglamentacion-velocistas-rastreadores/)
- Robotrace: marcadores de curva a la izquierda y de salida/meta a la derecha; cruces a 90°; varias carreras en 3 min; la mejor cuenta. El patrón de resultados (19.7 s → 4.8 s) muestra la estrategia de mapeo — [NTF](https://www.ntf.or.jp/?page_id=948); [NTF 2023](https://www.ntf.or.jp/alljapan2023/%E5%A4%A7%E4%BC%9A%E7%B5%90%E6%9E%9C/)
- RoboCore adoptó el modelo Robotrace (línea blanca de 19 mm, cruces, meta 1 m detrás) para su "Seguidor de Linha" — [RoboCore 2024](https://robocore-eventos.s3.sa-east-1.amazonaws.com/public/Regras+-+Seguidor+de+Linha.pdf)
- "Drag" (recta pura en carriles) existe como categoría aparte en MEB y RoboTEC — [MEB Drag 2025](https://robot.meb.gov.tr/yukleme/Robot2025/6_Line_Follower_Drag.pdf); [RoboTEC](https://robotec.ligaac.ro/challenge/line-follower-drag-race)

### Inferences
- Para el CUCEI, una estructura con tres categorías cubre los tres perfiles:
  1. **Velocista sin turbina**: base OSHWDem o RobotChallenge.
  2. **Velocista con turbina / persecución**: base OSHWDem persecución o Robochallenge Turbo.
  3. **Robotrace**: base NTF/RoboCore.

  Esta estructura reproduce lo que ya hacen Colombia, Ecuador y Rumanía.

### Gaps
- No se obtuvo el reglamento completo de "rastreadores" españoles (decisiones en bifurcaciones con marcas) para detallar la señalización de bifurcaciones.
