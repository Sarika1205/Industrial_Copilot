# Northbridge Components, Plant 2 - Energy Control Program (Lockout/Tagout)

**Doc SOP-SAF-001 Rev F**
Effective: 2025-03-01 | Owner: EHS Manager | Approved: Plant Manager | Review cycle: 12 months
Applies to: all Plant 2 employees, contractors and visitors who service or maintain machinery.
Reference: 29 CFR 1910.147, ANSI/ASSE Z244.1, Northbridge Corporate Standard CS-14.

## 1. Purpose
- Prevent unexpected energization, start-up or release of stored energy during servicing and maintenance.
- Define one site-wide method. Departmental SOPs may add steps. They may not remove steps.

## 2. Scope
### 2.1 Covered work
- Clearing jams inside a machine envelope.
- Changeover of dies, tooling, blades, fixtures where a guard is removed or a body part enters a danger zone.
- Lubrication, adjustment, cleaning where exposure to moving parts exists.
- Repair or replacement of any electrical, hydraulic, pneumatic, thermal, gravity or chemical energy component.

### 2.2 Not covered (minor servicing)
- Routine, repetitive tool changes that are integral to production AND protected by an alternative measure (interlocked guard with category 3 safety circuit, PL d).
- Cord-and-plug equipment where the plug stays under the exclusive control of the person servicing it.
- Hot-tap work on pressurized pipelines under SOP-SAF-014.
- Any task not listed as minor servicing in the machine-specific procedure is covered. When in doubt, lock out.

## 3. Definitions
| Term | Meaning |
|---|---|
| Authorized employee | Person trained and assigned to apply locks and perform servicing |
| Affected employee | Operator or other person whose job requires use of the locked-out machine |
| Energy-isolating device (EID) | Mechanical device that physically blocks energy: disconnect, breaker, line valve, block, blind |
| Lockout device | Lock plus hasp, valve cover or breaker lock that holds an EID in the safe position |
| Tagout device | Warning tag on a durable fastener (nylon, 50 lb minimum tensile strength) |
| Group lockout | Multiple authorized employees working under one lockout using a lockbox |
| Primary authorized employee | Person who owns a group lockout and holds the master key |
| Zero energy state | All stored and residual energy dissipated, restrained or blocked and verified |

## 4. Roles and Responsibilities
### 4.1 Plant Manager
- Provides resources, hardware and training time.
- Signs the annual program review.

### 4.2 EHS Manager
- Owns this document and the machine-specific procedure register (MSP-xxx).
- Runs the annual periodic inspection (section 12).
- Maintains the lock registry and lock-key assignments.

### 4.3 Department Supervisors
- Confirm every authorized employee in the department has current training before assigning lockout work.
- Review removal-of-another's-lock requests (section 10).
- Audit 2 live lockouts per month and file the result with EHS.

### 4.4 Authorized Employees
- Apply, verify and remove own lock and tag. One person, one lock, one key.
- Never lend a lock or key.
- Stop work and re-isolate if scope changes.

### 4.5 Affected Employees
- Recognize a lock or tag. Never start, energize or operate a locked or tagged machine.
- Notify the authorized employee before any lockout begins or ends.

### 4.6 Maintenance Planner
- Lists the MSP number and all isolation points on every work order for covered work.

## 5. Lockout Hardware
### 5.1 Lock standards
- Locks are keyed-different, red body for personal locks, 38 mm shackle clearance minimum.
- Each personal lock is engraved with employee number. Only the user holds the key.
- One spare key per lock sealed in the EHS key cabinet. Opening the cabinet is logged.
- Locks are not used for any other purpose (no toolbox, locker or bike locks).

