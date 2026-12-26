# Commissioning timeline: 16 Dec 2026 to first accurate cuts (written 16 Dec 2026)

This is one dated page from now to a commissioned machine. It is built from `run-up-to-order.md` (work before the order), the old 28-week schedule (hours, about 5 h a week; removed 25 Dec) and `wave1-order-sheet.md`. What each order holds: `phase1-schedule.md`. The two main changes from the old schedule are below.
- **V6 has no portal casting.** The gantry is steel tube on one EG base (`tasks/README.md`, state lines). The weeks set aside for the portal pour are now gantry frame work and buffer.
- **The spindle lead time is Jianken's quote:** 6 working days to make, then about 15 working days to ship (`supplier-messages.md:132`). The "8 to 9 weeks" in the schedule was for the dropped G-Penny kit.
- **Changed 26 Dec 2026 (D-531, D-533):** stages instead of phases, one order per stage. The spindle and all the air parts come after the first moves; the tool rack and the enclosure come before the first cuts.

Exam dates are from the owner's calendar: **EG-2011 Machines and Control, Thu 7 Jan; EG-2013 Thermofluids 2, Thu 14 Jan** (confirm the start times on the exam timetable). The calendar has revision blocks every day from 16 Dec (10:00 to 13:00 and 14:00 to 17:00), so **until 14 Jan the owner only gives short decisions**; Claude and Gemini do the rest. **The first order is in the week after the last exam (D-506).**

**Who:** **O** = owner (orders, payments, logins, pours, hands-on work, approvals). **C** = Claude (decisions put to the owner, CAD, BOM, checks). **G** = Gemini in Antigravity (prices, stock, datasheets, first drafts). *Est.* = estimate, with what it rests on.

## Timeline

