# 02 PrintNC wiki: ELECTRICAL and CONTROL pages, compared with Type 0 V6

Read-only review, 13 Dec 2026. Repo checked: `docs/electrical.md`, `docs/linuxcnc.md`, `linuxcnc/type0/*` (spindle.hal, machine.hal, type0.ini), `docs/v6-cable-schedule.md`, `docs/io-list.md`, `docs/bom.csv` (E*, S*), `docs/wave1-order-sheet.md`, decisions D-35, D-91, D-92, D-93, D-284, D-285, D-414, D-417, D-446, D-448, task 19.
Primary sources I fetched by curl (copies in `scratchpad/know/w02/`): LinuxCNC 2.9 `hy_gt_vfd`, `hm2_modbus`, `mesa_modbus`, `trivkins`, `ini-homing`, G64 docs; Mesa 7I76EU manual (`7i76euman.pdf`, 88 p.); StepperOnline CL57T manual (V3.0, `omc-stepperonline.com/download/CL57T.pdf`); Huanyang GT manual (the buildbotics copy the repo already links); the repo's own Jianken spec image `cad/vendor/drawings/jianken_jgl_specifications.png` and drawing PDF.

Doc versions: the LinuxCNC man pages I fetched came from the unversioned `/docs/html/` tree (devel docs), except `mesa_modbus`; I did not check which of them ship in 2.9.x (the wiki page says `hm2_modbus` needs 2.9.3+). Reading order: most useful to V6 first. "Before 4 Jan" = changes what is ordered in Wave 1.

---

## F1 (the 'old HY settings' point is already in `cnc-course-review.md` item 9; new here: the 6.0 A, the GT table, the missing pins, the baud trap). The spindle is 6.0 A, not "about 10 A": set the GT's motor current to 6.0 A, and use the GT's own parameter names (the HY "PD" numbers are wrong for the GT)
- **What.** `docs/electrical.md` section 6 and `spindle.hal` still give the old Huanyang HY (PD) settings, including "PD142 spindle nameplate (about 10 A)" and "PD164 = 1 (9,600 baud)". V6's VFD is now the GT-2R2G-2 (D-417), whose parameters are P0.xx / P2.xx / PC.xx. Entering the old numbers on the GT would give the wrong baud rate and, worse, a wrong motor overload threshold. The Jianken sheet says the JGL-80/2.2R24 draws **6 A at 220 V / 400 Hz** (3.5 A at 380 V), 0.87 Nm constant from about 100 to 400 Hz. The GT's overload protection is computed from the motor current you enter (P2.05): M = Iout / (In x K); 116 % for 1 hour, 200 % for 60 s, 400 % immediate. At In = 10 A the VFD would let a 6 A spindle run at 11.6 A for an hour; at In = 6.0 A it trips at 7.0 A.
- **Evidence.** Jianken spec table, JGL-80/2.2R24-20: "220 V, 400 Hz, 6" (`cad/vendor/drawings/jianken_jgl_specifications.png`); drawing PDF "6.0A", "0.87Nm", "24000rpm". GT manual Pb.02/Pb.03 overload curve (M = Iout/(In*K)), PC.01 baud table (3 = 9600, 4 = 19200 default, 5 = 38400), P2.01-P2.05. LinuxCNC `hy_gt_vfd(1)` "FIRMWARE SETUP" list. Wiki's `electronics/vfd/config` is the HY table (PD142 = 9 A for a G-Penny spindle).
- **V6 today.** `docs/electrical.md:127-143` (section 6, HY table; "about 10 A" at line 137, PD164 = 1 at line 140); `linuxcnc/type0/spindle.hal:1-9`; `type0.ini:206-210` (`VFD_BAUD = 9600`, comment "PD164 = 1"). `docs/bom.csv` S02 and D-417 name the GT but give no parameters. Not found: any GT parameter list (searched `docs/`, `linuxcnc/`).
- **Do.** Replace section 6 with a GT table, to be confirmed on the bench (my numbers from the sources above, not yet tried):

