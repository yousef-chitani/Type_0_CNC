# Task 19: LinuxCNC config after the bench tests

**Start:** branch `claude/hopeful-sagan-28twty`. Read `docs/tasks/README.md` (rules, 1 page), then only the files listed below. Do not read the whole repo.

**Who:** Opus 5.5 is fine
**Depends on:** owner's bench results (build weeks 3–6)

## Read
- docs/linuxcnc.md section 6
- linuxcnc/type0/
- docs/electrical.md section 5

## Do
1. Apply the measured ENA and ALM polarity, VFD parameters and minimum spindle rpm. Re-run `linuxcnc/type0/sim/test_sim.py` (26 checks). Do not change the e-stop chain or brake logic: report instead.
   **Before the first homing, check that `home-x`, `home-y`, `home-z` and `home-y2` all read false** (sensors are normally closed, D-448; a true signal sends Z down).
   **Written 25 Dec 2026 (D-496), not run:** Z `SCALE` 400, the four home inputs inverted, and all of point 2 except the travel and the measured `HOME_OFFSET`. X is sequence 1 and the Y pair is **-2**, not -1: with -1, X would be tied into the Y pair's final move (LinuxCNC manual, HOME_SEQUENCE).
   **Still to do here:** `spindle.hal` needs the `hy_gt_vfd` driver for the GT drive (D-417); `VOLATILE_HOME = 1` on every joint; the "both dropped out" weld check (D-494) as an input.
2. **Second Y motor (D-137, D-284, D-285).** The config was the old 3-joint machine. Change it to 4 joints, keeping Z as joint 2 so the brake and homing nets barely move:
   - `type0.ini`: `[KINS] KINEMATICS = trivkins coordinates=XYZY kinstype=BOTH`, `JOINTS = 4`; `[TRAJ] COORDINATES = XYZY`; add `[JOINT_3]` (Y2) as a copy of `[JOINT_1]`. Joint 0 X, 1 Y1, 2 Z, 3 Y2.
   - Homing: `HOME_SEQUENCE = -1` on `[JOINT_1]` and `[JOINT_3]` (negative = the two Y joints home together and square the gantry), X stays 1, Z stays 0. Each Y joint gets its own `HOME_OFFSET`, measured when the gantry is squared on the machine.
   - Travel: replace the old X 570, Y 250, Z 150. Not the `Type_0_v3` figures: V6 is X -225 to 225 (D-450, stop 6 to 8 short of the riser) and Z 220 (D-388); Y from a measured V6 sweep. Ask the owner where machine zero goes.
   - `hm2.hal`: stepgen.03 (TB2 channel 3) to joint.3; `home-y2` from `input-15`; `alarm-y2` from the TB5 input 16 pin (check the name with `halcmd show pin`).
   - `machine.hal`: `net home-y2 => joint.3.home-sw-in`; `fault-or` gets a 7th input (`personality=0x207`), `alarm-y2 => fault-or.in-06`.
   - `panel.xml`: a Y2 drive alarm LED.
   - Simulator: `sim/sim_hw.hal` gets `sim-home-y2`, joint 3 position loopback and `alarm-y2`; run `sim/make_sim_ini.py`; `sim/test_sim.py` checks `s.homed[:4]`, adds a Y2 alarm e-stop check and a check that joint 3 follows joint 1.
   - The ATC wheel (Phase 2) later goes on step/dir channel 4 on TB3 (D-137).

## Done when
The simulator test passes (with the new Y2 checks); every changed value cites the owner's measurement.
