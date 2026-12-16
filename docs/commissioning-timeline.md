# Commissioning timeline: 16 Dec 2026 to first accurate cuts (written 16 Dec 2026)

This is one dated page from now to a commissioned machine. It is built from `run-up-to-order.md` (work before the order), `phase1-schedule.md` (build weeks, about 5 h a week) and `wave1-order-sheet.md`. **Where the dates here differ from `phase1-schedule.md`, this page wins:** that schedule is older than V6. The two main changes are below.
- **V6 has no portal casting.** The gantry is steel tube on one EG base (`tasks/README.md`, state lines). The weeks set aside for the portal pour are now gantry frame work and buffer.
- **The spindle lead time is Jianken's quote:** 6 working days to make, then about 15 working days to ship (`supplier-messages.md:132`). The "8 to 9 weeks" in the schedule was for the dropped G-Penny kit.

Exam dates are from the owner's calendar: **EG-2011 Machines and Control, Thu 7 Jan; EG-2013 Thermofluids 2, Thu 14 Jan** (confirm the start times on the exam timetable). The calendar has revision blocks every day from 16 Dec (10:00 to 13:00 and 14:00 to 17:00), so **until 14 Jan the owner only gives short decisions**; Claude and Gemini do the rest. **Wave 1 moved to Fri 15 Jan, the day after the last exam (D-465).**

**Who:** **O** = owner (orders, payments, logins, pours, hands-on work, approvals). **C** = Claude (decisions put to the owner, CAD, BOM, checks). **G** = Gemini in Antigravity (prices, stock, datasheets, first drafts). *Est.* = estimate, with what it rests on.

## Timeline

