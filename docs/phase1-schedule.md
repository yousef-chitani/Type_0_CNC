# Phase 1 schedule (D-90)

**4 January 2027 → 22 July 2027** (28 weeks, about 5 h/week ≈ 140 h). **Done = the machine moves under LinuxCNC.** Built and run in the shed for now (the flat limits apply when moving out).

Castings are planned for April–May: the epoxy needs about **20 °C** to cure, then a post-cure in the tent (D-117; times from the chosen resin's datasheet, see curing-heat.md). Use a heater and an insulated cover in the shed if it is colder. Test bricks can cure indoors.

## Plan

| Weeks | Dates | Work | About h |
|---|---|---|---|
| 1–2 | 04 Jan – 17 Jan | Order wave 1. Install LinuxCNC on the mini-PC, latency test, connect the Mesa 7i76EU | 10 |
| 3–6 | 18 Jan – 14 Feb | Electrical cabinet: DIN layout, PSUs, isolator/MCBs, e-stop safety chain, contactor, drivers. Bench-test all 3 motors from LinuxCNC on the bench (docs/linuxcnc.md section 6, parts A–D) | 20 |
| before 1 | Nov – Dec 2026 | **Full CAD assembly (task 4, D-102)**: first version done (`docs/assembly.md`); refine in Fusion and send back, then mould drawings (task 5) | (owner review) |
| 7–8 | 15 Feb – 28 Feb | Order wave 2 (now includes the motion parts, D-103). Build the timber bench (top 785 mm, D-97: cad/v2/out/bench_cutlist.md, about 6–8 h) | 10 |
| (on arrival, about week 9–10) | early March | Spindle kit (ordered in wave 1, about 8–9 weeks shipping): bench-test the VFD, spindle and cooling loop from LinuxCNC (docs/linuxcnc.md section 6, part E). About 2 h, fits beside the mould work | (2) |
| 9–11 | 01 Mar – 21 Mar | Order wave 3. **Measure the received rails, screws, BK/BF supports and nut housings against the assembly; correct the mould drawings if needed.** Build the base and portal moulds (MDF, CLS, insert bars on jig bolts, Y-screw channel, PVC cores, sleeves). Build the tyre vibration table | 15 |
| 12–13 | 22 Mar – 04 Apr | Mix bricks only (D-160, `eg-mix-test-plan.md`): A1–A4 at 10–13 % epoxy (Ampreg 30, blend P1, hand-tamped), judged on surface and voids. Fix the mix. Order wave 4 | 10 |
| 14 | 05 Apr – 11 Apr | Final mould prep, release as tested (D-120) | 5 |
| 15–16 | 12 Apr – 25 Apr | Cast the BASE (tent + thermostat at 20 °C), 48 h or more at ≥ 18 °C, post-cure 16 h at 50 °C, cool, demould (curing-heat.md) | 8 |
| 17–18 | 26 Apr – 09 May | Cast the PORTAL, same cure and post-cure, demould. Inspect both castings | 8 |
| 19–20 | 10 May – 23 May | Rail-seat levelling pours (base Y seats, portal X seats), cure, post-cure, measure, shim or scrape | 8 |
| 21–22 | 24 May – 06 Jun | Y axis: rails, screw, motor, table. Portal onto the base: bolt on dry, shim the feet, square X to Y (D-132, D-133) | 10 |
| 23–24 | 07 Jun – 20 Jun | X and Z axes: rails, screws, saddle, Z plate, brake motor, spindle clamp + spindle | 10 |
| 25–26 | 21 Jun – 04 Jul | Machine wiring to the cabinet: motor cables, homing sensors, e-stops, spindle + cooling loop, flow switch | 10 |
| 27–28 | 05 Jul – 18 Jul | LinuxCNC on the machine (config already written, D-92): directions, steps, homing, soft limits, spindle. Jog all axes. **Done 22 July** | 10 |
| | | **Total** | **134** |

## Order waves (just in time, D-471, D-472; replaces the four waves of D-94)

Paid from the Student Finance payments: £2,500 of the 4 Jan 2027 payment (Waves 1 to 3, £2,267.60) and all of the 12 Apr 2027 payment, £3,100.12 (Waves 4 to 6, £3,034.65 + `M17`, `M18`; about £298 left for those two, with £232 carried from January). The owner's balance stays above £500.

| Wave | Order in week | Date | What | £ |
|---|---|---|---|---|
| 1 | 1 | **Fri 15 Jan 2027** (D-465) | Bench first, frame tubes and the tools to measure them, Mesa (D-466, D-469); AliExpress cabinet parts, belts, the Z motor and its basket-mate the 24 V supply, ahead of Chinese New Year (D-487): T02, T03, T04, T05, T06, T07, T09, T10, T11, T12, T13, T18, T19, G16, X01, X02, X05, X06, X10, E01, E05, E07, E08, E09, E13, E17, E18, E21, M10, M15, M16 | £1,177.03 (24 Dec 2026, D-487, D-488; 31 lines) |
| 2 | 3 | Mon 25 Jan 2027 | Cabinet electrics, X and Y motors and drivers: E04, E06, E12, E23, E24, E31, E32, E34, M09, M14 | £471.68 (24 Dec 2026, D-487 to D-489; 10 lines; to price: E32) |
| 3 | 9 | Mon 01 Mar 2027 | Base plate, mould stock, casting materials, curing tent, PPE; held until the cable entry is drawn: E28, E29 (and E25, same RS order); the rest: G17, F10, F17, F18, F01, F02, F12, F03, F04, F06, F22, F23, F24, X09 | £618.89 (24 Dec 2026, D-487, D-489; 17 lines) |
| 4 | 17 | Mon 26 Apr 2027 | LiMo motion parts (DDP sea) and JLCCNC plates; ask LiMo first about M13, class H and shipping: M01, M02, M03, M05, M08, M13, M12, M17, M18 | £816.94 (24 Dec 2026: Z screw 350, D-485; just in time, D-472; 9 lines; to price: M17, M18) |
| 5 | 26 | Mon 28 Jun 2027 | Spindle, VFD, clamp, cooling loop (D-471); machine fasteners; home sensors, cable chain, spindle cable: S01, S02, S03, S05, X03, X18, X20, X21, E10, E14, S04 | £1,639.92 (18 Dec 2026: E14 MHTNC chains £59.18, D-475; just in time, D-472; 11 lines) |
| 6 | 36 | Mon 06 Sep 2027 | Fixture plate, tool holders, collets, micrometer, touch probe (D-470); workholding and cutting tools (`tooling-list.md`, D-473, D-474): M11, S06, S07, X22, X23, X24 | £577.79 (16 Dec 2026, just in time, D-472; 5 lines; X24 tooling £198.12 with the FUYUMIC vise, D-474) |
| | | | **Total** | **£5,342.25** Phase 1 in `docs/bom.csv` (24 Dec 2026, D-491: Waves 1–6 = **£5,302.25**, plus the £40 mini PC already bought, with the micrometer, probe and tooling, E32, M17 and M18 to price; Phase 2 = £776.01 after `N02` rose; combined Phase 1+2 = **£6,118.26**, £618.26 over the £5,500 target; the target stays and the cost pass comes after the CAD is final, D-468) |

3D-printed parts (D-100, docs/printed-parts.md): fan grills, cable grommet and e-stop box can be printed any time before the bench is fitted out (week 8).

Until 16 Dec 2026 there were four waves (D-94: spindle in Wave 1 for an early bench test). D-471 moved the spindle set to late June and D-472 cut the order into six waves to fit the Student Finance payments. E22 (5 V PSU) is shelved (D-91) and not ordered.

Owner-built or DIY (no cost apart from materials): timber bench (materials T03–T15), vibration table, temperature logging, PC, monitor.

## Watch points
- **Mesa 7i76EU:** £257.74 including import VAT, ordered in wave 1 (week 1). Needed first for the LinuxCNC bench tests.
- **Spindle kit:** ordered in wave 1 (D-94). Shipping was quoted at about 8–9 weeks, so it should arrive in early March, well before it is mounted in week 23. Check the price is still £217.39 + shipping when ordering.
- **LiMo motion parts (D-136):** ordered in wave 1 (4 Jan), DDP sea 30–45 workdays, so they arrive mid-February to early March, in time to be measured before the moulds are finished in week 11. All three screw types use the standard BK12 end, so no stub drawings are needed (D-157, D-182). If they're late, finish the moulds from the datasheet sizes and check the parts against the moulds before casting (week 14).
- **Cold and post-cure:** cure inside a 50 mm PIR-board tent with a 500 W–1 kW thermostat heater: 20 °C for the first 48 h, then 50 °C for 16 h. Log with the temperature probes (curing-heat.md).
- **Slack:** about 1 week of buffer, inside weeks 27–28.
