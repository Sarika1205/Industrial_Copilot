# RBT-09 Robotic MIG Welding Cell

**Doc. no.** NBC-P2-FAB-RBT-009 | **Rev.** F | **Date** 2025-07-01
**Asset ID:** RBT-09 (Robot 1 = RBT-09A, Robot 2 = RBT-09B)
**Location:** Fabrication Bay F2, cell 9
**Product:** Frame sub-assemblies, steel 2-6 mm

---

## 1 Cell Description

### 1.1 Layout
The cell has two six-axis welding robots mounted on a common base facing a two-station turntable (TT-9). The operator loads fixtures at one station while the robots weld at the other. A fence encloses the cell with a light curtain (LC-9) at the load opening and a door switch (DS-9) on the maintenance door.

### 1.2 Major components
- Robots RBT-09A and RBT-09B, 6-axis, 12 kg payload, reach 1,440 mm.
- Controller cabinet RC-9 (two controllers).
- MIG power sources PS-9A and PS-9B, 450 A, pulsed.
- Wire feeders WF-9A and WF-9B, 4-roll.
- Turntable TT-9, servo, 180 degree index, 1,200 kg capacity per station.
- Fume extraction FE-9 (arm and hood).
- Shielding gas manifold: 82 % argon / 18 % CO2.
- Torch cleaning station TC-9 (reamer and sprayer).
- Safety PLC SP-9.

### 1.3 Operating modes
T1 (teach, reduced speed 250 mm/s), T2 (test), AUTO. Key switch KS-9 sets the mode and is held by the cell technician.

---

## 2 Technical Specification

| Item | Value |
|---|---|
| Robot manufacturer | Yamakawa Robotics |
| Robot model | YR-W12 |
| Robot serial numbers | YR-23-1409 (09A), YR-23-1410 (09B) |
| Axes | 6 |
| Payload | 12 kg |
| Repeatability | +/- 0.04 mm |
| Max TCP speed | 2,000 mm/s |
| Robot mass | 150 kg each |
| Power source | 450 A, 40 V, 100 % duty at 360 A |
| Welding wire | ER70S-6, 1.0 mm, 15 kg spools |
| Wire speed | 2-22 m/min |
| Shielding gas flow | 14-18 L/min |
| Turntable index time | 4.5 s |
| Supply | 400 V, 3-ph, 125 A total |
| Compressed air | 6 bar, 120 L/min |
| Gas supply pressure | 4 bar manifold |
| Cell footprint | 6.2 m x 4.8 m |
| Noise | < 80 dB(A) |

---

## 3 Safety System

### 3.1 Safeguarding

| Device | ID | Category | Function |
|---|---|---|---|
| Light curtain | LC-9 | Type 4, PL e | Stops robots when beam broken during AUTO |
| Maintenance door switch | DS-9 | Dual channel, PL e | Interlock, safe stop |
| Emergency stop | PB-ES1 to PB-ES4 | Cat. 0 stop | Removes drive power |
| Enabling device | TP-EN | 3-position | In T1 and T2 modes |
| Turntable guard | TG-9 | Fixed | Pinch zone shield |
| Muting sensors | MS-9A/B | | Allow fixture in/out without a stop |

### 3.2 Safe stop times
- Light curtain stop: robot motion ceases in 220 ms maximum.
- Safety distance from LC-9 to the nearest hazard: 1,350 mm (drawing SAF-RBT09-03, hand approach speed K = 1,600 mm/s). Do not move the curtain without recalculating.

> WARNING: Never reach through the load opening while the turntable is indexing. Hands must be outside LC-9 before the cycle start button is pressed.

---

## 4 Normal Operating Ranges

| Parameter | Normal | Warning | Fault |
|---|---|---|---|
| Welding current | 120-320 A | 360 A | 400 A |
| Arc voltage | 18-30 V | -- | -- |
| Wire feed motor current | 1.5-3.5 A | 4.5 A | 6 A |
| Gas flow | 14-18 L/min | < 11 | < 8 |
| Gas pressure | 3.5-4.5 bar | 2.5 | 1.5 |
| Servo motor temperature | < 70 C | 85 | 95 |
| Robot reducer temperature | < 60 C | 75 | 85 |
| Cell air pressure | 5.5-6.5 bar | 5.0 | 4.5 |
| Fume extraction airflow | 1,200-1,500 m3/h | 1,000 | 800 |
| Controller cabinet temperature | < 40 C | 45 | 50 |
| Torch contact tip life | 4-6 h arc time | -- | -- |
| Encoder battery voltage | > 3.4 V | 3.2 | 3.0 |

---

## 5 Controls and Alarms

### 5.1 Teach pendant
The pendant TP-9 carries the touch screen, mode display, enabling switch and emergency stop PB-ES4.

### 5.2 Alarm codes

