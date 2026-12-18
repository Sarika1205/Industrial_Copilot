# CHL-02 Process Chiller, 350 kW, R-513A

**Manual:** NBC-P2-UTL-CHL-002
**Rev:** E, issued 2025-04-08
**Asset:** CHL-02
**Location:** Utility Yard U-2, north pad
**Serves:** Injection molding hall process water loop PW-2, 7 C supply

---

## Section 1 - Introduction

### 1.1 Equipment summary
Asset CHL-02 is a water-cooled screw chiller with a nominal capacity of 350 kW at 7 C leaving water and 30 C condenser entering water. It uses refrigerant R-513A (HFO/HFC blend, A1 safety group). Cooling is provided to PW-2 and the mold temperature units in the molding hall.

### 1.2 Related assets
- Cooling tower CT-2 and condenser water pumps CWP-2A/2B.
- Chilled water pumps CHP-2A/2B (duty/standby, 11 kW each).
- Buffer tank BT-2, 2,000 L.
- Chiller room refrigerant monitor RM-1.

### 1.3 Refrigerant handling
Only personnel holding F-gas certification may open the refrigerant circuit. Leak checks follow the site F-gas register.

---

## Section 2 - Specifications

### 2.1 Chiller data

| Item | Value |
|---|---|
| Manufacturer | Arctica Thermal Systems |
| Model | AT-WS350-R513 |
| Serial no. | ATS-20-9950 |
| Refrigerant | R-513A, charge 62 kg (circuit 1) |
| Global warming potential | 631 (AR4) |
| Compressor | Semi-hermetic twin-screw, 1 unit, 78 kW |
| Compressor motor | 400 V, 3-ph, 50 Hz, 142 A FLA, soft starter |
| Capacity control | Slide valve, 25-100 % stepless |
| Cooling capacity | 350 kW at 7 C / 30 C |
| COP (full load) | 5.1 |
| Evaporator | Shell and tube flooded, 12 m2 |
| Condenser | Shell and tube, 14 m2 |
| Chilled water flow | 60 m3/h at 5 C delta-T |
| Condenser water flow | 75 m3/h |
| Design pressure, high side | 21 bar(g) |
| Design pressure, low side | 16 bar(g) |
| Oil | POE, ISO VG 68, charge 24 L |
| Mass, operating | 3,650 kg |
| Sound pressure at 1 m | 74 dB(A) |

### 2.2 Water circuits

| Circuit | Normal | Fluid |
|---|---|---|
| Chilled water supply | 7.0 C | Water + 25 % propylene glycol |
| Chilled water return | 12.0 C | Same |
| Condenser inlet | 22-32 C | Treated tower water |
| Condenser outlet | 27-37 C | Same |

---

## Section 3 - Normal Operating Conditions

| Parameter | Normal | Warning | Trip |
|---|---|---|---|
| Chilled water leaving temp | 6.5-7.5 C | 9 C | 3 C (freeze protect) |
| Evaporator pressure | 3.5-4.5 bar(g) | 3.0 | 2.2 bar(g) |
| Condenser pressure | 8.5-12 bar(g) | 14 | 17 bar(g) |
| Discharge temperature | 65-85 C | 95 C | 105 C |
| Oil pressure differential | 2.5-4 bar | 1.8 | 1.2 bar |
| Oil temperature | 45-60 C | 70 C | 80 C |
| Motor current | 80-135 A | 140 A | 150 A |
| Superheat | 4-7 K | 10 | -- |
| Evaporator approach | 1.5-3 K | 5 | -- |
| Condenser approach | 2-4 K | 6 | -- |
| Compressor vibration | < 2.5 mm/s | 4.0 | 6.0 |
| Refrigerant in room (RM-1) | < 100 ppm | 500 ppm | 1,000 ppm |

---

## Section 4 - Controller and Alarms

### 4.1 Controller
The unit controller MC-5 has a 7-inch touchscreen. Modes: OFF, AUTO, MANUAL (service only). Setpoint 7.0 C. Demand limit 100 %.

### 4.2 Alarm codes

