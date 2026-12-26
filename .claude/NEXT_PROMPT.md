# Next session: v7C, before steel is ordered

## Context (≤5 lines)
You are v7C: Claude's v7 of the mill, on branch `claude/v7c`, in the worktree `D:/Repos/Type_0_CNC/.claude/worktrees/v7c`. Work there, not in the main folder.
The CAD plan is finished: `Type_0_v7C` version 11 in Fusion has the whole machine, every check passes, total £5,501.58 (limit £5,500; up to £5,504 accepted, D-552).
Gemini makes its own v7 (`Type_0_v7G`): do not read or copy its plan, and stay out of its files and document.

## Needs the owner first
- A yes or changes to D-553 to D-558 (`docs/decisions.md`), from the two sketches in `docs/v7c/`.
- LiMo's answers: does the DFU1605 set come with the DSG16H steel housing, and has the nut's flange two flats, 40 across?

## Do this bundle: close design section 7
- [ ] Put LiMo's answers in. If the housing or nut differs, the rollers change: `tools/fusion/v7c_rollers.py` (check first, then draw).
- [ ] Stiffness of the bolted joints with the bolts drawn: bed (line 7), and beam to Y rollers (one front brace and five bolts a side; never calculated).
- [ ] v7C limits for LinuxCNC: the forbidden zones in plan task 9. Travel ends: X block 453.2 to the right bearing riser, Y rear 1.1 spare.
- [ ] If the owner agrees: drilling sheets and a cut list for the 25 steel pieces, from the model. Four are ordered long and filed (design section 5).

## Files to load
- Plan `docs/superpowers/plans/2026-12-26-v7c-cad.md`: tasks 4 and 9. Design `docs/superpowers/specs/2026-12-26-v7c-design.md`: sections 3.2, 5 and 7.
- `tools/v7c_bed.py`: the bed calculation. `tools/fusion/v7c_lib.py`: how a script draws in Fusion.

## Already known (don't re-investigate)
- `python -X utf8 tools/v7c_check.py` runs every check (about 4 minutes, Fusion open; run it in the background). One name after it runs one check.
- Each drawing script takes `check` or `build`; `build` redraws its own component from zero. v6.1's bodies are only moved (`v7c_move.py`) or hidden (`v7c_hide.py`), never deleted.
- The three far-end bearing risers are in no price list: printed first; £8.04 more in steel goes over £5,504, so ask.
- Two weight-based steel prices (flat 130 x 12 and 80 x 6) and £54 of the screws are worked out, not read on a page. No new price search without the owner.
- **Never move hole faces with `moveFeatures`: it crashed Fusion.**
- `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the owner's `*.step` files or `.superpowers/`.

## Done when
- Section 7 lines 1 and 7 are answered with a source or a calculation; `tools/v7c_check.py` prints ALL PASS; `Type_0_v6.1` still version 24; `python tools/codemap.py --check` passes.

## Then
Hand over (CLAUDE.md) and write the next NEXT_PROMPT.md. Buy nothing: steel is ordered by the owner.
