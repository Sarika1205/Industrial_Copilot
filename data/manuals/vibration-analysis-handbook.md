# Vibration Analysis Handbook

**Doc DOC-VIB-005 Rev E**
Northbridge Components, Plant 2 - Reliability Engineering
Author: Condition Monitoring Analyst, CAT II (ISO 18436-2) | Reviewer: Reliability Engineer

## 1. Purpose and Scope
- Define how route data are taken, judged and trended on rotating machines at Plant 2.
- Covers pumps, fans, motors, gearboxes, compressors, spindles. Reciprocating and slow-speed (below 120 RPM) machines are in appendix B.

## 2. Measurement Basics
### 2.1 Quantities
| Quantity | Unit | Best for | Frequency range |
|---|---|---|---|
| Acceleration | g peak (or m/s2) | Bearings, gear mesh, early defects | above 1 kHz |
| Velocity | mm/s RMS (or in/s peak) | Overall machine health, unbalance, misalignment | 10 Hz to 1 kHz |
| Displacement | micron pk-pk | Shaft and sleeve bearings, low speed | below 10 Hz |

- Convert: V (mm/s peak) = 1.414 x V (mm/s RMS). 1 in/s peak = 25.4 mm/s peak = 17.96 mm/s RMS.

### 2.2 Sensors
- Accelerometer, 100 mV/g, 0.5 Hz to 10 kHz, magnetic or stud mount.
- Stud mount for permanent points, magnet for route points if flat and clean.
- Handheld probe: not acceptable above 1 kHz.
- Mount at bearing housing, load zone, in three directions: horizontal (H), vertical (V), axial (A).

### 2.3 Measurement settings
| Setting | Value |
|---|---|
| Fmax (route spectrum) | 1,000 Hz for most, 2,000 Hz for gearboxes and high-speed motors |
| Lines of resolution | 3,200 (1,600 for fast route) |
| Averages | 4, 50 % overlap |
| Window | Hanning |
| Overall | 10 to 1,000 Hz velocity RMS (ISO 10816 band) |
| Demodulation | 1 to 10 kHz bandpass for envelope |

## 3. ISO 20816 Severity Zones
### 3.1 Zones
- Zone A: new machines just commissioned.
- Zone B: unrestricted long-term operation acceptable.
- Zone C: unsatisfactory for long-term continuous operation; limited period until remedy is found.
- Zone D: vibration severe enough to cause damage. Stop.

### 3.2 ISO 20816-3 boundaries, velocity mm/s RMS, rigid foundation
| Machine group | A/B | B/C | C/D |
|---|---|---|---|
| Group 1: large machines, 300 kW to 50 MW, or shaft height 315 mm and above | 2.3 | 4.5 | 7.1 |
| Group 2: medium machines, 15 kW to 300 kW, shaft height 160 to 315 mm | 1.4 | 2.8 | 4.5 |

- Flexible foundation (large fan on steel frame, roof-mounted): Group 1: 3.5 / 7.1 / 11.0, Group 2: 2.3 / 4.5 / 7.1.

### 3.3 Plant 2 machine classes (legacy ISO 10816-1, still used on route sheets)
| Class | Description | Good (A) up to | Satisfactory (B) up to | Unsatisfactory (C) up to | Unacceptable (D) above |
|---|---|---|---|---|---|
| I | Small machines up to 15 kW | 0.71 | 1.8 | 4.5 | 4.5 |
| II | Medium 15 to 75 kW, no special foundation | 1.12 | 2.8 | 7.1 | 7.1 |
| III | Large rigid foundation, 75 kW and up | 1.8 | 4.5 | 11.2 | 11.2 |
| IV | Large turbo machines on flexible foundations | 2.8 | 7.1 | 18.0 | 18.0 |

(mm/s RMS, 10 Hz to 1 kHz)

### 3.4 Class assignments (examples)
- Class I: coolant pumps CP-01 to CP-18 (3 to 11 kW), lab fans.
- Class II: Line 2 conveyors drives, hydraulic pumps HPU-4 to HPU-12 (22 to 55 kW).
- Class III: main compressor motors C-1, C-2 (90 kW), dust collector fan DC-1 (75 kW), press flywheel drives.
- Class IV: cooling tower fan CT-2 on steel frame, chiller compressor motor.

