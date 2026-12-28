# v7 enclosure and folded X motor: implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:executing-plans, in one session (Fusion takes one script at a time, so no parallel workers). Steps use checkbox (`- [ ]`) syntax.

**Goal:** draw the approved enclosure (950 wide) and the folded X motor in `Type_0_v7C`, checked and priced.

**Architecture:** one new script for the fold, a rewrite of the box list in the enclosure script, one new check for access. Existing v7C checks stay the gate.

**Tech stack:** Python, Fusion through `tools/fusion/v7c_lib.py` (`Fusion().script(COMMON + ...)`).

**Spec:** `docs/superpowers/specs/2026-12-28-v7-enclosure-design.md` (approved, D-563). Read both.

## Global constraints
- mm, machine coordinates. Never change `Type_0_v6.1` or `docs/bom.csv`. Replaced bodies are hidden with `v7C/dropped` and a reason, never deleted.
- Real part files, no stand-ins: motor `cad/vendor/24hs40_motor.step`, pulley and BK12 as already in the model on Y.
- Sheet parts are plain rectangles; openings are round holes. Two white sheets and ten CLS 38x63 lengths, no more.
- Total at most £5,514.
- At each task's end: its checks pass, save Fusion, commit.

## Review focus
1. Gantry at either end of Y: motor, belt cover and cable loops clear the frame, posts and right door (Task 1, 3).
2. Spindle far right (X +452 of travel): nothing of the carriage meets the longer riser or BK12 (Task 1).
3. Doors half open: leaves clear the monitor, the left cover and each other (Task 2).
4. Covers off and on again: they lift off without another part coming off first (Task 4).
5. Coolant running down the inside of the cell: every lower edge laps inside the tub or kerb, no seam opens onto a Y rail (Task 2).

## Task 1: fold the X motor
**Files:** create `tools/fusion/v7c_xfold.py` (`check`, `build`, like `v7c_rollers.py`); modify `v7c_plates.py` (riser), `v7c_screws.py` (its screws), `v7c_travel.py` (`group`: component "X drive (v7C)" is `Y`), `v7c_check.py` (`xfold`).

**Produces:** component `X drive (v7C)`; constants `XP = 453`, `MOTOR = (714.6, 467.7)`.

The Y1 drive is the pattern, turned: a Y drive coordinate y becomes X = 453 - y.

| Part | Place |
|---|---|
| Riser 60x30 bar, 147 long | X 306 to 453, Y 586.5 to 646.5, Z 430 to 460; beam screws stay at X 314.5 and 376 |
| BK12 | screw centre Y 616.5, Z 485; X 406 to 453 |
| X screw, 825 long | X -352 to 473 |
| Motor plate, 80x6 bar, 165 long | X 453 to 459, Y 586 to 751, Z 435 to 515 |
| Motor (24HS40-5004D-E1000, body 122, StepperOnline UK 28 Dec 2026) | axis at `MOTOR`, body behind the plate towards -X; slots ±4 along Y |
| Pulleys, belt 300-5M-15 | centres 99.62 apart, belt X 466 to 481 |
| Belt cover, printed | to X 493 |

Hide: HM12-60 (`Body1 (70)`), motor `Body35 (1)`, coupling, the old riser, their screws.

- [x] Write `check`: every part in the table at its box within 0.1; belt centres 99.62 ± 0.05; motor wholly at X ≥ 327; bearing height equals the screw's; no body overlaps another (`overlaps`). Run: FAIL, nothing drawn.
- [x] Draw it. `v7c_check.py xfold` PASS.
- [x] `v7c_check.py plates screws fasteners travel` PASS. Review focus 2 is `travel` with the new group.
- [x] Look at a screenshot; check walls beside every hole are at least 3. Commit.

## Task 2: the enclosure
**Files:** modify `tools/fusion/v7c_enclosure.py` (`BOXES`, `REPLACED`, `MOVED`, checks), `tools/v7c_nest.py` (`SHEETS`).

**Produces:** the names below, used by Tasks 4 and 5.

Timber (CLS 38x63): four cell posts 843 and middle rails as now, but the rear right post stands turned at X 325 to 388, Y 769 to 807 and the right middle rail is 828 long (both already in `BOXES`, D-564). Top rails front and rear X -366 to 366 (732). Kerbs front and rear as now. Left outer posts X -432 to -394, 542 long. Right posts X 474 to 512, rear one Y 769 to 807, 542 long. Right rail laid flat, Z 542 to 580, X 449 to 512. Kerbs right. Console post X 528 to 591, Y -100 to -62, 583 long, tied to the right front post.

Sheet: rear panel 732x881; roof 910x732; left cover side 910x583 (X -435 to -432) and top 910x72; right door 910x583 (X 512 to 515); right roof 910x152; front strips 583x72 and 583x152; rear strips 583x69 and 583x149; upper inner walls and cheeks unchanged; head skirt 300x120; beam lip 810x30 (Z 427 to 457). Under-bench panels unchanged. These sizes were test-fitted: 78 % of two sheets.

