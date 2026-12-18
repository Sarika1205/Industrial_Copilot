# Hydraulic Systems Safety and Maintenance Practice

**Doc DOC-HYD-002 Rev D**
Northbridge Components, Plant 2 - Maintenance Engineering
Owner: Fluid Power Lead (Maintenance) | Applies to: presses P1-P6, injection machines IM-01 to IM-14, power units HPU-1 to HPU-22, test stand TS-3

## 1. Scope
Safe work on hydraulic power units, circuits and components operating up to 350 bar. Read with SOP-SAF-001 (energy control).

## 2. Hazards at a Glance
| Hazard | Source | Control |
|---|---|---|
| Fluid injection | Pinhole leak at 70 bar or higher | No hand search, cardboard only, medical response |
| Stored energy | Accumulators, trapped load | Bleed-down, mechanical blocks |
| Hose whip | Hose burst or fitting failure | Whip checks, guards, no work near pressurized hose |
| Burns | Oil above 60 C, hot manifolds | Cool-down, gloves |
| Fire | Mist on hot surface above 300 C | Fire-resistant fluid zones, no hot work near HPU |
| Slip | Spills | Drip trays, spill kits |

## 3. Pressure Levels at Plant 2
### 3.1 Typical working pressures
- Injection machines IM-01 to IM-14: 140 bar working, 175 bar relief.
- Presses P1-P4: 250 bar working, 280 bar relief.
- Presses P5-P6 (high-tonnage): 315 bar working, 350 bar relief.
- Clamp and ejector circuits: 100 to 160 bar.
- Lube and filtration loops: 5 to 10 bar.
- Test stand TS-3: up to 420 bar, with shielded cell. Doors interlocked.

### 3.2 Relief valve settings
- Main relief: set at 10 % above working pressure, never above component rating.
- Only the Fluid Power Lead may change a relief setting. Tag the setting on the valve with a tamper seal (red paint).
- Record every change in the machine log with before and after pressure.

## 4. Injection Injury
### 4.1 The hazard
- Fluid at 70 bar (1000 psi) or higher can penetrate skin from a pinhole leak. The wound can look small and painless at first.
- Oil under the skin causes tissue death and can lead to amputation if not treated within hours.

### 4.2 Prevention
- Never feel for leaks with hands or fingers.
- Use a piece of cardboard or a paddle to find leaks on a pressurized system.
- Wear a face shield and long sleeves at the machine when leak checking.
- Stop the pump before tightening a fitting. Do not tighten under pressure.
- Do not bend or straighten a pressurized line.

### 4.3 If injected
> WARNING: Treat every injection as an emergency. Do NOT wait for symptoms.
1. Stop the pump and call the plant emergency line, 5555.
2. Send the person to the hospital. Do not wait for the plant nurse to decide.
3. Take the data sheet for the fluid (SDS) with the injured person.
4. Do not cut the wound, do not squeeze, do not apply heat or ice.
5. Report to EHS within 1 hour. Log as a recordable event.

## 5. Isolation and Bleed-Down
### 5.1 Procedure (per HPU)
1. Stop the machine at cycle end with rams in the down or retracted position.
2. Lower vertical loads to the stop. Insert safety blocks or pins rated for the load.
3. Stop the pump motor and lock out per SOP-SAF-001.
4. Open the accumulator dump valve (or manual bleed) and wait for the gauge to read 0 bar.
5. Open the circuit bleed screw or the test points (minimess) on each circuit. Observe 0 bar.
6. Close the pump suction valve if work involves the pump.
7. Install blanking plugs on open ports. Cap hoses.

### 5.2 Times
- Allow at least 5 minutes after pump stop for pressure to decay through the manifold before opening a bleed point.
- On circuits with check-valve-locked cylinders, the bleed does NOT release the cylinder load. Use pilot override or block.

### 5.3 Trapped pressure
- Counterbalance valves, pilot-operated checks and load-holding valves trap pressure. Relieve through the manual override screw.
- Thermal expansion can raise trapped pressure: a closed 10 L section of oil can rise about 7 to 9 bar per degree C of heating. Keep a relief on closed legs.