| Dates (Mon to Sun) | Work | Who | Duration and source |
|---|---|---|---|
| **16 to 27 Dec** | **Before ordering.** Lines that must not be ordered as they stand are listed in `run-up-to-order.md`, "Purchase order review". | O decides (short answers, evenings); C models and edits the BOM; G finds prices | Steps 1 to 5 of `run-up-to-order.md` |
| 28 Dec to 17 Jan | Baskets: fill them, then re-check prices and stock in the last days (11 to 17 Jan), line by line against the BOM (part number, quantity, shipping, VAT). | G fills and compares; C does the final check; O logs in once | `run-up-to-order.md` step 6 |
| **16 Dec to 14 Jan** | **REVISION AND EXAMS (exams on 7 and 14 Jan). No hands-on CNC work for the owner.** | O | Owner's calendar |
| 16 Dec to 14 Jan | Without the owner: base mould drawing pack (`F10`, D-397), part B of `v6-improvements.md`, assembly rehearsal (plan Task 6), cable routing (Task 5), printed parts. Answers wait in the repo until 18 Jan. | C, G | Est.: these queues are already in `NEXT_PROMPT.md` |
| **18 to 24 Jan** | **Order 1 during this week** (£1,155.13). AliExpress and StepperOnline on the Monday, ahead of Chinese New Year: bench timber and hardware, frame tubes `G16` and measuring tools, Mesa card, memory and disk for the mini PC, AliExpress cabinet parts and home sensors, Z motor. Paid from the 4 Jan Student Finance payment (arrives by 7 Jan; £2,500 of it for the CNC, D-472). | **O pays** | D-506, D-533 |
| **18 to 31 Jan** | **Build the timber bench first** (owner, 16 Dec: it is the work space for everything after). Collect from B&Q Swansea (plywood cut in store), Travis Perkins (timber), Toolstation, Wickes and Screwfix. | O | 6 to 8 h (`bench_cutlist.md`); D-469 |
| **25 to 31 Jan** | **Order 2 during this week** (£663.35): cabinet electrics, X and Y motors and drivers (one StepperOnline order from Germany; its import VAT is in the sum), wire, and the fixture plate `M11` in one order with the backplate `E12` (D-543): its size must be final. | **O pays** | D-533 |
| 25 Jan to 7 Feb | LinuxCNC on the mini-PC, latency test, link to the Mesa (`linuxcnc.md` §5); until the Mesa comes, test with the simulator config. **Get the steel** (K I Metals delivers from Birmingham, delivery not in the sum yet; Express Metals, Swansea, collect only) and **measure the tubes (A1)** on the bench with the straightedge, feelers, level and dial indicator: this decides the rail-seat method (D-455: epoxy levelling, or ground tubes from a quote) by mid-February. | O; C does the sums | 10 h (old schedule) + tubes est. 3 h; D-466 |
| 8 Feb to 7 Mar | Electrical cabinet: DIN layout, PSUs, MCBs, e-stop chain, contactors, drives. Bench tests A to D with the motors (`linuxcnc.md` §6). If the tubes need grinding, send them for the quote now. | O; C reads the results into the config (Task 19) | 20 h |
| **1 to 7 Mar** | **Order 3 during this week** (£553.14): base plate `G17`, mould stock, epoxy, sand, whiting, release, tent, thermostat, the parts cast into the base (`F35` to `F37`), the spindle clamp `S03` to measure. Of the January £2,500: £128.38 left, before `F37`, which has no price yet. | **O pays** | D-533 |
| 1 to 21 Mar | Build the base mould and the vibration table. Y frame and bottom plate ready for the pour; gantry steel cut, drilled, cleaned. **Part B of `v6-improvements.md` settled by 21 Mar:** missing fixings in the BOM (C), a plate-bow test piece and a coolant-seam test on a brick (O), the tent tested empty (O). | O builds and decides; C drawings and BOM | 15 h; steel and part B est. |
| 22 Mar to 4 Apr | Mix bricks A1 to A4 at 10 to 13 % epoxy, with the materials actually bought (`F03` is 1 to 3 mm, part B). Cure **48 h at 18 °C or more**, demould, saw in half, pick the epoxy level. | O pours and judges; C reads the photos | 5.5 h over 3 sessions (`eg-mix-test-plan.md` §5) |
| 5 to 11 Apr | Final mould preparation, release as tested (D-120). | O | 5 h |
| **12 to 25 Apr** | **Cast the BASE.** Materials indoors for 48 h first. Cure **48 h at 18 °C or more** (thermostat 20 °C), then raise 10 °C an hour to 50 °C, **hold 16 h**, cool overnight in the closed tent, then demould. At least about 4 days from pour to demould. | **O pours** (with a helper; about 44 kg of EG, so about 4 batches of 10 to 12 kg, est. 2 h) | `curing-heat.md`; batch size from `eg-mix-test-plan.md` §4, mass from the V6 base (19.66 L) |
| **26 Apr to 2 May** | **Order 4 during this week** (£1,216.41, with JLCCNC delivery): **LiMo** rails, screws, mounts, couplings (sea, 30 to 45 working days, so about 7 to 28 Jun), the **JLCCNC plates** (risers sized from the rail-seat method), belts and pulleys. Paid from the 12 Apr payment (arrives by 15 Apr; all of it for the CNC, D-472). Look at `M13`, class H and shipping on LiMo's site first. | **O pays** | D-472, D-533; JLCCNC about 6 to 11 days plus DHL |
| 26 Apr to 2 May | No hands-on work this week. The gantry frame cannot be assembled yet: its plates are only ordered in the week of 26 April (order 4) and its screws in the week of 28 June (order 5). It goes with the Y axis, 19 Jul to 1 Aug. | O | Audit ORDERS-15, MOTION-8 |
| **3 May to 4 Jul** | **ASSESSMENT PERIODS (owner, 16 Dec). No hands-on CNC work for the owner** (assumed: none at all). The cast base waits. | O | Owner |
| 3 May to 4 Jul | Without the owner: the V6 error budget (`v6-improvements.md` E) and the pass rule for the ±0.02 check; LinuxCNC config fixes from part C; assembly notes. | C, G | Est. |
| **28 Jun to 4 Jul** | **Order 5 during this week** (£250.16): machine screws, cable chains, moving cables, threadlocker and grease, rail seat epoxy `F39` (no price yet). Ordered online at the end of the assessments. | **O pays** | D-533 |
| 5 to 18 Jul | **Rail seats** by the method chosen in February. Epoxy: each pour 48 h at 18 °C or more, then 16 h at 50 °C. Measure, then shim or scrape. Measure the LiMo parts against the CAD. | O | 8 h |
| 19 Jul to 1 Aug | **Structural and mechanical assembly.** Assemble the gantry frame. Y axis: rails, screws, motors, belts. Gantry on the base, squared to Y. | O | 10 h |
| 2 to 15 Aug | X and Z axes, Z plate, brake motor, spindle clamp. | O | 10 h |
| **16 to 22 Aug** | **Order 6 during this week** (£1,879.53): spindle, drive, cooling loop, compressor and all the air parts, once the frame and axes are together. About 21 working days for the spindle, so about 14 Sep. Money: £117.60 short at this point (D-532). | **O pays** | D-533 |
| 16 to 29 Aug | **Electronic assembly.** Wire the machine to the cabinet: motors, sensors, e-stops, Z brake. | O | 10 h |
| 30 Aug to 12 Sep | **First moves.** LinuxCNC on the machine: directions, scale, homing, soft limits; jog every axis (about 12 Sep). About 1 week of slack is inside these two weeks. | O; C fixes the config | 10 h |
| **6 to 12 Sep** | **Order 7 during this week, if the money is there** (£645.18): tool holders, collets, tool rack `A12` and its screws, micrometer, touch probe, vise and cutting tools (`tooling-list.md`). Waits for the job or the loan (D-532); `A12` and `S06` come first, the tool changes are tested from 27 Sep; `S07` is needed by 25 Oct. | **O pays** | D-533 |
| 13 to 26 Sep | **Pneumatic assembly.** Air panel, compressor, spindle in its clamp, drive, cooling loop. Spindle test: turn, seal air, tool release. | O; C the drive settings | Est. two weeks |
| **27 Sep to 3 Oct** | **Order 8 during this week, if the money is there** (£420.05): enclosure, splash tub, door switch, light, coolant loop. If the splash tub cannot go in with the gantry on (must-verify 4.12), it is needed by 19 Jul and moves to order 5. | **O pays** | D-533 |
| 27 Sep to 10 Oct | **Full system test.** Tool rack and tool changes, all interlocks, everything running together, no cutting. | O; C | Est. two weeks |
| 11 to 24 Oct | **Enclosure.** Frame, tub, panels, doors with their switch, coolant. No cut before the doors are on. | O | Est. two weeks |
| 25 to 31 Oct | **Commissioning 1.** Tram and squareness with the dial indicator (`X01`) and square (`X10`). Find where each drive alarms, then set `MAX_VELOCITY` and `MAX_ACCELERATION` to **80 %** of that. | O; C edits `type0.ini` | Est. 5 h; `cnc-books-review.md` note 3 |
| 1 to 7 Nov | **Commissioning 2.** Circle test with the dial indicator (backlash, quadrant spikes, squareness). Fix the mechanics first, then the D-10 screw mapping run and `COMP_FILE`, **warm up first and note the temperature** (5 °C uses up the ±0.02). | O; C | Est. 5 h; `linuxcnc.md` §7, `cnc-course-review.md` item 7 |
| 8 to 14 Nov | **First cuts.** Air cut, then aluminium facing and a pocket, with a spindle warm-up. Do not leave an ISO20 holder in a hot spindle. | O | Est. 5 h; `cnc-books-review.md` note 2 |
| After the first cuts | **Mill the two brass plates (D-493), among the first parts.** Before: draw both as parts (serif strokes under 0.5 mm made thicker), confirm the wording, put the measured travels on the data plate. | C draws; O mills | Not estimated |
| **15 to 21 Nov** | **Accuracy check against ±0.02 mm (D-03).** Calibrate the touch probe (stylus ball and centre offset), cut a test part with probe-before-finish, and measure it **with the micrometer** at the same temperature. **Fully commissioned: about 21 Nov 2027 (estimate). The owner's aim is October (D-532): that needs more than 5 hours a week.** | O measures; C judges against the error budget | Est. 5 h. Micrometer and touch probe to buy (owner, 16 Dec). `v6-improvements.md` E: ±0.02 is **not shown** for V6 yet (class C rails alone about 0.02) |

