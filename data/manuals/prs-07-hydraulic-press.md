# PRS-07 Hydraulic Press, Line 7 - Maintenance and LOTO Manual

Document No. MM-PRS-07-001 | Revision D | Effective 2025-03-11
Owner: Press Shop Maintenance | Approved: Plant Engineering, EHS

> WARNING: This machine stores energy in the main cylinder, the accumulator and the raised ram. Isolating the power supply alone does NOT make the press safe. Complete every step of Section 4 before placing any part of your body between the platens.

## 1. Equipment Overview

PRS-07 is a 400 tonne four-column hydraulic press serving forming line 7. A 55 kW electric motor drives a variable-displacement axial piston pump that supplies the main cylinder through a proportional valve block. A 20 L bladder accumulator provides rapid-advance flow. The ram is counterbalanced by two gas-charged cylinders.

Control cabinet: CP-07 (PLC, safety relay, VFD for the pump motor). Hydraulic power unit (HPU) sits behind the press at floor level. Reservoir capacity is 600 L of ISO VG 46 anti-wear hydraulic oil.

Location: Line 7, bay C. Local disconnect: DS-07A on column P-14. Hydraulic isolation: manual ball valve HV-07-01 on pump outlet and accumulator dump valve HV-07-02.

## 2. Specifications

| Parameter | Value |
|---|---|
| Asset ID | PRS-07 |
| Rated force | 400 tonne |
| Working pressure | 180-210 bar (system relief set at 230 bar) |
| Pump motor | 55 kW, 400 V, 3-phase, 50 Hz |
| Reservoir | 600 L, ISO VG 46 |
| Accumulator precharge | 80 bar nitrogen (check quarterly) |
| Ram stroke | 800 mm |
| Return line filter | 10 micron, bypass indicator at 3 bar delta-P |

## 3. Normal Operating Ranges

Values below are for a warm press under production load. The condition monitoring system trends these three signals every five minutes.

| Signal | Normal range | Alert | Stop and investigate |
|---|---|---|---|
| temperature_c (oil, reservoir) | 40-55 C | above 55 C | above 65 C |
| pressure_bar (system) | 180-210 bar | above 210 bar or below 180 bar under load | above 225 bar |
| vibration_mm_s (pump housing, RMS) | 1.5-3.5 mm/s | above 3.5 mm/s | above 7.1 mm/s |

Cold start: allow oil to reach 20 C before applying full tonnage. Run the pump unloaded for 10 minutes in winter.

## 4. Lockout/Tagout Procedure (PRS-07)

Authorised employees only. Each person working inside the press applies their own personal lock. Group lock box GLB-07 is located at DS-07A.

### 4.1 Energy Sources

| Energy | Source | Isolation point |
|---|---|---|
| Electrical | 400 V supply to pump motor and CP-07 | Disconnect DS-07A |
| Hydraulic | Pump, main cylinder, lines at up to 230 bar | Ball valve HV-07-01, bleed via HV-07-03 |
| Hydraulic (stored) | Bladder accumulator | Dump valve HV-07-02 |
| Pneumatic | 6 bar plant air to die cushion and clutch of feeder | Valve AV-07-01, bleed AV-07-02 |
| Stored mechanical | Counterbalance gas cylinders | Ram pinned with safety props |
| Gravity | Ram, upper die, moving platen | Safety props SP-1 and SP-2 |

### 4.2 Steps

1. Notify the line 7 supervisor and operators. Record the job on the LOTO permit.
2. Cycle the ram to the fully UP position at the end of the shift, then stop the machine with the normal stop control.
3. Press the E-stop on CP-07. Confirm the status lamp shows red.
4. Turn disconnect DS-07A to OFF. Apply your lock and tag. Do not rely on the E-stop alone.
5. Close hydraulic ball valve HV-07-01. Apply lock and tag.
6. Open accumulator dump valve HV-07-02 and hold open until the accumulator gauge reads 0 bar. Lock the valve in the open position.
7. Open bleed valve HV-07-03 to relieve line pressure. Confirm main gauge PG-07-1 reads 0 bar.
8. Close and lock pneumatic supply valve AV-07-01. Open AV-07-02 and confirm the air gauge reads 0 bar.
9. Insert safety props SP-1 and SP-2 under the ram. Lower the ram slowly onto the props using the jog control before the control power is isolated, or use the manual lowering valve HV-07-04 if power is already off.
10. Verify zero energy: attempt a START from CP-07 with the lock applied. Nothing may move. Test with a multimeter that no voltage is present at the motor terminals.
11. Keep the keys with you. Work may begin.

