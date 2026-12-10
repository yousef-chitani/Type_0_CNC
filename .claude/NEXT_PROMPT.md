# Next session

## Context (≤5 lines)
**73rd session (10 Dec 2026) did P2 steps 1a–1c in live `Type_0_v6` (NOT saved: owner saves first).** All 3 ballnuts are the real DFU1605 (child occurrences inside the old `Y/Y2/X SFU1610 Nut` components; SFU bodies hidden). 0 clashes over full X/Y travel; Y1 nut follows the Y slide; no plate changes. `Y1 2x M6x12 SHCS (Sensor->Sideplate)` added: `Mod Y-Roller Fasteners (98 SHCS)`. Edge holes are recorded in `cad/v6/jlc-step/README.md`. Details: `docs/HANDOVER.md` (73rd entry). Owner noted earlier: `V6 KSS 80mm Coolant Ring (D-400)` is resin printed.

## Do this bundle: P2 (`V6 Mod Y-Roller` STEPs & BOM sync) + P3 (Wave 1 order lock-in)
(**Owner answered 10 Dec 2026:** lead `1605` and `HGW20CC` blocks (D-414 stands); `Mod Y-Roller` edge holes by printed jig (D-426); swap X nut too, add Y1 `2× M6×12`, export only from `Type_0_v6`, orders from 4 Jan (D-427).)
- [ ] **1. P2 — DFU1605 nuts (1a–1c DONE 73rd session; start at 1d), `V6 Mod Y-Roller` STEPs, edge jig & BOM sync (`D-424`/`D-425`/`D-426`/`D-427`).** Planned 72nd session; do the steps in order, each gates the next. Fusion edits stay unsaved (owner saves).
  - ~~**1a. Swap 3 ballnuts**~~ DONE (`tools/fusion/v6_dfu1605_swap.py`, check `v6_dfu1605_check.py`). Was: `Y SFU1610 Nut`, `Y2 SFU1610 Nut` **and `X SFU1610 Nut`** (D-427) → `cad/vendor/dfu1605_nut.step`. Y1/Y2: flange flush on `Front_Plate`, check the `6× Ø4.2` PCD 38 pattern lines up, the double-nut body clears the `Bottom_Plate` `32 × 5` trough (ends `Y = 650`) and the `Ø24` `Back_Plate` bore, and the `6× M5×18` still leave ≥ 2.7 mm thread clearance with the real flange thickness. X: re-mate to the X roller/ZPlate nut mount the same way. Re-run `Slider 273`/`275` at `-100 mm` and an interference check (`0` new clashes). If a plate must change, change it here, before export.
  - ~~**1b. Y1 fasteners**~~ DONE (`tools/fusion/v6_y1_sensor_screws.py`). Was: add `Y1 2x M6x12 SHCS (Sensor->Sideplate)` in `Mod Y-Roller Fasteners` (D-427) → **98 SHCS** total.
  - ~~**1c. Record edge-hole coordinates**~~ DONE (README last section; Y1 = Y2, plates symmetric). Was: from the model (per side: `8× M5` Sideplates → Bottom, `16× M4` Sideplates → Front/Back) in `cad/v6/jlc-step/README.md`; they drive the jig.
  - **1d. Export plate STEPs** to `cad/v6/jlc-step/special-deal/` (one solid per file, mm, min corner at origin, as the README says). `Bottom`/`Front`/`Back` exported **face-only** (edge holes removed in the export copy only, the live model keeps them). Check each Y1 vs Y2 plate for identical / mirror / different (outer sideplates differ: Y1 2 holes, Y2 4) and export one file per unique part with its quantity.
  - **1e. Design the PETG edge drill/tap jig** (P1S, D-426) from 1c; add it to `docs/printed-parts.md` and export its STEP/STL.
  - **1f. BOM:** read `M05`, `M12`, `G16`, `X21` in full first. New Mod Y-Roller plate line (owner quotes the exported STEPs on JLCCNC; no estimated prices). `G16`: drop `80×80×3` SHS and `YRollerBrace` angle (D-425 is decided; also drop `M12_YRoller_Brace` STEP from the README table). Add the 98 Mod Y-Roller SHCS (to `X21` or a new line; check `X18` overlap) and drop the old `4× M6×20` belt-cover bolts. Check `M05` names the double nut (`DFU1605`) for X/Y. Hook regenerates the 5 outputs.
  - **Promo quota (for P3):** all orders from 4 Jan 2027 unless a deal is too good to miss (D-427). Jan allowance is 10 promo pieces vs 15 candidates (5 `M12` parts from D-424 + 10 Mod Y-Roller plates): ask the owner how to split.
