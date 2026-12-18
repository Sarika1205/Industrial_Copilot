# Compressed Air System Guide

**Doc DOC-PNE-003 Rev C**
Northbridge Components, Plant 2 - Utilities Group
Author: Utilities Supervisor | Distribution: Maintenance, Utilities, Production Engineering

## 1. System Overview
- Central compressor house, Building U1. Distribution ring main 100 mm (4 in) stainless, with 50 mm branches.
- Design header pressure: 7.5 bar(g) (109 psig). Plant minimum at the farthest machine: 6.3 bar(g).
- Total installed capacity 1,420 m3/h free air delivery (FAD). Typical demand 950 m3/h day shift, 400 m3/h night.

### 1.1 Equipment list
| Tag | Type | Rating | Duty |
|---|---|---|---|
| C-1 | Oil-injected screw, fixed speed | 90 kW, 14.4 m3/min at 7.5 bar | Base load |
| C-2 | Oil-injected screw, fixed speed | 90 kW | Base load |
| C-3 | Oil-injected screw, VSD | 75 kW | Trim |
| C-4 | Oil-free screw, fixed speed | 55 kW | Lab and paint shop (class 0) |
| D-1, D-2 | Refrigerated dryer | 1,000 m3/h each | Main plant |
| D-3 | Desiccant heatless dryer | 400 m3/h | Paint shop, inspection |
| R-1 | Wet receiver 10,000 L | 10.3 bar MAWP | After compressors |
| R-2 | Dry receiver 5,000 L | 10.3 bar MAWP | After dryers |
| R-3 | Remote receiver 2,000 L | 10.3 bar MAWP | Line 3 presses |

### 1.2 Note
- C-1 and C-2 delivery: 14.4 m3/min each at 7.5 bar. Check nameplate before sizing any change.

## 2. Operating Setpoints
### 2.1 Pressure bands
| Item | Setting |
|---|---|
| Compressor C-1 load | 7.0 bar(g) |
| Compressor C-1 unload | 7.8 bar(g) |
| Compressor C-2 load | 7.2 bar(g) |
| Compressor C-2 unload | 8.0 bar(g) |
| C-3 VSD target | 7.4 bar(g), band plus or minus 0.2 |
| Header high alarm | 8.4 bar(g) |
| Header low alarm | 6.5 bar(g) |
| Compressor package PRV (internal) | 10.0 bar(g) |
| Receiver PRV | 10.3 bar(g) |
| Regulator at Line 3 presses | 6.0 bar(g) |

- Minimum differential load to unload: 0.6 bar for fixed-speed sequence. Narrower bands cause short cycling.
- Each 1 bar of added header pressure adds about 7 % to compressor energy.

### 2.2 Temperatures
| Item | Normal | Alarm | Trip |
|---|---|---|---|
| Airend discharge, oil-injected | 85 to 95 C | 105 C | 110 C |
| Compressor oil injection temperature | 70 to 80 C | 90 C | 100 C |
| Aftercooler outlet air | 35 to 45 C | 50 C | - |
| Dryer inlet air | below 38 C | 45 C | 55 C |
| Motor winding | below 130 C | 145 C | 155 C |

- Dew point suppression: discharge temperature must stay at least 10 C above the pressure dew point of the air to avoid condensate in the oil.

## 3. Screw Compressors
### 3.1 Operation
- Air enters through the inlet valve, is compressed between meshing rotors with oil injected, then goes to the separator tank.
- Oil separator element removes oil from air. Carryover target below 3 mg/m3 (new element), below 5 mg/m3 at replacement.

### 3.2 Control modes
- Load/unload: inlet valve closes at upper pressure; blowdown valve opens to vent the separator to about 1.5 to 2 bar.
- Modulation: inlet valve throttles between 100 % and 40 %.
- VSD: motor speed follows demand, 30 % to 100 %.
- Auto restart: C-1 and C-2 stop after 10 minutes of unload (idle timer), restart at load pressure.

### 3.3 Minimum pressure valve (MPV)
- Holds separator tank at about 4.5 bar(g) during loaded run. Ensures oil circulation and prevents flow of oil-rich air through the separator element.
- Opens above 4.5 bar. Closing spring wear causes oil carryover and fall in discharge pressure at start.
- Check: separator tank pressure on start must rise above 4 bar within 10 seconds.

