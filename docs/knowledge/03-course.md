# 03 - Hendrixx CNC course, full pass for V6

Read-only. Nothing in D:/Repos/Type_0_CNC was changed. Calculations: `know/calc/v6calc.py`. Maker data fetched by curl: `know/hiwin/hg.txt` (HIWIN HG/QH catalogue GW-11-6-EN-2302-K), `know/hiwin/inst.txt` (HIWIN installation manual G99UE02-2506), `know/hiwin/jk.txt` (Jianken spindle operation manual, 2019).
Course root: `.../scratchpad/course/repo/`. Section files are cited as module/file.
Confidence tags: verified = I checked the maker document or did the arithmetic from repo numbers; source says so = only the course or a document says it; inference = my reasoning, assumptions stated.

The course contradicts itself and has wrong formulas (see the last section). Every number below is re-derived from mechanics, not copied from the course.

---

## Findings, most useful to V6 first

### F1. The +-0.02 target depends on a "mapping run" but no instrument for it is in the BOM
- What: D-10, D-414 and `docs/spec-gaps.md` line 24 say the +-0.02 target "needs the mapping run on the built machine", and `docs/linuxcnc.md` plans a COMP_FILE per joint. Nothing says what measures the screw error or what it is compared with. Course Module 21 (21_8, ISO 230 section) describes the standard method: a reference of known accuracy, a measurement every 25 to 50 mm, forward and back, 3 to 5 runs, then a compensation table.
- Evidence: `docs/bom.csv` has X01 (lever dial test indicator, 0.01 mm resolution), X05 (500 mm straightedge, 0.033 mm/m) and X06 (feelers from 0.04 mm). No gauge blocks, no 0.001 mm plunger indicator, no step gauge, no laser. The C5 lead accuracy of the LiMo screws is not in the repo (price-check-task-16 says the site does not state it).
- V6 today: unspecified. A 0.01 mm lever indicator cannot show a +-0.02 error with any confidence (a 0.01 mm division is half the tolerance band).
- Do: choose the method before the machine is built. Cheapest likely option: a 0.001 mm plunger indicator on a magnetic base plus a gauge block set (or a step set made from the blocks) for the 725 mm axes, using the block stack as the reference. Price not checked; it could go to Antigravity.
- Cost/effort: unknown (not priced). Effort a few hours per axis.
- Before 4 Jan order? Not an order item for the machine itself, but if gauge blocks and the indicator are wanted in the same order, decide first.
- Confidence: verified that the repo has no such item (grep of bom.csv, io-list.md, linuxcnc.md); the method is source says so (course 21_8).

### F2. BOM X20 specifies A2-70 stainless M5 rail screws; HIWIN's torque would exceed their yield
- What: HIWIN's table of rail bolt torque for steel/iron is M5 8.83 N.m (installation manual, Table 11; the table gives no bolt class). A2-70 has Rp0.2 450 MPa, tensile stress area for M5 14.2 mm2, so yield force = 450 x 14.2 = 6.4 kN.
- Arithmetic: preload F = T/(K d). At K = 0.2, d = 5 mm: 8.83 / (0.2 x 0.005) = 8.8 kN = 138 % of yield. At K = 0.15 it is 11.8 kN = 184 %. 70 % of yield is 4.5 kN, so T = 0.7 x 6.4 kN x 0.2 x 5 mm = 4.5 N.m (3.4 N.m at K = 0.15). For comparison 12.9 screws at 8.83 N.m are 57 to 75 % of yield.
- Evidence: `docs/bom.csv` X20 (M5x20 A2-70 stainless, 44 pcs); `docs/v5-rail-seats.md` quotes 8.8 N.m without the grade; I searched D-257, D-305, D-311 and found no reason for A2-70. `know/hiwin/inst.txt` Table 11. The course appendix D.2.4 gives 4.5 N.m for 20 mm rail, grade 12.9, but Module 1 1.12 says M8 at 22 N.m for HGR20/25, which is wrong for HGR20 (M5).
- V6 today: the screws would either be torqued to HIWIN's value (yield) or to an unrecorded lower value (less clamp than HIWIN assumes).
- Do: either buy 12.9 or 8.8 M5 screws for the rails, or record 3.4 to 4.5 N.m for A2-70 and accept lower clamping (stainless in a steel/epoxy seat also galls at high torque). Thread engagement in the 6 mm RHS wall passes (shear estimate about 13 kN, above bolt yield).
- Cost/effort: a few pounds. Effort: one BOM line change.
- Before 4 Jan order? Yes, X20 is an order line.
- Confidence: verified (HIWIN table, arithmetic); K is an assumption (inference).

