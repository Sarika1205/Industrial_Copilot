# Bearing Lubrication Practice

**Doc DOC-LUB-006 Rev B**
Northbridge Components, Plant 2 - Lubrication Program
Prepared by: Lubrication Technician Lead. Read by: all greasing technicians, planners.

Rule one: grease only what the route card says, with the quantity on the card. More is not better.

## 1. Program Basics
### 1.1 Goals
- Right grease, right quantity, right interval, right place, clean.
- Cut bearing failures caused by lubrication. At Plant 2, lubrication was the root cause in 38 % of bearing failures between 2021 and 2023 (CMMS RCA codes B-LUB-1 to B-LUB-4).

### 1.2 Equipment
- Grease guns marked with one grease type only (color tag and label).
- Counted-shot grease guns: 1 shot = 1.0 g (verified by weighing 10 shots; tolerance plus or minus 10 %).
- Fittings: 1/8 in NPT or M6 zerk, flush type on guarded areas.
- Ultrasonic grease meter UL-3 with headphones.
- Cleaning wipes and fitting caps.

### 1.3 Color coding of guns and fittings
| Grease | Color |
|---|---|
| Polyurea, ISO NLGI 2 (electric motors) | Red |
| Lithium complex EP, NLGI 2 (general) | Blue |
| Lithium complex EP, NLGI 1 (central systems) | Light blue |
| Calcium sulfonate, NLGI 2 (wet / washdown) | Green |
| High temperature PFPE, NLGI 2 (ovens) | Yellow |
| Food grade NSF H1, NLGI 2 | White |

## 2. Grease Selection
### 2.1 Approved list
| Application | Grease | Base oil viscosity at 40 C | Thickener | NLGI |
|---|---|---|---|---|
| Electric motors up to 150 C | Polyurea EM | 100 cSt | Diurea | 2 |
| General bearings, fans, pumps | EP lithium complex | 220 cSt | Lithium complex | 2 |
| Washdown, wet, outdoor | Calcium sulfonate complex | 220 cSt | Calcium sulfonate | 2 |
| Slow and heavy-load, shock | EP with 3 % MoS2 | 460 cSt | Lithium complex | 2 |
| Central lube lines | EP lithium | 150 cSt | Lithium complex | 1 |
| Oven conveyor, 200 to 260 C | PFPE | 400 cSt | PTFE | 2 |
| Food-contact areas | NSF H1 | 100 cSt | Aluminium complex | 2 |

### 2.2 Choosing by speed factor
- Speed factor (n x dm) = RPM x mean diameter (mm), where dm = (bore + OD) / 2.
- Under 100,000 n x dm: NLGI 2 and base oil 150 to 460 cSt.
- 100,000 to 500,000: NLGI 2, base oil 68 to 150 cSt.
- Over 500,000: NLGI 2, base oil under 68 cSt, speed-rated grease only.

### 2.3 Temperature
- Lithium complex: continuous maximum 130 C.
- Polyurea: 150 C.
- Calcium sulfonate: 160 C.
- PFPE: 260 C.
- Each 15 C above 70 C halves the grease life.

## 3. Grease Compatibility
### 3.1 Chart
| Thickener | Lithium | Lithium complex | Polyurea | Calcium sulfonate | Aluminium complex | Clay (bentonite) |
|---|---|---|---|---|---|---|
| Lithium | C | C | I | B | I | I |
| Lithium complex | C | C | I | C | I | I |
| Polyurea | I | I | C | B | I | I |
| Calcium sulfonate | B | C | B | C | I | I |
| Aluminium complex | I | I | I | I | C | I |
| Clay | I | I | I | I | I | C |

C = compatible, B = borderline (test before use), I = incompatible (softens or hardens, leaks).

