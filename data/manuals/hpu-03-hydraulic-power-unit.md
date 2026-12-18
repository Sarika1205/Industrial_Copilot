# Hydraulic Power Unit HPU-03 - Operation and Maintenance Manual

**Document No.:** NBC-P2-MAN-HPU-003
**Revision:** D (2025-03-14)
**Asset:** HPU-03
**Location:** Plant 2, Press Hall B, Pump Room PR-2
**Site:** Northbridge Components, Plant 2
**Owner:** Maintenance Engineering (Hydraulics)
**Approved by:** R. Valdez, Maintenance Superintendent

Asset HPU-03 supplies hydraulic pressure to press lines 5, 6, 7 and 8. Loss of HPU-03 stops all four lines.

---

## 1. Overview

### 1.1 Purpose
HPU-03 is a variable-displacement pump station that supplies 210 bar working pressure to the main cylinders and die cushions of press lines 5-8. It replaced HPU-01 in 2019 and is the only supply to these lines. HPU-02 serves lines 1-4 and is not cross-connected.

### 1.2 Scope
This manual covers HPU-03 pumps, motor, reservoir, filtration, cooling circuit, accumulator bank, manifold and control cabinet CP-HPU03. Press line manuals PRS-05 to PRS-08 cover the presses themselves.

### 1.3 Principle of operation
One 75 kW motor drives two tandem axial-piston pumps, P1 and P2, through a flexible coupling. Each pump is pressure-compensated. P1 runs continuously; P2 unloads when system pressure holds above 195 bar for 30 s. Return oil passes through a 10 micron return filter, then a plate heat exchanger (E1) before entering the 1,200 L reservoir. A kidney-loop pump (P3, 2.2 kW) filters and cools oil independently of the main pumps.

### 1.4 Location of main components
- Motor M1 and pumps P1/P2: south end of skid, behind guard G-1.
- Reservoir T1: center of skid, level gauge LG-1 on east face.
- Accumulator bank ACC-1 to ACC-4: north wall, bolted to floor frame.
- Control cabinet CP-HPU03: west wall of PR-2, next to door D-2.
- Main electrical disconnect E-HPU03-01: on the cabinet CP-HPU03 west face.

---

## 2. Specifications

### 2.1 Equipment data

| Item | Value |
|---|---|
| Manufacturer | Hydraumatik GmbH |
| Model | HMA-75/210 |
| Serial number | HM-2019-04417 |
| Year of manufacture | 2019 |
| Drive motor | 75 kW, 400 V, 3-phase, 50 Hz, 1,480 rpm, IE3 |
| Motor full-load current | 133 A |
| Motor starter | Star-delta, contactors K1/K2/K3 |
| Pumps P1, P2 | Axial piston, 2 x 115 cc/rev |
| Maximum flow | 340 L/min at 1,480 rpm (both pumps loaded) |
| System relief valve RV-1 | 230 bar, factory sealed |
| Working pressure | 210 bar |
| Reservoir capacity | 1,200 L |
| Fluid | ISO VG 46 HLP mineral oil (Shell Tellus S2 M 46 or equal) |
| Fluid fill volume | 1,350 L including lines |
| Accumulators | 4 x 50 L bladder type, precharge 120 bar nitrogen |
| Return filter | 10 micron, beta 10 >= 200 |
| Pressure filter | 5 micron, beta 5 >= 200, bypass at 6 bar differential |
| Heat exchanger E1 | Plate, water/oil, 60 kW |
| Mass (dry) | 3,900 kg |
| Noise at 1 m | 78 dB(A) |

### 2.2 Utilities

| Utility | Requirement |
|---|---|
| Power | 400 V 3-ph, 160 A supply, 250 A breaker |
| Control voltage | 24 V DC, 230 V AC for heaters |
| Cooling water | 12-28 C inlet, 100 L/min at 2-4 bar |
| Instrument air | Not required |

---

## 3. Normal Operating Ranges

| Parameter | Normal | Warning | Trip |
|---|---|---|---|
| System pressure PT-101 | 205-212 bar | < 195 or > 218 bar | > 225 bar |
| Oil temperature TT-201 | 40-55 C | 60 C | 70 C |
| Reservoir level LT-301 | 70-95 % | < 60 % | < 45 % |
| Pressure filter differential PDT-401 | < 3.5 bar | 4.5 bar | 6 bar (bypass) |
| Return filter differential PDT-402 | < 1.5 bar | 2.0 bar | 2.5 bar |
| Motor current | 95-125 A | 135 A | 145 A (thermal) |
| Motor winding temperature | < 110 C | 125 C | 140 C |
| Pump case drain temperature | < 65 C | 75 C | 85 C |
| Cooling water outlet temperature | 25-38 C | 42 C | 48 C |
| Oil cleanliness (ISO 4406) | 17/15/12 | 18/16/13 | > 19/17/14 |
| Vibration, motor DE (mm/s RMS) | < 2.8 | 4.5 | 7.1 |

