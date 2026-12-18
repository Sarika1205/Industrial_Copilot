# Electrical Isolation and Verification of Absence of Voltage

**Doc DOC-ELE-004 Rev G**
Northbridge Components, Plant 2 - Electrical Maintenance
Approver: Electrical Maintenance Manager | Basis: NFPA 70E (2021), NEC, CSA Z462 where applicable
Qualified Person status required for all work in this document.

## 1. Purpose
Establish an electrically safe work condition. Apply with SOP-SAF-001 (lockout).

## 2. Principle
- De-energize first. Live work only when de-energizing creates a greater hazard or is infeasible, and only with an Energized Electrical Work Permit (form F-EL-03).
- Absence of voltage is proven by test, never assumed from a switch position.

## 3. Definitions
| Term | Meaning |
|---|---|
| Qualified person | Trained and authorized for the task and voltage level |
| Limited approach boundary | Distance from exposed live part within which unqualified persons need escort |
| Restricted approach boundary | Distance within which shock risk is increased; need PPE and plan |
| Arc flash boundary | Distance at which incident energy equals 1.2 cal/cm2 |
| Incident energy | Thermal energy at working distance in cal/cm2 |
| Electrically safe work condition | Isolated, locked, tested and grounded where needed |
| Absence of voltage tester (AVT) | Two-pole contact tester rated for the circuit |

## 4. Approach Boundaries (AC, NFPA 70E table 130.4(E)(a))
| Nominal system voltage | Limited approach (exposed movable conductor) | Limited approach (fixed circuit part) | Restricted approach |
|---|---|---|---|
| Under 50 V | not specified | not specified | not specified |
| 50 V to 150 V | 3 ft 6 in (1.0 m) | 3 ft 6 in (1.0 m) | avoid contact |
| 151 V to 750 V | 3 ft 6 in (1.0 m) | 3 ft 6 in (1.0 m) | 1 ft 0 in (0.3 m) |
| 751 V to 15 kV | 10 ft (3.0 m) | 5 ft (1.5 m) | 2 ft 2 in (0.66 m) |

Plant 2 voltages: 13.8 kV primary, 4.16 kV motors (chiller, CT fans), 480 V MCCs, 208/120 V panels, 24 V DC control.

## 5. Isolation Sequence
### 5.1 Steps
1. Identify all sources (utility, generator, UPS, back-feed, control power, capacitors).
2. Review single-line diagram SLD-P2-01 and the machine MSP.
3. Notify the area. Tag the area.
4. Open the load with the machine controls first (stop button).
5. Open the disconnect or breaker. Never open a disconnect under load: use the control to stop first. Disconnect interrupting rating is not for breaking load unless marked as load-break.
6. Rack out breakers where the design allows. Rack-out with the door closed (remote racking device) for Cat 3 and 4 equipment.
7. Lock and tag.
8. Verify no voltage (section 6).
9. Ground where required (section 10).
10. Verify stored energy dissipated (VFD, capacitors).

### 5.2 Operating a disconnect
- Stand to the side of the enclosure on the handle side.
- Turn the face away.
- Use one hand, other hand not touching metal.
- Pull the handle in a single steady motion; do not hesitate.
- PPE as per section 8.

### 5.3 Control circuit sources
- Open the control power transformer secondary breaker.
- Remove 24 V DC supply fuse. Confirm panel light off.
- Look for external supplies: terminal blocks in yellow (foreign voltage), or orange wire. Isolate and tag those separately.

## 6. Live-Dead-Live Test
### 6.1 Procedure
1. LIVE: test the tester on a known live source (proving unit or known energized circuit, or a proving stick). The tester must indicate voltage.
2. DEAD: test each conductor of the isolated circuit.
   - Phase to phase: L1-L2, L2-L3, L1-L3.
   - Each phase to ground: L1-G, L2-G, L3-G.
   - Neutral to ground and each phase to neutral where a neutral is present.
   - Do all six or more tests. Expect zero.
