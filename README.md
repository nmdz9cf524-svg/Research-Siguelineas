# Research-Siguelineas

Repositorio **interno de trabajo** del equipo para diseñar la nueva competencia de robots seguidores de línea (velocistas) de nivel medio-alto en CUCEI. No es todavía el repositorio público para alumnos: aquí se junta la investigación y el material que se usará para crearlo.

## Contenido

| Archivo | Qué contiene |
|---|---|
| [`reports/Competencia siguelíneas de velocidad.md`](reports/Competencia%20siguel%C3%ADneas%20de%20velocidad.md) | **Reporte principal.** Reglamentos comparados, escena en México y LatAm, hardware y costos por nivel, software y control, licencias de repos, recursos, organización del evento, propuesta concreta para CUCEI y la lista de datos a verificar. |
| [`research_notes/…/reglamentos_internacionales.md`](research_notes/Competencia%20siguel%C3%ADneas%20de%20velocidad/reglamentos_internacionales.md) | RobotChallenge, Robochallenge (Rumania), Robotex, RoboGames, OSHWDem, Robotrace NTF, RoboCore, Robotic Day, MEB Turquía, LatAm. |
| [`research_notes/…/mexico_latam.md`](research_notes/Competencia%20siguel%C3%ADneas%20de%20velocidad/mexico_latam.md) | MECAMEX, TMR, Robomatrix, Talent Land, UPY, IPN, IEEE RAS CUCEI, Perú, Colombia, Ecuador, Brasil, Chile; proveedores en México. |
| [`research_notes/…/hardware.md`](research_notes/Competencia%20siguel%C3%ADneas%20de%20velocidad/hardware.md) | Sensores, MCU, motores, drivers, baterías, llantas, chasis, turbinas/succión, robots de referencia y presupuestos por nivel. |
| [`research_notes/…/software_control.md`](research_notes/Competencia%20siguel%C3%ADneas%20de%20velocidad/software_control.md) | Estimación de línea, PID/PD, control en cascada, mapeo tipo Robotrace, control de turbina, telemetría, simuladores y catálogo de repos open source con su licencia. |
| [`research_notes/…/recursos_comunidad.md`](research_notes/Competencia%20siguel%C3%ADneas%20de%20velocidad/recursos_comunidad.md) | Videos, bitácoras de construcción, foros, tutoriales y estrategias para atraer principiantes. |
| [`research_notes/…/organizacion_evento.md`](research_notes/Competencia%20siguel%C3%ADneas%20de%20velocidad/organizacion_evento.md) | Pistas, cronometraje, formatos, homologación, categorías, calendario, presupuesto, seguridad LiPo y plantillas de reglamento reutilizables. |
| [`hardware/lista_de_materiales.md`](hardware/lista_de_materiales.md) | Lista de compra del robot base de costo medio: precios en MXN, tiendas en México y en Guadalajara. Modelo 3D: <https://claude.ai/artifact/7EKM1aWkgjehCQt2ZTeNP1> (privado). |
| [`hardware/modelo_3d/`](hardware/modelo_3d/) | Modelo exportado del robot base: STEP, STL y 3MF, con lo que falta medir y los riesgos. |
| [`hardware/comparacion_turbina.md`](hardware/comparacion_turbina.md) | Turbina al centro contra turbina en la cola: resultados y recomendación. |
| [`hardware/lista_robot_veloz.md`](hardware/lista_robot_veloz.md) | Lista de compra en línea del robot veloz, con costo y datos del silicón P-53. |
| [`hardware/modelo_3d_veloz/`](hardware/modelo_3d_veloz/) | Modelo 3D del robot veloz y lo que falta corregir antes de armarlo. |
| [`sim/`](sim/) | Pista difícil de 24 m, simulador, prueba con 1000 robots y resultados. |
| [`sim/veloz/`](sim/veloz/) | Simulación del robot veloz: 8 sensores, cruces, punteadas y tramos blancos, sin memoria, programa del robot y carrera en 3D. |
| [`firmware/`](firmware/) | Control del robot (C) y programa para la Black Pill, sin probar en hardware. |

## Advertencia sobre las fuentes

La red de la sesión de investigación bloqueó varios sitios oficiales (robotchallenge, robotex, ntf.or.jp, oshwdem.org, pololu.com, sitios de competencias mexicanas, etc.). Muchas cifras vienen de fragmentos de buscador y están marcadas así. **Antes de publicar un reglamento, revisar la sección "Datos a verificar" del reporte.**

## Siguientes pasos sugeridos

1. Validar los datos marcados como "a verificar", sobre todo el reglamento de MECAMEX y el de Robochallenge Rumania.
2. Redactar el borrador del reglamento CUCEI, partiendo de Open RoboSports (CC BY-SA) y OSHWDem (CC BY 4.0).
3. Diseñar y probar el robot base de Iniciación y el de Velocista sin turbina (la PCB debe dejar previsto el módulo de turbina).
4. Crear el repositorio público para alumnos con la estructura propuesta en el reporte (hardware / firmware / sim / docs / track / timing).
