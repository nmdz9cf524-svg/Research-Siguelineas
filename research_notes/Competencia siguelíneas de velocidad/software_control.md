# Software, control algorithms and firmware architecture of competitive high-speed line followers (velocistas / Robotracer)

> Research method note: GitHub metadata (stars, license, last push) was retrieved with the GitHub search API on 2026-12-07, and the source code of the key repos was cloned and read directly. Star counts change over time. Several non-GitHub hosts (pololu.com, pololu.github.io, ieeexplore.ieee.org, arxiv.org, robo.com.cy) were **not reachable** from this research session. Claims about those sources come only from search-engine snippets and are marked "(search snippet)". The report writer should verify them before quoting.

## 1. Line position estimation (weighted average, interpolation, calibration, line loss, markers, filtering, sampling rate)

### Takeaway
Almost every open-source competition robot, from the Pololu QTR library to Spanish Robotracer champions, uses the same pipeline: per-sensor min/max calibration, normalisation to a 0–1000 range, a noise threshold, a weighted average (centroid), and "remember the last side" logic when the line is lost. Better robots add a window around the last line position, which rejects side markers and crossings, plus a timeout-based off-track emergency stop. Quadratic (3-point parabolic) interpolation appears in the academic literature as a more precise alternative. Line/control loops in the repos inspected run at ~1 kHz, slower than the 1–10 kHz the question assumed. A 1 kHz loop is the documented norm.