Oil temperature below 20 C inhibits start of P2 until heater H1 brings the oil above 25 C.

---

## 4. Controls and Alarms

### 4.1 Control panel
The operator panel HMI-HPU03 is on the door of CP-HPU03. Selector switch SS-1 has positions OFF / LOCAL / REMOTE. Emergency stop PB-ES1 is on the panel; PB-ES2 is on the north wall by ACC-1; PB-ES3 is at the Press Hall B control desk.

### 4.2 Control modes
- LOCAL: start/stop from HMI-HPU03 only. Used for maintenance and commissioning.
- REMOTE: start/stop from the press hall PLC. Pump P2 loading follows press demand.

### 4.3 Alarm codes

| Code | Description | Class | Automatic action |
|---|---|---|---|
| A-201 | Oil temperature high (> 60 C) | Warning | None |
| A-202 | Oil temperature high-high (> 70 C) | Trip | Motor stop |
| A-203 | Oil temperature low (< 15 C) | Warning | Heater H1 on, P2 inhibited |
| A-210 | System pressure low (< 195 bar for > 10 s) | Warning | P2 forced to load |
| A-214 | Pressure filter differential high (> 4.5 bar) | Warning | None |
| A-215 | Pressure filter bypass active (> 6 bar) | Trip request | Stop at end of cycle |
| A-216 | Return filter differential high (> 2.0 bar) | Warning | None |
| A-220 | System pressure high (> 218 bar) | Warning | None |
| A-221 | System pressure high-high (> 225 bar) | Trip | Motor stop, unload valve open |
| A-230 | Reservoir level low (< 60 %) | Warning | None |
| A-231 | Reservoir level low-low (< 45 %) | Trip | Motor stop |
| A-240 | Motor overload (thermal relay F1) | Trip | Motor stop |
| A-241 | Motor winding temperature high | Trip | Motor stop |
| A-250 | Cooling water flow low (< 60 L/min) | Warning | None |
| A-251 | Cooling water flow lost | Trip | Motor stop after 60 s |
| A-260 | Star-delta transition failure | Trip | Motor stop |
| A-270 | Accumulator precharge low (PT-501 < 100 bar gas side) | Warning | None |
| A-280 | Kidney-loop pump P3 fault | Warning | None |
| A-290 | Emergency stop circuit open | Trip | All outputs off |

### 4.4 Alarm acknowledgement
Acknowledge on HMI-HPU03 after the cause is cleared. Trip alarms latch. Reset requires SS-1 at OFF, then back to LOCAL.

---

## 5. Start-up and Shut-down

### 5.1 Pre-start checks
1. Confirm all LOTO locks are removed and the work permit is closed.
2. Check level gauge LG-1: oil between 70 and 95 %.
3. Check no leaks at pump, manifold or accumulator block.
4. Check guard G-1 is fitted.
5. Open cooling water valves W-1 (inlet) and W-2 (outlet).
6. Confirm accumulator isolation valve H-HPU03-03 is open and the dump valve H-HPU03-02 is closed.
7. Check gauge PI-101 reads zero before start.

### 5.2 Start-up
1. Close the disconnect E-HPU03-01 and wait for the HMI to boot (about 40 s).
2. Set SS-1 to LOCAL.
3. Press START. Motor runs in star for 6 s, then delta.
4. Watch PT-101. Pressure should reach 205 bar within 25 s.
5. Check for abnormal noise or vibration for 5 minutes.
6. Set SS-1 to REMOTE when released by the press hall supervisor.

> WARNING: Never start the unit with the accumulator isolation valve closed and no relief path. Pressure can rise past RV-1 setting.

### 5.3 Normal shut-down
1. Request press lines 5-8 to complete the current cycle and park.
2. Set SS-1 to LOCAL, press STOP.
3. Wait for pressure to decay below 10 bar on PI-101.
4. Close W-1 and W-2 if the shutdown exceeds 24 hours.

### 5.4 Emergency shut-down
Press PB-ES1, PB-ES2 or PB-ES3. The motor is isolated and the unload valve opens. Accumulators stay charged; do not assume zero energy. Follow Section 6 before any intervention.

---

## 6. Lockout/Tagout Procedure

> WARNING: Stored hydraulic energy in ACC-1 to ACC-4 can remain after power isolation. Pressure of 210 bar can eject a hose fitting or cylinder rod.

