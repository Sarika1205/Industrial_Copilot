# Infrared Thermography Inspection Procedure

**Doc DOC-THM-007 Rev C**
Northbridge Components, Plant 2 - Reliability Engineering
Thermographer: ITC Level I minimum. Reports reviewed by Level II.

## 1. Purpose
- Find electrical and mechanical heat anomalies before failure.
- Set uniform severity classes, emissivity values, and reporting.

## 2. Scope
- Electrical: switchgear, MCCs, panelboards, transformers, disconnects, busways, cable terminations, capacitor banks, VFDs.
- Mechanical: motor bearings, gearboxes, couplings, pump housings, fan bearings, belts, conveyor idlers.
- Process: furnaces, steam traps, refractory, insulation, compressors, heat exchangers.

## 3. Equipment
### 3.1 Cameras
| Camera | Resolution | Use |
|---|---|---|
| IR-1 | 320 x 240, 0.05 C NETD | Route |
| IR-2 | 640 x 480, 0.03 C NETD | Substation, detail |
| IR-3 | 160 x 120, pocket | Operator rounds |

- Temperature range: -20 to +650 C. Accuracy plus or minus 2 C or 2 % of reading.
- Lens: 24 degree standard; 12 degree telephoto for MV gear.
- Calibration: every 12 months by manufacturer. Check against a blackbody source at 100 C every 6 months.

### 3.2 Accessories
- Handheld contact thermometer (K-type), IR windows (CaF2) on switchgear where installed, black electrical tape (emissivity 0.95), clamp-on ammeter.

## 4. Safety
> WARNING: Open-panel thermography on energized equipment is energized work. Use arc-rated PPE as per the equipment label (see DOC-ELE-004 section 8). Do not open covers alone.

- Two-person rule for open panels. One person (qualified electrician) opens and closes the enclosure.
- Stay outside the arc flash boundary unless PPE is worn.
- IR window panels let the survey go ahead with the door closed.
- Tripping and slipping hazard: keep eyes on the walk path, not only on the camera screen.

## 5. Survey Frequency
### 5.1 Electrical
| Equipment | Frequency |
|---|---|
| Main switchgear, MV gear | Every 6 months |
| MCCs and panelboards over 100 A | Every 12 months |
| Critical feeders (chiller, presses P5-P6) | Every 6 months |
| Transformers | Every 12 months |
| Capacitor banks and VFDs | Every 12 months |
| After repair or new installation | Within 30 days at full load |

### 5.2 Mechanical
| Equipment | Frequency |
|---|---|
| Critical motors and pumps | Monthly |
| Fans and gearboxes | Quarterly |
| Conveyors and idlers | Every 6 months |
| Steam traps | Annually |
| Roofs and insulation | Every 3 years |

## 6. Survey Conditions
### 6.1 Load
- Electrical surveys with the equipment at 40 % or more of rated load, ideally 60 % or more, and for at least 3 hours before.
- Record the load current at the time (clamp meter) for each circuit.
- Correct for load: delta-T at rated load is about delta-T measured x (I rated / I measured)^2.
- Example: 6 C rise at 50 % load corresponds to 6 x (1/0.5)^2 = 24 C at full load.

### 6.2 Environment
- Indoors: avoid fans blowing on targets.
- Outdoors: no rain, wind below 5 m/s (11 mph), no direct sun for solar-affected targets (survey at dawn or after sunset).
- Ambient temperature recorded.
- Humidity above 85 %: reduce distance.

### 6.3 Mechanical machines
- Run at normal load at least 30 minutes to reach thermal steady state.

## 7. Camera Settings
- Emissivity set per section 8 for the target.
- Reflected apparent temperature: crumpled aluminium foil method or set to ambient.
- Distance, humidity and atmospheric temperature entered.
- Span: adjust level and span manually to find hot spots; use auto only to start.
- Palette: iron or rainbow for survey; grayscale for analysis.
- Focus on the target. Out-of-focus images under-read temperature by up to 10 %.
- Spot size: target size must be at least 3 x the spot size of the pixel (IFOV). At 5 m with 1.3 mrad IFOV, spot is 6.5 mm.

## 8. Emissivity
### 8.1 Table (long wave, 8 to 14 micron)
| Material and surface | Emissivity |
|---|---|
| Electrical tape, black, vinyl | 0.95 |
| Paint, flat black, matte | 0.95 |
| Paint, glossy, any color | 0.90 |
| Painted steel enclosure | 0.90 |
| Steel, oxidized, rusted | 0.80 |
| Steel, bright, machined | 0.20 |
| Cast iron, oxidized | 0.70 |
| Aluminium, anodized | 0.77 |
| Aluminium, oxidized | 0.30 |
| Aluminium, polished | 0.05 |
| Copper, oxidized (dark) | 0.65 |
| Copper, polished | 0.03 |
| Copper bus bar with oxide coating | 0.60 |
| Brass, polished | 0.05 |
| Ceramic insulator | 0.90 |
| Porcelain, glazed | 0.92 |
| Rubber | 0.93 |
| Plastic, PVC | 0.93 |
| Human skin | 0.98 |
| Water | 0.96 |
| Brick | 0.93 |
| Concrete | 0.94 |
| Glass | 0.92 (opaque in long wave; do not see through) |