## 6. Accumulators
### 6.1 Types in service
- Bladder (A-series), 4 L to 50 L, rated 210 or 350 bar.
- Piston (large press circuits), 50 L and 100 L.
- Diaphragm (small pilot circuits), 0.075 L to 1 L.

### 6.2 Precharge
- Use dry nitrogen only. Never air or oxygen. Fire and explosion risk.
- Precharge pressure P0 is set with the system fully depressurized, at operating temperature 20 C ambient correction.
- Bladder type: P0 = 0.9 x minimum working pressure (P1). Maximum P0 = 0.9 x P1.
- Check precharge every 3 months for the first year, every 6 months afterward.
- Large temperature shifts: P0 changes about 0.4 % per degree C.

### 6.3 Precharge checking procedure
1. Bleed hydraulic side to 0 bar. Confirm the oil gauge falls to zero and stays there.
2. Remove the protective cap and gas valve guard.
3. Attach the gas charging kit (gauge range to suit; typically 0 to 250 bar) with the T-handle closed.
4. Open the gas valve slowly and read the pressure.
5. Adjust: add nitrogen from a bottle with regulator, or bleed through the kit.
6. Close the valve, remove the kit, refit cap.
7. Record the reading with date and technician on the accumulator tag.

### 6.4 Signs of precharge loss
- Pump cycles more often.
- Pressure drops faster during a transient.
- Pressure hammer, noise at valve shift.
- Oil gauge reads zero at precharge after a bleed down but the pump stays at idle low.

### 6.5 Never
- Do not weld or machine on an accumulator shell.
- Do not charge with the hydraulic side connected and pressurized.
- Do not remove the gas valve while precharged.
- Do not stand in line with the gas valve while charging.

### 6.6 Inspection and records
- Each shell carries a registry plate (maximum allowable pressure, serial, date).
- Pressure vessel inspection: external visual every 12 months, internal or ultrasonic wall thickness at 5-year intervals per the insurer schedule.
- Remove from service if corroded, dented or cracked.

## 7. Pressure Gauges and Instruments
### 7.1 Selection
- Working pressure should sit between 25 % and 75 % of gauge range.
- Gauge range of 1.5 to 2 x normal working pressure. Example: 160 bar for a 100 bar circuit.
- Glycerine-filled, stainless steel, safety pattern (solid front, blow-out back), class 1.0 accuracy or better.

### 7.2 Gauge protection
- Fit snubbers (restrictors) on pulsating lines.
- Fit gauge isolation valves (needle) at every test point.
- Gauge isolators must be opened slowly.

### 7.3 Calibration
- Process gauges: every 12 months, reference gauge class 0.25.
- Transmitters: every 24 months, 5-point check at 0, 25, 50, 75, 100 %.
- Tolerance: plus or minus 1.0 % of span for gauges, 0.5 % for transmitters.
- Calibration sticker on each gauge with next due date. Out-of-date gauges are removed.

### 7.4 Dial faces
- Red mark on glass at maximum working pressure.
- Green zone for working range.
- Do not paint the glass or remove the vent plug.

## 8. Hoses and Fittings
### 8.1 Identification
- Every hose has a tag with: hose number, date of manufacture or install, working pressure, assembly part number.
- Plant 2 standard: SAE 100R2AT for 210-280 bar, SAE 100R12 for pulsating high-pressure, 100R17 for compact lines.

### 8.2 Inspection intervals
| Level | Interval | Who | Content |
|---|---|---|---|
| Walk-around | Every shift | Operator | Visible leaks, rubbing, kinks |
| Visual | Monthly | Technician | Cover cracking, bulges, fitting seepage, bend radius |
| Detailed | Quarterly | Fluid power tech | Whip restraints, clamps, marking, proof of tag |
| Pressure test | Annual on critical hoses | Fluid power tech | 1.5 x working pressure for 1 min, no leaks |

### 8.3 Replacement criteria
- Replace at once: leakage at fitting or wall, exposed wire, blistering, kinking, crushing, hardening or cracks, cover abrasion to reinforcement, fitting slippage, twist.
- Preventive: replace after 6 years from date of manufacture (including up to 2 years shelf storage). Hoses on press P5-P6 and clamp lines: 4 years.
- Always replace both ends: fittings on a used hose are not reused on a new hose.

