# Electrical design: Phase 1 (task 1)

Source for all Mesa details: **7I76EU manual** (owner-supplied PDF). Items marked **CHECK** must be confirmed against the part's own manual before wiring.

> **25 Dec 2026: brought in line with the parts list** (`docs/bom.csv`), except the safety chain, where the open problems are listed at the end of section 2 for the owner. Nothing here has been wired or tested.

## 1. Power distribution

```
13 A plug (fused 13 A; v7: 3 m lead with a 10 A fuse ──► C14 inlet, 10 A, in the back of the bench, D-567) ──► main isolator on the control panel (E34, 4-pole, 63 A; earth is never switched)
   ├─► MCB C16 ──► EMC filter (E09) ──► K1 then K2, poles 1 (L) and 2 (N) (E07) ──► VFD (S02) ──► spindle
   ├─► MCB C6  ──► K1 then K2, pole 3 (L) ──► 48 V PSU S-500-48, set to 43 to 45 V (E04, D-461) ──► 4 × CL57T drives (X, Y1, Y2, Z; D-137, D-284)
   └─► MCB C6  ──► 24 V PSU HDR-150-24 (E05)  [ALWAYS ON: never through the contactors]
                │   ──► cabinet filter fan 230 V (E18)
                └─► pump relay contact (E23) ──► flood coolant pump 230 V (S10)
PC + monitor (E02, E03): own plugs. Spindle cooling pump (S05): sold with a UK plug; run C08 plans a third breaker for it, but E17 has only two C6, both used above.
```

- **24 V rail (always on):** 7I76EU field + logic power, both contactor coils, sensors, Z brake, pump relay coil, flow switch.
- **The 7I76EU field power (VFIELD) must come straight from the PSU.** A fuse is OK. A switch, relay or contactor is not (manual: VFIELD ramp < 10 V/ms).
- **13 A plug note:** a single-phase VFD draws more input current than the spindle's output power suggests. At full spindle power the whole machine draws an estimated 13.5 to 18 A (audit SPINDLE-5), so **the plug can overheat without its fuse blowing.** Set the VFD to 6.0 A (section 6), measure the current while cutting, and fit a 16 A circuit if it stays above about 10 A (D-91).
- 24 V budget (Phase 1): Mesa about 0.1 A, sensors 5 × 15 mA, two contactor coils about 0.1 to 0.25 A each, Z brake 0.19 A (4.5 W), relay coil about 20 mA ⇒ **under 1 A** of the 6.25 A available. Phase 2 solenoids add about 0.6 A.

- **Cable routes (D-508, D-510, long runs in slotted trunking):** power (mains, spindle, motors, earth) enters at the rear and runs along the back of the cabinet; signal goes through the front hood and along the front. Routes and holes: `docs/v6-cable-schedule.md`, "Entry of all the cables".

## 2. Safety chain (hardwired, D-35)

### Two contactors (D-460, D-515): this is the design; simulated, check on the bench before mains
K1 and K2 are the two `E07` contactors, each with one LADN20 block, 2 NO (`E06`, D-494). Their main poles are in series: both must be in.

