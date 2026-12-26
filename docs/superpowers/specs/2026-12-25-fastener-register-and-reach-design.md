# Fastener register, reach check and order of assembly (25 Dec 2026)

**Status: the owner read the proposal and added two rules (D-514) without objecting to the rest; taken as agreed unless they say otherwise.** Part 2 (assembly) of the digital twin, D-511 to D-514. Nothing is built.

## Results so far (26 Dec 2026): sections 1 and 2 are built, the rest is not
**`Type_0_v6.1` was missing most of its screws.** The script that made it copied ten groups by name and left three out. 311 screws, nuts and washers are back in (version 23, D-518). 28 old ones that hold replaced parts were left out.

**416 screws and studs are numbered in `docs/fasteners.csv`: 251 fit, 13 are inside suppliers' parts, 152 do not fit.** Read from Fusion's own solids, about 20 s in all. Tested with 960 planted faults (moved 1 mm, moved 7 mm, drawn high, too short): 959 noticed. All 44 X and Y rail screws fit.

**Fixes for tables a and b, except F13, F14, F66, F109, F121 and F122, are in `tools/fusion/v61_holes_right.py`, not in the model yet (26 Dec).** These counts are from version 23.

**a. Holes that are not drawn yet (70). Needed before the parts are ordered or cast:**
| Part | Missing | Joints |
|---|---|---|
| Casting | 12 stud pockets, 8 M8 inserts, 10 M4 rack holes (12 are needed, D-520) | F01, F23, F02, F03 |
| X gantry tube | 16 M6 for the side plates, 2 M6 for the X motor riser (X 376) | F74, F75, F78, F79, F85 |
| Y frame tubes | 8 M6 splash shields, 2 M6 middle riser screws (Y 15.6) | F26, F27, F57, F59 |
| Y frame tubes | 4 rear riser holes are drawn at Y 40.0; the riser needs 40.65 | F56, F58 |
| Rack cylinder sliders (Phase 2) | 8 M3; the model's 16 x 16 pattern does not match SMC's American table (28.7 x 16, 4.6 deep); metric drawing needed | F13, F14 |

**b. Wrong (58):**
| What | Fix to try first | Joints |
|---|---|---|
| Z plate: the 10 rail screws sit 5 mm off the plate's holes | the plate is right, the drawn rails are wrong: put the rails right (D-520) | F76, F77 |
| X bearing riser: 2 holes 0.75 off (the two Y BF12 risers have the same fault) | move them 0.75 in all three; order files done | F92 |
| Rack carriages: 16 screws M4 x 12 are 4 too long, they hit the bottom | M4 x 8 | F15 to F18 |
| Tool forks: 14 screws M5 x 12 end inside the lock nut | M5 x 16 | F43 to F49 |
| Z ballscrew nut: 6 screws M4 x 12 hold by only 2.9 | M4 x 16 (holds 6.9) | F115 |
| 5 screws M6 x 12 at the bottom of the Z plate sit in 3 mm of metal | look at that part | F66 |
| Spindle clamp: 3 screws M8 x 45 do not suit the holes | measure the real clamp first (`S03`) | F109 |
| 2 screws M6 x 30 at Z 605 have nothing under the head | leftovers? look | F121, F122 |

**c. Only the drawing (24):** heads drawn about 1 above their seat (F90, F97, F106); Y motors 0.38 too high against their plates (F07, F08); 4 belt plate screws over slots (F60, F61).

**Two casting studs touch plate screws:** studs 1 and 4 (X -180 and 180, Y 80) against the plate screws at X -175 and 175, Y 85. Move them to Y 120, as line 3.1 says.

**Not checked yet:** holes with no screw in them; screw counts against the parts list; the screws of the Z motor and its mount (the old ones were for another motor, no new ones are drawn); bench, enclosure and console, which have no screws. Sections 3 and 4 (tool and hand reach, order, covers last) are not started.

**Run it again** (Fusion open with `Type_0_v6.1`): `python -X utf8 tools/twin/fusion_export.py FACES.json.gz`, then `python -X utf8 tools/twin/fastener_check.py FACES.json.gz PROBE.json --register docs/fasteners.csv`. Numbers are kept. `--plant` runs the planted faults.

**Why.** The owner wants proof that every screw fits its hole and that a tool and a hand can really get there. The December test run could not show either.

## What the model has today
From `cad/v6/v61_boxes_2026-12-25.json` (`Type_0_v6.1`, 1,540 bodies, sizes and names only):
- 872 bodies are just called "Body 1", "Body 2" and so on.
- 82 bodies have a name that says screw, washer, nut or stud. A rough search by head size finds about 176 screw-shaped bodies; it can miss low-head and countersunk ones.
- Three parts-list lines alone (`X18`, `X20`, `X21`) come to about 300 screws.

So names cannot be trusted. Fasteners and holes must be found from their shape, then numbered.

## 1. Numbering
One group per joint, meaning the parts held by one set of screws. The screw and its holes share a number, so what belongs together is plain to read:

