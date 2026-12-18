# CNV-04 Conveyor Drive, Packing Hall 4 - Maintenance and LOTO Manual

Document No. MM-CNV-04-003 | Revision C | Effective 2025-04-14
Owner: Packaging Maintenance | Approved: Plant Engineering, EHS

> WARNING: Belt conveyors trap and draw in hands, hair and clothing at nip points. The belt carries stored tension and the loaded section can move by gravity when the drive is released. Do not reach into the drive or tail section until fully isolated.

## 1. Equipment Overview

CNV-04 is a 32 m troughed belt conveyor moving cartons from the filling lines to the palletiser in packing hall 4. A 15 kW geared motor drives the head pulley through a helical-bevel gearbox. A pneumatic take-up cylinder at the tail pulley keeps belt tension constant. Belt speed is 1.2 m/s controlled by VFD in cabinet DR-4.

Local disconnect: DS-04 at the head station. Pneumatic isolation: valve AV-04-01 on the take-up manifold. Emergency pull cords run the full length of both sides.

## 2. Specifications

| Parameter | Value |
|---|---|
| Asset ID | CNV-04 |
| Drive motor | 15 kW, 400 V, 3-phase, 1450 rpm |
| Gearbox | Helical-bevel, ratio 22:1, ISO VG 220 oil, 4.5 L |
| Belt | 800 mm wide, 3-ply, EP 400/3 |
| Belt speed | 1.2 m/s |
| Pneumatic tensioner pressure | 0.5-1.5 bar |
| Maximum load | 60 kg per metre |

## 3. Normal Operating Ranges

| Signal | Normal range | Alert | Stop and investigate |
|---|---|---|---|
| temperature_c (gearbox housing) | 30-50 C | above 50 C | above 70 C |
| pressure_bar (pneumatic tensioner) | 0.5-1.5 bar | below 0.5 or above 1.5 bar | below 0.3 bar or above 2.0 bar |
| vibration_mm_s (gearbox, RMS) | 2.0-5.0 mm/s | above 5.0 mm/s | above 7.1 mm/s |

Tensioner pressure sets belt tension. Low pressure causes slip; high pressure overloads the bearings and shortens belt life.

## 4. Lockout/Tagout Procedure (CNV-04)

Required for belt changes, roller replacement, pulley lagging, gearbox work and clearing jams that need access to nip points.

### 4.1 Energy Sources

| Energy | Source | Isolation point |
|---|---|---|
| Electrical | 400 V motor feed and VFD in DR-4 | Disconnect DS-04, DR-4 isolator |
| Pneumatic | 6 bar plant air feeding the tensioner cylinder at 0.5-1.5 bar | Valve AV-04-01, bleed valve AV-04-02 |
| Stored mechanical | Belt tension, take-up cylinder load, gearbox backlash | Release tension via AV-04-02, then pin take-up carriage |
| Gravity | Loaded belt on incline section, product on belt, take-up weight | Clear belt, fit belt clamp BC-04 |
| Hydraulic | None (gearbox oil is splash-lubricated, not pressurised) | Not applicable |
| Thermal | Gearbox surface may reach 70 C | Allow to cool before touching |

### 4.2 Steps

1. Inform the packing hall supervisor and palletiser operator. Place a sign at both ends.
2. Stop the conveyor from the control panel and clear product from the belt.
3. Open DS-04 and isolate DR-4 VFD supply. Apply your lock and tag at each.
4. Wait 5 minutes for VFD capacitors to discharge. Test for dead at the motor terminals.
5. Close pneumatic valve AV-04-01 and lock it.
6. Open bleed valve AV-04-02 to release the tensioner. Confirm pressure gauge PG-04 reads 0 bar. The tail carriage will move; keep clear.
7. Install belt clamp BC-04 on the incline section to hold the belt against gravity.
8. Pin the take-up carriage with transport pin TP-04.
9. Verify: press START at the panel. The belt must not move. Check pull cords are reset.
10. Work may begin.

> WARNING: Releasing tension can cause the belt to run backwards on an incline. The belt clamp must be fitted before any person enters the area.

### 4.3 Restoring to Service

1. Remove clamp BC-04 and pin TP-04. Refit all guards at pulleys and rollers.
2. Close AV-04-02. Remove locks and open AV-04-01, allowing the tensioner to reach 0.5-1.5 bar.
3. Close and restore DS-04, then reset the e-stop and pull cords.
4. Run empty for 5 minutes. Check belt tracking and drive noise.

## 5. Troubleshooting

| Symptom | Likely causes | Action |
|---|---|---|
| High gearbox temperature (above 50 C) | Oil level low or degraded; overload; blocked cooling fins; seized roller | Check oil level and colour; clear dust; check belt load and rollers |
| Temperature rise with unusual noise | Bearing or gear wear | Stop, isolate, inspect; raise P2 work order |
| Tensioner pressure low (below 0.5 bar) | Air leak at cylinder or hose; regulator drift; supply valve partially closed | Soap test fittings; check regulator; belt slip likely |
| Tensioner pressure high (above 1.5 bar) | Regulator fault; blocked exhaust; wrong setting | Check regulator and vent; reset to 1.0 bar; check belt tension |
| Pressure fluctuating | Compressed air header sag; faulty regulator diaphragm | Check upstream pressure; replace regulator |
| High vibration (above 5.0 mm/s) | Gearbox bearing wear; coupling or motor misalignment; loose roller; belt splice damage | Measure spectrum; inspect rollers; check coupling and bolts |
| Vibration rising weekly with temperature | Developing gearbox bearing fault | Plan replacement; raise work order |
| Belt slips at head pulley | Low tensioner pressure; worn lagging; wet or contaminated belt | Raise tension within range; replace lagging; clean belt |
| Belt tracks to one side | Misaligned roller or pulley; uneven loading | Adjust training idlers; check tail pulley |

## 6. Routine Maintenance

- Daily: check belt tracking, listen for noisy rollers, check pull cords operate.
- Weekly: check tensioner pressure, gearbox oil level, guard integrity.
- Monthly: grease pulley bearings, log vibration readings, clean fins.
- Every 6 months: change gearbox oil, inspect lagging and belt splice.
- Yearly: check pull cord switches, calibrate pressure regulator.

## 7. Personal Protective Equipment

- Safety glasses and hard hat when working beneath the incline.
- Cut-resistant gloves around belt edges; remove gloves near moving parts.
- Safety boots with steel toe.
- Hair tied back, no loose clothing, jewellery or lanyards.
- Hearing protection near the gearbox.

## 8. Revision History

| Rev | Date | Description | Author |
|---|---|---|---|
| A | 2019-08-26 | Initial release | P. Delacroix |
| B | 2022-04-11 | Added belt clamp BC-04 requirement | P. Delacroix |
| C | 2025-04-14 | Tensioner pressure ranges and troubleshooting added | A. Mensah |
