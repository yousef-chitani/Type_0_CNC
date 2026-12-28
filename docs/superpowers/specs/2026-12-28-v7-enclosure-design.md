# Final v7: enclosure from first principles, X motor folded

**State: approved by the owner on 28 Dec 2026 with the motor folded, cap £5,514 (D-563). Drawn 28 Dec 2026 (section 10, D-565), then made one box with a cap of £5,590: section 11 is newest (D-567);** plan: `docs/superpowers/plans/2026-12-28-v7-enclosure.md`. The old enclosure is only hidden in `Type_0_v7C`, not deleted. Sketch: `docs/v7c/enclosure_concept.png`. mm, machine coordinates as in `2026-12-26-v7-final-design.md`: X left to right, Y front to back, Z 0 on the bench top.

## 1. What it is for
The owner, 28 Dec 2026: shield the mechanical and electrical components; easy access to fixturing and maintenance; make it smaller by folding the X motor.

- **Not a goal:** a smaller bench, less noise, a sealed X axis.
- **It fails if** coolant reaches a Y rail, a Y motor or the electronics, or if greasing the machine needs a tool to open it.

## 2. Approaches
| | What | Why, why not |
|---|---|---|
| **A, taken** | A tall sealed cell round the wet middle; low dry covers on both sides that come off by hand | Only the cell must be tight |
| B | One big box with more hatches | More seams to seal, reach stays poor, the monitor blocks the right door |
| C | Low guards, open top | Flood coolant and chips get out |

The owner asked for A to be written up, with the X motor folded behind.

## 3. X motor: folded behind the screw, outside the wet cell
**Changed from the chat of 28 Dec.** There the motor lay partly inside the cell. It then needed a watertight cover and rear bellows that fold to about 40, which no source supports. Moved right, it stays out of the cell.

| | Now | New |
|---|---|---|
| Motor | in line, X 410 to 556 | behind the screw, body X 327 to 453, Y 684 to 746, Z 437 to 499 |
| Drive | coupling | belt 1:1, HTD 5M-300 x 15, two 20 tooth pulleys: the same parts as on Y |
| Belt cover | none | printed, X 453 to 493 |
| Screw bearing | HM12-60 | the BK12 that comes with the screw set, near X 406 to 453 |
| X screw | 742.5 | about 825, cut from 850 |
| Riser under the bearing | 60 x 30 bar, 99 long | 147 long, 48 past the end of the beam |
| Motor plate | in the HM12-60 | 80 x 6 steel, like the Y belt plates |

- **Room:** boxes of the motor, and of plate, belt and cover, touch no other part of the machine over the whole travel. The old frame was not in that check: the middle rail (bottom at Z 520) is 21 above the motor.
- **Corrected while drawing (D-564):** the motor ran 1.1 into the rear right post. That post stands turned now, X 325 to 388, Y 769 to 807, like the front right one: 24 clear.
- **Stiffness, calculated:** the longer screw gives 0.4 µm more at 200 N, the belt 0.1 (belt stiffness assumed). About 62.6 µm against 62.1.
- **Screw speed limit, calculated:** about 2,960 rpm with a 20 % margin.
- **Bellows:** unchanged.
- This replaces D-396 (motors in line) for X on `claude/v7c`. Z stays in line.

**What the fold is worth: about 60 of width.** With the motor in line the same enclosure would be about 1010 wide.

## 4. Size
| | Old | New |
|---|---|---|
| Wide | 1035 | **950** (X -435 to 515) |
| Deep | 910 | 910 |
| High, middle | 884 over X -425 to 363 | 884 over **732** (X -366 to 366) |
| High, sides | left 884, right 540 to 884 | **583** |

- **Not the 885 I first said.** The two Y cable loops need X 426 to 498 beside the roller, with or without a folded motor.
- **Left side 10 further out:** the Y home sensor reaches X -420, only 2 from the old sheet. The new cover hangs 10 past the bench edge.
- **Bench stays 1035:** the 820 electronics plate has to fit between its legs. This leaves 95 of free bench on the right.

## 5. The parts
Timber is CLS 38 x 63, varnished. Sheet is 3 mm white, all rectangles.

