# Next session: v7, what order 1 needs (the enclosure is drawn)

## Context (≤5 lines)
The final v7 is drawn in Fusion, `Type_0_v7C`, with the folded X motor and the new enclosure, one painted box (D-563 to D-568). £5,584.59, cap £5,590.
Design: `docs/superpowers/specs/2026-12-26-v7-final-design.md` (section 13, then 12, 11); enclosure: `2026-12-28-v7-enclosure-design.md`, **section 11, then 10**. Orders: `docs/v7c/orders.md`.
Branch `claude/v7c`, in `D:/Repos/Type_0_CNC/.claude/worktrees/v7c`. Nothing is ordered. Order 1 is 18 to 24 Jan 2027 and has the steel in it.
Context: a session starts at about 79k tokens and stops at 300k (owner, 28 Dec 2026).

## Do this bundle: before 18 Jan
- [ ] One cut list for `G16` and `C01` (with the X riser 147 and motor plate 165), and the timber and sheets of `tools/v7c_nest.py`, lengths read from the model: section 5 of `2026-12-26-v7c-design.md` is older than the final v7. Then read the prices and the cuts again.
- [ ] Drilling sheets. Steps: `git show 0dd13f6:.claude/NEXT_PROMPT.md`.
- [ ] LinuxCNC limits: X, Y, Z travel of v7; nose 35 to 255, behind Y 290 not under 38; tool holder and coolant ring not down onto the parked rack, its cover and mounts, or the front tub wall (32 pairs, printed by `tools/v7c_travel.py`). Then run the simulation again (D-519).
- [ ] C14 inlet with a closed box (`E50`): choose one, get its drawing, then draw it in the reserved room; a cover for the isolator terminals.
- [ ] Print files of the rack cylinder mounts, the X belt cover, the two Y belt cover lids (open at the bottom, D-565), the fan panel (measure `E18` first) and the air grille (D-568): not exported yet. The roller end caps are in `cad/v7c/print/`.
- [ ] Rebuild `docs/must-verify.md` and `docs/commissioning-timeline.md` for v7 (no casting).

## From the owner
- [ ] LiMo, before order 4: the questions are in `docs/v7c/orders.md`, order 4.
- [ ] Look at the box in Fusion (D-567). Still true: no head skirt; a Y motor needs a front post off.

## Already known (don't re-investigate)
- Joints: 62.4 µm with the folded motor, nothing slips (`tools/twin/v7_joints.py`). Bench sides of 12 ply replace the two braces: a screw every 150 (D-567). 13 A plug stays, spindle about 850 W. End cap rods: about 1 Nm.
- Roller ends: printed caps, the owner's choice. Do not propose the steel plates again.
- `docs/bom.csv` stays v6.1; v7 is `docs/v7c/budget.csv` on top of it.
- `python -X utf8 tools/v7c_check.py` runs every check (Fusion open); one alone: `tools/v7c_check.py travel`. New: `loops`, `access`. Fusion takes one script at a time.
- `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the owner's `*.step` files or `.superpowers/`.

## Done when
- The cut list matches the model; limits are in `linuxcnc/` and the simulation passes.
- All v7C checks and `python tools/codemap.py --check` pass.

## Then
Hand over (CLAUDE.md) and write the next NEXT_PROMPT.md.
