# CMP-02 Rotary Screw Air Compressor - Maintenance and LOTO Manual

Document No. MM-CMP-02-004 | Revision C | Effective 2025-05-20
Owner: Utilities Maintenance | Approved: Plant Engineering, EHS

> WARNING: Compressed air at 7-9 bar can eject fittings and cause fatal injury. Hot oil and discharge piping can exceed 90 C. Never open any part of the air system until it has been vented and verified at 0 bar.

## 1. Equipment Overview

CMP-02 is a 90 kW oil-flooded rotary screw compressor in the utilities room, supplying plant air header H2. Air is compressed in the airend, passes through the oil separator vessel, then through the aftercooler and moisture separator before reaching the header. Oil is cooled in a plate or air-cooled radiator and returned to the airend.

Controls: Controller CC-02 (load/unload and modulating inlet), star-delta starter in cabinet MCC-2, bay 4. Local disconnect: DS-02. Discharge isolation valve: manual ball valve BV-02-01. Receiver tank: 2000 L, tag RV-02.

## 2. Specifications

| Parameter | Value |
|---|---|
| Asset ID | CMP-02 |
| Motor | 90 kW, 400 V, 3-phase |
| Free air delivery | 15.2 m3/min at 8 bar |
| Working pressure | 7.0-9.5 bar (unload set 9.5, load set 7.0) |
| Safety valve | Opens at 10.5 bar |
| Lubricant | Synthetic PAO compressor fluid, 55 L |
| Oil separator element | Replace at 4000 h or delta-P above 1.0 bar |
| Drive | Direct coupled, flexible coupling |

## 3. Normal Operating Ranges

| Signal | Normal range | Alert | Stop and investigate |
|---|---|---|---|
| temperature_c (airend discharge) | 70-90 C | above 90 C | above 105 C (controller trips) |
| pressure_bar (discharge) | 7.0-9.5 bar | above 9.5 bar sustained | above 10.2 bar |
| vibration_mm_s (airend drive end, RMS) | 2.0-4.5 mm/s | above 4.5 mm/s | above 7.1 mm/s |

Discharge temperature below 65 C for long periods causes condensation in the oil. Keep above the dew point margin of 10 C.

## 4. Lockout/Tagout Procedure (CMP-02)

Only authorised utilities technicians may perform this procedure. Each person applies a personal lock.

### 4.1 Energy Sources

| Energy | Source | Isolation point |
|---|---|---|
| Electrical | 400 V motor supply and 24 V control | Disconnect DS-02 in MCC-2 |
| Pneumatic | Separator vessel, internal piping, receiver RV-02, header H2 | Ball valve BV-02-01, vent valve VV-02 |
| Hydraulic (oil, pressurised) | Oil circuit up to 8 bar, hot | Vent separator, wait for cool-down |
| Stored mechanical | Rotor inertia after stop; spring loaded inlet valve | Allow rotation to stop fully |
| Thermal | Hot oil, airend, discharge piping | Cool for at least 20 minutes |
| Gravity | Heavy panels, raised separator cover | Support with lifting aid |

### 4.2 Steps

1. Notify utilities supervisor and production of the shutdown. Check header H2 users can tolerate loss of air.
2. Unload the compressor and let it run unloaded for 2 minutes to cool the oil.
3. Press STOP at CC-02. Wait until the rotor has fully stopped.
4. Open disconnect DS-02 to OFF. Apply lock and tag.
5. Close discharge ball valve BV-02-01. Apply lock and tag.
6. Slowly open vent valve VV-02 and bleed the separator vessel. Confirm the vessel gauge PG-02 reads 0 bar. Leave VV-02 open and locked.
7. Vent the receiver RV-02 downstream by opening its drain until it is silent and gauge reads 0 bar, if working on the receiver.
8. Allow at least 20 minutes for oil and airend surfaces to cool below 50 C. Verify with an infrared thermometer.
9. Test for voltage at the motor terminals and the controller supply with a rated meter. Confirm dead.
10. Attempt start at CC-02. It must not respond.
11. Work may begin.

> WARNING: Never loosen the oil filler cap or separator cover while the vessel reads any pressure. Trapped pressure can drive the cap out with force.

### 4.3 Restoring to Service

1. Remove tools and refit all guards and covers. Check oil level mid sight glass.
2. Close vent valve VV-02. Remove personal locks one at a time.
3. Open BV-02-01 slowly to repressurise the receiver and header.
4. Restore DS-02. Start at CC-02 and watch for leaks, abnormal noise and oil carryover.

## 5. Troubleshooting

| Symptom | Likely causes | Action |
|---|---|---|
| High discharge temperature (above 90 C) | Oil cooler blocked; low oil level; wrong oil; ambient above 40 C; thermostat valve stuck | Clean cooler fins; check oil level; check cooling fan; inspect thermostatic valve. Above 105 C the unit trips |
| Temperature low (below 65 C) | Thermostatic valve stuck open; light load operation | Replace thermostat; avoid short cycling |
| Pressure above 9.5 bar | Inlet valve not closing; unload solenoid failed; controller setpoint wrong | Check inlet valve and solenoid; check CC-02 settings; check safety valve is not lifting |
| Pressure will not reach 7 bar | Leaks in the header; inlet filter blocked; worn airend; demand above capacity | Perform leak survey; replace inlet filter; check delta-P across separator |
| Pressure spike on load change | Slow inlet valve response; moisture in the control line | Drain control line; check inlet valve; check solenoid |
| High vibration (above 4.5 mm/s) | Airend bearing wear; coupling misalignment; loose frame bolts; worn mounts | Measure spectrum; check coupling; torque bolts; plan bearing inspection |
| Vibration with rising temperature | Bearing failure beginning, low oil flow | Reduce load, schedule shutdown, raise P2 work order |
| Oil in air line | Separator element failed; oil level too high | Replace separator element; check level and scavenge line |
| Frequent trip on high temperature | Fouled cooler, low oil, faulty temperature sensor | Verify sensor against IR gun, clean cooler, check oil |

## 6. Routine Maintenance

- Daily: check oil level, discharge temperature and pressure, condensate drains.
- Weekly: inspect cooler for dust, check belts or couplings by eye, listen for noise change.
- Every 2000 h: replace oil filter, inspect inlet filter, check hoses.
- Every 4000 h: replace separator element and compressor fluid, grease motor bearings per tag.
- Yearly: test safety valve, calibrate pressure sensor, verify temperature trip points.

## 7. Personal Protective Equipment

- Safety glasses at all times, face shield when venting.
- Heat-resistant gloves for oil and piping work.
- Hearing protection (compressor room above 85 dBA).
- Safety boots, long sleeves, no loose jewellery.
- Hearing and eye protection when blowing down any filter housing.

## 8. Revision History

| Rev | Date | Description | Author |
|---|---|---|---|
| A | 2020-02-14 | Initial release | D. Hartmann |
| B | 2023-07-05 | Added 20 minute cool-down and IR verification step | D. Hartmann |
| C | 2025-05-20 | Added operating ranges and troubleshooting matrix | S. Lindqvist |