### 8.4 Installation
- Minimum bend radius per hose manufacturer, typically 6 x inside diameter for 100R2.
- Avoid twist: lay-line on the hose cover shows straight run.
- Length allowance: hose changes length by +2 % to -4 % under pressure.
- Use routing clips. Hoses do not touch each other or hot surfaces above 100 C.
- Whip checks on all hoses over 1/2 in (12.7 mm) on moving machine parts.

### 8.5 Torques for JIC 37 degree fittings (steel, dry thread, lightly oiled)
| Size | Thread | Torque N-m |
|---|---|---|
| -4 | 7/16-20 | 15 |
| -6 | 9/16-18 | 28 |
| -8 | 3/4-16 | 50 |
| -10 | 7/8-14 | 75 |
| -12 | 1-1/16-12 | 105 |
| -16 | 1-5/16-12 | 150 |

## 9. Fluid
### 9.1 Standard fluid
- ISO VG 46 HLP (anti-wear) mineral oil in all presses and injection machines.
- ISO VG 32 HVLP in outdoor power pack HPU-19 to HPU-22.
- Fire-resistant (HFC water glycol) in die-cast area only. Do not mix with mineral oil.

### 9.2 Viscosity window
- Pumps operate best at 25 to 50 cSt.
- Cold start limit: below 10 C, run the pump unloaded 10 minutes before loading.
- Above 60 C reservoir, viscosity falls under 16 cSt on VG 46 and pump wear increases.

### 9.3 Cleanliness targets (ISO 4406:1999)
| Component type | Target code |
|---|---|
| Servo valves | 16/14/11 |
| Proportional valves, high-pressure piston pumps | 17/15/12 |
| Variable vane and piston pumps, general | 18/16/13 |
| Gear pumps, directional valves | 19/17/14 |
| Low pressure, mobile | 20/18/15 |

- Code is three numbers: particles per mL at 4 micron, 6 micron and 14 micron.
- Each step up in the code number doubles the particle count.
- New oil from drums often arrives at 21/19/16. Filter before filling.

### 9.4 Sampling
- Every 3 months for presses P1-P6 and injection machines. Every 6 months for other HPUs.
- Sample from a minimess test port on a live return line, flushed 1 min, in a clean bottle.
- Tests: ISO 4406 code, water (ppm Karl Fischer), viscosity at 40 C, TAN, elemental metals.
- Limits: water max 500 ppm for mineral oil (alarm at 300 ppm), viscosity change more than plus or minus 10 % from new, TAN rise more than 0.5 mg KOH/g above new.

### 9.5 Filtration
- Pressure filter: 10 micron absolute (beta 200). Replace at differential 5 bar or yearly.
- Return filter: 10 micron. Replace at bypass indicator (2.5 bar) or every 6 months.
- Breather: 3 micron plus desiccant. Replace when silica turns pink.
- Off-line kidney loop (HPU-1 to HPU-8): 3 micron, 2 to 5 percent of tank volume per minute.

### 9.6 Filling
- Fill through a 10 micron transfer filter cart. Never directly from the drum.
- Funnels and containers are marked by fluid type.

## 10. Temperature Limits
### 10.1 Reservoir
| Condition | Temperature |
|---|---|
| Normal operating | 40 to 50 C |
| Warning alarm | 55 C |
| Maximum, shutdown | 60 C |
| Absolute fluid limit | 80 C |

- Every 10 C above 60 C halves the life of the oil (oxidation).
- Seals (NBR) are rated to 100 C but life drops quickly above 70 C.

### 10.2 Pump and motor
- Pump case drain temperature maximum 80 C. A case drain more than 20 C above the reservoir signals pump wear.
- Motor winding: Class F, max 155 C. See thermography DOC-THM-007.

### 10.3 Surfaces
- Pipes and manifolds may reach 70 C in normal duty. Mark any surface over 50 C with a burn warning.

