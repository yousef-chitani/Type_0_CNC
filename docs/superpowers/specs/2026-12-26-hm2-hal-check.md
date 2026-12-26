# `hm2.hal` checked on paper (26 Dec 2026)

**Result: as written, LinuxCNC stops at `hm2.hal` line 22 and does not start. One bracket fix cures it.** With that fix every name, type and signal agrees with the LinuxCNC 2.9.10 source, except two names that only the board can show. The wiring, polarity, step timing and speeds agree. Two faults are not reported on the screen (problems 2 and 3): the machine still goes off, but LinuxCNC does not notice.

Nothing in the HAL or INI files was changed: the owner approves these lines first.

70 hostmot2 names are used: **68 confirmed, 2 not confirmed, 0 wrong.** The way the names are written is wrong on 70 lines.

Read: LinuxCNC branch 2.9 (`VERSION` 2.9.10), `src/hal/drivers/mesa-hostmot2/` unless another folder is given; the Mesa 7I76EU manual (the copy from an earlier session). Repeat checks 1 and 2: `python -X utf8 tools/twin/hm2_names.py --list`.

## Problems, worst first

| # | Severity | Where | What is wrong | Fix |
|---|---|---|---|---|
| 1 | **LinuxCNC does not start** | `hm2.hal`, 70 lines, first is 22 | In `[HOSTMOT2]BOARD.0.watchdog...` halcmd takes the dots as part of the INI name (`src/hal/utils/halcmd.c:729`, 786) and looks for an entry called `BOARD.0.watchdog.timeout_ns`. There is none, so it stops with an error (`halcmd.c:801-805`, 842-853). The manual allows the form without brackets only before a space or line end (`halcmd.1:399-401`). LinuxCNC's own sample uses brackets | Everywhere in `hm2.hal`: `[HOSTMOT2]BOARD.` becomes `[HOSTMOT2](BOARD).` Make the same change in `tools/twin/safety_circuit.py:48`: it looks for the old text and stops without it (tried on a copy) |
| 2 | **High: fault not reported** | `hm2.hal:113`, `machine.hal:6` | **Dead network link.** After 5 lost packets in a row the driver sets `io_error` (`hm2_eth.c:871-885`; limit 10, step 2: 1532, 1540) and stops reading (`hostmot2.c:82`, 101). `has_bit` is then never read (`watchdog.c:38`), so `board-fault` stays off. IN3 stays "power OK". The board drops its outputs and the mains goes off, but the screen still shows the machine on | Lines A below |
| 3 | Medium: fault not reported | `hm2.hal`, no line for it | **Field I/O dead, link alive** (for example fuse F1 blown). After about 20 failed cycles the driver stops the port (`sserial.c:1716-1738`) and the inputs keep their last value (`sserial.c:2081`): IN3 "OK", alarms "healthy" | Lines B below. Can wait until after the first power-on |
| 4 | Medium: may stop the start | `hm2.hal:122-123` | `source` and `sink` are read from the card itself (`sserial.c:422-427`), so the source cannot confirm them. The manual prints them in capitals in its table and in small letters in its text. Sourcing is already the default if they are not set (manual, "Output modes") | If the first start says one does not exist: put `#` before both lines. The outputs still source |
| 5 | Low | `hm2.hal:21`, `docs/linuxcnc.md` section 3 | "Outputs go off after 5 ms" is true for the step pulses only. The field outputs (enable, brake, pump, PC alive) have their own watchdog: **50 ms** by default (manual, "Field I/O watchdog and faults") | Comment: `# Step pulses stop 5 ms after the PC stops talking; the field outputs go off after about 50 ms` |
| 6 | Low | `hm2.hal`, missing | The DPLL is not used. The manual says to turn it on, above all with Ethernet (`hostmot2.9`, "dpll" and "stepgen.timer-number"). At 33 mm/s it hardly matters | Lines C below, only after `--readhmid` lists a DPLL: without one the pins do not exist (`stepgen.c:858`) |
| 7 | Low | `type0.ini:61` | `0XXX`: only a small `x` counts (`hostmot2.c:495`), so the capitals are ignored and all channels stay on. Harmless: empty channels are dropped (`sserial.c:753-761`) | `sserial_port_0=0xxx` |
| 8 | Low | `hm2.hal:27` | `write` is fourth in the thread, not last, so `machine.hal`'s outputs leave 1 ms later. The file says so and it is harmless | None needed |
| 9 | Low | `docs/linuxcnc.md` section 6 | After a watchdog trip `has_bit` stays on until it is cleared, so e-stop reset does nothing | Add to the bench steps: restart LinuxCNC, or `halcmd sets board-fault 0` |

**Lines A (dead link):**
```
hm2.hal, after line 113:    net link-lost        <= hm2_[HOSTMOT2](BOARD).0.packet-error-exceeded
machine.hal line 6:         loadrt logic names=fault-or,xy-homing personality=0x209,0x203
machine.hal, after line 53: net link-lost        => fault-or.in-08
```
`packet-error-exceeded` stays on until someone clears `io_error` or restarts. The simulator needs no change to run (the signal reads 0 there); `sets link-lost 1` then tests it.

