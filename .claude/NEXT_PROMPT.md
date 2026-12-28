# Next session: draw the new enclosure (the folded X motor is done)

## Context (≤5 lines)
The final v7 is drawn in Fusion, `Type_0_v7C`, with the X motor folded; approved by the owner with clean numbers (D-562). Total £5,488.39, £11.61 left.
Design: `docs/superpowers/specs/2026-12-26-v7-final-design.md`; **section 13 is newest, then 12, 11.** Orders: `docs/v7c/orders.md`.
Branch `claude/v7c`, in `D:/Repos/Type_0_CNC/.claude/worktrees/v7c`. Nothing is ordered. Order 1 is 18 to 24 Jan 2027 and has the steel in it.

## First: draw the enclosure (approved, D-563), tasks 2 to 5
- [x] Task 1, the folded X motor: drawn, checked, saved (`tools/fusion/v7c_xfold.py`, D-564).
- [ ] **Tasks 2 and 3 together**, then 4 and 5, of `docs/superpowers/plans/2026-12-28-v7-enclosure.md`. The owner has approved design and drawing: do not ask again. **Positions: the plan's section "Task 2, corrected positions".** They are tried on boxes only; prove them on solids.
- **Two sessions ran out before drawing.** A session starts at about 79k tokens and stops at 130k: about 50k for everything. Load no superpowers skill for this (rules in short: check first, see it fail, draw, pass, commit; rulings go in the ledger). Skip CODEMAP, the spec, the ledger and `draft.py`.
- **Step A, the enclosure on its own.** Read only: the plan from "Task 2, corrected positions" to "Task 3" (about 3k), and `tools/fusion/v7c_enclosure.py` (about 6k). Not `v7c_lib.py`, `v7c_move.py`, `v7c_hide.py`, `v7c_travel.py`: what matters of them is in the plan. Change the script, build it, run `v7c_check.py nest enclosure`. The only overlaps left may be with cables, hood and trunking. Save Fusion, commit.
- **Step B, the cables (Task 3).** Read `v7c_bench.py` (about 7k). Then `v7c_check.py enclosure nest bench travel` must pass: tasks 2 and 3 are done only then. If step A took the session past 110k, hand over between A and B.
- Ledger with rulings: `.superpowers/sdd/2026-12-28-v7-enclosure/progress.md` (this worktree only). Same folder: `draft.py` (the positions as a dict, box test, nest; run `python -X utf8 <folder>/draft.py <folder>`), `now.json` (all bodies of 28 Dec), `q.py` (bodies in a region).
- Post rear right (turned, D-564) and middle rail right (828) are already in `BOXES` and drawn. Lower cheek 4 (Y 711 to 786) now has only 17 of post behind it, like the front cheeks.
- `check enclosure` fails now with 6 overlaps of that post with the old bay and locker: task 2 removes those.
- Belt cover: X 459 to 493, Y 583 to 754, Z 432 to 518 with the gantry at the back. Task 3's cable loops must clear it by 5.
- The enclosure groups in Fusion must be on for `travel` (bellows) and `shown`.
- Cap is £5,514. Open Antigravity for the prices in Task 5.

## Do this bundle: before 18 Jan
- [ ] One cut list for `G16` and `C01`, lengths read from the model: section 5 of `2026-12-26-v7c-design.md` is older than the final v7. Then read the prices and the cuts again.
- [ ] Drilling sheets. Steps: `git show 0dd13f6:.claude/NEXT_PROMPT.md`.
- [ ] LinuxCNC limits: X, Y, Z travel of v7; nose 35 to 255, behind Y 290 not under 38; tool holder and coolant ring not down onto the parked rack, its cover and mounts, or the front tub wall (32 pairs, printed by `tools/v7c_travel.py`). Then run the simulation again (D-519).
- [ ] Print files of the rack cylinder mounts: not exported yet. The roller end caps are in `cad/v7c/print/`.
- [ ] Rebuild `docs/must-verify.md` and `docs/commissioning-timeline.md` for v7 (no casting).

## From the owner
- [ ] LiMo, before order 4: the questions are in `docs/v7c/orders.md`, order 4.
- [ ] 13 A plug or a 16 A circuit, before order 2.

## Already known (don't re-investigate)
- Joints: 62.1 µm, nothing slips (`tools/twin/v7_joints.py`). Keep the braces. End cap rods: about 1 Nm.
- Roller ends: printed caps, the owner's choice. Do not propose the steel plates again.
- `docs/bom.csv` stays v6.1; v7 is `docs/v7c/budget.csv` on top of it.
- `python -X utf8 tools/v7c_check.py` runs every check (Fusion open); one alone: `tools/v7c_check.py travel`. Fusion takes one script at a time.
- `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the owner's `*.step` files or `.superpowers/`.

## Done when
- The cut list matches the model; limits are in `linuxcnc/` and the simulation passes.
- All v7C checks and `python tools/codemap.py --check` pass.

## Then
Hand over (CLAUDE.md) and write the next NEXT_PROMPT.md.
