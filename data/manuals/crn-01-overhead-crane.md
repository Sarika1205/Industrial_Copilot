# CRN-01 Overhead Bridge Crane, 10 t Double Girder

| Field | Entry |
|---|---|
| Document | NBC-P2-LFT-CRN-001 |
| Revision | 4 |
| Date | 2025-02-24 |
| Asset | CRN-01 |
| Location | Heavy Assembly Hall, bays H1-H4, runway elevation 9.5 m |
| Statutory regime | Lifting equipment, thorough examination every 12 months |

Asset CRN-01 handles dies, weldments and machine components in the Heavy Assembly Hall. Rated load 10,000 kg.

---

## 1 Description

### 1.1 Configuration
CRN-01 is a double-girder top-running bridge crane. Two box girders span 18.0 m between runway rails. A trolley carries the main hoist (10 t) and an auxiliary hoist (2 t). Control is by a pendant (floor) or a radio remote with a pendant backup.

### 1.2 Main parts
- Runway beams and rail, long-travel end carriages with two drive units.
- Girders G1, G2, trolley T-1, main hoist MH-1, auxiliary hoist AH-1.
- Power supply by conductor bars (festoon for the trolley).
- Main isolator E-CRN01-01 at the platform, column C-7.
- Limit switches: upper/lower hoist, trolley and long travel end stops.
- Overload device (load cell LC-1) and a load display.
- Warning horn and flashing beacon.

---

## 2 Specifications

| Item | Value |
|---|---|
| Manufacturer | Hebetechnik Rau |
| Model | HR-DG-10/18 |
| Serial no. | HR-14-5502 |
| Safe working load (SWL) main hoist | 10,000 kg |
| SWL auxiliary hoist | 2,000 kg |
| Span | 18.0 m |
| Lift height main hoist | 8.5 m |
| Hoist speed, main | 0-6 m/min (VFD) |
| Hoist speed, aux | 0-12 m/min |
| Trolley speed | 0-20 m/min |
| Bridge speed | 0-32 m/min |
| Main hoist motor | 15 kW, 400 V, 3-ph |
| Auxiliary hoist motor | 4.5 kW |
| Trolley drive | 2 x 0.75 kW |
| Bridge drive | 2 x 1.5 kW |
| Wire rope main hoist | 6 x 36 WS, 16 mm, galvanized, 4-fall reeving |
| Rope minimum breaking load | 168 kN |
| Duty class | FEM 2m / ISO M5 |
| Brake | Dual brakes on hoist, spring applied |
| Overload trip | 110 % SWL (11,000 kg) |
| Mass of crane | 14,200 kg |

---

## 3 Normal Operating Limits

| Parameter | Normal | Limit |
|---|---|---|
| Load on main hook | 0-10,000 kg | > 10,000 kg warning, 11,000 kg stop |
| Ambient temperature | 5-40 C | Outside -> no use |
| Wind | Indoor | n/a |
| Hoist motor temperature | < 100 C | 130 C trip |
| Brake lining thickness | > 4 mm | 2 mm replace |
| Wire rope diameter reduction | < 3 % | 6 % replace |
| Broken wires in rope | < 6 in 6d | 12 in 6d replace |
| Hook throat opening increase | < 3 % | 5 % replace |
| Hoist VFD temperature | < 70 C | 85 C |
| Runway rail alignment | +/- 5 mm | 10 mm |
| Load swing | None | Stop and re-sling |

> WARNING: Never lift more than the SWL printed on the hook block. Never lift people. Never drag loads sideways. Never leave a load suspended unattended.

---

## 4 Controls and Fault Codes

### 4.1 Controls
The pendant has UP/DOWN (two-step), trolley, bridge, horn, and emergency stop buttons. The radio remote has a key start and a stop. Main hoist inching is available under 0.5 m/min.

### 4.2 Fault codes

| Code | Fault | Action |
|---|---|---|
| A-601 | Emergency stop active | Reset at pendant |
| A-602 | Overload (> 10 t) | Reduce load, reset by qualified person |
| A-603 | Overload hard stop 11 t | Lower load by inch, call maintenance |
| A-610 | Upper limit reached | Lower the hook |
| A-611 | Lower limit reached | Raise the hook |
| A-612 | Slack rope detected | Check rope seating |
| A-620 | Hoist VFD fault | Read VFD code |
| A-621 | Hoist motor overtemperature | Cool 30 min |
| A-630 | Brake wear limit reached | Replace brake pads |
| A-631 | Brake not released | Check coil and gap |
| A-640 | Bridge skew detected | Check sensors, rack |
| A-641 | Bridge limit switch | Reverse from end stop |
| A-650 | Trolley limit switch | Reverse |
| A-660 | Radio remote signal lost | Check battery |
| A-670 | Phase loss or reversal | Check supply, swap phases |
| A-680 | Conductor bar collector fault | Inspect shoes |
| A-690 | Load cell fault | Replace LC-1 |