Scope: all work on HPU-03 internals, pumps, motor, manifold, filters and any press line hydraulic circuit fed by HPU-03.

### 6.1 Energy sources

| Energy source | Isolation point | Device | Verification |
|---|---|---|---|
| 400 V main supply to motor M1 | E-HPU03-01 | Disconnect on CP-HPU03 | Test for dead, motor terminals |
| 230 V AC heater and control supply | E-HPU03-02 | Breaker Q2 in CP-HPU03 | Test for dead, terminal X2 |
| 400 V kidney-loop pump P3 | E-HPU03-03 | Breaker Q3 | Test for dead |
| Stored hydraulic pressure, accumulators | H-HPU03-02 | Accumulator dump valve | PI-501 reads 0 bar |
| Pressurized supply to press lines | H-HPU03-04 | Main supply ball valve, manifold | PI-102 reads 0 bar |
| Gas precharge (nitrogen), ACC-1 to ACC-4 | H-HPU03-05 | Gas side vent valve (service only) | PI-N2 reads 0 bar |
| Cooling water | W-HPU03-01 | Inlet ball valve | Visual, lock |
| Elevated oil temperature | n/a | Wait | Surface < 40 C by IR gun |
| Gravity, motor/pump suspended load | M-HPU03-01 | Mechanical block when lifting | Tag |

### 6.2 Procedure
1. Notify the Press Hall B supervisor and operators on lines 5-8. Obtain permit.
2. Park presses 5-8 with rams down and die cushions at rest. Place mechanical press stops.
3. Stop the unit from HMI-HPU03 and set SS-1 to OFF.
4. Open disconnect E-HPU03-01 and apply the personal lock and tag.
5. Open breakers Q2 (E-HPU03-02) and Q3 (E-HPU03-03). Lock and tag.
6. Test for dead at the motor terminals with an approved tester. Check tester on a known live source before and after.
7. Close the main supply valve H-HPU03-04. Lock and tag.
8. Open the accumulator dump valve H-HPU03-02 slowly. Hold open until PI-501 reads 0 bar. Lock open and tag.
9. Confirm PI-102 reads 0 bar. Crack a test point at the manifold to confirm no flow.
10. Close the cooling water inlet W-HPU03-01. Lock and tag.
11. Allow oil to cool below 40 C before opening any line.
12. Attempt a start from HMI-HPU03 (zero energy check). Return SS-1 to OFF.
13. Each worker applies a personal lock to the group lock box LB-HPU03 in PR-2.

### 6.3 Restoration
1. Remove tools and check guard G-1 is refitted.
2. Close the dump valve H-HPU03-02 and open the accumulator isolation valve H-HPU03-03.
3. Open H-HPU03-04 slowly with the pump off.
4. Each worker removes their own lock. Supervisor removes the group lock last.
5. Close breakers Q2 and Q3, then the disconnect E-HPU03-01.
6. Start per Section 5.2. Bleed air at the manifold bleed point B-1.

> CAUTION: Never apply gas precharge on the accumulators while they hold oil. Servicing of precharge requires a certified accumulator technician.

---

## 7. Preventive Maintenance Schedule

| Interval | Task | Task ID | Time (h) |
|---|---|---|---|
| Daily | Check oil level and temperature on HMI | PM-HPU03-D1 | 0.1 |
| Daily | Visual leak check, pump and manifold | PM-HPU03-D2 | 0.2 |
| Daily | Record filter differentials PDT-401, PDT-402 | PM-HPU03-D3 | 0.1 |
| Weekly | Check cooling water flow and strainer | PM-HPU03-W1 | 0.3 |
| Weekly | Check motor and pump noise, vibration spot reading | PM-HPU03-W2 | 0.3 |
| Weekly | Drain sample from reservoir bottom, inspect for water | PM-HPU03-W3 | 0.2 |
| Monthly | Check accumulator precharge (cold, isolated) | PM-HPU03-M1 | 1.0 |
| Monthly | Torque check, coupling and manifold bolts | PM-HPU03-M2 | 1.0 |
| Monthly | Grease motor bearings, 12 g per bearing, Mobil Polyrex EM | PM-HPU03-M3 | 0.5 |
| Quarterly | Oil sample for lab analysis (ISO 4406, water, TAN) | PM-HPU03-Q1 | 0.5 |
| Semi-annual | Replace return filter element | PM-HPU03-S1 | 1.0 |
| Semi-annual | Test relief valve RV-1 setting | PM-HPU03-S2 | 1.5 |
| Annual | Replace pressure filter element | PM-HPU03-A1 | 1.0 |
| Annual | Plate heat exchanger E1 clean | PM-HPU03-A2 | 4.0 |
| Annual | Thermographic scan of CP-HPU03 | PM-HPU03-A3 | 1.0 |
| Annual | Hose inspection, replace any with abrasion | PM-HPU03-A4 | 3.0 |
| 5-yearly | Replace all hoses, change accumulator bladders | PM-HPU03-Y5 | 16.0 |