Doors: two leaves 776x323x4, hinges on the left post and between the leaves, catch and interlock at the right post. Hidden: locker, its lid, struts and triangles.

**Done 28 Dec 2026. What was drawn differs in places: section 10 of the spec (D-565).**

### Task 2, corrected positions (28 Dec 2026, 137th session): use these, not the two paragraphs above
Calculated on boxes outside Fusion, **not drawn and not checked on solids**. They touch neither each other nor any part of the machine or console; they do meet cables and the cable hood, which Task 3 moves. White parts fit two sheets (77 %), CLS 38x63 fits ten lengths (22.1 m).

Why the plan's positions fail:
- The control panel's switches and sockets fill X 439 to 557, Y -97 to -41, Z 78 to 160. The right front post and the console post ran through them.
- The left front post ran into the belt cover lid of Y1 (X -405, Y -40).
- The cell posts reach X +-388, so covers 910 long run into them. The covers are shorter, with small fixed caps at the corners.
- The right door could not swing past a console post in front of it. It ends at Y -30 now.

Unchanged from `BOXES`: four cell posts, side top rails, middle rails, front and rear kerbs, upper inner walls, cheeks.

| Part | X | Y | Z |
|---|---|---|---|
| stub left front low | -432 to -388 | -97 to -59 | 0 to 63 |
| stub left front high | -432 to -388 | -97 to -59 | 517 to 580 |
| post left rear | -432 to -394 | 744 to 807 | 0 to 542 |
| post right front | 449 to 512 | -38 to 0 | 0 to 542 |
| post right rear | 449 to 512 | 769 to 807 | 0 to 542 |
| console post | 569 to 607 | -97 to -34 | 0 to 580 |
| rail right flat | 449 to 512 | -38 to 807 | 542 to 580 |
| rail console front | 388 to 569 | -97 to -59 | 517 to 580 |
| top front | -366 to 366 | -97 to -34 | 843 to 881 |
| top rear | -366 to 366 | 744 to 807 | 843 to 881 |
| kerb console front | 388 to 569 | -97 to -59 | 0 to 63 |
| kerb rear right | 388 to 449 | 769 to 807 | 0 to 63 |
| kerb right | 474 to 512 | 0 to 769 | 0 to 63 |
| sheet: rear panel | -366 to 366 | 807 to 810 | 0 to 881 |
| sheet: roof | -366 to 366 | -100 to 810 | 881 to 884 |
| sheet: left cover side | -435 to -432 | -100 to 810 | -20 to 583 |
| sheet: left cover top | -432 to -363 | -58 to 807 | 580 to 583 |
| sheet: left cap | -432 to -388 | -100 to -58 | 580 to 583 |
| sheet: front strip left | -432 to -363 | -100 to -97 | 0 to 580 |
| sheet: rear strip left | -432 to -366 | 807 to 810 | 0 to 583 |
| sheet: rear strip right | 366 to 512 | 807 to 810 | 0 to 583 |
| sheet: right door | 512 to 515 | -30 to 770 | 3 to 583 |
| sheet: right door packer | 512 to 515 | 772 to 810 | 0 to 583 |
| sheet: console back | 512 to 607 | -34 to -31 | 0 to 580 |
| sheet: right roof | 363 to 512 | -34 to 768 | 580 to 583 |
| sheet: console cap | 388 to 607 | -97 to -34 | 580 to 583 |
| sheet: right rear cap | 388 to 512 | 769 to 807 | 580 to 583 |
| sheet: beam lip | -405 to 405 | 553.5 to 556.5 | 427 to 457 |

- **Console stays exactly where it is** (no 3 mm shift): front rail and console post keep their faces at Y -97. The control panel and the arm plate close the front right, so there is no front strip there. The pocket behind them reaches X 607; the rest of the enclosure ends at X 515.
- Left front: two short stubs instead of a post. The left side sheet hangs 20 below the bench top (603 high, not 583).
- **Doors:** left leaf keeps v6.1's three hinges (pin X -325, Y -101.5). The three right hinges are hidden and drawn again, turned 180 degrees, on the inside of the joint (pin X 0, Y -88.5), so the leaves fold inside to inside, 9 apart. `move.py` only shifts, so turned copies are needed. Right handle +266 in X; left handle hidden, it would hit the front strip at 180 degrees. Interlock +302 in X.
- Right door: pin X 519.5, Y 771, as the old bay door less 95 in X.
- Head skirt 300 x 120: position still open. Lip and skirt ride with the gantry and head: `group()` in `v7c_travel.py` calls everything in "Enclosure (v7C)" fixed, so put them in a component of their own and add it there.
- **`enclosure` cannot pass before Task 3's cables are moved.** Do Tasks 2 and 3 together, one commit. Two mains cables run at X 562, now outside the cover, and must enter the pocket through holes in the back sheet. The right front post (X 449 to 512, Y -38 to 0) stands in the way of the console cables. The loop at X 482 needs a look against the right kerb (X 474 to 512, up to Z 63).