---

## 5 Pre-use Checks and Operation

### 5.1 Daily pre-use check (operator)
1. Inspect rope for kinks, broken wires and wear.
2. Check hook latch is present and springs back.
3. Test all limit switches at low speed.
4. Test emergency stop; confirm loads stops.
5. Test the horn and the beacon.
6. Check the pendant cable and strain relief.
7. Check the floor below for obstructions.
8. Record the check in log book CRN-01-LOG.

### 5.2 Normal operation
- Use certified slings; check the lifting-accessory tag (tested within 6 months).
- Center the hook over the load before lifting.
- Lift 100 mm, pause, check balance and brakes, then continue.
- Stay clear of the load path. Warn others using the horn.
- No side pull. Land loads on blocking before releasing slings.

### 5.3 Shut-down
Park the hook at least 2.5 m above the floor and the crane at the park bay H4. Open main isolator E-CRN01-01 at the end of shift if the crane is not to be used for 24 h.

---

## 6 Lockout/Tagout

> WARNING: A loaded hoist stores gravitational energy. Never perform brake or gearbox work with a load on the hook. Land all loads first. Working at height near live conductor bars needs a fall protection plan.

### 6.1 Isolation points

| Energy | ID | Device | Verification |
|---|---|---|---|
| 400 V runway supply (conductor bar) | E-CRN01-01 | Main isolator at column C-7 | Test dead at the collector shoes |
| 400 V crane cabinet (on bridge) | E-CRN01-02 | Isolator on the crane cabinet | Test dead |
| 24 V control | E-CRN01-03 | Breaker Q1 | Meter |
| Radio remote | E-CRN01-04 | Key removed, receiver power off | Test |
| VFD capacitors | E-CRN01-05 | Wait 5 min | Bus < 50 V |
| Suspended load, main and aux hooks | M-CRN01-01 | Land load, remove from hook | Hook free |
| Hoist drum and rope tension | M-CRN01-02 | Hook block resting on floor or blocking | Rope slack |
| Brake spring energy | M-CRN01-03 | Do not disassemble brake without a qualified person | -- |
| Trolley and bridge movement | M-CRN01-04 | Rail clamps and bumper stops fitted | Visual |
| Adjacent crane CRN-02 (shared runway) | M-CRN01-05 | Rail stop block between cranes | Bolted |
| Fall hazard | -- | Platform permit and fall arrest | -- |

### 6.2 Procedure
1. Move the crane to the park bay H4 and land the hook block on the floor so the ropes are slack.
2. Notify the Hall supervisor. Place barriers and signs under the crane.
3. Press emergency stop, then open the main isolator E-CRN01-01 at C-7. Lock and tag.
4. If working on the crane, also lock E-CRN01-02 on the cabinet.
5. Open Q1 (E-CRN01-03) and lock. Remove radio key and take the key with you.
6. Wait 5 minutes for the VFD bus. Test dead on the VFD terminals.
7. Fit the rail clamps M-CRN01-04 and block between CRN-01 and CRN-02 with the stop M-CRN01-05.
8. Confirm the load is landed and rope is slack.
9. Try pendant control: no motion.
10. Applying personal lock to the isolator hasp.

### 6.3 Restoration
Remove stops and clamps, check tools are off the girders, remove locks, close isolators, run the pre-use checks of Section 5.1, then test with a 25 % load.

---

## 7 Inspection and Maintenance Schedule