### 8.2 Practice
- Shiny metal reads low and reflects. Never trust bare, bright metal readings.
- Use tape (0.95) on shiny parts: stick, wait 10 minutes for temperature equalization, read.
- Where tape cannot be used (live), use delta-T comparisons on identical components under the same view angle.
- Avoid viewing angles over 30 degrees from perpendicular on low-emissivity targets.

### 8.3 Fuses, lugs
- Typical lug: tin-plated copper, e = 0.6 to 0.7. Insulated lug cover: e = 0.9.
- Read on the insulation, or the bolt head if it is oxidized, for relative comparison.

## 9. Severity Classes for Electrical Connections
### 9.1 Delta-T (similar components, same load)
| Priority | Delta-T vs. similar component | Delta-T vs. ambient | Action |
|---|---|---|---|
| 1 Possible deficiency | 1 to 3 C | 1 to 10 C | Note and retest at next survey; correct within 12 months |
| 2 Probable deficiency | 4 to 15 C | 11 to 20 C | Repair at next scheduled outage, within 3 months |
| 3 Deficiency | 16 to 39 C | 21 to 40 C | Repair as soon as possible, within 2 weeks |
| 4 Major discrepancy | 40 C and over | over 40 C | Repair immediately; shut down if safe |

- Basis: NETA MTS table 100.18, adjusted per Plant 2 history. Use delta-T vs. similar components when the similar phases are at the same load. Use delta-T vs. ambient when no similar component exists.
- Absolute temperature limits override delta-T class (section 10).

### 9.2 Additional rules
- Phase-to-phase imbalance on a three-phase connection over 3 C at 50 % load or more: investigate even if class 1.
- A hot spot appearing only on one phase at the termination: likely a loose connection. All phases uniformly warm: overload or high contact resistance everywhere; check current.
- A hot spot at a fuse barrel but not at the clip: fuse ageing or overload. Hot at clip: loose clip.

## 10. Absolute Temperature Limits (reference)
### 10.1 Electrical components
| Component | Max continuous temperature | Alarm at |
|---|---|---|
| Copper conductor, 75 C rated insulation | 75 C | 65 C |
| Copper conductor, 90 C rated | 90 C | 80 C |
| Breaker terminal (molded case) | 75 C rise 50 C over ambient | 90 C measured |
| Bus bar, bolted joint | 70 C rise over 40 C ambient (110 C) | 90 C |
| Power transformer winding, dry type, Class 220 | 150 C rise | 130 C surface above 40 C ambient |
| Transformer oil top, ONAN | 65 C rise (105 C) | 85 C |
| Fuse clip | 90 C | 75 C |
| Capacitor can | 55 C | 45 C |
| VFD heat sink | 85 C (drive trip typically 95 to 100 C) | 75 C |

### 10.2 Motors
| Item | Limit |
|---|---|
| Class B insulation, 80 K rise at 40 C ambient | Winding 130 C; frame about 80 C |
| Class F insulation, 105 K rise | Winding 155 C; frame about 90 to 100 C |
| Class H insulation | Winding 180 C |
| Motor frame surface alert | 80 C |
| Motor frame surface alarm | 90 C |
| Motor frame delta-T vs. identical motor | 10 C alert, 20 C alarm |
| End bell near bearing | See section 11 |

- Winding temperature rises 10 C above rating cuts insulation life in half.

### 10.3 Panels
- Hot spot inside a 480 V MCC bucket over 90 C: priority 4.
- Door surface above 50 C: investigate cooling.
- Panel air temperature above 40 C: ventilation fault.

## 11. Bearing Temperature Thresholds
### 11.1 Surface temperature at the bearing housing
| Level | Temperature | Action |
|---|---|---|
| Normal | below 70 C | None |
| Alert | 70 to 85 C | Check lubrication, add to vibration watch |
| Alarm | 85 to 95 C | Inspect within 1 week, plan replacement |
| Critical | over 95 C | Stop machine; check |

- Bearing outer ring is warmer than the housing by 5 to 10 C.
- Temperature rise above ambient: 40 to 50 C rise is typical. 60 C and above is concern.
- Delta-T between DE and NDE bearings of the same motor: over 10 C, investigate.
- Compare similar machines on the same duty (same speed, load).
- Grease temperature limit: lithium complex 130 C, polyurea 150 C (see DOC-LUB-006).
- Temperature rise appears late in the bearing life (stage 4). Use vibration for early detection.

### 11.2 Gearboxes and couplings
- Gearbox oil sump alert 80 C, alarm 90 C (mineral oil ISO VG 220).
- Coupling hot spot: misalignment; elastomer coupling alarm 70 C.

### 11.3 Belts and sheaves
- Belt surface alarm 60 C. Slip heats sheave; compare with the idle sheave.

## 12. Route Design
### 12.1 Route sheets
- Route named by area: THM-E-SWG (switchgear), THM-E-MCC, THM-M-MOT (motors).
- Each stop has: location, equipment tag, view angle, distance, emissivity, normal range, last image.

