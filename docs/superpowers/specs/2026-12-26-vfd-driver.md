# Spindle drive: which LinuxCNC driver, and the exact change (task 19)

**Result: use `hy_gt_vfd`. `hy_vfd` cannot talk to this drive.** `S02` is a Huanyang **GT-2R2G-2** (`docs/bom.csv`; manual p. 4). Nothing here has been run, and no HAL or INI file is changed: the owner approves.

- The GT speaks standard Modbus RTU (read 0x03, write 0x06): command at 1000H, frequency at 2000H, status from 3000H, fault at 5000H (manual p. 85 to 87). `hy_gt_vfd.c` uses the same addresses (lines 188, 224, 557 to 606).
- `hy_vfd` uses Huanyang's own function codes (`hy_comm.h` 63 to 67) and PD parameters, which the GT does not have.
- **Three traps:** the new driver has no "link OK" pin, it keeps showing "at speed" after the link drops, and it has no reverse. The lines below deal with all three.

Sources: LinuxCNC branch 2.9, `src/hal/user_comps/hy_gt_vfd.c` ("line" below) and its man page; [GT manual](https://buildbotics.com/upload/vfd/Huanyang-GT-manual.pdf), printed page numbers. It is a copy on another firm's site: check it against the one in the box.

## Pins (all start `hy_gt_vfd.`; no parameters; the name is fixed, line 76)

| Now (`vfd.`) | New | Type, direction, line |
|---|---|---|
| `speed-command` | `speed-cmd` (rpm) | float in, 528 |
| `spindle-on` | `spindle-on` | bit in, 537 |
| `spindle-forward`, `spindle-reverse`, `enable`, `spindle-at-speed-tolerance` | none: always forward (189), 2 % fixed (627) | |
| `spindle-speed-fb` | `speed-fb` (rpm) | float out, 573 |
| `spindle-at-speed` | `at-speed` | bit out, 534 |
| `hycomm-ok` | none: made from `modbus-errors` | u32 out, 540 |
| `OutA` | `output-current` | float out, 569 |
| not used | `fault-info` (0 = no fault) | float out, 606 |

Also there: `period-seconds` (float in, 525, starts at 0.1); float out: `freq-cmd` 531, `freq-fb` 557, `dc-bus-voltage` 561, `output-voltage` 565, `output-power` 578, `input-terminal` 582, `output-terminal` 586, `AI1` 590, `AI2` 594, `HDI-frequency` 598, `external-counter` 602. The man page's `period` and `dc-bus-volts` are wrong names. `machine.hal` and `postgui.hal` use only signals, and every signal they use is kept: no change there.

## Replacement lines

`spindle.hal`, everything below the header comment (rewrite that too: its PD settings are for the other drive):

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

`type0.ini` `[TYPE0]`: `VFD_BAUD = 38400`, `VFD_ADDRESS = 1`, and new `VFD_MOTOR_RPM = 24000`, `VFD_MAX_HZ = 400`, `VFD_MIN_HZ = 100` (D-417); correct the PD comments. Keep `MIN_FORWARD_VELOCITY = 6000`: the driver only checks `-f`, it does not apply it. `shutdown.hal`: delete `setp vfd.enable 0`, that pin is gone; the driver sends "stop" itself when it closes (line 641). Then run `sim/make_sim_ini.py` and `sim/test_sim.py`; the simulator does not load `spindle.hal`, so these lines are first tested on the bench.

## When the serial link drops

- **Driver:** tries each message 6 times, 16 ms each (lines 40, 481), adds to `modbus-errors`, and carries on for ever. It stops nothing. `speed-fb` and `at-speed` keep their last values (lines 249, 627). It never reopens the port: after unplugging the USB, restart LinuxCNC.
- **Drive, factory setting:** PC.04 = 0.0 and PC.05 = 1, "omit the error and continue to run" (p. 76). **The spindle keeps turning and LinuxCNC cannot stop it.** Only the e-stop button cuts its mains.
- **With these lines:** `vfd-comm-ok` goes false in about 0.15 s; after `VFD_COMM_FAULT_DELAY` (2.0 s, kept) LinuxCNC e-stops and the axes stop. With PC.04 = 4.0 the drive then stops the spindle at about 4 s. Keep PC.04 the longer one: the axes must stop before the tool does.
- **Not covered:** if the driver program itself dies, the error count freezes and the link still looks good. The drive stops the spindle after 4 s, but the axes go on feeding.

## Keypad settings

| Set | To | Manual page |
|---|---|---|
| P0.03, then P0.04; P0.05 | 400; 400; 100 Hz | 29, 30 |
| P0.01; P0.02; P0.07 | 2 (serial); 2 (up/down keys off); 7 (serial) | 28; 29; 30, 31 |
| P2.01 to P2.05 | 2.2 kW, 400 Hz, 24,000 rpm, 220 V, **6.0 A** (Jianken sheet, `electrical.md` section 6) | 39 |
| PC.00; PC.01; PC.02 | 1; 5 (38,400); 0 (8N1) | 74 to 75 |
| PC.03 | 1 ms (the driver's man page; factory 5) | 75 |
| **PC.04; PC.05** | **4.0 s; 2** (stop by P1.06, no alarm) | 75, 76 |
| P1.06; P1.12 | 0 (slow down to stop); 0 (run at the lower limit) | 35, 36 |

From the manual that comes with the drive: acceleration and deceleration times (P0.11, P0.12), V/F or vector mode (P0.00), and the RS-485 jumpers: this copy lists J7 "RS485 communication jumper" and J17, J18 for the end resistor (p. 18). The driver's man page says one GT had its "SW1" wires crossed and could not talk until they were re-soldered.

## Bench test, in order

1. **Mains off, motor wires off U, V, W.** Read the label: it must say GT-2R2G-2. If it says HY, stop: this page does not apply. Check the jumpers. Wire 485+ and 485-.
2. Power the drive, enter the settings, read each one back.
3. Start LinuxCNC, spindle off. `halcmd show pin hy_gt_vfd`: `dc-bus-voltage` about 1.4 times the mains voltage, `fault-info` 0. `modbus-errors` must stay still for 5 minutes. If it climbs, swap 485+ and 485-; then set the USB adapter's `latency_timer` to 1 ms (its Linux driver can fall back to 16 ms, the same as this driver's whole time limit).
4. Machine on, coolant flow on, `M3 S6000`: `freq-fb` 100. `S24000`: 400. `M4`: must not start. With no motor the drive may trip on SPO, output phase loss (p. 72, 78): then do this step with the motor.
5. `M3 S6000`, pull the USB plug: "VFD link" goes red, e-stop at about 2 s, the drive's output stops at about 4 s. **Do not fit the motor until this works.** Restart LinuxCNC.
6. Mains off, wait for the CHARGE light to go out, fit the motor. No tool or holder, spindle clamped, coolant running. `M3 S6000`: check the direction. If wrong, mains off and swap two motor wires.
7. Step up to 24,000 rpm. Compare `speed-fb` with a tachometer and `output-current` with a clamp meter: the manual gives no unit for 3004H, and the driver assumes whole amps.
8. Repeat step 5 with the motor at 6,000 rpm, then press the e-stop button at 6,000 rpm.