| GT parameter | Value | Source / reason |
|---|---|---|
| P0.01 | 2 | run command from Modbus (hy_gt_vfd man) |
| P0.07 | 7 | frequency source A = Modbus (hy_gt_vfd man) |
| P0.02 | 2 | "keypad and terminal UP/DOWN invalid" (GT manual P0.02). The driver man page "ISSUES" says the UP/DOWN keys add a frequency offset that makes speed-fb differ from speed-cmd; option 2 removes the cause (my inference) |
| P0.03 = P0.04 | 400 | max / upper limit = the spindle's 400 Hz = 24 000 rpm. Also a hard cap on a runaway command |
| P0.05 | 100 | 6 000 rpm floor, as D-417; constant-torque range starts at 100 Hz |
| P1.12 | 0 (default) | below the floor the drive runs at the floor |
| P2.01 / P2.02 / P2.03 / P2.04 / P2.05 | 2.2 / 400 / 24000 / 220 / **6.0** | Jianken sheet |
| Pb.02 | 2 (default) | "variable-frequency motor, no low-speed compensation": right for a water-cooled spindle whose cooling does not depend on speed |
| PC.00 / PC.01 / PC.02 / PC.03 | 1 / 5 / 0 / 1 | driver defaults 38 400 baud, 8N1, 1 ms (man page). **Not** 9 600: change `VFD_BAUD` to 38400 or set PC.01 = 3 and pass `-r 9600` |
| PC.04 / PC.05 | see F2 | |
| P1.13 or P1.14 (my extraction of the manual text is ambiguous which) | restart after power cut: leave disabled | check on the keypad |
| Brake resistor | terminals (+) and **PR** | D-417 and S02 say "P+/PB" (the HY labels). GT manual 4.4.2.2: internal braking unit below 15 kW, resistor between (+) and PR, lead under 5 m. No ohm value found in the text I could extract: ask the seller |
| P0.16 (autotune) | static (2) first | rotation autotune (1) spins the spindle unloaded for "a few minutes" at a speed the manual does not state; only do it with water flowing and after a warm-up (F9) |

  Also: the driver has `-S 24000 -F 400 -f 100`. Open question I cannot settle: the GT manual says SVC (P0.00 = 1) is "for universal high performance cases", but for a 2-pole 400 Hz spindle V/F (P0.00 = 0) is the safer first try (my inference: a 400 Hz, low-inductance motor is where SVC models can misbehave). Try V/F first, SVC after autotune, compare at 6 to 12 k rpm.
- **Cost/effort.** Nil, a doc and config rewrite (task 19 area).
- **Before 4 Jan order?** No (settings).
- **Confidence.** Verified for the 6 A (Jianken sheet, drawing) and the GT parameter names (GT manual and LinuxCNC man page); the parameter values are my proposal.

---

## F2. If the PC or the USB link dies, the spindle keeps running, and LinuxCNC cannot stop it: set the GT's own comm-timeout
- **What.** The GT's factory settings are PC.04 = 0.0 s (no communication timeout) and PC.05 = 1 ("on a communication error, ignore it and keep running"). The only thing that removes VFD power is the hardwired contactor chain (e-stop buttons), which LinuxCNC does not drive. So: PC freeze, LinuxCNC crash, USB cable pulled, or the 2 s "VFD link lost" fault: the VFD carries on at the last commanded speed, and the e-stop that LinuxCNC raises for "VFD link lost" cannot send a stop over the same dead link. Worse, the repo contradicts itself on what the Mesa watchdog does: **D-35** says "the Mesa watchdog runs through a safety relay that drops a contactor, cutting drive power and the VFD run signal", but E06 (safety relay) was dropped, `electrical.md` section 2 has no Mesa output in the contactor coil chain, and `linuxcnc.md` says the contactor is not driven by LinuxCNC. `electrical.md:122` says the drive ENA is probably inverted so "the drives are enabled whenever the Mesa output is off"; a watchdog bite (outputs off) therefore leaves the drives enabled and the VFD running, with only the Z brake output (if wired fail-safe) acting. So after a PC crash, today's design stops nothing by itself (drives stay powered and enabled, spindle keeps turning). That is a gap against D-35's stated intent.
- **Evidence.** GT manual, group PC: PC.04 "Communication timeout delay 0.0~100.0 s, default 0.0", PC.05 "Communication error action 0~3, default 1": 0 = alarm CE and coast to stop; 1 = omit the error and continue to run; 2/3 = stop by P1.06. `docs/linuxcnc.md:43,47` and bench step 19 (line 111) ("Pull the USB plug with the spindle on: e-stop after 2 s. (The VFD itself also loses mains on any e-stop through the contactor.)"): the contactor only follows the hardwired buttons (`electrical.md` section 2, no LinuxCNC output in the coil chain). Wiki `controllers/linuxcnc/estop`: "Emergency stops should never be dependent on your control software."
- **V6 today.** `machine.hal:7-9,82-87` and `type0.ini:221-222` (comm-loss timer). Searched `docs/` and `linuxcnc/` for PC.04, comm timeout, "coast": not found.
- **Do.** (0) Decision-backed fix, lead with this: put a Mesa output (spare OUT3, 500 mA max, so via a small interface relay) in series with the contactor hold-in circuit so a watchdog bite or LinuxCNC e-stop drops the contactor, as D-35 intended; state it in D-446 together with the Z brake relay (which has the same need). Needs the bench to check the ENA polarity and that the relay is fail-safe (open when the Mesa output is off). (a) Set PC.04 = 2.0 s and PC.05 = 0 (alarm, coast) or 3 (stop by P1.06, no alarm to clear); decide with the owner. Free and done on the keypad. (b) Fix the doc sentence and bench step 19 so they say what really happens. (c) Alternative to (0), unproven: spare Mesa OUT3 to the GT's FWD terminal with P0.01 = 1 (terminal run) and speed still over Modbus, so the Mesa watchdog and every LinuxCNC e-stop remove "run" in hardware. The driver man page does not describe mixed terminal-run / Modbus-speed use, so treat as unproven. (d) The GT has an "external fault input" and "coast to stop" terminal function (P5 group): the flow switch could trip the VFD without the PC through an interface relay (E23-type, £11.12), because the S05 switch is normally open and closes on flow.
- **Cost/effort.** (a) and (b) nil. (c) one wire pair, no part. (d) one relay about £11.
- **Before 4 Jan order?** Maybe: (0) needs one interface relay (E23-type, about £11) and possibly a spare bulkhead/cabinet wire; the contactor and relays are in Wave 1.
- **Confidence.** Verified for the GT defaults and for what the repo files say; that the watchdog leaves ENA enabled is my reading of `electrical.md:122`, to be proven in the bench test; (c) and (d) are my inference.