| Code | Alarm | Typical cause |
|---|---|---|
| A-301 | Low chilled water flow | Pump off, strainer blocked |
| A-302 | Low condenser water flow | CWP-2 tripped, valve shut |
| A-310 | Freeze protection | LWT < 3 C |
| A-311 | Evaporator pressure low | Low charge, low load, fouled evaporator |
| A-320 | High condenser pressure warning | Tower fault, fouled condenser |
| A-321 | High pressure cut-out | HP switch HPS-1 at 17 bar |
| A-330 | High discharge temperature | Low charge, high compression ratio |
| A-340 | Low oil differential | Oil filter blocked, oil pump |
| A-341 | Oil level low | Leaks, oil return problem |
| A-350 | Motor overcurrent | Hot condenser water, phase issue |
| A-351 | Soft starter fault | Thyristor fault, supply |
| A-360 | Phase loss or reversal | Supply |
| A-370 | Refrigerant leak detected | RM-1 above 500 ppm |
| A-371 | Refrigerant leak, evacuate | RM-1 above 1,000 ppm |
| A-380 | Sensor fault | Open or short on probe |
| A-390 | Slide valve position fault | Actuator or feedback |
| A-395 | Compressor short cycling | Control setting, low load |

> WARNING: On A-371 leave the chiller room, ventilate from outside, and do not re-enter until RM-1 reads below 100 ppm. R-513A displaces oxygen.

---

## Section 5 - Operation

### 5.1 Pre-start
1. Verify cooling tower CT-2 fan and condenser pump CWP-2A are running, flow above 60 m3/h.
2. Verify chilled water pump CHP-2A is running, flow above 48 m3/h.
3. Check no active alarms. Oil heater has been on for at least 12 h after long shutdown.
4. Check the sight glass: oil level mid-glass, refrigerant clear (no bubbles at full load).

### 5.2 Start-up
1. Set unit mode to AUTO on MC-5.
2. The unit runs a 120 s pre-lube, then starts the compressor on the soft starter (8 s ramp).
3. The slide valve loads as water temperature requires.
4. Watch oil differential rising above 2.5 bar within 30 s.

### 5.3 Shut-down
1. Set the mode to OFF. The slide valve unloads and the compressor stops after 30 s.
2. Leave chilled and condenser pumps running 5 min.
3. For long shutdown, keep the oil heater energized.

### 5.4 Restart restrictions
The compressor allows a maximum of 6 starts per hour and a minimum 10 min off time.

---

## Section 6 - Lockout/Tagout

> WARNING: Do not open any refrigerant line without recovery. Refrigerant liquid can cause frostbite. Condenser and evaporator water can be at pressure.

### 6.1 Isolation points

| Energy | ID | Device | Verify |
|---|---|---|---|
| 400 V compressor supply | E-CHL02-01 | Main disconnect in panel | Test dead at the compressor terminals |
| 230 V control and oil heater | E-CHL02-02 | Breaker Q2 | Test dead |
| Chilled water pumps CHP-2A/2B | E-CHL02-03 | Pump breakers in MCC-U2 bucket 14, 15 | Test dead |
| Condenser water pumps CWP-2A/2B | E-CHL02-04 | MCC-U2 bucket 16, 17 | Test dead |
| Cooling tower fan | E-CHL02-05 | MCC-U2 bucket 18 | Test dead |
| Refrigerant pressure | R-CHL02-01 | Liquid line service valve | Gauge 0 bar after recovery |
| Refrigerant pressure | R-CHL02-02 | Suction service valve | Gauge 0 bar after recovery |
| Chilled water to PW-2 | W-CHL02-01 | Supply and return butterfly valves | Locked closed, drain open |
| Condenser water | W-CHL02-02 | Inlet and outlet valves | Locked closed |
| Oil heater, hot oil 60 C | -- | Allow to cool | IR gun < 40 C |
| Soft starter capacitor | -- | Wait 5 min | Voltage < 50 V |

### 6.2 Procedure
1. Notify the molding hall supervisor of loss of PW-2 cooling. Obtain permit.
2. Stop the chiller from MC-5. Wait for the compressor to stop fully.
3. Open and lock E-CHL02-01, then Q2.
4. Lock out CHP-2A/2B, CWP-2A/2B and the CT-2 fan at MCC-U2.
5. Wait 5 minutes, then test dead at compressor terminals.
6. Close R-CHL02-01 and R-CHL02-02 only for pump-down; lock both closed.
7. Close W-CHL02-01 and W-CHL02-02 valves. Lock. Open drains and verify no flow.
8. For any refrigerant work, an F-gas technician recovers the charge into cylinder.
9. Apply tags, group lock box LB-CHL02, personal locks.
10. Attempt start on MC-5. Return to OFF.

### 6.3 Restoration
Remove locks in reverse order. Restore water valves first, vent air at the high points, then start pumps and finally the chiller. Check for leaks with the electronic detector (limit 3 g/year).

---

## Section 7 - Maintenance Schedule