### Cited Findings
- **Pololu QTRSensors reference algorithm (Arduino, MIT-style license, ★150).** `readLinePrivate()` calls `readCalibrated()`, which normalises each sensor to 0–1000 using the calibrated min/max. It optionally inverts the readings for a white line. A sensor counts as "on line" if its value is >200, and only values >50 enter the average. Position = Σ(value·i·1000)/Σvalue, giving a range of 0…(N−1)·1000. If no sensor sees the line, the function returns 0 or the maximum depending on whether `_lastPosition` was left or right of centre. — [pololu/qtr-sensors-arduino QTRSensors.cpp](https://github.com/pololu/qtr-sensors-arduino/blob/master/QTRSensors.cpp)
- In the same library, `calibrate()` takes 10 reads per call and keeps per-sensor min/max values, stored separately for emitters on and off. The RC-sensor default timeout is 2500 µs (`QTRRCDefaultTimeout = 2500`), and analog sensors use `_samplesPerSensor = 4` by default. Up to 31 sensors are supported. — [QTRSensors.h](https://github.com/pololu/qtr-sensors-arduino/blob/master/QTRSensors.h)
- **Pololu 3pi+ 2040 MicroPython line follower (MIT).** Calibration spins the robot left/right while calling `line_sensors.calibrate()` 100 times in total. Position is computed as `(1000*l1+2000*l2+3000*l3+4000*l4)//sum(line)`. If sensors 1–3 all read <700, the line is treated as lost and the last side is used. The control law is a PD (`pid = p*90 + d*2000`) with speeds clamped to [0, max]. The control loop runs on one RP2040 core via `_thread`, while the other core updates the display. — [pololu-3pi-2040-robot/micropython_demo/line_follower.py](https://github.com/pololu/pololu-3pi-2040-robot/blob/master/micropython_demo/line_follower.py)
- **FujitoraBot (OPRobots, Spain; "the fastest line follower in Spain" per its README; STM32F405, 16× QRE1113).** Calibration keeps per-sensor min/max values and rejects a sensor if max−min < 1000 ADC counts. The threshold is min + 2/3·(max−min) for line-follower mode. Calibration is stored in EEPROM and can be reused at power-up. The line position uses a weighted average over a **4-sensor window centred on the previous line position**, so side marks and crossing lines are ignored. More than 3 sensors active marks an intersection, stored by encoder ticks. Position is scaled to ±1000. If no line is seen for longer than `offtrack_time`, the robot calls `emergency_stop()`. — [OPRobots/FujitoraBot src/sensors.c](https://github.com/OPRobots/FujitoraBot)
- **DragonBot2 (OPRobots, 2026, STM32F405, 24 line sensors through 3× CD4051 muxes plus 4 side-mark sensors).** All analog channels are read by DMA. Position is a ±1000 weighted average with a window filter and **automatic line-colour detection (white/black)**. — [OPRobots/DragonBot2 README](https://github.com/OPRobots/DragonBot2)
- **Japanese-style error (shimotoriharuki, Robotrace).** The error is the difference between weighted left and right sensor sums (`(s1*1.4 + s0*1.0)/2 − (s3*1.4 + s2*1.0)/2`) rather than a centroid. — [shimotoriharuki/2024_robotracer LineFollowign.cpp](https://github.com/shimotoriharuki/2024_robotracer)
- **Quadratic interpolation.** A paper on line estimation for line-following robots fits a quadratic through the 3 adjacent sensors with the highest output and takes the vertex as the line centre. It reports 33.2449 mm estimated against 33.25 mm true (search snippet). — [Line Estimation for a Line-Following Mobile Robot (EMO, Turkey)](https://www.emo.org.tr/ekler/715e50cd216c231_ek.pdf); related: [An accurate line detection by a novel line follower sensor output processing method (ResearchGate)](https://www.researchgate.net/publication/309722871_AN_ACCURATE_LINE_DETECTION_BY_A_NOVEL_LINE_FOLLOWER_SENSOR_OUTPUT_PROCESSING_METHOD)
- **Marker detection.** Robotrace rules put start/goal markers on the right side of the line and corner (curvature-change) markers on the left side, in the direction of travel. The minimum arc radius was 15 cm in older rules and 10 cm in later rules (search snippet). — [NTF Robotrace rules (EN)](https://ntf.or.jp/mouse/rule/kitei_trace-EN.html); [2007 rules](https://ntf.or.jp/archives/directory/en/game/28mmdata/28-rule-rt.html)
- FujitoraBot's `check_side_marks()` reports a left/right mark only when one side is active and the other is not (both sides active means a crossing). It also requires >10 cm of travel since the last intersection before accepting a right mark. — [FujitoraBot sensors.c](https://github.com/OPRobots/FujitoraBot)
- EVA-RT (Mexico, ATmega328P, 12 line + 2 side sensors) uses time-based mark debouncing with `markTimer`, and can shrink the timer adaptively down to `MIN_MARK_TIMER_MS`. It won 1st and 2nd place at the All Chile Robot Contest 2025. — [EXOTIC-TEAM-MX/EVA-RT](https://github.com/EXOTIC-TEAM-MX/EVA-RT)
- **Sampling/loop rates found in real code:** FujitoraBot runs control in a TIM5 ISR at ~1 kHz (1 MHz tick, period 1024) with a 1 kHz SysTick for encoders and logging. DragonBot2 runs SysTick at 8 kHz split into 8 slots, so each task runs at 1 kHz, with a 1 kHz control loop. The Kwark robot (STM32F722) processes ADC data every 5 ms (200 Hz), and its author notes that "increasing this frequency can lead to better control results". — [FujitoraBot setup.c/control.c](https://github.com/OPRobots/FujitoraBot); [DragonBot2 README](https://github.com/OPRobots/DragonBot2); [konrad1s/LineFollower-Kwark README](https://github.com/konrad1s/LineFollower-Kwark)
- A Polish robot, GRUZIK2.0 (STM32F103), uses a *digital* KTIR0711S sensor read instead of analog. — [NYDEREK/LineFollower_GRUZIK2.0-light](https://github.com/NYDEREK/LineFollower_GRUZIK2.0-light)

### Inferences
- A starter repo should include a `line_sensor` module with min/max calibration persisted to flash, 0–1000 normalisation, centroid estimation, last-side memory, and an off-track timeout. Windowed centroid and quadratic interpolation can be optional "advanced" functions students can A/B test.
- The 1 kHz figure is the de facto standard for these robots. Loops of 5–10 kHz are not needed for line estimation unless sensors are sampled by DMA and filtered (oversampling).

### Gaps
- I found no open-source competition firmware that uses quadratic interpolation in production. The evidence for it is academic only.
- I found no quantitative comparison of loop rate against lap time.

## 2. Control: PID on line error, derivative filtering, tuning, cascaded loops, feedforward, speed reduction, acceleration limiting, gyro control, model-based approaches

### Takeaway
Simple competition robots use a PD controller on the line position, added to and subtracted from a base PWM, with no integral term. Top robots use a **cascade**: an encoder-based linear-velocity PI(D) loop with an acceleration-limited setpoint (trapezoidal ramp), plus an angular loop that combines line error with gyro yaw-rate error. Outputs are in volts with battery-voltage compensation, and gains are scheduled with speed. Model-based control (LQR/state feedback designed in MATLAB, Pure Pursuit on a pre-mapped path, EKF odometry) does appear in open-source Japanese/Chinese/Spanish code. MPC for line followers appears only in small student repos and vendor blogs.

### Cited Findings
- **FujitoraBot control (1 kHz ISR).** Line PD: `p = KP*error; d = KD*(error − prev)` with KP=0.045 and KD=2.85 (in position units of ±1000). Speed mode in m/s uses an encoder-speed loop that is effectively integral-only (P and D commented out) with integral anti-windup at low speed. The speed setpoint is ramped by `accel/1000` per tick (MAX_ACCEL_MS2 = 8 m/s², MAX_BREAK_MS2 = 10 m/s²). Motor commands are `base ± correction`, clamped to [MIN_SPEED_PERCENT, 100]. — [FujitoraBot control.c / config.h](https://github.com/OPRobots/FujitoraBot)
- **DragonBot2 cascade.** The control loop computes `linear_voltage = PID(ideal_linear_speed − measured)` and `angular_voltage = PID(ideal_angular_speed − gyro ω) + PID(line_position)`. It then sets `V_left = linear + angular` and `V_right = linear − angular`. Voltage is converted to PWM by dividing by the measured battery voltage (battery compensation). The ideal linear speed ramps with separate "hard"/"soft" acceleration and braking limits. The README documents "gains scaled ∝ 1/v" (gain scheduling) across speed presets of 2000–4000 mm/s. — [DragonBot2 control.c and README](https://github.com/OPRobots/DragonBot2)
- DragonBot2 also includes offline Python tuning tools: `line_control_tuner.py` (metrics and gain prediction for the line loop) and `linear_speed_analyzer.py` (linear speed loop and feedforward analysis). — [DragonBot2 tools](https://github.com/OPRobots/DragonBot2/tree/main/source_code/tools)
- **Kwark (STM32F722, MIT).** Uses PID with encoder feedback (AS5040 magnetic encoders) inside an event-driven state machine. — [konrad1s/LineFollower-Kwark](https://github.com/konrad1s/LineFollower-Kwark)
- **Semreh V2 (Tamandutech UFABC, Brazil, ESP32, 4× brushless 1103 motors via ESC).** Uses a translational speed error against an acceleration curve (`curva_acel`) plus encoders, running under FreeRTOS tasks with `vTaskDelayUntil`. — [Tamandutech/LineFollower_SemrehV2_Code main.cpp](https://github.com/Tamandutech/LineFollower_SemrehV2_Code)
- **State feedback/LQR.** The shimotoriharuki 2024 Robotracer (Japan, STM32F4 HAL + C++, BSD-3) is an inverted-pendulum (two-wheel balancing) robotracer. Its controllers were designed in MATLAB (`calcStateFeedbackGain.m` uses `lqr(A,B,Q,R)`, with a servo state feedback and a Kalman filter), and MATLAB Coder generated C was embedded in the firmware (`stateFeedback.c`, `kalmanFilter.c`). — [shimotoriharuki/2024_robotracer](https://github.com/shimotoriharuki/2024_robotracer)
- **Pure Pursuit on a pre-mapped route.** TrackBalance (STM32F103, MIT) projects encoder+IMU odometry onto a predefined course, uses Pure Pursuit for steering with optical corrections, and has a cascaded pitch/speed/steering PID and a web-Bluetooth tuning dashboard. — [Lin-Decai/TrackBalance](https://github.com/Lin-Decai/TrackBalance)
- The team-raiju Python simulator (Brazil) includes `PurePursuitLogic` and `OptimizedRunLogic` programs that consume a map recorded on a mapping lap. — [team-raiju/line-follower-simulator](https://github.com/team-raiju/line-follower-simulator)
- **Japanese practice (search snippets):** speed profile options include trapezoidal (constant acceleration), minimum-jerk and sinusoidal (S-curve). Feedforward is applied as a voltage proportional to the target acceleration. If no gyro is fitted, angular velocity can be approximated from the wheel speed difference and tread width, with errors due to tyre slip. — [学ロボの制御 (SlideShare)](https://www.slideshare.net/slideshow/ss-126596414/126596414); [ロボトレーサーのソフトウェア (cpu4edu)](https://cpu4edu.net/articles/26004.shtml)
- **Tuning practice.** A common manual recipe is: raise KP until the robot follows (even if it oscillates), raise KD until the shaking disappears, raise base speed, and repeat (search snippet). — [ammmmmamdjh-prog/line-follower-robot](https://github.com/ammmmmamdjh-prog/line-follower-robot)
- Kim & Prakapovich (2021, *Informatika*, DOI 10.37661/1816-0301-2021-18-4-53-68) tune line-follower PID gains with enumeration, automatic tuning and a genetic algorithm on a Simulink model (search snippet). — [DOAJ record](https://doaj.org/article/fd8f924cf19f401abbf65f907a5b3d52)
- A 2017 McMaster J. Eng. Physics paper compares Ziegler–Nichols with fuzzy, fractional-order and H∞ PID on an RC-car line follower (search snippet). — [McMaster MJEP](https://journals.mcmaster.ca/mjep/article/view/1628)
- "PID Controller Optimization for Low-cost Line Follower Robots" (arXiv 2111.04149) appears in search results. Its content could not be fetched. — [arXiv 2111.04149](https://arxiv.org/pdf/2111.04149)
- A 2025 IEEE paper, "Development of an Advanced High-Speed Line-Following Robot for Enhancing Autonomous Robotics", reports a dual-loop PID, complementary-filter fusion of encoder and gyro, and a curvature-based velocity optimisation, validated in MATLAB/Simulink and hardware (abstract via search snippet only). — [IEEE Xplore PDF link](https://ieeexplore.ieee.org/iel8/11244727/11244614/11244757.pdf)
- Murcia, Valenciano & Tapiero (WEA 2018, Springer CCIS vol. 916) describe a competition line follower with an EDF suction turbine and a "guarantee action algorithm" to improve the angle controller at high speed and under loss of grip (search snippet + repo). — [HaroldMurcia/Line_Follower](https://github.com/HaroldMurcia/Line_Follower); [Springer chapter](https://link.springer.com/chapter/10.1007/978-3-030-00353-1_41)
- Q-learning line-follower control (Missouri S&T) states that the proportional controller is the most common controller for line followers (search snippet). — [arXiv 2001.08841](https://arxiv.org/pdf/2001.08841)

### Inferences
- A pedagogical progression could go: (1) P → PD on the line with a PWM base speed; (2) add encoder speed PI and acceleration-limited setpoints; (3) add a gyro yaw-rate inner loop and battery compensation; (4) add map-based speed profiling; (5) optionally add LQR/Pure Pursuit/EKF as advanced projects. Each step has a working open-source reference above.
- Derivative filtering is rarely explicit in the code inspected. FujitoraBot and Pololu use a raw first difference at 1 kHz. A low-pass on D (or D on measurement) is a sensible addition for students, but no repo I inspected documents one.

### Gaps
- No primary source (paper or code) shows MPC running on a competition line follower's MCU. I found only student MATLAB repos ([crookler/mpc-line-follower](https://github.com/crookler/mpc-line-follower)) and vendor claims.
- I found no documented Ziegler–Nichols or relay auto-tune *implemented in competition firmware*.

## 3. Track learning / mapping (Robotrace style) and speed profiles

### Takeaway
The standard approach is to record a segment each time a side marker is seen, or each fixed distance, during the first lap. Each segment stores encoder distance and a radius computed from the left/right wheel-distance difference (or gyro yaw). A target speed per segment is then v = √(a_lat·R), with straights at maximum speed, and acceleration/braking limits create a trapezoidal profile. On the fast lap the robot localises by segment distance and re-syncs on markers. FujitoraBot (C/libopencm3, GPL-3) and Semreh V2 (ESP32, unlicensed) contain complete, readable implementations.

### Cited Findings
- **FujitoraBot `robotracer.c`.** On each side mark, the segment's average ticks are stored, and the radius is computed as `R = (wheel_sep/2)·(dL+dR)/(dL−dR)`. A |R|>100 cm segment is treated as a straight (R=0). The max turn speed is `3.6·sqrt(a_turn·|R|)` with a floor `turn_speed` for R<20 cm, `turn_acceleration_mss = 0.8038`, and `straight_speed = 4.0` m/s. During the run, the robot advances to the next segment when it has covered 80% of the mapped segment ticks. Fan duty is set per segment (40% on straights, 75% in curves). — [OPRobots/FujitoraBot robotracer.c](https://github.com/OPRobots/FujitoraBot)
- **Semreh V2.** Stores `Map_Data` (left/right encoder deltas, curve radius `|(d/2)·(L+R)/(L−R)|`, curve speed, acceleration/deceleration space) in a `std::vector`, persists it to SPIFFS (`Map_Data.txt`), and prints over Bluetooth. Mapping can be manual or sensor-based (two lists: `mapDataListManual`, `mapDataListSensor`). — [Tamandutech/LineFollower_SemrehV2_Code](https://github.com/Tamandutech/LineFollower_SemrehV2_Code)
- **DragonBot2.** Uses a 6-state EKF odometry `[x, y, θ, v, ω, gyro_bias]` with real dt from DWT, ZUPT and slip detection, an LSM6DSR gyro at 833 Hz ODR, and logging to 512 KB SPI SRAM (every 10 mm in race mode, every 5 mm in debug mode). Its calibration routines include gyro offset, wheel separation (by spinning 2π with the gyro), wheel scale (known distance) and a rotation step test. — [OPRobots/DragonBot2 README](https://github.com/OPRobots/DragonBot2)
- The team-raiju simulator saves position and curvature every 5 cm (`TRACK_POINTS_DIST_CM`) and builds a "shortcut map" with a moving average for path optimisation. — [team-raiju/line-follower-simulator](https://github.com/team-raiju/line-follower-simulator)
- Shortcut path planning for Robotrace (Python): [kyamashita5/robotrace-shortcut-path](https://github.com/kyamashita5/robotrace-shortcut-path) (★21, no license).
- A Japanese technical school report records distance between markers, curvature and radius by encoder on lap 1. From lap 2 it speeds up on straights and large curves and slows before curves, and finer speed settings by angle improve efficiency (search snippet). — [ロボトレーサの開発・改善 (Gifu)](https://school.gifu-net.ed.jp/ogaki-ths/course/07_it/it_HP/pdf/R1/202003.pdf); also [JEED Shimane report](https://www3.jeed.go.jp/shimane/college/img/banner/kiyou02-19.pdf); [MasA_T blog 2022 robotracer record](https://masa-t.hateblo.jp/entry/2025/12/17/000100)
- In Pololu's "David's line following robot that learns the course", Z-gyro integration gives heading, and combined with encoders gives position. First-lap data detects long straights to run at full speed. "The learning system only serves to notify the PID algorithm of times when it can drive the motors faster" (search snippet). — [Pololu blog 486](https://www.pololu.com/blog/486/davids-line-following-robot-that-learns-the-course)
- The Beauchef Robotics Challenge (Chile) rules use side markers to indicate curves, start and finish. — [BeauchefRoboticsChallenge/BRCito](https://github.com/BeauchefRoboticsChallenge/BRCito)

### Inferences
- A clean speed-profile algorithm for students: (1) segment list {length, R}; (2) v_max,i = min(v_straight, √(a_lat·R_i)); (3) backward pass v_i ≤ √(v_{i+1}² + 2·a_brake·L_i) and forward pass v_{i+1} ≤ √(v_i² + 2·a_acc·L_i) to obtain braking points; (4) at run time, look up the setpoint by distance travelled and re-sync on markers. FujitoraBot's "advance at 80% of segment length" is a simple, robust localisation heuristic worth copying.

### Gaps
- I did not find open-source code implementing the full forward/backward-pass profile on-robot. FujitoraBot sets per-segment speed and relies on the acceleration/brake ramps. DragonBot2's robotracer.c is only 35 lines (work in progress as of 2026-11).

## 4. Turbine / suction (fan) control

### Takeaway
Suction is driven open-loop with PWM (brushed coreless fans via MOSFET, or a BLHeli ESC for brushless). It is ramped at start, often keyed to measured speed or time, and modulated per segment (more in curves). Fan current is large, so teams use battery compensation and stop the fan after an emergency stop.

### Cited Findings
- FujitoraBot sets the fan to half of the configured duty until the robot exceeds 0.5 m/s (or 30% PWM), then to full duty. It runs 35% during mapping, 40% on straights and 75% in curves in robotracer mode, and stops the fan `MILLIS_STOP_FAN` after an emergency stop. The suction motor is a 1104 4000KV brushless motor on a BLHeli 4-in-1 ESC that is initialised in the SysTick handler. — [FujitoraBot control.c/robotracer.c/main.c](https://github.com/OPRobots/FujitoraBot)
- DragonBot2 `set_target_fan_speed(speed, ms)` computes a ramp rate so the fan reaches its target in `ms` milliseconds, updated in the 1 kHz loop. The fan is cut at race end and on motor PWM/angle saturation (failsafe). — [DragonBot2 control.c](https://github.com/OPRobots/DragonBot2)
- Murcia et al. used an EDF27 turbine giving up to 0.7 N downforce but drawing 5.2 A. They tuned "a power activation equation in function of the LFR speed" from experimental data. — [HaroldMurcia/Line_Follower](https://github.com/HaroldMurcia/Line_Follower)
- The "Impact" robot (Polish, elektroda) exposed turbine rotor speed along with PID gains in its tuning interface (search snippet). — [elektroda Impact](https://www.elektroda.com/rtvforum/topic2325660.html)
- Pololu's "Suckbot" author considered modulating fan power with the PD term but worried about slow throttle response and stability (search snippet). — [Pololu blog 491](https://www.pololu.com/blog/491/nathans-line-following-robot-suckbot)
- HyperLine Robotics V3 (Romania/JSumo, ~100 g) claims speeds comparable to a 300 g EDF robot without any downforce device. It won the InfoMatrix World Final by more than 2 s. — [andreipopescufilimon/HyperLine-Robotics-Line-Follower-V3](https://github.com/andreipopescufilimon/HyperLine-Robotics-Line-Follower-V3)

### Inferences
- With suction, the effective grip (allowed a_lat) rises, so the profile's lateral acceleration constant and the PD gains must be re-tuned for each fan setting. Teams handle this by storing fan duty alongside speed presets in the menu.

### Gaps
- I found no quantitative published data on how fan duty changes optimal PD gains, and no closed-loop fan RPM control in the inspected code.

## 5. Telemetry, tuning tools and simulators

### Takeaway
Bluetooth SPP (HC-05/JDY-31) with a phone app (MIT App Inventor, or the Spanish PIDfromBT Android app) or a PC app (Qt) is the standard telemetry/tuning link. Top robots log on-board at 1 kHz to RAM or SRAM and dump the log afterwards for Python analysis. Several open-source simulators exist (Python/pygame, PySide6, Rust/egui, Box2D/C++, PyBullet Gym, Webots, Gazebo).

### Cited Findings
- **PIDfromBT** (robotaleh, Java/Android, GPL-2.0, ★5, last push 2018) does live PID adjustment over Bluetooth, start/stop, an accelerometer "shake to emergency stop", suction control and a change history. — [robotaleh/PIDfromBT](https://github.com/robotaleh/PIDfromBT)
- GRUZIK2.0 ships two MIT App Inventor apps: one with modes and battery display, one to tweak PID parameters "in seconds". The link is an HC-05, and the firmware uses a ring buffer plus a simple parser. — [NYDEREK/LineFollower_GRUZIK2.0-light](https://github.com/NYDEREK/LineFollower_GRUZIK2.0-light)
- Kwark provides a PC Qt application plus a custom Serial Communication Protocol (SCP) with CRC. Commands cover mode, calibration, NVM read/write, debug, session info, and a **Bluetooth bootloader for over-the-air firmware updates**. — [konrad1s/LineFollower-Kwark](https://github.com/konrad1s/LineFollower-Kwark)
- [VedantParanjape/pid-tuning-gui](https://github.com/VedantParanjape/pid-tuning-gui) (C++, MIT, ★14) is a GUI to tune and plot PID data, made for the SRA-VJTI Wall-E ESP32 line-following and self-balancing bot ([SRA-VJTI/Wall-E_v2.1](https://github.com/SRA-VJTI/Wall-E_v2.1), MIT).
- [Kageyana/robotracelogviewer](https://github.com/Kageyana/robotracelogviewer) (MATLAB) is a Robotrace log-analysis tool.
- **Simulators:**
  - [team-raiju/line-follower-simulator](https://github.com/team-raiju/line-follower-simulator) (Python/pygame, ★6, no license): a physics model with PID, mapping, optimised-run and Pure Pursuit "robot programs" behind a `RobotLogic` interface.
  - [Koyoman/robotrace_Sim](https://github.com/Koyoman/robotrace_Sim) (Python/PySide6, MIT, ★11, 2026).
  - [yanvgf/line-follower-simulator](https://github.com/yanvgf/line-follower-simulator) (Python, ★22).
  - [vini-fda/line-follower-rs](https://github.com/vini-fda/line-follower-rs) (Rust/egui, MIT, ★18).
  - [artfulbytes/bots2d](https://github.com/artfulbytes/bots2d) (C++/Box2D, MIT, ★67): controller code can be written in C "easy to transfer to a real MCU" (software-in-the-loop), with a 60–2000 Hz update rate.
  - [nplan/gym-line-follower](https://github.com/nplan/gym-line-follower) (PyBullet/OpenAI Gym, MIT, ★127, University of Ljubljana master's thesis).
  - [BlueAndi/RadonUlzer](https://github.com/BlueAndi/RadonUlzer) (C++, MIT, Webots + Pololu Zumo, active 2026) and [BlueAndi/pyLineFollowerTrackGenerator](https://github.com/BlueAndi/pyLineFollowerTrackGenerator) (generates random Webots tracks).
  - [shimotoriharuki/robotracer_simulation_with_gazebo](https://github.com/shimotoriharuki/robotracer_simulation_with_gazebo) (Gazebo, GPL-3.0).
  - [gabrielnhn/ros2-line-follower](https://github.com/gabrielnhn/ros2-line-follower) (ROS2, camera-based on a Robotrace track, MIT, ★71).
  - [AccelRanger/line-follower-simulator](https://github.com/AccelRanger/line-follower-simulator) claims "firmware-accurate" simulation, i.e. the same code on PC and STM32H7 (★0, new, no license).
  - [mackorone/mms](https://github.com/mackorone/mms) (micromouse simulator, ★632, MIT) shows a good simulator API pattern.
- [ing-melcat/Chavalin](https://github.com/ing-melcat/Chavalin) (ESP32-C3, EDF, web telemetry + Python physics simulator, 2026, ★0) is a recent example of Wi-Fi web telemetry.

### Inferences
- For a university starter repo, the pattern "firmware control code in portable C + a desktop simulator harness (Bots2D-style SIL, or a pygame sim calling the same C via ctypes)" lets students tune before touching hardware. No mature open-source project does this specifically for velocistas, so it is a gap the university could fill.

### Gaps
- I found no maintained, widely used, cross-platform telemetry app dedicated to line followers. Existing ones are small, per-robot, and some are unmaintained (PIDfromBT 2018).

## 6. Firmware architecture (timers, loops, state machines, start module, failsafes, menus, parameter storage)

### Takeaway
The mature open-source robots share one architecture. A hardware timer or SysTick runs a fixed-rate 1 kHz control ISR (sensors → position → PID → motors). The main loop handles a menu/state machine (boot → load EEPROM → menu → calibrate → wait start → run → stop). Parameters and calibration are stored in flash-emulated EEPROM, sometimes with CRC. Failsafes include line-lost timeout, saturation detection, and timed fan stop.

### Cited Findings
- **FujitoraBot (2,988 lines of C, libopencm3, PlatformIO).** Modules: buttons, config, control, debug, delay, eeprom, encoders, leds, menu, motors, robotracer, sensors, setup, usart. The documented boot flow is: power → load EEPROM → menu (speed/suction) → calibration (reuse stored or recalibrate, with automatic validation) → save EEPROM → menu → start. The start comes from a button or DIP switch with a configurable start delay. The 1 kHz SysTick handles clock, ESC init, encoders and logging, and TIM5 runs the control ISR. — [OPRobots/FujitoraBot main.c](https://github.com/OPRobots/FujitoraBot)
- **DragonBot2 (5,814 lines of C).** Uses an 8 kHz SysTick scheduler with 8 slots (each task at 1 kHz). Inputs are an LED menu with buttons and an **RC5 infrared remote** (TSSP77038 receiver), which is how many competitions implement the "start module". Parameters persist in EEPROM emulated in internal flash, and there are separate race and debug logging profiles. Failsafe: on motor PWM or angle saturation during a race, it stops the motors and fan and blinks an error. — [OPRobots/DragonBot2](https://github.com/OPRobots/DragonBot2)
- **Kwark.** Event-driven state machine with a signal queue (`LF_SIG_ADC_DATA_UPDATED`). Modules: linefollower_config, lf_calibrate, sensors, pid, encoder, tb6612_motor, nvm (CRC-verified), scp and scp_dispatcher (circular buffer, CRC), plus a bootloader. — [konrad1s/LineFollower-Kwark](https://github.com/konrad1s/LineFollower-Kwark)
- **Semreh V2.** ESP32 Arduino with FreeRTOS tasks (`vTaskDelayUntil` fixed period), SPIFFS for map storage, BluetoothSerial, WS2812 LEDs and a buzzer. — [Tamandutech/LineFollower_SemrehV2_Code](https://github.com/Tamandutech/LineFollower_SemrehV2_Code)
- **shimotoriharuki 2024 Robotracer.** STM32CubeIDE HAL + C++ classes (`IdleStateController`, `RunningStateController`, `LineFollowing`, `VelocityControl`, `IMU`, `Logger`, `sdCard`, `SideSensor`). It runs three HAL timers (TIM6/7/10) with 1 ms callbacks (`cppFlip1ms`), logs to SD card, and has a fan motor on TIM3. — [shimotoriharuki/2024_robotracer](https://github.com/shimotoriharuki/2024_robotracer)
- **UKMARS mazerunner-core** (micromouse, Arduino/PlatformIO, MIT, ★44, maintained 2026). Per-robot config files, calibration routines and a serial command-line interpreter over Bluetooth. It is a good template for config/CLI structure even though it is a maze solver. — [ukmars/mazerunner-core](https://github.com/ukmars/mazerunner-core)
- **Bulebule** (micromouse, C/libopencm3, GPL-3.0, ★92, last push 2021) has Read-the-Docs documentation and credits Peter Harrison (micromouseonline) for motion-control resources. — [Bulebots/bulebule](https://github.com/Bulebots/bulebule); [docs](https://bulebule.readthedocs.io/)
- **Rust embedded.** [aindustriosa/RustyBugA](https://github.com/aindustriosa/RustyBugA) (Rust, MIT, ★6, 2025) is firmware for the MightyBugA line follower (Blue Pill STM32F1, `thumbv7m`, probe-rs, defmt, `cargo xtask`), from A Industriosa (Vigo, Galicia, the OSHWDem host city) and sponsored by Xunta de Galicia/AMTEGA. The board design is in [aindustriosa/RustyBugA-board](https://github.com/aindustriosa/RustyBugA-board). Also [careyi3/line_follower](https://github.com/careyi3/line_follower) (Rust, STM32L432, no license).

### Inferences
- Recommended starter architecture, synthesised from the above: `hal/` (board-specific), `drivers/` (sensors, motors, encoders, IMU, fan), `control/` (line estimator, PID, speed profile, odometry), `app/` (state machine, menu, mapping), `comm/` (framed protocol + CRC, log streaming), `storage/` (versioned parameter struct with CRC in flash), with a 1 kHz timer ISR and the rest cooperative.

### Gaps
- I found no open-source repo that implements the standard Micromouse/robot "start module" (JSumo/Japanese IR start module protocol) specifically for line followers. DragonBot2's RC5 remote is the closest.

## 7. Open-source repositories: catalogue and evaluation as a student base

### Takeaway
No single repo is a perfect university base. The best *architecture and algorithm* references are FujitoraBot (GPL-3.0, complete mapping + suction, readable C) and Kwark (MIT, clean modular STM32 with NVM/CRC/protocol/bootloader). The best *beginner* base is Pololu's QTR library and 3pi+ 2040 examples (MIT, maintained, C SDK + MicroPython). The most *advanced* references are DragonBot2 (EKF, scheduler, logging) and shimotoriharuki (LQR via MATLAB Coder), but DragonBot2 is non-commercial-licensed. License matters: several popular repos have **no license** (all rights reserved by default) and cannot legally be forked into a course repo.

### Cited Findings (metadata from GitHub API on 2026-12-07; ★ = stars)

| Repo | Platform / language | License | ★ | Last push | Contents | Notes for students |
|---|---|---|---|---|---|---|
| [pololu/qtr-sensors-arduino](https://github.com/pololu/qtr-sensors-arduino) | Arduino C++ | MIT-style (Pololu) | 150 | 2020-03 | Sensor library | Reference calibration + weighted average |
| [pololu/pololu-3pi-2040-robot](https://github.com/pololu/pololu-3pi-2040-robot) | RP2040: Pico SDK C + MicroPython | MIT | 22 | 2026-02 | Examples incl. PD line follower, gyro, encoders | Best beginner/RP2040 base |
| [pololu/zumo-2040-robot](https://github.com/pololu/zumo-2040-robot) | RP2040 C/MicroPython | MIT | 6 | 2026-02 | Examples | — |
| [pololu/pololu-3pi-plus-32u4-arduino-library](https://github.com/pololu/pololu-3pi-plus-32u4-arduino-library) | Arduino (ATmega32U4) | MIT | 18 | 2022-09 | Library + examples | — |
| [OPRobots/FujitoraBot](https://github.com/OPRobots/FujitoraBot) | STM32F405, C, libopencm3, PlatformIO | GPL-3.0 | 74 | 2024-08 | Code + PCB + 3D | Full robotracer mapping, suction, menu, EEPROM |
| [OPRobots/DragonBot2](https://github.com/OPRobots/DragonBot2) | STM32F405, C, libopencm3 | PolyForm Noncommercial 1.0 (not OSI) | 6 | 2026-11 | Code + KiCad PCB + 3D + Python tools | EKF odometry, 1 kHz scheduler, logging; WIP |
| [OPRobots/DragonBot](https://github.com/OPRobots/DragonBot) | STM32F1, C++ | GPL-2.0 | 8 | 2023-05 | Suction line follower | — |
| [OPRobots/KizaruBot](https://github.com/OPRobots/KizaruBot) | C++ | GPL-3.0 | 5 | 2023-03 | "Easily replicable" first robot | Possible beginner base |
| [OPRobots/PX-01](https://github.com/OPRobots/PX-01) | — | GPL-3.0 | 7 | 2024-10 | — | — |
| [konrad1s/LineFollower-Kwark](https://github.com/konrad1s/LineFollower-Kwark) | STM32F722, C | MIT | 15 | 2024-11 | Code + PCB/gerbers + Qt PC app + bootloader | Cleanest architecture docs; MIT |
| [NYDEREK/LineFollower_GRUZIK2.0-light](https://github.com/NYDEREK/LineFollower_GRUZIK2.0-light) | STM32F103, C, STM32CubeIDE HAL | MIT | 105 | 2024-11 | Code + KiCad PCB + App Inventor apps | Polish "LF Light" class; PD based on [sametoguten/STM32-Line-Follower-with-PID](https://github.com/sametoguten/STM32-Line-Follower-with-PID) (MIT, ★80) |
| [trteodor/LineFollower_Light](https://github.com/trteodor/LineFollower_Light) | STM32, C | MIT | 22 | 2025-07 | Polish LF Light | — |
| [EXOTIC-TEAM-MX/EVA-RT](https://github.com/EXOTIC-TEAM-MX/EVA-RT) | ATmega328P, Arduino | AGPL-3.0 | 102 | 2025-05 | Code + EasyEDA PCB + 3D | Robotracer with side marks, fan; ACRC 2025 1st/2nd |
| [shimotoriharuki/2024_robotracer](https://github.com/shimotoriharuki/2024_robotracer) | STM32F4 HAL, C/C++, MATLAB | BSD-3 | 12 | 2025-08 | Code + MATLAB control design | LQR / Kalman via MATLAB Coder |
| [shimotoriharuki/reRo_robotrace_board_public](https://github.com/shimotoriharuki/reRo_robotrace_board_public) | C | BSD-3 | 20 | — | Robotrace board | — |
| [Tamandutech/LineFollower_SemrehV2_Code](https://github.com/Tamandutech/LineFollower_SemrehV2_Code) | ESP32, Arduino/PlatformIO, FreeRTOS | **none** | 22 | 2025-02 | Code only | Mapping + SPIFFS + BT; cannot be reused without permission |
| [andreipopescufilimon/HyperLine-Robotics-Line-Follower-V3](https://github.com/andreipopescufilimon/HyperLine-Robotics-Line-Follower-V3) | JSumo XMotion (Arduino) | **none** | 46 | 2025-05 | Code + PCB + 3D | No-downforce design; InfoMatrix World winner |
| [aindustriosa/RustyBugA](https://github.com/aindustriosa/RustyBugA) | STM32F1, Rust | MIT | 6 | 2025-08 | Firmware (board in separate repo) | Rust option; Galician origin |
| [Lin-Decai/TrackBalance](https://github.com/Lin-Decai/TrackBalance) | STM32F103, C | MIT | 10 | 2026-12 | Code + tools | Pure Pursuit on pre-mapped course, BT dashboard |
| [BeauchefRoboticsChallenge/BRCito](https://github.com/BeauchefRoboticsChallenge/BRCito) | Arduino Nano | other | 8 | 2023-05 | Educational reference robot | Designed for school league training |
| [HaroldMurcia/Line_Follower](https://github.com/HaroldMurcia/Line_Follower) | ATmega328 + mbed LPC1768 | none | 7 | 2019-07 | Code + PCB + paper | Turbine activation vs speed |
| [Bulebots/bulebule](https://github.com/Bulebots/bulebule) | STM32F1, C, libopencm3 | GPL-3.0 | 92 | 2021-12 | Micromouse code + docs | Motion control reference |
| [ukmars/mazerunner-core](https://github.com/ukmars/mazerunner-core) | Arduino Nano, PlatformIO | MIT | 44 | 2026-05 | Micromouse code | Config/CLI/calibration template |

- GitHub topic `robotracer` contains essentially EVA-RT and OPRobots/PX-01, and the most-starred repos under topic `line-follower` are simulators and hobby Arduino projects, which shows the scarcity of documented competition-grade firmware. — [GitHub topic robotracer](https://github.com/topics/robotracer); [GitHub topic line-follower](https://github.com/topics/line-follower)
- Searches for Turkish ("çizgi izleyen") repos returned only small hobby projects (≤4★), e.g. [muratgodeoglu/pid-tabanli-cizgi-izleyen-robot](https://github.com/muratgodeoglu/pid-tabanli-cizgi-izleyen-robot) (GPL-3.0, PD). — [GitHub search](https://github.com/search?q=cizgi+izleyen&type=repositories)
- Spanish "velocista" repos: [XLR8-Team/XLR8-Code](https://github.com/XLR8-Team/XLR8-Code) (Arduino + turbine, 2019), [LaboratorioGluon/Velocista-Marrajo](https://github.com/LaboratorioGluon/Velocista-Marrajo), [thar/velocistaEdu](https://github.com/thar/velocistaEdu) (GPL-2.0 library for an educational velocista kit), [open-robosports/normativa-velocistas](https://github.com/open-robosports/normativa-velocistas) (open velocista rules), [4m1g0/siguelineas](https://github.com/4m1g0/siguelineas) (bricolabs, OSHWDem 2013, GPL-2.0), [asrob-uc3m/Maquiavelo](https://github.com/asrob-uc3m/Maquiavelo) (UC3M RoboFactory). — GitHub search results 2026-12-07.

### Inferences
- **Recommendation for a university starter repo.** Write new MIT/BSD code with its own architecture, modelled on Kwark (MIT: module split, NVM+CRC, protocol) and FujitoraBot (algorithms: windowed centroid, ramped speed, segment mapping). Copy code only from permissively licensed repos (Pololu QTR, 3pi 2040, Kwark, GRUZIK, ukmars). Code from FujitoraBot (GPL-3.0) forces GPL on derivatives, and DragonBot2 cannot be used commercially. The university should pick its license deliberately.
- On platform choice, STM32F4 with PlatformIO (libopencm3 or HAL) is what the Spanish top robots use, while RP2040 + Pico SDK/MicroPython (Pololu) is the gentlest entry point. ESP32 adds Wi-Fi/BLE telemetry. Rust exists (RustyBugA) but has a small community.

### Gaps
- I could not verify the OSHWDem velocista winners' code. Apart from OPRobots (Spain), I found no repos explicitly tied to OSHWDem winners.
- I found no well-documented Polish *mapping* robot repo. The Polish repos found are LF/LF Light classes using PD only.
- Activity metrics beyond last push (commits, issues) were not collected.

## 8. Educational resources (tutorials, courses, videos, papers)

### Takeaway
Structured courses specifically on *high-speed* line following are scarce. The best learning material is (a) well-commented competition repos (FujitoraBot, Kwark, DragonBot2 docs), (b) Pololu documentation and examples, (c) Japanese Robotrace blogs and school reports on mapping and speed planning, (d) micromouse motion-control literature, and (e) a handful of academic papers.

### Cited Findings
- Pololu 3pi User's Guide, "Example Project #1: Line Following" (PID line-following walkthrough) (search snippet). — [Pololu 0J21/7.c](https://www.pololu.com/docs/0J21/7.c)
- Japanese Robotrace software articles: [cpu4edu ロボトレーサーのソフトウェア](https://cpu4edu.net/articles/26004.shtml), [rt-shop 37th All Japan Robotrace report](https://www.rt-shop.jp/blog/archives/8457), [usamimi ライントレース開発日誌](http://www.usamimi.info/~isys/cgi-bin/adiary/adiary.cgi/linetrace/), and the robot-control slide deck [学ロボの制御](https://www.slideshare.net/slideshow/ss-126596414/126596414) (search snippets).
- Polish KoNaR (Wrocław University of Science and Technology) line follower reports: [lf_tiger.pdf](https://konarch.konar.pwr.edu.pl/download/linefollower/lf_tiger.pdf), [lolek.pdf](https://konarch.konar.pwr.edu.pl/download/linefollower/lolek.pdf) (search snippets).
- Videos: Kwark demo ([YouTube](https://www.youtube.com/watch?v=Kh0NfI-lTgY)), EVA-RT test ([YouTube](https://youtu.be/mkbgixV5h3M)), HyperLine V3 ([YouTube](https://www.youtube.com/watch?v=Agkfs_FI15A)), Murcia turbine robot ([YouTube](https://www.youtube.com/watch?v=WEFnlVYAbBk)). All are linked from their repos.
- Academic papers:
  - Murcia et al. 2018 (Springer CCIS 916) — [link](https://link.springer.com/chapter/10.1007/978-3-030-00353-1_41)
  - IEEE 2025 high-speed LF with curvature-based velocity — [link](https://ieeexplore.ieee.org/iel8/11244727/11244614/11244757.pdf)
  - Kim & Prakapovich 2021 GA-tuned PID — [DOAJ](https://doaj.org/article/fd8f924cf19f401abbf65f907a5b3d52)
  - arXiv 2111.04149 PID optimisation for low-cost LF — [link](https://arxiv.org/pdf/2111.04149)
  - Q-learning line follower — [arXiv 2001.08841](https://arxiv.org/pdf/2001.08841)
  - Quadratic-fit line estimation — [EMO PDF](https://www.emo.org.tr/ekler/715e50cd216c231_ek.pdf)
- Bulebule documentation (micromouse, a motion-control learning resource) — [bulebule.readthedocs.io](https://bulebule.readthedocs.io/); UKMARS PlatformIO setup guide — [ukmars.org](https://ukmars.org/resources/platformio-vscode-windows/).

### Inferences
- A course could be sequenced around the repos: Pololu 3pi 2040 (weeks 1–3: sensors and PD), then a simulator (team-raiju or Bots2D) for tuning and mapping, then an STM32 platform following the Kwark/FujitoraBot architecture for encoders, cascade, mapping and suction.

### Gaps
- I could not reach pololu.com, IEEE Xplore, arXiv or vendor blogs (e.g. the RoboRaptor article on [robo.com.cy](https://robo.com.cy/blogs/blog/roboraptor-the-engineering-behind-a-modular-competition-line-follower), which per a search snippet describes first-lap curvature mapping and speed profiles) to verify full texts.
- I identified no YouTube *series* (multi-episode course) dedicated to competition velocistas with certainty.
