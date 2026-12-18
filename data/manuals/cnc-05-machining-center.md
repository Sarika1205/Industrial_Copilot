# CNC-05 Five-Axis Vertical Machining Center
## Operator, Setup and Maintenance Manual

| | |
|---|---|
| Document number | NBC-P2-MAN-CNC-005 |
| Revision | B |
| Issue date | 2025-06-02 |
| Asset | **CNC-05** |
| Location | Plant 2, Machine Shop, Bay M3, position 5 |
| Prepared by | Machine Shop Engineering |

Asset CNC-05 is a 5-axis vertical machining center with a 18,000 rpm spindle. It machines aluminum housings and steel brackets for the Plant 2 product lines.

---

## 1. Machine Overview

### 1.1 Description
CNC-05 is a trunnion-table machining center. X, Y and Z axes move the spindle head and column; A (tilt) and C (rotary) axes are in the table. The machine is enclosed in a sheet-metal cabin with interlocked front doors and a polycarbonate window.

### 1.2 Main assemblies
- Spindle head with 18,000 rpm built-in motor spindle, HSK-A63 tool interface.
- 30-tool chain magazine at the left side, tool change time 2.1 s tool-to-tool.
- Trunnion table, 400 mm diameter.
- Chip conveyor, hinged belt, at rear, with coolant tank CT-1 (600 L).
- Hydraulic unit HU-5 for clamping and counterbalance, 60 bar.
- Pneumatic unit for tool taper blow-off and door actuator, 6 bar.
- Control cabinet CC-CNC05 on the right side of the cabin.
- Electrical main disconnect E-CNC05-01 on the cabinet face.

---

## 2. Technical Data

### 2.1 Machine data

| Item | Value |
|---|---|
| Manufacturer | Kessler-Hahn Werkzeugmaschinen |
| Model | KH-V5X 400 |
| Serial no. | KH5X-22-1183 |
| Control | Siemens Sinumerik 840D sl |
| Travels X / Y / Z | 650 / 520 / 475 mm |
| Table A axis (tilt) | -110 to +30 degrees |
| Table C axis (rotary) | 360 degrees continuous |
| Spindle speed | 20 to 18,000 rpm |
| Spindle power | 35 kW (S1 25 kW) at 400 V |
| Spindle torque | 130 Nm peak (S6 40 %) |
| Rapid traverse | 48 m/min on X, Y, Z |
| Positioning accuracy | 0.006 mm |
| Repeatability | 0.003 mm |
| Max workpiece mass on table | 300 kg |
| Tool magazine | 30 pockets |
| Max tool diameter / length | 80 mm / 300 mm |
| Max tool mass | 6 kg |
| Coolant through spindle | 20 bar, 25 L/min |
| Machine mass | 11,800 kg |

### 2.2 Supply requirements

| Utility | Value |
|---|---|
| Electrical | 400 V, 3-phase, 50 Hz, 63 A |
| Compressed air | 6 bar min, ISO 8573-1 class 4.4.4, 400 L/min |
| Coolant | 7 % emulsion, Hocut 795, pH 8.8-9.2 |
| Spindle chiller | Integrated, 4 kW |

---

## 3. Safety Features

### 3.1 Door interlocks
Front doors DI-1 and DI-2 have dual-channel safety switches (PL d). With a door open, spindle rotation is limited to 50 rpm and axis feed to 2 m/min with enable switch held (setup mode only).

### 3.2 Emergency stops
PB-ES1 is on the main operator panel, PB-ES2 on the handwheel, PB-ES3 on the rear cabinet.

### 3.3 Other protection
- Spindle overload and collision detection on all axes.
- Tool breakage detector TB-1 (laser).
- Fire detection in cabin, linked to alarm A-9040.

> WARNING: Do not defeat door interlocks. Workpieces and tools can be thrown from the spindle at 18,000 rpm.

---

## 4. Normal Operating Ranges

