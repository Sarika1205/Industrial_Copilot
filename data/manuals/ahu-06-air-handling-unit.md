# AHU-06 Paint Shop Air Handling Unit

Document: NBC-P2-HVAC-AHU-006, Revision C, 2024-11-19
Asset ID: **AHU-06**
Serves: Paint Shop Booths PB-1 and PB-2, flash-off zone, supply air 24,000 m3/h
Location: Roof plant room RP-3, above Paint Shop

---

## 1. Introduction

### 1.1 About this unit
AHU-06 is a 100 % fresh-air unit that conditions make-up air for the paint booths. It filters, heats, cools, humidifies and delivers air at a controlled temperature and humidity. Booth air must stay clean, because dust in the supply air causes finish defects.

### 1.2 Air path
Outside air damper D-1, bag pre-filter F1 (G4), panel filter F2 (F7), heating coil HC-1, cooling coil CC-1, steam humidifier HM-1, supply fan SF-1, final filter F3 (H13 HEPA in the booth ceiling).

### 1.3 Interlocks with the booths
The booth exhaust fans EF-6A and EF-6B must be running before SF-1 starts. If SF-1 stops, the booth spray guns lock out in 3 s.

---

## 2. Technical Data

| Item | Value |
|---|---|
| Manufacturer | Airflux Klima GmbH |
| Model | AFX-ZL-24 |
| Serial number | AFX-17-30871 |
| Supply airflow | 24,000 m3/h nominal (6.67 m3/s) |
| External static pressure | 650 Pa |
| Supply fan SF-1 | Plug fan EC/VFD, 22 kW, 400 V |
| Fan speed | 600-1,750 rpm, nominal 1,420 rpm |
| Fan motor current | 40 A FLA |
| Heating coil HC-1 | Hot water 80/60 C, 190 kW |
| Cooling coil CC-1 | Chilled water 7/12 C, 140 kW |
| Humidifier HM-1 | Steam, 30 kg/h, 24 V control |
| Filter F1 | G4, 592 x 592 x 96 mm, qty 12 |
| Filter F2 | F7 bag, 592 x 592 x 600 mm, qty 12 |
| Final filter F3 | H13, 610 x 610 mm, in booth ceilings |
| Casing | Double-skin, 50 mm mineral wool, 1,200 Pa class |
| Mass | 4,200 kg |

### 2.1 Setpoints

| Parameter | Setpoint |
|---|---|
| Supply air temperature | 22 C +/- 2 C |
| Supply relative humidity | 55 % +/- 5 % |
| Booth pressure | +15 Pa relative to the shop |
| Winter mix limit | Outside air > -15 C accepted |

---

## 3. Normal Operating Range

| Parameter | Normal | Alert | Alarm |
|---|---|---|---|
| Supply airflow | 22,800-25,200 m3/h | +/- 8 % | +/- 15 % |
| F1 filter dP | 40-120 Pa | 150 Pa | 200 Pa |
| F2 filter dP | 80-250 Pa | 300 Pa | 400 Pa |
| Supply temperature | 20-24 C | 18/26 C | 15/30 C |
| Fan vibration | < 2.0 mm/s | 3.5 | 5.5 |
| Fan bearing temperature | < 70 C | 80 C | 90 C |
| Heating coil water supply | 75-85 C | -- | -- |
| Frost protection (coil air-off) | > 6 C | 4 C | 2 C |
| Supply RH | 50-60 % | 40/65 % | 35/70 % |

---

## 4. Control Panel and Alarms

### 4.1 Panel
Control cabinet CP-AHU06 is in RP-3 beside the unit. The BMS graphic page is "PS-AHU06". Modes: AUTO, MANUAL (damper and fan test), OFF.

### 4.2 Alarm list