| Code | Alarm | Likely cause | Action |
|---|---|---|---|
| A-501 | Emergency stop | PB-ES pressed | Clear, reset on safety PLC |
| A-502 | Light curtain broken in AUTO | Intrusion or dirt | Clear, restart |
| A-503 | Maintenance door opened | DS-9 | Close door, reset |
| A-504 | Muting fault | Sensor sequence error | Check MS-9A/B |
| A-510 | Robot collision detected | Torch hits fixture | Release brake, retract |
| A-511 | Servo overload axis 1-6 | Overload, brake | Check axis load |
| A-512 | Encoder battery low | Battery < 3.2 V | Replace batteries, quickly |
| A-513 | Encoder data lost | Battery failure | Recalibrate mastering |
| A-520 | Arc start failure | Contact tip worn, wire stuck | Replace tip, check wire |
| A-521 | Wire stick on workpiece | Short | Cut wire, check parameters |
| A-522 | Wire feed failure | Liner blocked, spool empty | Replace liner, spool |
| A-523 | Wire spool low | Spool sensor | Change spool |
| A-530 | Shielding gas low | Pressure low | Check cylinder or manifold |
| A-540 | Welding power source fault | PS-9A/B error | Check power source display |
| A-541 | Power source overtemperature | Fan, duty cycle | Check cooling fan |
| A-550 | Turntable servo fault | TT-9 drive | Check drive, reset |
| A-551 | Turntable position error | Pin, sensor | Check indexing |
| A-560 | Fume extraction low | Filter, damper | Check FE-9 |
| A-570 | Torch collision sensor | Collision sensor tripped | Reset, inspect torch |
| A-580 | Fixture clamp not closed | Clamp sensor | Re-clamp |
| A-590 | Compressed air low | < 4.5 bar | Check supply |

---

## 6 Start-up and Shut-down

### 6.1 Start-up
1. Check the cell is clear of people. Verify guards and fence panels are in place.
2. Turn on main disconnect E-RBT09-01.
3. Wait for RC-9 to boot (approx. 2 min).
4. Open argon/CO2 manifold valve G-RBT09-01. Check pressure 4 bar.
5. Reset the safety circuit on SP-9. LC-9 green.
6. Check wire spools and contact tips.
7. Select T2, run the test program TEST09 once at 25 % speed.
8. Switch to AUTO and press START at the load station.

### 6.2 Shut-down
1. Complete the current cycle. Robots return to home position.
2. Press STOP at the cell panel; switch the pendant to OFF.
3. Close gas valve G-RBT09-01 at the end of the shift.
4. Turn the main disconnect to OFF if the shutdown exceeds 12 h.

### 6.3 Robot mastering
Only an authorized technician does mastering after encoder loss. Use zero-position marks on each axis and the master jig MJ-09. Record the new offsets in the cell file.

---

## 7 Lockout/Tagout

> WARNING: A robot arm can move under gravity when brakes are released. The turntable can rotate with stored energy in the pneumatic indexing pin. Welding power sources hold lethal capacitor charge.

### 7.1 Energy sources and isolation points

| Energy | Isolation ID | Device | Check |
|---|---|---|---|
| 400 V cell supply | E-RBT09-01 | Main disconnect, RC-9 | Dead test at L1-L3 |
| 400 V welding power source 9A | E-RBT09-02 | Disconnect on PS-9A | Dead test |
| 400 V welding power source 9B | E-RBT09-03 | Disconnect on PS-9B | Dead test |
| Robot servo drive DC bus | E-RBT09-04 | Wait 5 min | Bus < 50 V |
| Turntable servo | E-RBT09-05 | Breaker Q5 | Test |
| 24 V DC safety circuit | E-RBT09-06 | Breaker Q6 | Meter |
| Fume extraction fan | E-RBT09-07 | Breaker Q7 | Test |
| Compressed air 6 bar | P-RBT09-01 | Ball valve with exhaust | Gauge 0 |
| Shielding gas | G-RBT09-01 | Manifold valve | Closed, purge |
| Robot arm gravity | M-RBT09-01 | Axis 2 and 3 mechanical stops or arm support bar | Bar fitted |
| Turntable indexing pin | M-RBT09-02 | Pin physically inserted | Visual |
| Hot work surfaces | -- | Allow to cool | Touch IR gun, < 45 C |
| Arc flash and UV | -- | Power off | -- |

### 7.2 Procedure
1. Notify the F2 supervisor. Stop the cell at the end of its cycle. Park robots at home.
2. Switch the mode to T1 and turn KS-9 to OFF. Remove the key and keep it.
3. Open and lock E-RBT09-01, E-RBT09-02 and E-RBT09-03. Tag.
4. Open Q5, Q6, Q7. Lock and tag.
5. Wait 5 minutes (E-RBT09-04). Test for dead at the drive terminals.
6. Close the air valve P-RBT09-01. Exhaust. Lock.
7. Close G-RBT09-01. Lock.
8. Fit the arm support bar M-RBT09-01 and insert the indexing pin M-RBT09-02.
9. Verify the light curtain output is off and DS-9 reads open.
10. Attempt to move a robot with the pendant. Nothing should move.
11. Entry with a personal lock on the door DS-9 hasp.