### 5.2 Color code
| Color | Use |
|---|---|
| Red | Production / operator personal lock |
| Blue | Maintenance mechanical |
| Yellow | Maintenance electrical |
| Green | Contractor |
| Orange | Supervisor and EHS only (used in removal of another's lock) |
| White | Group lockbox lock, primary authorized employee |

### 5.3 Tags
- Standard tag shows: name, employee number, department, date and time applied, reason, phone or radio channel.
- Tags are printed "DANGER - DO NOT OPERATE". Tag text is in English and Spanish.
- Tag attachment: nylon cable tie, one-piece, non-reusable, rated 50 lb (222 N) minimum.
- A tag alone is allowed only when the EID cannot be locked. Document the reason on the lockout card and add one extra protective measure: remove a fuse, block a switch, remove a valve handle, open a second disconnect or disconnect a circuit conductor.

### 5.4 Ancillary hardware
- Hasp: 6-hole steel, 38 mm jaw.
- Breaker lock-outs by frame: standard 1-pole, 2-3 pole, 480 V clamp-on, and universal circuit breaker lock for ABB, Siemens, Eaton frames in use at Plant 2.
- Ball valve lockouts: 1/4 in to 1 in, 1-1/4 in to 2-1/2 in, and 3 in to 6 in lever covers.
- Gate valve covers: 25 mm to 130 mm handwheel, 130 mm to 330 mm handwheel.
- Plug lockouts for 120 V, 240 V and 480 V pin-and-sleeve connectors.
- Pneumatic quick-disconnect lockouts at all 1/4 in and 3/8 in couplers.
- Cable lockout kit, 1.5 m plastic-coated steel cable, for multiple-handle disconnects.

> WARNING: A lock is not a means to hold an EID in position under load. Do not hang a lock on a valve that can be forced open by line pressure. Fit the valve cover first.

## 6. The Six-Step Lockout Sequence
Every covered job follows these steps in order. Machine-specific procedures (MSP) add detail but do not skip a step.

### Step 1 - Preparation
1. Read the MSP for the machine. Identify all energy sources, type and magnitude, and each EID.
2. Notify affected employees: machine name, reason, expected duration.
3. Collect locks, tags, valve covers and the meter.
4. Complete the lockout card (form F-LO-02).

### Step 2 - Shutdown
1. Stop the machine using normal operating controls (stop button, cycle end).
2. Do not use e-stop as the normal means of shutdown, except to stop a hazardous condition.
3. Wait for rotating parts to come to rest. Large flywheels and fans: allow the time posted on the MSP (see 6.8 coast-down).

### Step 3 - Isolation
1. Operate each EID to the OFF, CLOSED or ISOLATED position.
2. Electrical: open the disconnect fully. Stand to the side of the handle, face turned away, left hand on the enclosure.
3. Fluid: close line valves. Install a blind or double block-and-bleed where the MSP requires it.
4. Mechanical: install pins, blocks or chains.

### Step 4 - Lockout / Tagout
1. Apply the personal lock and tag to each EID.
2. Lock in the position that prevents energy flow. Remove the key and keep it on your person.
3. Record every lock point on the lockout card.

### Step 5 - Stored Energy
1. Relieve, disconnect, restrain or render safe all stored and residual energy.
2. Typical sources and actions:
   - Capacitors, VFD DC bus: wait and discharge. See DOC-ELE-004.
   - Hydraulic accumulators: bleed to zero per DOC-HYD-002.
   - Pneumatic receivers and cylinders: vent to 0 bar(g) at the bleed valve, then confirm on gauge.
   - Springs: block or release to relaxed length.
   - Elevated members, press rams, counterweights: lower to the mechanical stop, then insert safety blocks or pins.
   - Heat: allow cooling below 50 C surface temperature, or wear thermal PPE.
   - Process fluids and gas: drain, vent, purge, then blind.
3. If reaccumulation is possible (leaking valves, gas generation), verify continuously during the job.

### Step 6 - Verification (Try-out)
1. Confirm nobody is in the danger zone. Call out "clear" and check.
2. Try to start the machine with its normal start control (push button, HMI, pedal, handwheel). Use the full sequence the operator uses.
3. Test electrical zero energy with a meter per DOC-ELE-004 (live-dead-live).
4. Return all controls to OFF or neutral after the try-out.
5. The machine is now in zero energy state. Work may begin.

### 6.7 Re-verify at any interruption
- After a break longer than the shift, after the work area is left unattended, or after any scope change, repeat Step 6.

### 6.8 Coast-down times (posted on MSP)
| Machine | Minimum wait after stop |
|---|---|
| Line 3 press flywheel, 400 t | 6 min |
| Main dust collector fan, 75 kW | 4 min |
| Centrifugal chiller compressor | 10 min |
| Cooling tower fan | 3 min |
| Spindle, CNC-12 through CNC-24 | 90 s |
| Conveyor head pulley with motor | 30 s |

## 7. Energy Types and Isolation Points
### 7.1 Electrical
- Isolate at the nearest disconnect or MCC bucket. Control-circuit-only isolation (E-stop, PLC output, selector switch) is NOT isolation.
- Apply lock to disconnect handle. Where the MCC bucket door handle has a built-in padlock hasp (3 holes), use it.
- Multiple sources: panel feeds, UPS, control transformer back-feed, 24 V external supplies. Each is listed on the MSP.

### 7.2 Hydraulic
- Stop the pump, close the pump discharge valve, open the dump valve, bleed accumulators.
- Check gauge reads 0 bar. Hold trapped loads with mechanical stops.

### 7.3 Pneumatic
- Close the drop-leg ball valve, vent downstream via 3-way lockable dump valve.
- Hold cylinder loads with blocks. Gravity can move a vented vertical cylinder.

### 7.4 Gravity and mechanical
- Raised loads: lower, block or chain.
- Do not rely on a hydraulic or pneumatic cylinder to support a load.

### 7.5 Thermal and chemical
- Steam and hot water: close both supply and return valves, open drain, check temperature.
- Chemical lines: flush and blind per SOP-SAF-009.

## 8. Group Lockout
### 8.1 When used
- Three or more authorized employees, or crews from more than one trade, on one machine or line.

### 8.2 Procedure
1. The primary authorized employee (PAE) applies white locks on every EID.
2. The PAE places the keys of those locks in a lockbox. The lockbox is red, with at least 12 hasp holes.
3. Each authorized employee places their personal lock and tag on the lockbox hasp before starting work.
4. The PAE keeps a group lockout log listing each person, trade, time on, time off.
5. The PAE confirms the box count of locks equals the roster before releasing the keys.
6. Each person removes only their own lock when finished.
7. The PAE removes the last lock from the box, takes the keys, removes the white locks and completes step 11 (restart).

### 8.3 Multiple crews
- Where crews from different departments work on the same line, a Line Lockout Coordinator (appointed by the Maintenance Manager) holds the master list.
- Each crew has its own lockbox. Master box key is placed in a larger line box.

### 8.4 Limits
- No more than 2 hasps per EID without supervisor approval.
- No lock may be applied by one person for another unless the second person is present and applies their own lock to the box.

## 9. Shift Change and Handover
### 9.1 Continuing jobs
- The outgoing authorized employee does NOT remove their lock until the incoming employee has applied theirs.
- Overlap minimum: 10 minutes at the machine.
- Handover form F-LO-05 lists: isolation points, stored energy status, work completed, work pending, hazards.

### 9.2 Locks left without an owner
- If the incoming employee cannot be present, the outgoing employee leaves the lock on. The supervisor places an orange tag with the shift and the contact name.
- The supervisor keeps a list of locks left on over shift and presents it at the start-of-shift meeting.

### 9.3 Production shift
- Operators do not take over or release maintenance locks.
- An operator may sign onto a group lockbox as an affected employee if the maintenance job needs machine motion testing (see section 11).

## 10. Removal of Another Person's Lock
### 10.1 Rule
- Only the person who applied a lock removes it. Exceptions are in 10.2.

### 10.2 Emergency removal (employee absent or unreachable)
All of the following, in this order:
1. The supervisor verifies the employee is not on site. Attempts to contact: phone, radio, home phone, emergency contact. Time attempts and record them.
2. The supervisor and the EHS Manager (or delegate) inspect the machine and confirm it is safe to re-energize.
3. A second person from Maintenance confirms all tools and personnel are clear.
4. Cut or key off the lock with the spare key. The cut lock is tagged and retained by EHS for 30 days.
5. An orange tag is placed on the EID until the employee returns.
6. The employee is told before resuming work on the shift. Record on form F-LO-07.
7. EHS reviews each removal within 3 working days.

### 10.3 Prohibited
- No master key for personal locks.
- Never cut a lock only to save time.
- Never remove a contractor lock without a call to the contractor supervisor.

## 11. Testing and Re-energizing During Servicing
### 11.1 Temporary energization for testing or positioning
1. Clear tools and materials from the machine.
2. Remove all personnel from the danger zone.
3. Remove locks and tags only from the EIDs needed. Keep all other locks.
4. Energize and proceed with testing.
5. De-energize and restart the full six-step sequence before work continues.

### 11.2 Restart sequence (end of job)
1. Inspect the work area: tools out, guards back in place, covers on.
2. Confirm all personnel are clear. Sound horn or announce on radio channel 2.
3. Verify controls are in OFF or neutral.
4. Each authorized employee removes their own lock and tag.
5. Notify affected employees.
6. Energize.
7. Close the lockout card and file it for 12 months.

## 12. Periodic Inspection
### 12.1 Frequency
- Once every 12 months for each MSP, no less often.
- Conducted by an authorized employee who is NOT using the procedure under inspection.

### 12.2 Content
- Observe at least one actual lockout per MSP. If none occurs in the year, use a walk-through.
- Review with each authorized employee their responsibilities under the procedure.
- Review with each affected employee in a group or sample.
- Check the isolation point list against the field: label tags, number plates, missing disconnects.
- Verify lock and tag stock, and key cabinet contents.

### 12.3 Documentation
- Form F-LO-09. Records machine, date, employees included, inspector, deficiencies, corrective action and due date.
- EHS Manager certifies each inspection.
- Deficiencies: critical (can cause injury, fix within 24 h), major (30 days), minor (90 days).

### 12.4 Retraining triggers
- A change in job assignment, machine or process, or a new hazard.
- A deficiency found during inspection or observed deviation.

## 13. Training
### 13.1 Authorized employees
- 4-hour classroom plus 2-hour hands-on at the Line 1 training cell.
- Test: 20 questions, pass at 80 %.
- Practical: complete a lockout on a trainer panel with an instructor, including electrical verification.
- Recertify every 36 months, and after any inspection retraining trigger.

### 13.2 Affected employees
- 45-minute annual session. Topics: purpose, recognizing locks and tags, never to remove or ignore them.

### 13.3 Other employees
- 15 minutes at orientation.

### 13.4 Records
- Name, date, instructor, content, test score. Retained for the life of employment plus 3 years.

## 14. Contractors
### 14.1 Before the job
- Plant 2 contact and the contractor exchange written copies of their lockout programs. Where the contractor program is more protective, it applies.
- Contractor supervisor attends a pre-job meeting with the Maintenance Manager.
- Contractor employees working on covered equipment complete site orientation (45 min) and show proof of authorized employee training.

### 14.2 During the job
- Contractors apply green personal locks. They go onto the group lockbox.
- Contractors do not lock out equipment alone unless named in the work order and approved by the Plant 2 sponsor.
- Plant 2 maintenance is responsible for the first lockout and verification. The contractor re-verifies for their own work.

### 14.3 Removal
- Contractor locks are removed only by the contractor, or per section 10 with a call to the contractor supervisor.
- At end of contract, all green locks are returned and counted.

### 14.4 Visitors
- No visitor may enter a lockout zone without an escort.

## 15. Machine-Specific Procedure Format
### 15.1 Required fields
- MSP number and machine ID.
- Energy sources, magnitudes and locations.
- Each EID, with photo, tag number and position for lockout.
- Shutdown instructions and coast-down time.
- Stored-energy steps.
- Verification steps (try-out) and meter points.
- Restart instructions.
- Revision, date and approver.

### 15.2 Colors on field labels
- EID labels: white on red for ELECTRICAL, white on blue for HYDRAULIC, white on green for PNEUMATIC, black on yellow for GRAVITY or STORED MECHANICAL, black on orange for THERMAL.
- Label numbers match the MSP table.

## 16. Special Situations
### 16.1 Machines with multiple EIDs in different areas
- Use one lockbox at the primary control panel. Place a map card on the box listing the location of all EIDs.

### 16.2 Cord-and-plug equipment
- Unplug and keep the plug in sight, or fit a plug lockout.

### 16.3 Power outage
- A power outage is not isolation. Disconnects stay locked in the OFF position.

### 16.4 Equipment that cannot be locked
- Document on the MSP and in the register. Use the tag procedure in 5.3. Review quarterly for a retrofit.

### 16.5 New or modified equipment
- Machines installed or modified after 2024-01-01 must accept a lock at each EID.
- Commissioning team cannot hand over without an approved MSP.

### 16.6 Emergency stop
- E-stop pressed does not satisfy isolation. E-stop remains available for emergencies only.

### 16.7 Robot and automated cells
- Lock out the cell main disconnect, pneumatics, hydraulics, and any external signals from other cells.
- Hold the teach pendant. Do not use enabling device as an isolation.

## 17. Program Records
| Record | Form | Retention |
|---|---|---|
| Lockout card | F-LO-02 | 12 months |
| Shift handover | F-LO-05 | 12 months |
| Removal of another's lock | F-LO-07 | 5 years |
| Periodic inspection | F-LO-09 | 5 years |
| Training | HR-TR-11 | employment + 3 years |
| MSP master file | MSP-xxx | current + previous revision |

## 18. Related Documents
- DOC-HYD-002 Hydraulic Systems Safety
- DOC-PNE-003 Compressed Air System Guide
- DOC-ELE-004 Electrical Isolation and Verification
- DOC-CSP-008 Confined Space and Hot Work
- Form F-LO-02 Lockout Card
- Form F-LO-05 Shift Handover
- Form F-LO-07 Removal of Another's Lock
- Form F-LO-09 Periodic Inspection

## 19. Quick Reference Card
| Item | Value |
|---|---|
| Steps | 6 |
| Inspection interval | 12 months |
| Authorized recertification | 36 months |
| Shift overlap | 10 min |
| Tag strength | 50 lb (222 N) |
| Cut-lock retention | 30 days |
| Pass mark | 80 % |

## Revision History
| Rev | Date | Change | By |
|---|---|---|---|
| A | 2016-05-10 | Initial release | R. Okafor |
| B | 2018-02-19 | Added group lockout lockbox rules | R. Okafor |
| C | 2019-09-02 | Contractor green lock color introduced | T. Lindqvist |
| D | 2021-04-12 | Coast-down table added to section 6.8 | T. Lindqvist |
| E | 2023-01-30 | Removal of another's lock: added 3-day EHS review | M. Duarte |
| F | 2025-03-01 | Recertification extended to 36 months; robot cell section 16.7 | M. Duarte |