- [ ] **2. P3 — Wave 1 (4 Jan 2027) pricing & order lock-in:** Confirm live prices/links for unpriced lines (`E32`, `E33`, `E34`, `T18`), apply owner quotes (Dyfed Steels / Express Metals Swansea `G16` + `E12`, Westfield V6 fastener cart `X18`/`X20`/`X21`, refreshed LiMo & StepperOnline baskets), resolve RS £46.87 free-delivery / `E12` bundling / StepperOnline DE VAT flags, sync `docs/phase1-schedule.md`, and regenerate all 5 BOM outputs with zero unpriced Wave 1 lines.
- [ ] **3. P4 — Print & Mould Packs:** Export STLs/3MFs from `Type_0_v6` (`3D Printed 120mm Exhaust Louvre (PETG)`, `Y1/Y2 Belt Cover Base & Lid (PETG)` for P1S, and `V6 KSS 80mm Coolant Ring (D-400)` for **resin printing**); generate EG base mould drawing pack (`F10`, D-397, 22-board cut-list + assembly diagram).

## Files to load (exact paths + line ranges)
- `.claude/CODEMAP.md`
- `docs/HANDOVER.md:9-18` — 73rd session (what 1a–1c changed)
- `cad/v6/jlc-step/README.md` — export rules + edge-hole table (drives 1d face-only copies and the 1e jig)
- `docs/bom.csv` — consolidated V6 BOM (`Phase 1 £5,041.35`, `Wave 1 £3,159.41`, `Phase 1+2 £5,802.68`)
- `docs/phase1-schedule.md` & `docs/wave1-order-sheet.md`
- `docs/requirements.md` — "Not settled for V6" (screw lead & carriage block choice)

## Already known (don't re-investigate)
- `Type_0_v6` is at exact **`710.00 mm`** Y frame length (`calcYFrameLength = calcYRailLength + 85 mm`) with `Steel Bottom Plate (810×710×6)`, `EG Base Casting`, and `Y Splash Shields` (4 separate bodies) all matching `Y = 0..710.00 mm`.
- All 3 axes slide cleanly (`Slider 273` Y, `Slider 275` X, `V6_Z_Axis_Slider` Z `-220..0 mm`; `V6_Gantry_Attached_Parts`, `V6_XCarriage_And_ZPlate`, `V6_Spindle_KSS_Ring` all `health=0`).
- Y belt covers are 2-part press-fit PETG (`Base`: `74×160×10`, `2 mm` backplate on existing `4× M5` motor + `2× DIN 7984 M6×20` low-head riser bolts; `Lid`: `80.4×166.4×34`, `0.20 mm`/side press-fit); old `Y Belt Covers (4x M6x20)` fastener group is hidden/obsolete.
- `V6 KSS 80mm Coolant Ring (D-400)` will be **resin printed** (not FDM PETG).
- Fusion: a Move feature made from the root applies its matrix in WORLD space (`M_world · W⁻¹`). Proxy `transform2` read right here; check it on a vertex.
- Never save Fusion documents; the owner saves them. No stand-ins for real parts. `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the 2 untracked owner `*.step` files.

## Done when
- `V6 Mod Y-Roller` STEPs exported and BOM/schedule synced with zero unpriced Wave 1 lines (`python tools/codemap.py --check` passes).

## Then
Hand over (`CLAUDE.md`), commit and push, and write the next `.claude/NEXT_PROMPT.md`.
