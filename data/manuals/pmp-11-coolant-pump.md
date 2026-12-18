# PMP-11 Coolant Recirculation Pump - Maintenance and LOTO Manual

Document No. MM-PMP-11-002 | Revision B | Effective 2025-02-03
Owner: Machining Maintenance | Approved: Plant Engineering, EHS

> WARNING: Coolant systems may contain biocides and tramp oil. The pump and sump are connected to CNC machining centres. Isolating only the pump leaves coolant in lines and potentially live equipment nearby. Follow Section 4.

## 1. Equipment Overview

PMP-11 is a horizontal end-suction centrifugal pump circulating water-miscible coolant (7 percent emulsion) from the central sump to the machining centres in cell 3. Flow returns by gravity through a chip conveyor and paper-bed filter. A 7.5 kW motor drives the pump through a close-coupled shaft. A mechanical seal retains the fluid.

Location: Machining cell 3 sump room. Local disconnect: DS-11 on the motor stand. Isolation valves: suction gate valve GV-11-S and discharge gate valve GV-11-D. Pressure gauge PG-11 on discharge.

## 2. Specifications

| Parameter | Value |
|---|---|
| Asset ID | PMP-11 |
| Motor | 7.5 kW, 400 V, 3-phase, 2900 rpm |
| Flow | 90 m3/h nominal |
| Discharge pressure | 3.0-5.0 bar |
| Fluid | Water-miscible coolant, 7 percent, pH 8.8-9.3 |
| Seal | Single mechanical seal, SiC / carbon |
| Bearing | Grease lubricated 6309 / 6309, regrease 4000 h |
| Maximum fluid temperature | 45 C |

## 3. Normal Operating Ranges

| Signal | Normal range | Alert | Stop and investigate |
|---|---|---|---|
| temperature_c (bearing housing / fluid) | 25-40 C | above 40 C | above 55 C |
| pressure_bar (discharge) | 3.0-5.0 bar | below 3.0 or above 5.0 bar | below 2.0 bar or above 6.0 bar |
| vibration_mm_s (motor bearing, RMS) | 1.0-2.8 mm/s | above 2.8 mm/s | above 4.5 mm/s |

Pump must never run dry. Dry running destroys the mechanical seal in under one minute.

## 4. Lockout/Tagout Procedure (PMP-11)

Applies to any work on the pump, motor, seal, strainer or discharge piping.

### 4.1 Energy Sources

| Energy | Source | Isolation point |
|---|---|---|
| Electrical | 400 V motor supply and VFD control | Disconnect DS-11, VFD cabinet F3 |
| Hydraulic (fluid pressure) | Pump casing and pipework up to 5 bar | Gate valves GV-11-S and GV-11-D, drain DV-11 |
| Pneumatic | Instrument air to the level control valve at 4 bar | Valve AV-11 |
| Stored mechanical | Rotating impeller and shaft, spinning down | Wait for full stop |
| Gravity | Head of coolant in return lines, tank above pump | Close suction valve, drain casing |
| Chemical | Coolant, biocide, tramp oil | Wear PPE, contain spills |

### 4.2 Steps

1. Tell the cell 3 supervisor. Machines drawing coolant must be stopped or switched to alternate supply.
2. Stop PMP-11 from the local control station. Wait for the shaft to stop turning.
3. Open DS-11 and apply your lock and tag. Lock the VFD supply isolator in F3.
4. Close suction gate valve GV-11-S, then discharge gate valve GV-11-D. Lock and tag both.
5. Close air valve AV-11 and bleed the line. Apply lock and tag.
6. Slowly open the casing drain DV-11 into a containment tray. Confirm PG-11 reads 0 bar.
7. Check for residual voltage at motor terminals (VFD capacitors need 5 minutes to discharge).
8. Attempt a start from the local panel. The pump must not run.
9. Confirm the area is clean of slip hazards. Work may begin.

> WARNING: The impeller can still free-wheel if fluid flows back through the pump from elevated tanks. Always close both gate valves.

### 4.3 Restoring to Service

1. Close DV-11 and refit guards and the coupling cover.
2. Open suction valve GV-11-S first and vent air from the casing by the vent screw until fluid appears.
3. Remove locks. Restore DS-11 and VFD isolator.
4. Start the pump. Open GV-11-D slowly. Check pressure, seal weeping and noise.

## 5. Troubleshooting

| Symptom | Likely causes | Action |
|---|---|---|
| High temperature (above 40 C) | Bearing grease degraded; seal running dry; blocked discharge; coolant chiller fault | Check regrease date; throttled valve; check seal chamber; inspect chiller |
| Rapid temperature rise | Dry running, seized bearing | Stop pump immediately, isolate, check sump level |
| Pressure below 3.0 bar | Impeller wear; air in suction; strainer clogged; leak in downstream piping | Clean strainer; bleed air; inspect impeller; check pipe leaks |
| Pressure spike above 5.0 bar | Closed or blocked downstream valve; filter paper blinding; faulty pressure relief | Check discharge valve; inspect filter bed; check bypass |
| Fluctuating pressure | Cavitation; low sump level; vortexing | Check sump level; inspect suction line; slow VFD down |
| High vibration (above 2.8 mm/s) | Bearing wear; impeller imbalance from chips; misalignment; cavitation; loose bolts | Take vibration spectrum; clear impeller; check coupling and bolts |
| Vibration with gravelly noise | Cavitation | Raise sump level, clean suction strainer |
| Seal leak | Seal faces worn, dry running, abrasive chips | Isolate; replace seal; inspect shaft sleeve |
| Motor trips on overload | Impeller jammed; wrong rotation; high fluid density | Isolate; clear chips; confirm rotation arrow |

## 6. Routine Maintenance

- Daily: check discharge pressure, listen for cavitation, inspect seal for weeping.
- Weekly: clean suction strainer, check sump level and coolant concentration.
- Monthly: check coupling and mounting bolts, log vibration reading.
- Every 4000 h: regrease motor and pump bearings (maximum 15 g).
- Yearly: replace mechanical seal, inspect impeller wear ring, check motor insulation.

## 7. Personal Protective Equipment

- Safety glasses; splash goggles when draining casing.
- Nitrile gloves for coolant contact.
- Waterproof apron or coverall for drain and seal work.
- Safety boots with slip-resistant soles.
- Barrier cream; report any skin reaction to first aid.

## 8. Revision History

| Rev | Date | Description | Author |
|---|---|---|---|
| A | 2022-11-08 | Initial release | T. Nakamura |
| B | 2025-02-03 | Added VFD discharge wait, operating ranges, troubleshooting | T. Nakamura |
