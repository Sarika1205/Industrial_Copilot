# GEN-01 Standby Diesel Generator Set, 800 kVA, with ATS

**Doc ID:** NBC-P2-PWR-GEN-001
**Revision:** G
**Date:** 2025-05-12
**Asset:** GEN-01 (genset) and ATS-01 (automatic transfer switch)
**Location:** Generator Compound GC-1, behind Plant 2 north wall; ATS in Switch Room SR-1
**Role:** Standby power to critical loads: compressors, fire pumps, IT room, press hydraulic units (including HPU-03)

---

## Part A - Equipment

### A.1 Overview
GEN-01 is a diesel-driven 800 kVA / 640 kW standby alternator in a sound-attenuated weatherproof enclosure. ATS-01 transfers the critical busbar between mains and generator. In a mains failure, the genset starts automatically and picks up load within 10 seconds.

### A.2 Specifications

| Item | Value |
|---|---|
| Engine | Volvar V12-D, 12-cylinder, turbocharged and intercooled |
| Rated power, standby | 700 kW mechanical |
| Genset rating | 800 kVA / 640 kW at 0.8 pf, 400/230 V, 50 Hz |
| Rated current | 1,155 A |
| Speed | 1,500 rpm |
| Alternator | Brushless, self-excited with PMG, class H, IP23 |
| AVR | DVR-2000E, voltage regulation +/- 0.5 % |
| Governor | Electronic, isochronous |
| Fuel | EN 590 diesel, base tank 1,800 L, day tank 300 L |
| Fuel consumption | 165 L/h at 100 % load, 90 L/h at 50 % |
| Run time at full load | About 11 h from the base tank |
| Lube oil | 15W-40, sump 45 L |
| Coolant | 50/50 ethylene glycol, capacity 110 L |
| Starting | 24 V DC, 2 x 12 V 200 Ah batteries, charger 30 A |
| Controller | DSE-8610 (auto start, sync) |
| Alternator winding insulation | > 5 MOhm at 1 kV insulation test |
| Dry weight | 6,900 kg |
| Sound level | 75 dB(A) at 7 m |
| Emissions | EU Stage II equivalent, standby use under 100 h/year non-emergency |

### A.3 ATS-01

| Item | Value |
|---|---|
| Type | 4-pole, open transition, motorized |
| Rating | 1,250 A |
| Transfer time | 0.5 s typical |
| Retransfer delay | 15 min |
| Mains failure delay | 3 s |
| Engine start timer | 2 s |

> WARNING: The genset can start without warning when the controller is in AUTO. Isolate before any work, per Part E.

---

## Part B - Normal Operating Values

| Parameter | Normal | Alarm | Shutdown |
|---|---|---|---|
| Engine speed | 1,495-1,515 rpm | 1,560 | 1,725 (overspeed) |
| Frequency | 49.5-50.5 Hz | 52 Hz | 55 Hz |
| Voltage L-L | 392-408 V | +/- 10 % | +/- 15 % |
| Oil pressure | 3.5-5.5 bar at rated speed | 2.0 bar | 1.5 bar |
| Coolant temperature | 78-90 C | 95 C | 100 C |
| Charge voltage (battery) | 27.0-28.8 V | 25 V | -- |
| Battery voltage (idle) | 25-27 V | 24 V | -- |
| Fuel level (base tank) | > 50 % | 30 % | 10 % |
| Exhaust temperature | 400-550 C | 600 | 650 |
| Winding temperature | < 120 C | 140 | 155 |
| Load | 0-100 % | 105 % | Overcurrent 110 % |
| Power factor | 0.8-1.0 | -- | -- |

---

## Part C - Controller and Alarms

### C.1 Controller modes
Controller DSE-8610 has OFF, MANUAL, AUTO and TEST keys. Weekly exercise run is programmed for Wednesday 07:00 for 20 minutes on load.

### C.2 Alarm codes

| Code | Alarm | Type | Typical cause |
|---|---|---|---|
| A-701 | Low oil pressure | Shutdown | Oil level, sensor, pump |
| A-702 | High coolant temperature | Shutdown | Coolant level, fan belt, radiator |
| A-703 | Overspeed | Shutdown | Governor fault |
| A-704 | Under-speed | Shutdown | Fuel, governor |
| A-705 | Fail to start | Shutdown | Batteries, fuel, starter |
| A-706 | Fail to stop | Warning | Stop solenoid |
| A-710 | Low fuel level | Warning | Refuel |
| A-711 | Fuel level critical | Shutdown | Refuel |
| A-712 | Fuel leak in bund | Warning | Bund leak sensor |
| A-720 | Battery voltage low | Warning | Charger, batteries |
| A-721 | Charger fail | Warning | Charger fuse |
| A-730 | Overvoltage | Shutdown | AVR fault |
| A-731 | Undervoltage | Warning | Load or AVR |
| A-740 | Overcurrent | Shutdown | Overload, short circuit |
| A-741 | Reverse power | Shutdown | Sync fault |
| A-750 | ATS fail to transfer | Warning | ATS motor, interlock |
| A-751 | ATS in manual mode | Warning | Handle fitted |
| A-760 | Emergency stop | Shutdown | PB-ES at GC-1 door or SR-1 |
| A-770 | Coolant level low | Warning | Leak |
| A-780 | Coolant heater fail | Warning | Heater element |
| A-790 | Exhaust temperature high | Alarm | Overload, restricted air |

