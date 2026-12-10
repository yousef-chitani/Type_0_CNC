# Next session

## Context (≤5 lines)
70th session completed all P0/P1 CAD fixes and full 3-axis kinematics in live `Type_0_v6` (unsaved — owner saves): mated Y1/Y2 `SFU1610` ballnuts to `V6 Mod Y-Rollers`, hid Y ballnut oilers (no sideplate slots), attached `YAxis Cable Chain Travel End Support` & both sensor mounts with M6 tapped holes + `M6×12` SHCS, hid `12` clashing `+X` screws, stray `2Z` screw & asymmetric `Kit M5x20`, added `CY3B10` mount & `Steel Bottom Plate` holes, rounded `calcYFrameLength` to **`710.00 mm`**, redesigned Y belt covers as 2-part press-fit PETG using only existing motor + DIN 7984 M6×20 riser bolts, trimmed Y1/Y2 motor non-linear cables to match X motor, and verified live Y/X/Z sliding (`0.00 mm` drift, `0` clashes). Owner noted **`V6 KSS 80mm Coolant Ring (D-400)` will be resin printed**.

## Do this bundle: P2 (`V6 Mod Y-Roller` STEPs & BOM sync) + P3 (Wave 1 order lock-in)
(**Owner answered 10 Dec 2026:** lead `1605` and `HGW20CC` blocks (D-414 stands); `Mod Y-Roller` edge holes by printed jig (D-426).)
- [ ] **1. P2 — Export `V6 Mod Y-Roller` STEPs & sync BOM (`D-424`/`D-425`/`D-426`):** In `Type_0_v6`, swap the Y1/Y2 `SFU1610` ballnuts for `cad/vendor/dfu1605_nut.step` (check it clears the `Bottom_Plate` trough and mates the `Front_Plate` PCD 38 holes). Export the `Bottom`/`Front`/`Back` plates face-only (no edge holes, D-426) and design the PETG edge drill/tap jig. Export the 5 `V6 Mod Y-Roller` plate STEPs from `Type_0_v6` (including the new M6 cable-chain/sensor holes on `Sideplate_Outer`; both sideplates remain 2.5D-only and JLCCNC $2–$7 Special Deal eligible). Update `docs/bom.csv`: apply confirmed `M12` JLCCNC promo prices, drop `80×80×3` SHS & `YRollerBrace` angle from `G16` if adopting D-425, add `96` Mod Y-Roller SHCS (`92` + `4× M6×12`) and drop the `4× M6×20` belt-cover bolts in `X21`.
- [ ] **2. P3 — Wave 1 (4 Jan 2027) pricing & order lock-in:** Confirm live prices/links for unpriced lines (`E32`, `E33`, `E34`, `T18`), apply owner quotes (Dyfed Steels / Express Metals Swansea `G16` + `E12`, Westfield V6 fastener cart `X18`/`X20`/`X21`, refreshed LiMo & StepperOnline baskets), resolve RS £46.87 free-delivery / `E12` bundling / StepperOnline DE VAT flags, sync `docs/phase1-schedule.md`, and regenerate all 5 BOM outputs with zero unpriced Wave 1 lines.
- [ ] **3. P4 — Print & Mould Packs:** Export STLs/3MFs from `Type_0_v6` (`3D Printed 120mm Exhaust Louvre (PETG)`, `Y1/Y2 Belt Cover Base & Lid (PETG)` for P1S, and `V6 KSS 80mm Coolant Ring (D-400)` for **resin printing**); generate EG base mould drawing pack (`F10`, D-397, 22-board cut-list + assembly diagram).

## Files to load (exact paths + line ranges)
- `.claude/CODEMAP.md`
- `docs/HANDOVER.md:14-22` — 70th session summary (69th is now in `docs/handover-archive.md`)
- `docs/bom.csv` — consolidated V6 BOM (`Phase 1 £5,041.35`, `Wave 1 £3,159.41`, `Phase 1+2 £5,802.68`)
- `docs/phase1-schedule.md` & `docs/wave1-order-sheet.md`
- `docs/requirements.md` — "Not settled for V6" (screw lead & carriage block choice)

## Already known (don't re-investigate)
- `Type_0_v6` is at exact **`710.00 mm`** Y frame length (`calcYFrameLength = calcYRailLength + 85 mm`) with `Steel Bottom Plate (810×710×6)`, `EG Base Casting`, and `Y Splash Shields` (4 separate bodies) all matching `Y = 0..710.00 mm`.
- All 3 axes slide cleanly (`Slider 273` Y, `Slider 275` X, `V6_Z_Axis_Slider` Z `-220..0 mm`; `V6_Gantry_Attached_Parts`, `V6_XCarriage_And_ZPlate`, `V6_Spindle_KSS_Ring` all `health=0`).
- Y belt covers are 2-part press-fit PETG (`Base`: `74×160×10`, `2 mm` backplate on existing `4× M5` motor + `2× DIN 7984 M6×20` low-head riser bolts; `Lid`: `80.4×166.4×34`, `0.20 mm`/side press-fit); old `Y Belt Covers (4x M6x20)` fastener group is hidden/obsolete.
- `V6 KSS 80mm Coolant Ring (D-400)` will be **resin printed** (not FDM PETG).
- Never save Fusion documents; the owner saves them. No stand-ins for real parts. `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the 2 untracked owner `*.step` files.

## Done when
- `V6 Mod Y-Roller` STEPs exported and BOM/schedule synced with zero unpriced Wave 1 lines (`python tools/codemap.py --check` passes).

## Then
Hand over (`CLAUDE.md`), commit and push, and write the next `.claude/NEXT_PROMPT.md`.
