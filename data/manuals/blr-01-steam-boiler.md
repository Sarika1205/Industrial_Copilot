NORTHBRIDGE COMPONENTS - PLANT 2
BOILER HOUSE STANDARD OPERATING MANUAL

# BLR-01 Fire-Tube Steam Boiler

Doc ref: NBC-P2-BH-001 / Rev 3 / 2025-01-20
Asset ID: BLR-01
Location: Boiler House, Plant 2, east end
Pressure equipment category: PED Cat. III, registered with the insurer, inspection cert. no. BI-2021-7782

---

## 1. General

### 1.1 Scope
This manual covers boiler BLR-01, its burner, feedwater system, blowdown, safety valves, controls and the steam header to isolation valve S-BLR01-01. Steam distribution beyond the header is covered by NBC-P2-BH-004.

### 1.2 Description
BLR-01 is a three-pass wet-back fire-tube boiler producing saturated steam. Natural gas is burned in a forced-draught modulating burner (BRN-01). Steam supplies the wash line, heat treatment ovens and building heat exchangers.

### 1.3 Authorized personnel
Only operators holding the Plant 2 boiler operator card (grade B or higher) may start, stop or adjust BLR-01. A second person must be present for LOTO.

---

## 2. Design Data

### 2.1 Boiler data

| Item | Value |
|---|---|
| Manufacturer | Vulcan-Thermae Ltd |
| Model | VT-3P-2000 |
| Serial no. | VT-18-60219 |
| Steam output | 2,000 kg/h (2 t/h) at 10 bar |
| Design pressure | 12 bar(g) |
| Operating pressure | 8.5-10 bar(g) |
| Design temperature | 192 C |
| Test pressure | 18 bar(g) |
| Fuel | Natural gas, 34 mbar supply, 0.37 m3/min at full fire |
| Burner | Weishaupt-type modulating, 1,400 kW, 10:1 turndown claimed 6:1 usable |
| Water volume (to normal level) | 3,200 L |
| Steam space | 1,100 L |
| Safety valves SV-1, SV-2 | Set at 11.0 and 11.5 bar(g), DN 40 |
| Heating surface | 58 m2 |
| Efficiency (with economizer) | 91 % at 80 % load |
| Mass, empty / operating | 5,800 kg / 9,200 kg |
| Stack | 350 mm diameter, 14 m |

### 2.2 Feedwater system

| Item | Value |
|---|---|
| Feedwater tank FWT-1 | 1,500 L, 90 C target |
| Feed pumps FP-1, FP-2 | Multistage, 3 kW each, duty and standby |
| Water softener | Duplex, 2 m3/h, salt regenerated |
| Chemical dosing | Oxygen scavenger, boiler treatment, amine |

---

## 3. Operating Limits and Water Quality

### 3.1 Limits

| Parameter | Normal | Alarm | Trip |
|---|---|---|---|
| Steam pressure | 8.5-10.0 bar | 10.5 bar | 11.0 bar (pressure limiter) |
| Water level | Normal band +/- 25 mm | LWL1 -50 mm | LWL2 -80 mm (burner lockout) |
| Stack temperature | 180-230 C | 260 C | 300 C |
| Flue gas O2 | 3-4.5 % | 6 % | -- |
| Flue gas CO | < 50 ppm | 200 ppm | 400 ppm |
| Feedwater temperature | 85-95 C | 75 C | -- |
| Gas pressure at burner | 25-34 mbar | 18 mbar | 15 mbar (low gas) |
| Burner flame signal | > 70 % | 40 % | Flame failure |

### 3.2 Boiler water chemistry

| Parameter | Limit |
|---|---|
| pH at 25 C | 10.5-12.0 |
| Total dissolved solids (TDS) | 2,000-3,500 ppm |
| P-alkalinity | 200-400 ppm CaCO3 |
| Sulfite residual | 30-70 ppm |
| Feedwater hardness | < 2 ppm CaCO3 |
| Feedwater oxygen | < 0.05 ppm |
| Silica | < 150 ppm |

---

## 4. Controls, Alarms and Interlocks

### 4.1 Control panel
Panel CP-BLR01 holds the burner management system (BMS), water level controller LC-1 with two independent probes, and the HMI. Keyswitch KS-B has positions OFF / MANUAL / AUTO.

### 4.2 Safety devices
- Two independent low-water cut-outs (LWCO-1 and LWCO-2), tested daily.
- High-pressure limiter PSH-1 (11.0 bar, manual reset).
- Safety valves SV-1, SV-2.
- Flame scanner UV-1.
- Gas double-block valves with proving (VPS).
- High stack temperature switch TSH-1.

### 4.3 Alarm table