| Interval | Task | ID |
|---|---|---|
| Daily | Pre-use check by operator | PM-CRN01-D1 |
| Weekly | Visual rope inspection along full length | PM-CRN01-W1 |
| Weekly | Check hook latch and block | PM-CRN01-W2 |
| Monthly | Check brake gap (0.6-0.9 mm) | PM-CRN01-M1 |
| Monthly | Lubricate rope with Rothe Erde RC-85 grease | PM-CRN01-M2 |
| Monthly | Check conductor bar collectors, shoes | PM-CRN01-M3 |
| Monthly | Test the overload device with test weight 10 t | PM-CRN01-M4 |
| Quarterly | Check gearbox oil level (Mobilgear 600 XP 220) | PM-CRN01-Q1 |
| Quarterly | Check end carriage wheels, flange wear | PM-CRN01-Q2 |
| Quarterly | Tighten bolts at girder to end carriage joint | PM-CRN01-Q3 |
| Semi-annual | Check runway rail and fasteners | PM-CRN01-H1 |
| Semi-annual | Check the hoist limit switches function | PM-CRN01-H2 |
| Annual | Thorough examination by competent person; load test at 125 % SWL (12.5 t) every 4 years | PM-CRN01-A1 |
| Annual | Change gearbox oil | PM-CRN01-A2 |
| Annual | Inspect hook for cracks with magnetic particle test | PM-CRN01-A3 |
| Annual | Replace brake pads if lining < 3 mm | PM-CRN01-A4 |
| Annual | Calibrate load cell LC-1 | PM-CRN01-A5 |
| 5-yearly | Replace main hoist rope (or on condition) | PM-CRN01-Y5 |

---

## 8 Troubleshooting

| Symptom | Likely cause | Check | Action |
|---|---|---|---|
| Crane does not move | Isolator off, E-stop, phase loss | Isolators, A-601, A-670 | Reset |
| Hoist will not lift | Overload device, brake not releasing | Load display, brake coil | Reduce load, check coil |
| Hoist creeps down | Brake wear | Brake gap, lining | Adjust or replace |
| Jerky hoisting | VFD parameters, rope fouled | Rope in groove | Re-seat rope |
| Hoist overheats A-621 | Duty exceeded | Motor temp | Cool down |
| Bridge skews A-640 | Wheel diameter difference | Wheel measurement | Replace wheel |
| Sparking at conductor bar | Dirty shoes | Collector shoes | Clean or replace |
| Remote loses signal | Battery, antenna | Battery | Replace |
| Noise in gearbox | Low oil, worn gear | Oil level | Top up, inspect |
| Rope drum rope overlapping | Poor winding | Groove | Re-lay rope |
| Limit switch not working | Cam or switch | Switch | Replace |
| Hook latch missing | Wear | Latch | Replace hook assembly |
| Load display wrong | Load cell fault | Zero and span | Recalibrate |
| Horn silent | Relay | 24 V | Replace relay |
| Wheel flange squeal | Misaligned rail | Rail gap | Realign |

---

## 9 Spare Parts

| Item | Part No. | Qty |
|---|---|---|
| Wire rope 16 mm, 6x36 WS, 60 m | ROP-16-WS-60 | 1 |
| Hook, 10 t, with latch | HK-10T-L | 1 |
| Hook latch kit | HK-LAT-10 | 3 |
| Brake pad set, main hoist | BRK-HR-MH | 2 |
| Brake coil 205 V DC | BRK-COIL-205 | 1 |
| Conductor bar collector shoe | CND-SH-100 | 6 |
| Limit switch, rotary cam | LIM-ROT-4 | 2 |
| Load cell, 15 t | SNS-LC-15T | 1 |
| VFD, 15 kW | VFD-15K-400 | 1 |
| Radio remote transmitter | RMT-HR-TX | 1 |
| Radio remote battery | RMT-BAT-2 | 4 |
| Pendant station | PND-HR-6 | 1 |
| Gearbox oil Mobilgear 600 XP 220, 20 L | OIL-MG220-20 | 2 |
| Bridge wheel | CRN-WHL-400 | 1 |
| Contactor | ELC-CTR-25A | 3 |

---

## 10 PPE

- Hard hat at all times in the hall under or near the crane.
- Safety footwear with toe caps.
- Hi-vis vest.
- Gloves for rigging.
- Harness with twin lanyard and anchor point for work on girders or the runway.
- Safety glasses.

---

## 11 Revision History

| Rev | Date | By | Change |
|---|---|---|---|
| 1 | 2014-09-10 | W. Adeyemi | Commissioning |
| 2 | 2019-05-14 | W. Adeyemi | Added radio remote |
| 3 | 2022-07-06 | G. Santos | VFD conversion of main hoist |
| 4 | 2025-02-24 | G. Santos | Added shared runway block M-CRN01-05, 4-year load test note |
