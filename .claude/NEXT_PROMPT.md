# Next session

## Context (≤5 lines)
**75th session (10 Dec 2026) finished P2 with step 1e:** 3 PETG edge drill jigs in `cad/v6/print/ModYRoller_*_EdgeJig.step/.stl` (from `cad/v6/mod_y_roller_jigs.py`, fit-checked on the real plate STEPs; use in `docs/printed-parts.md`). Earlier P2 (73rd/74th): DFU1605 nuts, Mod Y-Roller plate STEPs (`cad/v6/jlc-step/special-deal/`), BOM `M17` (to quote), `G16` −£8.34, `X21` +98 SHCS, `X18` −4 bolts. Phase 1 £5,033.01 (94/95 priced), Wave 1 £3,159.41 (0 unpriced). Details: `docs/HANDOVER.md` (76th and 75th entries). **76th session:** new unsaved Fusion design `Type_0_v6_Mod_X_Roller` (task 35) holds the real geometry for a plate-built X roller; ask the owner whether that or P3 comes first.

## Do this bundle: P3 (Wave 1 order lock-in) + P4 (print & mould packs)
- [ ] **1. P3: Wave 1 (4 Jan 2027) pricing & order lock-in.** Confirm live prices/links for `E32`, `E33`, `E34`, `T18` (curl, never the browser). Apply the owner's quotes: Dyfed Steels / Express Metals Swansea `G16` + `E12` (the `G16` re-quote must leave out the `80×80×3` SHS and brace), Westfield V6 fastener cart `X18`/`X20`/`X21` (`X21` now includes the 98 Mod Y-Roller SHCS), refreshed LiMo & StepperOnline baskets, and the owner's JLCCNC quote for `M17`. Resolve the RS £46.87 free-delivery / `E12` bundling / StepperOnline DE VAT flags. **Ask the owner** how to split the January JLCCNC promo (10 pcs) between 15 candidates (5 `M12` parts + 10 `M17` plates), and whether `M11`/`M12`/`M17` move from Wave 4 to 4 Jan (D-427: all orders from 4 Jan unless a deal is too good to miss). Sync `docs/phase1-schedule.md` and regenerate the 5 BOM outputs. If the owner's quotes are not in yet, ask for them first.
- [ ] **2. P4: Print & mould packs** (if time): STL/3MF from `Type_0_v6` (`3D Printed 120mm Exhaust Louvre (PETG)`, `Y1/Y2 Belt Cover Base & Lid (PETG)` for P1S, `V6 KSS 80mm Coolant Ring (D-400)` for **resin**); EG base mould drawing pack (`F10`, D-397). Put P1S files beside the jigs in `cad/v6/print/` and list them in `docs/printed-parts.md`.

## Files to load (exact paths + line ranges)
- `.claude/CODEMAP.md`
- `docs/HANDOVER.md` 76th and 75th entries (top)
- `docs/bom.csv` rows `E12`, `E32`–`E34`, `T18`, `G16`, `X18`, `X20`, `X21`, `M11`, `M12`, `M17` (P3)
- `docs/phase1-schedule.md:30-37` (wave rows)
- `docs/owner-todo.txt` (what the owner was asked for)

## Already known (don't re-investigate)
- Edge jigs are done and checked; re-run `python cad/v6/mod_y_roller_jigs.py --check` only if a plate STEP changes.
- Export: Fusion writes STEP from an unsaved scratch document in **cm** whatever the units are set to; run `python tools/step_to_mm.py <files>` afterwards. Scratch docs: keep the handle, close it with `close(False)`, re-activate the source doc in `finally`. Never touch `Type_0_v6_Mod_Y_Roller` or `Type_0_v6_Mod_X_Roller` unless the task is that design (both unsaved, the owner's).
- `tools/codemap.py` reads `git ls-files`: `git add` new files before running it. Folder notes and where-index lines live in `tools/codemap.py` (`NOTES`, the where list), not by hand in CODEMAP.
- K I Metals has no recorded line price for the dropped `80×80×3` SHS; its page is not fetchable by curl.
- `cq.Matrix(...)` refuses some proper rotations ("non-orthogonal GTrsf"); use `gp_Trsf.SetValues` (see `move()` in `cad/v6/mod_y_roller_jigs.py`).
- Fusion: never save documents. No stand-ins for real parts. `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the 2 untracked owner `*.step` files.

## Done when
- Wave 1 has 0 unpriced lines with the owner's quotes applied; schedule synced; 5 BOM outputs regenerated; `python tools/codemap.py --check` passes.

## Then
Hand over (`CLAUDE.md`), commit and push, and write the next `.claude/NEXT_PROMPT.md`.
