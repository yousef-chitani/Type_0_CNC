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

## Order waves (spread across Phase 1, D-94)

| Wave | Order in week | Date | What | £ |
|---|---|---|---|---|
| 1 | 1 | **15 Jan 2027** (D-465) | Electrical, motors, **Jianken ATC spindle, VFD, clamp and cooling loop** (bench-test indoors): E01, E04, E05, E06, E07, E08, E09, E10, E12, E13, E14, E17, E18, E21, **E23, E24, E25, E28, E29, E30, E31, E32, E33, E34**, S04, **S01, S02, S03, S05**, M09, M10, M14, **M15, M16**; **frame steel G16 and the tools to measure it X01, X02, X05, X06, X10** (D-466: tubes measured in January, rail-seat method chosen by mid-February); **bench T02, T03, T04, T05, T06, T07, T09, T10, T11, T12, T13, T18** (D-469: the bench is built first, B&Q Swansea, Screwfix, Amazon UK) | £3,367.83 (16 Dec 2026, D-466/D-467/D-469: + G16 £263.13 + measuring tools £121.77 + bench £322.41, − LiMo £584.22 to Wave 2; 52 lines, `E32` to price, `E33` an estimate. Before: £3,244.74 on 14 Dec, 40 lines) |
| 2 | 7 | 15 Feb 2027 | Moulds, fasteners: F10, F17, F18, X03, **X18, X20, X21** (Westfield Fasteners, Screwfix, Amazon UK; the bench moved to Wave 1, D-469); **LiMo motion parts M01, M02, M03, M05, M08, M13** (C5 1605 + HGW20CC, DDP sea, D-136/D-414), ordered after LiMo reopens on 15 Feb (D-467) | £781.99 (16 Dec 2026: − G16 £263.13 and − bench £322.41 to Wave 1, + LiMo £584.22 from Wave 1, D-466/D-467/D-469; 13 lines. 12 Dec 2026: live prices X18 £27.81, X20 £5.68 (now £4.96), X21 £50.32, T18 £82.58) |
| 3 | 9 | 01 Mar 2027 | Casting materials, test kit, curing tent: F01, F02, F12, F03, F04, F06, **X09** (PPE), **F22, F23, F24** (foil tape, owner heater, thermostat). The measuring tools moved to Wave 1 (D-466) | £345.35 (16 Dec 2026: − X01, X02, X05, X06, X10 £121.77 to Wave 1, D-466; 10 lines. 11 Dec 2026: F01 +1 × 1.26 kg Ampreg = £177.02) |
| 4 | 13 | 29 Mar 2027 | Aluminium fixture plate, JLCCNC CNC/sheet metal, ISO20-ER16 holders & ER16 collets (D-414, D-418..D-420, D-423, D-425): M11, M12, **M17**, S06, S07, **X22, X23** (micrometer and touch probe, D-470) | £608.98 (16 Dec 2026: + X22 £29.99 + X23 £67.59, D-470; 11 Dec 2026: M12 £229.31 after the shim was dropped, D-431; 10 Dec 2026: 5 lines, M17 Mod Y-Roller plates not priced (owner JLCCNC quote); 9 Dec: M11 £183.71 + M12 £241.74 incl. £108.10 combined DHL Express DDP + S06 £82.32 + S07 £16.06; 0 unpriced) |
| | | | **Total** | **£5,104.15** Phase 1 in `docs/bom.csv` (16 Dec 2026: Waves 1–4 = **£5,104.15** with the micrometer and probe, E32, M17 and M18 to price; Phase 2 = £776.01 after `N02` rose; combined Phase 1+2 = **£5,880.16**, £380.16 over the £5,500 target; the target stays and the cost pass comes after the CAD is final, D-468) |

3D-printed parts (D-100, docs/printed-parts.md): fan grills, cable grommet and e-stop box can be printed any time before the bench is fitted out (week 8).

Wave 5 is gone (D-94): the spindle kit and cooling loop moved to wave 1 so the VFD can be bench-tested early, and the collets (S09) joined wave 4. E22 (5 V PSU) is shelved (D-91) and no longer ordered.

Owner-built or DIY (no cost apart from materials): timber bench (materials T03–T15), vibration table, temperature logging, PC, monitor.

## Watch points
- **Mesa 7i76EU:** £257.74 including import VAT, ordered in wave 1 (week 1). Needed first for the LinuxCNC bench tests.
- **Spindle kit:** ordered in wave 1 (D-94). Shipping was quoted at about 8–9 weeks, so it should arrive in early March, well before it is mounted in week 23. Check the price is still £217.39 + shipping when ordering.
- **LiMo motion parts (D-136):** ordered in wave 1 (4 Jan), DDP sea 30–45 workdays, so they arrive mid-February to early March, in time to be measured before the moulds are finished in week 11. All three screw types use the standard BK12 end, so no stub drawings are needed (D-157, D-182). If they're late, finish the moulds from the datasheet sizes and check the parts against the moulds before casting (week 14).
- **Cold and post-cure:** cure inside a 50 mm PIR-board tent with a 500 W–1 kW thermostat heater: 20 °C for the first 48 h, then 50 °C for 16 h. Log with the temperature probes (curing-heat.md).
- **Slack:** about 1 week of buffer, inside weeks 27–28.