### 3.5 Plant alarm setpoints (route and online)
| Level | Setpoint rule |
|---|---|
| Alert (yellow) | Zone B/C boundary or 1.5 x baseline, whichever is lower |
| Alarm (red) | Zone C/D boundary or 2.5 x baseline |
| Trip (online) | Zone D, 1.25 x alarm for 30 s |

- Baseline = average of the first three healthy measurements after commissioning, repair or overhaul.
- Bearing envelope (gE or g): alert 0.5 g, alarm 1.0 g (enveloped acceleration, 1 to 10 kHz band).
- Acceleration overall (peak): alert 3 g, alarm 6 g.

## 4. Fault Signatures
### 4.1 Table
| Fault | Frequency | Direction | Notes |
|---|---|---|---|
| Unbalance | 1X | Radial, H over V | Phase stable, amplitude rises with speed squared |
| Bent shaft | 1X and 2X | Axial high | Axial phase 180 degrees across bearing |
| Angular misalignment | 1X, 2X, 3X | Axial | 180 degrees axial phase across coupling |
| Parallel misalignment | 2X dominates | Radial | 180 degrees radial phase across coupling |
| Mechanical looseness | 1X to 10X, sub-harmonics 0.5X, 1.5X | Radial | Phase unstable, truncated waveform |
| Soft foot | 1X, 2X | Radial | Changes with bolt release |
| Rolling bearing defect | BPFO, BPFI, BSF, FTF | Radial | See section 5 |
| Gear mesh | GMF = teeth x RPM | Radial | Sidebands at 1X of faulty gear |
| Belt | 1X belt, 2X belt, belt frequency | Radial | Belt freq = pi x D x RPM / L |
| Electrical | 1X and 2X line frequency (100 or 120 Hz) | Radial | Disappears at power off |
| Rotor bar | Pole pass frequency sidebands about 1X | Radial | Current analysis confirms |
| Oil whirl | 0.38X to 0.48X | Radial | Sleeve bearings |
| Cavitation | Broadband random high-frequency | Radial | Pumps |
| Blade pass | Blades x RPM | Radial | Fans, pumps |

### 4.2 Harmonics
- Harmonics (2X, 3X ... ) indicate looseness or rubbing when many are present with a 0.5X family.
- A fault with more than 5 harmonics above 20 % of 1X = high severity.
- Sidebands spaced at running speed around BPFI show load-zone modulation of an inner race defect.

### 4.3 Line frequency
- Plant supply 60 Hz. Two-pole frequency 120 Hz, slip frequency = sync RPM - actual RPM.
- Pole pass frequency (Fp) = slip frequency x number of poles.
- Rotor bar pass frequency = number of rotor bars x RPM.

## 5. Bearing Fault Frequencies
### 5.1 Formulas
Let N = number of rolling elements, d = ball (roller) diameter, D = pitch diameter, phi = contact angle, f = shaft frequency (Hz) = RPM / 60.

| Frequency | Formula |
|---|---|
| FTF (cage) | f/2 x (1 - (d/D) cos phi) |
| BPFO (outer race) | N/2 x f x (1 - (d/D) cos phi) |
| BPFI (inner race) | N/2 x f x (1 + (d/D) cos phi) |
| BSF (ball spin) | D/(2d) x f x (1 - ((d/D) cos phi)^2) |

- Check: BPFO + BPFI = N x f.
- Rule of thumb: BPFO is about 0.4 N x f, BPFI is about 0.6 N x f.
- 2 x BSF is the ball defect frequency seen in the spectrum (each ball hits both races per revolution).

### 5.2 Bearing coefficient table (multiples of shaft speed)
| Bearing | N | BPFO | BPFI | BSF | FTF |
|---|---|---|---|---|---|
| 6203 | 8 | 3.05 | 4.95 | 1.99 | 0.38 |
| 6205 | 9 | 3.58 | 5.42 | 2.36 | 0.40 |
| 6206 | 9 | 3.57 | 5.43 | 2.30 | 0.40 |
| 6208 | 9 | 3.56 | 5.44 | 2.27 | 0.40 |
| 6305 | 8 | 3.07 | 4.93 | 1.99 | 0.38 |
| 6309 | 8 | 3.07 | 4.93 | 1.99 | 0.38 |
| 6312 | 8 | 3.08 | 4.92 | 2.00 | 0.39 |
| NU210 | 14 | 5.79 | 8.21 | 3.38 | 0.41 |
| 22212 E | 14 | 6.13 | 7.87 | 3.33 | 0.44 |
| 22216 E | 13 | 5.58 | 7.42 | 2.99 | 0.43 |