| Code | Description | Action |
|---|---|---|
| A-101 | Low water level 1 | Check feed pump, FWT-1 level |
| A-102 | Low water level 2, burner lockout | Do not restart until level restored and cause found |
| A-103 | High water level | Close feed, blowdown to normal |
| A-110 | Steam pressure high | Check consumers and burner modulation |
| A-111 | Pressure limiter tripped | Cool to below 9 bar, manual reset |
| A-120 | Flame failure | Wait purge, reset, check scanner and gas |
| A-121 | Flame scanner dirty or weak | Clean UV-1 lens |
| A-130 | Low gas pressure | Check regulator and supply valve |
| A-131 | Gas valve proving failed | Check double-block valves for leakage |
| A-140 | Stack temperature high | Check tube fouling, reduce load |
| A-141 | Flue O2 low (< 2 %) | Check air damper, risk of CO |
| A-150 | Feed pump FP-1 fault | Auto-change to FP-2 |
| A-151 | Feedwater tank temperature low | Check steam injection to FWT-1 |
| A-160 | TDS high | Increase blowdown rate |
| A-170 | Combustion air fan fault | Check fan motor overload |
| A-180 | Softener exhausted | Start regeneration |
| A-190 | Emergency stop active | Reset after cause cleared |

> WARNING: A-102 means the water may be below the crown of the furnace. Never feed cold water into a hot boiler with low level. Shut the burner, let the boiler cool, and call the boiler inspector.

---

## 5. Start-up and Shut-down

### 5.1 Cold start
1. Check the log book and confirm last inspection is in date.
2. Open the gas isolation V-BLR01-02. Check gas pressure 34 mbar.
3. Check water level in the gauge glass at normal. Open both gauge glass cocks, blow through and verify.
4. Test LWCO-1 and LWCO-2 per Section 7.
5. Open the vent on the steam drum until steam appears. Close.
6. Keep main steam stop valve S-BLR01-01 closed.
7. Set KS-B to AUTO. The burner purges for 30 s, then ignites on low fire.
8. Raise pressure at maximum 1 bar per 10 min below 3 bar. Full pressure normally in 45 min.
9. At 8 bar, open S-BLR01-01 slowly to warm the header; drain condensate at trap bypass.
10. Record all readings.

### 5.2 Normal shut-down
1. Reduce load; set KS-B to OFF.
2. Allow the post-purge cycle to complete.
3. Close S-BLR01-01 when pressure is below header pressure.
4. For planned layup, fill to the top of the gauge glass (wet layup) and dose sulfite.

### 5.3 Emergency shut-down
Press the emergency stop PB-ES-B at the boiler house door or in the panel. Close gas isolation V-BLR01-02 at the outside wall. Do not open the steam stop valve S-BLR01-01 while the boiler is hot.

---

## 6. Lockout/Tagout for Internal Entry and Burner Work

> WARNING: Confined space entry requires a separate confined space permit. Water side entry is a permit-required confined space. Do not enter until the boiler is cool, drained, vented and blanked off.

### 6.1 Isolation points

| Energy source | Isolation point | Device | Verification |
|---|---|---|---|
| 400 V burner and fan supply | E-BLR01-01 | Main disconnect at CP-BLR01 | Test dead at fan terminals |
| 230 V control supply | E-BLR01-02 | Breaker Q1 | Meter |
| Feed pumps FP-1 and FP-2 | E-BLR01-03 | Breaker Q3 and Q4 | Test dead |
| Natural gas supply | V-BLR01-02 | Gas isolation ball valve, plus double-block and bleed | Bleed valve V-BLR01-03 open, no gas smell, pressure 0 |
| Steam header (live) | S-BLR01-01 | Main steam stop valve | Pressure gauge PG-2 0 bar, double block with spade at flange F-12 |
| Feedwater to boiler | W-BLR01-01 | Feed check and isolation valve | Lock closed |
| Blowdown (bottom) | W-BLR01-02 | Two valves in series, key interlocked | Locked closed with spade |
| Boiler pressure | -- | Drain and vent | Gauge 0 bar, vent open |
| Hot water or steam, 192 C | -- | Cool to < 40 C | Thermometer TI-1 |
| Chemical dosing pump | E-BLR01-04 | Breaker Q6 | Test dead |

### 6.2 Procedure
1. Notify shift supervisor and the steam users (wash line, heat treat).
2. Shut down per 5.2. Cool for at least 12 h or use controlled cooling.
3. Open and lock the disconnect E-BLR01-01. Lock Q1, Q3, Q4, Q6 and tag each.
4. Close gas isolation V-BLR01-02. Lock. Open the bleed V-BLR01-03 between the double-block valves, verify zero pressure, and lock open.
5. Close steam stop valve S-BLR01-01. Install blind spade at F-12. Lock valve.
6. Close feed valve W-BLR01-01. Lock.
7. Close and lock both blowdown valves W-BLR01-02.
8. Vent the boiler at the steam vent, then drain only when the water is below 40 C.
9. Open manway M-1 and M-2 only with a permit. Ventilate for 1 h.
10. Verify with a gas monitor before entry (O2 19.5-23.5 %).
11. Zero energy check: attempt start from panel, KS-B in OFF.
12. Keep a standby person at the manway.

### 6.3 Restoration
Check no tools or lamps are inside the shell, close manways with new gaskets, fill, then remove spades and locks in reverse order. A new insurer test may be needed after repair of pressure parts.

---

## 7. Preventive Maintenance

### 7.1 Schedule