### 12.2 Standard views
- MCC: one image per bucket row, then close-ups on breakers and lugs.
- Switchgear: line side and load side, each phase, bus joints.
- Transformers: bushings, tap changer, radiators (oil temp gradient), cooling fans.
- Motors: DE and NDE bearing housing, windings via frame (mid frame), fan cowl, terminal box.

### 12.3 Image capture
- Capture IR image and visual image at each finding.
- Use the same angle and distance as the last survey.
- Minimum 4 images per piece for a finding: wide, close, visual, reference component.

## 13. Procedure
1. Obtain permit and plan: confirm equipment loaded, check PPE categories (DOC-ELE-004).
2. Check the camera: battery, SD card, calibration due date, emissivity default.
3. Check the environment: airflow, reflected sources, ambient.
4. Open enclosures (qualified electrician) or use IR window.
5. Scan each component. Look for thermal patterns: hot spots, imbalance, gradients.
6. Capture images of any anomalies and of normals for baseline.
7. Record load current and ambient at each stop.
8. Close enclosures. Check nothing is left.
9. Download data and analyze in the software the same day.
10. Issue report within 5 working days (critical findings immediately).

## 14. Analysis Techniques
### 14.1 Comparison
- Phase to phase: same connection on L1, L2, L3.
- Component to similar component: same type, load.
- Component to baseline: same component last survey.

### 14.2 Pitfalls
- Reflections: low-emissivity surfaces mirror other heat sources. Move and see if the spot moves.
- Solar heating: outdoor items for hours after sun.
- Wind cooling: reduces apparent delta-T.
- Thermal mass: recently started machines.
- Wrong emissivity: under-reading bare copper.
- Reading through glass or plastic panel covers. They are opaque in long-wave IR.

### 14.3 Load correction
- Heat from resistance is proportional to I squared. Use the load correction formula in 6.1 only when load is 40 % to 100 %. Do not extrapolate from below 40 %.

## 15. Reporting
### 15.1 Content
- Equipment tag, location, date, ambient, load, thermographer, camera ID.
- Image pair (IR plus visual) with markers.
- Max temperature, reference temperature, delta-T, emissivity, class.
- Probable cause.
- Recommended action and due date.
- Photo after repair.

### 15.2 Critical notification
- Class 4 findings: phone to the Electrical Maintenance Supervisor and the Shift Manager at once, then by email within 1 hour.

### 15.3 Work orders
- Class 4: emergency WO. Class 3: priority 2, within 14 days. Class 2: priority 3, within 90 days. Class 1: noted in trend.
- WO category THM-REPAIR. After repair, rescan within 7 days. Close only if delta-T under 3 C and note.

### 15.4 KPIs
| KPI | Target |
|---|---|
| Survey completion | 100 % of route points per year |
| Class 3 and 4 repair completion on time | 95 % |
| Repeat findings within 12 months | below 5 % |
| Report issue time | 5 working days |

## 16. Typical Findings Reference
| Finding | Probable cause | Repair |
|---|---|---|
| Single phase lug hot, others normal | Loose or corroded termination | Clean, retorque to specification, replace lug |
| All three phases uniformly hot at breaker | Overload or undersized conductor | Check load, check breaker |
| Hot fuse clip | Poor clip tension | Replace clips |
| Hot bus joint | Loose bolts, corrosion | Disassemble, clean, apply joint compound, torque |
| One bushing hot on transformer | Internal connection | Oil analysis (DGA), schedule outage |
| Transformer hot radiator bottom | Blocked radiators | Clean or check valves |
| Motor DE bearing 20 C above NDE | Misalignment, lubricant | Check alignment, vibration |
| Warm spot on motor frame | Rotor bar, winding fault | Current signature test |
| Cool spot in a duct heater | Failed element | Replace |
| Steam trap cold on the outlet | Blocked | Replace |
| Hot pipe elbow in compressed air line | Restriction | Inspect |

## 17. Torque Values (for corrected connections, Class 8.8 bolt)
| Bolt size | Torque N-m |
|---|---|
| M6 | 6 |
| M8 | 14 |
| M10 | 28 |
| M12 | 50 |
| M16 | 120 |

- Use calibrated torque tool. Mark with torque stripe. Recheck after 24 hours of load (re-scan).

## 18. Training
- Thermographers: ITC Level I course (32 hours), recertification every 5 years.
- Level II for reviewers of class 3 or 4 findings.
- NFPA 70E training every 3 years for those who open panels.

## 19. Related Documents
- DOC-ELE-004 Electrical Isolation and Verification
- DOC-VIB-005 Vibration Analysis Handbook
- DOC-LUB-006 Bearing Lubrication Practice
- NETA MTS 2019, ASTM E1934, ISO 18434-1

## Revision History
| Rev | Date | Change | By |
|---|---|---|---|
| A | 2019-05-20 | Initial | J. Moreau |
| B | 2022-03-14 | Emissivity table extended; bearing thresholds | J. Moreau |
| C | 2025-09-08 | Load correction; severity actions and report timing | R. Tanaka |