3. LIVE again: test the tester on the known source. The tester must still indicate voltage. If not, repeat the test with a good tester.

### 6.2 Rules
- Use a rated two-pole contact-type tester. Do not use non-contact (proximity) detectors for verification of absence of voltage. They are for presence detection only.
- Do not use a multimeter in resistance or current modes for this test.
- Wear PPE during the test: the test is a live work step on the line side. Treat the area as energized until proven.
- If a circuit shows any voltage, stop. Find the source and treat as live.
- Re-test after any break and whenever work resumes after leaving.

### 6.3 Test instrument requirements
| Item | Requirement |
|---|---|
| Category rating | CAT III 1000 V or CAT IV 600 V for service entrance, minimum |
| Type | Two-pole absence-of-voltage tester (e.g. Fluke T6 or Fluke 117 in volts) |
| Probes | Finger guards, shrouded tips, 4 mm maximum exposed tip (or 1/4 in) |
| Leads | Double insulated, no cracks |
| Calibration | Every 12 months; sticker visible |
| Daily check | Test on a known source before each use |
| Medium voltage (4.16 kV and above) | Hot stick tester, rated for the voltage; test by trained MV electricians only |

### 6.4 Proving units
- Proving unit PU-480 (480 V) and PU-4160 for medium voltage kept in the electrical crib.
- Check the proving unit battery weekly; replace at 6 months.

## 7. Verification of Zero Energy on VFDs
### 7.1 DC bus hazard
- The VFD DC bus stays charged after power is removed. Voltage at 480 V input: DC bus is about 650 to 680 V DC.
- The capacitors can hold a lethal charge long after the input has been opened.

### 7.2 Wait times (before opening the cover)
| Drive | Wait time |
|---|---|
| Up to 7.5 kW, 480 V | 5 minutes |
| 11 kW to 37 kW | 5 minutes |
| 45 kW to 90 kW | 10 minutes |
| 110 kW to 250 kW | 15 minutes |
| Over 250 kW, or any drive with a DC bus bank over 15 mF | 20 minutes, then measure |
| ABB ACS880 R6 to R9 frames | 5 minutes, then measure |
| Siemens SINAMICS G120 FSD-FSF | 5 minutes, measure |
| Allen-Bradley PowerFlex 755 | 5 minutes, measure |

- The nameplate wait time overrides this table when longer.
- Do not rely on the display or LED. Measure.

### 7.3 DC bus measurement
1. Locate the DC bus terminals (labelled DC+ and DC-, or +, -, or the test points on the drive).
2. Use a meter on DC volts rated at 1,000 V DC CAT III or higher.
3. Measure DC+ to DC-. Then DC+ to ground. Then DC- to ground.
4. Acceptable: below 50 V DC on all three. Below 1 V DC is expected after 10 minutes.
5. If voltage exceeds 50 V DC, wait longer. Do not short the bus to discharge, except through a discharge tool or resistor rated for the bus (see section 7.4).
6. Record on lockout card: drive tag, wait time, reading.

### 7.4 Discharge
- Where the manufacturer allows, use a discharge tool: a resistor of 1 to 5 kilo-ohm, 100 W, in an insulated housing, or a drive-specific tool.
- Time to discharge 400 microfarads through 1 kilo-ohm: about 2 seconds at 5 time constants. Resistor power rating must absorb the energy: E = 0.5 x C x V2. For 10 mF at 680 V, E = 2,312 J.
- Never use a screwdriver to short a capacitor.

### 7.5 Multi-drive lines
- Common DC bus systems (e.g. Line 2 servo shared bus): isolate the shared DC feed. Measure at the last drive in the line.
- Regenerative units (active front end) can feed back: isolate both sides.

## 8. Arc Flash
### 8.1 Study
- Arc flash study completed 2024-08 (software model, IEEE 1584-2018). Reviewed every 5 years or after any change in short-circuit current or protective device setting.
- Equipment labels show: nominal voltage, arc flash boundary, incident energy at working distance or PPE category, working distance, date of study.