### F3. Stepper torque at the planned speed is very likely well below rated (48 V, 2.6 mH)
- What: the repo assumes 1200 rpm (6 m/min on a 5 mm lead; `docs/z-axis-assessment.md` line 62 area, D-13 wants 6 to 7 m/min) with the 24HS40 on a CL57T at 48 V. First-order check:
  - Inductive limit alone: I_max = V / (2 pi f_e L) with f_e = (rpm/60) x 50 pole pairs. Current 5 A, L 2.6 mH, V 48: f_e = 48 / (2 pi x 2.6e-3 x 5) = 588 Hz = 706 rpm = 3.5 m/min.
  - Back-EMF constant: K = 4 Nm / (sqrt2 x 5 A) = 0.566 V.s/rad; at 1200 rpm (125.7 rad/s) this is about 71 V, more than the 48 V supply.
  - A first-order voltage-limit solve gives full torque only up to about 510 rpm (2.5 m/min).
- Evidence: `cad/vendor/24hs40_motor.pdf` (2.6 mH, 0.6 ohm, 5 A, 4 Nm, no torque-speed curve, no shaft radial-load limit). Course Module 4 4_4 uses Ke = 0.03 V.s/rad, which is wrong by 19 times and gives the false impression that 1200 rpm at 48 V is easy. The course's appendix C table (NEMA 23, 3 Nm, 1.2 Nm at 1000 rpm, 48 V) is generic and not for this motor.
- V6 today: the LinuxCNC bring-up (2 m/min) is inside the limit. The 6 to 7 m/min target is not verified by any curve. Acceleration torque is small (0.06 to 0.07 Nm per Y motor at 2 m/s2), so what drops is the cutting-force headroom at speed.
- Do: get the torque-speed curve for 24HS40-5004D-E1000 at 48 V from StepperOnline (question for the supplier), or measure it on the bench (run to stall, find the speed where thrust collapses). Until then plan on 3 to 3.5 m/min for cutting and treat 6 m/min as rapids only. A 60 V supply would raise it, but check the CL57T limit (not checked here).
- Cost/effort: free (email) or an hour on the bench.
- Before 4 Jan order? Only if a higher-voltage PSU would be wanted; the PSU is an order item.
- Confidence: inference, first-order (ignores drive current-loop behaviour and mid-band resonance). Direction is robust.

### F4. Spindle: power at the 6000 rpm floor is only about 0.55 kW
- What: D-417 enforces a 6000 rpm (100 Hz) floor. V/f drive at constant torque (0.875 Nm = 2.2 kW / 24000 rpm x 9549) gives P = T x rpm / 9549: 0.55 kW at 6000, 0.73 at 8000, 1.10 at 12000, 1.65 at 18000, 2.20 at 24000.
- Material removal at 75 % efficiency: mild steel (specific energy 2.4 J/mm3) about 10 cm3/min at 6000 rpm and 41 cm3/min at 24000; aluminium (0.9 J/mm3) about 27.5 and 110 cm3/min. These are rough (my inference) but the ratio is the point.
- Evidence: `docs/decisions.md` D-39 (25 % more torque - true but power falls with rpm), D-417; Jianken manual (`know/hiwin/jk.txt` lines 99 to 103, 212): constant-torque V/f graph. The repo never states power at the floor. The JGL-80/2.2R24-20 is rated 24000 rpm, 400 Hz, 220 V.
- V6 today: floor chosen for the motor cooling/torque but the cutting capability at that speed is not stated.
- Do: write the cut table by speed (feeds and depth) from the power curve, not from the 2.2 kW headline. Steel cuts want the high end of the speed range with a small cutter.
- Cost/effort: none.
- Before 4 Jan order? No.
- Confidence: constant-torque assumption is inference; arithmetic verified.

