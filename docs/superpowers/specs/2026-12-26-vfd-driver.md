# Spindle drive: which LinuxCNC driver, and the exact change (task 19)

**Result: use `hy_gt_vfd`; `hy_vfd` cannot talk to this drive.** `S02` is a Huanyang **GT-2R2G-2** (`docs/bom.csv`; manual p. 4). It speaks standard Modbus RTU: command 1000H, frequency 2000H, status 3000H on, fault 5000H (manual p. 85 to 87), the addresses `hy_gt_vfd.c` uses (lines 188, 224, 557 to 606). `hy_vfd` uses Huanyang's own function codes (`hy_comm.h` 63 to 67). Not run; no HAL or INI file is changed.

**Three traps:** the new driver has no "link OK" pin, still says "at speed" after the link drops, and has no reverse. The lines below deal with all three.

Sources: LinuxCNC 2.9 `hy_gt_vfd.c` (line numbers) and its man page; [GT manual](https://buildbotics.com/upload/vfd/Huanyang-GT-manual.pdf) (printed pages; another firm's copy: compare with the one in the box).

## Pins (`hy_gt_vfd.` in front; no parameters)

| Now (`vfd.`) | New |
|---|---|
| `speed-command`, `spindle-on` | `speed-cmd` (float in, rpm, 528), `spindle-on` (bit in, 537) |
| `spindle-forward`, `-reverse`, `enable`, `spindle-at-speed-tolerance` | none: always forward (189), fixed 2 % (627) |
| `spindle-speed-fb`, `spindle-at-speed` | `speed-fb` (float out, rpm, 573), `at-speed` (bit out, 534) |
| `hycomm-ok` | none: made from `modbus-errors` (u32 out, 540) |
| `OutA`; not used | `output-current` (float out, 569); `fault-info` (float out, 606; 0 = none) |

Not needed: `period-seconds` (float in, 525); float out `freq-cmd` 531, `freq-fb` 557, `dc-bus-voltage` 561, `output-voltage` 565, `output-power` 578, `input-terminal` 582, `output-terminal` 586, `AI1` 590, `AI2` 594, `HDI-frequency` 598, `external-counter` 602. `machine.hal` and `postgui.hal` use only signals, all kept: no change.

## Replacement lines

`spindle.hal`, all below the header (rewrite the header too: its PD settings are for the other drive):

```
loadusr -Wn hy_gt_vfd hy_gt_vfd -d [TYPE0]VFD_PORT -r [TYPE0]VFD_BAUD -p none -s 1 -t [TYPE0]VFD_ADDRESS -S [TYPE0]VFD_MOTOR_RPM -F [TYPE0]VFD_MAX_HZ -f [TYPE0]VFD_MIN_HZ

loadrt conv_u32_float names=vfd-err-count
loadrt ddt   names=vfd-err-rate
loadrt comp  names=vfd-err-new,vfd-faulted
loadrt edge  names=vfd-err-hold
loadrt lut5  names=vfd-link-ok,vfd-run-ok,vfd-at-speed-ok
loadrt scale names=spindle-rps
addf vfd-err-count   servo-thread
addf vfd-err-rate    servo-thread
addf vfd-err-new     servo-thread
addf vfd-err-hold    servo-thread
addf vfd-faulted     servo-thread
addf vfd-link-ok     servo-thread
addf vfd-run-ok      servo-thread
addf vfd-at-speed-ok servo-thread
addf spindle-rps     servo-thread

# Link OK = no new Modbus error for 0.25 s, and no drive fault. Keep in0 at 0.5: at 0 "comp" sticks on.
net vfd-errors   hy_gt_vfd.modbus-errors => vfd-err-count.in
net vfd-errors-f vfd-err-count.out => vfd-err-rate.in
net vfd-err-rise vfd-err-rate.out  => vfd-err-new.in1
setp vfd-err-new.in0 0.5
net vfd-err-tick vfd-err-new.out   => vfd-err-hold.in
setp vfd-err-hold.in-edge FALSE
setp vfd-err-hold.out-width-ns 250000000
net vfd-fault-code hy_gt_vfd.fault-info => vfd-faulted.in1
setp vfd-faulted.in0 0.5
net vfd-quiet    vfd-err-hold.out-invert => vfd-link-ok.in-0
net vfd-fault    vfd-faulted.out         => vfd-link-ok.in-1
setp vfd-link-ok.function 0x2
net vfd-comm-ok  vfd-link-ok.out

# Run only forward (M4 must not start it forwards) and only with coolant flow (machine.hal)
net spindle-speed-cmd spindle.0.speed-out-abs => hy_gt_vfd.speed-cmd
net spindle-fwd  spindle.0.forward => vfd-run-ok.in-0
net spindle-run  => vfd-run-ok.in-1
setp vfd-run-ok.function 0x8
net vfd-run      vfd-run-ok.out => hy_gt_vfd.spindle-on

setp spindle-rps.gain 0.0166667
net spindle-rpm      hy_gt_vfd.speed-fb => spindle-rps.in
net spindle-speed-fb spindle-rps.out    => spindle.0.speed-in
net vfd-at-speed     hy_gt_vfd.at-speed => vfd-at-speed-ok.in-0
net vfd-comm-ok      => vfd-at-speed-ok.in-1
setp vfd-at-speed-ok.function 0x8
net spindle-at-speed vfd-at-speed-ok.out => spindle.0.at-speed
net spindle-amps     hy_gt_vfd.output-current
```

- `type0.ini` `[TYPE0]`: `VFD_BAUD = 38400`, `VFD_ADDRESS = 1`, new `VFD_MOTOR_RPM = 24000`, `VFD_MAX_HZ = 400`, `VFD_MIN_HZ = 100` (D-417). Keep `MIN_FORWARD_VELOCITY = 6000`: the driver checks `-f` but never applies it.
- `shutdown.hal`: delete `setp vfd.enable 0`. The driver sends "stop" when it closes (line 641).
- Then `sim/make_sim_ini.py` and `sim/test_sim.py`. The simulator does not load `spindle.hal`: its first real test is the bench.

## When the serial link drops

- **Driver:** 6 tries per message, 16 ms each (lines 40, 481), counts errors, carries on for ever, stops nothing. `speed-fb` and `at-speed` freeze (249, 627). It never reopens the port: after a USB unplug, restart LinuxCNC. LinuxCNC starts with the drive off (281), not with the adapter missing (500 to 503).
- **Drive as delivered:** PC.05 = 1, "omit the error and continue to run" (p. 76). **The spindle keeps turning and LinuxCNC cannot stop it**; only the e-stop button cuts its mains.
- **With these lines and settings:** link red in about 0.15 s, LinuxCNC e-stop and axes stopped at about 2 s (`VFD_COMM_FAULT_DELAY`, kept), spindle told to stop by the drive at 4 s (PC.04). Keep PC.04 the longer: the axes must stop before the tool does.
- **Not covered:** if the driver program itself dies, the count freezes and the link looks good. The drive still stops the spindle at 4 s, but the axes go on feeding.

## Keypad settings (manual page)

| Set | To |
|---|---|
| P0.03, then P0.04, P0.05 (29, 30) | 400, 400, 100 Hz |
| P0.01 (28), P0.02 (29), P0.07 (30, 31) | 2, 2, 7: run and speed from serial, up/down keys off |
| P2.01 to P2.05 (39) | 2.2 kW, 400 Hz, 24,000 rpm, 220 V, **6.0 A** (values: `electrical.md` section 6) |
| PC.00, PC.01, PC.02 (74, 75) | 1, 5, 0: address 1, 38,400 baud, 8N1 |
| PC.03 (75) | 1 ms (the driver's man page asks for it) |
| **PC.04, PC.05** (75, 76) | **4.0 s, 2**: stop by P1.06, no alarm |
| P1.06 (36), P1.12 (38) | 0, 0: slow down to stop; run at the lower limit |

From the manual that comes with the drive: ramp times (P0.11, P0.12), V/F or vector mode (P0.00), and the RS-485 jumpers (this copy: J7, and J17, J18 for the end resistor, p. 18). The man page says one GT could not talk until its "SW1" wires were re-soldered.

## Bench test, in order

1. **Mains off, motor wires off U, V, W.** The label must say GT-2R2G-2; if it says HY, stop. Check the jumpers, wire 485+ and 485-. Power on, enter the settings, read each back.
2. Start LinuxCNC, spindle off. `halcmd show pin hy_gt_vfd`: `fault-info` 0, `modbus-errors` still for 5 minutes. If it climbs, swap the two wires, then set the USB adapter's `latency_timer` to 1 ms (its Linux driver can fall back to 16 ms, this driver's whole time limit).
3. Coolant flow on. `M3 S6000`: `freq-fb` 100. `S24000`: 400. `M4`: must not start. If the drive trips on SPO, output phase loss (p. 71, 78), it wants the motor: repeat after step 5.
4. `M3 S6000`, pull the USB plug: red at once, e-stop at 2 s, drive output off after 4 s. If SPO prevents this, do it first in step 5, at 6,000 rpm.
5. Mains off, CHARGE light out, fit the motor: no tool, spindle clamped, coolant on. `M3 S6000`: check the direction; if wrong, mains off and swap two motor wires. Repeat step 4, then press the e-stop button.
6. Step up to 24,000 rpm. Check `speed-fb` with a tachometer and `output-current` with a clamp meter: the manual gives no unit for 3004H (p. 86), the driver assumes whole amps.