- Always confirm with the bearing database for the exact manufacturer part. Values are for planning.

### 5.3 Worked example
- Motor 4-pole, 1,780 RPM, 6309 drive-end bearing.
- f = 1780 / 60 = 29.67 Hz.
- BPFO = 3.07 x 29.67 = 91.1 Hz.
- BPFI = 4.93 x 29.67 = 146.3 Hz.
- FTF = 0.38 x 29.67 = 11.3 Hz.
- Peaks at 91 Hz, 182 Hz, 273 Hz in the spectrum with a rising noise floor point to outer race defect.

### 5.4 Bearing life stages (SKF four-stage model)
| Stage | Indicators | Typical remaining life |
|---|---|---|
| 1 | Ultrasonic 250 to 350 kHz, high-frequency (gSE, envelope) rise | months |
| 2 | Bearing natural frequencies excited (2 to 5 kHz), small peaks | weeks to months |
| 3 | BPFO or BPFI and harmonics visible, sidebands appear | weeks |
| 4 | 1X and 2X rise, noise floor raised, random broad band | days; plan replacement now |

- Temperature rise appears only in stage 4. Do not use temperature to detect early failure.

## 6. Envelope and Demodulation
- Use for bearing faults hidden below gear and unbalance energy.
- Band-pass 1 to 10 kHz for bearings under 3,000 RPM. For machines above 3,600 RPM, 2 to 20 kHz.
- Peak at BPFO with harmonics, no sidebands = outer race.
- Peak at BPFI with 1X sidebands = inner race.
- Peak at 2 x BSF with FTF sidebands = rolling element.
- Peak at FTF = cage defect or loose cage.

## 7. Route Practice
### 7.1 Route frequency
| Machine criticality | Route frequency |
|---|---|
| A (production stop within 1 h) | Online monitoring plus monthly review, or route every 14 days |
| B (stop affects line output) | Monthly |
| C (standby, general service) | Quarterly |
| D (run to failure, non-critical) | Not routed; walk-around only |

- After any repair, lubrication change or realignment: take a new baseline within 7 days.
- Increase route to weekly when an alert is reached; daily when an alarm is reached.

### 7.2 Route set-up
- Route name = area, e.g. R-LN3-MECH (Line 3 mechanical).
- Points labelled as: machine tag, bearing, direction (e.g. C1-MOT-DE-H).
- Machine running within plus or minus 5 % of its normal speed and load; record speed and load.
- Same load and speed conditions for each reading.

### 7.3 Data collection quality check
- Reject data when: ski slope low-frequency rise in spectrum (sensor overload), time waveform clipped, flat line.
- Recollect if overall differs by more than 30 % from the previous reading without a reason.

### 7.4 Stations
- Overlapped cycles: 30 to 40 stations per technician per shift.
- Time per point: 30 s measure, 15 s move.

## 8. Alarm Management
- Alarm bands set at machine class on first import, then personalized after 3 baselines.
- Spectral bands (band alarms): 0.3 to 0.8X, 0.8 to 1.2X, 1.2 to 2.2X, 2.2 to 5X, 5X to 1 kHz. Each assigned alert and alarm values per machine.
- Alerts reviewed by the analyst within 3 working days. Alarms within 24 hours.
- Action tags in CMMS: INSPECT, LUBRICATE, BALANCE, ALIGN, REPLACE.

## 9. Trending
### 9.1 Practice
- Trend overall velocity, acceleration overall, enveloped acceleration and band values.
- Minimum 6 months of history, or 6 readings, before predicting.
- Look for step changes (looseness, damage), steady ramps (wear) and cycles (process).

### 9.2 Rate of change
| Change over 30 days | Meaning |
|---|---|
| Under 10 % | Normal |
| 10 to 25 % | Watch, shorten route interval |
| 25 to 50 % | Alert, plan inspection |
| Over 50 % | Alarm, action within 5 days |

