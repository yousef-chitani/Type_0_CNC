# Digital twin, part 1: electronics (design and plan, 25 Dec 2026)

**Status: built and run on 25 Dec 2026, results next; the LinuxCNC test (1.3) ran in a cloud session.** Task 40, D-511, D-512 (the owner left the way of building to Claude). Settles lines 1.1 to 1.4 and 2.1 to 2.5 of `docs/must-verify.md`.
This page holds the facts already dug out of the long files, so a session does not have to read them again. "Read" means read in a file, not tested.

## Results, 25 Dec 2026
Run each with `python -X utf8 tools/twin/<name>.py`. Everything here is simulated or calculated; nothing is wired or measured.

| Line | Check | Result |
|---|---|---|
| 1.1 | `safety_circuit.py` (1,059 runs, the real `machine.hal` and `hm2.hal`) | **FAIL as drawn:** it cannot start. **Fix B passes** together with the two drive settings below. **Fix A fails:** with K1 welded, reset brings the mains back |
| 1.2 | the same | PASS: a coil takes 0.225 A (5.4 W, Schneider LC1D09BD sheet) of the 0.5 A a Mesa output gives. Both coils straight from one output would take 0.45 A: too close, hence the relay |
| 1.3 | `hal_sim.py` | PASS for the four inverted home inputs. **The simulator test passes, 33 of 33 in three runs** (the 26 old checks and 7 new). It found two risks, below. Report: `docs/linuxcnc-sim-test-2026-12.md` on branch `claude/admiring-pasteur-e2ncuv`, not merged |
| 1.4, 2.1 | `motors.py`, with the maker's torque curves from stepperonline.co.uk | PASS. X and Y have 2.6 times what a 300 N cut at 3.5 m/min needs, and 2 times up to about 4.5 m/min. Both Z motors pass; the one in stock (`24E1KBK20-30`) has 3.1 times what drilling needs. Moving weights: Z 12.6, X 29.2, Y 71.3 kg |
| 2.2 | `power.py` | PASS: 286 W of 452 W with all axes cutting at 3.5 m/min. Braking stays under 48 V if each motor still carries 1.1 to 1.8 A of its 5 A while stopping. That current is not published: set 43 V, not 45, and read the peak on the bench |
| 2.3 | `power.py` | **FAIL:** 13.9 to 19.2 A at the drive's 6.0 A limit. The plug can pass 10 A from about 900 W at the spindle, 13 A from about 1,500 W |
| 2.4 | `power.py` | **FAIL closed:** 18 to 39 K over the shed. PASS with an inlet and an outlet if the fan moves 51 m³/h through its filter, about 141 cm² of free opening on each side |
| 2.5 | `wires.py` on the new `docs/v6-wire-list.csv` (one row per core) | **Pins PASS:** 13 inputs and outputs and 4 step channels go where LinuxCNC expects them. **Safety wiring PASS:** wire for wire the circuit that passed 1.1 with fix B. **Parts FAIL:** see below |

Plug and heat were calculated a second time in MATLAB (`power_check.m`): the same to 0.1 A and 1 K. Both use the same assumed values, so this checks the sums, not the assumptions. Motors and supply are simple sums and were done in Python only, not in MATLAB as D-512 says.

**Two homing risks from the LinuxCNC test, for the owner (fixes tried in copies only):**
- **A stuck or unplugged Y home sensor racks the gantry:** one Y motor stops, the other drives on for 500 mm at 10 mm/s with no e-stop. Fix in `machine.hal`: e-stop when Y1 and Y2 are more than 5 mm apart (it stopped them about 6 mm apart, and all 33 checks still pass).
- **After an e-stop the axes still count as homed,** though the motors lost power, and a fast move is accepted. Fix in `type0.ini`: `VOLATILE_HOME = 1` on all four joints. Cost: homing after every e-stop, and five checks to turn round.
- Fix B and these two change the same files and have **not been tried together**: put all in at once, then run `safety_circuit.py` here and the 33 checks in the cloud again.

