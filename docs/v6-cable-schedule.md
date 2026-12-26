# V6 cable and hose schedule (Task 5, D-437): DRAFT for the owner, 12 Dec 2026

**State: step 1 of plan Task 5 drafted, colours approved (D-449), nothing routed in Fusion. Fluid runs go first (D-451).** Sources, newest first: `docs/bom.csv` (8 to 12 Dec), the live `Type_0_v6` (version 63), D-409 to D-417, `docs/electrical.md`. Where they disagree the newest is used and the point is listed under "Owner to decide".

**Missing before routing:** outside diameters and bend radii (asked of Antigravity 12 Dec) and a STEP of the cable chain (none in `cad/vendor/`). No stand-ins.

**18 Dec 2026: `docs/v6-cable-runs.csv`** holds each run's cable outside diameter, bend radius (with source) and both end points on the real bodies in `Type_0_v6`, from Antigravity (chat `83d1d076`), **not yet checked by Claude**. Gaps: StepperOnline, AliExpress, eBay and Alibaba pages were blocked (motor, encoder, sensor, pump cables); several ends are not modelled (13 A plugs, pump, Z brake leads, safety relay `E06`, bench e-stop, PE block); VFD, PSUs, PC and others are boxes without terminals. The backplate parts sit in a component named "(Unsaved)".

## Route points in the model (mm)
| Point | X, Y, Z |
|---|---|
| Electronics backplate (upper bay, right) | X 367 to 517, Y -50 to 770, Z 542 to 872 |
| Cable entry hood (D-507, in `Type_0_v6.1` from version 13; replaces the box of D-500 and D-504) | signal only, over the 65 hole at (530, 80) (D-480): X 484 to 576, Y 2 to 158, Z 74 to 112; open front and back, sills at Y 24 and 136 up to Z 84 |
| Bulkhead connectors, on the bay floor | stepper plugs X 625; signal plugs X 698; plate Z 532; plugs hang to about Z 500, PowerCON plugs to Z 449 |
| Spindle EMC gland | 660, 695, 532 |
| Y chain, right side (X 423 to 519, D-503) | fixed end Y 626.5, Z 130; moving end on the gantry Y 526.5, Z 280 (gantry at home), 460 of travel assumed |
| X chain, behind the gantry (Y 696.5 to 792.5, D-503) | fixed end X 257, Z 360; moving end X -205, Z 510 (spindle at X -235) |
| Both chains | 150 between the lower run's underside and the upper run's: twice the 75 bend radius |

**Zones:** A = upper bay, fixed. B = lower right bay, fixed. C = left side and front, fixed. Y = through the Y chain. XY = through the Y chain and the X chain.

## Runs
**Every core with its pins, size, colour and length: `docs/v6-wire-list.csv` (25 Dec 2026, checked by `tools/twin/wires.py`).** Where it differs from the table below, the wire list is newer. It replaces `docs/v6-cable-runs.csv`, which is for the old cabinet.

Screens are joined at the cabinet end only. Every screened cable's screen goes to its connector's metal shell, not to a pin.

**Motor plugs (maker's drawings, 24 Dec, D-490).** X, Y1, Y2 and Z all have 300 mm leads: motor on a 4-pin GX16 female plug (1 A+, 2 A-, 3 B+, 4 B-), encoder on a 15-pin DB male plug (1 EA+, 2 VCC, 3 GND, 11 EB+, 12 EB-, 13 EA-). The Z brake is two bare wires, 180 long (red +, black -). The GX20-4 and GX16-6 entries in C12 to C15 and C50 to C53 do not mate with these. **Since D-507 (proposed) there are no sockets at the bench:** the extension cables have a plug at the motor end only and loose wires at the drive end (maker's drawings), so they run straight to the drives (D-508).

**GX16, GX20 and PowerCON in this table are history (D-507):** no plugs are bought, every cable runs straight to its terminal.