**Lines B (field I/O dead),** in `machine.hal`, with personality `0x20a` instead of `0x209`. Not tried:
```
loadrt conv_u32_float names=field-faults
loadrt comp names=field-bad
addf field-faults servo-thread
addf field-bad    servo-thread
setp field-bad.in0 100
net field-fault-count => field-faults.in
net field-fault-level field-faults.out => field-bad.in1
net field-dead        field-bad.out    => fault-or.in-09
```
and in `hm2.hal`: `net field-fault-count <= hm2_[HOSTMOT2](BOARD).0.sserial.port-0.fault-count`. The count goes up 10 per failed cycle and stops the port at 200 (`sserial.c:922-924`).

**Lines C (DPLL),** in `hm2.hal` after line 22:
```
setp hm2_[HOSTMOT2](BOARD).0.dpll.01.timer-us     -100
setp hm2_[HOSTMOT2](BOARD).0.stepgen.timer-number 1
```

**Why the simulator did not find problem 1:** it replaces `hm2.hal`, and `tools/twin/hal_sim.py:37` fills in INI names without counting the dot, so it is kinder than LinuxCNC.

## Confirmed

| What | Source |
|---|---|
| Board name `hm2_7i76e.0` for a 7I76EU (LinuxCNC 2.9.1 or newer; 2.9.0 does not know the board) | `hm2_eth.c:1171-1174`, 1487 |
| Functions `read`, `write` | `hostmot2.c:1694`, 1702 |
| `watchdog.has_bit` (bit, in/out), `watchdog.timeout_ns` (u32) | `watchdog.c:140`, 154 |
| `stepgen.00` to `.03`: `position-cmd`, `position-fb`, `enable`, `control-type` (pins) | `stepgen.c:883-931` |
| same: `position-scale`, `maxvel`, `maxaccel`, `steplen`, `stepspace`, `dirsetup`, `dirhold`, `step_type` (parameters; underscore in `step_type` is right) | `stepgen.c:1042-1098` |
| `7i76.0.0.input-00` to `-17` and `-not`, `output-00` to `-03`, `output-00-invert` | `sserial.c:996-1001`, 1166-1197; `sserial.9:213-230` |
| Quotes round the IP address and `config=` are removed; all words in `config=` are known | `src/rtapi/uspace_rtapi_app.cc:215-222`; `hostmot2.c:417-549` |

- **Nets:** 67 signals, each with one writer, types agree, both ends exist. 29 functions, each in the thread once, `read` first. No part is loaded twice.
- **Watchdog 5 ms** is the driver's default (`watchdog.c:172`) and 5 times the 1 ms cycle. The `packet-error` settings are left at their defaults (80 % read timeout, limit 10), which suit 1 ms.
- **Pin map, wire list and HAL agree** on all 15 field pins in use:

| Signal | HAL | Terminal | Wire comes from / goes to |
|---|---|---|---|
| home X, Y1, Z, Y2 | IN0, 1, 2, 15, `-not` | TB6-1, 2, 3, 16 | C56, C57, C59, C58 |
| alarm X, Y1, Z, Y2 | IN4, 5, 6, 16, `-not` | TB6-5, 6, 7, TB5-1 | ALM- of each drive |
| power OK, flow, both dropped out | IN3, 7, 17 | TB6-4, 8, TB5-2 | K2-64, flow switch, K2-22 |
| enable (inverted), brake, pump, PC alive | OUT0, 1, 2, 3 | TB6-17, 18, 19, 20 | ENA+, K1-53, pump relay, K3 |

- **Polarity:** sensors and alarms that are on when all is well give false through `-not`; a broken wire gives true (D-515). OUT0 is off when the drives must hold. The terminals match the manual's TB2, TB5 and TB6 tables.
- **Step timing:** pulse 5 µs (drive needs 2.5), direction 10 µs before the step (needs 5): twice the CL57T V3.0 figures in `electrical.md`. No figure for direction hold is in the repo.
- **Speeds:**

| | X, Y1, Y2 | Z |
|---|---|---|
| Steps per mm | 320 | 400 |
| Step rate at `MAX_VELOCITY` 33.3 | 10.7 kHz | 13.3 kHz |
| Step rate at `STEPGEN_MAX_VEL` 41.7 | 13.3 kHz | 16.7 kHz |
| Limit from the 5 + 5 µs timing: 100 kHz | 312 mm/s | 250 mm/s |

  Step generator headroom over the joint limits: 25 % in speed (41.7 / 33.3) and in acceleration (250 / 200).

## Only the board can show
1. The names `source` and `sink`: `halcmd show param hm2_7i76e.0.7i76.0.0`.
2. Firmware contents: `mesaflash --device ether --addr 192.168.1.121 --readhmid`: at least 4 StepGens on the TB2 pins, a watchdog, the field I/O port, a DPLL or not.
3. That the field I/O answers as `7i76` on port 0, channel 0.
4. V4.1 drives: enable and alarm polarity, step timing, motor directions.
5. Packet loss and read time on the real PC; what the screen does when the network cable is pulled (test of lines A: expect e-stop) and when F1 is pulled (lines B).

## Left out
- `spindle.hal` was checked against the `hy_vfd` driver it loads, not `hy_gt_vfd` (task 19).
- The wrong travel limits in `type0.ini` are task 19 too.
- No fix has been run in LinuxCNC itself. Fix 1 and lines A were put in a copy: `hm2_names.py` finds 0 problems and `safety_circuit.py` still passes. Lines B and C were only read against the source.
