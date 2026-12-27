# Next session: bolted joints of the final v7

## Context (≤5 lines)
The final v7 is drawn in Fusion, `Type_0_v7C` version 15, and every check passes. Total £5,488.39, £11.61 left.
Design: `docs/superpowers/specs/2026-12-26-v7-final-design.md`; **sections 11 and 12 say what is drawn, 12 is newer** (D-560, D-561).
Branch `claude/v7c`, in `D:/Repos/Type_0_CNC/.claude/worktrees/v7c`. Nothing is ordered.

## First, from the owner
- [ ] A yes to D-560: nose 35.5 to 255.5 above the plate instead of 46 to 266.
- [ ] A yes to D-561: fixture plate 450 x 277 instead of 280, work area 5 further forward (Y 55 to 305).
- [ ] LiMo: does the DFU1605 set come with the DSG16H steel housing, has the nut's flange two flats, 40 across, does the SFU1204 nut fit the DSG1204 housing, and has the 1204 screw without supports the same end machining as in the set?

## Do this bundle: before any steel
- [ ] Stiffness of the bolted joints with the bolts drawn: bed, beam to rollers, printed end caps with rods.
- [ ] LinuxCNC limits: tool holder and coolant ring must not go down onto the parked rack, its cover and mounts, or the front tub wall (28 pairs, `tools/v7c_travel.py` prints them with the place). Work area Y 55 to 305. In its two rear corners the last 1.7 of Z is over the rack cover's four front M3 screws.
- [ ] Print files of the rack cylinder mounts: not exported yet. The roller end caps are in `cad/v7c/print/`.
- [ ] Drilling sheets and cut list. Steps: `git show 0dd13f6:.claude/NEXT_PROMPT.md`.

## Files to load
- The design, sections 11 and 12, and section 8 points 4 and 5.
- `tools/twin/v7_final.py` for the stiffness figures so far; `tools/v7c_travel.py` for the limits.
- `tools/fusion/v7c_lib.py` when a helper is needed.

## Already known (don't re-investigate)
- Roller ends: the owner chose PrintNC's printed caps over steel plates. Do not propose the plates again.
- Clamp lower on the spindle: does not fit, the coolant ring hits the rack cover's front edge (Z 268) at the rear tools.
- 15 mm tram plate fits. `TT` in `tools/fusion/v7c_lib.py` is the one switch (12 = fallback); plates, rack, stop, screws and travel follow it.
- Front cylinder mounts: 3.75 of plastic beside the screws, 3 round the heads. Their lip may not reach in front of Y 321.4: the Ø30 tool holder passes there.
- `python -X utf8 tools/v7c_check.py` runs all 15 checks (Fusion open); one alone: `tools/v7c_check.py shown`. Fusion takes one script at a time.
- `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the owner's `*.step` files or `.superpowers/`.

## Done when
- Joint stiffness is calculated and stated against the 61.5 µm; limits are in `linuxcnc/`; the cut list matches the model.
- All v7C checks and `python tools/codemap.py --check` pass.

## Then
Hand over (CLAUDE.md) and write the next NEXT_PROMPT.md.