### 8.2 PPE categories (NFPA 70E)
| PPE Category | Minimum arc rating | Typical clothing |
|---|---|---|
| 1 | 4 cal/cm2 | Arc-rated long-sleeve shirt and pants, or coverall; arc-rated face shield with balaclava or hood; safety glasses; hearing protection; leather gloves; hard hat |
| 2 | 8 cal/cm2 | As Category 1 with arc-rated balaclava or hood, arc-rated gloves |
| 3 | 25 cal/cm2 | Arc flash suit jacket, pants (or coverall), hood, arc-rated gloves, leather outer gloves where voltage rated, hearing protection |
| 4 | 40 cal/cm2 | Full arc flash suit with hood, rated gloves, hearing protection |

- Above 40 cal/cm2: no live work. Work is not permitted. De-energize or reduce the incident energy.
- Layers: layer rating is not the sum; use the rating tested for the system.

### 8.3 Plant 2 equipment (study results)
| Equipment | Voltage | Incident energy at working distance | Category |
|---|---|---|---|
| Main switchgear SWG-1 | 480 V | 22.4 cal/cm2 at 24 in | 3 |
| MCC-1 to MCC-6 | 480 V | 8.2 to 13.5 cal/cm2 at 18 in | 3 |
| MCC-7 (Line 3 press) | 480 V | 4.1 cal/cm2 at 18 in | 1 |
| Panelboards LP-1 to LP-9 | 208/120 V | 1.6 cal/cm2 at 18 in | 1 |
| Substation XFMR-2 secondary | 480 V | 31.0 cal/cm2 at 24 in | 4 |
| MV switchgear (4.16 kV) | 4.16 kV | 33 cal/cm2 at 36 in | 4 |

### 8.4 Mandatory PPE for task
- Operating a breaker or disconnect (enclosure closed, switch operation): Category by label. Remote operation preferred.
- Testing for absence of voltage inside panel: arc-rated PPE per label, plus rubber insulating gloves with leather protectors.
- Do not wear synthetic undergarments (nylon, polyester). Cotton only.

### 8.5 Insulating gloves
| Class | Max use voltage AC | Proof test | Color label |
|---|---|---|---|
| 00 | 500 V | 2,500 V | Beige |
| 0 | 1,000 V | 5,000 V | Red |
| 1 | 7,500 V | 10,000 V | White |
| 2 | 17,000 V | 20,000 V | Yellow |

- Plant 2 standard for 480 V work: Class 0 with leather protectors.
- Air test before each use. Dielectric retest every 6 months. Date stamped on cuff.

### 8.6 Boundaries
- Arc flash boundary shown on the label; enforce with a barrier.
- Nobody unneeded inside the boundary. A second qualified person stands outside with a stick for rescue.

## 9. Energized Work
### 9.1 When allowed
- Troubleshooting that requires measurement. Diagnostics with panel closed where possible.
- Infeasible to de-energize (e.g., life support, continuous process, more hazardous).

### 9.2 Permit F-EL-03
- Justification, description, shock approach boundaries, arc flash boundary, PPE, safe work practices, means to restrict access.
- Signed by: qualified person, Electrical Maintenance Manager, Plant Manager.

### 9.3 Practice
- Two-person rule for live work above 50 V, second person trained in rescue and CPR.
- Use insulated tools rated for 1,000 V (marked with double triangle).
- No jewelry. Remove watch and rings.
- Keep one hand in pocket for first contact when probing is not required: not accepted at Plant 2 for PPE-category work; use test equipment as intended.

## 10. Temporary Grounding
### 10.1 When
- Medium voltage work (4.16 kV and 13.8 kV), long cables, parallel circuits, or any circuit with induced voltage or back-feed risk.

### 10.2 Method
1. Verify absence of voltage.
2. Connect the ground clamp to the grounding point first, then to the conductors using a hot stick.
3. Remove in reverse order.
4. Cable size: 2/0 AWG copper minimum for 4.16 kV and 13.8 kV; fault current rating above the available fault current.
5. Ground the three phases together and to ground.

