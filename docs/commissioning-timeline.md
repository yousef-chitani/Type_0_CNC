# Commissioning timeline: 16 Dec 2026 to first accurate cuts (written 16 Dec 2026)

This is one dated page from now to a commissioned machine. It is built from `run-up-to-order.md` (work before the order), `phase1-schedule.md` (build weeks, about 5 h a week) and `wave1-order-sheet.md`. **Where the dates here differ from `phase1-schedule.md`, this page wins:** that schedule is older than V6. The two main changes are below.
- **V6 has no portal casting.** The gantry is steel tube on one EG base (`tasks/README.md`, state lines). The weeks set aside for the portal pour are now gantry frame work and buffer.
- **The spindle lead time is Jianken's quote:** 6 working days to make, then about 15 working days to ship (`supplier-messages.md:132`). The "8 to 9 weeks" in the schedule was for the dropped G-Penny kit.

Exam dates are from the owner's calendar: **EG-2011 Machines and Control, Thu 7 Jan; EG-2013 Thermofluids 2, Thu 14 Jan** (confirm the start times on the exam timetable). The calendar has revision blocks every day from 16 Dec (10:00 to 13:00 and 14:00 to 17:00), so **until 14 Jan the owner only gives short decisions**; Claude and Gemini do the rest. **Wave 1 moved to Fri 15 Jan, the day after the last exam (D-465).**

**Who:** **O** = owner (orders, payments, logins, pours, hands-on work, approvals). **C** = Claude (decisions put to the owner, CAD, BOM, checks). **G** = Gemini in Antigravity (prices, stock, datasheets, first drafts). *Est.* = estimate, with what it rests on.

## Timeline

