# LinuxCNC simulator test, 25 and 26 December 2026

**Latest result (26 Dec, safety fixes of commit `29101f3`): LinuxCNC loads, and 43 of 49 checks pass, the same in three runs out of three. The 6 failures come from two faults in `machine.hal`.** With the 10 lines below in a scratch copy, **49 of 49 pass, three times**. The weld check, the 5 mm e-stop and the homing guard do their job (D-515 to D-517).

Full output: `linuxcnc/type0/sim/test-output-2026-12-25.txt`, part 1 (letters below are its sections). `sim/make_sim_ini.py` changes nothing.

## What must change in `machine.hal` (not changed here; tried in a copy, sections L and Q)

**Fault 1: once the homing guard trips, the machine cannot be switched on again until LinuxCNC is restarted** (5 failures; 4 of them are checks that could not run after it). LinuxCNC leaves `joint.0.homing` on after the switch-off, so the guard holds itself on. Nothing moves, so it fails on the safe side, but homing X before Z by mistake is enough to cause it (section M2). *Fix:* let the guard act only while the machine is on.

**Fault 2: after an e-stop while an axis is homing, the axes homed before it still count as homed** (1 failure). LinuxCNC says "Cannot unhome while homing" and skips `VOLATILE_HOME` for all joints. Proved: e-stop while Y homes, home only Y again, and a G0 is accepted with X and Z never homed again. "Home All" is safe, it homes everything, Z first. *Fix:* un-home all joints at every switch-on.

```
loadrt and2 names=spindle-run-ok,flow-block,vfd-comm-bad,home-block,home-block-on     # was: without home-block-on
loadrt oneshot names=unhome-pulse                                                     # new
addf home-block-on       servo-thread                                                 # new, before homing-allowed
addf unhome-pulse        servo-thread                                                 # new, after homing-allowed
# replace "net homing-blocked   home-block.out => homing-allowed.in" with:
net homing-blocked   home-block.out => home-block-on.in0
net machine-is-on    => home-block-on.in1
net homing-cut       home-block-on.out => homing-allowed.in
# after "net motion-allowed ...":
setp unhome-pulse.width 0.3
net machine-is-on    => unhome-pulse.in
net unhome-all       unhome-pulse.out => halui.joint.0.unhome halui.joint.1.unhome halui.joint.2.unhome halui.joint.3.unhome
```

## The three questions (1 kHz traces, sections M to O)

| Question | Answer |
|---|---|
| a. Z sensor stuck "on target", Z low, Home All: does anything move? | **No.** X, Y1, Z and Y2 all moved 0.0000 mm. Z refuses, X asks to start, and the guard switches the machine off 1 ms later. |
| b. The same without the `motion.enable` guard? | **Yes: X moved 30 mm and Y 20 mm** with Z still low. The guard is needed. |
| c. A Y sensor stuck: how far apart do Y1 and Y2 end? | **5.6 to 6.0 mm** if it never trips, **6.3 to 6.7 mm** if it always reads "on target" (broken wire). Y1 or Y2 makes no difference (12 runs). The most seen, starting 1 mm apart, is 7.0 mm. It passes 5 mm because LinuxCNC takes up to 0.1 s to act. Reset is then refused, as meant. |

## Results (three runs, all the same)

| Checks | Files as they are | With the lines above |
|---|---|---|
| E-stop chain, PC alive (**and off with a welded contactor, new**), drive enable, brake, pump: 8 | 8 pass | 8 pass |
| **E-stop while X is homing: nothing counts as homed (new)**: 1 | **fail** | pass |
| Homing: positions, Y1 and Y2 each on its own switch, gantry square: 6 | 6 pass | 6 pass |
| Moves, soft limit, spindle, coolant, drive alarms, VFD link: 19 | 19 pass | 19 pass |
| E-stop during a move: stops, not homed, G0 refused: 5 | 5 pass | 5 pass |
| Homing after it: Z only up, X and Y wait, G0 runs again: 3 | 3 pass | 3 pass |
| Broken Z sensor: fault set, nothing moves: 2 | 2 pass | 2 pass |
| **Machine switches on again after that (new)**: 1 | **fail** | pass |
| X alone and Y alone refuse while Z is not home: 2 | **not run** (machine stays off) | 2 pass |
| Stuck Y2 sensor: e-stop within 8 mm, no reset: 2 | **not run** (machine stays off) | 2 pass |

**The checks can fail** (section R, one thing taken out at a time from the copy that passes 49): `VOLATILE_HOME` out: 4 fail. `HOME_IS_SHARED` out: 1 fails, Z drove 39 mm **down**. 5 mm check out: 2 fail, Y1 and Y2 ended 180 mm apart. Guard out: 3 fail. Weld check disabled: 1 fails.

**Mistakes fixed in `sim/`:** the "broken sensor" of the new checks was really a sensor that never trips (a negative `home-pos` turns the simulated switch round), so `sim_hw.hal` now has `stuck-on-*` and `stuck-clear-*` signals, and `in17-wrong` for a welded contactor. The Y2 check ran out of time before Y moved. "X alone does not home" passed only because the machine was off; such checks now fail as NOT RUN.

## What the simulator cannot show

- **`hm2.hal` is not loaded.** The inverted home and alarm inputs, IN15 to IN17, OUT3, the inverted enable output, the pin names and the watchdog are **not tested**.
- **Steps per mm are not used**, so Z at 400 steps/mm is **not tested**. Measure it on the bench.
- Simulated motors follow perfectly: no stall, lost steps, wrong direction, racking force or Z drop.
- The real VFD (`spindle.hal`), the contactors, the relay on OUT3, the brake and real-time timing are not covered.
- The travel limits (570 x 250 x 150) are still the old machine's (task 19).

## How it was run

LinuxCNC **2.9.10** (`linuxcnc-uspace 1:2.9.10` from linuxcnc.org), Debian 12.15 in a Docker container, no real-time kernel, a fresh LinuxCNC start for each run (2 to 2.5 minutes).

```
# as root, in "docker run -it --privileged debian:12" (lcnc.asc = key 3CB9FD148F374FEF from keyserver.ubuntu.com)
cp lcnc.asc /usr/share/keyrings/linuxcnc-old.asc
echo "deb [arch=amd64 signed-by=/usr/share/keyrings/linuxcnc-old.asc] https://www.linuxcnc.org/ bookworm base 2.9-uspace" > /etc/apt/sources.list.d/linuxcnc.list
apt-get update && apt-get install -y linuxcnc-uspace xvfb xauth procps x11-utils imagemagick
# as a normal user, in a copy of linuxcnc/type0
python3 sim/make_sim_ini.py
Xvfb :99 -screen 0 1280x1024x24 +extension GLX &
export DISPLAY=:99
linuxcnc type0_sim.ini &
python3 -u sim/test_sim.py
```
`apt` also needed this cloud machine's proxy and certificate settings. Elsewhere, install `ca-certificates` first instead (not tried here).

**25 Dec 2026, before the safety fixes:** 33 of 33 passed, three times (the older 26-check test too). It found the two risks behind D-516 and D-517, and that Y1 and Y2 cannot be jogged before homing. For the direction check on the bench (belts off), set `HOME_SEQUENCE = 2` on joints 1 and 3, then put `-2` back (tried). Output: part 2.