| Part | How | Comes off |
|---|---|---|
| **Cell frame** | 4 posts 843, top rails, middle rails at Z 520 to 583, front and rear kerbs | never |
| **Cell sides** | the old upper inner walls (844 x 307) and four cheeks (270 x 75), screwed and sealed; bellows below, as before | never |
| **Tub** | the splash tub as designed | never |
| **Front doors** | two clear leaves 776 x 323 x 4, hinged to each other and to the left post, folding left. They close onto foam at the right post, with a catch and the interlock switch there. Drip lip as before | open by hand |
| **Rear panel** | 732 x 881 on foam; sits on two pegs, four hand knobs | yes, by hand |
| **Roof** | 910 x 732 on foam, screwed; carries the light | with a screwdriver |
| **Left cover** | side 910 x 583 and top 910 x 72 as one L; hooks over the middle rail, two hand knobs | yes, by hand |
| **Right door** | 910 x 583, hinged at the back, catch at the front | open by hand |
| **Right roof** | flat, 910 x 152, on a rail laid flat at Z 542 to 580 | with a screwdriver |
| **Strips** | front 72 and 152 wide, rear 69 and 149 wide, all 583 high | with a screwdriver |
| **Console post** | CLS on the bench at X 528 to 591, tied to the right front post; carries monitor, keyboard and control panel where they are now | never |

**Fixing rule:** a part that never comes off gets silicone. A part that comes off gets foam strip and never silicone. Knobs are printed and turn M6 screws into inserts in the timber.

**The X axis cannot be covered on top.** The carriage fills that space over its whole travel, so the cover promised in the chat of 28 Dec is not possible. Instead: a 30 high lip along the front of the beam (up to Z 457, 3 below the carriage), a 300 x 120 skirt on the head, the seals on the rail blocks, and a wipe with oil after wet work. X will be splashed, not flooded.

**Electronics** stay under the bench front, outside the cell. This design does not change their doors or vents.

**Tool locker: goes.** Its space is now 152 wide. Tools stand in printed holders on the flat right roof instead, open to dust.

## 6. Access
| Job | Open |
|---|---|
| Clamp work, set the vise, clean the tub | front doors: 650 wide, gantry parked at the back, nothing above the plate |
| Left Y: grease, belt, motor, sensor | left cover |
| Right Y: grease, belt, motor; X motor and belt; cable loops | right door |
| Tool rack, rear Y bearings, X cable chain | rear panel |
| X rails, X nut, Z axis | front doors, or rear panel |
| Spindle hoses, Z motor | front doors; roof for the top |

**Assumed:** the left side and the back can be reached. If either stands against a wall, the bench must roll out or this has to change.

## 7. Money
| | £ | Basis |
|---|---:|---|
| X screw 850 instead of 750 | 8.17 | LiMo's page, 28 Dec 2026: 171.57 against 159.57 USD, less 10 %, at the list's rate |
| HM12-60 not bought | -13.03 | LiMo's page, 28 Dec 2026: 19.14 USD, same way |
| 2 pulleys | 8.54 | list `M15`: 4.27 each, 2 Dec 2026 |
| Belt | 6.14 | list `M16`: price without the offer, 26 Dec 2026 |
| Motor plate, longer riser, screws | 6.00 | **estimate** |
| **Folding the motor** | **15.82** | |
| Second roll of foam strip | 4.50 | list `N01` |
| M6 inserts | 5.00 | **estimate** |
| Sheet, timber, bellows, hinges, doors | 0.00 | still two sheets (78 % used) and ten lengths (23.2 m), both test-fitted |
| **New enclosure** | **9.50** | |
| **Together** | **25.32** | |

**v7 becomes about £5,513.71: £13.71 over the £5,500 cap.** Without the fold it is about £5,497.89, inside it. Antigravity was not running, so the pulleys, belt, foam and inserts were not read again today.

## 8. To prove while drawing, before anything is ordered
1. ~~The new motor's real length.~~ **Checked:** the kit's page (stepperonline.co.uk, 28 Dec 2026) lists 24HS40-5004D-E1000, body 122: the motor in the model.
2. **The cable loops** at X 442 and 482, 32 thick each, against the belt cover, trunking and door, over the full Y travel. D-547's hose test still stands.
3. **The cable hood** through the bench (X 474 to 566) now lies half outside. It has to move left, with its hole and trunking.
4. **Belt pull on the screw end:** the Y layout copied, with room to tension the belt.
5. **The folding doors:** 4 mm sheet, 650 out from the hinges, may sag. Stiffen the free edge or rest it on the kerb.
6. **The head skirt** against rack, vise and tub at every end of travel.
7. **Every service point** reached with a real hand and tool size, not by eye.
8. All v7C checks, with new ones for the fold and the access table.

## 9. Left to the builder
Hinge and knob positions, insert type, foam size, the shape of the belt cover, tool holders and pegs, and the corner joints of the timber.