| Dates (Mon to Sun) | Work | Who | Duration and source |
|---|---|---|---|
| **16 to 27 Dec** | **Before ordering.** Wave 1 lines that must not be ordered as they stand (`NEXT_PROMPT.md`): `M13` and `M08` (Z motor bolt 49.5 against 50; HM10 mount, 8 × 10 coupling, D-456), `S04`, `E10`. Still open: `E32` unpriced, `E33` an estimate, rack stop, A12 warehouse, hose and 25 × 77 chain, £268.74 over £5,500. | O decides (short answers, evenings); C models and edits the BOM; G finds prices | Steps 1 to 5 of `run-up-to-order.md` |
| 28 Dec to 14 Jan | Baskets: fill them, then re-check prices and stock in the last days (11 to 14 Jan), line by line against the BOM (part number, quantity, shipping, VAT). | G fills and compares; C does the final check; O logs in once | `run-up-to-order.md` step 6 |
| **16 Dec to 14 Jan** | **REVISION AND EXAMS (exams on 7 and 14 Jan). No hands-on CNC work for the owner.** | O | Owner's calendar |
| 16 Dec to 14 Jan | Without the owner: base mould drawing pack (`F10`, D-397), part B of `v6-improvements.md`, assembly rehearsal (plan Task 6), cable routing (Task 5), printed parts. Answers wait in the repo until 15 Jan. | C, G | Est.: these queues are already in `NEXT_PROMPT.md` |
| **Fri 15 Jan** | **Order Wave 1** (£3,244.74 on 14 Dec, 40 lines). LiMo then has 9 working days to ship before it closes from 28 Jan to 14 Feb. | **O pays** | D-465 |
| 15 to 24 Jan | LinuxCNC on the mini-PC, latency test, link to the Mesa (`linuxcnc.md` §5). Expected arrivals: StepperOnline CN parcel (`E05` pre-order, about 17 days, so about 1 Feb); DE parcel and Mesa (**no lead time in the docs**). Until the Mesa comes, test the install with the simulator config. | O | 10 h (`phase1-schedule.md` weeks 1 and 2, moved past the exams) |
| 25 Jan to 21 Feb | Electrical cabinet: DIN layout, PSUs, MCBs, e-stop chain, contactors, drives. Bench tests A to D (`linuxcnc.md` §6). **Spindle due about 15 Feb** (21 working days from 15 Jan): test the VFD and cooling loop, part E, about 2 h, in late February. | O; C reads the results into the config (Task 19) | 20 h (schedule weeks 3 to 6) |
| **Mon 15 Feb** | **Order Wave 2:** frame steel, bench, mould, fasteners (£784.03). | **O pays** | `phase1-schedule.md` |
| 26 Feb to 19 Mar | **LiMo parts arrive** (rails, screws, mounts): 30 to 45 working days by sea from 15 Jan, so 26 Feb to 19 Mar; **17 Mar to 7 Apr** if they miss the 28 Jan closure (13 working days later). Needed for the axes in late May. | (wait) | `phase1-schedule.md` watch points |
| 15 to 28 Feb | Build the timber bench. When the steel arrives (Wave 2 lead time **not in the docs**), **measure the tubes (A1)**: this decides the rail-seat method (D-455: epoxy levelling, or ground tubes from a quote). | O builds and measures; C does the sums | 6 to 8 h (`bench_cutlist.md`) |
| **Mon 1 Mar** | **Order Wave 3:** epoxy, sand, tent, measuring tools (£467.12). | **O pays** | `phase1-schedule.md` |
| 1 to 21 Mar | Measure the LiMo parts against the CAD and correct the drawings. Build the base mould and the vibration table. Y frame and bottom plate ready for the pour; gantry steel cut, drilled, cleaned. **Part B of `v6-improvements.md` settled by 21 Mar:** missing fixings in the BOM (C), a plate-bow test piece and a coolant-seam test on a brick (O), the tent tested empty (O). | O builds and decides; C drawings and BOM | 15 h (schedule weeks 9 to 11); steel and part B est. |
| 22 Mar to 4 Apr | Mix bricks A1 to A4 at 10 to 13 % epoxy, with the materials actually bought (`F03` is 1 to 3 mm, part B). Cure **48 h at 18 °C or more**, demould, saw in half, pick the epoxy level. | O pours and judges; C reads the photos | 5.5 h over 3 sessions (`eg-mix-test-plan.md` §5) |
| **Mon 29 Mar** | **Order Wave 4:** JLCCNC plates, fixture plate, holders (£511.40). `M12` risers wait for the rail-seat height (A1). | **O pays** | JLCCNC lead time **not in the docs** (est. 2 to 3 weeks, from no source: ask) |
| 5 to 11 Apr | Final mould preparation, release as tested (D-120). | O | 5 h |
| **12 to 25 Apr** | **Cast the BASE.** Materials indoors for 48 h first. Cure **48 h at 18 °C or more** (thermostat 20 °C), then raise 10 °C an hour to 50 °C, **hold 16 h**, cool overnight in the closed tent, then demould. At least about 4 days from pour to demould. | **O pours** (with a helper; about 44 kg of EG, so about 4 batches of 10 to 12 kg, est. 2 h) | `curing-heat.md`; batch size from `eg-mix-test-plan.md` §4, mass from the V6 base (19.66 L) |
| 26 Apr to 9 May | Was the portal pour. Now: gantry frame assembly, then buffer. | O | Est.: freed weeks 17 and 18 |
| 10 to 23 May | **Rail seats** by the method chosen in February. Epoxy: each pour 48 h at 18 °C or more, then 16 h at 50 °C. Measure, then shim or scrape. | O | 8 h (schedule weeks 19 and 20) |
| 24 May to 6 Jun | Y axis: rails, screws, motors, belts. Gantry on the base, squared to Y. | O | 10 h |
| 7 to 20 Jun | X and Z axes, Z plate, brake motor, spindle clamp and spindle. | O | 10 h |
| 21 Jun to 4 Jul | Wire the machine to the cabinet: motors, sensors, e-stops, spindle, cooling, flow switch. | O | 10 h |
| 5 to 18 Jul | LinuxCNC on the machine: directions, scale, homing, soft limits, spindle; jog every axis. **Phase 1 done: the machine moves (22 Jul).** About 1 week of slack is inside these two weeks. | O; C fixes the config | 10 h (schedule weeks 27 and 28) |
| 26 Jul to 1 Aug | **Commissioning 1.** Tram and squareness with the dial indicator (`X01`) and square (`X10`). Find where each drive alarms, then set `MAX_VELOCITY` and `MAX_ACCELERATION` to **80 %** of that. | O; C edits `type0.ini` | Est. 5 h; `cnc-books-review.md` note 3 |
| 2 to 8 Aug | **Commissioning 2.** Circle test with the dial indicator (backlash, quadrant spikes, squareness). Fix the mechanics first, then the D-10 screw mapping run and `COMP_FILE`, **warm up first and note the temperature** (5 °C uses up the ±0.02). | O; C | Est. 5 h; `linuxcnc.md` §7, `cnc-course-review.md` item 7 |
| 9 to 15 Aug | **First cuts.** Air cut, then aluminium facing and a pocket, with a spindle warm-up. Do not leave an ISO20 holder in a hot spindle. | O | Est. 5 h; `cnc-books-review.md` note 2 |
| **16 to 22 Aug** | **Accuracy check against ±0.02 mm (D-03).** Cut a test part and measure it at the same temperature. Probe before the finish pass if a probe is bought. **Fully commissioned: about 22 Aug 2027 (estimate).** | O measures; C judges against the error budget | Est. 5 h. `v6-improvements.md` E: ±0.02 is **not shown** for V6 yet (class C rails alone about 0.02; finest tool reads 0.01); a V6 error budget is still to do |

