# Hardware de robots siguelíneas de velocidad (velocistas), del principiante a nivel mundial

> Notas de investigación para el redactor del reporte. Todas las afirmaciones llevan URL. Lo que no pude verificar está en "Gaps".
> **Limitación importante de esta sesión:** la red de la sesión solo permitió leer páginas completas de github.com. Los siguientes hosts fueron bloqueados al intentar abrirlos (sus datos vienen solo de fragmentos del buscador y deben verificarse): pololu.com, hackaday.io, oprobots.org, hyperlinerobotics.com, techgeeks.store, repositorio.unibague.edu.co, mikaeltulldahl.se, ak-rcroom.com, masa-t.hateblo.jp, garberas.com, underbirdworks.blogspot.com. Para abrirlos hay que permitirlos en la configuración de red de la sesión.
> No encontré enlaces de YouTube verificables para las construcciones citadas; ver Gaps.

---

## 1. Sensores de línea (QTR, QTRX, arreglos propios, cantidad, separación, altura, analógico vs RC, multiplexado, luz ambiente, lookahead, sensores laterales de marcas)

### Takeaway
El estándar de entrada es el Pololu QTR-8A/8RC (8 sensores a 9.525 mm, 3 mm de distancia óptima); el nivel medio usa 12–16 sensores analógicos (QTR-MD-16A/QTRX-MD-16A, JSumo XLine 16, o arreglos propios con KTIR0711S/QRE1113); el nivel top usa 16–24+ sensores analógicos (QRE1113 o ITR8307) leídos por multiplexores CD4051 hacia el ADC de un STM32, más 2–4 sensores laterales para marcas de Robotrace.

