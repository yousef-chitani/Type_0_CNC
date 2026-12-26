# Mould: do the walls bulge or leak, do the formers move? (must-verify 3.4, 26 Dec 2026)

> **Corrected 26 Dec by a second check (`2026-12-26-mould-review.md`):** wall to floor screws 4 x 40 every 100 do NOT pass when the bottom layer is tamped (304 to 394 N against 291): use one every 50, or 5 x 70 every 100. Walls and uprights under the plate overhang must not stand above the mix.

**Result.** There is no V6 mould drawing, so no mould has passed. By calculation, a mould built to the six rules below does not bulge more than 0.4 mm and its formers do not float or slide. **Leaking is not settled:** bare board joints fail; every joint needs a seal, and only a trial shows that the seal holds. The mix itself is harmless (0.002 MPa); the tamping sets every size.

**Rules for the mould drawing**
1. Walls of 18 mm board with an upright at least every 200 mm (230 is the limit). This is the old "batten every 200 mm" rule (`eg-moulds.md:56`, written for V2); it holds for V6.1.
2. Upright: an offcut 60 high and 100 deep behind the wall, 3 screws 4 x 40 up through the mould floor.
3. Wall to floor: one 4 x 40 every 100 mm. Corners: 2 screws 5 x 70, drilled first.
4. Each former: 3 screws 4 x 30 or more, up through the floor. Drain former: 2 screws 5 x 70, not one.
5. Seal every joint, former edge and screw head (`F18` silicone, `F12` tape) before waxing.
6. **Make the inside about 648 wide, not 650 (owner to decide).** In V6.1 the casting (X ±325) exactly fills the gap between the Y tubes (inner faces X ±325), so any bulge stops the tubes going on.

| Check | Load | Holds | |
|---|---|---|---|
| Weight of mix + steel plate, on the whole wall | 1,366 + 572 = 1,938 Pa | bulge 0.10 mm with no uprights | pass |
| One push of the tamper (675 N), no uprights | 3.2 MPa | bulge 1.9 mm, limit 0.5 | **fail** |
| Same, uprights every 200 | 3.2 MPa, limit 5 | bulge 0.39 mm (0.17 at 290 N) | pass |
| Upright tips / slides | 199 N per screw / 675 N | 1,009 N / 874 N | pass |
| Wall slides on the floor | 281 N | 291 N per screw | pass, just |
| Corner, 2 screws 4 x 40 / 5 x 70 | 675 N | 2,018 / 6,864 N; factor 3 asked | **2.99** / pass |
| All formers float (8.02 L) | 135 N | 570 N for one screw | pass |
| Former slides | 405 N | 477 N for 3 screws | pass |
| Drain former slides, 1 / 2 screws | 405 N | 364 / 728 N | **fail** / pass |
| Bare joint: gap that loses 1 % of the resin | | 0.03 mm; at 0.1 mm up to 37 % | **fail** |

**Hand check.** A wall strip 60 high, 18 thick, 600 between uprights, without the floor edge: I = 60 x 18³ / 12 = 29,160 mm⁴; P L³ / 48 E I = 675 x 600³ / (48 x 2,800 x 29,160) = 37.2 mm. Script: 37.3. Stress P L / 4 Z = 101,250 / 3,240 = 31.3 MPa; script 31.2. This tests the plate sum, not the floor-edge support.

**Sources.** Casting 650 x 710 x 60, 19.67 L, steel plate 26.9 kg, tube faces: `cad/v6/v61_round_faces_2026-12-26.json.gz` and `v61_boxes_2026-12-25.json` (D-393 and `requirements.md` still say 708.8). Mix 2,320 kg/m³: `eg-mix-test-plan.md:35`. Board: BOM `F10`; 2.8 GPa, 15 MPa, 600 kg/m³ are the low ends for particleboard at [Engineering ToolBox](https://www.engineeringtoolbox.com/timber-mechanical-properties-d_1789.html), not the B&Q board's own data (page blocked). Screws: BOM `T11`; pull-out eq. 8-12, sideways eq. 8-13, [Wood Handbook ch. 8](https://web.archive.org/web/2023/https://www.fpl.fs.usda.gov/documnts/fplgtr/fplgtr190/chapter_08.pdf). Push: 290 N down at elbow height, 675 N the most a braced person develops, [CCOHS](https://www.ccohs.ca/oshanswers/ergonomics/push1.html). Resin 0.25 Pa s, liquid up to 4 h 20: `epoxy-options.md:13-14`.

**Assumed, no source.** Tamper 50 x 50 mm. All of its pressure reaches the wall, as in a liquid (the most possible by pushing; the mix is "like damp sand", `eg-moulds.md:25`). Factor 3 on breaking loads. Bulge limit 0.5 mm. 1 % resin loss. Uprights do not give. Sideways screw figures are for solid wood, used for chipboard. Resin keeps reaching a gap at full pressure (the most possible; stone and filler will slow it). With a 30 x 30 tamper the uprights must be 190 apart; with half the pressure reaching the wall, 390.

**Not covered.** Blows: a hammered tamper can exceed 675 N, so **push, do not hammer, near walls and formers**. Standing on the steel plate. The mould floor bending (it needs the stiff deck of `eg-moulds.md:26`). Swelling or softening of the board. Screws splitting the board edge. Lengths and joints of the real boards.

**A test must still show:** (1) on one sealed corner with an upright, tamped as planned with a straightedge or dial on the wall: bulge under 0.5 mm; (2) no resin outside that corner after a night. The test-brick moulds can do both.