## 10. As drawn (28 Dec 2026, D-565): this replaces what differs above
In `Type_0_v7C`, by `tools/fusion/v7c_enclosure.py` and `v7c_bench.py`. Outside 950 x 910 x 884, sides 583, as approved; the console pocket reaches X 607 as before.

| What | Above | Drawn | Why |
|---|---|---|---|
| Right door | 910 x 583 | 800 x 529, from Z 54 | drawn to clear a mains trunking 48 high; it laps the kerb by 9. The trunking is now a printed cover 23 high (D-566), so the door could go lower: not done |
| Right kerb | full length | Y 160 to 715, a strip of sheet at each end | cable hood in front, power cables behind |
| Head skirt | 300 x 120 | **none** | tried on the solids: 300 wide hits both bellows, 120 high hits the plate and the racked tools. 140 x 30 fits, but hides behind the coolant ring |
| Beam lip | 30 high | 45, of which 18 on the beam | 3 of overlap cannot be fixed |
| Covers | 910 long | shorter, with small fixed caps | the cell posts reach X +-388 |
| Front doors | two of 323 | 323 and 321 | 2 free at the right post; they fold from 0 to 180 past the monitor |
| Cable loops | clamps Y 690 and 540, Z 430 | Y 665 and 515, Z 420, 740 to 760 free | room 5 or more, tightest bend 75 (`tools/v7c_loops.py`) |
| Y belt covers | off by hand | new lid, open at the bottom, lifts straight up | 19 free in front, 27 needed |

- **Money: £5,513.21.** Pulleys 4.34 each (26 Dec), inserts 4.36 and foam 4.50 (Amazon, 28 Dec).
- **Stiffness: 62.4 µm**, and about 0.1 more for the belt.
- **Access** (`tools/v7c_access.py`): 41 jobs reached and 14 parts come off, on the solids. The tool sizes are assumed.
- **Not solved: the Y motors.** They only come out forward, and the front posts stand in the way, as in the enclosure before this one. Those two posts are screwed, not glued.
- **More than the table in section 6 says:** cleaning the drain strainer needs the rack cover off.
- **Not proved:** the loop with real hoses, the way from the bench holes up into the fixed clamps, the sag of the doors, the brackets of the clamps, and that it is watertight.

## 11. One box (28 Dec 2026, D-567): this replaces what differs above
The owner: no seams, gaps or steps; paint; bought parts keep their colour. Mock-up he approved: `docs/v7c/enclosure_look.png`; as drawn: `docs/v7c/box.png`.

**Ways looked at:** paint only (about £30, but gaps, braces and strips still show); flush sides with the steps kept; one box as wide as the enclosure (the electronics plate, 820, and the control panel, 265, do not fit); **one box as wide as the bench: chosen.**

- **Box:** X -437 to 610, Y -100 to 810, 884 high, on a bench top of 1047 x 910. White sheet: roof 1047 x 910, back 1041 x 881, left side 910 x 881, right door 876 x 866 on three hinges, strips and a front panel. The inner cell, front doors, bellows and head are as in section 10.
- **Bench:** 12 ply back 1047 x 663 and left side 898 x 663 on packers, right door 538 x 498. Calculated 20 to 40 % stiffer than the braces with a screw every 150 (`tools/twin/v7_bench_sides.py`): keep to that spacing.
- **Holes:** back: 30 for the compressor's hose (it stands outside, behind the machine) and the inlet cut-out; left: four of 65 (133 cm2) under a printed grille, the way out for the air.
- **Fan (D-568):** `E18` (9803-230) blows in through its own grille and filter, at the right, in a printed panel 178 x 234 x 38 that takes the place of the lower timber. 51 m3/h is needed. Web listings give 55 to 105 or more, and a cut-out of 122 or 124: measure the fan before printing. Pictures: `docs/v7c/bench_vents.png`.
- **Mains:** inlet in the back at X 470, 130 under the bench surface; the lead runs under the top beside the right apron and comes up under the isolator.
- **Paint:** visible timber and plywood, about 3 m2, two coats, anthracite (RAL 7016). Fill joints first. Inside: varnish.
- **Sheets:** 2 white, 1 of 12 ply, 1 of 18 ply; timber 6 and 10 lengths, no spare (`tools/v7c_nest.py`).
- **Open:** the C14 inlet and its closed box are only a reserved room of 60 x 50 x 60: read the maker's drawing before cutting. With the right door open the back of the isolator can be reached: it needs a cover over its terminals. The right door is one thin sheet: catches at top and bottom keep it flat.