## Critical path

**Wave 2 steel (15 Feb) → tubes measured, rail-seat method chosen → Y frame, bottom plate and base mould (by 21 Mar) → bricks → base cast (12 Apr) → rail seats → axes → wiring → LinuxCNC → commissioning.** Everything that is cast or assembled waits on the base pour, and the pour waits on the steel and the mould. The LiMo parts (due 26 Feb to 19 Mar, or up to 7 Apr after the closure) are needed for the axes in late May, so they still have weeks of float.

Off the critical path, with weeks of float: the electrics and LinuxCNC bench work (January and February; needed on the machine only in June) and Waves 3 and 4.

**The biggest risks to the dates:**
- Steel arriving late, or a grinding turnaround if the tubes are not flat enough (A1). This would squeeze the 12 Apr pour.
- LiMo not shipping in the 9 working days before its 28 Jan closure, which would push arrival to as late as 7 Apr. Ask LiMo when it will ship as soon as the order is in.
- A shed colder than 18 °C in April. The tent and heater are bought in Wave 3; part B asks for an empty test first.
- No length standard for the ±0.02 check (see question 2).

## Owner only (nobody else can do these)
- **16 Dec to 14 Jan:** short decisions: rack stop, A12 warehouse, hose, chain, Z motor mount; log in once so the baskets can be refreshed.
- **Payments:** Wave 1 on **15 Jan**, Wave 2 on **15 Feb**, Wave 3 on **1 Mar**, Wave 4 on **29 Mar**.
- **15 Jan to 21 Feb:** PC set-up, cabinet build, bench tests, spindle test.
- **February:** build the bench; measure the tubes; choose the rail-seat method (D-455).
- **March:** build the mould; part B tests; **pour the bricks** (22 Mar to 4 Apr) and pick the epoxy level.
- **12 to 25 Apr:** **pour the base.**
- **May:** **pour the rail seats.** Then assembly, wiring and commissioning (all hands-on).
- **Approvals:** every design change Claude sketches; every message to a seller.

## Open questions for the owner
1. **Semester 2:** any exams, deadlines or a placement between April and August? The base pour (12 to 25 Apr) and assembly (May to July) assume about 5 h a week.
2. **Accuracy check:** the BOM has a 0.01 mm dial indicator, a level, a 500 mm straightedge and a square, but **no length standard or micrometer** (and class C rails alone run to about 0.02: ask LiMo for class H?) for the D-10 mapping run and the ±0.02 check. What will you measure with, and what counts as a pass?
3. **Touch probe:** buy one for probe-before-finish (none in the BOM), or leave it for later?
4. **Tube steel first?** A1 says to get the tubes before the order and measure them, but they are in Wave 2 (15 Feb). Should the tube steel be ordered in January, so the rail-seat choice (and any grinding) is not squeezed against the 12 Apr pour?
5. **Lead times not in the docs:** Mesa (USA), StepperOnline DE, JLCCNC, the Wave 2 steel, and whether Jianken also closes for Chinese New Year. Should Gemini ask these when it checks the baskets?
