# Screw counts and empty holes (26 Dec 2026)

**Result: three sizes are one piece short as drawn, and the three length changes add 30 more screws to buy. 42 joints have holes but no screw in the model; 20 of them are already bought (`X25`), 22 are not covered by the counts below.** Line 4.10 of `docs/must-verify.md`. Model: `Type_0_v6.1`, export of 26 Dec (`cad/v6/v61_round_faces_2026-12-26.json.gz`).

## Short
"Bought" is the order text of `X18`, `X20`, `X21`, `X25`, pack sizes and spares included. All 416 rows of `docs/fasteners.csv` were read: 395 counted, 21 left out (13 suppliers' own, 4 sensor bodies, 4 cylinder ends). 8 screws with no number were added (see Limits).

| Screw | Needed as drawn | With changes | Bought | Result |
|---|---|---|---|---|
| M4 x 8 socket, stainless (rack carriages) | 0 | 16 | 0 | **buy 16**; the 16 M4 x 12 are then not used |
| M5 x 16 socket, stainless (tool forks, rack cover) | 10 | 24 | 10 | **short 14**; the 14 M5 x 12 are then not used |
| M4 x 16 socket, steel (6 more for the Z nut) | 22 | 28 | 28 | exact, no spare |
| M6 x 12 socket, steel | 40 | 40 | 35 + 4 reused | short 1 |
| M6 x 20 socket, steel | 6 | 6 | 5 | short 1 |
| M8 x 45 socket, steel | 11 | 11 | 10 | short 1; 3 are for the spindle clamp, whose real size is not known |
| M8 x 32 casting studs | 12 | 12 | 0 | not in the list (`X25` note says so) |
| M8 x 8 grub screws, tram adjustment | 4 | 4 | 0 | not in the list (`X21` note says so) |

Everything else is enough. Exact, with no spare: M4 x 20, M5 x 14 low head, M5 x 18, M6 x 20 low head, M6 x 20 stainless, M5 lock nuts, M6 stainless washers. Full table: `python -X utf8 tools/twin/fastener_counts.py`.

## Joints with holes but no screw (42)
| Joint | Screws | Bought? |
|---|---|---|
| Base plate into the Y frame tubes | 20 M6 | yes, `X25` (24) |
| Rack end blocks through casting and base plate, 123 mm in all, no thread anywhere | 8 M5 with nuts | **no line found** |
| Y1 and Y2 BF12 risers into the Y frame tubes | 6 M6 | no (`X21` note says so) |
| X chain fixed end, X chain support at X -190, X home sensor target, into the gantry tube | 6 M6 | no; M6 x 12 would fit like the other supports |
| HM10-60 Z motor mount into the Z plate | 2 M6 | no (`X21` note says so) |

**Also missing, found by hand:** the 4 screws that hold the two Y BF12 to their risers (M6 x 50 if like the X one; 2 spare are bought). On both, the riser holes are 0.8 off the BF12 holes, the same fault as F92 on X.

## Empty holes (522 in the machine and cable chains)
| Kind, by shape | Made parts | Bought parts |
|---|---|---|
| In the 42 joints above | 90 | 2 |
| Tapped | 83: 54 fixture grid, 10 Z rail holes 5 mm too low, **19 others** | 60 |
| Clearance | 15 | 153 |
| Dowel | 32, fixture plate | 16 |
| Far wall of a tube, screw on the same axis | 4 | 0 |
| Bore | 0 | 2 |
| Opening (cable, drain, motor boss) | 4 | 11 |
| Doubtful | 4 | 46 |

**The 19 other tapped holes:** gantry tube 12 (8 on the front face at X ±337 and ±393, 2 at X 394, 2 at X -185), Z plate 5, Y frame tube 2 (Y 182). Several look like holes for older parts: the gantry side plates and the X motor riser need holes elsewhere (table a of the design note).

**Doubtful in made parts:** 4 holes of 6.0 in the coolant ring, 55 deep. The 6 clearance holes in the gantry tube floor (Y 580 and 616) meet no screw. Most empty holes in bought parts are their own end-cap, grease and spare holes; nothing to do.

## Limits
- **8 screws M6 x 12 of the lower X blocks have no number.** Each is drawn cut in two, so the register missed them. Also without a number: 2 M4 x 8 pan head near the Z motor mount and 2 M3 x 20 pan head for the mini PC; neither is in the four lines.
- Test: with every screw taken away, the holes of 237 of 239 fitting screws were reported (219 as joints, 18 as single holes). F54 and F55 were missed.
- 683 slots and part-round faces were not judged. The four Y BF12 holes above were hidden among them, so others may be.
- "Made" or "bought" comes from a list of names in the script, not from shape. A 5.0 hole can be an M6 thread or a dowel.
- Bench, enclosure, console and electronics have no screws drawn: not counted. The casting's 8 M8 inserts are in no line.
- Run again after the parts list or the model changes: `python -X utf8 tools/twin/hole_check.py`.