```
Mains:     L, N ─ K1 poles 1, 2 ─ K2 poles 1, 2 ─ VFD          L ─ K1 pole 3 ─ K2 pole 3 ─ 48 V PSU
PC alive:  Mesa OUT3 ─ K3 coil ─ 0V                 (K3: small relay, same type as E23)
Feed:      +24V (fused) ─ K3 contact 11-14 ─ both channels
Channel 1: feed ─ [E-stop NC-a] ─ [reset NO-a, or K1's own NO 13-14] ─ K1 coil ─ 0V
Channel 2: feed ─ [E-stop NC-b] ─ [reset NO-b, or K2's own NO 13-14] ─ K2 coil ─ 0V
Z brake:   Mesa OUT1 ─ K1 block NO 1 ─ K2 block NO 1 ─ brake coil (TVS E25 across it) ─ 0V
Power OK:  +24V ─ K1 block NO 2 ─ K2 block NO 2 ─ Mesa IN3 "machine power OK" (both in)
Weld check: +24V ─ K1 own NC 21-22 ─ K2 own NC 21-22 ─ Mesa IN17 "both dropped out"
```
- **One e-stop (`E08`, 2 NC), on the console (D-498).**
- **E-stop pressed:** both coils lose power, the drives and the VFD lose mains, and the brake grips. If one contactor has welded, the other still does all of it.
- **PC, Mesa or link dies:** the Mesa's watchdog drops its outputs, K3 opens, both contactors drop, so the mains goes off and the brake grips. It does not come back until reset is pressed.
- **Finding a weld:** OUT3 is on only while exactly one of IN3 ("both in") and IN17 ("both dropped out") is on. With a welded contactor or a broken sensing wire neither or both are on, OUT3 goes off after 0.5 s, and reset cannot bring the mains back. This is a software check, less than a safety relay gives.
- **After a repair:** wait 1 s before pressing reset.
- **To check:** the reset button `E21` really has 2 NO. Settled: OUT3 only carries K3's small coil (one contactor coil is 0.225 A, both would be 0.45 A of the 0.5 A allowed); the console needs 5 of its 6 cores, because e-stop and reset are linked there (D-507: no plug). Never use "both dropped out" inverted as "machine power OK": it reads OK with only one contactor in (D-494).
- Still needed in the VFD: PC.04 and PC.05 set so it stops on lost contact (A3).

**Simulated 25 and 26 Dec 2026 (`tools/twin/safety_circuit.py`, 1,059 runs with the real LinuxCNC files): passes.** Not cured, known limits: a jammed reset button brings the mains back when the e-stop is released (nothing moves until the screen reset); a failed OUT1 frees the brake while the machine is only off on screen; a failed OUT3 or K3 means a dead PC no longer cuts the mains; a broken enable wire leaves the drives holding, unnoticed. The e-stop works in all of these.

**Open problems:**
1. **There is one e-stop, on the console (D-498), and the keyboard hides it from close up** (D-478). Check that it can be seen and reached before the console is built.
2. **The red stop button (`E34`) is in no circuit.** Proposal: leave it out.
3. **The isolator's terminals stay live** and sit in an unsealed bay: it needs an insulating cover (audit ELECTRICS-9).

### Before D-460 (safety relay XPSAC5121, dropped 8 Dec 2026)