---

## Part D - Operation

### D.1 Automatic start sequence
1. Mains lost, ATS-01 sensing relay detects loss for more than 3 s.
2. Controller cranks (up to 3 attempts, 10 s crank, 10 s rest).
3. Engine starts, speed and voltage reach nominal in approx. 6 s.
4. ATS-01 transfers the critical bus to the generator at 8-10 s after outage.
5. When mains has been healthy for 15 minutes, ATS retransfers.
6. Genset runs unloaded for a 5 minute cool-down and stops.

### D.2 Manual start and test
1. Check oil, coolant and fuel levels. Check no tools on set.
2. Press MANUAL then START. Check pressures, voltage, frequency.
3. For a load test, press TEST ON LOAD; the ATS transfers the load.
4. Stop with the STOP key after cooling run.

### D.3 Refueling
Maintain the base tank above 50 %. Fuel testing for water and microbial growth every 6 months. Use the fill point F-GEN01-01 with the grounding clip connected.

### D.4 Manual ATS operation
Fit the handle H-ATS01 only with the ATS isolated. Never operate the ATS under load by hand.

---

## Part E - Lockout/Tagout

> WARNING: Voltage of 400 V may be present on the output cables from the alternator and from the mains side of ATS-01 at the same time. The set can start on remote signal, battery charger loss or mains failure. Hot exhaust surfaces over 500 C.

### E.1 Energy sources

| Energy source | Isolation point | Device | Verification |
|---|---|---|---|
| Automatic start signal | E-GEN01-01 | Controller to OFF, then remove fuse F1 and F2 (start circuit) | Controller display dark |
| Starter batteries 24 V | E-GEN01-02 | Disconnect battery negative terminals, battery isolator BI-1 | Meter 0 V |
| Battery charger 230 V | E-GEN01-03 | Breaker Q-CH | Test dead |
| Alternator output 400 V | E-GEN01-04 | Generator breaker CB-G (1,250 A) open and racked out | Test dead at ATS generator terminals |
| Mains side of ATS-01 | E-GEN01-05 | Mains incomer breaker CB-M open, locked | Test dead at ATS mains terminals |
| ATS motor 230 V | E-GEN01-06 | Breaker Q-ATS | Test dead |
| Coolant heater 230 V | E-GEN01-07 | Breaker Q-HT | Test dead |
| Starting air or inertia | M-GEN01-01 | Engine at rest, barring device not engaged | Visual |
| Diesel fuel supply | F-GEN01-02 | Day tank fuel valve closed | Locked |
| Compressed or pressurized coolant | -- | Cool to under 50 C before opening cap | IR gun |
| Hot exhaust and turbocharger | -- | Cool 1 h | IR gun < 50 C |
| Remote start from BMS | E-GEN01-08 | Remote start fuse F3 removed | Verify no start signal |

### E.2 Procedure
1. Notify the Facilities Control Room: standby power will be unavailable. Check with Production if critical loads need alternative cover.
2. Set the controller to OFF. Remove fuses F1, F2, F3 (E-GEN01-01 and E-GEN01-08). Tag.
3. Disconnect the battery negative terminals; open BI-1. Lock (E-GEN01-02).
4. Open Q-CH, Q-ATS, Q-HT. Lock and tag.
5. Open CB-G and rack out. Lock. Open CB-M if ATS work is required. Lock.
6. Test for dead on generator and ATS terminals; use a proving unit before and after.
7. Close the fuel valve F-GEN01-02. Lock.
8. Allow engine, exhaust and coolant to cool.
9. Try to start from the controller panel: no response.
10. Place group lock box LB-GEN01 on the enclosure door.

### E.3 Restoration
Check the set is clear and covers are fitted, reconnect batteries, restore fuses, close CB-G and CB-M in sequence, return the controller to AUTO and run a TEST ON LOAD. Record the restoration in the logbook, and notify the Control Room.

---

## Part F - Preventive Maintenance