### Task 2, what to change in the script (28 Dec 2026, 138th session)
Found by reading `v7c_enclosure.py`, `v7c_move.py`, `v7c_hide.py`, `v7c_nest.py`; nothing run.

- **Hiding a body that was moved stops with an error:** `hide` compares its box with v6.1's. First give it (0, 0, 0) in `MOVED`, as the old front doors have. This goes for the right hinges (rows 555 to 560) and the left handle (528). `home()` still gives v6.1's place for the turned copies.
- **`MOVED`, v6.1 row numbers:** interlock 518 to (302, 3, -31); right handle 530 to (266, 3, -31); left hinges 549 to 554 stay at (0, 3, -31). Keep the old reason texts as keys: `moved.json` and `dropped.json` are updated by key, so a renamed key leaves the old entry behind.
- **To delete with the locker:** `PIN0`, `PIN`, `TILT`, `FRONT`, `LOCK`, `lean`, `slab`, the triangles, the corner strips, ledges, and the "locker lid" row in `turns`. The v6.1 locker bodies are hidden already.
- **Old numbers in `CHECK`:** the count `want`; the limits -425, 612.6 and 887; `turns` (left leaf now carries the right one; right door pin X 519.5, Y 771). `sizes()` compares only the first 15 white parts of `SHEETS`.
- **`v7c_nest.py`:** the white list gets the new sheets; `BARS` 38x63 from 12 to 10.
- **Monitor arm plate** (Z 300 to 537) was screwed to the old rail at Z 474 to 537. The new front rail is at Z 517 to 580, so only 20 of height is left to screw into: look at it while drawing.
- **Task 3:** hood row 1543 goes to (-74, 0, -74) in all, its hole from X 520 to 456. Trunking 5 stands at X 546 to 569, outside the new cover (X 515). `tools/v6_hanging_loop.py` reads v6.1's boxes: give it v7C's (`now.json`), clamps at Z 430.

- [x] Write the new sizes into the check first. FAIL.
- [x] Add checks: outside is X -435 to 515, Y -100 to 810, top 884, sides 583; left cover at least 10 from the Y home sensor (X -420); door leaves at 0, 45, 90 and 180 degrees touch nothing with the monitor in place; each panel's lower edge laps the kerb, tub or bench.
- [x] Draw. `v7c_check.py enclosure nest bench travel` PASS.
- [x] Head skirt against rack, vise and tub at every end of travel, on solids. If it hits, shorten the skirt and say so in the spec.
- [x] Screenshot front, back, left, right. Commit.

## Task 3: cables
**Files:** modify `tools/fusion/v7c_bench.py`.

- [x] Hood and its bench hole: from X 474 to 566 to X 410 to 502. Trunking 3 and 5 and the cables follow. Trunking 5 (mains) stays 23 or more from signal, as D-508.
- [x] Two loops, 32 thick, at X 442 and 482, clamps at Z 430. Check with `tools/v6_hanging_loop.py`'s sums over 452 of Y travel: at least 5 clear of belt cover, trunking 4, roller and right door; bend at least 72.
- [x] If they do not fit: stop, tell the owner; do not widen the enclosure without asking.
- [x] `v7c_check.py bench enclosure` PASS. Commit.

## Task 4: access
**Files:** create `tools/v7c_access.py`; modify `v7c_check.py` (`access`).

**Interface:** `SERVICE: list[(job, body names, panels opened, tool box in mm, direction)]`, one row or more for every row of the spec's section 6.

- [x] Write it: for each job, hide only the named panels and sweep the tool box (hex key or grease gun, plus a hand 100 x 60) from outside to the part. PASS when it meets nothing; print what blocks it. Real sizes of the grease gun: ask, or take the one on the list.
- [x] Also: each lift-off panel moves 100 straight out without touching anything.
- [x] Fix what fails in Task 2's parts, or list it for the owner. Commit.

## Task 5: money, checks, papers
**Files:** `docs/v7c/budget.csv`, `tools/v7c_orders.py`, `tools/fusion/v7c_show.py` data, `cad/v7c/dropped.json`, `moved.json`, spec, tasks README, handover.

- [x] Budget rows from the spec's section 7: `M05` +8.17, `M13` -13.03, `M15` +8.54, `M16` +6.14, `C01` +6.00 (estimate), `N01` +9.50 (4.50 list, 5.00 estimate). Total £5,513.71. Read pulley, belt, foam and insert prices again (Antigravity must be open).
- [x] `tools/twin/v7_joints.py`: longer X screw and riser; expected about 62.6 µm.
- [x] `python -X utf8 tools/v7c_check.py` with every check: PASS, including `shown` and `whole`.
- [x] Hand over. Then the cut list, with the new riser, plate and screw.
