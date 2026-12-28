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

- [ ] Write the new sizes into the check first. FAIL.
- [ ] Add checks: outside is X -435 to 515, Y -100 to 810, top 884, sides 583; left cover at least 10 from the Y home sensor (X -420); door leaves at 0, 45, 90 and 180 degrees touch nothing with the monitor in place; each panel's lower edge laps the kerb, tub or bench.
- [ ] Draw. `v7c_check.py enclosure nest bench travel` PASS.
- [ ] Head skirt against rack, vise and tub at every end of travel, on solids. If it hits, shorten the skirt and say so in the spec.
- [ ] Screenshot front, back, left, right. Commit.

## Task 3: cables
**Files:** modify `tools/fusion/v7c_bench.py`.

- [ ] Hood and its bench hole: from X 474 to 566 to X 410 to 502. Trunking 3 and 5 and the cables follow. Trunking 5 (mains) stays 23 or more from signal, as D-508.
- [ ] Two loops, 32 thick, at X 442 and 482, clamps at Z 430. Check with `tools/v6_hanging_loop.py`'s sums over 452 of Y travel: at least 5 clear of belt cover, trunking 4, roller and right door; bend at least 72.
- [ ] If they do not fit: stop, tell the owner; do not widen the enclosure without asking.
- [ ] `v7c_check.py bench enclosure` PASS. Commit.

## Task 4: access
**Files:** create `tools/v7c_access.py`; modify `v7c_check.py` (`access`).

**Interface:** `SERVICE: list[(job, body names, panels opened, tool box in mm, direction)]`, one row or more for every row of the spec's section 6.

- [ ] Write it: for each job, hide only the named panels and sweep the tool box (hex key or grease gun, plus a hand 100 x 60) from outside to the part. PASS when it meets nothing; print what blocks it. Real sizes of the grease gun: ask, or take the one on the list.
- [ ] Also: each lift-off panel moves 100 straight out without touching anything.
- [ ] Fix what fails in Task 2's parts, or list it for the owner. Commit.

## Task 5: money, checks, papers
**Files:** `docs/v7c/budget.csv`, `tools/v7c_orders.py`, `tools/fusion/v7c_show.py` data, `cad/v7c/dropped.json`, `moved.json`, spec, tasks README, handover.

- [ ] Budget rows from the spec's section 7: `M05` +8.17, `M13` -13.03, `M15` +8.54, `M16` +6.14, `C01` +6.00 (estimate), `N01` +9.50 (4.50 list, 5.00 estimate). Total £5,513.71. Read pulley, belt, foam and insert prices again (Antigravity must be open).
- [ ] `tools/twin/v7_joints.py`: longer X screw and riser; expected about 62.6 µm.
- [ ] `python -X utf8 tools/v7c_check.py` with every check: PASS, including `shown` and `whole`.
- [ ] Hand over. Then the cut list, with the new riser, plate and screw.