### 7.3 Restoration
Remove the pin and bar, check the cell is clear and no tools are left. Remove locks. Close E-RBT09-01, wait for boot, reset safety, and test in T2 first.

---

## 8 Preventive Maintenance

| Interval | Task | ID |
|---|---|---|
| Each shift | Clean spatter from nozzle and contact tip | PM-RBT09-S1 |
| Each shift | Check gas flow, wire supply | PM-RBT09-S2 |
| Each shift | Test LC-9 with test rod | PM-RBT09-S3 |
| Daily | Run the torch cleaning station, refill anti-spatter | PM-RBT09-D1 |
| Daily | Check emergency stops PB-ES1 to PB-ES4 | PM-RBT09-D2 |
| Weekly | Replace liner if worn, inspect feed rolls | PM-RBT09-W1 |
| Weekly | Clean fume extraction pre-filter | PM-RBT09-W2 |
| Weekly | Check the TCP (tool center point) with check pointer | PM-RBT09-W3 |
| Monthly | Inspect cables and dress packs | PM-RBT09-M1 |
| Monthly | Check turntable indexing pin wear | PM-RBT09-M2 |
| Monthly | Verify door switch function DS-9 | PM-RBT09-M3 |
| Quarterly | Grease robot axes 1, 2, 3 (Yamakawa grease YG-2, 40 cc) | PM-RBT09-Q1 |
| Quarterly | Replace fume filter cartridges | PM-RBT09-Q2 |
| Quarterly | Check power source fans and clean dust | PM-RBT09-Q3 |
| Annual | Change gearbox oil, axes 1-3 | PM-RBT09-A1 |
| Annual | Replace encoder batteries (3.6 V Li) | PM-RBT09-A2 |
| Annual | Safety system validation, stop time measurement | PM-RBT09-A3 |
| Annual | Re-tension and replace torch hoses | PM-RBT09-A4 |
| 4-yearly | Replace robot cabling, check reducers | PM-RBT09-Y4 |

---

## 9 Troubleshooting

| Symptom | Likely cause | Check | Action |
|---|---|---|---|
| Porous welds | Low gas flow, leaks | Gas flow, nozzle | Fix, replace nozzle |
| Unstable arc | Worn tip, bad ground | Tip, ground clamp | Replace |
| Wire feed jerky | Liner dirty, pressure wrong | Liner, rolls | Replace liner, tension rolls |
| Weld position drift | TCP error | Check TCP | Re-teach TCP |
| A-502 nuisance trips | Dirty light curtain | Lens, alignment | Clean, align |
| A-512 | Low battery | Voltage | Replace within 1 h of power off |
| Robot jerky motion | Reducer wear | Vibration, backlash | Check, replace reducer |
| Burn-back | Wire speed or voltage mismatch | Parameters | Adjust, replace tip |
| Excess spatter | Wrong gas mix | Gas type | Verify argon/CO2 82/18 |
| Turntable stalls | Pin not retracted | Pin sensor | Adjust |
| A-560 fume low | Filters loaded | dP | Replace cartridges |
| Power source overheating | Fan or dust | Fan | Clean |
| Collision A-510 | Part misloaded | Fixture | Reload |
| Gas solenoid stuck | Contamination | Valve | Replace |
| Robot position error | Mastering lost | Marks | Remaster |

---

## 10 Spare Parts

| Item | Part No. | Qty |
|---|---|---|
| Contact tip 1.0 mm | WLD-CT-10 | 100 |
| Nozzle, 16 mm | WLD-NZ-16 | 20 |
| Gas diffuser | WLD-GD-01 | 10 |
| Wire liner | WLD-LN-3M | 6 |
| Feed roll set 1.0 mm | WF-RL-10 | 4 |
| Welding wire ER70S-6 1.0 mm, 15 kg | WLD-WIR-10-15 | 20 |
| Encoder battery 3.6 V | YR-BAT-36 | 8 |
| Axis 1 servo motor | YR-SM-A1 | 1 |
| Collision sensor | YR-COL-12 | 2 |
| Light curtain receiver | SAF-LC4-R | 1 |
| Light curtain emitter | SAF-LC4-E | 1 |
| Door switch | SAF-DS-PLE | 2 |
| Fume filter cartridge | FE9-CART-01 | 4 |
| Gas solenoid valve | G-SOL-24 | 2 |
| Torch hose package | WLD-TH-9 | 2 |

---

## 11 PPE

- Welding helmet, shade 10-12, with side shields; auto-darkening.
- Flame-retardant jacket and gloves, leather.
- Safety footwear with metatarsal protection.
- Respirator with P3 filter for welding fume when extraction is down.
- Hearing protection not normally required.

---

## 12 Revisions

| Rev | Date | By | Change |
|---|---|---|---|
| A | 2023-05-08 | L. Fontaine | First issue |
| C | 2023-11-27 | L. Fontaine | Added robot 09B |
| E | 2024-08-14 | N. Eze | Added muting sensors MS-9A/B |
| F | 2025-07-01 | N. Eze | LOTO table rewritten, A-512 and A-513 added |