| Interval | Task | ID |
|---|---|---|
| Each shift | Blow down gauge glass, check water level | PM-BLR01-S1 |
| Each shift | Record pressure, stack temp, O2, feed temp | PM-BLR01-S2 |
| Daily | Test LWCO-1 and LWCO-2 by lowering the level (supervised) | PM-BLR01-D1 |
| Daily | Bottom blowdown, 5 s | PM-BLR01-D2 |
| Daily | Test boiler water TDS, pH, sulfite | PM-BLR01-D3 |
| Daily | Check softener hardness | PM-BLR01-D4 |
| Weekly | Manual lift test of safety valves SV-1, SV-2 at 75 % pressure | PM-BLR01-W1 |
| Weekly | Check burner flame, clean UV-1 lens | PM-BLR01-W2 |
| Weekly | Check chemical tank levels | PM-BLR01-W3 |
| Monthly | Flue gas analysis, adjust air/fuel ratio | PM-BLR01-M1 |
| Monthly | Check steam traps on header | PM-BLR01-M2 |
| Monthly | Grease fan motor, burner linkage | PM-BLR01-M3 |
| Quarterly | Test gas valve proving system | PM-BLR01-Q1 |
| Quarterly | Clean burner nozzle and ignition electrodes | PM-BLR01-Q2 |
| Annual | Open and inspect water side and fire side | PM-BLR01-A1 |
| Annual | Third-party statutory inspection, safety valve pop test | PM-BLR01-A2 |
| Annual | Replace gaskets, check refractory at rear door | PM-BLR01-A3 |
| Annual | Tube cleaning with brush | PM-BLR01-A4 |
| 5-yearly | Hydrostatic test, 18 bar | PM-BLR01-Y5 |

### 7.2 Blowdown guide
Surface (continuous) blowdown is set to keep TDS between 2,500 and 3,000 ppm. A TDS of 3,500 ppm requires immediate extra blowdown. Bottom blowdown is performed by opening the quick-opening valve first, then the slow valve, and closing in reverse.

---

## 8. Troubleshooting

| Symptom | Likely cause | Check | Action |
|---|---|---|---|
| Burner will not start | Low water, low gas, limiter tripped | Alarm screen | Clear fault per Section 4 |
| Flame failure A-120 | Dirty scanner or wrong air | UV-1 signal | Clean, reset |
| Pressure will not rise | Steam leak, blowdown valve passing | Walk lines, check W-BLR01-02 | Repair |
| Pressure fluctuates | Poor level control, carryover | Water level, TDS | Reduce TDS, check level probes |
| Wet steam | High TDS, priming | TDS reading | Increase blowdown, check load swings |
| Water hammer | Condensate in lines | Traps | Fix traps, open drains slowly |
| High stack temp A-140 | Soot, scale | Tube surface | Clean tubes |
| High CO | Air-fuel ratio rich | Flue gas O2 | Re-tune air damper |
| Safety valve lifts early | Valve seat | Pressure at lift | Replace or reset |
| Feed pump cavitates | Feedwater too hot | FWT-1 temperature | Lower to 90 C max |
| Gas valve proving fails | Valve seat leakage | Test point pressure drop | Replace valve |
| Softener hardness breakthrough | Resin exhausted | Test kit | Regenerate, check salt |
| Level glass dirty | Scale | Glass | Clean and replace gaskets |
| Fan noisy | Bearing wear | Vibration | Replace bearing |
| Corrosion at feed tank | Low pH or oxygen | Scavenger | Increase dosing |

---

## 9. Spare Parts

| Part | Part No. | Stock |
|---|---|---|
| UV flame scanner | BMS-UV-77 | 2 |
| Ignition electrode set | BRN-IGN-02 | 2 |
| Ignition transformer | BRN-TRF-14 | 1 |
| Gas solenoid valve | GAS-DB-DN40 | 1 |
| Gauge glass set, gaskets | GG-BLR01-KIT | 4 |
| LWCO probe | LC-PRB-S316 | 2 |
| Feed pump mechanical seal | FP-SEAL-3K | 2 |
| Safety valve DN 40, set 11 bar | SV-DN40-11 | 1 |
| Manway gasket | GSK-MW-300 | 4 |
| Pressure transmitter 0-16 bar | SNS-PT-16B | 2 |
| Steam trap, float | TRP-FT-DN20 | 3 |
| Softener salt, 25 kg | SLT-25 | 20 |
| Dosing chemical, scavenger, 25 L | CHM-SC-25 | 3 |

---

## 10. PPE

- Heat-resistant gloves and long sleeves near steam piping.
- Face shield for blowdown and sampling.
- Safety glasses, hearing protection in boiler house (> 85 dB(A)).
- Gas monitor (CO, O2, LEL) personal four-gas, bump tested daily.
- Respirator for water side cleaning chemicals.

---

## 11. Document Control

| Rev | Date | By | Change |
|---|---|---|---|
| 1 | 2021-04-12 | J. Lindqvist | Commissioning issue |
| 2 | 2023-05-30 | J. Lindqvist | Added gas bleed step and spade F-12 |
| 3 | 2025-01-20 | P. Moreau | Added A-141, water chemistry limits, weekly valve lift test |
