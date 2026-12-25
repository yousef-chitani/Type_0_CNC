# LinuxCNC simulator test, 25 December 2026

**Result: the 4-joint setup works in the simulator. 33 of 33 checks pass, in three runs out of three.** The test as it was (26 checks) also passed 26 of 26, three times. No check failed, so `type0.ini` and `machine.hal` were not changed. Extra trials found **two risks and one snag** that the old test did not look for (below). This settles line 1.3 of `must-verify.md` as far as a simulator can.

Changed: only `sim/test_sim.py` (7 new checks, and check 12 now also looks at Y). Full output: `linuxcnc/type0/sim/test-output-2026-12-25.txt`.

## What was run

LinuxCNC **2.9.10** (package `linuxcnc-uspace 1:2.9.10` from linuxcnc.org), Debian 12.15 in a Docker container, no real-time kernel. Each run was a fresh start of LinuxCNC.

```
# as root, in "docker run -it --privileged debian:12" (lcnc.asc = key 3CB9FD148F374FEF from keyserver.ubuntu.com)
cp lcnc.asc /usr/share/keyrings/linuxcnc-old.asc
echo "deb [arch=amd64 signed-by=/usr/share/keyrings/linuxcnc-old.asc] https://www.linuxcnc.org/ bookworm base 2.9-uspace" > /etc/apt/sources.list.d/linuxcnc.list
apt-get update && apt-get install -y linuxcnc-uspace xvfb xauth procps x11-utils imagemagick
# as a normal user, in a copy of linuxcnc/type0
python3 sim/make_sim_ini.py          # type0_sim.ini came out identical, byte for byte
Xvfb :99 -screen 0 1280x1024x24 +extension GLX &
export DISPLAY=:99
linuxcnc type0_sim.ini &
python3 -u sim/test_sim.py
```
`apt` also needed this cloud machine's proxy and certificate settings. Elsewhere, install `ca-certificates` first instead (not tried here).

## Results (runs 1 / 2 / 3)

| Checks | Run 1 | Run 2 | Run 3 |
|---|---|---|---|
| 1 no enable without machine power | pass | pass | pass |
| 2 machine turns on; 3 drives enabled; 4 Z brake released after the delay; 5 pump on | all pass | all pass | all pass |
| 6 all joints homed; 7 at X565 Y245 Z-2; 8 Y1 and Y2 level (245.000 / 245.000) | all pass | all pass | all pass |
| **9 new:** Y1 homed on its own switch (switch 14.900, found 14.900) | pass | pass | pass |
| **10 new:** Y2 homed on its own switch (switch 15.900, found 15.900) | pass | pass | pass |
| **11 new:** Y2 motor ends 1.000 mm past Y1, so the gantry is pulled square | pass | pass | pass |
| 12 G0 to X100 Y100 Z-50; 13 move past X570 refused | all pass | all pass | all pass |
| 14 spindle runs with flow; 15 at speed; 16 feed move runs | all pass | all pass | all pass |
| 17 flow lost: spindle stops; 18 feed held; 19 e-stop after 5 s; 20 brake on; 21 drives off | all pass | all pass | all pass |
| 22 machine back on; 23 Y1 alarm e-stops; 24 reset; 25 Y2 alarm e-stops; 26 reset | all pass | all pass | all pass |
| 27 VFD link lost, spindle on: e-stop; 28 back on; 29 link lost, spindle off: no e-stop | all pass | all pass | all pass |
| **30 new:** e-stop during a move stops it on the way (X400 asked, stopped at X...) | pass, 124.1 | pass, 124.3 | pass, 124.2 |
| **31, 32 new:** axes still count as homed in e-stop, and after reset | all pass | all pass | all pass |
| **33 new:** a G0 then runs without homing again | pass | pass | pass |

Checks 31 to 33 record what LinuxCNC does today. A pass there does **not** mean it is safe: see risk 2. The new checks can fail: with Y2 wired to Y1's switch on purpose, 10 and 11 failed. A 1 kHz recording also showed both Y motors starting the final move within 5 ms of each other.

## What needs a decision (nothing was changed)

1. **Risk: one bad Y home sensor racks the gantry.** With Y2's switch stuck either way, Y1 stopped at its switch and Y2 drove on for **500 mm** (twice the Y travel) at 10 mm/s. LinuxCNC gave no e-stop. An unplugged sensor or broken wire does this too, because it reads "on target". On the machine, only the drive's own stall alarm is left to stop it. *Suggested fix in `machine.hal`:* e-stop when the Y1 and Y2 commands differ by more than 5 mm. Tried in a copy: Y2 stopped about 6 mm apart, and all 33 checks still pass. The tested lines are in the output file, part G (rename the two signals to match `hm2.hal`). After such a trip, square the gantry by hand and restart LinuxCNC. Until this is in, check that both Y sensors switch before every homing.
2. **Risk: after an e-stop the axes still count as homed** (the audit was right). An e-stop cuts motor power, and `hm2.hal` reports the steps sent, not where the motor is. So the position can be wrong, or Y1 and Y2 out of square, and LinuxCNC will still accept a G0. *Suggested fix in `type0.ini`:* `VOLATILE_HOME = 1` in all four `[JOINT_n]` sections. Tried in a copy: the e-stop cleared "homed", the G0 was refused, and homing again worked. The cost is homing after every e-stop. Five checks then fail because they expect today's behaviour; the comment in section 9 of the test says what to change.
3. **Snag: Y1 and Y2 cannot be jogged before homing.** LinuxCNC says "Cannot jog joint 1 because home_sequence is synchronized (-2)". So the direction check "on the first jog" in `type0.ini` cannot be done for Y1 and Y2 as written. *Way round, tried:* for that bench check only (belts off), set `HOME_SEQUENCE = 2` on joints 1 and 3, then put `-2` back.

Out of date now: "NOT YET RUN" in `type0.ini` `[KINS]`, and "has not been run" in `linuxcnc.md` section 4.

## What the simulator cannot show

- **`hm2.hal` is not loaded.** So the four inverted home inputs, the Y2 inputs (IN15, IN16), the pin names, the fourth step channel and the watchdog are **not tested**.
- **Steps per mm are not used**, so Z at 400 steps/mm is **not tested**. Measure it on the bench.
- Simulated motors follow perfectly: no stall, lost steps, wrong direction, racking force or Z drop.
- The real VFD (`spindle.hal`), the hardwired e-stop chain, the brake and real-time timing are not covered.
- The travel limits (570 x 250 x 150) are still the old machine's (task 19).