---

## F3. The 48 V supply sits exactly on the CL57T's 48 V maximum; the wiki trims to 45 V, and the CL57T maker recommends 36 V
- **What.** CL57T "Supply voltage min 24, typical 36, max 48 VDC"; the manual says to leave room for mains fluctuation and back-EMF during deceleration, "ideally 36 V". The wiki repeatedly drops a 48 V supply to 45 V with the trim pot, for a driver whose maximum is 50 V (10 % margin). Applying the wiki's own rule to a 48 V-max driver gives 48 - 10 % = 43.2 V. V6 buys a StepperOnline S-500-48 and powers four CL57T from it, at nominal 48 V, no margin. Over-voltage is one of the CL57T's alarm codes (section 8). Cost of lowering: top-end torque falls roughly with voltage (about 10 % lower at 43 V, my estimate); the X/Y rapids planned (2 m/min bring-up) do not need 48 V.
- **Evidence.** CL57T manual V3.0 section 2.1 "Supply Voltage 24 / 36 / 48 VDC", section 4.3 "Selecting Supply Voltage", section 8 blink codes. Wiki: `v3/wiring-details` "Why adjust the 48V power supply to 45V?" (50 V - 10 % = 45 V), `v4/Draft_Electronics_Bench_Test` step 2, `electronics/power-supplies`, `electronics/est` ("dialing down the 48V PSU to 45V").
- **V6 today.** `docs/bom.csv` E04 (S-500-48, "48 V"); `docs/electrical.md` section 5 (no voltage margin, no trim step); `docs/linuxcnc.md` bench A has no "set and measure the supply voltage" step. I read the V3.0 manual; `electrical.md` says the V4.1 one was unreachable, so confirm the max in the box manual.
- **Do.** Add a bench step: with the drives disconnected, measure the S-500-48 output and trim it to 43 to 45 V (or lower), then measure again under load. Check the S-500-48's adjustment range on its label (I did not find the datasheet; Mean Well-style supplies are usually about +/-10 %, my inference). If it has no pot, choose one that has before ordering.
- **Cost/effort.** 5 minutes with a multimeter and a screwdriver; zero parts if E04 has a pot.
- **Before 4 Jan order?** Yes, only to confirm E04 has a voltage trim pot (it is in Wave 1, `wave1-order-sheet.md:23`).
- **Confidence.** Verified (CL57T manual); the 43 V figure is my arithmetic from the wiki's 10 % rule.

---

## F4 (partly already noted: `hy_vfd` in electrical.md; new: the exact pin differences and the SW1 jumper). The LinuxCNC VFD side must be rewritten for `hy_gt_vfd`, whose pins differ from `hy_vfd`
- **What.** `spindle.hal` loads `hy_vfd` and uses pins that the GT driver does not have. `hy_gt_vfd` pins: `speed-cmd` (rpm), `speed-fb` (rpm), `at-speed` (within 2 %), `spindle-on`, `output-current`, `output-voltage`, `dc-bus-volts`, `modbus-errors` (count), `fault-info`. Not there: `enable`, `spindle-forward`/`spindle-reverse` (so no M4), `hycomm-ok`, `spindle-at-speed-tolerance`. The link-fault logic (`vfd-comm-ok` into `vfd-comm-bad`) therefore needs a new source: for instance "modbus-errors not rising for N s". Bench step 17 ("M4 runs in reverse") cannot pass; Phase 1 needs no M4 (ISO20 ATC, no tapping).
- **Evidence.** LinuxCNC man page `hy_gt_vfd(1)` PINS and OPTIONS (`-S -F -f -r -t -d`); `spindle.hal:15-33`.
- **V6 today.** `spindle.hal:1-33` uses `hy_vfd -n vfd`, `vfd.enable`, `vfd.spindle-forward`, `vfd.hycomm-ok`, `vfd.OutA`; `machine.hal:82-84` uses `vfd-comm-ok`; `docs/linuxcnc.md:15,58` and `electrical.md:143` say `hy_vfd`; `linuxcnc/type0/sim/` fakes `hy_vfd` pins. D-417 and S02 mention `hy_gt_vfd` but nothing was changed.
- **Do.** In task 19: new `spindle.hal` for `hy_gt_vfd` (`speed-cmd` from `spindle.0.speed-out-abs`, `spindle-on` from `spindle-run`, `speed-fb` x 1/60 into `spindle.0.speed-in`, `at-speed` into `spindle.0.at-speed`); the comm-fault from `modbus-errors` (a counter-has-changed timer); the simulator's fake VFD gets the same pins; the panel's amps from `output-current`. Mention the GT's physical RS-485 jumper (S02 notes already do): the man page says on at least one GT the crossed SW1 wires had to be desoldered and re-soldered parallel before any Modbus worked. Do this when the unit arrives, before it is mounted.
- **Cost/effort.** About half a session, no money.
- **Before 4 Jan order?** No.
- **Confidence.** Verified (man page).