| Parameter | Normal | Warning | Fault |
|---|---|---|---|
| Spindle bearing temperature | 25-45 C | 55 C | 65 C |
| Spindle vibration (mm/s RMS) | < 1.2 | 2.0 | 3.5 |
| Spindle chiller supply temperature | 20 +/- 1 C | +/- 2 C | +/- 3 C |
| Spindle load (continuous) | < 70 % | 90 % | 110 % (overload) |
| Hydraulic pressure HU-5 | 55-62 bar | < 50 bar | < 40 bar |
| Compressed air pressure | 5.8-6.5 bar | 5.4 bar | 5.0 bar |
| Coolant concentration | 6.5-8 % | 5.5 % | 4 % |
| Coolant temperature | 18-30 C | 35 C | 40 C |
| Way lube pressure | 12-20 bar at pulse | -- | < 8 bar |
| Axis motor temperature | < 80 C | 100 C | 120 C |
| Control cabinet temperature | < 35 C | 40 C | 45 C |
| Ambient temperature (shop) | 18-26 C | 30 C | 35 C |

---

## 5. Controls and Alarms

### 5.1 Operator panel
The panel has the Sinumerik OP 019 screen, machine control panel with mode keys (AUTO, MDA, JOG, REF), spindle override 50-120 %, feed override 0-120 %, cycle start, cycle stop, and a keyswitch KS-1 (positions 0, 1 operator, 2 setter, 3 service).

### 5.2 Alarm list

| Alarm | Meaning | Cause | Response |
|---|---|---|---|
| A-9001 | Emergency stop active | PB-ES pressed | Reset, re-reference axes |
| A-9010 | Door open during cycle | DI-1 / DI-2 | Close door, cycle start |
| A-9020 | Spindle overtemperature | Bearing > 65 C | Stop, check chiller |
| A-9021 | Spindle chiller fault | Chiller alarm contact | Check chiller level and flow |
| A-9025 | Spindle vibration high | Imbalanced tool or bearing wear | Replace tool, check holder |
| A-9030 | Hydraulic pressure low | < 40 bar | Check HU-5 level and pump |
| A-9040 | Fire detector active in cabin | Smoke or heat | Evacuate, use fire plan |
| A-9050 | Tool breakage detected | TB-1 | Replace tool, check program |
| A-9055 | Tool magazine position error | Chain jam | Clear, home magazine |
| A-9060 | Axis following error X | Drive overload or collision | Back off, check way covers |
| A-9061 | Axis following error Y | Same | Same |
| A-9062 | Axis following error Z | Same | Check brake on Z axis |
| A-9070 | Compressed air low | < 5.0 bar | Check supply and regulator |
| A-9080 | Way lube low level | Reservoir low | Fill, bleed |
| A-9090 | Coolant level low | CT-1 level | Top up |
| A-9100 | Probe battery low | Renishaw probe | Replace batteries |
| A-9110 | Encoder fault A axis | Cable or scale | Check connector X21 |
| A-9120 | Drive overvoltage | DC link | Check braking resistor |
| A-9130 | Cabinet overtemperature | Fan filters blocked | Clean filters |
| A-9140 | Chip conveyor overload | Chip jam | Reverse conveyor, clear |

---

## 6. Operation

### 6.1 Daily start-up
1. Check coolant level and concentration with refractometer.
2. Check way lube level, hydraulic oil level, chiller level.
3. Open the air supply valve P-CNC05-01.
4. Turn the main disconnect E-CNC05-01 on. The control boots in about 90 s.
5. Release emergency stop, press reset.
6. Reference all axes in REF mode (Z first, then X, Y, A, C).
7. Run the warm-up program WARMUP.MPF for 15 minutes (spindle 1,000 to 12,000 rpm in steps).
8. Check spindle temperature and vibration on the diagnostics screen.

### 6.2 Tool loading
1. Preset tools in the preset station. Record length and radius.
2. In JOG mode load the tool with the magazine load key.
3. Enter the data in the tool table and confirm.
4. Never load a tool heavier than 6 kg or longer than 300 mm.

