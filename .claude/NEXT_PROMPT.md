# Next session: v7C CAD, part 2 (plates and tool rack)

## Context (≤5 lines)
You are v7C: Claude's v7 of the mill, on branch `claude/v7c`, in the worktree `D:/Repos/Type_0_CNC/.claude/worktrees/v7c`. Work there, not in the main folder.
Owner's brief: match the v6.1 specs, £5,500 is a hard limit, aim for £5,000. CAD tasks 1 to 3 are done: `Type_0_v7C` (version 4) has the bolted steel bed (D-551).
Gemini makes its own v7 (`Type_0_v7G`): do not read or copy its plan, and stay out of its files and document.

## Do this bundle: tasks 5 and 6 of `docs/superpowers/plans/2026-12-26-v7c-cad.md`, and task 4 if the drawing has come
- [ ] 5. Flat-bar plates: Z plate, tram plate, three bearing risers, two belt plates. Same hole positions as v6.1.
- [ ] 6. Tool rack from angle 100 x 50 x 6; forks and covers printed.
- [ ] 4. Rollers, only with LiMo's drawing of the DFU1605 nut housing. No stand-in.

## Files to load
- The plan (tasks 4 to 6); design `docs/superpowers/specs/2026-12-26-v7c-design.md` sections 3.2 to 3.4.
- `tools/fusion/v7c_bed_cad.py` and `v7c_bed_build.py`: copy this way of working (check first, draw with temporary bodies, own component).
- `cad/v7c/before_boxes.json` by row: [path, body, visible, x0, x1, y0, y1, z0, z1, mm3]. Rows 157 Z plate, 96 tram plate, 424 and 425 Y risers, 309 X riser, 272 and 273 belt plates, 201 to 256 tool rack.

## Already known (don't re-investigate)
- `Type_0_v7C` is a direct model (no timeline), every component at the origin: body coordinates are machine coordinates. A script can address it by name while another document is open.
- To drop a body: `hide({reason: [rows]})` in `tools/fusion/v7c_hide.py`. It is hidden and marked, never deleted. Redraw it in a component of v7C's own.
- Rack risers: X ±180 to 240, Y 326 to 686, top at Z 140, 4 mm wall. Cylinder mounts are cut flat at Z 140; tapped M5 at X ±195 and ±231.5, Y 335 and 655. The outer one is at the rounded corner: move it to ±228.
- The rack rails are drawn with five holes 5 mm off; the risers have the six right ones (D-520): task 8, not now.
- **Never move hole faces with `moveFeatures`: it crashed Fusion.** Save after every stage.
- Do not search prices again: section 5 of the design. Refused ideas: section 4. C7 screws only if the total passes £5,500 (D-550).
- `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the owner's `*.step` files or `.superpowers/`.

## Needs the owner
- LiMo's drawing of the DFU1605 nut housing (blocks task 4).
- The tub walls add about £5: about £5,504, £4 over the limit. Was asked on 26 Dec; see the handover for the answer.
- Jianken: seal air flow in L/min (decides the compressor, £99).

## Done when
- Plates and rack have the v6.1 hole positions, no wall under 3 mm round a hole, 14 tools at the same places, stroke 168.
- `python -X utf8 tools/fusion/v7c_bed_cad.py check` still prints PASS; `Type_0_v6.1` still version 24; `python tools/codemap.py --check` passes.

## Then
Hand over (CLAUDE.md), tick the plan, write the next NEXT_PROMPT.md for tasks 7 to 11 (and 4 if still open).
