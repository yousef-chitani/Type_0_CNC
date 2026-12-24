# JLCCNC \$2 Monthly Special Candidates (`Type_0_v6`)

Upload to: https://jlccnc.com/events/monthly-cnc-prototyping-subsidy  
Settings: **Aluminum 6061**, **Bead blasting + Anodizing**, **`Threads = No`** (hand-tap M4/M6 after delivery per D-418..D-420).  
Quota: **10 pcs / month** (shown on your account). Every file below is a verified **1-solid** STEP from live `Type_0_v6`.

## Tier 1 — Already verified on promo uploader (5 pcs total)
| File | Qty | Size (mm) | Vol (cm³) | Promo Price | Notes |
|---|---:|---|---:|---:|---|
| `Y_Drive_BK12_Riser_60x47.15x30_6061.step` (D-486) | 2 | `60.0 × 47.15 × 30.0` | 70.5 | re-quote (£4.98 ea was the 41.5 long one) | Y1/Y2 drive risers (was £40.27 for ×2) |
| `X_HM12_Riser_99x60x30_6061.step` | 1 | `99.0 × 60.0 × 30.0` | 167.2 | £6.77 | Replaces D-420 3D-print + self-mill |
| `M12_2Z_Tram_Plate_145x125x12_6061.step` | 1 | `145.0 × 125.0 × 12.0` | 175.1 | £7.46 | Was £30.88; check Simulation Result for back 3 mm pocket |
| `M12_XRoller_Shim_125x80x8_6061.step` | 1 | `125.0 × 80.0 × 8.0` | 78.9 | £1.80 | Was £12.43. **Dropped (D-431):** the Mod X-Roller replaces the XRollers tube + shim; do not order |

## Tier 2 — High-value structural & motion upgrades (try these next!)
| File | Qty | Size (mm) | Vol (cm³) | Tier | Why mill it |
|---|---:|---|---:|---|---|
| `PrintNC_BF12_Riser_60x35.5x30_6061.step` | 3 | `60.0 × 35.5 × 30.0` | 49.0 | `100×90×55` | Y1, Y2 & X BF12 risers (replaces printed risers) |
| `X_1610_Nut_Plate_120x80x15_6061.step` | 1 | `120.0 × 80.0 × 15.0` | 119.2 | `200×200×15` | X ballscrew thrust path — eliminates plastic compliance |
| `X_1610_Fill_Plate_120x80x15_6061.step` | 1 | `120.0 × 80.0 × 15.0` | 122.9 | `200×200×15` | Clamps X roller against nut plate |
| `2Z_ZPlate_Tram_Bar_100x25x12_6061.step` | 1 | `100.0 × 25.0 × 12.0` | 21.2 | `200×200×15` | Z-axis tramming bar |
| `2Z_Spindle_Clamp_Tram_Block_37x12x11_6061.step` | 2 | `37.0 × 12.0 × 11.0` | 2.7 | `200×200×15` | Spindle clamp tram blocks |
| `HM10_Toolhead_Adapter_46x14x8_6061.step` | 1 | `46.0 × 14.0 × 8.0` | 4.1 | `200×200×15` | Z-axis HM10 adapter |

## Tier 3 — Optional metal upgrades (currently steel angle in G16 or P1S-printed)
| File | Qty | Size (mm) | Vol (cm³) | Tier | Notes |
|---|---:|---|---:|---|---|
| `ATC_CY3B10_Front_Mount_D423_81x49x18_6061.step` | 2 | `80.9 × 49.0 × 18.0` | 48.8 | `100×90×55` | D-423 stepped ATC front hard-stop/cylinder mount (currently P1S PETG) |
| `ATC_CY3B10_Rear_Mount_L_D423_86x65x49_6061.step` | 1 | `86.0 × 65.0 × 49.0` | 147.4 | `100×90×55` | D-423 stepped ATC rear mount Left (currently P1S PETG; check DFM for sharp internal corners) |
| `ATC_CY3B10_Rear_Mount_R_D423_86x65x49_6061.step` | 1 | `86.0 × 65.0 × 49.0` | 147.4 | `100×90×55` | D-423 stepped ATC rear mount Right (currently P1S PETG) |

## V6 Mod Y-Roller plates (10 pcs, 7 files; P2 step 1d, D-424..D-427)
Exported 10 Dec 2026 from saved `Type_0_v6` (74th session) by `tools/fusion/v6_mod_y_roller_export.py`, then rewritten in mm by `tools/step_to_mm.py`. One solid per file, mm, min corner at origin, axes as in the model (`x` across the roller, `y` = machine Y, `z` up). **No prices yet: the owner quotes these on JLCCNC.**

**Face-only (D-426):** `Bottom`, `Front` and `Back` have their edge tap holes removed in these files only (the live model keeps them). The owner drills and taps them through the printed jig; positions are in `../README.md`, last section. Threads are not modelled: tap-drill holes are plain.