| Frequency | Activity | Ref |
|---|---|---|
| Daily | Log temperatures, pressures, amps from MC-5 | PM-CHL02-D1 |
| Daily | Check oil sight glass, water leaks | PM-CHL02-D2 |
| Daily | Check refrigerant monitor RM-1 reading | PM-CHL02-D3 |
| Weekly | Clean strainers on chilled and condenser circuits | PM-CHL02-W1 |
| Weekly | Check glycol concentration, 25 % +/- 2 % | PM-CHL02-W2 |
| Weekly | Cooling tower basin check, biocide dose | PM-CHL02-W3 |
| Monthly | Leak test of joints with electronic detector | PM-CHL02-M1 |
| Monthly | Test pump change-over | PM-CHL02-M2 |
| Monthly | Check HP switch and oil heater | PM-CHL02-M3 |
| Quarterly | Oil analysis | PM-CHL02-Q1 |
| Quarterly | Check electrical terminals, thermographic scan | PM-CHL02-Q2 |
| Semi-annual | Replace oil filter | PM-CHL02-H1 |
| Semi-annual | Calibrate refrigerant monitor RM-1 | PM-CHL02-H2 |
| Annual | Clean condenser tubes (brush) | PM-CHL02-A1 |
| Annual | Evaporator eddy-current check, one tube in 20 | PM-CHL02-A2 |
| Annual | Test safety relief valves SRV-1/2 | PM-CHL02-A3 |
| Annual | Statutory pressure equipment inspection | PM-CHL02-A4 |
| 3-yearly | Replace relief valves | PM-CHL02-Y3 |
| 6-yearly | Compressor overhaul or inspection | PM-CHL02-Y6 |

---

## Section 8 - Troubleshooting

| Symptom | Likely cause | Check | Action |
|---|---|---|---|
| LWT too high | Overload, low charge, fouled tubes | Superheat, approach | Reduce load, check charge |
| A-321 high pressure trip | Fouled condenser or tower | Condenser approach | Clean tubes, check CT-2 |
| A-311 low evap pressure | Low refrigerant | Sight glass bubbles | Leak search, recover and recharge |
| A-340 low oil differential | Oil filter blocked | Filter dP | Replace filter |
| A-330 high discharge temp | Low charge | Superheat | Check charge |
| Compressor short cycles | Low load, setpoint dead band | Controller | Increase buffer volume, adjust |
| A-301 flow | Strainer blocked | Differential gauge | Clean |
| A-350 overcurrent | High condenser water | Condenser temp | Fix tower |
| Noise in compressor | Bearing wear, liquid slugging | Vibration | Check superheat, inspect |
| Unit loses cooling slowly | Glycol too diluted, fouled evaporator | Glycol refractometer | Adjust glycol |
| A-380 sensor fault | Probe | Resistance of probe | Replace |
| A-370 leak | Joint or valve | Electronic detector | Repair, log in F-gas register |
| Oil in sight glass low | Oil carry-over | Separator | Check oil return |
| Freeze alarm A-310 | Low flow | Flow switch | Restore flow, thaw |
| Water in oil | Tube leak | Oil analysis | Find tube, plug |

---

## Section 9 - Spare Parts

| Description | Part No. | Qty |
|---|---|---|
| Oil filter element | CHL-OF-AT350 | 4 |
| Oil, POE ISO VG 68, 20 L | OIL-POE68-20 | 3 |
| Pressure transducer, high side 0-30 bar | SNS-PT-30B | 2 |
| Pressure transducer, low side 0-16 bar | SNS-PT-16B | 2 |
| Temperature sensor NTC | SNS-NTC-10K | 4 |
| Slide valve actuator | CHL-SVA-02 | 1 |
| Soft starter, 142 A | ELC-SS-150A | 1 |
| HP switch | CHL-HPS-21 | 2 |
| Flow switch | SNS-FLW-DN100 | 2 |
| Safety relief valve | SRV-R513-21 | 2 |
| Refrigerant R-513A, 10 kg cylinder | REF-513A-10 | 4 |
| Condenser tube brush set | CHL-BRS-18 | 1 |
| Strainer basket | STR-DN100 | 2 |
| Shaft coupling | CHL-CPL-AT350 | 1 |

---

## Section 10 - Safety Equipment and PPE

- Safety glasses, cryogenic gloves for refrigerant handling.
- Portable refrigerant leak detector.
- Escape route marked at chiller room door; door opens outward.
- Hearing protection not normally required.
- Arc-rated clothing for switchgear work.

---

## Section 11 - Revision Record

| Rev | Date | Note |
|---|---|---|
| A | 2020-08-15 | New installation, R-134a |
| B | 2021-10-05 | Added condenser tube brush task |
| C | 2022-12-12 | Conversion to R-513A, charge 62 kg |
| D | 2024-03-04 | Added RM-1 alarms A-370 and A-371 |
| E | 2025-04-08 | Rewrote LOTO table, added E-CHL02-05 |