### 6.3 Workpiece setup
Clamp the fixture on the table with four M16 screws at 120 Nm. Probe the zero with the touch probe cycle CYCLE977. Check the collision envelope in the simulation.

### 6.4 Shut-down
1. Complete or abort the program. Return the spindle to the tool change position.
2. Clean chips from cabin, table and door tracks. Use the air gun only at low pressure.
3. Remove the tool from the spindle.
4. Press the NC OFF button, then turn the main disconnect off if shutdown exceeds 8 hours.

> CAUTION: Do not blow chips toward the way covers. Fine aluminum chips can enter the linear guides.

---

## 7. Lockout/Tagout

> WARNING: The Z axis can drop when the brake is released or the drive is de-energized without the counterbalance. Pin the spindle head before any work under the head.

### 7.1 Energy sources and isolation points

| No. | Energy | Isolation point | Device | Zero-energy check |
|---|---|---|---|---|
| 1 | 400 V main supply | E-CNC05-01 | Cabinet disconnect | Test for dead at terminals L1-L3 |
| 2 | 24 V DC control, UPS | E-CNC05-02 | Breaker Q10 | Voltmeter at X1 |
| 3 | Spindle drive DC link (stored charge) | E-CNC05-03 | Wait 5 min | Voltage < 50 V at DC link test points |
| 4 | Compressed air, 6 bar | P-CNC05-01 | Air supply ball valve with exhaust | Gauge PI-A reads 0 |
| 5 | Hydraulic pressure HU-5, 60 bar | H-CNC05-01 | HU-5 pump breaker Q5 and dump valve | Gauge PI-H reads 0 |
| 6 | Counterbalance accumulator | H-CNC05-02 | Bleed valve | Gauge reads 0 |
| 7 | Z axis suspended mass | M-CNC05-01 | Mechanical pin through head | Pin fully inserted |
| 8 | Coolant pump pressure, 20 bar | E-CNC05-04 | Breaker Q8 | No flow at nozzle |
| 9 | Tool in spindle, rotation | n/a | Spindle at standstill, drive off | Visual |
| 10 | Chip conveyor | E-CNC05-05 | Breaker Q9 | Test for dead |

### 7.2 Procedure
1. Notify the machine shop lead. Bring the machine to tool-change position with Z axis at the lower limit.
2. Switch to JOG, press NC OFF, then turn the keyswitch KS-1 to 0.
3. Open and lock E-CNC05-01. Apply tag.
4. Open breakers Q5, Q8, Q9, Q10 as listed. Lock and tag each.
5. Close the air valve P-CNC05-01 and exhaust. Lock.
6. Wait 5 minutes for the DC link (E-CNC05-03). Test for dead with a CAT III tester.
7. Insert the Z-head pin M-CNC05-01 if work is in the head area.
8. Open bleed valve H-CNC05-02 and verify the gauge at zero.
9. Attempt cycle start to confirm the machine does not run.
10. Each person adds a personal lock to the hasp at the cabinet.

### 7.3 Restoration
Remove the pin, close bleed valves, restore air, remove locks in reverse order. Close E-CNC05-01 last, then run Section 6.1.

---

## 8. Preventive Maintenance

| Interval | Task | ID |
|---|---|---|
| Each shift | Clean chips, wipe doors and window | PM-CNC05-S1 |
| Each shift | Check coolant level, concentration | PM-CNC05-S2 |
| Daily | Check way lube level | PM-CNC05-D1 |
| Daily | Clean tool holder tapers and spindle taper | PM-CNC05-D2 |
| Daily | Drain air filter water trap | PM-CNC05-D3 |
| Weekly | Clean magazine pockets, check tool clamps | PM-CNC05-W1 |
| Weekly | Check hydraulic oil level HU-5 | PM-CNC05-W2 |
| Weekly | Empty chip conveyor tank sludge | PM-CNC05-W3 |
| Monthly | Clean cabinet fan filters | PM-CNC05-M1 |
| Monthly | Check door interlock function | PM-CNC05-M2 |
| Monthly | Check draw bar force, 22 kN nominal | PM-CNC05-M3 |
| Quarterly | Replace spindle air seal check, coolant filter | PM-CNC05-Q1 |
| Quarterly | Ballbar test, record deviation | PM-CNC05-Q2 |
| Semi-annual | Change coolant, clean tank CT-1 | PM-CNC05-H1 |
| Annual | Change hydraulic oil (ISO VG 32), HU-5 filter | PM-CNC05-A1 |
| Annual | Check Z axis brake holding torque | PM-CNC05-A2 |
| Annual | Laser calibration of all linear axes | PM-CNC05-A3 |
| Annual | Check spindle runout, 3 micron limit at taper | PM-CNC05-A4 |
| 3-yearly | Spindle bearing replacement review | PM-CNC05-Y3 |