| Interval | Task | ID |
|---|---|---|
| Weekly | Exercise run, 20 min on load | PM-GEN01-W1 |
| Weekly | Check oil, coolant levels, fuel level | PM-GEN01-W2 |
| Weekly | Check battery voltage and charger | PM-GEN01-W3 |
| Weekly | Check for leaks and bund | PM-GEN01-W4 |
| Monthly | Check air filter restriction indicator | PM-GEN01-M1 |
| Monthly | Drain water from fuel filter and day tank | PM-GEN01-M2 |
| Monthly | Check coolant heater operation, jacket 40-45 C | PM-GEN01-M3 |
| Monthly | Check ATS manual transfer (with load off) | PM-GEN01-M4 |
| Quarterly | Battery terminal and specific gravity check | PM-GEN01-Q1 |
| Quarterly | Check belts, hoses, clamps | PM-GEN01-Q2 |
| Semi-annual | Fuel quality test | PM-GEN01-H1 |
| Semi-annual | Full load bank test, 1 h at 100 % | PM-GEN01-H2 |
| Annual | Change engine oil, oil filter and fuel filters | PM-GEN01-A1 |
| Annual | Replace air filter element | PM-GEN01-A2 |
| Annual | Check coolant concentration, change every 2 years | PM-GEN01-A3 |
| Annual | Insulation resistance test of alternator (min 5 MOhm) | PM-GEN01-A4 |
| Annual | Thermographic scan of ATS-01 and breaker | PM-GEN01-A5 |
| Annual | Exhaust system and flexible joint check | PM-GEN01-A6 |
| 2-yearly | Valve clearance check | PM-GEN01-Y2 |
| 5-yearly | Replace batteries | PM-GEN01-Y5 |
| 5-yearly | Replace charge-air hoses, fan belt | PM-GEN01-Y5B |

Oil change interval: 250 h or 12 months, whichever occurs first.

---

## Part G - Troubleshooting

| Symptom | Likely cause | Check | Action |
|---|---|---|---|
| Fails to start A-705 | Flat batteries | Battery voltage | Charge or replace |
| Fails to start, cranks | No fuel | Fuel valve F-GEN01-02, filters | Open, bleed |
| Starts then stops | Low oil pressure A-701 | Oil level, sensor | Top up, check sensor |
| Overheats A-702 | Low coolant, blocked radiator | Level, fins | Top up, clean |
| Voltage low A-731 | AVR setting, overload | Load | Adjust AVR |
| Frequency hunting | Governor | Governor gain | Tune |
| ATS fails to transfer A-750 | Motor, auxiliary contact | ATS motor | Check Q-ATS, replace |
| ATS stuck in manual A-751 | Handle left in | Handle H-ATS01 | Remove |
| White smoke | Low compression, cold | Coolant temp | Inspect |
| Black smoke | Overload or air restriction | Load, air filter | Reduce load, replace filter |
| Excess vibration | Mount failure | Mounts | Replace |
| Battery charger fault A-721 | Fuse | Q-CH | Replace |
| Fuel in bund A-712 | Leak | Fuel lines | Repair |
| Low load hours wet-stacking | Light load | Run-time record | Run on load 30 min above 50 % |
| Overspeed A-703 | Actuator | Governor actuator | Replace |
| Coolant heater inactive A-780 | Element | Heater | Replace |

---

## Part H - Spare Parts

| Part | Part No. | Stock |
|---|---|---|
| Oil filter | GEN-OF-V12 | 4 |
| Fuel filter, primary | GEN-FF-V12P | 4 |
| Fuel filter, secondary | GEN-FF-V12S | 4 |
| Air filter element | GEN-AF-V12 | 2 |
| Fan belt set | GEN-BLT-V12 | 2 |
| Coolant hose kit | GEN-HSE-V12 | 1 |
| Battery 12 V 200 Ah | BAT-12V-200 | 2 |
| Starter motor | GEN-STR-24 | 1 |
| AVR DVR-2000E | AVR-2000E | 1 |
| Controller DSE-8610 | CTL-DSE-8610 | 1 |
| Oil pressure sender | SNS-OP-10B | 2 |
| Coolant temperature sender | SNS-CT-120 | 2 |
| ATS motor operator | ATS-MOT-1250 | 1 |
| Coolant heater element 3 kW | GEN-HTR-3K | 1 |
| Engine oil 15W-40, 20 L | OIL-15W40-20 | 8 |
| Coolant premix, 20 L | CLT-5050-20 | 6 |

---

## Part I - PPE

- Hearing protection (above 85 dB(A) inside the enclosure).
- Safety glasses and gloves for fuel and coolant handling.
- Arc-rated clothing rated 8 cal/cm2 minimum for ATS and breaker work.
- Insulated gloves class 0 for live testing.
- Heat-resistant gloves near exhaust.
- Safety footwear.

---

## Part J - Revision History

| Rev | Date | By | Change |
|---|---|---|---|
| A | 2016-02-18 | E. Novak | Commissioning |
| C | 2018-10-04 | E. Novak | Added ATS retransfer delay 15 min |
| E | 2022-03-30 | H. Yilmaz | Controller replaced DSE-8610 |
| F | 2024-01-09 | H. Yilmaz | Added load bank test, remote start fuse F3 |
| G | 2025-05-12 | H. Yilmaz | Revised LOTO table, new alarms A-750, A-751 |
