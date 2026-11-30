# Next session

## Context (≤5 lines)
62nd session finalized **D-412** in live `Type_0_v6`: hid the old `500 × 500` electronics cabinet (`V6 Electronics Assembly:1`), upgraded `Top Rail Right` to vertical **`2040 Vendor L870`** (`Z = 854..894`), shortened `ACP Upper Side Right (4mm)` to `Z = 540..854`, inserted the unlinked (`0` linked components) `820 × 310` open-backplate assembly (`V6 Open Backplate Electronics (820x310, D-411):1`), mounted `E02 Mini-PC` vertically on `2020 Vendor L604`, raised the `120 mm` rear exhaust fan `+50 mm` (`Z = 742..862`) with a `Ø116 mm` cutout + P1S-printable **`3D Printed 120mm Exhaust Louvre (PETG)`**, reparented all 17 drawers/keyboard-tray bodies under `V6 Bench & Under-Bench Sump`, and added a working hinged **`Door - Bench Wet Bay (Right Side)`** (`0..115°` revolute joint). Retired 23 V4-only BOM lines + `E12` cabinet (`Phase 1 £3,466.57`, `Wave 1 £1,887.61` synced in `docs/phase1-schedule.md` & `docs/wave1-order-sheet.md`), wrote `docs/v6-bench-cutlist.md`, and refreshed `docs/owner-todo.txt`. `Type_0_v6` is **unsaved** (owner saves). Last D-number: **D-412**.

## Do this bundle: Apply owner prices + Wave 1 (4 Jan 2027) order lock-in & STL exports
(63rd session, one-off: LinkedIn draft in `docs/linkedin-post.md`, images in `docs/img/linkedin/`; this bundle is unchanged. `README.md`/`requirements.md` now V6. **Ask the owner first:** X/Y screw lead 1610 or 1605, and HGW20CC or HGH20CA blocks: both affect the LiMo order, see "Not settled for V6" in `docs/requirements.md`.)
- [ ] **1. Apply owner quotes & live browser prices into `docs/bom.csv`:** Record Dyfed Steels (`G16` frame/plates + `E12` `820 × 310 × 2 mm` galvanized steel backplate & EMC divider), `docs/price-check-task-19.md` (`F10` mould stock, `M15`/`M16` HTD-5M Y belt parts, `N01`/`N02` enclosure, `A12` ATC, `S10` coolant loop), and refreshed Wave 1 LiMo (`M01`–`M03` Y/X `650 mm` HGR20, Z `350 mm` HGR15; `M05` 4× screws `725/725/725/300`) & StepperOnline (`M09` 3× `1-CL57T-S40-V41`) basket prices (with date, VAT basis & URL).
- [ ] **2. Sync `docs/phase1-schedule.md` & regenerate all 5 BOM outputs:** Ensure `wave1-order-sheet.md` matches `docs/phase1-schedule.md` with zero unpriced Wave 1 lines ahead of the 4 Jan 2027 order date.
- [ ] **3. Export P1S-ready STLs/3MFs from `Type_0_v6`:** Export `3D Printed 120mm Exhaust Louvre (PETG)`, `V6 KSS 80mm Coolant Ring (D-400)`, and `Y1/Y2 PETG Belt Covers` (`F34`) into `cad/v6/print/` (or owner's preferred folder) and verify printability & fasteners.
- [ ] **4. EG base mould drawing pack (`F10`, D-397):** Generate dimensioned 22-board table-saw cut-list + assembly diagram for the `Type_0_v6` sloped single-drain EG base mould (`19.66 L`, `Ø72 × 3` drain boss at `(0, 660)`).

## Files to load (exact paths + line ranges)
- `.claude/CODEMAP.md`
- `docs/HANDOVER.md:9-24` — 62nd & 61st session summaries
- `docs/decisions.md:448-455` — D-408 to D-412 (`Type_0_v6` bench, electronics, pneumatics & open backplate)
- `docs/bom.csv` — consolidated V6 BOM (`Phase 1 £3,466.57`, `Wave 1 £1,887.61`)
- `docs/wave1-order-sheet.md` & `docs/price-check-task-19.md`

## Already known (don't re-investigate)
- `Type_0_v6` CAD (D-408..D-412): `1220 × 1000` bench (`X = -425..+795, Y = -170..+830, Z = 74`) with 6 drawers + slide-out keyboard tray + hinged `+X` wet-bay door (`658 × 719`, `0..115°` revolute joint); flush `1220 × 910 × 820` `2020` + white ACP enclosure with vertical `2040 × 870` `Top Rail Right`, shortened `ACP Upper Side Right` (`Z = 540..854`), unlinked `820 × 310` open-backplate 3-zone electronics assembly (`X = 345..517, Y = -50..798, Z = 512..882`), `E02 Mini-PC` on `2020 Vendor L604` (`Z = 320..520`), raised `120 mm` rear exhaust fan (`Z = 742..862`) + `Ø116 mm` cutout + P1S-printable PETG exterior louvre (`128 × 128 × 18`, `6 × 45°` slats), and `320 × 320` SMC pneumatic panel (`Y = 794..798, Z = 200..520`).
- Live `Type_0_v6` motion lengths: Y1/Y2 HGR20 `625 mm` (`650 mm` std), X HGR20 `625 mm` (`650 mm` std), Z HGR15 `350 mm`; ballscrews Y1 `725`, Y2 `725`, X `725` (`HM12-60-V`), Z `300` (`1204`); `3 ×` 4 Nm NEMA 24 (`X, Y1, Y2`) + `1 ×` 3 Nm Z brake motor.
- Never save Fusion documents; the owner saves them. No stand-ins for real parts. `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the 2 untracked owner `*.step` files.