---

## 9. Troubleshooting

| Symptom | Likely cause | Check | Action |
|---|---|---|---|
| Poor surface finish | Tool wear or chatter | Tool life counter, spindle load | Replace tool, adjust speed |
| Dimensional drift | Thermal growth | Warm-up done, chiller temperature | Run warm-up, check chiller |
| A-9020 spindle overtemp | Chiller fault | Chiller level, filter | Refill, clean |
| A-9025 vibration high | Dirty taper or unbalanced holder | Taper cleanliness | Clean, balance holder |
| Tool does not release | Draw bar spring or air | Air pressure 6 bar | Check air, service draw bar |
| A-9030 hydraulic low | Oil level or pump | Level, leaks | Top up, check pump |
| A-9060 following error | Collision or lube lack | Way covers, lube pulses | Clear, lube |
| A-9055 magazine error | Chain jam, sensor | Chain tension | Home magazine |
| Probe fault | Battery, dirty lens | Probe LED | Replace batteries, clean |
| Coolant smells | Bacterial growth | pH, concentration | Dose biocide, change coolant |
| A-9130 cabinet hot | Filters blocked | Filter, fan | Clean, replace fan |
| Chip conveyor jam | Long stringy chips | Belt | Reverse, adjust chip breaker |
| Door will not lock | Switch misaligned | DI-1 alignment | Realign |
| A-9110 encoder fault | Cable damage | Connector X21 | Replace cable |
| No spindle coolant | Filter clogged | Pressure at TSC | Replace filter FLT-CNC05-02 |

---

## 10. Spare Parts

| Description | Part No. | Stock |
|---|---|---|
| Motor spindle, exchange unit | SPD-KH5X-18K | 0 (exchange) |
| Draw bar clamping set | DRB-HSK63-01 | 1 |
| Door safety switch | SAF-DI-PLD-2 | 2 |
| Touch probe stylus | PRB-REN-STY-50 | 4 |
| Coolant filter bag | FLT-CNC05-02 | 6 |
| Cabinet fan filter mat | FLT-CAB-300 | 6 |
| Way lube pump cartridge | LUB-KH-PUMP-5 | 1 |
| Servo drive module, axis | DRV-S120-30A | 1 |
| Axis motor encoder cable | CBL-ENC-X21-10 | 2 |
| Hydraulic filter HU-5 | FLT-HU5-10M | 3 |
| Air filter element | FLT-AIR-5U | 4 |
| Way lube oil, Vactra No.2, 20 L | OIL-VAC2-20 | 3 |
| Tool holder HSK-A63, ER32 | TLH-HSK63-ER32 | 8 |
| Pull stud / retention set | TLH-RET-HSK | 1 |

---

## 11. Personal Protective Equipment

- Safety glasses at all times on the shop floor.
- Cut-resistant gloves for handling chips, not while the machine is running.
- Safety footwear.
- Hearing protection when the spindle exceeds 12,000 rpm with door open for service.
- No loose clothing, jewelry or long hair unrestrained near rotating parts.

---

## 12. Revision History

| Rev | Date | Author | Change |
|---|---|---|---|
| A | 2022-11-10 | S. Haddad | First issue |
| B | 2025-06-02 | S. Haddad | Added Z-pin step, chiller alarm A-9021, ballbar quarterly |