Oil is changed on analysis result, not by hours. Typical life is 20,000 h.

---

## 8. Troubleshooting

| Symptom | Likely cause | Check | Action |
|---|---|---|---|
| Pressure will not build | Unload valve stuck open | Solenoid Y1 voltage, 24 V | Replace Y1 or clean spool |
| Pressure will not build | Pump coupling failed | Rotate by hand with LOTO applied | Replace coupling insert CPL-HPU03-01 |
| Pressure low, A-210 | Worn pump P1 | Case drain flow > 8 L/min | Replace pump |
| Pressure low, A-210 | RV-1 leaking | Tank-line temperature at RV-1 | Replace RV-1 cartridge |
| Pressure spikes | Accumulator precharge low | PT-501 with isolation | Recharge nitrogen to 120 bar |
| Oil temperature high, A-201 | Cooling water flow low | Flow meter FT-601 | Clean strainer, check W-1 |
| Oil temperature high, A-201 | Fouled heat exchanger E1 | Delta-T across E1 < 3 C | Clean E1 (PM-HPU03-A2) |
| Filter alarm A-214 | Clogged pressure element | Differential at cold and warm oil | Replace element |
| Motor trips A-240 | Phase imbalance or overload | Current on three phases | Check supply, check pump seizure |
| Loud pump noise | Cavitation, low level | LG-1 level | Top up, check suction strainer |
| Foaming oil | Air in suction | Suction hose clamps | Tighten, bleed per 6.3 |
| Reservoir level dropping | External leak | Walk lines, pit drip tray | Repair, report spill |
| Motor hot | Blocked fan cover | Fan cover | Clean |
| Star-delta fault A-260 | Contactor K3 stuck | Contactor tips | Replace K3 |
| Slow press movement | Pressure filter loaded | PDT-401 | Replace element |
| Water in oil | Heat exchanger leak | Oil sample, Karl Fischer | Pressure-test E1, replace |

---

## 9. Spare Parts

| Part | Part No. | Qty on site | Notes |
|---|---|---|---|
| Axial-piston pump 115 cc | HYD-P115-A4 | 1 | Complete, bench tested |
| Coupling insert | CPL-HPU03-01 | 2 | Elastomer, 98 Shore |
| Relief valve cartridge RV-1 | VLV-RV230-03 | 1 | Preset 230 bar |
| Solenoid valve Y1 | VLV-SOL-D05-24 | 2 | 24 V DC |
| Return filter element | FLT-R10-0450 | 4 | 10 micron |
| Pressure filter element | FLT-P05-0270 | 3 | 5 micron |
| Bladder, 50 L accumulator | ACC-BL-50-N | 2 | Nitrile |
| Pressure transmitter PT-101 | SNS-PT-250B | 2 | 0-250 bar, 4-20 mA |
| Temperature sensor TT-201 | SNS-PT100-1 | 3 | Pt100 |
| Contactor K1/K2/K3 | ELC-CTR-80A | 2 | 80 A, 24 V DC coil |
| Heater H1 element | HTR-H1-2KW | 1 | 2 kW, 230 V |
| Plate heat exchanger gasket set | HX-E1-GSK | 1 | |
| Hose, 1 in, 210 bar, 2 m | HSE-1IN-2M | 3 | |
| Oil, ISO VG 46, 20 L pail | OIL-VG46-20 | 10 | |

---

## 10. Personal Protective Equipment

- Safety glasses with side shields, or face shield when opening hydraulic lines.
- Oil-resistant gloves, nitrile.
- Steel-toe safety footwear, oil-resistant sole.
- Hearing protection in PR-2 above 85 dB(A).
- Arc-rated clothing, category 2, for cabinet work.
- Hard hat when working below press line piping.

> WARNING: Do not use bare hands to check for hydraulic leaks. A pinhole jet at 210 bar can inject oil through skin. Seek medical help immediately for any injection injury.

---

## 11. Revision History

| Rev | Date | Author | Change |
|---|---|---|---|
| A | 2019-06-02 | M. Brandt | First issue |
| B | 2021-02-18 | M. Brandt | Added kidney-loop pump P3 |
| C | 2023-09-11 | T. Okafor | Added alarms A-270, A-280; updated LOTO table |
| D | 2025-03-14 | T. Okafor | Added E-HPU03-03 breaker, revised filter schedule, ISO 4406 limits |