| Dates (Mon to Sun) | Work | Who | Duration and source |
|---|---|---|---|
| **16 to 27 Dec** | **Before ordering.** Wave 1 lines that must not be ordered as they stand: `S04` (only with the chain), `E10` (1.2 m leads to lengthen), `E32` unpriced, `E33` an estimate (`run-up-to-order.md`, "Purchase order review"). `M13` and `M08` moved to Wave 2 with LiMo (D-467). Also open: rack stop, A12 warehouse, hose and 25 × 77 chain, £282.58 over £5,500. | O decides (short answers, evenings); C models and edits the BOM; G finds prices | Steps 1 to 5 of `run-up-to-order.md` |
| 28 Dec to 14 Jan | Baskets: fill them, then re-check prices and stock in the last days (11 to 14 Jan), line by line against the BOM (part number, quantity, shipping, VAT). | G fills and compares; C does the final check; O logs in once | `run-up-to-order.md` step 6 |
| **16 Dec to 14 Jan** | **REVISION AND EXAMS (exams on 7 and 14 Jan). No hands-on CNC work for the owner.** | O | Owner's calendar |
| 16 Dec to 14 Jan | Without the owner: base mould drawing pack (`F10`, D-397), part B of `v6-improvements.md`, assembly rehearsal (plan Task 6), cable routing (Task 5), printed parts. Answers wait in the repo until 15 Jan. | C, G | Est.: these queues are already in `NEXT_PROMPT.md` |
| **Fri 15 Jan** | **Order Wave 1** (£3,367.83 on 16 Dec, 52 lines): electrics, motors, spindle, **bench timber and hardware** (D-469), **frame steel `G16` and the measuring tools** (D-466). LiMo is no longer in it (D-467). | **O pays** | D-465 |
| **15 to 24 Jan** | **Build the timber bench first** (owner, 16 Dec: it is the work space for everything after). Collect from B&Q Swansea (plywood cut in store) and Screwfix. | O | 6 to 8 h (`bench_cutlist.md`); D-469 |
| 25 Jan to 7 Feb | LinuxCNC on the mini-PC, latency test, link to the Mesa (`linuxcnc.md` §5); until the Mesa comes, test with the simulator config. **Collect the steel** (K I Metals and Express Metals, Swansea, collect only) and **measure the tubes (A1)** on the bench with the straightedge, feelers, level and dial indicator: this decides the rail-seat method (D-455: epoxy levelling, or ground tubes from a quote) by mid-February. | O; C does the sums | 10 h (`phase1-schedule.md` weeks 1 and 2) + tubes est. 3 h; D-466 |
| 8 Feb to 7 Mar | Electrical cabinet: DIN layout, PSUs, MCBs, e-stop chain, contactors, drives. Bench tests A to D (`linuxcnc.md` §6). **Spindle due about 15 Feb** (21 working days from 15 Jan): test the VFD and cooling loop, part E, about 2 h. If the tubes need grinding, send them for the quote now. | O; C reads the results into the config (Task 19) | 20 h (schedule weeks 3 to 6) |
| **Mon 15 Feb** | **Order Wave 2:** mould, fasteners and **LiMo** (rails, screws, mounts, couplings), £781.99 (the bench moved to Wave 1, D-469). LiMo reopens on 15 Feb after its 28 Jan closure; ask it first about the motor holes (`M13`), class H rails and shipping, so its lines are settled before paying. | **O pays** | D-467 |
| about 29 Mar to 19 Apr | **LiMo parts arrive** (rails, screws, mounts): 30 to 45 working days by sea from 15 Feb. Needed for the axes in mid-July. | (wait) | `phase1-schedule.md` watch points; D-467 |
| **Mon 1 Mar** | **Order Wave 3:** epoxy, sand, tent, PPE (£345.35; the measuring tools went to Wave 1, D-466). | **O pays** | `phase1-schedule.md` |
| 1 to 21 Mar | Build the base mould and the vibration table. Y frame and bottom plate ready for the pour; gantry steel cut, drilled, cleaned. **Part B of `v6-improvements.md` settled by 21 Mar:** missing fixings in the BOM (C), a plate-bow test piece and a coolant-seam test on a brick (O), the tent tested empty (O). | O builds and decides; C drawings and BOM | 15 h (schedule weeks 9 to 11); steel and part B est. |
| 22 Mar to 4 Apr | Mix bricks A1 to A4 at 10 to 13 % epoxy, with the materials actually bought (`F03` is 1 to 3 mm, part B). Cure **48 h at 18 °C or more**, demould, saw in half, pick the epoxy level. | O pours and judges; C reads the photos | 5.5 h over 3 sessions (`eg-mix-test-plan.md` §5) |
| **Mon 29 Mar** | **Order Wave 4:** JLCCNC plates, fixture plate, holders (£511.40). `M12` risers wait for the rail-seat height (A1). | **O pays** | JLCCNC lead time **not in the docs** (est. 2 to 3 weeks, from no source: ask) |
| 5 to 11 Apr | Final mould preparation, release as tested (D-120). | O | 5 h |
| **12 to 25 Apr** | **Cast the BASE.** Materials indoors for 48 h first. Cure **48 h at 18 °C or more** (thermostat 20 °C), then raise 10 °C an hour to 50 °C, **hold 16 h**, cool overnight in the closed tent, then demould. At least about 4 days from pour to demould. | **O pours** (with a helper; about 44 kg of EG, so about 4 batches of 10 to 12 kg, est. 2 h) | `curing-heat.md`; batch size from `eg-mix-test-plan.md` §4, mass from the V6 base (19.66 L) |
| 26 Apr to 2 May | Was the portal pour. Now: gantry frame assembly; measure the LiMo parts (arrived about 29 Mar to 19 Apr) against the CAD and correct the drawings. | O | Est.: freed week 17 |
| **3 May to 4 Jul** | **ASSESSMENT PERIODS (owner, 16 Dec). No hands-on CNC work for the owner** (assumed: none at all). The cast base waits. | O | Owner |
| 3 May to 4 Jul | Without the owner: the V6 error budget (`v6-improvements.md` E) and the pass rule for the ±0.02 check; LinuxCNC config fixes from part C; assembly notes. | C, G | Est. |
| 5 to 18 Jul | **Rail seats** by the method chosen in February. Epoxy: each pour 48 h at 18 °C or more, then 16 h at 50 °C. Measure, then shim or scrape. | O | 8 h (schedule weeks 19 and 20) |
| 19 Jul to 1 Aug | Y axis: rails, screws, motors, belts. Gantry on the base, squared to Y. | O | 10 h |
| 2 to 15 Aug | X and Z axes, Z plate, brake motor, spindle clamp and spindle. | O | 10 h |
| 16 to 29 Aug | Wire the machine to the cabinet: motors, sensors, e-stops, spindle, cooling, flow switch. | O | 10 h |
| 30 Aug to 12 Sep | LinuxCNC on the machine: directions, scale, homing, soft limits, spindle; jog every axis. **Phase 1 done: the machine moves (about 12 Sep; was 22 Jul before the assessment block).** About 1 week of slack is inside these two weeks. | O; C fixes the config | 10 h (schedule weeks 27 and 28) |
| 13 to 19 Sep | **Commissioning 1.** Tram and squareness with the dial indicator (`X01`) and square (`X10`). Find where each drive alarms, then set `MAX_VELOCITY` and `MAX_ACCELERATION` to **80 %** of that. | O; C edits `type0.ini` | Est. 5 h; `cnc-books-review.md` note 3 |
| 20 to 26 Sep | **Commissioning 2.** Circle test with the dial indicator (backlash, quadrant spikes, squareness). Fix the mechanics first, then the D-10 screw mapping run and `COMP_FILE`, **warm up first and note the temperature** (5 °C uses up the ±0.02). | O; C | Est. 5 h; `linuxcnc.md` §7, `cnc-course-review.md` item 7 |
| 27 Sep to 3 Oct | **First cuts.** Air cut, then aluminium facing and a pocket, with a spindle warm-up. Do not leave an ISO20 holder in a hot spindle. | O | Est. 5 h; `cnc-books-review.md` note 2 |
| **4 to 10 Oct** | **Accuracy check against ±0.02 mm (D-03).** Calibrate the touch probe (stylus ball and centre offset), cut a test part with probe-before-finish, and measure it **with the micrometer** at the same temperature. **Fully commissioned: about 10 Oct 2027 (estimate).** | O measures; C judges against the error budget | Est. 5 h. Micrometer and touch probe to buy (owner, 16 Dec). `v6-improvements.md` E: ±0.02 is **not shown** for V6 yet (class C rails alone about 0.02) |