## Critical path

**Steel in order 1 (week of 18 Jan) → tubes measured by early February, rail-seat method chosen by mid-February → Y frame, bottom plate and base mould (by 21 Mar) → bricks → base cast (12 Apr) → rail seats → axes → wiring → first moves → air and spindle → system test → enclosure → commissioning.** Everything that is cast or assembled waits on the base pour, and the pour waits on the steel and the mould. The LiMo parts (ordered 26 April to 2 May, due about 7 to 28 June) are needed for the axes from 19 July: about three weeks of float.

Off the critical path, with weeks of float: the electrics and LinuxCNC bench work (January to early March; needed on the machine only in late August). **Tight:** the spindle (ordered 16 to 22 Aug, due about 14 Sep, fitted 13 to 26 Sep), and the money for orders 6 to 8.

**The biggest risks to the dates:**
- A grinding turnaround if the tubes are not flat enough (A1). Buying the steel in January (D-466) gives about eight weeks before the 12 Apr pour.
- LiMo's prices or stock changing by 26 Apr (prices last read 2 Dec), or a slow sea crossing: 45 working days lands on 28 Jun, three weeks before the Y axis. Ask LiMo when it will ship as soon as the order is in.
- **Money:** the CNC has £2,500 of the January payment and all of the April one (D-472), £5,600.12 in all. Orders 1 to 5 fit (£1,761.93 left). Order 6 is £117.60 short, all eight £1,182.83 short, before the lines without a price. The gap is closed with a job, else another maintenance loan (D-532). Table: `phase1-schedule.md`.
- A shed colder than 18 °C in April. The tent and heater are bought in order 3; part B asks for an empty test first.
- Semester 1 of the next year may start before the end of commissioning (not checked): commissioning would then share the weeks with term.

