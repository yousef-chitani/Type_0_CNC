# Part A checks, second part (14 Dec 2026, 96th and 97th sessions)

Follows `docs/v6-night-check-2026-12-14.md`. Nothing ordered, sent, decided or changed in the BOM, CAD or LinuxCNC. Sizes in mm.

## A5. Z plate: 12 mm aluminium is far too soft
`python tools/v6_z_stiffness.py` (about 35 s with mesh 14). Solid model of the plate, its rails, the 5-plate X roller and the 3 mm bracket, with V6 sizes. Tool movement in **µm at 200 N, in Y** (the worst direction). Low figure = every touching face glued; high figure = held only round the screws. The real machine is between them.

| Plate | Top of travel | Middle | Bottom |
|---|---|---|---|
| 6061 x 12 (now) | **31 to 65** | 20 to 39 | 7 to 23 |
| 6061 x 15 | 25 to 50 | 16 to 30 | 6 to 18 |
| 6061 x 20 | 18 to 33 | 12 to 20 | 5 to 14 |
| 6061 x 25 | 14 to 24 | 9 to 14 | 4 to 11 |
| steel x 12 | 24 to 45 | 14 to 26 | 5 to 15 |
| steel x 15 | 18 to 33 | 11 to 19 | 4 to 12 |
| steel x 20 | 12 to 21 | 8 to 12 | 3 to 9 |
| plate made rigid | 0.2 to 1.2 | 0.3 to 1.0 | 0.6 to 3.8 |

- **The plate is the weak part, not the roller box,** in Y. In X, 12 mm gives 8 to 26, of which the roller, bracket and joints are 1 to 8.
- A closed lid on the roller (sixth plate, 10 thick) with the 12 mm plate: 24 to 57 at the top. It helps less than a 20 mm plate.
- **Why:** the plate stands 84 free above the roller wall, and at the top of travel the Z blocks sit on that free part.
- **No plain plate tried is clearly inside 20 µm at the top of travel** at 200 N. Movement falls in proportion to the cutting force.
- Holding the plate higher up has now been tried: see below.
- **Checks:** brick element against beam theory -0.4 %. Meshes 14, 9 and 7 for the 12 mm plate: 65, 71 and 68 (screws only) and 31, 33 and 32 (glued). Hand sum for the bare plate above the wall: 68.
- **Left out:** X and Z blocks, tram plate, clamp, spindle, beam, Y rollers. Holes are ignored. So the real total is higher. Stick-out 50 below the nut is assumed; 20 and 25 mm plates push the spindle forward by the added thickness (clearance to doors and rack not checked).

The top of travel is the model's drawn position: from there the blocks can go down 220 and stay on the rails.

### Holding the plate higher up (97th session): works, if the roller's end plates go up too
`python tools/v6_z_stiffness.py 14 --up` (about 4 min). Same model and force. Tool movement in Y, µm at 200 N, glued to screws-only.

| Plate | Roller | Top of travel | Middle | Bottom |
|---|---|---|---|---|
| 6061 x 12 | as it is | 31 to 65 | 20 to 39 | 7 to 23 |
| 6061 x 12 | front wall up to the plate top, 8 more screws | 21 to 50 | 19 to 38 | 7 to 23 |
| 6061 x 12 | **wall and both end plates up** | **9 to 33** | 18 to 34 | 7 to 23 |
| 6061 x 15 | wall and ends up | 8 to 28 | 15 to 27 | 6 to 18 |
| **6061 x 20** | **wall and ends up** | **7 to 21** | **11 to 18** | **4 to 13** |
| steel x 12 | wall and ends up | 8 to 25 | 13 to 23 | 5 to 15 |
| steel x 15 | wall and ends up | 7 to 21 | 10 to 17 | 4 to 12 |