## Critical path

**Steel in Wave 1 (15 Jan) → tubes measured by early February, rail-seat method chosen by mid-February → Y frame, bottom plate and base mould (by 21 Mar) → bricks → base cast (12 Apr) → rail seats → axes → wiring → LinuxCNC → commissioning.** Everything that is cast or assembled waits on the base pour, and the pour waits on the steel and the mould. The LiMo parts (ordered 15 Feb, due about 29 Mar to 19 Apr) are needed for the axes in mid-July, so they still have weeks of float.

Off the critical path, with weeks of float: the electrics and LinuxCNC bench work (January to early March; needed on the machine only in late August) and Waves 3 and 4.

**The biggest risks to the dates:**
- A grinding turnaround if the tubes are not flat enough (A1). Buying the steel in January (D-466) gives about eight weeks before the 12 Apr pour.
- LiMo's prices or stock changing by 15 Feb (prices last read 2 Dec). Ask LiMo when it will ship as soon as the order is in.
- A shed colder than 18 °C in April. The tent and heater are bought in Wave 3; part B asks for an empty test first.
- Semester 1 of the next year may start before 10 Oct (not checked): commissioning would then share the weeks with term.

## Owner only (nobody else can do these)
- **16 Dec to 14 Jan:** short decisions: rack stop, A12 warehouse, hose, chain, Z motor mount; log in once so the baskets can be refreshed.
- **Payments:** Wave 1 on **15 Jan** (with the steel, then collect it), Wave 2 on **15 Feb** (with LiMo), Wave 3 on **1 Mar**, Wave 4 on **29 Mar**.
- **15 to 24 Jan:** build the bench first (D-469).
- **25 Jan to 7 Feb:** PC set-up; collect the steel, measure the tubes; choose the rail-seat method (D-455) by mid-February.
- **8 Feb to 7 Mar:** cabinet build, bench tests, spindle test.
- **March:** build the mould; part B tests; **pour the bricks** (22 Mar to 4 Apr) and pick the epoxy level.
- **12 to 25 Apr:** **pour the base.**
- **May and June: assessments, no CNC work.**
- **5 to 18 Jul:** **pour the rail seats.** Then assembly, wiring and commissioning to about 10 Oct (all hands-on).
- **Buy:** a micrometer and a touch probe (in the purchase-order review).
- **Approvals:** every design change Claude sketches; every message to a seller.

## Owner's answers (16 Dec 2026)
1. **May and June are assessment periods:** blocked out above; everything after the base pour moves by about 7 weeks.
2. **Micrometer:** to buy, for the ±0.02 check. The screw-mapping run (D-10) over 450 mm may still need a longer reference: settle with the error budget.
3. **Touch probe:** to buy; the GX20-12 connector already has a probe pin (`E29`).
4. **Purchase order** (wave contents and timing, tube steel early, the micrometer and probe): reassessed 16 Dec, D-466 onwards; summary in `run-up-to-order.md`, "Purchase order review".
5. **Lead times** are not tracked: a part only has to arrive before the row that uses it.
