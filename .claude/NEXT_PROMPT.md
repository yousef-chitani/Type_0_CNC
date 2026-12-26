# Next session: bolted joints of the final v7

## Context (≤5 lines)
The final v7 is drawn in Fusion, `Type_0_v7C` version 14, and every check passes. Total £5,499.02, £0.98 left.
Design: `docs/superpowers/specs/2026-12-26-v7-final-design.md`; **section 11 says what is drawn** (D-560).
Branch `claude/v7c`, in `D:/Repos/Type_0_CNC/.claude/worktrees/v7c`. Nothing is ordered.

## First, from the owner
- [ ] A yes to D-560: nose 35.5 to 255.5 instead of 46 to 266; front row tools of more than 48 below the nose at most Ø30.
- [ ] LiMo: does the DFU1605 set come with the DSG16H steel housing, has the nut's flange two flats, 40 across, does the SFU1204 nut fit the DSG1204 housing, and has the 1204 screw without supports the same end machining as in the set?

## Do this bundle: before any steel
- [ ] Stiffness of the bolted joints with the bolts drawn: bed, beam to rollers, end plates with rods.
- [ ] LinuxCNC limits: tool holder and coolant ring must not go down onto the parked rack, its cover and mounts, or the front tub wall (28 pairs, `tools/v7c_travel.py` prints them with the place).
- [ ] Drilling sheets and cut list. Steps: `git show 0dd13f6:.claude/NEXT_PROMPT.md`.

## Files to load
- The design, section 11, and section 8 points 4 and 5.
- `tools/twin/v7_final.py` for the stiffness figures so far; `tools/v7c_travel.py` for the limits.
- `tools/fusion/v7c_lib.py` when a helper is needed.

## Already known (don't re-investigate)
- Clamp lower on the spindle: does not fit, the coolant ring hits the rack cover's front edge (Z 268) at the rear tools.
- 15 mm tram plate fits. `TT` in `tools/fusion/v7c_lib.py` is the one switch (12 = fallback); plates, rack, stop, screws and travel follow it.
- The stop pocket leaves 2.25 mm of plastic at the front cylinder mounts' screws: print them solid.
- `python -X utf8 tools/v7c_check.py` runs all checks (Fusion open); one alone: `tools/v7c_check.py change`. Fusion takes one script at a time.
- `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the owner's `*.step` files or `.superpowers/`.

## Done when
- Joint stiffness is calculated and stated against the 56.5 µm; limits are in `linuxcnc/`; the cut list matches the model.
- All v7C checks and `python tools/codemap.py --check` pass.

## Then
Hand over (CLAUDE.md) and write the next NEXT_PROMPT.md.