---

## F5. "VFD Modbus from the Mesa 7I76EU": what is true, and what is still unknown
- **What.** (1) The 7I76EU does have the port: manual "One RS-422/RS-485 interface is provided for I/O expansion ... or for Modbus VFD control"; TB3 pins 15 GND, 16 RX+, 17 RX-, 18 TX+, 19 TX-, 20 +5 V; for 2-wire RS-485 join TX+ to RX+ and TX- to RX- (A = TX-/RX-, B = TX+/RX+); W6 right = termination off. (2) LinuxCNC drives it through the PktUART module with the **`hm2_modbus`** driver (`loadrt hm2_modbus ports=<pktuart name> mbccbs=file.mbccb` (the pin/instance name for this card is not verified; the repo uses `hm2_7i76e.0`, confirm with `halcmd show pin`)), which needs a firmware bit-file with PktUART (version 3 or later recommended; v2 runs without 2-stop-bit and inter-frame fixes). The older `mesa_modbus` + `modcompile` method on the wiki page is marked "superseded" in LinuxCNC 2.9. (3) The wiki page was written for a 7I96S flashed with a `..._pktv2.bin`; it needs LinuxCNC 2.9.3+. **Not verified: whether the 7I76EU standard or an alternative firmware contains PktUART, and under what file name.** The 7I76EU manual does not mention PktUART; I did not find a firmware list at the URLs I tried (the zip URLs returned an HTML error page; the manuals live under `/pdf/parallel/`, so a different path may work); the repo has no copy. (4) The GT is standard Modbus RTU (that is why D-417 changed to it), so `hm2_modbus` would work in principle, but needs an `.mbccb` written from the GT register map (GT manual, Modbus chapter and Appendix B; I could not extract the tables from the PDF text). (5) It would save E24 (USB-RS485, £16.31) and one USB path, and make the polling realtime. It would cost a firmware flash with `mesaflash` (risk: the 7I76EU has a fallback flash and jumper W7, so a bad flash is recoverable) and a config nobody on the wiki has done for this card.
- **Evidence.** 7I76EU manual lines 209-210, TB3 table, "RS-485 OPERATION"; LinuxCNC `hm2_modbus(9)` DESCRIPTION; `mesa_modbus` page note; wiki `controllers/linuxcnc/mesacard-vfd`.
- **V6 today.** D-92 chose USB + `hy_vfd`; D-417 moved to the GT but kept the USB route; `electrical.md` section 3-4 leaves TB3 RS-485 free "for a later standard-Modbus device (`hm2_modbus`)". `docs/printnc-community-review.md` item 6 already says "not checked for our 7I76EU". Not found: any firmware check.
- **Do.** Keep USB + `hy_gt_vfd` for Phase 1 (the only LinuxCNC driver written for the GT; others have used it). Send Mesa one short question: "Which firmware file for the 7I76EU includes PktUART, and is a ready bin available?" If the answer is a ready bin, `hm2_modbus` becomes a Phase 2 option that drops E24. Do not remove E24 from the order on a guess.
- **Cost/effort.** One email now; later a session if adopted.
- **Before 4 Jan order?** No. (Ordering E24 at £16.31 is cheaper than the risk.)
- **Confidence.** Verified for the port and the driver requirement; the firmware content is unknown.

---

## F6. No path-blending tolerance anywhere: LinuxCNC's default G64 is "best speed, no matter how far you end up from the programmed point"
- **What.** The LinuxCNC docs: "G64 without P means to keep the best speed possible, no matter how far away from the programmed point you end up." The wiki's post processor exists mainly to write `G64 P0.01`. For a +/-0.02 mm target, corners and small arcs could be cut inside by more than the whole error budget (my inference: the deviation depends on feed and acceleration; I did not calculate it; with a 750 mm/s2-type acceleration and 1 ms thread it is not obviously small), with no sign in the DRO. V6 has no post processor, no `RS274NGC_STARTUP_CODE`, no mention of G64/G61 (grep over `docs/`, `linuxcnc/`).
- **Evidence.** LinuxCNC G-code page, "G64 Path Blending"; wiki `controllers/linuxcnc` "Fusion 360 Post Processor ... (most notably G64 P0.01)"; `type0.ini:42-43` has only `PARAMETER_FILE`.
- **Do.** In `type0.ini` `[RS274NGC]` add `RS274NGC_STARTUP_CODE = G21 G90 G54 G64 P0.01` (use P0.005 for finishing passes). Check the Fusion LinuxCNC post for what it emits; the wiki's post also splits the first rapid into Y then X and uses G53 not G28 (see F11).
- **Cost/effort.** Nil.
- **Before 4 Jan order?** No.
- **Confidence.** Verified (LinuxCNC doc); the P value is the wiki's.

