# Next session

## Context (≤5 lines)
64th session integrated **D-413** cleanly into live `Type_0_v6` (unsaved — owner saves): upgraded `Bellows Top Track Right` to vertical **`2040 Vendor L870`** (`Z = 520..560`), added outer `2020` bulkhead rail (`X = 775..795, Z = 520..540`), trimmed `ACP Upper Side Right (4mm)` to `Z = 560..854`, added `V6 Sealed Upper Bulkhead & Hybrid Connectors:1` (`Z = 528..532` sealed ACP floor + removable `820 × 170 × 3 mm` Alu sub-plate at `X = 575..745` with 16 real vendor STEP connectors & 14 mating plugs: Deutsch DT, `2 ×` Neutrik PowerCON True1, `Neutrik NAHDMI`, `M20 × 1.5` EMC brass gland), replaced the 8 protruding backplate ears with **8 compact `16 × 16 × 20 mm` square standoffs** (`Z = 550` & `Z = 864`) on an `820 × 330 mm` plate, moved `E02 Mini-PC` into the sealed upper bay (`Z = 570..770`), centered rear `120 mm` fan + PETG louvre + `Ø116 mm` bore at `(X = 560, Z = 707)` with a solid front wall behind the 27" monitor, and split the right service door into **`Door - Upper Electronics Bay (Right)`** (`Z = 542..872`) and **`Door - Lower Mechanical Bay (Right)`** (`Z = 96..518`) with `0..115°` revolute joints. Archived 12 vendor STEPs in `cad/vendor/`. Last D-number: **D-413**.

## Do this bundle: Apply owner prices + Wave 1 (4 Jan 2027) order lock-in & STL exports
(**Ask the owner first:** X/Y screw lead 1610 or 1605, and HGW20CC or HGH20CA blocks: both affect the LiMo order, see "Not settled for V6" in `docs/requirements.md`.)
- [ ] **1. Apply owner quotes & live browser prices into `docs/bom.csv`:** Record Dyfed Steels (`G16` frame/plates + `E12` `820 × 330 × 2 mm` galvanized steel backplate & EMC divider), D-413 bulkhead hardware (Deutsch DT04/DT06 plugs, PowerCON True1 `NAC3MPX-TOP`/`NAC3FPX-TOP`/`NAC3MX-W-TOP`, `NAHDMI`, `M20` EMC gland, extra `2040`/`2020` rail & `1` extra hinge), `docs/price-check-task-19.md`, and refreshed Wave 1 LiMo & StepperOnline basket prices (with date, VAT basis & URL).
- [ ] **2. Sync `docs/phase1-schedule.md` & regenerate all 5 BOM outputs:** Ensure `wave1-order-sheet.md` matches `docs/phase1-schedule.md` with zero unpriced Wave 1 lines ahead of the 4 Jan 2027 order date.
- [ ] **3. Export P1S-ready STLs/3MFs from `Type_0_v6`:** Export `3D Printed 120mm Exhaust Louvre (PETG)`, `V6 KSS 80mm Coolant Ring (D-400)`, and `Y1/Y2 PETG Belt Covers` (`F34`) into `cad/v6/print/` (or owner's preferred folder) and verify printability & fasteners.
- [ ] **4. EG base mould drawing pack (`F10`, D-397):** Generate dimensioned 22-board table-saw cut-list + assembly diagram for the `Type_0_v6` sloped single-drain EG base mould (`19.66 L`, `Ø72 × 3` drain boss at `(0, 660)`).

## Files to load (exact paths + line ranges)
- `.claude/CODEMAP.md`
- `docs/HANDOVER.md:9-24` — 64th & 63rd session summaries
- `docs/decisions.md:450-456` — D-410 to D-413 (`Type_0_v6` pneumatics, open backplate, sealed upper bay, hybrid bulkhead & split doors)
- `docs/bom.csv` — consolidated V6 BOM (`Phase 1 £3,466.57`, `Wave 1 £1,887.61`)
- `docs/wave1-order-sheet.md` & `docs/price-check-task-19.md`

## Already known (don't re-investigate)
- `Type_0_v6` CAD (D-408..D-413): `1220 × 1000` bench (`X = -425..+795, Y = -170..+830, Z = 74`) with 6 drawers + slide-out keyboard tray + hinged `+X` wet-bay door (`658 × 719`, `0..115°`); flush `1220 × 910 × 820` `2020` + white ACP enclosure with `2 ×` vertical `2040 × 870` inner right rails (`Z = 854..894` & `Z = 520..560`), trimmed `ACP Upper Side Right` (`Z = 560..854`), sealed `Z = 528..532` bulkhead floor + removable `820 × 170 × 3 mm` Alu hybrid connector sub-plate (`X = 575..745`, `16` real vendor STEP connectors: Deutsch DT, `2 ×` PowerCON True1, `NAHDMI`, `M20` EMC gland), `820 × 330` 3-zone backplate on `8 ×` `16 × 16 × 20` square standoffs (`Z = 550` & `Z = 864`), `E02 Mini-PC` inside sealed upper bay (`Z = 570..770`), centered rear `120 mm` fan + PETG louvre at `(X = 560, Z = 707)` with solid front wall behind 27" monitor, split right service doors (`Z = 542..872` & `Z = 96..518`, `0..115°` revolute joints), and `320 × 320` SMC pneumatic panel (`Y = 794..798, Z = 200..520`).
- Live `Type_0_v6` motion lengths: Y1/Y2 HGR20 `625 mm` (`650 mm` std), X HGR20 `625 mm` (`650 mm` std), Z HGR15 `350 mm`; ballscrews Y1 `725`, Y2 `725`, X `725` (`HM12-60-V`), Z `300` (`1204`); `3 ×` 4 Nm NEMA 24 (`X, Y1, Y2`) + `1 ×` 3 Nm Z brake motor.
- Never save Fusion documents; the owner saves them. No stand-ins for real parts. `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the 2 untracked owner `*.step` files.
