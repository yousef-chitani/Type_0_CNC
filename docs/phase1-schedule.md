# The eight orders

**The dated plan is `docs/commissioning-timeline.md`** (first machine movement about 12 September 2027, everything finished about 21 November). Phase 1 and Phase 2 are gone since 25 Dec 2026: the build has stages (D-531), and each stage has one order (D-533). The file keeps its old name so that links to it still work. The old waves are in git history; what was wrong with them is in `docs/wave-review-2026-12-25.md`.

**Stages:** benchtop, drilled, structural, mechanical and electronic assembly, first moves, pneumatic assembly, full system test, enclosure and commissioning. In `docs/bom.csv`, `stage` is where a part is first used and `order` is when it is bought.

## Orders

**Each order has a whole week, not a day (D-506),** so a part that is out of stock or dearer can be swapped inside the week. From the Monday: check stock and price of every line, and order what comes from abroad or is short; local shops last; anything not solved by the Sunday goes to the owner. **An order is not paid until its lines in `docs/must-verify.md` are ticked (D-511).**

| Order | Order during | What | Lines | £ |
|---|---|---|---|---|
| 1 | 18 to 24 Jan 2027 | Benchtop, steel to drill, mini PC, first electronics | M10, E01, E05, E25, E28, E07, E08, E10, E13, E18, E21, T02, T03, T04, T05, T06, T07, T09, T10, T11, T12, T13, X01, X02, X05, X10, X06, G16, T18, E39, E40 | £1,162.56 |
| 2 | 25 to 31 Jan 2027 | Electronics and motors; the fixture plate, with the backplate | M09, M14, E17, E23, E06, E12, E31, E32, E34, E35, E37, E38, E41, E42, E44, E45, E46, M11 | £665.29 |
| 3 | 1 to 7 Mar 2027 | Structure: base plate, mould, casting | F01, F02, F03, F04, F06, F10, F12, F17, F18, F22, F23, F24, S03, G17, X25, X27, F35, F36, F37, X30 | £554.12 |
| 4 | 26 Apr to 2 May 2027 | Mechanics: rails, screws, plates | M01, M02, M03, M05, M08, M15, M16, M12, M17, M18, M13, M19 | £1,216.61 |
| 5 | 28 Jun to 4 Jul 2027 | Mechanics: screws, chains, rail seats | E14, X18, X20, X21, E36, X26, E43, F39, X29 | £292.13 |
| 6 | 16 to 22 Aug 2027 | Pneumatics and spindle | S01, S02, S04, S05, P01, P02, P03, P05, P06, P07, E24, E09 | £1,880.02 |
| 7 | 6 to 12 Sep 2027 | System test: tool rack, holders, tooling | S06, S07, S13, A05, A12, X22, X24, X28, X23 | £618.47 |
| 8 | 27 Sep to 3 Oct 2027 | Enclosure and coolant | E15, N01, N02, N03, S10 | £421.85 |

**Total £6,851.05** in `docs/bom.csv`: the eight orders £6,811.05 and the £40 mini PC, already bought. The target is £5,500 (D-468). `python tools/bom_orders.py` checks that every line to buy is in one order and that this table agrees.

**Not priced yet, so in no sum:** `F37` (base plate studs: 12 M8 countersunk screws from below, with a nut each, order 3); `F39` (rail seats: levelling epoxy, or grinding, order 5); two sets of screws in `X29` (2 M6 of the Z motor mount, 8 M5 of the rack cylinder mounts, order 5; its grub screws are priced).

## Money
| | £ |
|---|---|
| January payment, the part for the CNC (D-472) | 2,500.00 |
| Orders 1 to 3 | 2,381.97 |
| Left | 118.03 |
| April payment, all of it (D-472) | 3,100.12 |
| Orders 4 and 5 | 1,508.74 |
| Left before order 6 | 1,709.41 |
| Order 6 (spindle and air) | 1,880.02 |
| **Short by 22 August** | **170.61** |
| Orders 7 and 8 | 1,040.32 |
| **Short in all** | **1,210.93** |

The gap is closed with a job; failing that, with another maintenance loan (D-532). Orders 7 and 8 wait for that money.

3D-printed parts (D-100, `docs/printed-parts.md`): fan grills, cable grommet and e-stop box can be printed any time before the bench is fitted out. The rest that costs nothing (made, owned, or inside another line) has no order number in `docs/bom.csv`.

## Watch points
- **Before Chinese New Year (6 Feb):** place the AliExpress and StepperOnline orders of order 1 on Mon 18 Jan, first.
- **Z motor `M10` and 24 V supply `E05`:** `M10` was out of stock on 25 Dec: check in the order week. If it is not back, `24E1KBK20-30` fits (`docs/v6-part-a-checks.md`, "In stock instead").
- **Mesa 7i76EU:** £257.74 including import VAT. Needed first for the LinuxCNC bench tests.
- **No RS order any more** (D-541, D-546): `T02` is from another shop, `E25` and `E28` are from Amazon.
- **One TLC order in order 2:** `E17`, `E31`, `E35`, `E46`, £60.92; delivery is free from £60, so do not drop a line.
- **Spindle clamp `S03`** is in order 3: measure its holes before the plates of order 4 are ordered.
- **LiMo:** order 4, by sea, 30 to 45 working days, so about 7 to 28 June. Measure the parts against the CAD when they arrive.
- **Spindle:** order 6, about 21 working days, so about 14 September. Check price and delivery again before ordering. The Chinese holiday (1 to 7 October) is close behind.
- **Cold and post-cure:** cure inside a 50 mm PIR-board tent with a 500 W to 1 kW thermostat heater: 20 °C for the first 48 h, then 50 °C for 16 h. Log with the temperature probes (`curing-heat.md`).