| Item | Number | Example |
|---|---|---|
| Fastener | `F07-03` | group 7, screw 3 |
| Its holes, from the head down | `H07-03a`, `H07-03b` | a = clearance hole in the first part, b = thread in the second |
| Nut, washer | `N07-03`, `W07-03` | |
| Hole with no fastener | `P12-01` | with its purpose: dowel, cable, drain, adjustment |

- The register is `docs/fasteners.csv`: number, step, size, length, head, both parts, hole size and depth, thread length, tool, who makes the hole, parts-list line, results.
- In Fusion the number is stored as an attribute on the body or hole face. Bodies keep their names, because the scripts in `tools/fusion/` find them by name.
- The same group number goes on the drill drawings, the screw bags and the assembly steps.

## 2. Checks on the register
1. Every fastener has all its holes. Every hole has a fastener or a stated purpose.
2. The holes of one screw line up, within the play of the clearance hole.
3. Sizes agree: thread, clearance, counterbore, washer.
4. The screw is long enough to hold and does not hit the bottom. Minimum thread length: 1 x the screw size in steel, 1.5 x in aluminium (rule of thumb, owner to agree). Thin tube walls are listed separately.
5. The screw has a straight way in at its own step.
6. Counts per size and length match `docs/bom.csv`.

## 3. Can a tool and a hand reach it?
Tested at the step where the screw is tightened, with only the parts fitted so far.

1. **Access width.** For each screw: the largest ball that can travel from open air to its head. One number in mm, from one map of free space per step. Wide ones pass at once, and only the narrow ones need steps 2 and 3.
2. **Tool.** Standard-size tools (stand-ins are fine for tools, D-514) are placed in the screw: short and long hex key, ball end, bit with extension, ratchet, spanner. Each is tried all the way round. It must go in, turn far enough to take the next bite (60 degrees for a hex key, one click for a ratchet) and come out. The simplest tool that works is written in the register.
3. **Hand.** Where the tool's handle ends, a hand must fit and have a way out to open air, with the forearm behind it. Three shapes: fist on a handle, flat hand, two fingers. Sizes: published figures for a large hand, with their source, until the owner gives their own. A loose nut needs a second hand or spanner at the same time.
4. **Sight.** Screws that cannot be seen are marked "blind". That is a warning, not a failure.

**Result:** green, amber or red on the 3D model, with the reason and a fix to try in this order: tighten it at an earlier step, use another tool, use another screw, change the part.

**Servicing:** the same check on the finished machine for what must come off again: spindle, ballscrews, Y belts, tool rack, electronics plate.

## 4. Covers go on last (D-514)
**Rule:** covers and other parts the machine does not need in order to stand or move go on at the last possible moment.

- Every part is marked **structure**, **function** or **cover**.
- For each cover the checker works out the latest step at which it still has a way in and its screws can still be reached, and puts it there.
- If that is not at the end, it names the part in the way. First fix to consider: change the cover (split it, open a slot, turn the screws round) so that it can go on last.
- **Holes early, covers late:** holes for a cover are drilled and tapped with the bare part, so no chips fall into rails and screws.
- **Three deadlines** (Claude's call, the owner may change them): safety guards before that part is first powered (isolator cover, Y belt covers); seals before the first coolant (splash tub, bellows); the rest at the very end.
- **Phase 2 parts are left out of the Phase 1 order,** then checked as an addition to the finished Phase 1 machine.

**The December draft order breaks this** (`steps_config.json`, 72 steps):

| Step | Part | Fitted before |
|---|---|---|
| 3 | Bench side door | the machine |
| 11 to 14 | Tool rack with its way covers and top cover (Phase 2) | Y rail bolts, Y rollers, gantry |
| 33, 45 | Tube end caps | gantry, Z axis |
| 34, 35 | Splash shields and their bolts (panels are Phase 2, `N02`) | gantry |
| 43 | X roller lid | X motor, Z axis |

**Check first:** can the glued four-sided splash tub, and the tool rack, still go in when the gantry is on? If not, either the design changes or the gantry comes off again for Phase 2.

## 5. Proving the checker
- Plant faults: a hole moved 1 mm, a missing hole, a screw 5 mm too long, a wall 15 mm in front of a head. All must be found.
- It must find the tight places Gemini measured on 18 Dec, such as the two centre screws of the front Y risers, with 20.2 mm above the head.
- Try three to five amber places by hand on real parts once the bench and cabinet exist, and correct the hand sizes if the result is wrong.

## 6. Limits
- Hands are soft and the model hand is not: amber means "try it", for example with a printed or cardboard copy.
- It does not say whether a screw is strong enough, only that it can be fitted.
- The bench, enclosure and console have no screws in the model yet. They must be drawn, or listed as not checked.

## Optional, from the owner
Hand sizes in mm: width of the fist, width and thickness of the flat hand, thickness of the forearm, elbow to fingertip. Nothing waits for them.

## Approaches considered
| | For | Against |
|---|---|---|
| **Numbers found from shape, access width first, exact tool and hand test on the narrow ones (chosen)** | Finds screws whatever they are called; fast; one number to read per screw | The free-space map must be written |
| Number and check by hand in Fusion | No code | Hundreds of screws, and again after every change |
| Full human model (ergonomics software) | Realistic posture | Another program to learn and feed; more than one screw needs |