---

## F7. No probe at all in the Phase 1 BOM, and the bulkhead has no spare pin to wire one
- **What.** The wiki treats a Z touch plate (G38.2 into `motion.probe-input`), a wired 3D touch probe and a tool setter as standard, and lets a normally-open probe and a normally-closed tool setter share one probe input through `or2` (`net length-in <= ...in_not`). V6's BOM has only A05 "Tool length setter" (Phase 2, £16.49, place not set). Nothing for finding the work origin on the fixture plate to the +/-0.02 target, and no Mesa input assigned ("Touch probe" appears only in the old `io-list.md`). The cable schedule shows every bulkhead plug full ("GX20-12: none spare"), and E29 is a Wave 1 line.
- **Evidence.** Wiki `Probing`, `controllers/linuxcnc/ztouchplate`, `tool-setter-no-probe`, `multiprobes`, `grbl/probing-and-toolchanging`; `docs/v6-cable-schedule.md` "Pins at the bulkhead" table; `bom.csv` A05.
- **Do.** Decide now: one 2-core probe lead (probe plus setter on one input via `or2`, as the wiki does) to a spare Mesa input (TB5 IN17 or later is free), and one more GX16-4 (or use the planned 9-pin spare plug, D-446 item 2) so there is a place to plug it in. Add a touch plate or edge finder to the BOM (the wiki cites an eBay 1/8" 3D probe; I did not price it). Tell `linuxcnc.md` which input.
- **Cost/effort.** Unknown (no price found); one extra connector pair about the price of the others in E29.
- **Before 4 Jan order?** Yes for the connector count; the probe itself can wait.
- **Confidence.** Source says so (wiki); the gap is verified in the repo.

---

## F8. VFD input rating, contactor and cabinet heat: three numbers the repo lacks
- **What.** GT manual selection table (the text extraction is misaligned: 4 models but 3 current values per row, so treat as probable, check the printed table): GT-2R2G-2 single-phase 220 V, rated input **23.0 A**, rated output 10 A. The V6 chain is a 13 A plug (13 A x 230 V = 2 990 VA), C16 MCB, CW4L2-20A filter (E09, 20 A), LC1D09BDC contactor (E07, a 9 A AC-3 size). `electrical.md` section 1 already says a full-power cut may blow the plug fuse; it does not say the VFD is rated 23 A in. The wiki's advice for the contactor is "25 or 30 A minimum, motor rated" (one wiki voice also says only the HP rating matters, so the sources disagree). The contactor here switches only the VFD's input (the GT manual forbids a contactor on U, V, W, and V6 has none there). The LC1D09's AC-1 rating: not checked (I did not fetch the datasheet; do not rely on any number from me). Cabinet: GT manual: ambient -10 to 40 C, derate 4 % per C above 40 C, cap 50 C (10 C over = 40 % derating); keep noisy and sensitive devices more than 20 cm apart and cross cables at 90 degrees. The wiki's VFD clearance rule is 50 mm at the sides and 120 mm above and below. V6 puts the VFD in a sealed upper compartment (D-413) with one rear exhaust fan.
- **Evidence.** GT manual section 1.3 selection table, 3.1.1, 4.6.3.2; wiki `electronics/enclosure` ("HuanYang VFD requires vertical mounting with 50mm to the sides, 120mm top and bottom"), `electronics/on-off-emergency` (contactor Q and A).
- **V6 today.** `bom.csv` E07, E09, E17; `electrical.md:12-24`; D-413, D-409 (layout, no heat figure); `docs/cnc-course-review.md` has the RCD item but not these.
- **Do.** (1) Read the LC1D09 datasheet AC-1 current and use the real VFD input current at your actual cut power (measure on the bench with a clamp meter) before deciding whether an LC1D12/18 is needed; the plug fuse caps the current at 13 A anyway, which is why this is low risk. (2) Put the GT clearance numbers and a VFD heat estimate in the cabinet notes; I did not find the GT's loss in W, so ask or measure the fan-exhaust temperature in the first long cut. (3) Check the 20 cm and 90-degree rule against the 820 x 310 backplate.
- **Cost/effort.** Reading and one measurement; a bigger contactor is a few pounds if needed.
- **Before 4 Jan order?** Maybe (only if the datasheet shows AC-1 < 23 A).
- **Confidence.** GT numbers verified; the contactor rating is unchecked.

---

## F9. Spindle run-in, water-loop filter, and "never unplug live"
- **What.** The wiki's first start for a water-cooled spindle: water loop proven first; warm-up at 100 Hz for at least 5 minutes, then raise the speed slowly each minute to 400 Hz; the spindle should draw about 1.5 to 2 A (G-Penny, not the Jianken: take no number from it). `bom.csv` S05 has no inlet strainer; a wiki member found a clog in a small spindle loop only because a flow indicator showed it, and put the pump in a nylon sock. V6 has a flow switch (a hard trip) but no screen. The bench warnings: never disconnect a stepper from a powered driver and never unplug the spindle from a powered VFD. V6 puts both through aviation plugs (GX20, GX16 and the spindle plug) that a person can pull.
- **Evidence.** Wiki `electronics/vfd/config` "First startup", `electronics/spindle-and-vfd` FAQ, `v4/Draft_Electronics_Bench_Test` Warning box; Jianken spec "wrong settings will damage the spindle motor".
- **V6 today.** Searched `docs/` for warm-up, run-in, nylon, strainer: only the bucket-temperature item (`cnc-course-review.md` 8). No run-in step in `linuxcnc.md` section 6 E.
- **Do.** Add to bench step E: ask Jianken for their run-in schedule (add it to the "ask Jianken" list that already exists for the air ports); until then run 6 000 rpm for 5 minutes and step up by 2 000 rpm each minute watching the amps (the amps from `output-current` are the same for any such step). Cover the pump inlet with a stocking or a mesh sleeve. Print a "power off before unplugging" label for the bulkhead.
- **Cost/effort.** About £1 and a paragraph.
- **Before 4 Jan order?** No.
- **Confidence.** Source says so; the run-in schedule is my suggestion until Jianken answers.

---

## F10. PC latency: three small changes to the plan
- **What.** V6's latency plan (`linuxcnc.md` section 5) matches the wiki (Mesa tolerates far more jitter than parallel-port BOBs; the wiki gives "under 250 us is fine" for a Pi with Mesa and "below 100 us" for FPGA; those two numbers are not the same, and V6 uses the stricter). New from the wiki: (a) USB devices can wreck latency: one member's joystick gave a base jitter of 20 050 us and had to be removed; V6 adds a USB-RS485 adapter and an HMI monitor with touch or keyboard, so run the 10-minute latency test with **all of them attached** and under load. (b) Wiki fixes in order: BIOS C-states and SpeedStep off, hyper-threading off, no Wi-Fi/Bluetooth, matched dual-channel RAM, `isolcpus` on a 2-core machine. The "Xanmod kernel" tip uses a third-party repo and the deprecated `apt-key`: do not follow it, use the linuxcnc.org RT ISO that V6 already names. (c) The wiki names a Dell OptiPlex 7050 Mini as a known-good fallback PC (cncrouterinfo review, about $140): V6's E02 is "owner already has" with no plan B and no model recorded.
- **Evidence.** Wiki `controllers/linuxcnc` (latency FAQ), `controllers/linuxcnc/hardware-and-latency`; `docs/linuxcnc.md:68-75`.
- **V6 today.** E02 "Mini-PC (owner already has)"; section 5 step 6 runs the latency test but does not say which devices are plugged in.
- **Do.** Add the "all devices attached" sentence to step 6, record the PC model in `bom.csv` E02, and note the fallback.
- **Cost/effort.** Nil now; about £100 if the owner's PC fails.
- **Before 4 Jan order?** No.
- **Confidence.** Source says so.

---

## F11. Phase 2 tool change (M6 remap): what the wiki shows, and the traps
- **What.** Two wiki remaps. (1) `LinuxCNC_Remap_M6` (lillasyster): a Python/ngc `REMAP=M6 modalgroup=6 prolog= ngc= epilog=` with a GladeVCP panel, handshake nets `iocontrol.0.tool-change` to `tool-changed` and `tool-prepare` to `tool-prepared`. (2) `tool-setter-no-probe` (kotlikm): an ngc-only `REMAP=M6 modalgroup=6 ngc=tool-change` plus `M600` ("first tool is the reference, later tools adjust the offset"), `TOOL_CHANGE_AT_G30 = 0`, no `TOOL_CHANGE_POSITION`, parameters #5061 to #5063 in the `.var`, and a post processor that removes G43 after tool changes and uses G53 not G28. The wiki's own probe-screen page says: the PSNG/probe-screen remaps stop programs with tool changes under GMOCCAPY (V6 uses AXIS). Wiki warning: test extensively; written for a manual change.
  For V6's rack the extra steps are: M5, then wait until `hy_gt_vfd.speed-fb` is 0 before the release solenoid (the coast-down time is not known: measure it on the bench; no brake resistor is in the BOM), pull the old tool into its fork, take the new one, tool-setter touch-off, offset. The XY positions of the 14 pockets come from tool table pockets or numbered parameters.
- **V6 today.** Phase 1 uses `hal_manualtoolchange` (`machine.hal:99-104`); no remap, no tool-table pockets. `docs/tasks/` has no remap task (searched `docs/` for "remap": only a price-check file name).
- **Do.** When Phase 2 starts: base on the ngc-only remap, add the speed-fb wait, keep the post free of G43/G28 (G53 moves). Do not plan on the lillasyster Python remap (written for LinuxCNC master 8 years ago, per its own text). Measure the free-coast stop time on the bench first (the wiki's HY table uses an 8 s decel ramp with no resistor); only then decide whether a resistor is needed.
- **Cost/effort.** A session in Phase 2.
- **Before 4 Jan order?** No (measure first).
- **Confidence.** Source says so; coast time is unmeasured.

---

## F12. Two Y motors: task 19's homing plan is right, with two nuances from the LinuxCNC docs
- **What.** I checked D-285 and task 19 against the LinuxCNC 2.9 `ini-homing` and `trivkins` pages. Right: `coordinates=XYZY kinstype=BOTH` (the man page recommends BOTH for duplicated letters), negative `HOME_SEQUENCE` on both Y joints makes them home together with a **synchronised final move**, and each joint keeps its own `HOME_OFFSET`. Nuances: (1) the docs say all joints with the same *absolute* sequence number synchronise, so task 19's "X = 1, Y1 = Y2 = -1" makes X wait for the Y pair and move in the same final step (harmless, but not the "X after Y" the old comment suggests; to home X after Y set X = 2). (2) "Joint-mode jogging of joints having a negative HOME_SEQUENCE is disallowed": after a crash you cannot nudge Y2 alone to re-square. For the four-point squaring work (already found), temporarily set `HOME_SEQUENCE = 0` on joint 3 (or edit `HOME_OFFSET`). Squaring itself comes from each joint latching on its own switch, so the two sensor mounts' mismatch ends up in the offsets, which is why the wiki says the switches must work on the bench before the gantry will move. Also: the wiki warns in the bench test that the two Y motors must move the same way on a Y jog; with a 1:1 belt on each side (mirror-mounted?) one drive's direction may need inverting: check `SCALE` signs.
- **Evidence.** LinuxCNC `ini-homing` ("Negative HOME_SEQUENCE ... same absolute value ... synchronize the final move"; "Joint mode jogging of joints having a negative HOME_SEQUENCE is disallowed"), `trivkins` NOTES for duplicated coordinates; wiki `grbl/homing-squaring` ("drive both y axis steppers independently until it detects the limits ... automatically ensures that both y axis are aligned").
- **V6 today.** `docs/tasks/19-linuxcnc-config-after-the-bench-tests.md` item 2; `type0.ini:137,168,200` (X = 1, Y = 1, Z = 0, comment "Z homes first").
- **Do.** Add the two nuances to task 19.
- **Cost/effort.** Nil.
- **Before 4 Jan order?** No.
- **Confidence.** Verified (LinuxCNC docs).

---

## Checked and found already covered (not findings)
- **Estop chain / no safety relay.** The wiki's own v3 wiring is the same latching idea (stop NC, e-stop NC, start NO, contactor aux NO in parallel) and says an e-stop must not depend on software; E06 matches it. The remaining V6 choice, how to restore a hardwired Z brake after the XPSAC5121 went, is open in D-446 item 1; the wiki gives no better part.
- **PNP sensors on the Mesa, NC for broken-wire detection** (wiki `endstops`): matches D-448; the home inputs need inverting in HAL (already noted).
- **VFD screen at both ends, RCD, antifreeze, HDR-150 inrush, grease, thermal drift:** already found; not repeated.
- **Spindle cable sizing:** wiki 2.2 kW 220 V cable 1.0 mm2; V6 1.5 mm2: fine. Spindle ground-pin continuity: bench step A1 already tests PE to the spindle body.
- **100 Hz floor / 6 000 rpm minimum** (D-417): consistent with the Jianken sheet (0.87 Nm constant from 100 Hz) and with the wiki FAQ (6 k works, one builder keeps 8 k to hear it load).
- **Step rate and servo thread:** V6's 320 steps/mm at 2 m/min = 10.7 kHz; Mesa generates the steps; 1 ms servo thread is what Mesa Ethernet users run. No gap.
- **Closed-loop alarms:** V6 reads ALM on Mesa inputs and trips a latched LinuxCNC e-stop (`machine.hal:30-36`); Y2 is added in task 19. The wiki servo page suggests wiring ALM into the hardware e-stop loop. A CL57T ALM output is open-collector, 20 mA at 5-24 V (CL57T manual), so it could only drive a small relay coil, not the contactor. Keeping it in software is a defensible choice; but per `electrical.md:122` ENA is probably inverted, so a software e-stop or watchdog bite may leave the drives enabled and 48 V present: see F2 (0).

---

## Wrong or risky claims in the sources
1. **Wiki `controllers/linuxcnc/vfd` and `electronics/vfd/config` disagree on the HY baud rate**: the first says PD164 = 1 (9 600) and runs `hy_vfd -r 9600`; the second says PD164 = 2 (19 200) and "matches the default in the hy_vfd driver". Irrelevant to the GT, where the numbers differ again (F1).
2. **`mesacard-vfd` arithmetic:** "1025 - 1 + 32768 = 33 797 ... 0x8400". 1025 - 1 + 32 768 = 33 792, and 0x8400 = 33 792, so the decimal is a typo. Its method (`modcompile`, `mesa_modbus`) is marked "superseded by hm2_modbus" in LinuxCNC 2.9. Written for a 7I96S, not the 7I76EU.
3. **Wiki contactor advice contradicts itself:** "amp rating doesn't matter, HP rating matters, 3 HP ideally" vs "25 or 30 A minimum, motor rated" (both from the same member).
4. **Wiki latency numbers:** "below 100 us (500 us)" in `hardware-and-latency` and "under 250 is fine" in the Pi FAQ; ambiguous. V6 uses the stricter figure.
5. **Xanmod kernel instructions:** third-party repo, deprecated `apt-key`, a 2.8/Debian 10 era; not for a 2.9/Debian 12 machine.
6. **Wiki Debian 10 / LinuxCNC 2.8 install pages** are out of date for V6's 2.9 / Debian 12 ISO.
7. **Wiki GT-adjacent and HY pages** give 9 A for the motor current (G-Penny spindle). The Jianken is 6 A.
8. **`hy_gt_vfd` man page** says set PC.03 = 1 ms and PC.01 = 5 although the GT manual default is 5 ms and 19 200 baud: both fine, they are just not the defaults, so a unit that "has the factory settings" will not talk until they are changed.
9. **hy_gt_vfd** needs the physical SW1 jumper change on at least some GT units (man page). Not a wiki claim, but it is the largest unknown on arrival.
10. **`docs/linuxcnc.md` (repo):** "The VFD itself also loses mains on any e-stop through the contactor": true only for the hardware buttons, not for LinuxCNC's own e-stops (F2).

---

## What I read / did not read
**Read in full (re-read after review, including the cut tails):** `controllers__linuxcnc` (all 48 KB), `linuxcnc__vfd`, `__mesacard-vfd`, `__estop`, `__estop2`, `__hardware-and-latency`, `__tool-setter-no-probe`, `__ztouchplate`, `__gmocappy-probe-screen`, `__multiprobes`, `__LinuxCNC_Remap_M6`, `__7i96`, `__Dell_Optiplex_notes`, `__rpi4mesa7i76e`, `__install`; `electronics__vfd__config`, `__spindle-and-vfd`, `__vfd__Vfd-feedback-no-rs484`, `electronics__on-off-emergency`, `__endstops`, `__enclosure`, `__est`, `__drivers`, `__power-supplies`, `__Servos`, `__pendant`, `__wire-sizing`; `v3__wiring-details`, `v3__Controller`, `v4__Draft_Electronics_Bench_Test`; `Spindles`, `Probing`; `grbl__homing-squaring`, `grbl__probing-and-toolchanging`, `grbl__vfd-control`.
**Skimmed (searched by keyword only, NOT read in full):** `v3__wiring` (e-stop, ferrite, RS-485 isolator lines 109 and 138 only), `controllers__linuxcnc__linuxbasics` (network and power-saving lines), `__bob`, `controllers__Mesa_7i96_Guide`, `controllers__GRBL`, and the other `grbl__*` pages (hardware, firmware, ordering, flexi-hal: no V6 relevance).
**Not read:** `electronics__vfd__yl620a-rs485`, `__spindle-and-vfd__vfds__yl586k`, `__huanyang-hy` (other VFD models, HY already covered by `config`); `electronics__steppers` (open-loop/DM542 steppers; V6 is closed-loop CL57T); `controllers__linuxcnc__showme`; `v3__wiring-archived`.
**Primary sources:** read the Mesa 7I76EU manual only for the RS-485, TB3, output current and watchdog lines (88 pages, not end to end); the CL57T manual V3.0 (not the V4.1 that ships); the GT manual only the parameter groups P0, P1, P2, Pb, PC, selection table and wiring text (Appendix B parameter tables and the Modbus register map did not extract from the PDF text). I did not read Mesa's firmware (login-gated) or a 7I76EU PktUART release, did not read the S-500-48 datasheet or the Schneider LC1D09 datasheet, and made no price check.


Note on the earlier "read in full" list: `electronics__vfd__config`, `__endstops` and `__wire-sizing` were first read truncated; I then read their tails. Nothing in the tails changed a finding (endstops: PNP/NPN wiring, mechanical switch via Cat5 terminal block; wire-sizing: DC fuses per motor pair so a blown fuse does not rack the gantry, a point V6's CL57T supply fusing (E15/E17) should be checked against; vfd config: udev rule for a fixed RS-485 device name, which V6 should use for E24: `/dev/rs485_dongle`).