| Code | Description | Action |
|---|---|---|
| A-401 | Supply fan failure | Check VFD, motor overload |
| A-402 | Supply fan VFD fault | Read VFD code, reset |
| A-403 | Fan belt or coupling failure (airflow loss) | Check SF-1 drive |
| A-410 | Filter F1 dirty | Replace F1 panels |
| A-411 | Filter F2 dirty | Replace F2 bags |
| A-412 | Filter F3 dirty (booth ceiling) | Replace ceiling filter |
| A-420 | Frost alarm, coil air-off < 2 C | Heating valve full open, fan stop |
| A-421 | Frost thermostat tripped | Manual reset after cause |
| A-430 | Supply temperature high | Check cooling coil valve CV-2 |
| A-431 | Supply temperature low | Check heating valve CV-1 |
| A-440 | Humidity high | Check cooling coil dehumidification |
| A-441 | Humidity low | Check humidifier HM-1 |
| A-450 | Airflow low | Check dampers and filters |
| A-460 | Fire damper closed (FD-6) | Reset thermal fuse, check smoke detector |
| A-470 | Smoke detector active | Shut down unit, call fire alarm panel |
| A-480 | Booth pressure low | Check EF-6 fans and booth doors |
| A-490 | Damper actuator failure D-1 | Check feedback |

> WARNING: Smoke detected in the duct (A-470) closes D-1 and FD-6. Do not reset until the fire brigade releases the area.

---

## 5. Start-up and Shut-down

### 5.1 Start-up from OFF
1. Verify the booth exhaust fans EF-6A and EF-6B are available.
2. Open hot water valves HW-1/HW-2 and chilled water valves CW-1/CW-2.
3. Check steam supply to the humidifier at 1.5 bar.
4. Set mode AUTO on the BMS. The outside air damper D-1 opens first (30 s), then SF-1 ramps to 1,420 rpm over 60 s.
5. Check airflow 24,000 m3/h on FT-601.
6. Wait 20 minutes for temperature and humidity to stabilize before painting.

### 5.2 Shut-down
1. Stop spray operation. Allow booth purge for 10 minutes.
2. Set mode OFF. SF-1 ramps down, then D-1 closes.
3. In winter keep heating valve at minimum for frost protection.

---

## 6. Lockout/Tagout

> WARNING: Rotating fan wheels coast for up to 90 seconds. Do not open the fan section access door until the wheel has stopped. Spring-loaded dampers and pressurized water coils are present.

### 6.1 Energy sources

| Energy | Point | Method | Verification |
|---|---|---|---|
| 400 V supply to SF-1 VFD | E-AHU06-01 | Disconnect at CP-AHU06 | Test for dead at VFD input |
| VFD DC bus capacitors | E-AHU06-02 | Wait 10 minutes | DC bus below 50 V |
| 230 V control and heater supply | E-AHU06-03 | Breaker Q1 | Meter |
| Humidifier steam | S-AHU06-01 | Steam isolation valve, spade optional | Gauge 0 bar |
| Humidifier electrical | E-AHU06-04 | Breaker Q4 | Test |
| Hot water 80 C to HC-1 | W-AHU06-01 | Supply/return valves, drain | Temp < 40 C, drained |
| Chilled water to CC-1 | W-AHU06-02 | Supply/return valves | Locked closed |
| Damper actuator D-1 spring return | M-AHU06-01 | Mechanical lock on damper shaft | Pin in |
| Fan wheel inertia | n/a | Wait for stop | Visual, fan stationary |
| Exhaust fans EF-6A/6B | E-AHU06-05 | Breakers Q7, Q8 (when entering booths) | Test |
| Heated surfaces | n/a | Cool | Touch with IR gun |

### 6.2 Procedure
1. Notify Paint Shop supervisor. Stop spraying.
2. Stop AHU-06 from BMS (OFF).
3. Open disconnect E-AHU06-01. Lock and tag.
4. Open Q1, Q4, Q7 and Q8 as required. Lock and tag.
5. Wait 10 minutes for the VFD (E-AHU06-02). Test dead on VFD terminals U, V, W and L1-L3.
6. Close and lock steam valve S-AHU06-01.
7. Close the hot water valves W-AHU06-01 and chilled water W-AHU06-02. Lock. Bleed pressure at coil vents.
8. Pin damper shaft M-AHU06-01.
9. Verify the fan wheel is stationary before opening the access door. Use a rotation lock bar.
10. Zero energy check by attempting BMS start.

### 6.3 Restoration
Remove the damper pin, close doors and verify all panels are fitted, then restore water, steam, and finally power. Check filter seals are intact before restart.

---

## 7. Preventive Maintenance