### 3.2 Rules
- Never mix polyurea with lithium. Motors at Plant 2 are filled with polyurea. Use the red gun only.
- Changing grease type: purge fully. Add 2 to 3 times the normal quantity, running the machine for 2 hours, with drain plug open.
- If a grease is unknown, treat it as incompatible. Purge.
- Unknown mix test (ASTM D6185): store a 50/50 mix at 100 C for 24 h; if consistency changes by more than 1 NLGI grade, they are incompatible.

## 4. Grease Quantity
### 4.1 Relubrication quantity formula
G = 0.005 x D x B

where G is grease quantity in grams, D is bearing outside diameter in mm, B is the total bearing width in mm (for thrust bearings, height H in place of B).

- Use for relube with the drain open or not. This is the quantity per relubrication event.
- Initial fill of a bearing housing: 30 to 50 % of free space (high speed over 3,000 RPM, 30 %; slow speed, 50 %).

### 4.2 Worked examples
| Bearing | OD D (mm) | Width B (mm) | G (g) | Shots at 1 g |
|---|---|---|---|---|
| 6205 | 52 | 15 | 3.9 | 4 |
| 6206 | 62 | 16 | 5.0 | 5 |
| 6208 | 80 | 18 | 7.2 | 7 |
| 6305 | 62 | 17 | 5.3 | 5 |
| 6309 | 100 | 25 | 12.5 | 12 or 13 |
| 6312 | 130 | 31 | 20.2 | 20 |
| NU210 | 90 | 20 | 9.0 | 9 |
| 22212 E | 110 | 28 | 15.4 | 15 |
| 22216 E | 140 | 33 | 23.1 | 23 |
| 22220 E | 180 | 46 | 41.4 | 41 |

### 4.3 Lubricator (single-point) sizing
- Daily feed rate = G / interval in days. Example: 6309 at 12.5 g every 6 months (182 days) = 0.07 g/day.
- Use 60 mL cells for up to 12-month feed on motors under 22 kW; 120 mL cells for fans.
- Replace the cell if the piston has not moved in 30 days.

### 4.4 Quantity on motor with drain
- Slowly add the amount on the route card while the motor is running.
- Run 30 minutes with the drain plug open, then close the plug.

## 5. Relubrication Intervals
### 5.1 Base formula (ball and roller bearings)
t = K x [ (14,000,000 / (n x sqrt(d))) - 4 d ] hours

where n = RPM, d = bearing bore in mm, K = bearing-type factor:
- Deep-groove ball, radial: K = 10
- Angular contact and self-aligning ball: K = 5
- Cylindrical roller: K = 5
- Spherical roller and tapered roller: K = 1

### 5.2 Derating (multipliers on the base interval)
| Condition | Multiplier |
|---|---|
| Housing temperature 70 to 85 C | 0.5 |
| Housing temperature 85 to 100 C | 0.25 |
| Housing temperature over 100 C | 0.1 (use high-temperature grease) |
| Vertical shaft | 0.5 |
| Heavy contamination (dust, scale) | 0.5 |
| Heavy vibration or shock | 0.5 |
| Washdown, wet | 0.5 |
| Clean, below 60 C | 1.0 |

### 5.3 Worked example
- 6309 drive-end bearing on a 90 kW motor, 1,780 RPM, bore 45 mm.
- 14,000,000 / (1,780 x sqrt(45)) = 14,000,000 / (1,780 x 6.708) = 1,172.
- Minus 4 x 45 = 180 gives 992. Times K = 10 gives 9,920 hours.
- Housing 78 C: x 0.5 = 4,960 h. Dusty area: x 0.5 = 2,480 h (about 3.5 months). Set to 3 months.

### 5.4 Default intervals (when no data)
| Service | Interval |
|---|---|
| Motors under 11 kW, 1,800 RPM, clean | 18 months, or 6,000 h |
| Motors 11 to 90 kW, 1,800 RPM | 6 months |
| Motors over 90 kW, 3,600 RPM | 3 months |
| Fan bearings, 1,200 to 1,800 RPM | 3 months |
| Pump bearings (grease lubricated) | 3 months |
| Conveyor pillow blocks | 1 month (dirty), 3 months (clean) |
| Wet and washdown area | 2 weeks |
| Oven conveyor, 200 C | Weekly, PFPE |