**Wires, what is missing (for the owner or task 41):**
- **In no parts line:** 48 V wire 1.5 mm² 4.0 m (C11); 6-core 0.5 mm² 1.8 m for the console (C30); 2-core 0.5 mm² 4.5 m for the Z brake, for moving chains (C21; the 3.5 m noted in `E36` is too short); 2 screened pairs 2.4 m for step and direction (C54); 3-core 0.25 mm² 10.8 m to lengthen the four home sensors, for moving chains; 2-core 2.0 m for the flow switch (C60); screened pair 1.2 m to the spindle drive (C71); HDMI lead (C72). Lengths are net: add some.
- **Too little:** 18 AWG 19.9 m needed, 10 m in `E13`.
- **Spindle circuit (C04): 2.5 mm², about 3 m,** instead of 1.5: that carries about 15 A in a 40 °C bay, against a 16 A breaker and up to 19 A at full spindle power. Wire ratings are from memory (BS 7671): check before wiring.
- **No part or no place:** the earth joint in the console (the earth is never switched), a way in for the coolant pump lead, a third breaker for the spindle pump, an earth stud. **The second contactor, the fuse terminals and the small relay are not in the model.**
- **The red stop button (`E34`) is in no circuit.** Proposal: leave it out; the e-stop and the screen do its job.
- **To read on the part:** which two of R, S, T take single phase on the spindle drive (its manual does not say), the pins of the spindle's plug, the marks on the e-stop and reset contacts.

**Fix B, for the owner's yes (nothing in `linuxcnc/` or `electrical.md` is changed yet).** The exact lines are in `hal_texts()` in `safety_circuit.py`:
1. OUT3 switches a small relay; its contact feeds +24 V to both channels.
2. OUT3 is on while exactly one of IN3 ("both in") and IN17 ("both dropped out") is on, checked over 0.5 s. A weld, a broken sensing wire or one missing contactor switches it off.
3. **Drive settings:** `output-00-invert` to 1. By the CL57T manual V3.0, 24 V on ENA switches the drive off, so with the present 0 the brake frees while the drives are off and Z can drop. And set the drives' alarm output to be on when healthy, then invert the four alarm inputs: today a dead 48 V supply or a broken alarm wire goes unnoticed while the brake is free. CHECK both in the V4.1 manual (its file host refuses automated readers) or on the bench.

**Limits left with fix B:** a jammed reset button brings the mains back when the e-stop is released (nothing moves until the screen reset); a failed brake output frees the brake while the machine is only off on screen (the e-stop still grips it); a failed relay or OUT3 means a dead PC no longer cuts the mains (the e-stop still does); a broken enable wire leaves the drives holding, unnoticed.
**Assumed:** pull-in at 0.7 of 24 V, relay 9 mA, 1 s for a drive to start, 110 ms for LinuxCNC to react, cutting forces of 300 and 500 N, screw and rail friction on the high side, mains and drive capacitor as ranges, heat losses. All are marked in the scripts.

## Approach
Small separate checks in `tools/twin/`, one per question. Each prints `PASS` or `FAIL` with the line number of `must-verify.md`, and ends with a non-zero exit code if anything fails.

| Way | For | Against |
|---|---|---|
| **Chosen: Python for logic and lists, MATLAB for physics (`matlab -batch`)** | The safety check can run the real `machine.hal`, not a copy of it | Two languages |
| Stateflow for the safety circuit | One tool | The logic is typed in a second time, so it can differ from the file that runs the machine |
| ngspice for the relays | Real currents | Says nothing about LinuxCNC; the questions here are on or off |

## 1. Safety circuit (1.1, 1.2)
**Model.** `tools/twin/safety_circuit.py`: the circuit of `docs/electrical.md` §2 as a list of named wires and contacts. A coil is on when there is a closed path from +24 V to 0 V. Coils have a pull-in and a drop-out time, so races show up. `tools/twin/hal_sim.py` reads the real `machine.hal` and runs it at 1 ms (only `estop_latch`, `logic`, `timedelay`, `not`, `and2`, `or2` are needed). Pins to signals come from `hm2.hal`: IN3 power OK, IN17 both dropped out (proposed), OUT0 drive enable, OUT1 brake, OUT3 "PC alive" (proposed).