```
+24V ─ A1 Schneider XPSAC5121 (E06) A2 ─ 0V
Channel 1: S11 ─ [E-stop 1 NC-a] ─ [E-stop 2 NC-a] ─ S12
Channel 2: S21 ─ [E-stop 1 NC-b] ─ [E-stop 2 NC-b] ─ S22
Reset:     S33 ─ [green reset button NO (E21)] ─ S34
Output 1:  +24V ─ 13 ─ 14 ─ contactor coil A1 (E07, 24 V DC) ─ A2 ─ 0V
Output 2:  Mesa OUT1 (TB6-18) ─ 23 ─ 24 ─ [Z brake coil +] ─ [Z brake coil −] ─ 0V      (D-93)
                                         └── TVS P6KE33CA (E25) across the coil ──┘
Output 3:  33 ─ 34 spare
```
- **XPSAC5121 datasheet (read 2026-11-08):** 3 NO safety outputs plus 1 solid-state signalling output; each relay output 1.5 A at 24 V DC (DC-13), minimum 10 mA at 16 V; response ≤ 100 ms; start type "unmonitored" (don't bridge the reset button). Both loads are well inside the rating (contactor coil about 0.1–0.25 A, brake 0.19 A).
- **CHECK** the terminal names (S11/S12, S21/S22, S33/S34, 13-14, 23-24, 33-34) on the module's label or wiring sheet: the product datasheet doesn't show them. The scheme above is the usual Preventa layout.
- **Z brake hardwired (D-93):** the brake coil is fed from Mesa OUT1 *through* safety output 23-24. It only releases when LinuxCNC asks for it *and* the safety chain is closed. Pressing an e-stop drops the brake directly, at the same moment the contactor drops the drives, whatever the PC is doing. The TVS diode (bidirectional, about 33 V) across the coil absorbs the coil's turn-off spike when the safety contact opens (the Mesa output's own clamps don't help then). A TVS lets the brake grip faster than a plain flyback diode would.
- E-stops (E08, 2 NC each): **one at the front of the bench, one on the cabinet door** (D-91; since D-478 the second one is on the control panel).
- The contactor drops the 48 V PSU (drives lose power) and the VFD supply. At the same moment safety output 23-24 opens and the Z brake engages (it is a power-off brake).
- **Feedback to LinuxCNC:** +24 V ─ contactor aux NO (13-14) ─ Mesa IN3 "machine power OK". LinuxCNC's own e-stop chain needs IN3 true and no drive alarms.

## 3. 7I76EU jumpers

| Jumper | Setting | Why |
|---|---|---|
| W1 | **Left** (default) | VIN taken from VFIELD: one 24 V supply powers the field I/O |
| W5 | Operate (default) | Normal 2.5 Mbaud field I/O |
| W6 | **Right** | RS-485 termination off. TB3 RS-485 is now unused in Phase 1 (VFD moved to USB, D-92) |
| W13 / W14 | Down / down (default) | Fixed IP **192.168.1.121** |
| W7 | Up (default) | Primary flash |

Logic power: +24 V to **TB3-21/22**, 0 V to **TB3-23/24** (on-card regulator; both TB1 and TB3 power are required).

## 4. Pin map

### TB1: field power
| Pin | Signal | Connect to |
|---|---|---|
| 1–4 | VFIELD | +24 V (fused 2 A, direct from the PSU) |
| 6–8 | GND | 24 V 0 V |

### TB2: step/dir (differential to the CL57T PUL/DIR inputs)
| Channel | Axis | STEP− / STEP+ | DIR− / DIR+ |
|---|---|---|---|
| 0 | X | 2 / 3 | 4 / 5 |
| 1 | Y1 | 8 / 9 | 10 / 11 |
| 2 | Z (brake motor) | 14 / 15 | 16 / 17 |
| 3 | Y2 (D-137, D-284) | 20 / 21 | 22 / 23 |
Channel 4 (*Phase 2: ATC wheel*, D-137) is on TB3: **CHECK** its pin numbers in the 7I76EU manual.

Wire STEP+→PUL+, STEP−→PUL−, DIR+→DIR+, DIR−→DIR− at each driver, using screened twisted pairs (GND pins 1, 7, 13, 19 to the screen at the cabinet end only).

### TB3: logic power (RS-485 not used in Phase 1, D-92)
| Pin | Signal | Connect to |
|---|---|---|
| 21, 22 | Unreg logic + | +24 V |
| 23, 24 | GND | 0 V |
| 15–19 | RS-485 | Not used in Phase 1. Free for a later standard-Modbus device (`hm2_modbus`) |

**VFD link (D-92):** USB-RS485 adapter (E24) in the mini-PC. Adapter **A/+** → VFD **RS+**, **B/−** → VFD **RS−** (swap if it doesn't talk), adapter GND → VFD signal ground if it has one. One screened twisted pair, screen to the cabinet end only, kept away from the motor and spindle cables.

### TB4: analogue spindle
Not used (spindle over RS-485 via a USB adapter, D-92).

### TB6: field I/O 0–15 inputs, 0–7 outputs
Inputs are **sinking** (they read a positive voltage). The PNP sensors connect directly. Outputs are set to **sourcing** mode in `hm2.hal` (`source` mask 65535, `sink` 0: 7I76EU manual, Output modes; an output with neither bit set stays off). Each load returns to 0 V. Max 500 mA per output, 2 A per group of 8. No flyback diodes are needed on loads driven straight from an output (built-in clamps). Inputs switch on above 14.4 V and off below 9.6 V at 24 V field power.

| Pin | I/O | Function | Device |
|---|---|---|---|
| 1 | IN0 | X home | E10: LJ8A3-2-Z/AY, M8, PNP **normally closed** (D-463): 24 V when clear, 0 V on target; inverted in `hm2.hal`. Usual colours brown +24, blue 0 V, black → IN: CHECK on the sensor |
| 2 | IN1 | Y1 home | E10, same |
| 3 | IN2 | Z home | E10, same |
| 4 | IN3 | Machine power OK (e-stop chain) | second NO of the K1 and K2 blocks in series, from +24 V (D-494) |
| 5 | IN4 | X drive alarm | CL57T ALM, set to on when healthy; inverted in `hm2.hal` (D-515) |
| 6 | IN5 | Y1 drive alarm | CL57T ALM, set to on when healthy; inverted in `hm2.hal` (D-515) |
| 7 | IN6 | Z drive alarm | CL57T ALM, set to on when healthy; inverted in `hm2.hal` (D-515) |
| 8 | IN7 | Coolant flow OK | flow switch from +24 V (CHECK contact rating) |
| 9 | IN8 | Tool length setter | *Phase 2 (A05)* |
| 10 | IN9 | Enclosure door closed | *Phase 2 (E15)* |
| 11 | IN10 | Air pressure OK | *Phase 2 (P03)* |
| 12 | IN11 | Tool clamped | *Phase 2 (ATC spindle sensor)* |
| 13 | IN12 | Tool released | *Phase 2* |
| 14 | IN13 | ATC wheel index | *Phase 2 (A09)* |
| 15 | IN14 | ATC wheel drive alarm | *Phase 2 (A03)* |
| 16 | IN15 | Y2 home (D-284) | E10, same |
| 17 | OUT0 | Drive enable (X, Y1, Y2, Z ENA in parallel) | CL57T ENA, inverted in `hm2.hal` (24 V = off, D-515; CHECK on the V4.1) |
| 18 | OUT1 | Z brake release | through the first NO contact of both `E06` blocks, in series, to the brake coil 24 V, 0.19 A |
| 19 | OUT2 | Coolant pump | interface relay coil (E23) |
| 20 | OUT3 | PC alive (D-515) | coil of K3, small relay (one more `E23`), feeds both contactor channels |
| 21 | OUT4 | Tool release solenoid | *Phase 2 (P02)* |
| 22 | OUT5 | Cone-clean air | *Phase 2 (P02)* |
| 23 | OUT6 | Mist | *Phase 2 (P04)* |
| 24 | OUT7 | ATC wheel drive enable | *Phase 2* |

### TB5: inputs 16–31, outputs 8–15
IN16: **Y2 drive alarm** (CL57T ALM, D-284; inverted like the others). IN17: both contactors dropped out, for the weld check (D-515). The rest is spare for later (probe, pendant, Phase 2 additions).

## 5. Drives (CL57T V4.1)
- Power: from the S-500-48 (E04) turned down to 43 to 45 V before first use (D-461: 48 V is the drives' limit), each drive with its own pair of wires back to the PSU terminals.
- Motor and encoder: extension cables that mate with the motors' own plugs, GX16 4-pin female and 15-pin DB male (D-490). The Z motor comes without any. Keep them separate from the spindle cable.
- **From the CL57T manual (V3.0, read 2026-11-08; the V4.1 manual wasn't reachable, so confirm with the one in the box):**
  - PUL/DIR: 4.5–5 V high, 0–0.5 V low, 7–16 mA: the Mesa's 5 V differential step/dir outputs drive them directly, **no resistors**. Pulse ≥ 2.5 µs, DIR setup ≥ 5 µs, up to 200 kHz.
  - ENA: 4.5–24 V, so the 24 V Mesa output works **without a resistor**. Unconnected = enabled. With sourcing (PNP) wiring the manual says the logic is reversed: 24 V on ENA = disabled. So `output-00-invert` in `hm2.hal` is 1 (D-515; bench test step 8 confirms it). With that setting, the drives are enabled whenever the Mesa output is off; that's acceptable because the contactor removes their 48 V on any e-stop.
  - ALM: open-collector output, 20 mA at 5–24 V, sinking or sourcing. Wire **ALM+ to +24 V, ALM− to the Mesa input**. Its polarity is set in the drive's PC software: **set it to on when healthy** (D-515), so a broken wire or a dead 48 V supply also reads as an alarm. CHECK that the V4.1 can be set so.
  - DIP switches: factory setting **on off on on off off off off**. SW1–SW4 = on, off, on, on is **1,600 pulses/rev** (D-92). SW5 sets direction, SW7 off = step/dir mode.
- 1,600 pulses/rev gives **320 steps/mm on X, Y1 and Y2** (5 mm lead) and **400 steps/mm on Z** (1204 screw, 4 mm lead).

## 6. VFD (`S02`, Huanyang GT-2R2G-2, D-417)
- Mains in via the EMC filter and both contactors. Spindle out with the screened 4-core cable; the screen and the spindle PE go to the VFD PE terminal.
- **The spindle is rated 6.0 A** (Jianken sheet, JGL-80/2.2R24, 220 V, 400 Hz). With the old "about 10 A" the VFD would let it run at 11.6 A for an hour; at 6.0 A it trips at about 7 A. **Set P2.05 before the first run.**
- The GT uses its own parameter names. The old PD numbers belong to the HY drive and must not be used. **Proposed values, not tried** (from the GT manual and the LinuxCNC `hy_gt_vfd` page, worked out in `docs/knowledge/02-wiki-electrical.md` F1 and F2). **CHECK** each in the manual that comes with the drive:

| Parameter | Value | Meaning |
|---|---|---|
| P0.01 | 2 | Run commands from Modbus |
| P0.02 | 2 | Keypad and terminal up/down off |
| P0.03, P0.04 | 400 | Maximum and upper limit frequency (Hz) |
| P0.05 | 100 | Lower limit (Hz): 6,000 rpm floor (D-417) |
| P0.07 | 7 | Frequency from Modbus |
| P2.01 to P2.04 | 2.2, 400, 24000, 220 | Motor kW, Hz, rpm, V |
| **P2.05** | **6.0** | **Motor current (A)** |
| PC.00, PC.01, PC.02 | 1, 5, 0 | Address 1, 38,400 baud, 8N1 |
| PC.04, PC.05 | not chosen | Factory setting keeps the spindle running when the link is lost: must be changed (F2) |

- LinuxCNC talks to it with the **`hy_gt_vfd`** driver through the USB-RS485 adapter (D-92, D-417). **`linuxcnc/type0/spindle.hal` still loads the old `hy_vfd` driver and `type0.ini` still says 9,600 baud:** both change in task 19. The driver has no reverse, so M4 will not work.
- The drive has an RS-485 jumper on its control board (1.5 to 2.2 kW models): CHECK it before mounting the drive.

## 7. Electronics bay (under the front of the bench, D-476)
The old 600 x 400 x 200 box is gone. The parts sit on the open 820 x 330 steel backplate (`E12`) behind the two front bench doors.
- Three zones on the plate (D-411 to D-413): mains and VFD, motor drives, 24 V and signals, with the 2 mm steel divider beside the VFD.
- On DIN rail: `E17` breakers, `E05` 24 V supply, `E07` contactors, `E23` pump relay, terminals. On the plate: VFD, `E04` 48 V supply, 4 CL57T drives, 7I76EU.
- Keep mains and spindle wiring on one side, signal wiring on the other. Cross at right angles.
- **Not settled:** the entry of every cable except the motors' (theirs: D-500) and the air path. Closed up, the bay would run an estimated 26 K above the room, or 46 K at full spindle power, and the VFD is rated to 40 °C: it needs an inlet and an outlet at opposite ends (`E18` is one fan).

## 8. Earthing and screens
- PE from the plug to a PE terminal block, then to the backplate and its divider, VFD, PSUs, spindle (via its cable), the base plate, the Y frame, the enclosure frame, and **the gantry by its own flexible wire** (the rollers and blocks are not a reliable earth). Green-yellow wire is for earth only.
- Cable screens: bonded at the cabinet end only (drives, VFD and the Mesa GND).

## 9. Parts this adds or changes
- `E23` pump relay, `E24` USB-RS485 adapter and `E25` TVS diode are priced in the BOM. `E22` (5 V supply) is shelved.
- Not in any BOM line yet: 8 cables, listed by `tools/twin/wires.py` from `docs/v6-wire-list.csv` (every core with its pins, size and length).
- Ferrules and crimper: `E13`. Glands: `E28` for the spindle screen; a plain M20 for the mains flex in the rear panel is still to buy. No plugs at the bench (D-507).