### 5.5 Set interval changes
- Change an interval only after a Lubrication Lead review with data: temperature, ultrasound, vibration, oil analysis of the purge.

## 6. Greasing Procedure
### 6.1 Before
1. Confirm the machine and fitting from the route card.
2. Choose the matching color-coded gun. Check the label on the gun and the grease.
3. Wipe the fitting clean. Wipe the gun nozzle. Inspect for hardened grease.
4. Check the drain or relief port is open and clear.

### 6.2 During
1. Stationary machine: rotate by hand while greasing small bearings if safe. Use running machine only for enclosed motors where guards permit.
2. Apply grease slowly: one shot every 2 to 3 seconds, no more than 2 bar pressure.
3. Count shots and compare to quantity on the card.
4. Stop if the seal bulges or resistance rises.

### 6.3 After
1. Wipe the fitting and cap it.
2. Record: date, tag, shots, ultrasound reading, observations.
3. Check temperature 30 minutes later.
4. Remove old grease from the drain.

> WARNING: Do not grease a machine with guards removed or with a hand inside the guard. Lock out when guards must be removed. Use extension hoses to route grease to a safe point.

> CAUTION: Grease pressure from a high-capacity gun can reach 600 bar. It can inject grease into the skin like hydraulic fluid. Treat as an injection injury (see DOC-HYD-002, section 4).

## 7. Over-Greasing
### 7.1 Effects
- Churning raises bearing temperature. Free space filled above 50 % causes churning at speed.
- Seal damage and grease pushed into motor windings.
- About 60 % of premature bearing failures from lubrication are from over-greasing at Plant 2.

### 7.2 Temperature signs
| Reading after greasing | Meaning |
|---|---|
| Rise of 5 to 10 C for under 2 hours | Normal as grease distributes |
| Rise of 10 to 20 C lasting 2 to 8 hours | Excess grease. Open drain, let run |
| Rise over 20 C or sustained for over 24 hours | Overfilled or wrong grease. Stop and remove grease |

- A bearing at 60 C after relube should return to within 5 C of its pre-greasing temperature within 24 hours.
- Do not shut down for a temporary rise unless over 90 C.

### 7.3 Detecting under-greasing
- Ultrasound level 8 dB or more above baseline.
- Rising high-frequency vibration (envelope).
- Temperature rise of 10 to 15 C over baseline.

## 8. Ultrasound-Assisted Greasing
### 8.1 Equipment
- Ultrasonic receiver, 40 kHz, with contact probe (module), headphones, dB readout (dBuV).

### 8.2 Establishing baseline
1. Take readings on a freshly lubricated bearing with grease distributed (run 1 hour).
2. Record dB at the same point, same load and speed, same probe angle. This is baseline.
3. Record sensitivity setting and probe type on the route card.

### 8.3 Alert levels
| Reading vs baseline | Action |
|---|---|
| Within 0 to 6 dB | Normal |
| 8 dB above baseline | Lack of lubrication. Add grease |
| 16 dB above baseline | Early failure (stage 2). Grease and monitor weekly |
| 35 dB above or over 70 dBuV | Damage. Escalate to vibration analyst |

- Also hear the sound: a smooth hiss is normal; crackle or clicking is a defect.

### 8.4 Greasing by ultrasound
1. Attach the sensor to the housing near the bearing.
2. Add grease in 1-gram steps, waiting 15 to 30 seconds between.
3. Stop when level has fallen to baseline, or at the quantity limit on the card, whichever comes first.
4. If the level does not fall after the full calculated quantity, stop. Raise a work order for vibration analysis.
5. If level rises when adding grease: stop immediately; over-greasing or foreign particles.

### 8.5 Notes
- Do not take readings with the gun connected pumping.
- Measure on the bearing cap near the load zone, never on the shaft cover.
- Ultrasound is not a substitute for vibration route data.

