# Next session

## Context (≤5 lines)
**77th session (10 Dec 2026)** approved and modelled task 35, the V6 Mod X-Roller (D-429, D-430). There are 5 face-only 6061 plates and 34 SHCS in the unsaved Fusion design `Type_0_v6_Mod_X_Roller`, built from `cad/v6/mod_x_roller.py` by `tools/fusion/v6_mod_x_roller_build.py`. All checks pass (`tools/fusion/v6_mod_x_roller_check.py`). **Owner review of the model is pending.** P3/P4 (Wave 1 orders, print packs) come after this.

## Do this bundle: task 35 finish (Mod X-Roller)
- [ ] **0. Owner review:** ask for the owner's verdict on the model first, and the lid question if the stiffness figures worry them. Change only `cad/v6/mod_x_roller.py`, then re-run `--check`, the build and the check.
- [ ] **1. STEP exports:** export the 5 plates face-only (edge holes removed) for JLCCNC, as `tools/fusion/v6_mod_x_roller_export.py`. Copy the method of `v6_mod_y_roller_export.py`, and fix the cm STEP with `tools/step_to_mm.py`. Put them in `cad/v6/jlc-step/special-deal/`.
- [ ] **2. BOM** (`docs/bom.csv`, CRLF): `M12` loses `M12_XRoller_Shim` (and `M12_2Z_Tram_Plate` only if it is the dropped tram bar; check first, because `2Z Tram Plate` is a kept part). Add a new line for the 5 X plates, and the fasteners in `X21`. Prices only from a live page or the owner.
- [ ] **3. Edge jigs:** one PETG jig per plate type (Floor: 2× M5 per end face + 2× M4 on the back face; Front/Back walls: 2× M4 per end face). Use the D-428 method, a new `cad/v6/mod_x_roller_jigs.py`, with the hole data from `cad/v6/mod_x_roller.py` (`edge=True`).
- [ ] **4. Port into `Type_0_v6`** after the owner's OK. Hide the replaced occurrences and never delete them (the lists are in the plan).

## Files to load
- `.claude/CODEMAP.md`
- `docs/superpowers/plans/2026-12-10-mod-x-roller.md` (decision tables, visibility lists)
- `cad/v6/mod_x_roller.py` (the data)
- `docs/HANDOVER.md` 77th entry (top)
- For jigs: `cad/v6/mod_y_roller_jigs.py` (pattern); for the export: `tools/fusion/v6_mod_y_roller_export.py`

## Already known (don't re-investigate)
- If `Type_0_v6_Mod_X_Roller` is gone (Fusion restarted, not saved): run `tools/fusion/v6_mod_x_roller_import.py` with `Type_0_v6` active, then run the build script with the new doc active. In each case exec the file, then call `run('')`.
- The DFU1605 grease nipple touches the +X plate by 0.20 mm³, as it touched the old nut plate (model geometry; allowed by name in the check).
- The Z plate screws must go in before the spindle clamp, `2Z Tram Plate` and coolant ring (DFA note, as in PrintNC).
- Fusion: never save documents; never touch `Type_0_v6_Mod_Y_Roller`. `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the 2 untracked owner `*.step` files. `tools/codemap.py` reads `git ls-files`: `git add` new files first.
- P3/P4 bundle text is in the git history of this file (commit c744b1e).

## Done when
- The owner has reviewed the model; the STEPs, BOM lines, jigs and port are done as far as the owner allows; `python tools/codemap.py --check` passes.

## Then
Hand over (`CLAUDE.md`), commit and push, and write the next `.claude/NEXT_PROMPT.md` (then P3).
