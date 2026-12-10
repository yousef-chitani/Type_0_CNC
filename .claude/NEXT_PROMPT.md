# Next session

## Context (≤5 lines)
**74th session (10 Dec 2026) did P2 steps 1d and 1f; owner settled the jigs (D-428).** 7 Mod Y-Roller plate STEPs (10 pcs; Bottom, Front and Back face-only) are in `cad/v6/jlc-step/special-deal/` (`ModYRoller_*.step`, table in its `README.md`). BOM: new `M17` (to quote, Wave 4), `G16` −£8.34, `X21` +98 SHCS, `X18` −4 belt-cover bolts, `M05` DFU1605; Phase 1 £5,033.01, Wave 1 £3,159.41 with 0 unpriced. `Type_0_v6` is saved and unchanged. Details: `docs/HANDOVER.md` (74th entry).

## Do this bundle: P2 1e (edge jig) + P3 (Wave 1 order lock-in)
- [ ] **1. P2 1e: 3 PETG edge drill jigs** (P1S, D-426, **D-428 settled**: one jig per plate type; plain printed guide holes, no bushes; used on a **pillar drill**, so the jig mainly locates the plate on edge; drill guide only, no tap guide). Jigs: `Bottom` (`Ø4.2`, 12.5 deep, 4 holes per edge), `Front` and `Back` (`Ø3.3`, 11 deep, 4 holes per edge). Model from the hole table (`cad/v6/jlc-step/README.md`, last section: plate-local positions; each plate symmetric across its 64 mm width, so one jig serves both edges and Y1/Y2). Use the real plate STEPs in `cad/v6/jlc-step/special-deal/ModYRoller_*_FaceOnly_6061.step` for the fit (no stand-ins). Add them to `docs/printed-parts.md` and export STEP/STL.
- [ ] **2. P3: Wave 1 (4 Jan 2027) pricing & order lock-in.** Confirm live prices/links for `E32`, `E33`, `E34`, `T18`. Apply the owner's quotes: Dyfed Steels / Express Metals Swansea `G16` + `E12` (the `G16` re-quote must leave out the `80×80×3` SHS and brace), Westfield V6 fastener cart `X18`/`X20`/`X21` (`X21` now includes the 98 Mod Y-Roller SHCS), refreshed LiMo & StepperOnline baskets, and the owner's JLCCNC quote for `M17`. Resolve the RS £46.87 free-delivery / `E12` bundling / StepperOnline DE VAT flags. **Ask the owner** how to split the January JLCCNC promo (10 pcs) between 15 candidates (5 `M12` parts + 10 `M17` plates), and whether `M11`/`M12`/`M17` move from Wave 4 to 4 Jan (D-427: all orders from 4 Jan unless a deal is too good to miss). Sync `docs/phase1-schedule.md` and regenerate the 5 BOM outputs.
- [ ] **3. P4: Print & mould packs** (if time): STL/3MF from `Type_0_v6` (`3D Printed 120mm Exhaust Louvre (PETG)`, `Y1/Y2 Belt Cover Base & Lid (PETG)` for P1S, `V6 KSS 80mm Coolant Ring (D-400)` for **resin**); EG base mould drawing pack (`F10`, D-397).

## Files to load (exact paths + line ranges)
- `.claude/CODEMAP.md`
- `docs/HANDOVER.md:9-18` (74th session)
- `cad/v6/jlc-step/README.md`: last section (edge-hole table, drives the jig)
- `docs/printed-parts.md` (jig entry), `docs/bom.csv` rows `M17`, `G16`, `X18`, `X21` (P3)
- `docs/phase1-schedule.md:30-37` (wave rows)

## Already known (don't re-investigate)
- Export: Fusion writes STEP from an unsaved scratch document in **cm** whatever the units are set to; run `python tools/step_to_mm.py <files>` afterwards. Scratch docs: keep the handle, close it with `close(False)`, re-activate the source doc in `finally` (a raise leaves the owner's `Type_0_v6_Mod_Y_Roller` active otherwise). Never touch `Type_0_v6_Mod_Y_Roller` (the owner's, unsaved).
- `tools/codemap.py` reads `git ls-files`: `git add` new files before running it.
- Y1 and Y2 Bottom/Front/Back plates are identical; inner sideplates are mirror images (not interchangeable); outer sideplates differ (Y1 2, Y2 4 M6 sensor holes).
- K I Metals has no recorded line price for the dropped `80×80×3` SHS; its page is not fetchable by curl.
- Fusion: a Move feature made from the root applies its matrix in WORLD space. Never save Fusion documents. No stand-ins for real parts. `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the 2 untracked owner `*.step` files.

## Done when
- Jig modelled and exported, and in `docs/printed-parts.md`; Wave 1 has 0 unpriced lines with the owner's quotes applied; `python tools/codemap.py --check` passes.

## Then
Hand over (`CLAUDE.md`), commit and push, and write the next `.claude/NEXT_PROMPT.md`.
