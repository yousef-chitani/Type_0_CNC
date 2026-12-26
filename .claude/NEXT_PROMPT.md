# Next session: draw the final v7

## Context (≤5 lines)
The final v7 is written down and Gemini agrees: `docs/superpowers/specs/2026-12-26-v7-final-design.md` (D-559, a proposal).
Branch `claude/v7c`, in `D:/Repos/Type_0_CNC/.claude/worktrees/v7c`. Nothing is drawn, no price list is changed.
**First check that the owner has approved it and chosen 14 sliding or 10 fixed tools. If not: ask, and stop.**

## Do this bundle: price list and CAD (after approval only)
- [ ] D-559: from proposed to approved, with the owner's words. Requirements: nose 46 to 266 above the plate.
- [ ] `docs/v7c/budget.csv`: the lines of the design's section 6; `python -X utf8 tools/v7c_budget.py` must pass.
- [ ] Fusion, `Type_0_v7C`, in this order: rollers with end plates and rods; tram plate and Z rails, blocks, clamp, head 17 up; coolant ring; rack stroke. One script each, `check` before `build`.
- [ ] Design section 8, points 1 to 3: whole travel, all 14 tools, 15 or 12 mm tram plate.

## Files to load
- The design: all of it (about 150 lines).
- `tools/fusion/v7c_rollers.py`, `v7c_plates.py` lines 1 to 75, `v7c_rack.py` CHECK part (from line 105). `tools/fusion/v7c_lib.py` when a helper is needed.
- Not `docs/v7-compare.md`, the stiffness scripts or v7G's files: used up.

## Already known (don't re-investigate)
- Block places are measured against the clamp's screw rows (495.3 and 559.3): 518.5 and 598.5. 508 to 517 puts M4 on M6; rails lower than Z 272 hit the rack cover (Z 268).
- X rods at Z 472 and 508 (the enclosure rail is at X -325 from Z 520). Y rod on the home sensor's side at about Z 275.
- Blocks, tram plate and clamp rise 6.5 over the roller; the spindle 17, because the clamp slides 10.5 on it. Motor, mount and screw stay.
- v7G's flip lid cannot open. Fixed tools stand open.
- A price check of small lines was still running at the handover: `node C:/Users/FQN/claude-antigravity/ask.mjs --wait 20261226215229-40d20c`. If the level (X02) or the collets (S13) come £5.58 cheaper, new, the three steel BF12 risers fit in the budget. Used memory is against the owner's rule (new items only).
- `python -X utf8 tools/fusion/v7c_boxes.py OUT.json` reads every body's box in seconds, without changing the model.
- `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the owner's `*.step` files or `.superpowers/`.

## Done when
- The changed parts are drawn, all v7C checks pass again, the total is under £5,500, the model is saved.
- `python tools/codemap.py --check` passes.

## After that: still open from v7C
- LiMo: does the DFU1605 set come with the DSG16H steel housing, has the nut's flange two flats, 40 across, and does the SFU1204 nut fit the DSG1204 housing?
- Stiffness of the bolted joints with bolts drawn; LinuxCNC limits; drilling sheets and cut list: `git show 0dd13f6:.claude/NEXT_PROMPT.md`.
- **No steel is ordered before these checks pass.**

## Then
Hand over (CLAUDE.md) and write the next NEXT_PROMPT.md.