> WARNING: Never start work under the ram on hydraulic pressure alone. Hydraulic systems creep. Props are mandatory.

### 4.3 Restoring to Service

1. Remove tools, props and loose material. Count tools out and in.
2. Check guards and light curtains are refitted and tested.
3. Close HV-07-02 and HV-07-03. Open HV-07-01 and AV-07-01.
4. Each person removes their own lock. Supervisor removes the group lock last.
5. Switch DS-07A to ON, reset the E-stop and run three dry cycles with the area clear.

## 5. Troubleshooting

| Symptom | Likely causes | Action |
|---|---|---|
| High oil temperature (above 55 C) | Cooler fouled or water flow low; relief valve passing; oil level low; excess idle running at pressure | Check cooler water flow and clean strainer; check oil level; inspect relief valve for chatter; log reading. Above 65 C stop the press |
| Temperature climbing slowly over days | Internal pump wear, loss of volumetric efficiency | Check case drain flow; plan pump overhaul; raise work order |
| Pressure spike above 210 bar | Faulty proportional valve; accumulator precharge too high; blocked return | Check accumulator precharge (80 bar); inspect valve spool; do not adjust relief above 230 bar |
| Pressure drops below 180 bar under load | Pump wear, worn seals, leaking cylinder, suction strainer blocked | Check case drain; inspect cylinder seals; check suction line for air |
| Pressure hunting or oscillation | Air in oil; cavitation; sticking valve | Bleed system; check reservoir level and breather; clean valve |
| High vibration (above 3.5 mm/s) | Pump bearing wear; coupling misalignment; cavitation; loose mounting bolts | Check coupling alignment; torque foundation bolts; listen for cavitation; take vibration spectrum |
| Vibration with high temperature together | Failing pump bearing or internal wear | Stop at next safe point and open a P2 work order |
| Ram creeps down when stopped | Worn counterbalance valve or piston seals | Fit props before any work; raise work order P2 |
| Oil leak at fittings | Loose or damaged hose, seals | Isolate (Section 4); replace hose; never touch pressurised leaks by hand |

> WARNING: A pinhole leak at 200 bar can inject oil through skin. Treat any injection injury as an emergency and go to first aid immediately.

## 6. Routine Maintenance

- Daily: check oil level, leaks, temperature trend, guard interlocks.
- Weekly: check return filter indicator, grease column bushings.
- Monthly: sample oil for particle count; target ISO 4406 18/16/13 or better.
- Quarterly: check accumulator precharge, test light curtain stop time, inspect hoses.
- Yearly: replace return and pressure filters, calibrate pressure transmitters, test safety relay.

## 7. Personal Protective Equipment

- Safety glasses with side shields; face shield when bleeding lines.
- Oil-resistant gloves, cut-resistant when handling dies.
- Steel-toe safety boots with metatarsal guards.
- Hearing protection in the press bay.
- Hard hat when working beneath the upper structure.
- No loose clothing, rings or hanging lanyards near the die area.

## 8. Revision History

| Rev | Date | Description | Author |
|---|---|---|---|
| A | 2021-06-02 | Initial release | R. Whitfield |
| B | 2022-09-19 | Added accumulator dump step after near miss | R. Whitfield |
| C | 2024-01-30 | Added safety props requirement, SP-1 and SP-2 | M. Okafor |
| D | 2025-03-11 | Added operating ranges table and troubleshooting matrix | M. Okafor |