## 11. Troubleshooting Overheating
### 11.1 Quick table
| Symptom | Probable cause | Check | Action |
|---|---|---|---|
| Tank above 60 C, running at idle | Relief valve leaking or unloading valve stuck | Temperature at relief outlet more than 15 C over tank | Replace relief cartridge |
| Tank temperature rising slowly over weeks | Cooler fouled | Air inlet to outlet dT, water dT | Clean cooler fins or tubes |
| Tank hot, case drain hot | Pump worn | Flow in case drain over 5 % of pump flow | Replace or rebuild pump |
| Tank hot, high pressure at all times | Pressure compensator set too high | Pump pressure vs. setpoint | Reset compensator |
| Overheating after oil change | Wrong viscosity | Check oil label | Correct grade |
| Intermittent overheating | Low oil level | Sight glass | Top up and find leak |
| Heating with air noise | Aeration, suction leak | Foaming, milky oil | Tighten suction fitting, fix return line below oil level |
| Heating with stable pressure | Heat exchanger water valve closed | Water solenoid | Open or replace |

### 11.2 Heat load estimate
- Heat generated (kW) is roughly input power x (1 - system efficiency). A 75 kW unit at 70 % efficiency dumps about 22 kW as heat.
- Cooler sized for at least 1.2 x the continuous heat load at 35 C ambient.

### 11.3 Steps
1. Read oil temperature at the tank sensor and a handheld IR gun on the tank wall.
2. Compare with cooler inlet and outlet. A dT across a healthy oil cooler is 5 to 10 C.
3. Check cooling water or fan operation. Water inlet at or below 30 C.
4. Check filters (dP, bypass), relief valves and unloading valves by touch with IR gun, no hand contact.
5. Measure pump case drain flow in a measuring cup for 30 s, compare against pump data.
6. Test pump volumetric efficiency: should exceed 90 % of rated. Replace under 85 %.

### 11.4 Oil cooling water
- Plate cooler: water side flow at least 20 L/min per 10 kW of heat.
- Clean in place with descaler every 24 months.

## 12. Leaks and Housekeeping
- Zero tolerance for active drips on the floor. A leak on a work order priority 2 (fix in 72 h).
- Spill kit within 10 m of every HPU.
- Drip trays checked each shift.
- Dispose of used oil in drum labelled HYD-USED. Collect within 14 days.

## 13. Component Replacement Practice
### 13.1 Before opening a line
1. Lock out and bleed (section 5).
2. Wipe area clean. Contamination ingress is a major failure source.
3. Cap and plug all open ports with new caps.

### 13.2 After installing
1. Fill the new component with clean oil before connecting.
2. Bleed air with the system at low pressure, 10 to 20 bar, cycling slowly.
3. Raise to working pressure in steps of 25 %, checking for leaks with cardboard from the side.
4. Retorque fittings after 4 hours.

### 13.3 Seal kits
- Part numbers: NBR O-ring kit 4-2008 for -8 JIC, FKM kit 4-2208 for high temperature areas.
- Seals kept in sealed packs. Do not store above 25 C or in sunlight.

## 14. Roles
| Role | Duty |
|---|---|
| Operator | Shift walk-around, report leaks, never adjust relief |
| Technician | Monthly hose inspection, accumulator precharge check |
| Fluid Power Lead | Relief settings, oil analysis review, approves hose life exceptions |
| EHS | Injection injury follow-up, training |

## 15. Training
- Hydraulic safety awareness (injection injury, bleed-down): all maintenance, annual, 1 hour.
- Accumulator handling: technicians, certified once, refresher every 3 years.

## 16. Related Documents
- SOP-SAF-001 Energy Control Program
- DOC-PNE-003 Compressed Air System Guide
- DOC-VIB-005 Vibration Analysis Handbook
- DOC-THM-007 Thermography Inspection Procedure
- ISO 4406:1999, ISO 18413, SAE J517, SAE J1273

## Revision History
| Rev | Date | Change | By |
|---|---|---|---|
| A | 2017-06-14 | Initial | K. Brandt |
| B | 2019-11-25 | Added ISO 4406 target table | K. Brandt |
| C | 2022-08-09 | Hose life 4 years for P5-P6; accumulator precharge schedule | L. Ferreira |
| D | 2025-01-20 | Case drain limits; section 11 troubleshooting table expanded | L. Ferreira |