### 3.4 Maintenance schedule
| Interval (running hours) | Task |
|---|---|
| Daily | Read pressure, temperature, drain condensate, check oil level |
| 500 h | Inspect air filter, check oil level, check hoses |
| 2,000 h | Replace oil filter, air filter element, inspect cooler fins |
| 4,000 h | Replace oil separator element (or when dP over 1.0 bar) |
| 8,000 h | Replace oil (synthetic PAO), inspect couplings, check motor bearing greasing |
| 16,000 h | Overhaul MPV and inlet valve, check safety valve, test sensors |
| 40,000 h | Airend inspection or exchange |

### 3.5 Oil
- C-1 to C-3: synthetic PAO-based screw compressor fluid, ISO VG 46. Capacity 38 L per machine.
- C-4: oil-free, no injection. Lubricates only the gearbox (synthetic ISO VG 68).
- Oil analysis every 4,000 h: TAN, viscosity, water. Change if TAN over 2.0 mg KOH/g.

### 3.6 Separator element differential
- New element: 0.2 to 0.4 bar.
- Change at 1.0 bar differential, or when the oil level in the tank falls faster than 1 L per 200 h.

## 4. Dryers
### 4.1 Refrigerated dryers (D-1, D-2)
- Pressure dew point (PDP) target: +3 C. Alarm at +7 C. Trip at +10 C.
- Evaporator temperature set at 2 to 3 C. Never below 0 C (ice formation).
- Refrigerant R-513A, charge 1.8 kg each. Leak-check annually.
- Cooling air or condenser: clean coils every 3 months. Condenser pressure rise of 2 bar over baseline signals dirty coil.
- Drain: zero-loss electronic drain, test monthly.

### 4.2 Desiccant dryer (D-3)
- Heatless pressure-swing, 5 minute cycle (2.5 min per tower).
- Dew point target: -40 C PDP. Alarm at -30 C.
- Purge air consumption 15 % of rated flow. Purge flow check monthly.
- Desiccant (activated alumina) replacement: every 3 to 4 years, or earlier when dew point rises.
- Pre-filter: coalescing grade 1 (0.01 micron, 0.01 mg/m3). Post-filter: particulate 1 micron.

### 4.3 Dew point reference
| Target | Application |
|---|---|
| +3 C PDP | General plant air, tools, cylinders |
| -20 C PDP | Outdoor lines in winter, instrument air |
| -40 C PDP | Paint shop, inspection, laser, pneumatic instruments |
| -70 C PDP | Not used at Plant 2 |

- Outdoor piping must have a dew point at least 10 C below the lowest expected temperature. Winter low at Plant 2: -22 C.

### 4.4 Air quality class (ISO 8573-1:2010)
- General plant: Class 1.4.1 (Particles 1: 20,000 per m3 0.1-0.5 micron; Water 4: +3 C PDP; Oil 1: 0.01 mg/m3 total).
- Paint shop and inspection: Class 1.2.1.
- Lab and food-contact tooling: Class 1.2.0 (oil-free from C-4).
- Test per ISO 8573 every 24 months at R-2 outlet.

## 5. Receivers
### 5.1 Functions
- Store air for demand peaks, damp pressure pulsation, collect water.
- Sizing rule: 3 to 6 liters per 1 L/s of compressor FAD for load/unload control.

### 5.2 Safety
- Each receiver has a registration plate (MAWP, test pressure, serial, date).
- PRV on each receiver set at 10.3 bar(g), rated capacity larger than the maximum compressor flow.
- PRV test: lift by hand every 6 months, bench test every 36 months.
- Hydrostatic test pressure: 1.5 x MAWP = 15.5 bar.
- Internal inspection: every 5 years (external every 12 months). Wall thickness spot check by ultrasound.

### 5.3 Drain
- Wet receiver R-1: timed drain, 3 seconds every 15 minutes or zero-loss drain.
- Manual bottom valve is checked weekly. Never replace a drain with a ball valve cracked open.

> WARNING: Never weld on a receiver, modify its shell or add a tapping without the original manufacturer drawing and an inspector sign-off.

## 6. Pressure Relief Valves
### 6.1 Settings
| Location | Set | Opening tolerance |
|---|---|---|
| Compressor package | 10.0 bar(g) | plus or minus 3 % |
| Receiver R-1 to R-3 | 10.3 bar(g) | plus or minus 3 % |
| Dryer refrigerated | 11.0 bar(g) | plus or minus 3 % |
| Desiccant dryer tower | 10.3 bar(g) | plus or minus 3 % |

### 6.2 Rules
- Seal with lead wire after test.
- Reset pressure is 10 % below set (blowdown 10 %).
- Never plug, gag or paint a PRV.
- A PRV that weeps below 90 % of set is replaced, not adjusted.