- **What was added:** front wall from Z 540 to 624; end plates raised to 624 over only the front 60 (Y 548.5 to 608.5). Going the full 128 deep gains 2 or less. No new parts: three of the five `M18` plates get taller.
- **A taller wall on its own hardly helps** (31 to 65 becomes 21 to 50): two thin plates side by side. Without new screws it does almost nothing on the screws-only figure. The depth in Y of the end plates does the work.
- **After this the middle of travel is as bad as the top.** Nothing can be fixed behind the plate there: the beam's face is 8 behind it (Y 556.5). Only a thicker or steel plate helps, so the taller roller does not replace a thicker plate.
- **Suggested: taller roller and 20 mm 6061.** 12 mm steel is nearly as good and does not push the spindle forward by 8, but is about 2.7 kg heavier on X and Y.
- **Screws in the model:** 8 more M6 from plate to wall, at X ±32 (Z 549, 573) and ±23 (Z 605, 618, the motor mount's own holes, longer screws); 2 more M4 from each end plate into the wall. Two more checks before drawing: the HM10-60's real holes, and the top M6 pair at Z 618, whose centres are only 6 below the plate and wall edge at Z 624. That is too little material (`docs/cad-check-list.md`): move the pair or raise the edge.
- **Room, read in Fusion (bodies' outer boxes, as drawn):** behind the plate at Z 540 to 624 there is only the Z sensor and its mount (X ±19.5 from the centre, Z 575.8 to 590.2, back to Y 590). The model has a window for it, 44 x 22. Over the whole X and Y travel nothing fixed stands within X ±325 at Z 540 to 660 except the doors and rear panel, so the raised ends (X ±317.5 at most) clear by 7 or more.
- **Still to change or check:** the PETG lid (D-431, Z 534 to 542) needs a new shape; the bigger X chain (item 0b) is not modelled; spindle 8 forward against doors and tool rack.
- **Checks:** today's 12 mm figures came out the same again (31.2 and 65.2). Mesh 9 against 14, wall and ends up: 33.2 against 32.6 (12 mm), 21.8 against 21.0 (20 mm), 25.9 against 25.4 (steel).
- **`M18` must not be ordered as it stands** until this is decided.
- Sketch: `docs/sketches/v6-taller-x-roller.png`.

## Steel Z plate without the taller roller (98th session, D-454)
The owner prefers a steel plate and no change to the X roller. Tool movement in Y at 200 N (glued to screws-only), and what the added thickness does:

| Steel | Top of travel | Plate weight | Spindle forward by | Tool changer |
|---|---|---|---|---|
| 12 | 24 to 45 | 3.9 kg | 0 | as now |
| 15 | 18 to 33 | 4.8 kg | 3 | rear row misses by 1 |
| 20 | 12 to 21 | 6.4 kg | 8 | rear row misses by 6 |

- The 12 mm aluminium plate is 31 to 65 and 1.3 kg.
- **Tool changer (checked in Fusion, rack out, all 14 pockets):** the rear seven tools need the spindle axis to come back to Y 437.2 and stay 2 short of home. Home is 441.47 now, 438.47 with 15 mm and 433.47 with 20 mm. No part touches another; only the reach fails. **Any 20 mm plate has this problem, the aluminium one too.**
- **Fix:** let the rack come further forward: its front stop 1 forward for 15 mm, 6 for 20 mm (rounded up, stroke 155.3 now). The front row then also comes nearer the fixture plate: the largest front-row tool below the plate top falls from 36.4 to 34.4 or 24.4. Rack stops are printed and Phase 2, so this does not hold up 4 January.
- **Front:** at full Y travel and 8 forward the coolant collar, the front-most part, is at Y -34; the closed doors are at Y -94.
- Not checked: the bellows, hoses and cables with the spindle forward; the doors' swing.
- **STEPs to quote:** `cad/v6/jlc-step/mill-steel/` (`tools/zplate_steel_steps.py`). Same holes; the M6 counterbores are deeper, so the same screws fit. The M4 rail holes go right through: 14 to tap in steel.
- Already on the old plate: the mount's top M6 pair is 6 from the plate's top edge (1.0 times the screw; the check list aims for 1.5). Settle it with the new Z mount's drawing.

## Putting the 15 mm plate into Fusion (99th session, D-457): read only, not drawn yet
World positions in the modelled pose, Y in mm; smaller Y is further forward.
- **Plate:** `2Z 350mm ZPlate`, Y 536.5 to 548.5. The back stays; the front goes to 533.5. Do not just offset the front face: its 1 mm chamfer would probably grow. Build the body as `tools/zplate_steel_steps.py` does, or use `cad/v6/jlc-step/mill-steel/M12_2Z_ZPlate_125x350x15_steel.step`.
- **Stay put:** 6 M6x16 plate to front wall, M6x12 `Bottom Roller (1)`, M4x16 `(1)` at Z 583 (plate to `Z Sensor Mount`), the sensor mount, the X roller.
- **Forward by 3, all else under `Zaxis Dual Carriage HGH15CA`:** rails and their screws, blocks, tram plate and blocks, nut and nut block, clamp, spindle, other fasteners. Also the Z ballscrew set (screw, coupler, HM10-57), Z motor, `HM10 Toolhead Adapter`, ZAxis fasteners M6x30 (2), M4x16 (2) and M4x8 pan head, the coolant ring, and its clamp screw and nut. Motor, mount and coupling are the old ones: move them, do not replace them yet.
- **Z sensor:** its tip is at Y 535.2, 1.3 in front of the present plate. Slide it 3 forward in its mount to keep its gap to the nut block; check what it senses and that its nuts still have thread.
- **Why a plain move will probably not hold:** rigid group `V6_XCarriage_And_ZPlate` ties the Z rails to the plate, and as-built slider `V6_Z_Axis_Slider` ties the tram plate to the plate. Every other link is inside the group that moves. Idea, **not tried:** suppress those two, `transformOccurrences(..., ignoreJoints=True)` on all movers at once, take a snapshot, then make both links again at the end of the timeline. The spindle is a linked file (`jianken_jgl80_2.2r24`), so its bodies cannot be moved, only the whole occurrence. A snapshot was already pending in version 66.
- **Pass before saving (D-453):** still 99 unhealthy timeline items, and every body's Y either unchanged or exactly 3 less.
- **Rack front stop:** 1 forward, in `CY3B10 Stepped Mounts`.
- **Then change the scripts:** `AXIS` Y 438.47 and `EXIT_Y_MAX` 436.5 in `tools/fusion/v6_atc_change_check.py`, `AY` 438.47 in `v6_coolant_collar.py`. Lowering `EXIT_Y_MAX` alone would place the spindle 3 off every pocket.

### Done in Fusion (100th session, 14 Dec): version 68
- **Plate drawn:** 125 x 350 x 15, mild steel, 4.88 kg; volume and faces match `cad/v6/jlc-step/mill-steel/M12_2Z_ZPlate_125x350x15_steel.step`. 32 components (135 bodies) are exactly 3.00 forward, the other 1862 bodies unchanged, 99 timeline notes as before. Script and method: `tools/fusion/v6_zplate_15.py` (run once, do not run again).
- **Motor mount pocket: 4.75 deep** (it was 6 in the 12 mm plate). Version 67 had left its floor where it was, so the mount's foot hung 4.25 clear of it, and an overlap check cannot see a gap. Fixed in version 68 and in the STEPs to quote. In the 12 mm plate and its 6061 STEP the gap is 1.25: **do not order the aluminium one either.** Final depth depends on the real 1204 nut housing.
- **Z sensor 2 forward, not 3:** as drawn before, its tip stood 0.3 inside the ball nut. Now 0.78 gap to the nut, tip 0.25 in front of the plate.
- **Passes:** `check_gantry()` (least gap 3.20); no contact in X, Y or Z travel that was not there before (tested with the hidden enclosure too). Coolant ring at full Y forward: 15.9 to the left front bellows, 65 to the closed doors. Nut and nut block to plate: 1.03, as before.
- **Does not pass: tool changer, rear 7 pockets.** No contact, but the spindle axis needs Y 437.2 and the limit is 436.5 (2 short of home, 438.47).
- **The rack stop was not moved.** The front stop recess (D-435) already leaves only **1.2** between it and the 5.5 screw hole at X ±195 in each front mount; 1 more would leave 0.2. Ways out: (a) let the rear pockets come to 1.27 from home instead of 2, nothing to redraw; (b) move that screw hole and its base insert 2 forward (centre Y 335 to 333), then cut 1 deeper: 2.25 left at the hole, 4.25 to the front face. Owner to choose. Printed, Phase 2: does not hold up 4 January.
- **Found, not fixed:** the Z sensor's mount and front nut are drawn 1.3 into the back of the plate (already so with the old plate).
- **CAD check list, not checked:** bellows folding, chains, hoses and cables with the spindle forward; doors swinging; keys reaching the screws. The M6 heads now sit 9 deep instead of 6. The top M6 pair is still 6 from the plate's top edge (1.0 times the screw). Ask the steel shop about 14 M4 threads through 15 mm: only the front 6.3 is used.

## Grinding the rail tubes (98th session, D-455)
- **Drawing:** `docs/sketches/v6-tube-grinding.pdf` (`tools/gen_tube_grinding_drawing.py`): two 120 x 80 x 6, 710 long, and one 120 x 120 x 8, 810 long. The beam is included because it carries rails on its top and bottom.
- **Advantage:** the whole face is ground, so the risers stay level with the rails and `M12` needs no 3 mm change. Epoxy under the rails only would put every riser 3 too low.
- **Gemmak Engineering, Swansea, sales@gemmak.co.uk: the owner rang them (14 Dec) and they can do the grinding if sent a drawing.** The email below goes to them, with the PDF. Not sent yet. Ask whether 0.02 is possible: not stated on the phone as far as noted.
- **Other shops, if a second quote is wanted:** I&G Engineering, near Swansea ([page](https://www.iandgengineering.co.uk/surface-grinding/), blocks curl, no email seen); Formagrind, Neath ([page](https://www.formagrind.co.uk/), no email seen); Gilbert Engineering, Cardiff, bed 3200 x 1370, info@gilbertengineering.co.uk ([page](https://www.gilbertengineering.co.uk/surface-grinding)).
- Dyfed Steels grinds too, but only to 0.2: not enough.

Draft (not sent), with the PDF attached:
> Hi,
>
> I rang you about some grinding, and you asked for a drawing. It is attached. Could you quote for surface grinding two opposite faces on three steel box sections? They are the rail mounting faces for a small CNC machine.
>
> - 2 off 120 x 80 x 6, 710 mm long
> - 1 off 120 x 120 x 8, 810 mm long
> - Faces flat and parallel within 0.02 mm
>
> I would bring the tubes to you. Is 0.02 realistic on box section, and how much would it cost if 0.05 is easier?
>
> Thanks,
> Yousef

## A6 / part E. V6 error budget
`python tools/v6_error_budget.py` (under a minute). Two separate questions: how far the tool is pushed, and how straight the machine runs. Do not add them up.

### 1. Pushed by the cut: µm at the tool at 200 N
Half the force gives half the movement. Ranges are glued to screws-only.

| Part | X | Y | Z | Source |
|---|---|---|---|---|
| Z blocks and Z screw | 7.4 | 7.1 | 1 to 4 | HIWIN, class ZA: 365 N/µm per HG15 block; screw root 9.9 **assumed** |
| X blocks and X screw | 7 (top) to 14 (bottom) | 0.1 to 1.3 | 0.7 | HIWIN ZA: 460 N/µm per HG20 block; screw root 12.8 |
| Y blocks and Y screws | 0.4 | 2 to 3 | 1.5 | as X |
| Beam 120 x 120 x 8 | 0.3 to 0.9 | 1.5 to 4.1 | 2.6 | hand formulas, as `tools/v5_beam.py` |
| Z plate, roller, bracket: now | 8 to 26 | 7 to 65 | 2 to 14 | solid model, above |
| Z plate, roller, bracket: 20 mm and taller roller | 6 to 18 | 4 to 21 | 1 to 6 | solid model, above |
| **Sum, now** | **25 to 46** | **23 to 76** | **10 to 20** | |
| **Sum, with both changes** | **21 to 40** | **18 to 32** | **7 to 15** | |

**Not in the sum:**
- Beam to Y roller joints: 0 to 10 in X, 0 to 7 in Y, 0 to 3 in Z. **Assumed** range (1e9 to 1e10 N mm/rad, from `tools/v4_joint_sweep.py`); nobody has measured or calculated ours.
- **No source at all:** tram plate, spindle clamp, spindle bearings and tool, Y roller plates, ballnuts and screw bearings, Y frame on the base.
- Block figures are HIWIN's; ours are LiMo. The 8 forward shift with a 20 plate is ignored.

**What it says:**
- With both changes the plate stops being the one big item in Y. What is left is spread over the blocks, plate and beam.
- **At 200 N V6 is not inside 20 µm in X or Y, even improved.** At 50 N the improved sum is 5 to 10 in X and 5 to 8 in Y. So the last pass must be a light one.
- **The Z blocks cost 7 in X and Y because they are only 64 apart.** At 100 apart the Y figure falls to about 2.5 (hand sum), but it takes 36 off the Z travel or needs longer rails. Not proposed, only noted.

### 2. Running straight, with no cutting force
| Item | µm | Source |
|---|---|---|
| X and Y rails (625 long), class C | 20 each | HIWIN Table 3.14, `v5-rail-seats.md` |
| Z rails (350), class C | 17 | same |
| Same, class H | 13, 13 and 12 | same; LiMo: class H costs about 10 % more (18 Nov) |
| Screw lead, C5 | 23 per 300 | ISO 3408, from `knowledge/03-course.md`; LinuxCNC can correct it if measured |
| Rail seats, squareness, heat, 1204 nut play | no figure yet | A1 (no seats in V6), part D, LiMo question |

- These are the makers' limits for a rail on a true face. **V6 has no true faces yet (A1),** so the real figure depends more on the seats than on class C or H.
- **±0.02 is therefore still not shown.** It needs rail seats, light finishing cuts, and measuring and correcting the finished machine.

## Brake motor
Shaft **10** x 21, flat 15; holes 50 ± 0.2; pilot 36; 146 long behind the flange (maker's drawing A4717, `cad/vendor/24hs34_brake_motor.pdf`). With the 8 mm screw end the coupling is **8 x 10**. HM10-60 foot holes: **LiMo's page has one photo and no sizes** (checked 14 Dec), so the drawing must come from LiMo.

### In stock instead: StepperOnline `24E1KBK20-30`, 25 Dec 2026. Owner, same day: keep `M10` for now and look again in the order week
Both read from the maker's pages and dimension drawings by curl ([new](https://www.stepperonline.co.uk/p-series-nema-24-closed-loop-stepper-motor-3nm-424-92oz-in-with-electromagnetic-brake-24e1kbk20-30.html), [old](https://www.stepperonline.co.uk/s-series-nema-24-closed-loop-stepper-motor-3-0nm-424-92oz-in-with-2-8nm-396-51oz-in-electromagnetic-brake-24hs34-5004d-e1000-b280.html)).
| | `24HS34-5004D-E1000-B280` (now `M10`) | `24E1KBK20-30` |
|---|---|---|
| Stock | 0, backorder, no date | China 11, Germany 1 |
| Price before UK VAT and shipping | £59.22 | £83.94 China, £99.37 Germany |
| Shaft, flat, holes, pilot | 10 x 21, 15, 4 x 5.1 on 50, 36 | 10 x 21, 15, 4 x 5 on 50, 36 |
| Body length | 146 | 145.8 |
| Torque, current, encoder | 3 Nm, 5 A, 1000 lines differential | the same |
| Plugs and pins | GX16-4 female, DB15 male | the same |
| Brake | 2.8 Nm, 24 V | 2.0 Nm, 24 V: holds about 3,100 N on the 4 mm lead, before friction |
| Leads | 300 | 270 |
- **Cost with the 24 V supply `E05`:** Germany about £119 with 20 % import VAT, in `M09`'s parcel, plus `E05` from the UK £37.74 = about £157. China about £186 for both, with the shipping and tax rate of the 2 Dec basket. In the parts list now: £155.54. Any duty, and more shipping for a heavier German parcel, are not counted.
- Not checked: its torque at speed. The model keeps the old motor's shape, 0.2 longer.

## Smaller coolant tank: a 20 L bucket (D-509, owner 25 Dec 2026)
Sketch: `docs/sketches/v6-coolant-bucket.png`. In the model: `tools/fusion/v6_coolant_bucket.py`. Same drain, hose, collar, pump and relay `E23`.
| | Before | Now (`S10`) |
|---|---|---|
| Tank | 600 x 400 x 270 box, about 30 L, two baffles | a second 20 L lidded bucket like `S05`'s, 285 across the base, 320 across the top, 315 high, about 14 L |
| Cost | £111.40 | £59.66: bucket £10.70, 2 socks £7.99, pump £12.60, pipe £4.88, hose barb £6.99, 4 m more hose £2.50 (bucket, socks and hose 25 Dec, the rest 9 Dec), coolant oil £14.00 (budget) |
| Left out | | box £32.95, sink strainer £12.72 (printed: `cad/v6/print/Drain_Strainer.stl`), four 1/4 nozzles £12.79 (not used since D-434), ball valve £11.99, magnets £8.49 |
- **Changed from the proposal: the two buckets swap sides.** As first drawn, the spindle's bucket stood between the coolant bucket and the side door, so the coolant bucket could not come out. Now the spindle's bucket stands at the left front, and the coolant bucket slides out past everything with 22 to spare. Its hoses get longer: about 12.4 m in all, so buy 15 m in one piece (+£2.50, in `S10`).
- **How it goes together:** two 65 holes in the lid with the bench hole saw, one under the drain with the sock below it, one for the pump's hose and lead. The pipe ends 17 over the lid, so the bucket slides out without lifting. The pipe is 40 mm push-fit, 41 outside (https://www.bes.co.uk/polypipe-40-mm-x-3-m-black-waste-pipe-push-fit-11572/); it is polypropylene, which silicone usually holds poorly (general knowledge, no source read), so wedge or clip it as well. It is set into the base's 50 hole with silicone, top at Z 90, 17 below the strainer.
- **Flow is limited by the hose, not the pump:** calculated about 4 L/min (0.9 m lift, 4 m of 8 mm hose, six 2.5 jets, pump 3 m head), so 14 L is about 3.5 minutes of flow and 30 L about 7.5. Master Fluids gives typical tanks as 3 to 10 times the pump's capacity (https://masterfluids.com/na/en-us/technical-information/tb.php?tbid=081, point 7): 14 L is at the small end. It also recommends two baffles; the bucket has none and relies on the sock. **Measure the real flow with a jug first.**
- **Costs of going smaller:** less time for fine chips to settle, so the sock does the work and needs emptying more often; top up more often. No valve: the flow is on or off.
- **Not known, measure when they arrive:** the pump's real size (130 x 120 x 124 in the model is an old placeholder, not a maker's; eBay blocks curl and Antigravity; up to about 130 x 120 across fits beside the sock). `S05` buys the same pump first: measure that one before ordering `S10`; the bucket's wall (2 assumed), rim and lid (330 across assumed).
- **Coolant oil: £14 budget in `S10` (owner, 25 Dec 2026), exact oil chosen later.** Choose one that names aluminium. Found so far: LubeTech Lubesol NP 1 L, £13.99 delivered (https://www.amazon.co.uk/dp/B0DYF3C4QK), 5 to 10 % in water, "ferrous and non-ferrous"; aluminium is not named (Antigravity, 25 Dec 2026).
- Keep it apart from the spindle's water bucket: chips and oil must not reach the spindle.
- **Weak point either way:** one silicone seam between the splash walls and the base.

## Coolant jacket in SLA resin: rough price, 25 Dec 2026
**Live quote, 25 Dec 2026** (Antigravity, jlc3dp.com, signed out, our STL; not re-checked by Claude): 9600 resin $11.09 each, cheapest UK delivery $8.54 for one or $17.43 for three, before UK VAT. Tougher: JLC Black resin $29.19. Nylon: SLS 3201PA-F $35.11. The site showed no warnings for this part. The estimate below was right.
`cad/v6/print/Coolant_Collar.stl`: 142 cm3, 122 x 128.5 x 72. A review page got $2.05 for a 22.5 cm3 part in JLC3DP's 9600 resin on 16 Nov 2026 (https://3dprintpick.com/3d-printing-service); JLC3DP then cut that resin by about 15.91 %. Scaled by volume: **about $11 to $13 each, before UK delivery and VAT.** Not a quote: Antigravity is asked for the live one. Tune it in PETG first (D-443).

## Hose suggestion: 12 outside, 8 inside, polyether polyurethane, all three lines
| Limit | 12 x 8 | 10 x 6.5 | 13 x 8 braided |
|---|---|---|---|
| Chain row with 15 to 20 % spare (77 available) | **73 to 74** | 66 to 67 | 76 to 78 |
| Spindle loop, 7 m, 1.5 L/min: pressure loss | 0.4 m of water | 1.2 m | 0.4 m |
| Spindle loop at 3 L/min | 1.5 m | 4.0 m | 1.5 m |
| Flood coolant, 4.2 m at 5 L/min | 2.2 m | 5.8 m | 2.2 m |
| Under the spindle clamp (15.8 at most) | fits | fits | fits |

- 10 x 6.5 loses too much for a small pump; 13 and 14 do not leave enough room in the chain. Losses are for water in smooth, straight tube: fittings, height and the spindle's own passages come on top.
- The 19 kept for the 10 small cables is still a guess. Get the motor and encoder cable sizes before buying the chain.
- **Ether, not ester:** ester polyurethane breaks down in water.

### Antigravity's answer on 12 x 8 tube (97th session)
| | Festo PUN-H-12X2-RT-25 | Parker Legris 1025U12R04 | SMC TU1208B-20 |
|---|---|---|---|
| Price inc VAT at RS (**reported**, RS blocks curl) | £66.79 per 25 m | £124.08 per 25 m | £91.74 per 20 m |
| Ether type | yes, **checked** | yes, **checked** | reported |
| Smallest bend radius | 33, or 62 for full flow, **checked** | 35, **checked** | 35, reported |
| For cable chains | **yes, checked** | not stated | SMC advises against |
| Water | yes, **3 bar at most, checked** | reported: yes, and cutting oil | reported: water yes, coolant oil no |

- All three bend inside the chain's 75.
- **The 8 mm barbs in `S05` do not suit this tube.** Festo lists only 12 mm push-in fittings for it, and Legris grips the outside of such tube. So `S05` and `S10` need 12 mm push-in fittings (not priced).
- **One 25 m pack covers all three lines** (about 11 m): £66.79 + £9.50 delivery on a private RS order ([RS 851-657](https://uk.rs-online.com/web/p/air-hoses/0851657), 23 in stock, reported).
- **Open:** how the tube joins the spindle's water ports.
- **Suggested: Festo,** the only one its maker passes for cable chains. Festo does not say whether it stands 5 to 8 % soluble oil: ask, or soak a piece in coolant first. Pump pressure must stay under 3 bar.
- Datasheets opened: [Festo](https://docs.rs-online.com/c601/A700000015927987.pdf), [Legris](http://lefort.be/wp-content/uploads/LEGRIS-TUBING.pdf).

## A10. 48 V supply `E04`: it can be turned down
The [S-500-48 manual](https://www.oyostepper.com/images/upload/File/S-500-48%20Switching%20Power%20Supply%20User%20Manual.pdf) gives an adjustable range of **41.8 to 52.1 V**. So `E04` can stay. Set it to 43 to 45 V with the drivers disconnected, before first use. The manual is on Oyostepper's site, same model number; StepperOnline's page blocks curl.

## A11. VFD listing `S02`: the contradiction is real
Read by curl 14 Dec ([page](https://www.amazon.co.uk/dp/B077KS9LRY), £171.37, in stock). It says both "Support brake resistance installation" and "does not support brake resistor installation", and calls RS-485 both built in and an optional extension. Message for the seller (draft, not sent):
> Hi, before I order the GT-2R2G-2: is RS-485 Modbus built in, or does it need an extension card? And can a braking resistor be connected to this unit as sold?

## A12. Import VAT on the German parcel
Sums on the BOM's 2 and 8 Dec prices, 20 % VAT:
- As in the BOM (`M09`, `M14`, `E04` from Germany): £300.93 x 20 % = **£60.19 missing**. Confirmed.
- **Germany now has no `M14`.** With it from China instead: £266.72 x 20 % = £53.34 for the German parcel.
- All from China, tax paid, was £473.88. The split order with VAT and `M14` from China is about £445 (without `E04`). **The split saves only about £29,** less whatever `M14` adds to the Chinese shipping.
- A fresh basket must settle it. Watch the brake motor `M10`: 2 left.

## Prices seen by curl, 14 Dec 2026 (BOM not changed)
| Item | Price | Against the BOM |
|---|---|---|
| LiMo HGW20CC set, 650 mm | $44.84 | same |
| LiMo HGH15CA set, 350 mm | $32.43 | same |
| LiMo DFU1605 set, steel house, C5, 750 mm | $159.57 | same |
| LiMo HM12-60 C7 / C5 | $19.14 / $24.86 | C7 same |
| LiMo HM10-60 C7 / C5 | $18.86 / $24.86 | new, [page](https://limobearing.com/motor-integrated-mounts-bracket) |
| StepperOnline CL57T-S40-V41 kit | $64.99 ($62.91 and less in quantity); Germany +$12.84, **UK warehouse +$12.70** | Germany 56 in stock; **UK has only 2, we need 3** |
| StepperOnline CL57T-V41 driver (`M14`) | $36.39; Germany +$6.92 | **Germany now 0 in stock**, China 256: `M14`'s German price no longer works |
| StepperOnline brake motor (`M10`) | $74.96 | China only, **2 left** |
| StepperOnline S-500-48 (`E04`) | $46.29; Germany +$9.45 | Germany 7, China 47 |

- **Not seen:** the 10 % discount, LiMo shipping, the 1204 set with nut housing and supports, couplings, HDR-150-24, StepperOnline shipping and tax, and RS `E32` (403 to curl). These need a browser.
- **Antigravity could not open any site:** its browser works only when that chat is open in an Antigravity window ("conversation is not open in any Hub window"). Chat "LiMo, StepperOnline and RS prices", id `5ceffca4-0d90-487e-ad6c-9746a021b9d2`. Do not install the plug-in it suggests without the owner.

## The two older Antigravity answers
**Relay and plugs (`8c7d64`).** Checked by curl: Schneider LADN11 £11.37, 6 in stock (Medlocks); Wieland SNA4043K-A safety relay, 24 V, £133.04 plus £9.54 delivery, 24 in stock (iLECSYS). Reported, not confirmed: Eaton DILEM-10-G 24 V DC contactor £45.46; Neutrik TRUE1 pair £14.25 (FBT Audio). It found no M8 sensor or GX plug prices.

**Spindle air ports and wall seals (`5b8fd3`).** Reported; the Jianken manual itself was not opened by Claude:
- Four 6 mm push-in ports: air inlet 6 to 7 bar (release), air return 6 to 7 bar for 5 s and then **off**, dust removal 4 to 5 bar, air seal 1 to 1.5 bar.
- **The air seal must run whenever the spindle turns,** and repairs are chargeable without it. So Phase 1 needs dry air all the time the spindle runs: check the compressor.
- Wall seal, for four 6 mm tubes: **WISKA ESKV-L 12 LG gland**, £0.53 each + £7.50 delivery, locknut extra, 15 mm thread, suits 5 or 6 mm walls. Grommet £0.48 (5 mm wall at most, £20 minimum order). SMC KQ2E06-00A bulkhead £5.99, no panel seal, and SMC warns against coolant. Suggested: the gland.

## LiMo message, cut down (100th session, 14 Dec; draft, not sent)
The owner wants the site and basket checked first, and an email only for the rest. Read by curl, 14 Dec:
| Question | Answer on the site |
|---|---|
| Motor mount for the Z screw | Standard ends: SFU1204 fits BK10 + BF10 ([screw page](https://limobearing.com/sfu1204-1605-1610-2005-ground-c5-ball-screw-set)), so a 10 mm bearing mount. Drive end size: in LiMo's PDF "SFU1204 with BKBF10" |
| HM10-60 and HM12-60 sizes | **Drawing pictures on the [mount page](https://limobearing.com/motor-integrated-mounts-bracket), read by Claude 14 Dec:** see below. Also STEP files on Google Drive ("LiMo 10-60", 5.9 MB; "LiMo 12-60", 5.3 MB) and a PDF of the screw ends (1.1 MB, [drawings page](https://limobearing.com/ball-screw-drawings)): not downloaded, needs the owner's yes |
| Play in the 1204 nut | C5 ground sets come with light preload (P2) as standard, so no play is expected; no figure given |
| Holiday | Closed 28 Jan to 14 Feb. Air 5 to 15 workdays, sea 15 to 35. How long before an order leaves is not stated |
| Class H | Not on the rail pages. LiMo's answer of 18 Nov: class H is 10 % more than class C. The basket offers no choice of class (Antigravity, reported) |

What is left to ask:
> Hi Amy,
>
> Three questions before we order in early January:
> 1. We would like class H on three rail sets (2 x HGW20CC 650 mm, 1 x HGH15CA 350 mm). How do we order and pay for that in your online store?
> 2. Our NEMA 24 motors have 5.1 mm holes on a 50 mm square. The HM10-60 and HM12-60 have M5 threads at 49.5 mm. Can you make them at 50 mm?
> 3. If we order on 4 January, will everything ship before your holiday on 28 January?
>
> Thanks

### HM10-60 and HM12-60 against our motors
| | HM10-60 | HM12-60 | Our motors (makers' drawings) |
|---|---|---|---|
| Motor holes | M5 threads, 49.5 square | M5 threads, 49.5 square | 5.1 through, 50 square (Z ± 0.2, X ± 0.25) |
| Recess for the motor's pilot | 50 | 50 | Z 36, X 38.1 |
| Foot holes | 4 of 6.7: 46 wide, 45 long, first 29 from the motor face | 6 of 6.7: 46 wide, rows 40, 70 and 83 from the motor face (STEP) | - |
| Centre height, bore, length | 22, 10, 84 | 25, 12, 89 | - |

- **They do not bolt up as they are.** The holes miss by 0.35 at each corner; an M5 screw in a 5.1 hole has about 0.05. Same for X and Z, so `M13` stays "not ready to order" for both.
- **Ways out:** LiMo makes them at 50; or M4 screws with nuts through both (0.5 of play); or open the motor's four holes to 6. The recess is too big to centre either motor, so line the motor up by the coupling, or print or turn a ring.
- **Good news for the plate:** HM10-60's foot holes match the plate's pair at Z 605 and the adapter at Z 650. It has no holes at Z 618, so the top M6 pair, the one only 6 from the edge, can go if this mount is chosen.

## Baskets, 14 Dec (Antigravity's late answer, reported; unit prices agree with Claude's curl)
- **LiMo:** $726.56 with both mounts in C5; code `10OFF` gives $653.88; DDP sea $129, so **$782.88**. No VAT line shown. The C7 mounts in `M13` are $11.72 cheaper before the discount.
- **StepperOnline Germany** (3 kits, driver, 48 V supply): £293.73 in one parcel, import VAT on top (20 % is about £58.75). Driver `M14` is on backorder there, about 12 to 14 January.
- **StepperOnline China** (brake motor, 24 V supply): £155.54 with tax. Brake motor: 2 left. The 24 V supply is a pre-order, about 17 days.
- `E04` has a "+V ADJ" screw in the product photo: agrees with A10.
- RS `E32`: still blocked.

## Tube 12 x 8: second search (Antigravity, 14 Dec; prices reported unless marked)
- **Nothing stated as polyether beats Festo at RS (£76.29 for 25 m delivered).** Next: Roladex PUET12/080CB-25, £91.06; Tameson, £103.63 for 11 m.
- Far cheaper: AliExpress polyurethane 20 m £30.99 delivered, but the page does not say ether or ester. Ester breaks down in water: do not use it for this.
- Braided PVC, 8 inside and 11.2 outside, 10 m for £11.59 delivered (EOTrader): only for parts that do not move. No bend life given, so not for the chain.
- **One 25 m Festo pack covers all 11 m, so mixing saves nothing.** Suggestion stays: Festo.
- **Curl check, 14 Dec:** only one price could be confirmed, John Guest PM011213E (12 mm to 3/8 BSPP) £3.72 at FluidAirFittings, in stock, as reported. Roladex, EOTrader, Hosemaster and Pipestock refused twice, also slowly. Check the chosen part again before it goes in the BOM.
- 12 mm push-in fittings stated for water: John Guest straight to G3/8 £3.30, to G1/2 £2.68 (Pipestock, £11.99 delivery); bulkhead £6.93 (Amazon). Check with the maker that they suit soft polyurethane tube.

## Steel, epoxy and electrical prices (Antigravity, 14 Dec; BOM not changed)
"Checked" = read by Claude's curl too; the rest is reported. All inc VAT.
| For | Best find | Price | Notes |
|---|---|---|---|
| Z plate stock (`M12`) | Ground O1 tool steel 125 x 15 x 500, [Engineering Supplies](https://www.engineeringsupplies.co.uk/SKUSSGPM15x125x500.html) | **£80.16, checked**, in stock, + £5.95 to £9.95 | Flat to 0.005 in per 18 in (0.13 over 457). Needs cutting to 350 |
| | Same steel cut to 125 x 15 x 350, [Coventry Grinders](https://www.coventry-grinders.co.uk/product/metric-gauge-plate/) | £62.74 + delivery (not shown) | Not confirmed by curl. Flatness only 1 in 1000 |
| | Plain mild steel 130 x 15 x 350, [K I Metals](https://kimetals.co.uk/materials/mild-steel/mild-steel-flat-bar/kim150936) | £22.58 + delivery | Mill surface: would need facing both sides |
| Rail seats (D-455) | 2 x 1 kg GlassCast 10, [Easy Composites](https://www.easycomposites.co.uk/glasscast-10-clear-epoxy-casting-resin) + Everbuild 450CL silicone | £47.90 + delivery; **£7.99 checked** | Thin enough (450 mPa.s), poured up to 10 deep, 15 °C or warmer, 7 days to full cure. The PrintNC wiki itself names EPO 652, not this one |
| A3 | Pizzato CS AR-22V024 safety relay, [LED Controls](https://www.ledcontrols.co.uk/sensors-machine-safety/safety-relays/cs-ar-22v024-pizzato-safety-module-3no1nc-category-3/) | **£117.30, checked**, 3 in stock, + £8.00 | £17 less than the Wieland delivered |
| A14, `E10` | 5 x M8 PNP-NC, [Finglai Electric](https://www.aliexpress.com/item/32697192127.html) | £21.45 delivered | The only cheap one whose page says "PNP NC". Aisson Store is £13.85 but does not say clearly |
| A13, `S04` | igus CF140.15.04.UL, 5 m, [page](https://www.igus.co.uk/product/CF140_UL?artnr=CF140.15.04.UL) | **£44.10 (£7.35 a metre before VAT, checked)**, free delivery | Made for chains, screened, 9.5 outside, bends to 71 (our chain: 75). `S04` now is £21.49 and not for chains. CF881 is cheaper but needs 106 |

- **The steel prices are for the bar only.** Drilling, counterbores, pocket and threads are not priced: quote `M12_2Z_ZPlate_125x350x15_steel.step` (JLCCNC or a local shop). `M12` stays as it is until then.

## Z motor mount elsewhere (Antigravity, 14 Dec, reported)
- **Nobody states 50 mm motor holes.** Two AliExpress drawings give the same as LiMo: M5 threads on 49.5, recess 50, feet 45 x 46, centre height 22. So the mismatch is normal for this type: plan on M4 screws with nuts, or opening the motor's holes to 6, unless LiMo agrees to 50.
- LiMo's is the cheapest (C5 $24.86, shipped with the rest). Next: [Gearmotion](https://www.aliexpress.com/item/1005012362784776.html), C5 £30.91 delivered.
- 8 x 10 coupling: LiMo $3.21, rated 6 Nm; enough for the 3 Nm motor. No need to buy elsewhere.

## Owner's answers and what followed (101st session, 14 Dec)
**Approved:** `E04` kept and turned down (D-461), chain cable `S04` (D-462, in the BOM), five M8 sensors `E10` (D-463, now in the BOM), download of LiMo's files. **Refused: the Festo hose, too dear.** The owner did not pick the LiMo or VFD message: nothing sent.

**LiMo's files are in** (`cad/vendor/limo_hm10_60.step`, `limo_hm12_60.step`, `drawings/limo_sfu1204_bk10_bf10_ends.pdf`), measured with CadQuery:
- Motor holes on both: M5 (4.2 drill) on **49.5**, as the drawing pictures say. The mismatch with our 50 stands.
- HM10-60: foot holes 6.7 at 46 wide, rows **29 and 74** from the motor face; centre height 22; recess Ø50, then Ø36 bore.
- HM12-60: foot holes 6.7 at 46 wide, rows **40, 70 and 83** from the motor face. So the "70" in the table above is the second row, not a length. Same rows as the owner's third-party model `hm12_60.step`.
- 1204 screw, BK10/BF10 ends: Ø10 bearing end 39 long with M10 x 1 x 14, then **drive end Ø8 x 15**. So the 8 x 10 coupling is right (`M08`).
- By arithmetic (screw shoulder at the mount's outer bearing face, which is an assumption): screw end and motor shaft are 14 apart, and the D25L35 coupling grips about 10.5 of each. Not modelled yet.

**VFD `S02`:** the maker's manual ([GT series](https://buildbotics.com/upload/vfd/Huanyang-GT-manual.pdf), pages 11 to 18) shows RS-485 terminals 485+ and 485- on the control board, with a jumper for the 1.5 to 2.2 kW models: **built in.** Braking resistor: the manual draws terminals P and Pr for 0.75 to 2.2 kW, but only under a 380 V heading, and the seller's page says no. Not settled, and not needed: there is no resistor in the BOM, so the spindle stops on a slower ramp. The seller message is no longer needed.

**Hose:** the spindle's water barbs are 9.0 across, so a soft 8 mm bore hose with the clips already in `S05` fits: no push-in fittings. Braided PVC is £12.77 for 10 m (The Hosemaster, curl 14 Dec; outside size, VAT and delivery not seen), but no braided PVC found states that it may move in a chain. hosesuk.co.uk is trade only, £500 minimum. Asked Antigravity for 12 x 8 ether polyurethane by the metre ("Cheaper 12x8 hose and M8 PNP-NC sensor").

**Answer (Antigravity, 14 Dec; it ran out of Google quota at 10:58, so there is no final table, but both helper reports were read from its chat):**
- **Sensor, reported:** option "AY PNP NC" can be selected, £4.29 each, 9 left, free shipping over £8: £21.45 for five. 2 mm sensing, M8 x 50, 1.2 m cable. "3-wire" is not written on the page. The 1.2 m cable needs lengthening. `E10` changed.
- **No hose rated for chains, or stated as ether polyurethane, was found under £35.** Cheapest ether: FT Pro PUET12/080CB-25, 25 m, £80.04 plus delivery (WFP UK, reported). igus CFAIR CAPU.A.12.0 is made for chains but needs a 120 radius (our chain: 75) and costs £100.06 for 11 m. Altec soft EPDM 8 x 11.2: £81.90 for 15 m (£4.55 a metre ex VAT, read by curl).
- **Plain polyurethane 12 x 8**, ether or ester not stated: Amazon UK [B0FNWFX6G9](https://www.amazon.co.uk/dp/B0FNWFX6G9), 6 m £12.99 (curl), so £25.98 for 12 m. The ester kind is sold as unsuitable for water. Not suggested.
- **Braided PVC, 8 x 13:** Prevost's datasheet ([SURFLEX 8](https://docs.rs-online.com/cfb4/A700000014194662.pdf)) gives 8 x 13 and a **56 radius**, inside our 75, 15 bar. It does not mention chains. RS PRO CR 8 x 13.5 has a 29 radius, but is over the 13 that fits the 25 x 77 chain. So the size and bend work; life in the chain is unknown.
- **Suggested:** braided PVC 8 x 13, treated as a part to inspect and replace. Outside size must be stated as 13 or less. Still to do after the owner's yes: a UK listing with the outside size, live price and delivery (The Hosemaster's £12.77 does not show it). Buy with the chain.

**Rack stop, what (a) means:** the 2 mm is our own margin in the check script, not a limit of any part. At 1.27 from home the tools still clear their forks and nothing touches. What is given up is 0.73 of room for adjusting the Y home position or the rack when the machine is built. If more is needed then, the soft limit refuses the move, it does not crash; (b) can still be done, as the parts are printed in Phase 2. Suggested: (a). Owner to decide.

## Not done
RS `E32` (blocked).