### F5. Spindle manual items the repo does not yet have
Source: Jianken operation manual `know/hiwin/jk.txt` lines 245 to 381 (my copy; document title OperationManual2019.pdf).
- VFD to spindle cable: "better no more than 200 cm". BOM S04 and cable schedule C10 are a 5 m screened cable. V6 today is 2.5 times that. Do: ask Jianken or the seller whether 5 m with the screened cable and a motor-side choke is acceptable, or shorten the run (the VFD location is a layout item).
- Cooling water: 0.5 L/(kW.min), minimum flow 1.5 L/min; tank "with anti rust". The repo's flow switch (D-33, D-38) is there; a threshold of 1.5 L/min is not recorded. Do: check the flow-switch trip point and the pump (S05) flow at the head height.
- Run-in for a new spindle: raise from low to high rpm "about an hour for raising every 10000 rpm". That is 2 to 3 hours of stepped running in the commissioning plan. Not in `docs/linuxcnc.md` (step 15 only proves the VFD).
- VFD settings: overload 120 % of rated current, overload time 8 s, accel and decel 10 to 12 s. Check the Huanyang GT-2R2G-2 settings in `docs/electrical.md` (not in the PD list I read); a short stop time also matters for any door lock (F9).
- Stop order: cut the spindle power, then the water only when it has fully stopped; blow the water out of the jacket with air for long storage; replace the grease after 6 months of storage.
- Air seal at 0.1 to 0.15 MPa must be on "all the time" including at rest. Repo A02 regulator is 1.0 bar = 0.1 MPa (inside the range, the lower end). Also 0.6 to 0.7 MPa for the drawbar and 0.4 to 0.5 for cone clean (A03, A04). The air filter should be 25 micron.
- Spindle starts only when the "tool clamped" sensor is on (manual section 2.6): the repo has IN11/IN12 for this (C62). Check it is wired into the spindle enable, not only read.
- Confidence: source says so (the manufacturer's own manual). Not verified by test.

### F6. Gantry beam thermal bow: 6 to 8 um per kelvin of top-bottom gradient (course formula is inverted)
- Derivation: a gradient dT across depth h gives curvature kappa = alpha dT / h. Simply supported span L: midspan sag = alpha dT L2 / (8 h); end slope = alpha dT L / h. The course (M1 1.7 / 4.3) has h/L, which is wrong by (L/h)2: for L = 700, h = 120 about 34 times, in the deflection.
- Numbers (alpha 11.5e-6, steel): L 700: 5.9 um per K; 810: 7.9 um per K. 2 K: 11.7 um (L 700) or 15.7 um (810). 0.5 K: 2.9 um at 700.
- V6 today: beam SHS 120x120x8, 810 long. No repo document calculates this. The earlier "5 C thermal growth" finding is about growth; the gradient bow is different and is larger against a +-0.02 target. A gradient arises from sun on one face of the shed, a draught, or the spindle's warm side.
- Do: keep the beam out of direct sun and draught (a cover or the enclosure helps); allow a warm-up and measure a Z-height sag at the middle of X over an hour early in commissioning. This is cheap to test.
- Confidence: verified (derivation); the gradient size is an assumption.

### F7. Motor shaft radial load from the Y belt (D-389) is not checked
- What: the pulley sits directly on the 24HS40 shaft (D-389). Radial load = T_tight + T_slack for a 1:1 drive. Belt pull per D-331: working pull 570 N rating, 251 N at 4 Nm (pitch dia 31.83 mm). With pretension the shaft sees about 2 x pretension plus the tooth load; a course-style 10 to 20 % of 570 N pretension gives 114 to 228 N as pretension alone, and for a loop both strands add.
- A typical NEMA 23/24 radial limit is about 75 N at the shaft end (unverified: the repo datasheet has no figure). The repo checked the belt rating (D-331) but not the motor bearing.
- Do: ask StepperOnline for the radial and axial load limits of the 24HS40; if close, use a pulley bearing support (outboard bearing) or lower pretension (a 300 mm loop with a short span needs very little pretension at the 251 N working pull; check the idler or tensioner).
- Related: belt slack of 0.2 mm appears on the axis as 0.2 x 0.05 = 10 um (lead 5 mm / pulley circumference 100 mm), and the motor-mounted encoder cannot see it. The config has BACKLASH = 0; the mapping run covers it only if measured in both directions.
- Confidence: radial load number is inference; datasheet limit is unverified (not found).

### F8. Screw buckling: thin margin if the BK12 gives no fixity
- Euler F = pi2 E I / (K L)2, I = pi d4 / 64 (root dia), K = 1.0 pinned-pinned, 0.7 fixed-pinned.
- 1605, L 725, root 12.8 mm: pinned-pinned 5,196 N against stall thrust 2 pi eta T / lead = 2 pi x 0.9 x 4 / 0.005 = 4,524 N (ratio 1.15, i.e. very thin); K = 0.7: 10,604 N (2.34). Root 13.2: 5,876 and 11,993 N.
- 1204, L 300, root 9.5: 9,207 N against 4,241 N (2.17); K = 0.7: 18,791 N (4.43).
- The repo has no buckling check (`tools/v4_sizes.py`, `v5_sizes.py` check whip only).
- Real loads are far below stall: cutting thrust is a few hundred newtons, so this matters only for a crash against a hard stop or a jam. The motor current limit sets the stall thrust.
- Do: add a note that the crash case is covered by a CL57T peak current limit, or by the soft limits and a mechanical bumper before the hard stop. A pair of BK12/BF12 is not a true fixed-fixed.
- Confidence: verified (arithmetic); real fixity is unknown.

### F9. Door interlock part has no safety rating (E15)
- Evidence: `docs/bom.csv` E15 "CZ-93B key interlock, 2 NC. No safety standard stated"; `linuxcnc/type0/hm2.hal:86` door input "not wired yet"; D-47 puts the door interlock in stage 2. Course Module 6 6_11: ISO 14119 coded switch, dual channel, solenoid guard locking, release delay 2 to 5 s after stop.
- V6 today: E06 is a hardwired latching E-stop circuit from the E07 contactor (D-446 says a cheap relay is still to be priced for the Z brake). The spindle coasts for tens of seconds from 24000 rpm; the manual's 10 to 12 s decel is the only data point. A key interlock that only drops the enable lets the door open on a spinning tool.
- Do: for a home machine the practical option is a guard lock (solenoid) or a delay on opening, or a warning label and a stop-time measurement before relying on a non-locking switch. Opinion, not a standard requirement for a self-built machine.
- Cost/effort: a solenoid lock is a few pounds to tens of pounds (not priced).
- Before 4 Jan order? Only if the part is changed.
- Confidence: facts verified (BOM); the need is my opinion.

### F10. Gantry yaw sensitivity and the Y1/Y2 mapping gap
- Tool error at X = +-225 for a Y1-Y2 difference dy: theta = dy / S, S about 730 mm. dy = 10 um gives 3.1 um; 30 um gives 9.2 um; 65 um gives 20 um. The course (M3 2.10) halves this formula (L_g), which is wrong.
- V6 today: two separate C5 screws plus two belts can differ by tens of um over 725 mm. A per-joint COMP_FILE is planned but there is nothing on how to measure Y1 against Y2 (the same instrument gap as F1). The home switches for squaring are in (E10, D-156).
- Do: map Y1 and Y2 separately with the indicator on the gantry at each end, and square by the home switches.
- Confidence: verified (arithmetic).

### F11. First resonance is unmeasured and should be a day-one test
- Beam alone: k = 48EI / L3 at L 700 = 221 N/um; free first mode about 760 Hz; with 20 to 40 kg at midspan about 336 to 436 Hz. The beam is not the limiter (pass; the older docs/beam-assessment.md gave 0.9 um at 200 N, same conclusion on older geometry).
- Drive stiffness: screw alone k = A E / L = 90 / 54 / 39 N/um at L = 0.3 / 0.5 / 0.7 m. My rough Y estimate with assumed nut and bearing stiffness (two screws, 65 kg) is 135 to 170 Hz (inference, assumption-heavy).
- Spindle balance (excitation): at 24000 rpm the forcing frequency sweeps 100 to 400 Hz across the speed range, crossing likely modes. For a 0.3 kg ER holder, G6.3 gives e = 2.5 um, 0.75 g.mm, 4.75 N; G2.5 gives 1.9 N; G1.0 gives 0.75 N.
- Do: tap-test with a phone accelerometer app (no instrument cost) at commissioning; buy G2.5 or better balanced collet nuts and holders.
- Confidence: beam verified; drive and gantry mode inference.

---

## Checks that PASS (and whether the repo did them)

| Check | V6 result | Repo did it? |
|---|---|---|
| Screw whip 1605 L 725, root 12.8 | fixed-pinned 4,636 rpm, 80 % = 3,709 (about 18.5 m/min); pinned-pinned 2,968, 80 % = 2,374; root 13.2: 3,825 at 80 % | Yes: `tools/v5_sizes.py` `critical_rpm` (3,433 rpm at 750 mm); matches |
| Screw whip 1204 L 300 | fixed-pinned 20,096 (80 % = 16,076) rpm | Yes in principle (z-axis-assessment) |
| DN value (16 mm x rpm) | 16 x 3,440 = 55,040; at 1200 rpm 19,200 | No; far inside typical limits |
| Reflected inertia | load/rotor = 0.33 to 0.43 (Y, two motors, 50 to 100 kg), 0.31 to 0.39 (X), 0.11 to 0.12 (Z); screw J 3.66e-5 kg.m2 (16 mm solid, 725); rotor 1.6e-4 kg.m2 | No. Pass; far below 3 to 5. Moving mass is not in the repo (my range 50 to 100 kg for Y) |
| Accel torque | 0.06 to 0.07 Nm per Y motor at 2 m/s2 (of 4 Nm) | No |
| Rail life HG20C (C 27,100 N, 50 km basis) | P 500 N: 7.96e6 km; 1000 N: 9.95e5 km; 2000 N: 1.24e5 km; 5000 N: 7,961 km. Hand-estimated block load about 450 N gives about 1e7 km | No. Pass by orders of magnitude. LiMo's C rating is unverified; HIWIN HG used as proxy |
| Rail radial stiffness | HG_20C at ZA: 460 N/um per block (Z0 232, ZB 678); HG_15C ZA 365 | No. Verified from catalogue |
| Z brake vs gravity | 12 to 25 kg gives 0.08 to 0.17 Nm at motor vs 2.8 Nm brake (factor 16 to 34). Stepper detent about 0.106 Nm, about equal to the gravity load, so the brake is needed | D-93 has the brake |
| Beam stiffness | see F11 | Yes, older geometry |
| Thread strip M5 in 6 mm wall | passes | No |

HIWIN preload (verified, catalogue): Z0 0 to 0.02 C, ZA 0.05 to 0.07 C (medium, a standard class), ZB over 0.1 C. HG_20C C = 27,100 N, C0 = 36,680 N. The course says ZA is "custom" and uses 5/10/15 %: both wrong against HIWIN.

---

## Course content with no new value for V6 (checked against the repo)
- Module 1 1.9 epoxy flatbar and 1.10 polymer concrete: supports the known rail-seat gap (V6 has no plan for flat seats); nothing new.
- Module 20.8 coolant types: V6 has no coolant fluid spec at all (no type, concentration, refractometer, biocide in bom.csv, decisions.md, docs/v6-*.md); the course says nothing about polycarbonate compatibility. This is a gap the course cannot fill.
- Module 21.5 probes and setters: `docs/io-list.md` already lists a tool setter and touch probe.
- Module 14 and 19 (LinuxCNC, tuning, G64 blending, notch filter): with step/dir closed-loop drives LinuxCNC sees no real following error; the CL57T alarm inputs (IN15/16, D-284) are the protection. G64 P with a tolerance is documented in the course (19.9 lines 116 to 145) and is relevant only when tuning path accuracy; the config has no G64 setting recorded. The course's notch-filter example (Q = 6.67 at 247 Hz) is for servos with a tuned loop and does not apply to step/dir.
- Module 6 6_4 e-stop: category 3 dual-channel relay. V6 has a hardwired dual-channel design (E06, E08 2 NC, D-84, D-446). The course's stopping-distance example (15 m/min, 19 mm) does not apply: V6 runs at 2 m/min at bring-up.
- Appendix D D.5 lubrication: contradicts M1 and M3 (see below); ball screw lubrication was already known ("no grease" finding).
- Grounding (13.5): `docs/v6-cable-schedule.md` lines 52 to 54 already show PE bonding of the frame and a flexible PE strap to the gantry because "rollers and blocks are not a reliable earth". The course says the same; C41 and C42 are "not in BOM": a PE strap line may need adding (not verified in the BOM).

---

## Wrong or risky claims in the sources

Course:
1. Three different critical-speed formulas that contradict each other: M1 1.4 n = 4.76e6 k d / L2 (k = 1.57/2.23/3.14); M2 2.3 / 3.3 n = k_f x 1e6 d_r / L2 (k_f 3.14/3.56/4.73); M3 3_2 n = 4.76e6 k d (k 0.25/1.0/1.36). All are 18 to 50 times too low. For the V6 725 mm 1605 screw they give about 87 to 260 rpm; the true value is 4,636 rpm (3,709 at 80 %). The fixity ratios are also wrong. M2's example gives 249 rpm for a 20 mm screw at 500 mm; the true value is about 13,000 rpm. Correct form: n = (beta L)2 / L2 x sqrt(E/rho) x (d/4) x 60 / (2 pi) (about 1.21e8 d / L2 pinned-pinned; x 1.562 fixed-pinned; x 2.27 fixed-fixed). Appendix D.1.2 uses omega = pi / L2 sqrt(EI/m) (correct form for pinned-pinned) but its table (RM1605 3800 rpm at 1 m) is not consistent with it.
2. Thermal bending angle M1 1.7 / 4.3 has h/L where it should be L/h (see F6).
3. Beam first-mode examples use wrong I (4.2e7 or 1.2e7 mm4 instead of about 8.85e6 for 100x150x6), bad arithmetic and a cantilever beta (1.875) labelled "simply supported". M2 uses I = 3.52e-6 m4 for SHS 120x120x8; the true value is 7.53e-6 m4.
4. Rail life: 50 km in M1 12.2 but 100 km in M3 5.2.1 (HIWIN uses 50 km). M1's example adds preload to P linearly (P = F + 0.1 C), which is wrong. The course calls ZA "custom" (HIWIN: standard medium class) and uses 5/10/15 % for Z0/Z1/Z2 (HIWIN: Z0 up to 0.02 C, ZA 0.05 to 0.07 C, ZB over 0.1 C). Appendix D.2.3 says ZA is 3 to 6 % of C0, ZB 6 to 10 %, ZC 10 to 13 % - a third version, and its "ZA light, ZB standard milling" advice contradicts HIWIN's catalogue.
5. Rail bolts: M1 1.12 says M8 at 22 N.m for HGR20/25; HGR20 uses M5 (HIWIN 8.83 N.m iron). Appendix D.2.4 says M5 4.5 N.m (class 12.9) for 20 mm: differs from HIWIN by a factor of 2.
6. Damping: zeta and eta are mixed (M1 1.4: welded steel zeta below 0.1 / Q 10; M1 1.6: 0.002 to 0.005); Q = 1/eta in the table is off by a factor of 2.
7. Stepper example in M4 4_4 uses Ke = 0.03 V.s/rad. For the 24HS40 it is about 0.57 (F3).
8. Dual-drive yaw M3 2.10: theta = dx / (2 L_g) (halved).
9. Grease: M1 500 to 1000 km / 2 to 3 cc per block; M3 100 km or 6 months; D.5.2 oil 2 to 3 drops every 100 km; the PrintNC wiki says 0.5 cm3 per block. Do not use any of these without the HIWIN lubrication table.
10. M2 says ER collets are "not suitable for ATC" and "limited to about 25,000 rpm". V6 uses ISO20-ER16 at 24,000 rpm, at that limit (the ER holder balance grade matters, F11).
11. M2 reflected-inertia claim "10 to 50 times motor inertia": false here (0.1 to 0.6).
12. M3 belt example: tooth-jump and creep logic is muddled and the course notes its own impossible result.
13. Appendix C.3.1 sizing example: uses a 15 kg plasma gantry with a 10 mm lead and calls "1.2 N.m at 1200 rpm" from an unrelated generic table. Not applicable to the 24HS40 at 48 V (F3).
14. Appendix D.1.1: C7 and C10 both have lead accuracy +-52 um/300 mm (a table error); C5 +-23 um/300 mm is the ISO 3408 figure for ground screws and is not what a rolled "C5" from a general seller may deliver.
15. M6 6_4: e-stop "Z-axis brake must engage before power removal" is stated as a requirement; for a stepper Z with a power-off brake (D-93, D-446) the brake engages on power loss. The two statements conflict only if the brake is energise-to-release, which is the repo's design.
16. Appendix D.1.5 bearing naming: "FK/FF supported" uses deep groove bearings; the V6 BF12 is a floating block with a deep-groove bearing, so it gives radial support only. The course does not note that BK12 fixity is imperfect (F8).
17. HIWIN catalogue (maker) vs course: where they differ I used HIWIN. The HIWIN text extraction garbled the preload table columns; I read the HG_20C line, which was clear.

Repo and V6 data, risky as it stands: the M5 A2-70 rail screws (F2); the 5 m VFD cable (F5); the unrated key interlock (F9).

---

## What I read / did not read

Read (full or the sections that bear on V6):
- Module 1: 1_4 (4.2 to 4.4), 1_5, 1_6, 1_7, 1_9, 1_10, 1_12, 1_14.
- Module 2: 2_1, 2_2 (2.7, 2.8), 2_3 (3.3).
- Module 3: 3_2 (2.3 to 2.19), 3_5, 3_6.
- Module 4: 4_4, 4_5, 4_6 (safety, e-stop).
- Module 6: 6_4, 6_5, 6_7, 6_8, 6_11 (door interlock, coolant flow interlock).
- Module 13: 13.5 grounding (bonding), earlier pass covered part.
- Module 19: 19.7 motion profiles (headings and the S-curve section), 19.9 (blending), 19.10 (LinuxCNC parts by grep).
- Module 20.8 coolant; Module 21: 21_8 (ISO 230), 21_5 (probes).
- Module 14: grep only.
- Appendices: A (material properties, epoxy granite lines), C (stepper curves, C.3.1 sizing), D (linear motion, screws, rails, lubrication), G (headings only), J (headings only), earlier pass: H and the skill checklist.
- Repo: `docs/cnc-course-review.md`, z-axis-assessment, machine-assessment, z-plate-stiffness, beam-assessment, v5-rail-seats, requirements, decisions (D-10, 13, 33, 38, 39, 47, 84, 93, 156, 331, 389, 414, 417, 424, 446 and others), bom.csv (M01 to M16, S01, S02, S04, S05, E06 to E21, G16, X01, X05, X06, X20, X21), io-list, linuxcnc.md and `linuxcnc/type0/` ini and hal, spec-gaps, design-issues, v6-cable-schedule, electrical.md, `cad/vendor/24hs40_motor.pdf`, `tools/v5_sizes.py`.
- Maker documents fetched by curl: HIWIN HG/QH catalogue, HIWIN installation manual, Jianken spindle operation manual (a copy hosted on the LinuxCNC forum; it is the generic JGL range, so I cited only the lines that are the same across the range; the exact JGL-80/2.2R24-20 data sheet is not in the repo).

Not read in depth (off-topic for V6 or no time): Modules 5, 7 to 12, 15 to 18, 22 to 26 (plasma, laser, waterjet, robots, FDM, G-code, materials, business, lean), Module 19 tuning sections beyond the above, appendices B, E, F, I, K to Q, appendix G and J bodies (headings only), Module 4.10 commissioning.
Not available: a torque-speed curve and shaft load limit for the 24HS40; the LiMo C5 lead accuracy and dynamic rating; the V6 moving mass; the exact JGL-80/2.2R24-20 curve; the HG stiffness for the LiMo rails (HIWIN used as proxy).