| File | Qty | Size (mm) | Vol (cm³) | Holes the owner taps (face) | Notes |
|---|---:|---|---:|---|---|
| `ModYRoller_Bottom_Plate_64x170x15_FaceOnly_6061.step` | 2 | `64 × 170 × 15` | 124.9 | none | Y1 = Y2. `8× Ø6.5` through (M6×25 to `HGW20CC`), ballnut trough (curved floor), `2× Ø8` blind holes |
| `ModYRoller_Front_Plate_64x10x185_FaceOnly_6061.step` | 2 | `64 × 10 × 185` | 108.4 | `6× Ø4.2` → M5 (DFU1605 flange, PCD 38) | Y1 = Y2. `Ø29` nut bore, `4× Ø6.5 / Ø10.5` cbore (M6 to `XGantry`) |
| `ModYRoller_Back_Plate_64x10x175_FaceOnly_6061.step` | 2 | `64 × 10 × 175` | 105.0 | none | Y1 = Y2. `Ø24` screw bore, `4× Ø6.5 / Ø10.5` cbore (M6 to `XGantry`) |
| `ModYRoller_Y1_Sideplate_Inner_8x170x190_6061.step` | 1 | `8 × 170 × 190` | 118.3 | none | Mirror of Y2 inner (counterbores on the other face): not interchangeable |
| `ModYRoller_Y2_Sideplate_Inner_8x170x190_6061.step` | 1 | `8 × 170 × 190` | 118.3 | none | Mirror of Y1 inner |
| `ModYRoller_Y1_Sideplate_Outer_8x170x190_6061.step` | 1 | `8 × 170 × 190` | 118.0 | `2× Ø5.0` → M6 (sensor) | |
| `ModYRoller_Y2_Sideplate_Outer_8x170x190_6061.step` | 1 | `8 × 170 × 190` | 117.7 | `4× Ø5.0` → M6 (cable chain + sensor) | |

All 4 sideplates: `8× Ø4.5 / Ø7.5` cbore (M4×12 to Front/Back edges), `4× Ø5.5 / Ø9` cbore (M5×14 low-head to Bottom edges), `3× Ø8` through. Checked: Y1 and Y2 `Bottom`/`Front`/`Back` match in volume, area and centre of mass; face-only volumes rose by exactly the healed holes (`+1.385`, `+0.753`, `+0.753 cm³`).

**Promo quota:** these 10 pieces plus the 5 `M12` candidates (D-424) are 15 against the 10-piece January allowance: the owner decides the split (P3).

## V6 Mod X-Roller plates (5 pcs, 5 files; task 35, D-429..D-431)
Exported 10 Dec 2026 from the unsaved `Type_0_v6_Mod_X_Roller` (78th session) by `tools/fusion/v6_mod_x_roller_export.py`, then rewritten in mm by `tools/step_to_mm.py`. One solid per file, mm, min corner at origin, axes as in the model (world X, Y, Z: `x` along the beam, `y` = machine Y, `z` up). Data: `cad/v6/mod_x_roller.py`. **No prices yet: the owner quotes these on JLCCNC.**

**Face-only:** `Floor`, `Front_Wall` and `Back_Wall` have their edge tap holes removed in these files only. The owner drills and taps them through the printed jigs (`cad/v6/mod_x_roller_jigs.py`). Threads are not modelled: tap-drill holes are plain.

| File | Qty | Size (mm) | Vol (cm³) | Holes the owner taps (face) | Notes |
|---|---:|---|---:|---|---|
| `ModXRoller_Floor_145x118x15_FaceOnly_6061.step` | 1 | `145 × 118 × 15` | 224.6 | none | `8× Ø6.5` through (M6×25 to `HGW20CC`), front rebate 10 × 10, nut trough 32 wide × 5 deep R4. Edge (jig): `4× Ø4.2 × 16.5` M5 (end faces), `2× Ø3.3 × 13.5` M4 (back face) |
| `ModXRoller_Front_Wall_145x10x75_FaceOnly_6061.step` | 1 | `145 × 10 × 75` | 107.6 | `6× Ø5.0` → M6 through (Z plate) | Edge (jig): `4× Ø3.3 × 13.5` M4 (end faces) |
| `ModXRoller_Back_Wall_145x10x80_FaceOnly_6061.step` | 1 | `145 × 10 × 80` | 114.6 | `4× Ø5.0` → M6 through (sensor/chain) | `2× Ø4.5 / Ø8` cbore (M4 to Floor). Edge (jig): `4× Ø3.3 × 13.5` M4 (end faces) |
| `ModXRoller_End_Minus_X_10x128x80_6061.step` | 1 | `10 × 128 × 80` | 95.6 | none | `Ø24` screw bore, `2× Ø5.5 / Ø9.5` cbore (M5 to Floor), `4× Ø4.5 / Ø8` cbore (M4 to walls) |
| `ModXRoller_End_Plus_X_10x128x80_6061.step` | 1 | `10 × 128 × 80` | 92.7 | `6× Ø4.2` → M5 through (DFU1605 flange, PCD 38) | `Ø29` nut bore, same cbores as `End_Minus_X` |

Checked: face-only volumes rose by exactly the healed holes (`+1.145`, `+0.462`, `+0.462 cm³`). The top is closed by a printed PETG press-fit lid (`../../print/ModXRoller_Lid.stl`, D-431), not by JLCCNC.