## 9. Storage and Handling
### 9.1 Storage
- Grease room kept 10 to 30 C, away from sunlight.
- First in first out. Shelf life: 12 months for lithium, 24 months for polyurea, 12 months for calcium sulfonate.
- Pail lids closed; scoop dedicated per grease.
- Date opened written on each pail.

### 9.2 Contamination control
- Filtered fill pumps, 10 micron.
- Caps on all fittings after greasing.
- Wipe fittings, not just the nozzle.
- Particles in new grease: not over 25 micron.

### 9.3 Disposal
- Waste grease in drums labelled LUB-WASTE. Collection every 2 weeks. Do not mix with solvents.

## 10. Electric Motor Specifics
### 10.1 Bearings
- DE bearings are typically larger (6309 on a 90 kW motor, NU314 on 160 kW and above).
- Do not grease a motor with sealed (2RS, ZZ) bearings. Replace after 20,000 to 30,000 h.
- Open bearings with grease nipples: use the card.

### 10.2 Practice
- Remove the drain plug before greasing, replace after 30 min of running.
- Do not grease a motor above 40 C winding rise if it has been just stopped: allow cooling.
- Grease polyurea only. Switch to polyurea at the first rebuild from other grease with a full clean-out.

### 10.3 VFD-driven motors
- Bearing current (fluting) risk on VFD motors above 30 kW. Fit insulated NDE bearing or shaft grounding ring.
- Use grease rated for electrical conduction where specified.

## 11. Pillow Block and Housing Practice
- Split housings: fill 1/3 to 1/2 of free space.
- Shaft seals: greased labyrinth with 1 shot per month.
- Slow speed (below 60 RPM): fill 100 % of cavity and keep it full.
- Check for grease purge from relief; a purge in bright color shows overfilled or hot.

## 12. Centralized Systems
- Progressive divider blocks on presses P1-P6 and Line 4 conveyor.
- Pump cycle: 3 minutes every 4 hours, 0.5 cc per outlet.
- Daily check: reservoir level, divider block indicator pin cycling, line pressure (max 200 bar).
- Blocked outlet: indicator pin stops. Find the blocked outlet by loosening each line one at a time.
- Reservoir refilled through 10 micron filter.

## 13. Troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Bearing temperature rises 15 C after greasing | Over-greasing | Open drain, wait 4 hours, check again |
| Hard grease at the drain | Wrong grease, high temperature, long interval | Change grease, shorten interval |
| Grease oil separating (bleed) | Incompatibility, storage | Purge and refill |
| Grease dark, dirty | Seal failure, contamination | Replace seal, shorten interval |
| Brown or burnt smell | Over temperature | Check bearing, use high-temperature grease |
| Fitting will not take grease | Blocked fitting, hardened grease, relief closed | Replace fitting, open drain |
| High ultrasound reading that does not drop | Defect, not lubrication | Vibration analysis |
| Noise after greasing, decreasing slowly | Normal churning | Wait 2 hours |

## 14. Records and KPIs
- CMMS PM routes by machine, with quantity, grease code, interval.
- KPIs: route completion over 98 %, lubrication-related failures below 10 % of bearing failures, grease consumption within plus or minus 15 % of forecast.

## 15. Training
- All greasing technicians: 1-day lubrication fundamentals, then ultrasound greasing. Retest every 2 years.
- Contractors do not grease without a trained lubrication technician sign-off.

## 16. Related Documents
- DOC-VIB-005 Vibration Analysis Handbook
- DOC-THM-007 Thermography Inspection Procedure
- DOC-HYD-002 Hydraulic Systems Safety
- NLGI grease grades, ASTM D6185, ISO 281, DIN 51825

## Revision History
| Rev | Date | Change | By |
|---|---|---|---|
| A | 2022-07-11 | Initial release | N. Castellanos |
| B | 2025-02-24 | Added ultrasound alert table; compatibility chart reworked | N. Castellanos |
