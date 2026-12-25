# Phase 1 order waves

**The dated plan is `docs/commissioning-timeline.md`** (first machine movement about 12 September 2027). The old 28-week plan that stood here (4 January to 22 July 2027, fixed gantry, a cast portal, spindle in Wave 1) was removed on 25 Dec 2026; it is in git history.

## Order waves (just in time, D-471, D-472; replaces the four waves of D-94)

Paid from the Student Finance payments: £2,500 of the 4 Jan 2027 payment (Waves 1 to 3, £2,335.56) and all of the 12 Apr 2027 payment, £3,100.12 (Waves 4 to 6, £3,783.06 with `M17`, `M18`; with £164 carried from January that is about £502 short, and about £589 short with JLCCNC delivery of about £87). The owner's balance stays above £500.

**Each wave has a whole week, not a day (owner, 25 Dec 2026, D-506),** so a part that is out of stock or has gone up can be swapped inside the week. In each order week: from the Monday, check stock and price of every line and order what comes from abroad or is short; local shops last; anything not solved by the Sunday goes to the owner.

| Wave | Week, from 18 Jan | Order during | What | £ |
|---|---|---|---|---|
| 1 | 1 | **Mon 18 to Sun 24 Jan 2027** (D-506, was Fri 15 Jan) | Bench first, frame tubes and the tools to measure them, Mesa (D-466, D-469); AliExpress cabinet parts, belts, the Z motor and its basket-mate the 24 V supply, ahead of Chinese New Year (D-487): T02, T03, T04, T05, T06, T07, T09, T10, T11, T12, T13, T18, T19, G16, X01, X02, X05, X06, X10, E01, E05, E07, E08, E09, E13, E17, E18, E21, M10, M15, M16 | £1,177.03 (24 Dec 2026, D-487, D-488; 31 lines) |
| 2 | 2 | Mon 25 to Sun 31 Jan 2027 | Cabinet electrics, X and Y motors and drivers: E04, E06, E12, E23, E24, E31, E32, E34, M09, M14, E35, E36, E37 | £572.04 (25 Dec 2026, D-487 to D-489, D-494, D-497, D-499; second E36 and E32 priced, D-508, D-510; 13 lines) |
| 3 | 7 | Mon 1 to Sun 7 Mar 2027 | Base plate, mould stock, casting materials, curing tent, PPE; E28 (one gland) and E25, same RS order; the rest: G17, F10, F17, F18, F01, F02, F12, F03, F04, F06, F22, F23, F24, X09, X25, X27 | £570.16 (25 Dec 2026, D-487, D-489, D-497, D-502; E29 and most of E28 dropped, D-507; 18 lines) |
| 4 | 15 | Mon 26 Apr to Sun 2 May 2027 | LiMo motion parts (DDP sea) and JLCCNC plates; ask LiMo first about M13, class H and shipping: M01, M02, M03, M05, M08, M13, M12, M17, M18 | £1,100.80 (24 Dec 2026: Z screw 350, D-485; just in time, D-472; 9 lines; M17, M18 quoted 25 Dec 2026, DHL £87.32 for them not included) |
| 5 | 24 | Mon 28 Jun to Sun 4 Jul 2027 | Spindle, VFD, clamp, cooling loop (D-471); machine fasteners; home sensors, cable chain, spindle cable: S01, S02, S03, S05, X18, X20, X21, E10, E14, S04, X26, E38, P07 | £2,055.61 (25 Dec 2026: compressor P07 added, D-505; E38 and X26 added, D-502; S05 hose, D-501; X03 dropped, Z axis screws in X21, D-497; just in time, D-472; 13 lines) |
| 6 | 34 | Mon 6 to Sun 12 Sep 2027 | Fixture plate, tool holders, collets, micrometer, touch probe (D-470); workholding and cutting tools (`tooling-list.md`, D-473, D-474): M11, S06, S07, X22, X23, X24, S13, X28 | £626.65 (25 Dec 2026: S13 and X28 added, D-502; just in time, D-472; X24 tooling £198.12 with the FUYUMIC vise, D-474; 8 lines) |
| | | | **Total** | **£6,142.29** Phase 1 in `docs/bom.csv` (25 Dec 2026, D-510: Waves 1–6 = **£6,102.29**, plus the £40 mini PC already bought, with the micrometer, probe and tooling; Phase 2 = £738.28 after the coolant tank became a bucket and a £14 coolant oil budget was added, D-509; combined Phase 1+2 = **£6,880.57**, £1,380.57 over the £5,500 target; the target stays and the cost pass comes after the CAD is final, D-468) |

3D-printed parts (D-100, docs/printed-parts.md): fan grills, cable grommet and e-stop box can be printed any time before the bench is fitted out (week 8).

Until 16 Dec 2026 there were four waves (D-94: spindle in Wave 1 for an early bench test). D-471 moved the spindle set to late June and D-472 cut the order into six waves to fit the Student Finance payments. E22 (5 V PSU) is shelved (D-91) and not ordered.

Owner-built or DIY (no cost apart from materials): timber bench (materials T03–T15), vibration table, temperature logging, PC, monitor.

## Watch points
- **Before Chinese New Year (6 Feb):** Wave 1 is ordered 3 to 9 days later than planned (D-506), so place its AliExpress and StepperOnline orders on Mon 18 Jan, first.
- **Z motor `M10` and 24 V supply `E05`:** not changed (owner, 25 Dec). `M10` was out of stock on 25 Dec and may be restocked after the holidays: check in the order week. If not, `24E1KBK20-30` fits (`docs/v6-part-a-checks.md`, "In stock instead").
- **Mesa 7i76EU:** £257.74 including import VAT, in Wave 1 (week of 18 January). Needed first for the LinuxCNC bench tests.
- **Spindle, VFD and cooling loop:** Wave 5 (week of 28 June), D-471. About 21 working days, so late July. Check price and delivery again before ordering.
- **LiMo motion parts:** Wave 4 (week of 26 April), by sea, 30 to 45 working days, so about 7 to 28 June. Measure them against the CAD when they arrive.
- **Cold and post-cure:** cure inside a 50 mm PIR-board tent with a 500 W–1 kW thermostat heater: 20 °C for the first 48 h, then 50 °C for 16 h. Log with the temperature probes (curing-heat.md).
- **Slack:** see the timeline.