## 11. Capacitor Banks
### 11.1 Power factor capacitor bank PFC-1 (480 V, 300 kVAr, 6 steps)
- Discharge resistors bring voltage below 50 V within 1 minute (per IEC 60831) and below 50 V within 5 minutes (per NEC 460.6 for under 600 V).
- Wait 5 minutes minimum after isolation.
- After the wait, verify each phase at the terminals with an AVT.
- Short the terminals with a rated shorting jumper before touching.
- Leave the shorting link in place during work.

### 11.2 Medium voltage capacitors
- Wait 5 minutes minimum for 4.16 kV units (discharge below 50 V in 5 minutes).
- Ground and short per section 10. Short the terminals of each individual capacitor can.
- Bulged cans or oil leakage: do not handle; evacuate and call EHS.

### 11.3 Other stored energy
- Large DC motors fields, filter banks on VFD (line reactors, EMC filters have capacitors; wait 5 min).
- UPS batteries: 48 V string and 240 V DC string stay live even after the input is open. Open the battery breaker and verify.
- Control transformers can back-feed: test at the secondary.

## 12. Tools and Instruments
### 12.1 Insulated tools
- Marked with 1,000 V rating, no taped handles, no cracks. Check before use.
- Do not use steel measuring tapes, metal rulers or metal flashlights inside panels.

### 12.2 Hot sticks and rubber goods
- Hot sticks: dielectric test every 24 months.
- Rubber blankets: test every 12 months. Class 0 for 480 V.

### 12.3 Voltage detectors
- Non-contact detector used for initial awareness only. Always follow with the AVT.

## 13. Working in a Panel
- Open the panel door fully. Keep the door from swinging with a holder.
- Check that no tools or parts are loose.
- Only one qualified person inside the arc flash boundary unless needed.
- Cover adjacent live parts with insulated blankets.
- Replace all covers and barriers before energizing.

## 14. Re-Energizing
1. Inspect: tools out, covers on, grounds removed, locks removed in order.
2. Test insulation: for new or repaired motor cables, megger test at 500 V DC (480 V circuits) or 1,000 V DC (4.16 kV: 2,500 V DC). Minimum 100 megohm for new, 10 megohm for in-service minimum (1 megohm per kV + 1 megohm).
3. Close the enclosure.
4. Announce.
5. Operate the disconnect with PPE per label.
6. Check for normal operation and abnormal heat.

## 15. Training and Authorization
- Qualified person: electrical journeyman or trained and documented.
- NFPA 70E training every 3 years. Annual refresher on arc flash and verification.
- CPR and AED training: all electrical maintenance, every 2 years.
- Field audit of a live-dead-live test by a supervisor at least once a year per electrician.

## 16. Emergency Response
### 16.1 Shock victim
- Do not touch. De-energize if possible. Use a non-conductive tool to separate.
- Call 5555. Start CPR, use the AED.

### 16.2 Arc flash injury
- Call 5555. Remove burning clothing only if not stuck to the skin. Cool burns with clean cool water for 20 min.

## 17. Related Documents
- SOP-SAF-001 Energy Control Program
- DOC-THM-007 Thermography Inspection Procedure
- SLD-P2-01 Single-line diagram
- F-EL-03 Energized Electrical Work Permit
- NFPA 70E, IEEE 1584, IEC 60831

## Revision History
| Rev | Date | Change | By |
|---|---|---|---|
| A | 2013-03-18 | Initial | G. Marchetti |
| B | 2015-10-02 | Added VFD wait table | G. Marchetti |
| C | 2017-07-24 | Aligned to NFPA 70E 2015 | G. Marchetti |
| D | 2019-09-30 | Non-contact testers banned for verification | H. Alvarado |
| E | 2021-12-06 | Aligned to NFPA 70E 2021; PPE categories | H. Alvarado |
| F | 2023-05-15 | Capacitor bank section | H. Alvarado |
| G | 2025-08-11 | New arc flash study results; MV grounding | H. Alvarado |