**States run:** normal start, e-stop in every state, release without reset, K1 welded, K2 welded, every wire broken in turn, every contact stuck in turn, OUT1 or OUT3 stuck on, PC dead, network link dead, 24 V lost, 48 V lost.

**Must hold**
1. Start LinuxCNC, press reset: both contactors in, machine can be turned on, brake frees 0.3 s later.
2. E-stop always takes the mains off the drives and the VFD and drops the brake, with any one other fault present.
3. PC or link dead: the same, and nothing comes back until reset is pressed.
4. A welded contactor is noticed, and the next start is refused.
5. Any broken wire stops the machine, prevents the start, or is reported. Never "brake free, drives dead".
6. No lock-out: once a fault is cleared, a normal start works again.

**Known from reading, to be shown by the check**
- **It cannot start as drawn.** Channel 1 is fed by "PC alive"; `hm2.hal` links nothing to OUT3. K1 never pulls in, so IN3 never comes on.
- **OUT3 must not depend on** the e-stop latch, IN3 or the drive alarms: all of these need K1 first, so it would lock itself out.
- **New: OUT3 in channel 1 alone does not make the weld check work.** Channel 2 (K2) is fed straight from +24 V. With K1 welded, pressing reset pulls K2 in and the mains is back, whatever LinuxCNC says. A dead PC no longer cuts the mains either.
- Putting each contactor's NC contact in the other's reset wire looks like a hardware cure, but the first contactor to move cuts the other's supply before it can hold itself: include it as a variant only to show the race.
- After a watchdog trip the on-screen reset cannot clear the fault, and a lost network link does not trip `board-fault` at all (audit LINUXCNC-10).
- "VFD link lost" raises an e-stop in LinuxCNC only. The stop command goes over the same dead link, so the spindle keeps its mains.

**Fixes to compare, then put to the owner (nothing changed yet)**

| | A: OUT3 feeds channel 1, as drawn | B: OUT3 switches a small relay that feeds both channels |
|---|---|---|
| Dead PC | drops K1 only | drops both |
| K1 welded, then reset | mains comes back | start refused |
| Parts | none | one more relay like `E23` (its price: `docs/bom.csv`); direct feed from OUT3 is too close, up to 0.5 A of the 0.5 A allowed |

In both: OUT3 is on while LinuxCNC runs and the weld check is clear. Extra to offer: a short off pulse of OUT3 on a latched fault, which drops the mains without a lock-out. Expected pick: B, if the check confirms the table.

**Line 1.2.** Mesa output: 0.5 A each, 2 A per group of 8 (7I76EU manual, in `electrical.md` §4). K1's coil is written as 0.1 to 0.25 A with no source: read it on Schneider's `LC1D09BD` sheet. Reset button `E21`: the parts list says 2 NO, already in the AliExpress basket: the owner reads the chosen option there. Console plug: **no longer a question**, there are no plugs since D-507. The cable (C30) needs 8 cores, more with the lamp, and is in no parts line.

## 2. LinuxCNC setup (1.3)
`linuxcnc/type0/sim/test_sim.py`, 26 checks, needs LinuxCNC 2.9 on Debian 12. **Owner to choose where:** a cloud session as on 8 Nov (nothing installed here), or WSL on this PC. The simulator replaces `hm2.hal`, so it cannot show the inverted home inputs: `hal_sim.py` checks those four links and the pin list instead. Travel limits are still the old machine's: X should be -225 to 225 (D-450, stop 6 to 8 short), Z 220 (D-388), Y from the model; machine zero is the owner's choice (task 19).

## 3. Motor torque (1.4, 2.1)
**Update, 25 Dec: the maker's curves are found** (stepperonline.co.uk product pages, links and points in `tools/twin/motors.py`). Results are at the top of this page; the winding data below was not needed.