| ID | From | To | Bulkhead | Cable (cores used) | Zone | Colour | BOM |
|---|---|---|---|---|---|---|---|
| **Mains, 230 V** | | | | | | | |
| C01 | 13 A plug | rotary isolator, HMI console | none: rear bay panel (D-508) | 3-core flex, 11.9 | B | brown | `E35` |
| C02 | isolator | MCBs C16, C6, C6 | none: rear, with the power (D-508) | 3-core flex, 11.9 | B | brown | `E35` |
| C03 | C02 at the cabinet | MCBs C16, C6, C6 | - | 1.5 mm² singles | A | brown | `E13` |
| C04 | C16 | EMC filter `E09`, contactor `E07` poles 1 and 2, VFD | - | 1.5 mm² | A | brown | `E13` |
| C05 | C6 | contactor pole 3, 48 V PSU `E04` | - | 1.5 mm² | A | brown | `E13` |
| C06 | C6 | 24 V PSU `E05`; exhaust fan `E18` | - | 1.5 mm² | A | brown | `E13` |
| C07 | pump relay `E23` | coolant pump `S10` | PowerCON OUT | 3-core flex | A, B | brown | plug `E28`; pump's own lead |
| C08 | third breaker | spindle cooling pump `S05` | third PowerCON OUT, to add | pump's own lead | B | brown | `S05` |
| C09 | own plug | PC and monitor | - | their own leads | A, B | brown | `E02`, `E03` |
| **Spindle** | | | | | | | |
| C10 | VFD U, V, W, PE | spindle plug | M20 EMC gland | 4 x 1.5 screened (4) | XY | red | `S04` |
| **48 V and motor phases** | | | | | | | |
| C11 | 48 V PSU | 4 x CL57T | - | one pair each | A | orange | not in BOM (`E13` has 1.5 mm² for mains and 18 AWG for 24 V) |
| C12 | drive X | X motor, right end of the gantry | none: rear, with the power (D-508) | motor cable (4) | Y | orange | `E14`, not priced |
| C13 | drive Y1 | Y1 motor, front left | none: up into the Y1 tube (D-508) | motor cable (4) | B, C | orange | `E14`, not priced |
| C14 | drive Y2 | Y2 motor, front right | none: up into the Y2 tube (D-508) | motor cable (4) | B | orange | `E14`, not priced |
| C15 | drive Z | Z motor, top of the Z axis | none: rear, with the power (D-508) | motor cable (4) | XY | orange | `E14`, not priced |
| **24 V** | | | | | | | |
| C20 | 24 V PSU | Wago rail, Mesa TB1 (2 A fuse) and TB3, relay, contactor coil | - | 18 AWG | A | dark blue | `E13` |
| C21 | Mesa OUT1 through the safety contact (question 1) | Z brake, TVS `E25` across the coil | GX16-8 (2) | 2-core | XY | dark blue | not in BOM |
| C22 | Mesa OUT4, 5, 6 and 2 more | 5 valve coils on the air panel | GX16-8 (5 + common) | 6-core | B | dark blue | Phase 2, not in BOM |
| C23 | 24 V, switch not decided | LED bar `N03`, roof | none free | 2-core | A or B, roof | dark blue | Phase 2, not in BOM |
| **E-stop and door** | | | | | | | |
| C30 | safety circuit | e-stop, start, stop, HMI console | GX16-6 | see pin check: 8 needed | B | yellow | `E08`, `E21`, `E34` |
| C32 | safety circuit | door interlock `E15`, roof front (0, -64, 856) | GX20-12 (4) | 4-core | B, roof | yellow | Phase 2, not in BOM |
| **Earth** | | | | | | | |
| C40 | PE terminal | backplate, divider, VFD, PSUs, doors | - | green-yellow | A | green | `E13` |
| C41 | PE terminal | base bottom plate, Y frame, enclosure frame, bulkhead plate | not shown | green-yellow | B | green | not in BOM |
| C42 | Y frame | gantry (the rollers and blocks are not a reliable earth) | - | green-yellow, flexible | Y | green | E38 (5 m, length assumed) |
| **Encoders, sensors, step/dir** | | | | | | | |
| C50 to C53 | drives X, Y1, Y2, Z | encoders, same routes as C12 to C15 | none: X, Z hood; Y1, Y2 into their tubes (D-508) | encoder cable (6: A+, A-, B+, B-, 5 V, 0 V) | as motors | violet | `E14`, not priced |
| C54 | Mesa TB2 | 4 drives, PUL and DIR | - | 4 screened twisted pairs x 2 | A | violet | not in BOM |
| C55 | Mesa TB6, TB5 | 4 drives, ENA and ALM | - | 18 AWG or thinner | A | violet | `E13` |
| C56 | Mesa IN0 | X home, on the X roller (-200, 684, 495) | GX20-12 (1) | sensor lead (3) | XY | violet | `E10` |
| C57 | Mesa IN1 | Y1 home, on the left roller (-412, 627, 265) | GX20-12 (1) | sensor lead (3) | Y, then along the gantry tube | violet | `E10` |
| C58 | Mesa IN15 | Y2 home, on the right roller (412, 627, 265) | GX20-12 (1) | sensor lead (3) | Y | violet | `E10` |
| C59 | Mesa IN2 | Z home (-235, 590, 583) | GX20-12 (1) | sensor lead (3) | XY | violet | `E10` |
| C60 | Mesa IN7 | flow switch, spindle water | GX20-12 (1) | 2-core | B | violet | `S05` |
| C61 | Mesa IN8 | tool length setter `A05`, place not set | GX20-12 (1) | 2-core | not set | violet | Phase 2 |
| C62 | Mesa IN11, IN12 | spindle clamped and released sensors | none assigned | 4-core | XY | violet | `S01` |
| C63 | Mesa IN10 | air pressure switch `P03` | none assigned | 3-core | B | violet | Phase 2 |
| C64 | Mesa, 2 inputs | 2 reed switches on the tool rack cylinders | none assigned | 2 x 2-core | B, C | violet | `A12`, Phase 2 |
| **Data** | | | | | | | |
| C70 | mini-PC | Mesa | - | Ethernet | A | grey | not in BOM |
| C71 | mini-PC, USB adapter `E24` | VFD RS+, RS- | - | screened pair | A | grey | `E24`, cable not in BOM |
| C72 | mini-PC | monitor | - (PC beside the monitor, D-483) | HDMI | front | grey | cable not in BOM |
| **Water and coolant** | | | | | | | |
| H01, H02 | bucket pump `S05` | spindle in and out | not through the bay | 8 mm inside, braided | XY | light blue | `S05`, about 8.6 m for both (D-509) |
| H03 | coolant bucket pump `S10` | coolant collar on the spindle | not through the bay | 8 mm inside | XY | light blue | `S10` |
| **Air** | | | | | | | |
| A01 | rear bulkhead plate | air panel | - | 8 x 5 | B | white | `P05` |
| A02 | air-seal regulator, 1.0 bar | spindle bearing seal | - | 6 x 4 | XY | white | `P05` |
| A03 | drawbar valve | spindle drawbar cylinder | - | **6 x 4** (was 8 x 5: the spindle's own fitting is bored 6.5) | XY | white | `P05` |
| A04 | cone-clean valve | spindle | - | 6 x 4 | XY | white | `P05` |
| A05 | mist or air blast valve | spindle | - | 6 x 4 | XY | white | `P05` |
| A06, A07 | 5/2 valve | 2 rack cylinders, both ends | - | 6 x 4 | B, C | white | `A12`, `P05` |

## Fluid runs first (D-451): end points measured in version 65
Nothing here is routed yet. Positions are X, Y, Z in mm, gantry and spindle as modelled (gantry home, spindle X -235).

| Run | From | To | How |
|---|---|---|---|
| H01, H02 | bucket `S05`, since D-509: centre (-167, 330), 320 across, Z -591 to -276 | the spindle's 2 water barbs, 9.0 across: (-214, 470, 747) and (-214, 413, 747) | up through a new hole in the bench top, Y chain, X chain |
| H03 | coolant pump in its bucket, since D-509: centre (101, 559) | collar inlet (Y 492, Z 480, from X -175), fitting still to come (D-443) | under the bench top, then the same hole and chains |
| A01 | shop air | shutoff valve: X 450 to 494, Y 741 to 787, Z 423 to 489 | see proposal 2 |
| A02 to A05 | air panel: seal regulator X 468 to 508, Z 278 to 322; four 3/2 valves X 576 to 675, Z 277 to 307 | the spindle's 4 air fittings: (-235, 441.5), (-270, 441.5), (-246.7, 474.5), (-200, 441.5), tops Z 748 | down to the Y chain's fixed end, Y chain, X chain |
| A06, A07 | 5/2 valve: X 696 to 708, Z 267 to 349 | rack cylinders X -210 and 210, Z 183; ends at Y 350 and 602 | fixed; see proposal 3 |

**Proposals, to show the owner before modelling**
1. **Bench hole for the three hoses at about (545, 690).** It is over the bucket and beside the Y chain's fixed end. The space X 510 to 580, Y 675 to 740, from the bench top to Z 228 is empty; the joist ends at X 403 and the rear apron starts at Y 782. Size it when the hose diameter is known.
2. **Bring shop air in through the right bay's own rear panel, at about (390, 800, 455),** next to the shutoff valve. The modelled rear bulkhead plate (X 120 to 300) opens into the wet side, so the pipe would have to come back through the rear cheek.
3. **Rack cylinder air: through the right rear cheek at about (322, 750, 180)** behind the Y frame tube, then through the tub's rear wall under the tool cover. Two sealed glands.

**Found**
- **Since D-509 (buckets moved) about 12.4 m: H01 and H02 about 4.3 m each, H03 about 3.8 m, same square measure. Buy 15 m in one piece: `S05` pays for 11 m, `S10` for the rest.** Before that:
- **Hose: about 11 m of 8 mm bore is needed, the BOM has 5 m.** H01 and H02 about 3.5 m each (0.9 from the bucket to the Y chain, 2.6 from there on, as the spindle cable). H03 about 4.2 m (1.6 to the Y chain). Measured square, to be confirmed by the routing. `S10` lists no hose at all.
- **The spindle's 4 air fittings are all bored 6.5,** so they take 6 mm tube. `P05`'s 8 x 5 is then only for the shop air.
- **What each of the 4 air fittings does is not written anywhere in the repo.** The schedule has bearing seal, drawbar, cone clean and mist. If the drawbar cylinder is air both ways, one more run and a different valve are needed. Ask Jianken.
- `P01` to `P03` in the BOM price cheap substitutes, while the model shows the SMC parts. The port positions change if the cheap ones are bought.

**Sizes (Antigravity, 12 Dec 2026, from makers' sheets; not yet opened by Claude)**

| Item | Outside | Minimum bend radius | Source |
|---|---|---|---|
| Braided PVC hose, 8 bore | 13 (Tricoflex TCF) or 14 (Parker Legris 1025V) | 65 or 16 | makers' PDFs; the `S05` hose itself is not checked |
| PU tube 6 x 4 / 8 x 5 | 6 / 8 | 15 / 20 | SMC TU0604, TU0805 |
| Spindle cable RVVP 4 x 1.5 | 10.8 (Huatong) or 11.0 (Power-Cabling) | 6 x diameter = 65; one maker says **not for drag chains** (use RVVSP) | makers' PDFs |
| H07V-K 1.5 / H05VV-F 3G1.5 | 2.9 / 8.0 | 4 x diameter | Prysmian |
| Motor and encoder extension cables | not stated (4 x 0.5, 6 x 0.2 screened) | not stated | StepperOnline |

**The 25 x 38 chain is too small, by arithmetic.** Three hoses side by side are 39 to 42 wide against 38 inside, and two layers are 26 to 28 against 25 high, before the spindle cable and the 10 other runs. The spindle cable's 65 bend radius is also more than the chain's 55. `E14` needs a bigger chain, or the hoses need another path. The AliExpress page was blocked, so that chain's own sizes are unknown; igus 2400.03.055.0 (25 x 38, R55) has a free STEP, but do not fetch it until the size is settled.

**Does a bigger chain fit? (Claude, 12 Dec, version 65, read-only; by arithmetic, no chain modelled)**
- **Y chain: yes, easily.** It can grow outwards from X 405 into the empty bay.
- **X chain: yes, but about 94 wide at most outside** (Y 694, behind the home sensor mount, to about Y 788, in front of the rear rail at Y 790). igus series 2400 (25 high inside, 35 outside) is 16 wider outside than inside: 25/41 and 38/54 from igus and its RS data sheet, 73 outside listed by RS. So at most 78 inside.
- **Inside width needed:** three 14 hoses and the 11 spindle cable in one row, with 10 % spare, are 58, plus a compartment of about 19 for the 10 small runs: **about 77**. Outside about 93: it only just fits. Check the next stock width and its price.
- **Corrected 12 Dec (92nd session):** igus asks 15 to 20 % spare on water hoses, not 10. With 14 hoses the row needs 79 to 82, so 77 is too narrow; with 13 it is 76 to 78, with 12 it is 73 to 74. See `docs/cnc-course-review.md`.
- **Bend radius:** 55 makes 145 high overall, 2 more than the 143 between the mounting plates. 75 makes 185; nothing stands above the moving end up to Z 600, so it can rise 42. 75 suits the spindle cable (65) and the stiffer hose (65); 55 does not.
- **Found, with any chain size: the X chain's loop runs into the left rear bellows.** The chain lies to the left of its fixed end, so with the spindle at X -235 the loop reaches a radius plus half the chain's height beyond the moving end at X -300: to about -372 with radius 55, while the bellows start at -310. Move the moving end's bracket about 75 to the right (radius 55) or 90 (radius 75). The fixed end moves 15 inwards anyway. Prove both in the model with the real chain.

Sketch: `docs/sketches/v6-chain-too-small.png`.

**Chain prices, 25 x 77 inside, 12 Dec 2026 (inc VAT, 2 x 1 m, both chains). Owner to choose; `E14` not changed.**

| Chain | Bend | Outside (H x W) | 2 m | End brackets | STEP | Checked by |
|---|---|---|---|---|---|---|
| AliExpress 1005007914644235 | 55 | not seen | £32.58 | included, says the title | none seen | Antigravity, search page only |
| Amazon B0HF3GH8RK | 75 | not stated | £114.08 (2 x £57.04), delivery free | included | none | Claude (curl) |
| igus 2400.07.075.0 | 75 | 35 x 93 | £179.30, delivery free | 2 sets 2070.34PZ, £15.50 of it | free, no login (igus-cad.com) | chain price Claude; width, brackets, delivery Antigravity |

**Startnow A25*77L (AliExpress 4001065765773, page saved by the owner 18 Dec 2026):** £32.61 a metre inc VAT (2 m £65.22), free delivery 25 Dec to 3 Jan, end connectors included. The seller's size chart gives **40 x 96 outside**, radius R55, R75, R100 or R125, but the page offers only "TypeA (Bridge)", so which radius ships is not stated. **96 is 2 wider than the 94 the X axis allows: it does not fit as modelled.** No STEP.

**MHTNC 25x77 (AliExpress 1005007038364074, page saved by the owner 18 Dec 2026):** £29.59 a metre inc VAT (2 m £59.18), free delivery 29 Dec to 5 Jan; radius 75 can be chosen. Listed as "non-opening", but the seller's installation diagram (shown by the owner, 18 Dec) shows the bridges prised off with a flat screwdriver and clipped back, so cables can be laid in. **Owner, 18 Dec: chosen for both axes (D-475, `E14`).** **Seller's size table (shown by the owner, 18 Dec): 25 x 77 is 40 high x 96 wide outside** (non-opening and enclosed alike), radius R55 to R150; loop height 2R + outside height (R75: 190). 96 is 2 over the 94 the X axis allows; the Y side (X 405 to 505) takes it. Their 20 x 77 is 35 x 94 but is not offered on this listing. Pitch is given only for 20 x 25 (46). No bracket drawing yet. Outside size not stated on the page; a "user manual" PDF is linked but not read. No STEP.

**LHOHWP 35 series (AliExpress 1005012258167797, page saved by the owner 18 Dec 2026):** bridge type (lids open), 35 high inside, widths 50 to 200, radius R75 to R350. The page shows only the price of the selected 35 x 100 R75: £73.99 a metre inc VAT; the 35 x 75 price is not shown. Outside size not stated (expect taller than 25-series chains). Free delivery 29 Dec to 6 Jan. No STEP.

**X chain room re-measured, 18 Dec 2026 (live `Type_0_v6`, version 68 with unsaved changes, read only, body bounding boxes, every visible body in X -330 to 340, Y 640 to 830, Z 330 to 640).** The 94 limit was too tight. In front, the parts that reach back past the gantry (Y 676.5) in the chain's height are the X gantry trigger mount and an M6x20 (to Y 689, Z 394 to 438, X 256 to 282). The X roller's sensor mount (to Y 691.5) and bolt heads (to Y 687.5) top out at Z 500.5, under the upper run (moving end Z 510), so they do not limit the width. Behind: the rear panel at Y 798 along the middle; at the right-hand end, the rear bellows and the corner 2020 post stop at Y 790 (X 310 to 345, beside the fixed end at X 285 to 329). **So Y 689 to 790 is clear for the whole length: 101. A 96-wide chain fits at Y 692 to 788 (3 in front, 2 behind).** The chain supports (now Y 676.5 to 776.5) and zip-tie plates (Y 694.5 to 776.5) must be redrawn for it. Not checked: a sweep over the full X travel (only bounding boxes at the present position) and the loop's swept volume. The known bellows cut by the fixed-end support (move it 15 or more inwards) still stands.

**Chain drawn and checked over full travel, 25 Dec 2026 (D-503, approved by the owner; in `Type_0_v6.1` from version 10).** Component "Cable chains and mini PC mount (D-503)", from `tools/fusion/v6_cable_chain.py`; no solid overlap where drawn; clearances from `tools/v6_chain_clearance.py` (bounding boxes, 460 travel on each axis); sketch `docs/sketches/v6-cable-chain-r75.png`, picture `v6-cable-chain-model.png`. The 8 old supports and 4 chain end plates are hidden, not deleted.
- **X:** chain at Y 696.5 to 792.5, lower run on Z 360, upper run on Z 510, free length 704. Smallest gaps: 5.0 to the home sensor's mount, 5.5 to the rear panel, 7 to the left rear bellows. This replaces the Y 692 to 788 above: the posts at Y 790 are beside the chain, not behind it.
- **What makes it fit: the X chain bracket and the X home sensor swap places on the roller** (same hole pairs, X -185 and -285, so `M18` does not change). The sensor's target moves from X 270 to 170, the fixed end from X 300 to 285, the left support from X -300 to -190: 6 M6 holes in the gantry tube, moved in the model: X 285 and -190 at Z 372.5 and 387.5, X 170 at Z 402.5 and 417.5. **Drill the fixed-end pair only after measuring the real chain.**
- **Y:** chain at X 423 to 519 (not 405 to 505: the home sensor's target and the screw heads reach X 420), lower run on Z 130, upper run on Z 280, free length 801. Smallest gaps: 5 to the console's cable (as modelled, D-507), 9 to the sensor's target, **12 to the isolator `E34`** with the gantry fully forward, 18 to the Y2 belt cover. The isolator's wires must leave downwards or sideways, not backwards.
- **Length:** 1,504 for both, plus end connectors. The 2 x 1 m in `E14` is enough.
- **Not known:** the link pitch and the end connectors (so the links and connector holes are not drawn; drill from the real chain), sag, how far the cables fill it, the real Y travel (460 assumed).

**Y axis as a hanging loop, X keeps its chain (D-547, owner, 26 Dec 2026).** Calculated by `tools/v6_hanging_loop.py`, sketch `docs/sketches/v6-y-hanging-loop.png`. **Not in the model:** it still shows the Y chain and its four supports; do not print those four before the test.
- **Place:** fixed clamp Y 690, Z 430, X 510; moving clamp on the gantry at Y 540, Z 430 (gantry at the back), both pointing straight down. The loop hangs under the X motor. A loop in front of the gantry does not fit: it touches the motor or the bench.
- **One bundle 45 thick, free length 720 to 740:** 17 to 23 clear of the X motor and the bench top, tightest bend 72 to 90. With 60 thick 12 clear; swinging 15 still 19 clear. A very limp bundle is worse: bend 55 to 62, 8 clear at 740.
- **Power and signal apart (D-508): two bundles of 32 at X 490 and 545,** 23 between them, 18 clear of trunking 4 and 5.
- **X does not fit:** 460 travel + 150 for the bend + 45 bundle = 655, against 620 between the rear bellows.
- **ASSUMED:** thickness, weight (1.3 kg a metre) and stiffness of the bundle, 460 of travel. **Not checked:** the clamps' brackets, how the lines get from the moving clamp to the X chain, how they come up to the fixed clamp, wear.
- **Hose test, before the second metre of chain leaves `E14`:** hang the hoses and cables between two clamps at the same height, 730 free, and move one from 150 to 610 away. Pass: the loop hangs no more than 335 below the clamps, no hose kinks, no bend is tighter than its maker allows (spindle cable 71), and nothing rubs. The chain is in order 5 (28 Jun) and the spindle hose in order 6 (Aug), so use a similar hose, 13 to 14 outside and filled with water, or order one metre of chain first.

Another generic R55 25 x 77 (Amazon B01LXNJ7NM, £32.59 a metre) states 39 x 94 outside: no clearance on the X axis, and 4 taller than igus. AliExpress 1005011994630695 is said to offer radius 75; its price could not be opened. Only igus gives real sizes and a STEP, so only igus can be proved in the model before buying.

**Owner, 12 Dec (D-452):** proposal 3 approved, seal open. Proposal 2 changes to the right side seen from the front: version 65 has no fixed panel there, only the two doors (lower door Y 296 to 808 as modelled open, Z 96 to 518), their 2020 frame and the hinges at Y 771 to 809. So an entry needs a fixed strip beside the door, or the right-hand end of the rear panel. Proposal 1, the bench hole: not confirmed.

**Asked of Antigravity 12 Dec:** what the 4 spindle air fittings do, and real parts for the wall seals ("Spindle air ports and wall seals").

**Needed before routing:** the hose's real outside diameter and bend radius, the chain STEP (both asked of Antigravity, 12 Dec), STEPs of the tube fittings on the panel, and Jianken's answer on the ports.

## Checks done on paper
**Entry of all the cables: signal and power apart, long runs in trunking (D-507, D-508, D-510), approved by the owner 25 Dec 2026**
Picture: `docs/sketches/v6-cable-routes.png`. Script and paths: `tools/fusion/v6_cable_entry.py`. In `Type_0_v6.1` version 21, with the trunking at its real size from the maker's data sheet ([GF-DINA.pdf](https://tlauk.net/document/40000/GF-DINA.pdf)). Every cable runs straight to its terminal, with no plugs at the bench.
| Group | Cables | Way |
|---|---|---|
| Signal | sensors C56 to C59, brake and clamp C21 and C62, X and Z encoders, flow switch C60, console C30 | trunking 1 to the right, up through the hood at (530, 80), out at its back, trunking 4, back into the machine side of the Y chain's fixed end |
| Power | spindle C10, X and Z motors, gantry earth C42, isolator to cabinet C02 | trunking 2 to the right (the spindle straight up from the VFD), through the partition block, trunking 3, up behind the chain into its outer side |
| Mains lead C01 | wall to isolator | rear bay panel at (565, Z 100), trunking 5; C02 comes back in the same trunking |
| Y1, Y2 | motor and encoder each | trunking 2 and 1, then straight up into the frame tube, below and behind the motor |

| Trunking (`E32`) | Size H x W (real, lid on) | Cut | Place | Fixed to | Full |
|---|---|---:|---|---|---:|
| 1 Signal, front of cabinet | 50 x 25 (48 x 23) | 755 | X -300 to 455, Y -54 to -31, Z -99 to -51, lid down | both joists, and a 60 long offcut of 38 x 89 on the front apron (X 0 to 60) | 38 % |
| 2 Power, top of backplate | 50 x 25 (48 x 23) | 670 | X -285 to 385, Y 78 to 126, Z -82.5 to -59.5, lid to the front | backplate; the standoff bolts at X -48 and 223 go through it | 35 % |
| 3 Power, under the bench top | 50 x 37.5 (48 x 35.5) | 470 | X 459 to 494.5, Y 180 to 650, Z -10 to 38, lid down | bench top | 20 % |
| 4 Signal, under the Y chain | **37.5 x 25** (35.5 x 23) | 405 | X 433.5 to 456.5, Y 285 to 690, Z 74 to 109.5, lid up | bench top | 38 % |
| 5 Mains, right bench edge | 50 x 25 (48 x 23) | 500 | X 579 to 602, Y 170 to 670, Z 74 to 122, lid up | bench top | 27 % |

From four 2 m pieces: 50 x 25 gives 755 + 670 + 500 (75 left); 37.5 x 25 gives 405; 50 x 37.5 gives 470; 25 x 25 gives the 4 x 180 on the backplate. Those four stay 25 high: C02 passes in front of the top one. Piece 4 was 25 x 25 until the data sheet: its cables fill 65 % of that one (the maker counts on 50 %).
Fix with `T11` 4 x 30 screws and washers: the floor comes punched, 4.5 and 6.5 wide slots by turns every 25. The two standoff bolts behind piece 2 are 270 apart, so at least one needs its own 5.5 hole.
**Fingers to break out** (slots are 5 wide, so any thicker cable needs one out; distances from the left end, piece 4 from its front end; * = also the strip under them, scored for this):
- Piece 1, cabinet side: 69 to 149*, 149 to 174, 194 to 224, 231 to 261, 306 to 336, 344 to 386, 644 to 661.
- Piece 2, lower side: 182 to 212, 220 to 238, 258 to 288, 295 to 312, 345 to 362*, 432 to 475. Upper side: 632 to 650.
- Piece 4, right side: 156 to 186*. Pieces 3 and 5: none, cables use the ends.

**Holes (cut in the model; positions for the workshop in `docs/v6-bench-cutlist.md`):** bench top 35 at (489, 740); partition block 35 at X 473.5, Z 1.5; rear bay panel 20 at X 565, Z 100 (gland); four of 14 through timber, base plate `G17` and tube floor at (-360, 35), (-360, 112), (360, 35), (360, 112). Y 35 is the encoder, Y 112 the motor. Seal the partition block; grommets in the steel; varnish the timber. The hole at (489, 740) opens above the sump bay, so it needs no hood.
- **Checked:** 0 clashes, 23 bodies against 1,544 parts and the Y chain's sweep, and every cable against the real walls, fingers and lids; every hole removed exactly its own volume and nothing else changed. Power to signal at the chain: 40 for the spindle, 24 for the motors, 17 for the earth; in the cabinet 22 for the spindle, 35 or more for the rest. Only inside each Y tube do a motor and its own encoder cable come to 9. Bends: spindle 68, mains 38, the others 24 to 32. Smallest gaps: trunking 5 to the bay's side door 4, trunking 1 to the earth divider 6, trunking 2 to the drives 19, trunking 4 to the chain's sweep 7.5.
- **ASSUMED:** outside diameters except the spindle's 9.5 (igus) and the mains flex's 11.9 (TLC-Direct); where each cable ends inside the cabinet. "Full" counts outside diameters, bundles as one circle.
- **Not checked:** cooling of the drives under trunking 2; the makers' bend limits; noise in use; the water and air hoses (not drawn; they share the Y chain and may not all fit beside these).
- **Lengths from the model, with 0.8 in the Y chain and about 0.3 on the gantry, less the motor's 0.3 lead:** X encoder about 2.6 m, X motor 2.3 m: a second 4.7 m set (`E36`, now 2 sets). Y1 and Y2 need under 1 m: their 1.7 m sets are enough. Z about 3.7 m: `E36` is enough. Spindle about 3.7 m of the 5 m. **Mains flex: C01 and C02 use about 3.2 m of the 5 m in `E35`, so the wall socket must be within about 1.8 m of the rear panel, or order more.**
- **Off the parts list:** all of `E29` (£28.12) and the PowerCON set (£32.89 of `E28`). The Lapp M20 gland (£11.41) stays, for the spindle cable's screen at the backplate. The price: a cable is freed at its terminals, not by a plug. Still to buy: a plain M20 gland for the 11.9 flex in the rear panel.
- Pump plugs C07 and C08 still need their own answer: the pumps come with 13 A plugs.

**Parts found, 25 Dec 2026 (pages read by curl; nothing ordered, parts list not changed)**
| For | Part | Price | Open |
|---|---|---|---|
| `E32` duct 25 x 25: now in the parts list with three more sizes (D-510) | [SES GFDINA7/5-25X25, TLA](https://tlauk.net/cables-cable-management/panel-trunking/gfdina75-25x25), the same shop as `E06` | £2.30 each inc VAT, 114 available | 2 m pieces with lids (maker's data sheet); price per metre or per piece, and delivery, not stated: read the basket from 4 Jan |
| `S10` coolant inlet, G1/8 x 8 | [PrecisionGeek brass, hex 12, 41 long](https://www.amazon.co.uk/dp/B082MPDW2R) | £7.50, 2 left | replaces the £6.99 barb in `S10`; cheaper: [5 for £5.29](https://www.amazon.co.uk/dp/B07MQRVKSC), 11 wide, only 6 of thread |

**Pins at the bulkhead** (history: no plugs since D-507)

| Connector | Needs | Has | Result |
|---|---|---|---|
| 4 x GX16-4, motors (D-492) | 4 each | 4 | fits |
| 4 x DB 15-pin, encoders (D-492) | 6 each | 15 | fits |
| GX16-8, valves and Z brake | 5 coils + their 0 V + brake + and - = 8 | 8 | fits, none spare |
| GX20-12 | 4 home + flow + setter + 24 V + 0 V + door 4 = 12 | 12 | fits, none spare |
| GX16-6, HMI console | e-stop 4 + start 2 + stop 2 = 8, more if the lamp is wired | 6 | **2 short** |
| GX16-6, spare | clamp sensors 2 + pressure 1 + reeds 2 + 24 V + 0 V = 7 | 6 | **1 short** |
| nothing left | LED bar 2 | 0 | **no connector** |

**Chain:** one end of each chain sits near one end of the travel, so each needs about the full reach plus half a turn (3.14 x 55 = 173). Y: 173 + about 500 = 0.68 m. X: 173 + about 585 = 0.76 m. **About 1.45 m in all; `E14` buys 1 m.**

**Spindle cable `S04`:** VFD to gland 0.35, to the Y chain 0.65, Y chain 0.68, to the X chain 0.43, X chain 0.76, to the spindle 0.44, Z loop 0.30 = **about 3.6 m, so 5 m is enough** (paths measured square, to be confirmed by the model).

**Water hoses `S05`:** flow and return each follow the same two chains from the bench shelf, so each is at least as long as the spindle cable from the Y chain on (2.6 m) plus the drop to the shelf. **5 m for both is too short.** Since D-501: 11 m of braided PVC 8 x 12, 72 bend stated by the seller; the three runs need about 12.4 m by the square measure since the buckets moved (D-509): buy 15 m (£9.36 instead of £6.86, the extra is in `S10`).

**Chain fill, the biggest open risk.** The X chain must carry C10, C15, C53, C21, C56, C59, C62, H01, H02, H03 and A02 to A05: 14 runs, of which 3 are water hoses. The Y chain carries those plus C12, C50, C57, C58 and C42. `E14` is 25 high x 38 wide inside. Cannot be judged until the outside diameters are known; three hoses in a row will probably not leave room.

**The X chain's fixed end passes through the right rear bellows** (its support by 2, its zip-tie plate fully; 5 with 15 deep folds). Everything for X, Z and the spindle crosses the bellows there.

## Owner's answers (D-446, 12 Dec 2026) and what is left
1. **Z brake on an e-stop:** a cheap relay or second contactor is fine. Candidates being priced (Antigravity, 12 Dec): a Schneider LADN auxiliary contact block clipped on `E07`, a second 24 V contactor, a cheap dual-channel safety relay. The block gives the brake its hardwired contact, but a single contactor that welds shut still leaves the drives live; a second contactor or a safety relay covers that. **Open: the part.**
2. **Plugs:** may grow if the price hardly changes. HMI GX16-6 to at least 8 pins; spare GX16-6 to at least 9, so it can also take the LED bar. Being priced.
3. **Spindle water pump `S05`:** from the machine's mains: a third PowerCON outlet, fed after the isolator through the third breaker, so it runs whenever the machine is on (C08).
4. **Home sensors: decided, M8 PNP normally closed (D-448).** PrintNC's wiki says the type must match the board; its members say the 7I76E needs PNP (or pull-up resistors), and our 7I76EU inputs need a positive signal (`docs/electrical.md`, section 4). **So: M8, PNP, normally closed.** Same M8 body, so the model's mounts stay. `E10` is now this type (D-463); its cable is only 1.2 m, so each needs lengthening. The home inputs in `linuxcnc/type0` then need inverting.
5. **Colours:** shown to the owner in `docs/sketches/v6-cable-colours.png`. **Approved (D-449).**

| Colour | Runs |
|---|---|
| Brown | 230 V mains |
| Red | VFD to spindle, screened |
| Orange | 48 V and motor phases |
| Dark blue | 24 V |
| Yellow | E-stop and door |
| Green | Earth |
| Violet | Encoders, sensors, step/dir |
| Grey | Data |
| Light blue / white | Water and coolant / air |

These label the model only. Real mains cores stay brown, blue and green-yellow.