- Doubling of overall in a month: treat as alarm regardless of absolute level.

### 9.3 Remaining life
- Use linear or exponential regression for the envelope trend. Predict to the alarm level.
- Report predicted window as "date range at 80 % confidence."

## 10. Balancing and Alignment References
### 10.1 Balance grades (ISO 21940-11)
| Grade | Machine | e x omega (mm/s) |
|---|---|---|
| G 6.3 | Pump impellers, fan rotors, motor rotors general | 6.3 |
| G 2.5 | Turbines, compressor rotors, machine tool drives | 2.5 |
| G 1 | Grinder drives, small motor armatures | 1.0 |

- Residual unbalance U (g-mm) = 9549 x G x M / n, where M = rotor mass (kg), n = RPM.
- Field balance: single-plane for width/diameter below 0.5. Use trial weight method with phase.

### 10.2 Alignment tolerance (shaft, laser)
| Speed (RPM) | Offset (mm) acceptable | Angle (mm/100 mm) |
|---|---|---|
| 600 to 1,000 | 0.10 | 0.10 |
| 1,000 to 2,000 | 0.07 | 0.07 |
| 2,000 to 3,600 | 0.05 | 0.05 |
| over 3,600 | 0.03 | 0.03 |

- Soft foot: under 0.05 mm per foot.

## 11. Reporting
### 11.1 Report fields
- Machine tag, date, speed, load.
- Overall values by point.
- Finding: fault, severity (1 to 4), evidence (spectrum, waveform, phase).
- Recommendation: action, deadline, parts.
- Follow-up reading date.

### 11.2 Severity scale
| Severity | Meaning | Action time |
|---|---|---|
| 1 Slight | Minor change | Monitor |
| 2 Moderate | Fault present | Schedule at next planned stop |
| 3 Serious | Fault developed | Repair within 2 weeks |
| 4 Critical | Imminent failure | Immediate stop or repair within 48 h |

### 11.3 Distribution
- Critical findings reported to the Maintenance Supervisor and Operations Manager by phone and email on the same day.

## 12. Online Monitoring
- Permanent accelerometers on C-1, C-2, DC-1, CT-2, P5 and P6 main motors, and chiller CH-1.
- Sampling interval: overall every 1 minute, spectra every 15 minutes, waveforms every 6 hours or on alarm.
- Transmitted over OPC UA to the historian. Alarm to CMMS email.

## 13. Common Mistakes
- Using velocity RMS limits for acceleration readings.
- Taking data at different load.
- Ignoring axial readings.
- Replacing the bearing for a looseness fault.
- Setting alarms from the datasheet only, without a baseline.

## 14. Special Cases
### 14.1 Variable speed drives
- Take data at the most common speed. Record the RPM for all readings.
- If speed changes by over 5 %, normalize order-based alarms.

### 14.2 Gearboxes
- GMF = teeth x input RPM / 60. Sidebands spaced at 1X shaft indicate eccentricity.
- Alert on GMF amplitude over 1.5 x baseline, or sideband growth.
- Oil analysis and wear debris used with vibration.

### 14.3 Slow speed (below 120 RPM)
- Use time waveform and low-frequency high-resolution (Fmax 100 Hz, 6,400 lines).
- Use acceleration with high sensitivity (500 mV/g).

### 14.4 Sleeve bearings
- Use proximity probes (shaft displacement). Alarm at 50 % of clearance, trip at 75 %.

## 15. Training and Qualification
- Analysts: Category II certification, renewed every 5 years.
- Route technicians: 3-day sensor placement and data quality course.
- Annual review of five case histories as a team.

## 16. Related Documents
- DOC-LUB-006 Bearing Lubrication Practice
- DOC-THM-007 Thermography Inspection Procedure
- ISO 20816-1, -3, ISO 18436-2, ISO 21940-11

## Revision History
| Rev | Date | Change | By |
|---|---|---|---|
| A | 2016-09-08 | Initial | S. Hartmann |
| B | 2018-04-23 | Added bearing coefficient table | S. Hartmann |
| C | 2020-02-14 | Route frequency by criticality | P. Venkataraman |
| D | 2022-11-03 | Zone limits updated to ISO 20816-3 | P. Venkataraman |
| E | 2025-04-07 | Online monitoring section; rate-of-change table | P. Venkataraman |