| | X, Y1, Y2: `24HS40-5004D-E1000` | Z: `24HS34-5004D-E1000-B280` |
|---|---|---|
| Holding torque, current | 4.00 Nm, 5.0 A | 3.00 Nm, 5.0 A |
| Resistance, inductance per phase | 0.60 Ω ±10 %, 2.60 mH ±20 % | 0.52 Ω ±10 %, 2.10 mH ±20 % |
| Rotor inertia | 1,080 g·cm² | 840 g·cm² (text order only: look at the drawing) |

Source: makers' drawings `cad/vendor/24hs40_motor.pdf`, `24hs34_brake_motor.pdf`. The Z motor in stock, `24E1KBK20-30`, has its own data.
Speeds: X and Y 5 mm a turn, so 2 m/min is 400 rpm and 3.5 m/min is 700 rpm. Z 4 mm a turn, so 2 m/min is 500 rpm. Acceleration 200 mm/s². Y shares the load between two motors through 1:1 belts.
**Moving weights:** the 45 to 55 kg in older notes is not this machine. Take volumes from `Type_0_v6.1`. Known: spindle about 8 kg, steel Z plate 4.88 kg, gantry tube about 22.8 kg.

## 4. Supply, plug, heat (2.2 to 2.4), in MATLAB
- **48 V supply with braking.** `E04` S-500-48, 500 W, 10.5 A, set to 43 to 45 V (D-461); the drives' limit is 48 V. Four CL57T. Worst case: all axes stop together with Z coming down. Missing: the output capacitance of the supply and the drives, and whether the supply holds or trips when pushed up. If not published, print the capacitance needed to stay under 48 V, and settle it with a meter on the bench.
- **13 A plug.** VFD input is a rectifier, so its current is higher than its power suggests. GT manual: 23 A rated input on one phase (misaligned table, recheck). Spindle 2.2 kW, 6.0 A. Run it at the 6.0 A setting and at the loads of the planned cuts; compare with 13 A, the C16 breaker, and the contactors' AC-1 rating (read the sheet). The audit's 13.5 to 18 A has no working in the repo.
- **Heat.** Bay under the front of the bench, backplate 820 x 330, fan `E18` 120 mm. Losses: VFD, both supplies, four drives, contactors. Closed and with an inlet and an outlet; print the opening and air flow needed for 40 °C at a stated shed temperature. The audit's 26 K and 46 K have no working in the repo, so do not tune to them.

## 5. Wires (2.5)
Counted today in `docs/v6-cable-runs.csv`: 53 runs, 43 of them wires. **It fails as it is:** there is no column for length, pin or wire size; no start for C01, C09, C30, C32, C40, C41; no end for C08, C21, C31, C60, C61, C64; positions are from the old cabinet, before D-476. Make `docs/v6-wire-list.csv` (one row per core: from, to, pin, size, colour, length, parts line) from `docs/v6-cable-schedule.md` lines 32 to 77 and its "Lengths from the model", and `tools/twin/wires.py` to check it: both ends, pin used once, size enough for the breaker or fuse, length within what is bought. Already known to be in no parts line: C11 (48 V), C54 (step and direction), C21 (brake), C30 (console).

## Plan
Each step ends with its lines in `must-verify.md` updated and a commit. **One session per step:** a session here is at about 70,000 tokens before it opens a file, and the stop is at 130,000.
1. **Safety.** Test first: write the six rules as checks, see "cannot start" fail, then variants A and B, then the wrong ones to prove the check catches them. Give the owner one question with the results.
2. **LinuxCNC,** once the owner has chosen where. Bring failures back; do not change e-stop or brake logic.
3. **Motors:** curve first, weights from the model, then the sum for each axis and both Z motors.
4. **Supply, plug, heat** in MATLAB. Its service must not run while Fusion is needed (port 27182).
5. **Wires.** Last, because the safety fix changes them.