## 7. Condensate Management
### 7.1 Drain types
- Timer drains: simple, waste air if timer is too long.
- Level-sensing (capacitive) drains: no air loss, require clean condensate.
- Zero-loss mechanical float drains: used on filters and dryer.

### 7.2 Drain points
- Receivers R-1, R-2, R-3 bottoms.
- Dryer drains D-1, D-2.
- Filter bowls FL-1 to FL-14.
- Low points on ring main, every 40 m (drip legs 150 mm diameter, 300 mm deep).
- Compressor aftercooler separators.

### 7.3 Treatment
- Condensate from lubricated compressors goes through an oil-water separator (OWS-1). Discharge limit 10 mg/L oil in wastewater.
- Test OWS outlet quarterly. Replace carbon cartridge annually.
- Condensate pH 4 to 6 is normal for PAO compressor oil; check for corrosion on drain lines.

## 8. Leak Management
### 8.1 Cost
- A 3 mm hole at 7 bar loses about 2.5 L/s (9 m3/h). Over a year of 6,000 h this is about 54,000 m3.
- Plant leak rate target: below 10 % of production. Action at 20 %.
- Site tariff and cost per m3 of free air: see utility cost sheet UT-12.

### 8.2 Hole size loss table (7 bar)
| Hole diameter | Leak L/s | Power loss kW |
|---|---|---|
| 1 mm | 1.2 | 0.3 |
| 3 mm | 10.6 | 2.8 |
| 5 mm | 29.7 | 7.8 |
| 10 mm | 119 | 31 |

### 8.3 Leak survey
- Frequency: every 6 months (spring and autumn). More often in the first year after any large expansion.
- Method: ultrasonic leak detector (38 to 42 kHz), sweep each machine at the end of a Saturday shift or during night shift low noise.
- Tag each leak: numbered red tag, location, estimated size (small, medium, large), date.
- Repair: large leaks within 3 days, medium 14 days, small 45 days.
- Log in the CMMS as a work order category AIR-LEAK.

### 8.4 Common leak points
- Quick-disconnects (50 %), hose crimps, FRL bowl seals, cylinder rod seals, unions, drain valves, thread seal tape failures.

### 8.5 Shutdown test
- Weekend pressure decay test: isolate compressors, record pressure fall on the header for 30 min. Calculate: leak flow = (receiver volume x pressure drop) / (time x 1 bar). With R-1+R-2 volume 15 m3, a drop of 0.5 bar in 10 minutes gives 15 x 0.5 / 10 = 0.75 m3/min of free air lost (45 m3/h). Record on form UT-14.

## 9. Distribution Piping
### 9.1 Layout
- Ring main with sloped drain legs, slope 1 in 100 toward the drain.
- Branches taken from the top of main to reduce condensate carryover.
- Maximum pressure drop from compressor to point of use: 0.5 bar (5 to 6 % of the working pressure).

### 9.2 Pipe sizing
- Velocity maximum 6 m/s in the ring, 10 m/s in branches.
- Minimum pipe on a machine drop: 1/2 in. Connect hoses of the same inside diameter.

### 9.3 Fittings
- Stainless press-fit and aluminium modular pipe are approved.
- No galvanised pipe for compressed air.
- No PVC or CPVC at any location. Shatter hazard.

### 9.4 Hoses
- Rated working pressure 20 bar minimum for 7.5 bar system (safety factor 2.5 at least).
- Whip check at hose couplings above 1/2 in.
- Replace hoses at 5 years or at visible cracking.

## 10. Pressure Spike and Pressure Fluctuation Causes
### 10.1 Reading the trend
- Pressure spike above 8.4 bar(g): high alarm. Check which compressor was loaded.
- Pressure falling below 6.5 bar(g): low alarm. Check capacity, leaks and dryer.

### 10.2 Diagnosis table
| Symptom | Likely cause | Check |
|---|---|---|
| Header pressure rises above 8.0 bar and compressor does not unload | Unloader (inlet) valve sticking open | Inlet valve stroke, solenoid, control line |
| Spike on load transition, then falls | Blowdown valve stuck closed | Vent noise on unload; separator tank pressure does not fall |
| Spikes of about 0.5 bar at start | Minimum pressure valve stuck closed | Separator pressure vs. header |
| Pressure reading jumping 1 to 2 bar in seconds | Pressure sensor fault, loose connector | Compare with analog gauge; check 4-20 mA loop |
| Erratic reading with flat actual pressure | Sensor drift or blocked sensor port | Calibrate transmitter, check snubber |
| Compressor hunts between load and unload every 30 s | Band too narrow, undersized receiver | Increase differential to 0.8 bar, add storage |
| Two compressors cycle together | Sequencer not coordinated | Review setpoints; install master controller |
| Pressure collapse after dryer | Dryer bypass or clogged filters | dP on filters (limit 0.35 bar) |
| High spike on only one tool circuit | Regulator creep | Replace regulator |

