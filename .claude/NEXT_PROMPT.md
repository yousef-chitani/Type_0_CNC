# Next session: the final v7, from scores to one design

## Context (≤5 lines)
Owner's task (26 Dec 2026): with Gemini, compare v7G with v7C and end with one final v7 with the most performance inside £5,500.
Branch `claude/v7c`, in `D:/Repos/Type_0_CNC/.claude/worktrees/v7c`. Both sides have scored on their own; one stiffness model is done. Nothing is decided.
Likely answer: v7C with end plates on the rollers, Z blocks 100 apart and a brace behind the Z plate. Bed, rack and pan are open.

## Do this bundle: decide and write the final v7
- [ ] Start `listen.mjs` in the background (owner's rule when working with Gemini).
- [ ] Do the five steps left under "How to finish" in `docs/v7-compare.md`. Send Gemini round 2 first; price and check the fit while it works.
- [ ] Ask the owner: 14 sliding tools or 10 fixed; and to approve the design. No CAD before that.

## Files to load
- `docs/v7-compare.md`: all of it. It holds Gemini's reply in short: do not load the full text again.
- `docs/superpowers/specs/2026-12-26-v7c-design.md`: sections 3, 5 and 6 only.
- For the fit: `tools/fusion/v7c_rollers.py` lines 1 to 40 and `v7c_rack.py` lines 1 to 25. Not `tool_deflection.py`, `v6_z_stiffness.py` or v7G's plan: they are long and already used.

## Already known (don't re-investigate)
- The stiffness table, and that the bed and a 1605 Z screw hardly change it. A new case is one line in `V` (and in `SOLID`) of `tools/twin/v7_stiffness.py`.
- v7C is £1.58 over £5,500 today, so every addition needs a saving. Money that can be freed: rack -82 (guess), bellows -16 (guess). The 7I96S (-110, estimate) costs a new safety setup.
- `python -X utf8 tools/v7_compare.py` prints every line where the two price lists differ.
- v7G's files are Gemini's: read only. Its Fusion scripts are not committed. One writer at a time.
- Owner approved in the v7G plan: bolted steel bed, tube rollers, fixed 10-tool rack, DFU1605 on all axes, Mesa 7I96S. Owner approved for v7C: D-549 to D-552. D-553 to D-558 not seen yet.
- `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the owner's `*.step` files or `.superpowers/`.

## Done when
- One final v7 is written down with its matrix, stiffness figures, price under £5,500 and Gemini's agreement or its open objections, and the owner has been asked to approve it.
- `python tools/codemap.py --check` passes.

## After that: still open from v7C
- LiMo: does the DFU1605 set come with the DSG16H steel housing, and has the nut's flange two flats, 40 across?
- Stiffness of the bolted joints with bolts drawn; LinuxCNC limits (CAD plan, task 9); drilling sheets and cut list. Details: `git show 0dd13f6:.claude/NEXT_PROMPT.md`.
- **No steel is ordered for v7C before the final v7 is agreed.**

## Then
Hand over (CLAUDE.md) and write the next NEXT_PROMPT.md.