| Interval | Task | ID |
|---|---|---|
| Daily | Check filter dP gauges F1, F2 | PM-AHU06-D1 |
| Daily | Check supply temperature and RH trend | PM-AHU06-D2 |
| Weekly | Inspect inside the unit through the window for leaks | PM-AHU06-W1 |
| Weekly | Check condensate drain trap | PM-AHU06-W2 |
| Monthly | Check fan vibration, bearing temperature | PM-AHU06-M1 |
| Monthly | Check damper operation D-1, FD-6 | PM-AHU06-M2 |
| Monthly | Replace F1 pre-filters (or at 200 Pa) | PM-AHU06-M3 |
| Quarterly | Replace F2 bag filters (or at 400 Pa) | PM-AHU06-Q1 |
| Quarterly | Grease fan bearings, 15 g each, Kluber Asonic GHY 72 | PM-AHU06-Q2 |
| Quarterly | Clean humidifier cylinder, check scale | PM-AHU06-Q3 |
| Semi-annual | Clean coils with low-pressure water and fin comb | PM-AHU06-H1 |
| Semi-annual | Test frost thermostat and fire damper | PM-AHU06-H2 |
| Annual | Replace F3 ceiling filters, DOP / integrity test | PM-AHU06-A1 |
| Annual | Calibrate airflow sensor FT-601, temperature, RH sensors | PM-AHU06-A2 |
| Annual | Check fan wheel balance and mounting | PM-AHU06-A3 |
| Annual | Disinfect drain pan | PM-AHU06-A4 |
| 5-yearly | Replace fan bearings, replace actuators | PM-AHU06-Y5 |

---

## 8. Troubleshooting

| Symptom | Likely cause | Check | Action |
|---|---|---|---|
| Low airflow | Dirty filters | F1, F2 dP | Replace filters |
| Low airflow | VFD speed limit | VFD frequency | Reset, check setpoint |
| Booth pressure low | EF-6 fans too fast or door open | EF speed | Rebalance |
| Dust on finish | F3 leak or filter bypass | Filter seals, DOP test | Reseal or replace |
| Supply too cold | Heating valve stuck | CV-1 position, coil temp | Replace actuator |
| Supply too warm | CV-2 stuck | CV-2 position | Replace actuator |
| Humidity out of range | Humidifier scaled | Cylinder | Clean or replace |
| Frost alarm A-420 | Hot water supply low | HC-1 supply temp | Restore heat |
| Fan vibration high | Wheel deposit or bearing | Wheel | Clean, replace |
| Noise at belt | N/A (direct drive) | Coupling | Not applicable |
| Water carry-over | Eliminator blocked | Eliminator | Clean |
| Condensate leak | Blocked trap | Trap | Clear |
| A-460 fire damper | Fuse | FD-6 link | Replace link |
| Odor in booth | Contaminated drain pan | Pan | Clean and disinfect |
| VFD trip A-402 | Overcurrent | Motor insulation | Test motor |

---

## 9. Spares

| Item | Part No. | Qty |
|---|---|---|
| G4 pre-filter 592x592x96 | FLT-G4-592-96 | 24 |
| F7 bag filter 592x592x600 | FLT-F7-592-600 | 12 |
| H13 ceiling filter 610x610 | FLT-H13-610 | 6 |
| Supply fan bearing set | BRG-AFX-SF1 | 1 |
| Plug fan wheel | FAN-AFX-560 | 0 |
| VFD, 22 kW | VFD-22K-400 | 1 |
| Damper actuator, 24 V, 20 Nm | ACT-24V-20 | 3 |
| Valve actuator, 24 V | ACT-24V-VLV | 3 |
| Humidifier cylinder | HM1-CYL-30 | 2 |
| Fire damper link, 72 C | FD-LNK-72 | 5 |
| Temperature/RH sensor | SNS-TRH-24 | 2 |
| Differential pressure switch | SNS-DPS-500 | 3 |
| Frost thermostat | SNS-FRT-2 | 1 |

---

## 10. PPE and Access

- Safety glasses and dust mask FFP2 when changing filters.
- Cut-resistant gloves around coil fins.
- Hard hat in RP-3 near low ducts.
- Fall protection: roof plant room access via ladder L-3 with guardrails; harness near the roof hatch.
- Hearing protection in the fan section.

---

## 11. Revision History

| Rev | Date | Author | Description |
|---|---|---|---|
| A | 2018-03-20 | K. Almeida | Original |
| B | 2021-09-01 | K. Almeida | VFD replaced, new alarm codes |
| C | 2024-11-19 | D. Petrov | Added F3 integrity test, E-AHU06-02 capacitor wait |