### Cited Findings
**Pololu QTR-8A / QTR-8RC (beginner)**
- QTR-8A y QTR-8RC: tarjeta de 2.95" × 0.5", 3.3–5.0 V, ~100 mA; QTR-8A da salida analógica (voltaje) y QTR-8RC salida digital leída como tiempo de descarga (pulso RC) — [Pololu QTR-8A/8RC User's Guide](https://www.pololu.com/docs/0J12/1)
- Distancia óptima de sensado 0.125" (3 mm); máximo recomendado 0.25" (6 mm) para QTR-8A y 0.375" (9.5 mm) para QTR-8RC; separación entre sensores 0.375" (9.525 mm) — [Pololu docs 0J12](https://www.pololu.com/docs/0J12/1)
- Precio QTR-8A en Pololu: US$12.95 por unidad (instantánea con banner de Black Friday; verificar). QTR-8RC: US$9.95 en página archivada de 2016; Core Electronics lo lista en AU$21.80 — [Pololu #960](https://www.pololu.com/product/960), [Pololu #961](https://www.pololu.com/product/961), [Core Electronics](https://core-electronics.com.au/qtr-8rc-reflectance-sensor-array.html.md)
- QTR-8A con 8 pares LED IR/fototransistor y salida analógica por canal (ficha en español de RobotShop) — [RobotShop ES](https://www.robotshop.com/es/products/pololu-qtr-8a-infrared-sensor-array)

**Pololu QTR-MD / QTRX / HD (mid-level)**
- QTR-MD-16A (#4256): 16 canales, paso 8 mm, 125.0 × 16.5 × 2.5 mm, 2.9–5.5 V, 30 mA por LED, 250 mA máximo de la tarjeta, rango óptimo 5 mm — [Pololu #4256 specs](https://www.pololu.com/product/4256/specs)
- QTRX-MD-16A (#4456): 16 canales, paso 8 mm, 125.0 × 16.5 × 3.0 mm, 7.5 g, rango máximo 50 mm, óptimo 10 mm, 3.5 mA por LED, 34 mA máx., 940 nm — [Pololu #4456 specs](https://www.pololu.com/product/4456/specs)
- Las series HD usan paso de 4 mm; ejemplo QTRX-HD-15A: 15 sensores a 4 mm, 61.0 × 20.0 × 3.0 mm — [Pololu HD arrays](https://www.pololu.com/product/4415)
- (Las fuentes del buscador difieren un poco sobre el rango óptimo del QTR-MD-16A; revisar el diagrama de la página de producto.) — [Pololu #4256](https://www.pololu.com/product/4256)

**JSumo XLine 16 (mid-level, popular en Turquía/Rumania)**
- 16 sensores separados 7 mm, 5 V, 240 mA total; US$19.50 (V1) y US$22.80 (V2 con salida digital y analógica) en RobotShop; dimensiones contradictorias entre listados (117.8 × 23 mm vs 138.75 × 36.75 mm) — [RobotShop XLine 16](https://www.robotshop.com/products/jsumo-xline-16-sensor-array-board), [RobotShop XLine 16 V2](https://www.robotshop.com/products/xline-16-line-sensor-board-v2-digital-analog-output)
- El proyecto chileno RobotRacers 2026 usa XLine 16 V2 a 5 V y nota que hay que diseñar cambio de nivel lógico hacia la ESP32-S3 (3.3 V) — [GitHub Robotica-UDD/robotRacers2026](https://github.com/Robotica-UDD/robotRacers2026)

**Arreglos propios (KTIR0711S, QRE1113, ITR8307)**
- Kwark (Polonia, STM32F722): 12 × KTIR0711S leídos por canales ADC del MCU, con 12 LEDs indicadores — [GitHub konrad1s/LineFollower-Kwark](https://github.com/konrad1s/LineFollower-Kwark)
- GreenNight (Forbot, Polonia): 15 × KTIR0711S en arco + 2 adelantados a los lados — [Forbot GreenNight](https://forbot.pl/forum/topic/3471-greennight/)
- Impact (Polonia): 14 KTIR0711S analógicos con STM32F103RBT6 — [elektroda.com Impact](https://www.elektroda.com/rtvforum/topic2325660.html)
- Robot del SKN Inżynierii Mechatronicznej: 19 × KTIR0711S con STM32F103 — [par.pl](https://www.par.pl/Forum-mlodych/Studenckie-Kolo-Naukowe-Inzynierii-Mechatronicznej/line-follower-autonomiczny-robot-sledzacy-trase)
- FujitoraBot (OPRobots, España): 16 × QRE1113 — [GitHub OPRobots/FujitoraBot](https://github.com/OPRobots/FujitoraBot)
- FujitoraBot2: 24 sensores IR multiplexados 3 × 8:1 — [GitHub OPRobots/FujitoraBot2](https://github.com/OPRobots/FujitoraBot2)
- DragonBot2 (OPRobots, Robotracer): 24 × ITR8307 a través de 3 × CD4051B + 4 × ITR8307 laterales para marcas de Robotrace — [GitHub OPRobots/DragonBot2](https://github.com/OPRobots/DragonBot2)
- Semreh (Portugal, Hackaday): 8 × QRE1113 + ADC externo MCP3008 con ESP32-WROOM — [Hackaday.io Semreh](https://hackaday.io/project/202208-semreh-advanced-line-follower-robot) (solo fragmento del buscador)
- HyperLine V3 (Rumania, campeón InfoMatrix World Final): arreglo propio de 16 sensores — [GitHub HyperLine V3](https://github.com/andreipopescufilimon/HyperLine-Robotics-Line-Follower-V3)
- JSUMO_LF (RoboChallenge 2024): Pololu QTR16A con adaptador multiplexor — [GitHub line-follower-robochallenge-2024](https://github.com/andreipopescufilimon/line-follower-robochallenge-2024)

**Altura y luz ambiente**
- Recomendaciones de altura van de 3–5 mm (arreglos de reflectancia) a 5–15 mm (módulos tipo TCRT5000); la luz solar satura los receptores IR; soluciones: cubiertas (shrouds), receptores modulados (TSOP) que rechazan luz DC, y calibrar con la iluminación real — resumen de búsqueda sobre [Cobra/Studica](https://www.studica.com/studica-robotics-brand/cobra-line-follower-sensor), [VEX forum](https://www.vexforum.com/t/line-follower/12338), [ResearchGate: Optical Line Recognition Sensors](https://www.researchgate.net/publication/328793372_Optical_Line_Recognition_Sensors_for_Line_Follower)
- DragonBot2 incluye un receptor IR TSSP77038TR (38 kHz) pero para control remoto RC5, no para los sensores de línea — [GitHub DragonBot2](https://github.com/OPRobots/DragonBot2)

**Marcas laterales (Robotrace)**
- Reglas NTF (Japón): marcas de inicio/meta a la derecha de la línea (meta 1 m detrás del inicio) y marcas de curvatura a la izquierda donde cambia la curvatura — [NTF Robotrace rules (EN)](https://ntf.or.jp/mouse/rule/kitei_trace-EN.html)
- Reglas IEEE TU/e: línea de 19 mm; marcas de 19 × 40 mm a 40 mm de la pista — [IEEE TU/e rules v1.3](https://ieee.tue.nl/wp-content/uploads/2024/12/IEEE__Linefollwer_Competition_Rules_v1_3.pdf)
- En reglamentos hispanos (ROBOLID 2026, UVa): línea negra de 2 ± 0.5 cm, margen blanco mínimo de 13 ± 0.5 cm por lado — [AMUVA competiciones](https://amuva.eii.uva.es/competiciones/competition)

### Inferences
- La separación de sensores debe ser ≤ ancho de línea (19–20 mm) para que siempre haya ≥2 sensores sobre la línea y se pueda interpolar la posición: 9.5 mm (QTR-8), 8 mm (MD), 7 mm (XLine) y 4 mm (HD) cumplen.
- Con 8 sensores a 9.5 mm el ancho útil es ~67 mm; con 16 a 8 mm ~120 mm. Más ancho = recuperar la línea en curvas cerradas a alta velocidad.
- La lectura RC (QTR-8RC) es lenta (se espera la descarga, hasta ~1–3 ms en blanco/negro según timeout); para lazos de 1 kHz+ conviene analógico + ADC con DMA. (Inferencia basada en el principio RC descrito por Pololu; el tiempo exacto depende del timeout configurado.)
- Recomendación base para el repositorio: QTR-MD-16A o QTRX-MD-16A (16 canales analógicos) o un arreglo propio de 16 × QRE1113/ITR8307 con 2 × CD4051 o un MCU con ≥16 entradas ADC.

### Gaps
- No encontré mediciones públicas de longitud óptima del brazo "lookahead" ni de compromisos de inercia; ningún resultado lo cuantificó.
- No encontré velocistas top que usen IR modulado (pulsado/sincrónico) para los sensores de línea; es posible que se haga en firmware (leer con LED apagado y encendido y restar) pero no lo pude citar.
- Precios actuales de QTR-MD-16A/QTRX-MD-16A no aparecieron en los resultados.

---

## 2. Microcontroladores (ATmega328P, Baby Orangutan, ESP32, STM32, RP2040, Teensy, dsPIC)

### Takeaway
Los principiantes usan Arduino Nano/ATmega328P o Baby Orangutan; los robots polacos/españoles de nivel medio y alto usan STM32 (F103 → F405/F722); en Japón también Renesas RX (RX66T). ESP32 aparece en equipos nuevos por el Bluetooth/Wi-Fi integrado, pero su ADC es poco lineal y requiere calibración.

### Cited Findings
- Baby Orangutan B-328 + QTR-8A + 2 × micro metal gearmotor 10:1 + ruedas Pololu 32 × 7 mm + ball caster de 3/8" + regulador boost: configuración típica de principiante/intermedio en el foro de Pololu — [Pololu Forum: Line follower with Baby Orangutan + QTR-8A](https://forum.pololu.com/t/line-follower-with-baby-orangutan-qtr-8a/1884)
- STM32F103C8T6 (Blue Pill) en el robot "Bolt" de 69 g (Forbot) — [Forbot Bolt](https://forbot.pl/forum/index.php?app=forums&controller=topic&id=8828&module=forums)
- STM32F103RBT6 en Impact (EDF, 105 g) — [elektroda.com](https://www.elektroda.com/rtvforum/topic2325660.html)
- STM32F722 (Cortex-M7, 216 MHz) en Kwark — [GitHub Kwark](https://github.com/konrad1s/LineFollower-Kwark)
- STM32F405RGT6 (168 MHz, Cortex-M4F) en FujitoraBot, FujitoraBot2 (lazo de control a 1000 Hz con TIM5, encoders en TIM3/TIM4) y DragonBot2 — [FujitoraBot](https://github.com/OPRobots/FujitoraBot), [FujitoraBot2](https://github.com/OPRobots/FujitoraBot2), [DragonBot2](https://github.com/OPRobots/DragonBot2)
- STM32F446RE con encoders de cuadratura por hardware y PWM a 20 kHz en un proyecto de GitHub — [GitHub ShubhamJain17r/STM32-Line-Follower-Robot](https://github.com/ShubhamJain17r/STM32-Line-Follower-Robot)
- STM32F103RET6 + TB6612FNG + Bluetooth + giroscopio, KiCad, licencia MIT — [GitHub enkhbold470/enkhtrace](https://github.com/enkhbold470/enkhtrace)
- Renesas RX66T en APOLLON 2025 (ganador de Robotrace Japón) — [ak-rcroom Robotrace 2025](http://ak-rcroom.com/sakuhin/robotrace/robotrace_2025/robotrace_2025/) (fragmento de buscador)
- ESP32-S3-WROOM-1 en RobotRacers 2026; ESP32-WROOM + MCP3008 en Semreh; ESP32 en un equipo de RoboChallenge 2024 — [robotRacers2026](https://github.com/Robotica-UDD/robotRacers2026), [Semreh](https://hackaday.io/project/202208-semreh-advanced-line-follower-robot), [esp32-line-follower](https://github.com/dandominicstaicu/esp32-line-follower)
- RP2040 (125 MHz, 264 KB RAM, 16 MB flash) en el Pololu 3pi+ 2040 — [Pololu 3pi+ 2040 #5000](https://www.pololu.com/product/5000)
- ADC ESP32: DNL ±7 LSB, INL ±12 LSB, requiere calibración y evitar los extremos del rango; con Wi-Fi activo la tasa práctica cae mucho — [Espressif ESP-FAQ ADC](https://docs.espressif.com/projects/esp-faq/en/latest/software-framework/peripherals/adc.html), [Espressif blog ADC performance](https://developer.espressif.com/blog/2025/08/adc-performance/), [Makerfabs](https://makerfabs.com/blog/post/cautions-in-using-esp32-adc-makerfabs-2)
- Comparativa de ADC: RP2040 es el más lineal de RP2040/ESP32/ATmega — [Hackaday ADC-off](https://hackaday.com/2024/03/07/rp2040-esp32-and-an-atmega-have-an-adc-off)
- JSumo XMotion (placa basada en Arduino) usada como controlador en HyperLine V3 y JSUMO_LF — [HyperLine V3](https://github.com/andreipopescufilimon/HyperLine-Robotics-Line-Follower-V3)
- El equipo CASE dañó su primera placa STM32 cuando el voltaje de batería llegó al pin VB; revisar el cableado de potencia — [GitHub CASE robotsm19-linefollower](https://github.com/caselabbet/robotsm19-linefollower)

### Inferences
- Recomendación para la plantilla: STM32 (F103 para costo, F4/G4 para rendimiento) por sus temporizadores con modo encoder por hardware, ADC multicanal con DMA y PWM avanzado; RP2040/RP2350 es alternativa barata con buen ADC pero solo 4 entradas ADC (requiere multiplexor). ESP32 sirve si la telemetría inalámbrica es prioritaria, preferiblemente con ADC externo (como Semreh con MCP3008).
- ATmega328P (Nano) es suficiente para PID básico con 8 sensores pero limitado por 8 canales ADC, 2 interrupciones externas y velocidad de ADC (~100 µs por conversión a reloj por defecto, dato de memoria; verificar en datasheet).

### Gaps
- No obtuve fuentes citables para las tasas de ADC de STM32F103 (1 Msps) y RP2040 (500 ksps); son de datasheet y deben verificarse.
- No encontré velocistas actuales con Teensy o dsPIC.

---

## 3. Motores (Pololu micro metal, coreless, N20, brushless, encoders, relación, ruedas)

### Takeaway
El caballo de batalla es el Pololu Micro Metal Gearmotor HPCB 6V 10:1 (3300 rpm, 1.5 A stall) a menudo sobrevoltado con 2S; los robots top migraron a coreless (Maxon ECX Speed, coreless 7.4 V tipo drone con piñón 5:1) o brushless de dron (1306 2700 KV) con ESC, más encoders magnéticos (AS5040/AS5145).

### Cited Findings
**Pololu Micro Metal Gearmotors**
- 10:1 HPCB 6V (#3061): 9.96:1, 3300 rpm sin carga, 0.15 A sin carga, 1.5 A stall, 0.17 kg·cm stall, 1.3 W máx., eficiencia máx. 33 % @ 6 V; Pololu recomienda corriente continua ≤ 25 % del stall — [Pololu #3061 specs](https://pololu.com/product/3061/specs)
- 10:1 HP 6V (escobillas de metal precioso): 1.6 A stall — [Pololu #999](https://www.pololu.com/product/999/specs)
- 5:1 HPCB 6V (#3060): 4.995:1, ~6500 rpm, 170 mA sin carga, 1.5 A stall, 0.09 kg·cm — [Pololu #3060 specs](https://www.pololu.com/product/3060/specs)
- 30:1 HPCB 6V (#3062): 29.86:1, 1100 rpm, 1.5 A stall, 0.45 kg·cm (HP 6V 30:1: 1000 rpm, 1.6 A) — [Pololu #3062 specs](https://www.pololu.com/product/3062/specs), [Pololu #3072 specs](https://pololu.com/product/3072/specs)
- 6V y 12V HPCB tienen el mismo rendimiento a su voltaje nominal; el 12V consume ~la mitad de corriente — [Pololu categoría 60](https://www.pololu.com/category/60/micro-metal-gearmotors)
- 5:1 HPCB 12V: ~6800 rpm, 100 mA sin carga, ~0.75 A stall (tabla mal extraída; verificar) — [Pololu #4788](https://www.pololu.com/product-info-merged/4788)
- 10:1 HPCB 12V con encoder 12 CPR: 3400 rpm, 80 mA sin carga — [RobotShop ES](https://www.robotshop.com/es/products/pololu-101-micro-metal-gearmotor-hpcb-12v-w-12-cpr-encoder-back-connector)
- Variantes con eje extendido y encoder magnético de 12 CPR (conector lateral o trasero) — [RobotShop ES 10:1 HPCB 6V c/ encoder](https://www.robotshop.com/es/products/micromotorreductor-metal-pololu-101-hpcb-6v-c-encoder-12-cpr-conector-lateral)
- Blog hispano: 10:1 da buen control, aceleración y frenado; ideal si el robot pesa > 60 g y/o la pista es pequeña y con muchas curvas — [Aprendiendo Fácil Electrónica](http://aprendiendofacilelectronica.blogspot.com/2014/12/robot-velocista-de-competencia.html)
- Kwark usa 2 × Pololu 10:1 HPCB 6V con 2S 7.4 V y encoders magnéticos AS5040 de 10 bits — [GitHub Kwark](https://github.com/konrad1s/LineFollower-Kwark)
- Tesis colombiana (ganador velocista Runibot 2018 y otros): Pololu 10:1 HP 6V + turbina QX 1611 EDF 30 mm + ESC 20 A — [Universidad de América](https://repository.uamerica.edu.co/bitstreams/6aa9f685-c5aa-4fb7-b5f2-6f5161238c14/download)
- Pololu 3pi+ Hyper Edition: 15:1 HPCB 6V, ~4 m/s; Pololu advierte que es muy difícil de controlar y puede dañarse en impactos — [Pololu #5000](https://www.pololu.com/product/5000)

**Motores JSumo ProFast (N20 de alto rendimiento)**
- XPULSE de JSumo: 2 × "Profast 3600 rpm" a 12.6 V (3S) — [JSumo XPULSE](https://www.jsumo.com/xpulse-advanced-line-follower-robot-assembled-16-sensored-with-start-stop-module-fan)
- RobotRacers 2026: 2 × ProFast 12 V / 5900 rpm, 1.2 A stall c/u — [robotRacers2026](https://github.com/Robotica-UDD/robotRacers2026)
- HyperLine V3 usa ProFast (filename sugiere 12 V 3600 rpm; no confirmado en texto) — [HyperLine V3](https://github.com/andreipopescufilimon/HyperLine-Robotics-Line-Follower-V3)

**Coreless y brushless (nivel top)**
- DragonBot2: 4 × coreless 7.4 V (2 por lado, "tetra"), piñón 8T a corona 40T (5:1), ruedas Ø≈23 mm (llanta PLA + espuma gruesa + piel de silicona), encoders AS5145B 12 bits (4096 cuentas/vuelta), drivers MP6615 — [GitHub DragonBot2](https://github.com/OPRobots/DragonBot2)
- FujitoraBot: 2 × brushless 1306 2700 KV con ESC 4-en-1 BLHeli 14 A, sistema "tetra" — [GitHub FujitoraBot](https://github.com/OPRobots/FujitoraBot)
- FujitoraBot2: brushless + ESC BLHeli por OneShot125 + 2 encoders magnéticos de cuadratura — [GitHub FujitoraBot2](https://github.com/OPRobots/FujitoraBot2); OPRobots publica una librería OneShot125 para Nano y STM32F103 — [GitHub OPRobots](https://github.com/oprobots)
- APOLLON 2025 (Japón): tracción Maxon ECX Speed 13M (según blog del autor; la ficha oficial de NTF dice ECX Speed 8M — conflicto), driver ROHM BD63003, LiPo 4S 300 mAh, 180 g, 6 m/s en recta, 20 m/s² de aceleración, 2 m/s en giro — [ak-rcroom 2025](http://ak-rcroom.com/sakuhin/robotrace/robotrace_2025/robotrace_2025/), [NTF MM2025 Hokushinetsu TechRT21](https://www.ntf.or.jp/mouse/micromouse2025/Robot/hokushinetsu/TechRT21.html)
- Robotracer japonés de 77.05 g con motores coreless 8520 (de dron) para tracción — [hayabusa0213 blog](https://hayabusa0213.hatenablog.com/entry/2023/12/12/235823) (fragmento)
- Faulhaber 1717 SR (~2.2 mNm) y 2224 SR (~6.8 mNm) son coreless de conmutación de metal precioso — [Faulhaber Technical Information](https://www.meditronik.com.pl/doc/plusik/en_technical_information.pdf)
- Maxon RE13 con reductora planetaria 67.5:1 (102 rpm) como ejemplo de coreless de hobby — [DC Motor Shop](https://dcmotorshop.com/product/maxon-dc-motor-re13-micro-13mm-coreless-planetary-gearbox-gear-motor/)
- Semreh: versiones previas con N20 Pololu 6 V 3000 rpm + reguladores — [Hackaday.io Semreh](https://hackaday.io/project/202208-semreh-advanced-line-follower-robot)
- Calculadora de velocidad de robot a partir de rpm y diámetro de rueda — [JSumo blog](https://blog.jsumo.com/motor-speed-to-robot-speed-calculator/)

### Inferences
- Velocidad lineal sin carga v = rpm × π × D / 60. Ejemplos (sin carga, a voltaje nominal): 10:1 HPCB 6V (3300 rpm) con rueda de 32 mm → 5.5 m/s; con 25 mm → 4.3 m/s. 30:1 (1100 rpm) con 32 mm → 1.8 m/s (sólo principiantes). 5:1 (6500 rpm) con 25 mm → 8.5 m/s (requiere mucha masa/agarre para no patinar y poco par). Bajo carga típica se obtiene ~70–80 % de esto.
- Sobrevoltar un motor de 6 V con 2S (7.4–8.4 V) aumenta rpm ~proporcionalmente (≈4100–4600 rpm para 10:1) pero acorta la vida de las escobillas; HPCB (carbón) tolera mejor que HP (metal precioso) — inferencia a partir de [Pololu categoría 60](https://www.pololu.com/category/60/micro-metal-gearmotors); cuantificar no fue posible.
- Para 2–5 m/s: 10:1 HPCB + 28–32 mm (2S) es el punto dulce; 5:1/coreless con 20–25 mm y succión para > 4 m/s.
- Los encoders de 12 CPR de Pololu en un 10:1 dan ~120 cuentas/vuelta de rueda (×4 = ~480 en cuadratura completa); los AS5145B dan 4096 directamente en el eje de motor/rueda.

### Gaps
- No encontré precios actuales en USD de los micro metal gearmotors ni de los encoders Pololu.
- No encontré curvas de vida útil HP vs HPCB a 7.4–8.4 V.
- No encontré velocistas documentados con Faulhaber 1717/2224 (solo datos del catálogo).

---

## 4. Drivers de motor (TB6612FNG, DRV8833, DRV8835, DRV8874/8876, MP6550, MOSFET)

### Takeaway
TB6612FNG es el estándar de principiante/medio (1 A continuo, 3 A pico por canal); para 2S–3S con motores de alta corriente se sube a DRV8874 (2.1 A continuo, ~6 A pico) o drivers con sensado de corriente (MP6615); los brushless usan ESC BLHeli.

### Cited Findings
- Pololu TB6612FNG carrier (#713): 1 A continuo por canal, 3 A pico, 2 A continuo con canales en paralelo — [Pololu #713 specs](https://pololu.com/product/713/specs)
- TB6612FNG IC: ~1.2 A continuo y 3.2 A pico por canal — [SparkFun TB6612FNG Hookup Guide](https://learn.sparkfun.com/tutorials/tb6612fng-hookup-guide/selecting-the-right-motor-driver-), [Robocraze](https://robocraze.com/blogs/post/drv8833-vs-l298n-vs-tb6612fng-motor-driver-comparison)
- DRV8833: 1.5 A/canal continuo, 2 A pico, 2.7–10.8 V (algunas placas solo 1.2 A) — [Robocraze](https://robocraze.com/blogs/post/drv8833-vs-l298n-vs-tb6612fng-motor-driver-comparison)
- DRV8874: 4.5–37 V, 6 A pico — [TI DRV8874](https://ti.com/product/DRV8874); carrier Pololu #4035: ~2.1 A continuo, límite de corriente por defecto (3.5 A o 4.4 A según la página) — [Pololu #4035](https://www.pololu.com/product/4035)
- Kwark combina canales del TB6612FNG en paralelo para más corriente — [GitHub Kwark](https://github.com/konrad1s/LineFollower-Kwark)
- Impact y Bolt (Polonia): TB6612 — [elektroda Impact](https://www.elektroda.com/rtvforum/topic2325660.html), [Forbot Bolt](https://forbot.pl/forum/index.php?app=forums&controller=topic&id=8828&module=forums)
- RobotRacers 2026: 2 × DRV8874PWPR (PH/EN), con módulos Pololu 4035 para pruebas; turbina con MOSFET de lado bajo (AO3400A candidato) + diodo de rueda libre — [robotRacers2026](https://github.com/Robotica-UDD/robotRacers2026)
- DragonBot2: 2 × MP6615 con sensado bidireccional de corriente integrado; MOSFET BUK9Q20-40H para la turbina — [DragonBot2](https://github.com/OPRobots/DragonBot2)
- APOLLON: ROHM BD63003 — [ak-rcroom 2025](http://ak-rcroom.com/sakuhin/robotrace/robotrace_2025/robotrace_2025/)
- ESC: BLHeli 4-en-1 14 A (FujitoraBot), BLHeli 30 A para EDF QX 30 mm (JSUMO_LF), ESC 20 A para QX 1611 — [FujitoraBot](https://github.com/OPRobots/FujitoraBot), [JSUMO_LF](https://github.com/andreipopescufilimon/line-follower-robochallenge-2024), [Univ. de América](https://repository.uamerica.edu.co/bitstreams/6aa9f685-c5aa-4fb7-b5f2-6f5161238c14/download)

### Inferences
- Con 10:1 HPCB a 8.4 V el stall sube a ~2 A por motor (escala con voltaje), superando el continuo del TB6612 en arranques/frenadas; DRV8874 o TB6612 en paralelo son más seguros para la versión "mid".
- Medición de corriente por motor (DRV8874 IPROPI, MP6615) permite limitar par para evitar patinar — útil para la ruta de mejora.

### Gaps
- No pude confirmar las cifras del DRV8835 (#2135) ni del MP6550.

---

## 5. Energía (LiPo 1S/2S/3S/4S, capacidad, reguladores, boost, seguridad)

### Takeaway
2S 7.4 V es el estándar con micro metal gearmotors de 6 V; los robots con turbina/brushless o motores de 12 V usan 3S (11.1–12.6 V) y los japoneses de punta hasta 4S; capacidades típicas de 300–450 mAh.

### Cited Findings
- Kwark: LiPo 7.4 V (2S) + LDO 3.3 V — [GitHub Kwark](https://github.com/konrad1s/LineFollower-Kwark)
- Robot SKN (par.pl): 2S 7.4 V, ~130 g, ~2.5 m/s promedio — [par.pl](https://www.par.pl/Forum-mlodych/Studenckie-Kolo-Naukowe-Inzynierii-Mechatronicznej/line-follower-autonomiczny-robot-sledzacy-trase)
- FujitoraBot: LiPo 3S 380 mAh — [FujitoraBot](https://github.com/OPRobots/FujitoraBot)
- FujitoraBot2: LiPo 2S/3S con detección automática (divisor ×3.8673) — [FujitoraBot2](https://github.com/OPRobots/FujitoraBot2)
- DragonBot2: 3S (11.1–12.6 V) armado con tres celdas 1S 300 mAh, JST-XH 4 pines, DC-DC CN3903 + LDO — [DragonBot2](https://github.com/OPRobots/DragonBot2)
- JSUMO_LF: 3S 450 mAh — [line-follower-robochallenge-2024](https://github.com/andreipopescufilimon/line-follower-robochallenge-2024)
- JSumo XPULSE: 12.6 V (3S) — [JSumo XPULSE](https://www.jsumo.com/xpulse-advanced-line-follower-robot-assembled-16-sensored-with-start-stop-module-fan)
- APOLLON 2025: LiPo 4S 300 mAh — [ak-rcroom 2025](http://ak-rcroom.com/sakuhin/robotrace/robotrace_2025/robotrace_2025/)
- RobotRacers 2026: 3S con rieles VBAT, 3V3_MAIN, 5V_SENSOR y FAN_V (buck dedicado para la turbina, ya que el motor no tolera 12.6 V directo) — [robotRacers2026](https://github.com/Robotica-UDD/robotRacers2026)
- Baby Orangutan + boost regulator en configuración de foro Pololu — [Pololu Forum](https://forum.pololu.com/t/line-follower-with-baby-orangutan-qtr-8a/1884)
- 3pi+ 2040: 4 × AAA (no incluidas) — [Pololu #5000](https://www.pololu.com/product/5000)

### Inferences
- Plantilla base: 2S 300–450 mAh, buck/LDO a 5 V (sensores) y 3.3 V (MCU), divisor para medir batería y corte por bajo voltaje (~3.3–3.5 V/celda); bolsa ignífuga para carga y almacenamiento a ~3.8 V/celda (prácticas generales de LiPo; no encontré una fuente específica de velocistas).
- Con turbina, un riel separado (buck o PWM de lado bajo) evita caídas de tensión que reseteen el MCU.

### Gaps
- No encontré fuentes específicas de velocistas sobre seguridad de LiPo ni mediciones de autonomía con turbina.

---

## 6. Ruedas, neumáticos y apoyos

### Takeaway
La silicona blanda (comercial JSumo/Sumozade, o colada en casa) es la norma; los top usan neumáticos de slot (Scaleauto Procomp), espuma + piel de silicona, o Mini-Z de Kyosho (20–60 Shore). Diámetros típicos 20–33 mm.

### Cited Findings
- FujitoraBot: ruedas Scaleauto Procomp 1 (neumáticos de slot car) — [FujitoraBot](https://github.com/OPRobots/FujitoraBot)
- DragonBot2: Ø≈23 mm, llanta PLA, capa gruesa de espuma, piel exterior de silicona — [DragonBot2](https://github.com/OPRobots/DragonBot2)
- HyperLine V3: ruedas de silicona propias, llantas y soportes de motor impresos en PLA-CF — [HyperLine V3](https://github.com/andreipopescufilimon/HyperLine-Robotics-Line-Follower-V3)
- JSumo Dark Silicone Wheel Set 33 mm (par) — [RobotShop](https://uk.robotshop.com/products/jsumo-dark-silicone-wheel-set-33mm-diameter-pair); Sumozade Bond silicona 30 × 23 mm y Linebond 25 mm, desarrolladas para minisumo y siguelíneas — [Sumozade Bond 30mm](https://sumozade.com/bond-silicone-wheel-set-30mm), [Sumozade Linebond 25mm](https://sumozade.com/linebond-silicone-wheel-set-25-mm)
- Kyosho Mini-Z 8.5 mm High Grip en 20, 30, 40, 50, 60 Shore (más blando = más agarre) — [HobbyEtc](https://store.hobbyetc.com/parts/view/172995), [RaceChoice 30 Shore](https://racechoice.com/kyosho-mini-z-8-5mm-high-grip-tire-set-4-30-shore)
- Ruedas Pololu de silicona encajan a presión en ejes D de 3 mm — [Pololu wheels](https://www.pololu.com/category/89/pololu-wheels-and-tracks)
- Configuración de foro: ruedas Pololu 32 × 7 mm + ball caster metálico de 3/8" — [Pololu Forum](https://forum.pololu.com/t/line-follower-with-baby-orangutan-qtr-8a/1884)
- Blog hispano: ruedas Banebots verdes (las más blandas); a más de 2 m/s hace falta agarre óptimo (sugiere ruedas de sumo) — [Aprendiendo Fácil Electrónica](http://aprendiendofacilelectronica.blogspot.com/2014/12/robot-velocista-de-competencia.html)
- Colado casero: silicona de ferretería + gotas de glicerina para fluidez y pintura acrílica para color — [Hackaday 2021](https://hackaday.com/2021/04/05/solid-tips-for-casting-colored-silicone-tires); guías en [Instructables: Casting Grippy Silicone Tyres](https://instructables.com/Casting-Grippy-Silicone-Tyres) y [Instructables: Grippy Hollow Silicone Tires](https://www.instructables.com/Grippy-Hollow-Silicone-Tires-for-Robots-and-RC); no usar vaselina como desmoldante con uretano/silicona — [Hackaday 2020](https://hackaday.com/2020/12/26/casting-skateboard-wheels-with-a-3d-printed-mold)
- Mold Star 31T (Shore 30A) sugerido para rodillos blandos — [FabAcademy Kannai](https://fabacademy.org/2025/labs/kannai/students/naoki-hayashi/assignments/week13/)
- Suckbot (Pololu blog): pulseras de silicona como neumáticos dieron más tracción que las ruedas inyectadas — [Pololu blog Suckbot](https://www.pololu.com/blog/491/nathans-line-following-robot-suckbot)

### Inferences
- El polvo en la pista reduce mucho el agarre de silicona; limpiar neumáticos con cinta adhesiva antes de cada corrida es práctica habitual (no verificado con fuente).
- Ball casters agregan fricción y pueden levantar el sensor; en robots con succión el faldón y skids de PTFE suelen reemplazarlos.

### Gaps
- No encontré mediciones de coeficiente de fricción de distintos compuestos sobre melamina/vinil de pista.

---

## 7. Chasis, peso, CG, distancia entre ejes, brazo de sensores

### Takeaway
El PCB-como-chasis es dominante en nivel medio/alto; pesos documentados van de 69 g (Bolt) a ~100–130 g (HyperLine, Impact, SKN) y 180–230 g (APOLLON con succión, GreenNight); más de ~300 g con EDF mal diseñado resulta contraproducente.

### Cited Findings
- Bolt (Forbot): 69 g, STM32F103C8T6, TB6612, KTIR0711 — [Forbot Bolt](https://forbot.pl/forum/index.php?app=forums&controller=topic&id=8828&module=forums)
- HyperLine V3: ~100 g sin EDF, dice alcanzar velocidades "comparables a un robot de 300 g con EDF"; ganó InfoMatrix World Final "por más de 2 s" — [HyperLine V3](https://github.com/andreipopescufilimon/HyperLine-Robotics-Line-Follower-V3)
- Impact: 105 g con EDF — [elektroda](https://www.elektroda.com/rtvforum/topic2325660.html)
- Robot SKN: ~130 g con turbina, 2.5 m/s promedio — [par.pl](https://www.par.pl/Forum-mlodych/Studenckie-Kolo-Naukowe-Inzynierii-Mechatronicznej/line-follower-autonomiczny-robot-sledzacy-trase)
- GreenNight: 230 g sin batería, 1.8 m/s promedio, motores son la barrera > 2 m/s — [Forbot GreenNight](https://forbot.pl/forum/topic/3471-greennight/)
- APOLLON 2025: 180 g — [ak-rcroom 2025](http://ak-rcroom.com/sakuhin/robotrace/robotrace_2025/robotrace_2025/)
- Robotracer japonés con ducted fan de 330 g: demasiado pesado, par insuficiente; la placa justo debajo bloqueaba el flujo y la ficha solo daba 80 g de empuje — [つぬがぶろぐ](http://robotore.blogspot.com/) (fragmento)
- Robotracer japonés de 77.05 g — [hayabusa0213](https://hayabusa0213.hatenablog.com/entry/2023/12/12/235823)
- 3pi+ 2040: 100 g sin baterías, Ø 9.7 cm — [Pololu #5000](https://www.pololu.com/product/5000)
- TechGeeks "Spirit": PCB-como-chasis, objetivo ~120 g — [TechGeeks Spirit PCB](https://techgeeks.store/spirit-pcb-cum-chassis) (fragmento, vendedor)
- FujitoraBot: chasis PCB con soportes de motor y ventilador en PA12 sinterizado (SLS) — [FujitoraBot](https://github.com/OPRobots/FujitoraBot)
- RobotRacers 2026: PCB de 4 capas con plano GND continuo — [robotRacers2026](https://github.com/Robotica-UDD/robotRacers2026)
- Dimensiones máximas en un reglamento argentino (UTN Paraná): 20 cm largo × 14 cm ancho × 10 cm alto, con categorías separadas por uso de turbina — [UTN Reglamento Carrera](https://gruporoboticaparana.utn.edu.ar/img/Reglamento%20Carrera.pdf)

### Inferences
- Objetivo de la plantilla base: 100–150 g con batería, PCB FR4 de 1.6 mm como chasis, CG bajo y cerca del eje de ruedas (para que la mayor parte del peso cargue sobre las ruedas motrices), brazo de sensores de ~60–120 mm (dato típico en fotos; sin fuente cuantitativa).

### Gaps
- No encontré estudios cuantitativos de longitud de brazo vs. estabilidad o de distancia entre ejes óptima.

---

## 8. Succión / downforce (EDF, ventilador centrífugo, 8520, faldón, ESC, efecto en velocidad)

### Takeaway
Dos familias: (a) EDF axial de 27–30 mm (QX-Motor QF1611 7000/14000 KV, ~200 g de empuje a 2S, ~19 A) usado como "turbina" en Latinoamérica/Polonia; (b) ventiladores centrífugos bajo el chasis con brushless 1104/1404 o coreless 8520/1020, preferidos por equipos top porque generan presión con menos corriente. El faldón es lo más importante (el autor de OPRobots lo estima en "80 % de la eficiencia"). Los robots japoneses top alcanzan 20 m/s² de aceleración (≈2 g), imposible sin succión.

### Cited Findings
**EDF (axial)**
- QX-Motor 30 mm EDF 6 palas con QF1611 14000 KV: motor Ø16.3 mm, 21.8 g, 2–4S, ESC 20 A; a 7.4 V: 19.3 A, 142.8 W, 215 g de empuje. Una fila a 11.1 V (11.2 A, 124 W, 220 g) puede pertenecer a la versión 7000 KV — no verificado — [racer.lt 14000KV](https://racer.lt/lt/catalog/item/qx-motor-30mm-6-blades-edf-unit-with-qf1611-14000kv-brushless-motor-7183.html), [racer.lt 7000KV](https://racer.lt/item/qx-motor-30mm-6-blades-edf-unit-with-qf1611-7000kv-brushless-motor-3331.html), [reach.dog](https://acceptance.reach.dog/shop/qx-motor/products/qx-motor-30mm-edf-ducted-fan-with-20a-esc-2s-3s-4s-for-miniature-model-aircraft)
- Vendedores latinoamericanos: EDF27, EDF30 y turbinas de 30 mm de 7000–14000 KV con ~200–230 g de empuje y ESC ≥ 12 A — [JA-Bots (Colombia) EDF 30 + ESC 20A](https://ja-bots.com/producto/turbina-edf-30-esc-20a/), [e-robots.com.mx 7000KV](https://e-robots.com.mx/producto/turbina-30mm-seguidor-de-linea-7000kv/), [e-robots.com.mx 14000KV](https://e-robots.com.mx/producto/turbina-30mm-seguidor-de-linea-14000kv/), [MercadoLibre CO EDF27](https://articulo.mercadolibre.com.co/MCO-551059851-turbina-edf-27-edf27-robotica-arduino-seguidor-velocista-_JM)
- Tesis Univ. de Ibagué: turbina típicamente al 70 % con ~50 g de empuje; la inestabilidad a alta velocidad motivó la succión — [Repositorio Unibagué](https://repositorio.unibague.edu.co/server/api/core/bitstreams/b36551a3-e1f1-48cc-959b-4e813f6019e4/content) (fragmento)
- JSUMO_LF (RoboChallenge 2024): EDF QX-Motor 30 mm + BLHeli 30 A + 3S 450 mAh; 6.º de 41 en Enhanced — [line-follower-robochallenge-2024](https://github.com/andreipopescufilimon/line-follower-robochallenge-2024)
- HyperLine Robotics: 1.º en Line Follower Enhanced Adult, RobotChallenge China 2026, con EDF — [HyperLine Robotics](https://hyperlinerobotics.com/competitions) (fragmento)
- Impact (Polonia): "napęd tunelowy EDF" presiona el robot en curvas; 2.3–2.5 m/s promedio, ~3 m/s máx. teórica — [Forbot Impact v2](https://forbot.pl/forum/topic/4897-impact-wersja-druga/)

**Centrífugo / brushless / coreless**
- OPRobots Centrifugal-Suction-Fan: brushless 1404 3500–4500 KV (≈28k–36k rpm a 2S); impulsor Ø≈38 mm, 6–8 palas a ~45° con ligera curvatura; Qmax = φ·R²·H·ω/2 (el radio exterior es lo que más pesa); agujero en chasis ≈28 mm (60–70 % del diámetro); prefieren brushless lento con palas inclinadas a coreless a ~52k rpm; faldón de cinta Scotch Magic doblada (5 tiras, 4–5 mm de adhesivo), punta en ángulo, tapar todos los agujeros; "La falda es sin lugar a dudas un 80 % de la eficiencia del sistema"; sin datos medidos de fuerza — [GitHub OPRobots/Centrifugal-Suction-Fan](https://github.com/OPRobots/Centrifugal-Suction-Fan)
- FujitoraBot: brushless 1104 4000 KV con ventilador centrífugo — [FujitoraBot](https://github.com/OPRobots/FujitoraBot); kit PX-01 de OPRobots con módulo centrífugo brushless 1104 — [PCBWay PX-01](https://www.pcbway.com/project/shareproject/PX_01_OPRobots_Linefollower_KIT_b15659f3.html)
- DragonBot2: 2 × coreless 7.4 V con doble ventilador centrífugo, MOSFET BUK9Q20-40H, sensor de presión BMP280 a bordo — [DragonBot2](https://github.com/OPRobots/DragonBot2)
- APOLLON 2025: succión con Maxon ECX Speed 8M (BLDC de rotor interno con sensores Hall), 6 m/s recta, 20 m/s² — [ak-rcroom 2025](http://ak-rcroom.com/sakuhin/robotrace/robotrace_2025/robotrace_2025/), [NTF TechRT21](https://www.ntf.or.jp/mouse/micromouse2025/Robot/hokushinetsu/TechRT21.html)
- Blog japonés: 2 turbofans aspirando ~500 g; con motor de escobillas "aspira pero no agarra" → el autor construyó un medidor de carga de succión — [ak-rcroom 2023](http://www.ak-rcroom.com/sakuhin/robotrace/robotrace_2023/) (fragmento)
- Semreh: 4 × brushless 1103 8000 KV "para aumentar downforce" (axiales); 1.º en Copa Pinhão y RoboChallenge (fecha inconsistente en la página) — [Hackaday.io Semreh](https://hackaday.io/project/202208-semreh-advanced-line-follower-robot)
- RobotRacers 2026: coreless 1020 (elegido sobre 8520) + impulsor centrífugo ~32 mm, recorte en PCB 33.5–34 mm, MOSFET de lado bajo + diodo, buck dedicado; nota que la fuerza depende de presión y fugas del faldón — [robotRacers2026](https://github.com/Robotica-UDD/robotRacers2026)
- 8520 coreless: 3.7–7.4 V, 35k–50k rpm sin carga, ~5 g, hasta 1.75 A — [Probots](https://probots.co.in/coreless-motor-for-micro-quadcopters-8520.html), [coreless-motor.com](https://coreless-motor.com/product/8520-coreless-brushed-motor/)
- TechGeeks (India, vendedor): kit con 8520 + impulsor centrífugo; "Mark 2" con impulsor de 30 mm afirma 600 g de downforce y N20 de 1500 rpm — cifras de marketing, sin prueba independiente — [TechGeeks blog](https://techgeeks.store/blogs/building-a-suction-line-follower), [Mark 2](https://techgeeks.store/mark-2-line-following-robot)
- Impulsor mini para siguelíneas imprimible — [Thingiverse 6483197](https://www.thingiverse.com/thing:6483197)

**¿Cuánto más rápido?**
- Suckbot (Pololu/LVBots 2015): ~300 g con batería, la succión máxima levantaba ~140 g; 31.8 s en 3 vueltas (~0.93 m/s); el autor cree que a esas velocidades el ventilador no hacía falta — [Pololu blog Suckbot](https://www.pololu.com/blog/491/nathans-line-following-robot-suckbot)
- Sin turbina: GreenNight 1.8 m/s promedio (230 g) vs. con EDF: Impact 2.3–2.5 m/s y SKN 2.5 m/s (130 g) — [Forbot GreenNight](https://forbot.pl/forum/topic/3471-greennight/), [Forbot Impact v2](https://forbot.pl/forum/topic/4897-impact-wersja-druga/), [par.pl](https://www.par.pl/Forum-mlodych/Studenckie-Kolo-Naukowe-Inzynierii-Mechatronicznej/line-follower-autonomiczny-robot-sledzacy-trase)
- Reglamento OSHWDem persecución: velocistas llegan a 3–4 m/s y se permiten turbinas — [OSHWDem rules](https://rules.oshwdem.org/persecucion_velocistas_es)
- Muchas competencias separan categorías con y sin turbina (p. ej., Robotic People "velocistas PRO con turbina"; Pascual Bravo prohíbe turbina encendida) — [Robotic People](https://roboticpeople.com/cat-racer), [Pascual Bravo](https://expotecnologica.pascualbravo.edu.co/wp-content/uploads/2024/10/Robot_Velocista.pdf)
- Libro: "Robot Velocista con y sin Turbina" (Correa & Menéndez) — [Amazon MX](https://www.amazon.com.mx/Robot-Velocista-sin-Turbina-electr%C3%B3nica-ebook/dp/B08H88T4PH)

### Inferences
- Física: la velocidad máxima en curva es v = √(μ·r·g·(1 + F_succión/(m·g))). Un robot de 150 g con 300 g de succión triplica la fuerza normal → ~1.73× velocidad en la misma curva y hasta ~3× aceleración/frenado limitado por tracción. Esto explica por qué APOLLON reporta 20 m/s² (≈2 g) con μ ~1.
- Los datos polacos sugieren ~+30–40 % de velocidad promedio con EDF en robots comparables (1.8 → 2.3–2.5 m/s), pero no es una comparación controlada (robots distintos).
- Un EDF axial "sopla" hacia arriba (empuje) y consume ~19 A a 2S: drena una 2S de 450 mAh en ~1.5 min a pleno; el centrífugo con faldón genera presión diferencial con mucha menos corriente. Para la ruta de mejora: empezar con centrífugo de 1104/1404 brushless o 8520/1020 coreless + faldón de cinta y medir con báscula de cocina (fuerza = lectura con robot invertido o empujando contra la báscula).
- Seguridad: impulsores a 30k–50k rpm requieren rejilla/contención y balanceo (RobotRacers 2026 lo lista como pendiente).

### Gaps
- No encontré una comparación controlada (mismo robot, misma pista) con y sin turbina.
- No encontré mediciones independientes de downforce vs. corriente para 8520/1020 + centrífugo.
- Precios de turbinas en e-robots.com.mx (MXN) no se pudieron leer (host bloqueado).

---

## 9. IMU, pantallas, telemetría, módulos de arranque

### Takeaway
Nivel medio-alto: Bluetooth serial (HC-05/JDY-31) o ESP32 para telemetría y ajuste de PID; IMU (MPU-6500, LSM6DSR) para mapeo de pista en Robotrace; módulo de arranque IR (estándar JSumo/minisumo o propio).

### Cited Findings
- Kwark: JDY-31 Bluetooth serial para app Qt (velocidad, error, sensores) y actualización de firmware OTA — [Kwark](https://github.com/konrad1s/LineFollower-Kwark)
- FujitoraBot2: MPU-6500 (±2000 dps, SPI) — [FujitoraBot2](https://github.com/OPRobots/FujitoraBot2)
- DragonBot2: LSM6DSR (833 Hz ODR), SRAM SPI 512 KB para registro, USB-C con ST-Link, LED RGB — [DragonBot2](https://github.com/OPRobots/DragonBot2)
- OPRobots IRStart: módulo de arranque IR con ATtiny13 + control con ESP32; TelemetryStudio: app Electron+React que sincroniza telemetría con video — [GitHub OPRobots](https://github.com/oprobots)
- JSumo start/stop module en JSUMO_LF y XPULSE — [line-follower-robochallenge-2024](https://github.com/andreipopescufilimon/line-follower-robochallenge-2024), [JSumo XPULSE](https://www.jsumo.com/xpulse-advanced-line-follower-robot-assembled-16-sensored-with-start-stop-module-fan)
- EnkhTrace: Bluetooth + giroscopio en placa STM32F103RET6 — [enkhtrace](https://github.com/enkhbold470/enkhtrace)

### Inferences
- Incluir en la plantilla un conector UART para HC-05/JDY-31 (o usar ESP32-C3 como coprocesador) y un footprint opcional de IMU SPI (LSM6DSx) facilita la ruta de mejora sin rediseño.

### Gaps
- No encontré datos de latencia/ancho de banda de telemetría usados por equipos.

---

## 10. Construcciones de referencia (BOM / specs)

### Takeaway
Hay buenos diseños abiertos en GitHub para todas las etapas: Kwark (2S, Pololu 10:1, 12 KTIR), FujitoraBot/FujitoraBot2/DragonBot2 (top con succión), HyperLine V3 (100 g sin EDF), RobotRacers 2026 (3S + turbina, en desarrollo), y el 3pi+ 2040 Hyper como plataforma comercial.

### Cited Findings
| Robot (país/año) | MCU | Sensores | Tracción | Driver | Succión | Batería | Peso | Desempeño | Fuente |
|---|---|---|---|---|---|---|---|---|---|
| Pololu 3pi+ 2040 Hyper (EE.UU., comercial) | RP2040 | 5 reflectancia integrados (no confirmado en esta búsqueda) | 15:1 HPCB 6V + encoders | integrado | No | 4 × AAA | 100 g sin pilas | ~4 m/s; US$193.95 kit / US$208.95 armado | [Pololu #5000](https://www.pololu.com/product/5000), [#5003](https://www.pololu.com/product/5003) |
| Baby Orangutan clásico (foro Pololu) | ATmega328P (B-328) | QTR-8A | 2 × 10:1 micro metal | integrado | No | + boost | — | — | [Pololu Forum](https://forum.pololu.com/t/line-follower-with-baby-orangutan-qtr-8a/1884) |
| Kwark (Polonia) | STM32F722 | 12 × KTIR0711S | 2 × Pololu 10:1 HPCB 6V, AS5040 | 2 × TB6612FNG | No | 2S | — | — | [GitHub](https://github.com/konrad1s/LineFollower-Kwark) |
| Bolt (Polonia) | STM32F103C8T6 | KTIR0711 | — | TB6612 | No | — | 69 g | — | [Forbot](https://forbot.pl/forum/index.php?app=forums&controller=topic&id=8828&module=forums) |
| GreenNight (Polonia) | — | 15+2 KTIR0711S | — | — | No | — | 230 g (sin batería) | 1.8 m/s prom. | [Forbot](https://forbot.pl/forum/topic/3471-greennight/) |
| Impact (Polonia) | STM32F103RBT6 | 14 × KTIR0711S | — | TB6612 | EDF túnel | — | 105 g | 2.3–2.5 m/s prom., ~3 máx. | [elektroda](https://www.elektroda.com/rtvforum/topic2325660.html), [Forbot](https://forbot.pl/forum/topic/4897-impact-wersja-druga/) |
| SKN IM (Polonia) | STM32F103 | 19 × KTIR0711S | — | — | túnel | 2S | ~130 g | ~2.5 m/s prom. | [par.pl](https://www.par.pl/Forum-mlodych/Studenckie-Kolo-Naukowe-Inzynierii-Mechatronicznej/line-follower-autonomiczny-robot-sledzacy-trase) |
| HyperLine V3 (Rumania) | JSumo XMotion | 16 propios | JSumo ProFast | — | No | — | ~100 g | Ganó InfoMatrix World Final por > 2 s | [GitHub](https://github.com/andreipopescufilimon/HyperLine-Robotics-Line-Follower-V3) |
| JSUMO_LF (Rumania, RoboChallenge 2024) | JSumo XMotion | Pololu QTR16A + mux | JSumo | — | QX 30 mm EDF + BLHeli 30 A | 3S 450 mAh | — | 6.º/41 Enhanced | [GitHub](https://github.com/andreipopescufilimon/line-follower-robochallenge-2024) |
| Semreh (Portugal) | ESP32-WROOM + MCP3008 | 8 × QRE1113 | (antes N20 Pololu 6 V 3000 rpm) | — | 4 × brushless 1103 8000 KV | — | — | 1.º RoboChallenge (fecha inconsistente) | [Hackaday.io](https://hackaday.io/project/202208-semreh-advanced-line-follower-robot) |
| FujitoraBot (España) | STM32F405RGT6 | 16 × QRE1113 | 2 × brushless 1306 2700 KV (tetra) | ESC 4-en-1 BLHeli 14 A | centrífugo brushless 1104 4000 KV | 3S 380 mAh | — | "el más rápido de España" (autodeclarado) | [GitHub](https://github.com/OPRobots/FujitoraBot) |
| FujitoraBot2 (España) | STM32F405RGT6 | 24 IR (3 × 8:1 mux) | 2 × brushless, encoders magnéticos | BLHeli OneShot125 | ventilador PWM | 2S/3S | — | — | [GitHub](https://github.com/OPRobots/FujitoraBot2) |
| DragonBot2 (España, Robotracer) | STM32F405RGT6 | 24 × ITR8307 + 4 marcas | 4 × coreless 7.4 V, 5:1, ruedas 23 mm, AS5145B | 2 × MP6615 | 2 × coreless, doble centrífugo | 3S (3 × 300 mAh) | — | estrategia HAKI 2–4 m/s | [GitHub](https://github.com/OPRobots/DragonBot2) |
| APOLLON 2025 (Japón, ganador Robotrace) | Renesas RX66T | — | Maxon ECX Speed 13M (o 8M, conflicto) | ROHM BD63003 | Maxon ECX Speed 8M | 4S 300 mAh | 180 g | 6 m/s recta, 20 m/s², 2 m/s en giro; Kansai 2.889 s | [ak-rcroom](http://ak-rcroom.com/sakuhin/robotrace/robotrace_2025/robotrace_2025/), [NTF](https://www.ntf.or.jp/mouse/micromouse2025/Robot/hokushinetsu/TechRT21.html), [mmk.rulez.jp](https://mmk.rulez.jp/?p=3029) |
| RobotRacers 2026 (Chile, en desarrollo) | ESP32-S3 | XLine 16 V2 | 2 × ProFast 12 V 5900 rpm | 2 × DRV8874 | coreless 1020 + centrífugo 32 mm | 3S | — | sin mediciones | [GitHub](https://github.com/Robotica-UDD/robotRacers2026) |
| JSumo XPULSE (Turquía, comercial) | — | XLine 16 | 2 × ProFast 3600 rpm | — | ventilador incluido | 3S 12.6 V | — | US$290 | [JSumo](https://www.jsumo.com/xpulse-advanced-line-follower-robot-assembled-16-sensored-with-start-stop-module-fan) |
| Suckbot (EE.UU., LVBots 2015) | — | 6 × QTR-1RC | — | — | EDF 30 mm 8 palas | — | ~300 g | 0.93 m/s prom. | [Pololu blog](https://www.pololu.com/blog/491/nathans-line-following-robot-suckbot) |
| Vector9000 (CRM-UAM, OSHWDem 2016) | — | — | — | — | — | — | — | 1.º velocistas (> 20 participantes) | [CRM-UAM](https://crm-uam.github.io/historia/eventos/2016_OSHWDem/) |

- Otros repositorios abiertos útiles: STM_LFR (Blue Pill, KiCad), STM32-Line-Follower-Robot (F446RE, PCB modular), LineFollower-Robot (F401 Nucleo + TCRT5000 + TB6612 + N20 con encoder, MIT, Gerbers), CASE robotsm19 (Arduino y STM32F103C8) — [STM_LFR](https://github.com/jayanthbalaji08-afk/STM_LFR), [ShubhamJain17r](https://github.com/ShubhamJain17r/STM32-Line-Follower-Robot), [leonas-kratos](https://github.com/leonas-kratos/LineFollower-Robot), [CASE](https://github.com/caselabbet/robotsm19-linefollower)
- Instructables "Professional Line Follower V1" (STM32F103) — [Instructables](https://www.instructables.com/Professional-Line-Follower-V1/); "High Performance Line Follower Robot" — [Instructables](https://www.instructables.com/High-performance-Line-follower-Robot/)
- Curso comercial hispano "Robot Velocista Avanzado" — [Evan Robotics](https://evanrobotics.com/cursos/robot-velocista-avanzado/)

### Inferences
- Para la plantilla del repo, Kwark (STM32 + 10:1 HPCB + TB6612 + 2S + Bluetooth) es el mejor modelo de "base competitiva", y los repos de OPRobots (licencias a verificar; KiCADLibraries es GPL-3.0) son el mejor modelo de "ruta a top".

### Gaps
- No encontré especificaciones públicas de "Mukla", "Pinkus", "Sakura" ni "Wyścigówka"; los resultados no devolvieron esos robots.
- Las licencias de la mayoría de los repos no se confirmaron; revisar LICENSE antes de reutilizar.
- No encontré videos de YouTube verificables enlazados a estas construcciones (los READMEs mencionan videos pero no extraje URLs).

---

## 11. Niveles de presupuesto (USD y MXN) y proveedores

### Takeaway
Con precios citables: kit genérico Arduino+TCRT5000+L298 en México $230–400 MXN; 3pi+ 2040 Hyper US$194–209; JSumo XPULSE (con ventilador) US$290. Los niveles propuestos abajo son estimaciones del investigador basadas en esos anclajes.

### Cited Findings
- Kits en Mercado Libre México: "Tcrt5000 2wd Carro Robot Arduino Seguidor Línea" $229.99 MXN; "Kit Robot Seguidor de Línea 2wd Arduino R3 L298" $398 MXN — [Mercado Libre MX](https://listado.mercadolibre.com.mx/l298)
- Listado MX de "barra de sensores QTR8A con par de motores Pololu" (10:1 HP 6V; no disponible al consultar) — [Mercado Libre MX](https://www.mercadolibre.com.mx/barra-de-sensores-qtr8a-con-par-de-motores-pololu/up/MLMU987704300)
- Proveedores en México: uElectronics (kits de robótica, rueda libre 3pi N20), Cyberpuerta, RobotShop ES, e-robots.com.mx (turbinas de 30 mm) — [uElectronics](https://uelectronics.com/categoria-producto/kits/robotica-kits/), [Cyberpuerta](https://www.cyberpuerta.mx/Computo-Hardware/Componentes/Placas-de-Desarrollo/Sensores-para-Placas-de-Desarrollo/Steren-Sensor-Seguidor-de-Linea-ARD-377-3-3-5V-0-50-C-Arduino.html), [RobotShop ES](https://www.robotshop.com/es/products/micromotorreductor-metal-pololu-101-hpcb-6v-c-encoder-12-cpr-conector-lateral), [e-robots](https://e-robots.com.mx/producto/turbina-30mm-seguidor-de-linea-7000kv/)
- QTR-8A US$12.95 (Pololu); XLine 16 US$19.50 / V2 US$22.80 (RobotShop) — [Pololu #960](https://www.pololu.com/product/960), [RobotShop](https://www.robotshop.com/products/jsumo-xline-16-sensor-array-board)
- 3pi+ 2040 Hyper: US$193.95 kit / US$208.95 armado (RobotShop CA lo lista más caro) — [Pololu #5003](https://www.pololu.com/product/5003), [Pololu #5000](https://www.pololu.com/product/5000), [RobotShop CA](https://ca.robotshop.com/products/pololu-3pi-2040-robot-hyper-edition-151-hpcb-motors-assembled)
- JSumo XPULSE armado con 16 sensores, módulo de arranque y ventilador: US$290 — [JSumo](https://www.jsumo.com/xpulse-advanced-line-follower-robot-assembled-16-sensored-with-start-stop-module-fan)

### Inferences (estimaciones; verificar precios; tipo de cambio supuesto 18–20 MXN/USD)
- **(a) Principiante (~US$40–80 / ~$750–1,600 MXN):** Arduino Nano clon, QTR-8A (US$12.95) o 8 × TCRT5000, 2 × N20 genéricos 6 V ~1000–1500 rpm, TB6612FNG, LiPo 2S 300–500 mAh + cargador balanceador, chasis PCB o acrílico, ruedas de silicona 30–34 mm, ball caster. Velocidad esperable 1–1.5 m/s.
- **(b) Competitivo medio (~US$150–300 / ~$2,800–6,000 MXN):** PCB propio con STM32F103/F4 o RP2040, 16 sensores (QTR-MD-16A / XLine 16 / 16 × QRE1113 + CD4051), 2 × Pololu 10:1 HPCB 6V con encoder 12 CPR, DRV8874 ×2 o TB6612 en paralelo, 2S 450 mAh, ruedas de silicona/Mini-Z 25–30 mm, Bluetooth HC-05/JDY-31, módulo de arranque IR, IMU opcional. Velocidad esperable 2–3 m/s.
- **(c) Top con turbina (~US$300–800+ / ~$6,000–16,000+ MXN):** STM32F405/F722 o RX, 16–24 sensores con mux, coreless/brushless + ESC BLHeli o Maxon ECX (los Maxon por sí solos son caros), encoders magnéticos AS5145/AS5040, centrífugo brushless 1104/1404 o EDF 30 mm QF1611 + ESC 20–30 A, 3S/4S 300–450 mAh, PCB de 4 capas, piezas SLS/PA12 o PLA-CF, neumáticos de slot/Mini-Z. Velocidad 3–6 m/s en recta.

### Gaps
- No encontré precios actuales verificables en MXN para Pololu micro metal gearmotors, QTR-MD-16A, ni turbinas en e-robots.com.mx (host bloqueado). No encontré precios de Maxon ECX Speed.
