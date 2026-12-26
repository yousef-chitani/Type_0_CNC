# Next session: the final v7, best of v7C and v7G

## Context (≤5 lines)
Owner's task (26 Dec 2026): with Gemini, compare v7G with v7C in a weighted design matrix and other tools, and end with one final v7 with the most performance inside £5,500.
Work on branch `claude/v7c`, in `D:/Repos/Type_0_CNC/.claude/worktrees/v7c`. Facts are gathered in `docs/v7-compare.md`; nothing is scored or decided.
Gemini has the first brief: bridge task `20261226212028-30dfb7`. The rule "do not read Gemini's plan" has ended.

## Do this bundle: decide the final v7
- [ ] Start `listen.mjs` in the background (owner's rule when working with Gemini).
- [ ] Write your own weights and scores first, into `docs/v7-compare.md`; only then read Gemini's reply (command there, step 2).
- [ ] One stiffness model for v6.1, v7C, v7G and the mix, same assumptions for all (step 3).
- [ ] Agree weights with Gemini, score, vary the weights at random, pick the best set per subsystem under £5,500 (steps 4 and 5).
- [ ] Price the mix, check that the parts fit each other, write the design in `docs/superpowers/specs/`, and ask the owner to approve it. No CAD before that.

## Files to load
- `docs/v7-compare.md`: all of it.
- `docs/superpowers/specs/2026-12-26-v7c-design.md`: sections 3, 5 and 6. `D:/Repos/Type_0_CNC_v7G/docs/v7G-plan.md`: sections 1 to 3; its `v7G-cad-brief.md` section 3 for sizes.
- `tools/twin/tool_deflection.py`: `chain()`; `D:/Repos/Type_0_CNC_v7G/tools/twin/v7g_deflection.py`: `chain_v7g()`.

## Already known (don't re-investigate)
- `python -X utf8 tools/v7_compare.py` prints every line where the two price lists differ.
- v7G's files are Gemini's: read only. Its Fusion scripts are not committed. One writer at a time.
- Owner approved in the v7G plan: bolted steel bed, tube rollers, fixed 10-tool rack, DFU1605 on all axes, Mesa 7I96S. Owner approved for v7C: D-549 to D-552. D-553 to D-558 not seen yet.
- `tools/v7c_check.py` needs Fusion open and about 4 minutes: run it in the background, only after a change to the model.
- Never move hole faces with `moveFeatures`: it crashed Fusion.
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
