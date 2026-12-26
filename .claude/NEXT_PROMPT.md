# Next session: v7C CAD, part 1 (the bed)

## Context (≤5 lines)
You are v7C: Claude's v7 of the mill, on branch `claude/v7c`, in the worktree `D:/Repos/Type_0_CNC/.claude/worktrees/v7c`. Work there, not in the main folder.
Owner's brief: match the v6.1 specs, £5,500 is a hard limit, aim for £5,000. The design is at £5,499.04 (D-549). CAD has not started.
Idea: `Type_0_v6.1` keeps everything that moves; the casting, base plate, machined rollers and JLCCNC plates become bolted stock steel.
Gemini makes its own v7: do not read or copy its plan, and stay out of its files.

## Do this bundle: tasks 1 to 3 of `docs/superpowers/plans/2026-12-26-v7c-cad.md`
- [ ] 1. Save a copy of `Type_0_v6.1` as `Type_0_v7C`; export every body's box as the "before" list.
- [ ] 2. Hide what v7C drops (do not delete it).
- [ ] 3. Model the bed: 4 cross tubes, 4 risers, floor sheet, end caps, bolts. Then one simple sketch for the owner.

## Files to load
- `docs/superpowers/plans/2026-12-26-v7c-cad.md` (all); `docs/superpowers/specs/2026-12-26-v7c-design.md` sections 1, 3 and 7.
- `tools/v7c_bed.py` (positions used in the calculation); `docs/v7c/budget.csv` by row, not whole.
- `cad/v6/v61_boxes_2026-12-25.json`: rows are group, body, number, X, Y, Z ranges.

## Already known (don't re-investigate)
- Y tubes: Z 80 to 200, Y 0 to 710, X 325 to 405 each side. Fixture plate X ±225, Y 45 to 325, Z 140 to 165. Drain Ø50 at (0, 660). Rack rails Y 326 to 676, Z 140 to 155, X ±210. Rack cylinder mounts reach down to Z 111 at X ±189 to 238, Y 326 to 344 and 607 to 672: they hang beside or into the risers and must be redrawn.
- The two Y motors sit inside the front of the Y tubes (Y -20 to 126, Z 113 to 186): keep these tubes 120 tall.
- `Type_0_v6.1` still has holes that do not fit their screws (D-520). They come along in the copy: task 8, not now.
- **Never move hole faces with `moveFeatures`: it crashed Fusion.** Save after every stage. Big sweeps in Fusion block it: export boxes and calculate outside.
- Fusion was not connected in the planning session. If the MathWorks service holds port 27182, find Fusion's own port with `Get-NetTCPConnection -State Listen` for the Fusion360 process and POST to `http://127.0.0.1:<port>/mcp`.
- Screws: C5. C7 only if the total passes £5,500 (owner, D-550); the CAD is the same for both.
- Do not search prices again: section 5 of the design. Refused ideas: section 4.
- `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the owner's `*.step` files or `.superpowers/`.
- The task 40 prompt for v6.1 is on `claude/hopeful-sagan-28twty`: leave it there.

## Needs the owner
- LiMo's drawing of the DFU1605 nut housing (blocks task 4, not this bundle). No stand-in.
- Jianken: seal air flow in L/min (decides the compressor, £99).

## Done when
- Fixture plate and rack rails are at the same heights as v6.1, nothing overlaps, every nut can be reached from a tube end.
- `Type_0_v7C` is saved; `Type_0_v6.1` is unchanged; `python -X utf8 tools/v7c_budget.py` prints PASS; `python tools/codemap.py --check` passes.

## Then
Hand over (CLAUDE.md), tick the plan, write the next NEXT_PROMPT.md for tasks 4 to 6.