### 10.3 Sensor fault procedure
1. Compare the transmitter reading with a calibrated gauge at the same tapping.
2. Measure the loop current: 4 mA at 0 bar, 20 mA at 16 bar full scale; 7.5 bar reads 10.97 mA.
3. If the loop reads under 3.6 mA or over 21 mA, treat it as a wiring or sensor failure.
4. Replace the transmitter and calibrate: zero offset below 0.5 % FS.

### 10.4 Unloader valve test
1. Lock out per SOP-SAF-001 and vent to 0 bar.
2. Remove the unloader control line and check it clear.
3. Bench stroke the valve with 6 bar air: full open to closed in under 1 second.
4. Replace the seal kit if not smooth. Check the spring.

## 11. Filters and Regulators
### 11.1 Filtration
- Coalescing filter dP maximum 0.35 bar, replace element at 0.5 bar or 12 months.
- Particulate filter: replace at 0.5 bar dP or 12 months.
- Activated carbon: change at 6 months or 2,000 h.

### 11.2 FRL units
- Each machine has a filter, regulator and optional lubricator (lubricator not used on new tools).
- Set regulators at tool nameplate pressure. Overpressure shortens tool life.
- Do not lock out only with a regulator: use a lockable dump valve.

## 12. Safety
### 12.1 Pressurized air
- Never point air at a person. Air at 0.7 bar can penetrate skin and cause an embolism.
- Blow-off guns must be OSHA 1910.242(b): dead-end pressure below 30 psi (2.07 bar) with effective chip guarding.
- Hearing protection near vents above 85 dB(A).

### 12.2 Hoses
- Never kink a hose to stop flow.
- Use whip checks on all couplings over 1/2 in.

### 12.3 Isolation
- Lock out and vent the machine drop (DOC SOP-SAF-001, 7.3). Confirm 0 bar at the machine gauge.

## 13. Monitoring and Log Sheets
### 13.1 Daily log (Utilities rounds, 06:00 and 18:00)
- Header pressure, each compressor load hours, discharge temperature, oil level, dryer dew point, drain operation.
- Out-of-limit values recorded with action taken.

### 13.2 KPIs
| KPI | Target |
|---|---|
| Specific power | below 6.5 kW per m3/min |
| Leak rate | below 10 % |
| Pressure dew point D-1/D-2 | +3 C plus 4 C |
| Unload hours | below 15 % of run hours |
| Header pressure range | 7.2 to 7.8 bar |

## 14. Troubleshooting Guide
| Problem | Cause | Action |
|---|---|---|
| Compressor will not start | Emergency stop, overload trip, phase failure | Check interlocks, reset trip, check supply |
| High discharge temperature | Low oil, dirty cooler, high ambient, thermostatic valve | Check oil, clean cooler, check thermostatic valve |
| Oil in air line | Separator element worn, MPV, scavenge line blocked | Replace separator, check scavenge orifice |
| Low delivery | Inlet filter blocked, inlet valve not fully open, leaks | Replace filter, check valve |
| High oil consumption | Separator dP, overfilled tank, running unloaded long | Check dP, level, reduce idle |
| Water in air line | Dryer fault, drain stuck, bypass open | Check dryer, drain, filter |
| Noisy blowdown | Silencer blocked | Clean silencer |

## 15. Training and Records
- Utilities technicians: compressor and dryer operation course, 8 hours, once.
- Pressure vessel awareness: all maintenance, every 3 years.
- Records: receiver inspection, PRV test certificates, air quality tests kept for 10 years.

## 16. Related Documents
- SOP-SAF-001 Energy Control Program
- DOC-HYD-002 Hydraulic Systems Safety
- UT-12 Utility Cost Sheet
- UT-14 Leak Test Form
- ISO 8573-1:2010, ISO 1217, CAGI

## Revision History
| Rev | Date | Change | By |
|---|---|---|---|
| A | 2018-03-05 | Initial | D. Whitcombe |
| B | 2021-10-18 | Added C-3 VSD; dew point targets revised | D. Whitcombe |
| C | 2025-06-02 | Section 10 pressure spike diagnosis; leak survey frequency 6 months | A. Nwosu |
