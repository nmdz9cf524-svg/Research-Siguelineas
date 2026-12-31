# Research-Siguelineas

Repositorio **interno de trabajo** del equipo para diseñar la nueva competencia de robots seguidores de línea (velocistas) de nivel medio-alto en CUCEI. No es todavía el repositorio público para alumnos: aquí se junta la investigación y el material que se usará para crearlo.

## Contenido

| Archivo | Qué contiene |
|---|---|
| [`competencia/`](competencia/) | **Competencia de velocistas:** borrador del reglamento y dos pistas de ejemplo a escala. |
| [`reports/Competencia siguelíneas de velocidad.md`](reports/Competencia%20siguel%C3%ADneas%20de%20velocidad.md) | **Reporte principal.** Reglamentos comparados, escena en México y LatAm, hardware y costos por nivel, software y control, licencias de repos, recursos, organización del evento, propuesta concreta para CUCEI y la lista de datos a verificar. |
| [`research_notes/…/reglamentos_internacionales.md`](research_notes/Competencia%20siguel%C3%ADneas%20de%20velocidad/reglamentos_internacionales.md) | RobotChallenge, Robochallenge (Rumania), Robotex, RoboGames, OSHWDem, Robotrace NTF, RoboCore, Robotic Day, MEB Turquía, LatAm. |
| [`research_notes/…/mexico_latam.md`](research_notes/Competencia%20siguel%C3%ADneas%20de%20velocidad/mexico_latam.md) | MECAMEX, TMR, Robomatrix, Talent Land, UPY, IPN, IEEE RAS CUCEI, Perú, Colombia, Ecuador, Brasil, Chile; proveedores en México. |
| [`research_notes/…/hardware.md`](research_notes/Competencia%20siguel%C3%ADneas%20de%20velocidad/hardware.md) | Sensores, MCU, motores, drivers, baterías, llantas, chasis, turbinas/succión, robots de referencia y presupuestos por nivel. |
| [`research_notes/…/software_control.md`](research_notes/Competencia%20siguel%C3%ADneas%20de%20velocidad/software_control.md) | Estimación de línea, PID/PD, control en cascada, mapeo tipo Robotrace, control de turbina, telemetría, simuladores y catálogo de repos open source con su licencia. |
| [`research_notes/…/recursos_comunidad.md`](research_notes/Competencia%20siguel%C3%ADneas%20de%20velocidad/recursos_comunidad.md) | Videos, bitácoras de construcción, foros, tutoriales y estrategias para atraer principiantes. |
| [`research_notes/…/organizacion_evento.md`](research_notes/Competencia%20siguel%C3%ADneas%20de%20velocidad/organizacion_evento.md) | Pistas, cronometraje, formatos, homologación, categorías, calendario, presupuesto, seguridad LiPo y plantillas de reglamento reutilizables. |
| [`hardware/modelo_3d_veloz/`](hardware/modelo_3d_veloz/) | **Robot A** (220 g de succión): modelo 3D, conexiones y pendientes. Compra: [`lista_robot_veloz.md`](hardware/lista_robot_veloz.md). |
| [`hardware/modelo_3d_robot_b1/`](hardware/modelo_3d_robot_b1/) y [`b2/`](hardware/modelo_3d_robot_b2/) | **Robots B1** (motores Silverback) **y B2** (motores Pololu, el más rápido en simulación), con 500 g de succión supuestos, y [**B2-14K**](hardware/modelo_3d_robot_b2_14k/), el B2 con turbina de 14,000 KV y batería 2S: modelos 3D y pendientes. Compra, unos $7,000 MXN: [`lista_robot_b.md`](hardware/lista_robot_b.md). Robots en que se basan: [`referencias_competencia.md`](hardware/referencias_competencia.md). |
| [`hardware/modelo_3d_siguetetas/`](hardware/modelo_3d_siguetetas/) | **Siguetetas:** robot para pista común de velocista, con motores ProFast, regleta XLINE 16 y turbina de 14,000 KV. Compra: [`lista_siguetetas.md`](hardware/lista_siguetetas.md). |
| [`hardware/lista_comun.md`](hardware/lista_comun.md) | Piezas menores, herramientas que se comparten y tiendas en Guadalajara. |
| [`hardware/esquematicos/`](hardware/esquematicos/) | Esquemático de la Black Pill y notas del módulo BMI270. |
| [`hardware/convertidor_boost.md`](hardware/convertidor_boost.md) | Cómo funciona un boost y si conviene en estos robots. |
| [`hardware/modulo_inicio.md`](hardware/modulo_inicio.md) | Módulo de arranque infrarrojo del B2-14K: conexión, control y pruebas. |
| [`hardware/modelo_3d_robot_b2_e/`](hardware/modelo_3d_robot_b2_e/), [`motor_1020.md`](hardware/motor_1020.md) y [`estudio_transmision_1020.md`](hardware/estudio_transmision_1020.md) | **Robot B2-E:** el B2-14K con motores 1020 y engranes 6.6:1. Modelo 3D, datos del motor y estudio de la transmisión. |
| [`hardware/mecanismo_engranes.md`](hardware/mecanismo_engranes.md) | Llanta con engrane sobre un eje fijo: mecanismo, medidas, armado y si conviene. |
| [`micro_raton/`](micro_raton/) | Aparte: ruedas y engranes en robots micro ratón. |
| [`hardware/estudio_succion.md`](hardware/estudio_succion.md) | Cómo estimar y medir la succión de la turbina, y cómo generar más. |
| [`sim/veloz/`](sim/veloz/) | Simulación de los cuatro robots, su programa, las pruebas y la carrera en 3D. |

Los primeros robots (base, turbina al centro y en la cola) se quitaron; siguen en el historial, hasta el commit `74b6ecc`.

## Advertencia sobre las fuentes

La red de la sesión de investigación bloqueó varios sitios oficiales (robotchallenge, robotex, ntf.or.jp, oshwdem.org, pololu.com, sitios de competencias mexicanas, etc.). Muchas cifras vienen de fragmentos de buscador y están marcadas así. **Antes de publicar un reglamento, revisar la sección "Datos a verificar" del reporte.**

## Siguientes pasos sugeridos

1. Validar los datos marcados como "a verificar", sobre todo el reglamento de MECAMEX y el de Robochallenge Rumania.
2. Redactar el borrador del reglamento CUCEI, partiendo de Open RoboSports (CC BY-SA) y OSHWDem (CC BY 4.0).
3. Armar primero un robot B: en la simulación terminan más vueltas que el A y son más rápidos. El **B2** (Pololu) es el más rápido; el **B1** (Silverback) perdona más errores. Comparten casi todas las piezas. Antes, medir la succión de su turbina.
4. Crear el repositorio público para alumnos con la estructura propuesta en el reporte (hardware / firmware / sim / docs / track / timing).