## Owner only (nobody else can do these)
- **16 Dec to 14 Jan:** short decisions: rack stop, A12 warehouse, hose, chain, Z motor mount; log in once so the baskets can be refreshed.
- **Payments (one a stage, each during a whole week, D-506, D-533):** order 1 **18 to 24 Jan** £1,155.13, order 2 **25 to 31 Jan** £663.35, order 3 **1 to 7 Mar** £553.14, order 4 **26 Apr to 2 May** £1,216.41, order 5 **28 Jun to 4 Jul** £250.16, order 6 **16 to 22 Aug** £1,879.53, order 7 **6 to 12 Sep** £645.18, order 8 **27 Sep to 3 Oct** £420.05.
- **18 to 31 Jan:** build the bench first (D-469).
- **25 Jan to 7 Feb:** PC set-up; collect the steel, measure the tubes; choose the rail-seat method (D-455) by mid-February.
- **8 Feb to 7 Mar:** cabinet build, bench tests.
- **March:** build the mould; part B tests; **pour the bricks** (22 Mar to 4 Apr) and pick the epoxy level.
- **12 to 25 Apr:** **pour the base.**
- **May and June: assessments, no CNC work.**
- **5 to 18 Jul:** **pour the rail seats.** Then assembly, wiring and commissioning to about 21 Nov (all hands-on).
- **Buy:** micrometer and touch probe chosen (D-470), in order 7.
- **Approvals:** every design change Claude sketches; every message to a seller.

## Owner's answers (16 Dec 2026)
1. **May and June are assessment periods:** blocked out above; everything after the base pour moves by about 7 weeks.
2. **Micrometer:** to buy, for the ±0.02 check. The screw-mapping run (D-10) over 450 mm may still need a longer reference: settle with the error budget.
3. **Touch probe:** to buy; the GX20-12 connector already has a probe pin (`E29`).
4. **Purchase order** (wave contents and timing, tube steel early, the micrometer and probe): reassessed 16 Dec, D-466 to D-472, since 25 Dec eight orders, one per stage (D-533); summary in `run-up-to-order.md`, "Purchase order review".
5. **Lead times** are not tracked: a part only has to arrive before the row that uses it.
