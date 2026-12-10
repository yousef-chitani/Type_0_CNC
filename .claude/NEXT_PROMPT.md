# Next session

## Context (≤5 lines)
**78th session (10 Dec 2026) finished task 35, the V6 Mod X-Roller (D-429..D-431).** The owner approved the model and chose a printed press-fit lid (D-431). Done: 5 face-only STEPs (`cad/v6/jlc-step/special-deal/ModXRoller_*`), BOM `M18` (to quote) / `M12` −shim / `G16` −XRollers / `X21` +34 SHCS, 4 edge jigs + lid (`cad/v6/print/`). The roller is ported into Fusion `Type_0_v6` (modified, **not saved**: the owner saves). Phase 1 £5,011.89 (`M17`, `M18` unpriced), Wave 1 £3,159.41 (0 unpriced). Details: `docs/HANDOVER.md` 78th entry.

## Do this bundle: P3 (Wave 1 order lock-in) + P4 (print & mould packs)
- [ ] **1. P3: Wave 1 (4 Jan 2027) pricing & order lock-in.** Confirm live prices/links for `E32`, `E33`, `E34`, `T18` (curl, never the browser). Apply the owner's quotes: Dyfed Steels / Express Metals Swansea `G16` + `E12` (the `G16` re-quote must leave out the `80×80×3` SHS, the brace and the 150 mm XRollers cut), Westfield V6 fastener cart `X18`/`X20`/`X21` (`X21` now includes the 98 Mod Y-Roller and 34 Mod X-Roller SHCS), refreshed LiMo & StepperOnline baskets, and the owner's JLCCNC quote for `M17` + `M18`. Resolve the RS £46.87 free-delivery / `E12` bundling / StepperOnline DE VAT flags. **Ask the owner** how to split the January JLCCNC promo (10 pcs) between the candidates (`M12` parts without the dropped shim, 10 `M17` plates, 5 `M18` plates), and whether `M11`/`M12`/`M17`/`M18` move from Wave 4 to 4 Jan (D-427: all orders from 4 Jan unless a deal is too good to miss). Sync `docs/phase1-schedule.md` and regenerate the 5 BOM outputs. If the owner's quotes are not in yet, ask for them first.
- [ ] **2. P4: Print & mould packs** (if time): STL/3MF from `Type_0_v6` (`3D Printed 120mm Exhaust Louvre (PETG)`, `Y1/Y2 Belt Cover Base & Lid (PETG)` for P1S, `V6 KSS 80mm Coolant Ring (D-400)` for **resin**); EG base mould drawing pack (`F10`, D-397). Put P1S files beside the jigs in `cad/v6/print/` and list them in `docs/printed-parts.md`.

## Files to load (exact paths + line ranges)
- `.claude/CODEMAP.md`
- `docs/HANDOVER.md:9-20` (78th and 77th sessions)
- `docs/bom.csv` rows `E12`, `E32`–`E34`, `T18`, `G16`, `X18`, `X20`, `X21`, `M11`, `M12`, `M17`, `M18` (P3)
- `docs/phase1-schedule.md:30-37` (wave rows)
- `docs/owner-todo.txt` (what the owner was asked for; 10 Dec block at the top)

## Already known (don't re-investigate)
- `M12` price £229.31 = the owner's £241.74 cart less the £12.43 shim; the DHL shipping (£108.10) was not re-quoted. `M12_2Z_Tram_Plate` (145 × 125) is the kept `2Z Tram Plate`, not the dropped tram bar.
- `G16` £427.86 = £436.55 less the £8.69 XRollers add-on; the dropped `80×80×3` SHS still has no line price (K I Metals is not fetchable by curl).
- Mod X-Roller jigs/lid are checked; re-run `python cad/v6/mod_x_roller_jigs.py --check` / `mod_x_roller_lid.py --check` only if a plate changes. If `Type_0_v6` was not saved before a Fusion restart, re-run `tools/fusion/v6_mod_x_roller_port.py` (needs `Type_0_v6_Mod_X_Roller` open and active; if that is gone too, rebuild it with the import + build scripts first). Its KEEP list matches full occurrence names (`M6x12 (1):1` kept, `M6x12 (1):2` hidden).
- `Type_0_v6` timeline has 49 pre-existing warnings and groups read "unknown": gate on errors only.
- Export: Fusion writes STEP from an unsaved scratch document in **cm**; run `python tools/step_to_mm.py <files>`. Never touch `Type_0_v6_Mod_Y_Roller`.
- `tools/codemap.py` reads `git ls-files`: `git add` new files before running it. Folder notes and where-index lines live in `tools/codemap.py`.
- `docs/bom.csv`: edit only the changed rows (rewriting the whole file with `csv.writer` changes quoting on other rows); keep CRLF.
- Fusion: never save documents. No stand-ins for real parts. `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the 2 untracked owner `*.step` files.

## Done when
- Wave 1 has 0 unpriced lines with the owner's quotes applied; schedule synced; 5 BOM outputs regenerated; `python tools/codemap.py --check` passes.

## Then
Hand over (`CLAUDE.md`), commit and push, and write the next `.claude/NEXT_PROMPT.md`.
