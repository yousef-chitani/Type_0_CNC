# Type_0_v6 must-mill aluminium parts: STEP for JLCCNC quotes

Exported 4 Dec 2026 from live `Type_0_v6` (one solid per file, units mm, min corner moved to origin `(0, 0, 0)`). Excludes `M11` fixture plate (`450 × 280 × 25 mm`).

**Threads are not in the STEP.** Tapped holes are modelled at tap-drill size (`Ø3.33 mm` for **M4**, `Ø5.04 mm` for **M6**). Mark tapped holes on JLCCNC's quote form, or leave plain to tap by hand.

| File | Qty | Size (mm) | Vol (cm³) | Material | Notes / Holes |
|---|---:|---|---:|---|---|
| [M12_2Z_ZPlate_125x350x12_6061.step](mill-6061/M12_2Z_ZPlate_125x350x12_6061.step) | 1 | `125 × 350 × 12` | 494.1 | 6061-T6 / 6082-T6 | Dual-carriage Z spine: `Ø3.33` (M4 tap for HGR15 rails + SFU1204 nut block), `Ø5.04` (M6 tap), `Ø7` / `Ø11.5` counterbores (M6 SHCS) |
| [M12_2Z_Tram_Plate_145x125x12_6061.step](mill-6061/M12_2Z_Tram_Plate_145x125x12_6061.step) | 1 | `145 × 125 × 12` | 175.1 | 6061-T6 / 6082-T6 | Spindle tram plate: `Ø4.5` / `Ø8` counterbores (M4 SHCS to HGH15CA blocks), `Ø5.04` (M6 tap for spindle clamp/tram blocks), `Ø5.5` / `Ø9` |
| [M12_XRoller_Shim_125x80x8_6061.step](mill-6061/M12_XRoller_Shim_125x80x8_6061.step) | 1 | `125 × 80 × 8` | 78.9 | 6061-T6 / 6082-T6 | Spacer between `XRollers` and `XRoller Bottom`: 4× `Ø6` clearance holes (no tapping needed) |
| [M12_XRoller_Bottom_150x125x50_6061.step](mill-6061/M12_XRoller_Bottom_150x125x50_6061.step) | 1 | `150 × 125 × 50` | 149.3 | 6061-T6 / 6082-T6 | Bottom angle bracket (or cut/drill from `125×50` Al angle stock): `Ø5.04` (M6 tap), `Ø7` / `Ø13` counterbores |
| [M12_YRoller_Brace_80x50x75_6061.step](mill-6061/M12_YRoller_Brace_80x50x75_6061.step) | 2 | `80 × 50 × 75` | 56.0 | 6061-T6 / 6082-T6 | `YRollerBrace` and `YRollerBrace(Mirror)` are symmetric/identical (`Ø6.5` M6 clearance holes only; also easy from `80×50` Al angle stock) |
| [Y_Drive_BK12_Riser_60x41.5x30_6061.step](mill-6061/Y_Drive_BK12_Riser_60x41.5x30_6061.step) | 2 | `60 × 41.5 × 30` | 60.3 | 6061-T6 / 6082-T6 | Y1/Y2 drive-side BK12 riser (identical Qty 2): `3 × Ø6.6` / `Ø11` counterbore (`YFrame` mount), `4 × Ø5.0` (M6 tap for `BK12`), `2 × Ø5.0` front (M6 tap for motor plate) |
| [PrintNC_BF12_Riser_60x35.5x30_6061.step](mill-6061/PrintNC_BF12_Riser_60x35.5x30_6061.step) | 3 | `60 × 35.5 × 30` | 49.0 | 6061-T6 / 6082-T6 | Standard PrintNC BF12 riser (`Y1`, `Y2`, and `X` are identical, Qty 3): `2 × Ø6.0` (BF12 mount) + `3 × Ø6.5` / `Ø10.5` counterbore (frame mount) |
| [X_HM12_Riser_99x60x30_6061.step](mill-6061/X_HM12_Riser_99x60x30_6061.step) | 1 | `99 × 60 × 30` | 167.2 | 6061-T6 / 6082-T6 | Custom 3-axis CNC X HM12-60 riser (replaces misaligned `PrintNC_X_BKHM12_Riser`): `6 × Ø5.0` (M6 tap for `HM12-60`), `4 × Ø6.6` / `Ø11` counterbore (`XGantry` mount at `X=313.5` & `376.0`) |
| [Y_Motor_Belt_Plate_80x155x6_steel.step](laser-steel/Y_Motor_Belt_Plate_80x155x6_steel.step) | 2 | `80 × 155 × 6` | 62.4 | Mild steel 6 mm (laser or mill) | Y1/Y2 belt drive plate (identical Qty 2): fixed `Ø38.5` pilot + `4 × Ø5.5` NEMA 24 holes, `2 × 6.6×14.6` (`±4 mm`) riser slots, `22×30` shaft slot |
| [ATC_Bent_Rack_446x136x39.15_3mm_304SS.step](sheet-metal/ATC_Bent_Rack_446x136x39.15_3mm_304SS.step) | 1 | `446 × 136 × 39.15` | 73.5 | Stainless Steel 304 (`3.0 mm` bent sheet metal) | Single-piece bent ATC rack (JLCCNC `t=3 mm`, `R_in=3 / R_out=6`, zero welds): `16 × Ø4.5` (`HGH15CA`), `14 × Ø5.5` (7 modular fork pairs), `8 × Ø3.5` (dual on-carriage `CY3B10-200` sliders) |
| [ATC_Modular_ISO20_Fork_Pair_54x75.6x10.step](mill-6061/ATC_Modular_ISO20_Fork_Pair_54x75.6x10.step) | 7 | `52 × 75.66 × 10` | 17.5 | POM / Delrin (CNC) or PETG/Nylon (3D print) | Replaceable back-to-front ISO20 fork shoe (Qty 7 + spares): `2 × Ø5.5` / `Ø9.5 × 5.5` M5 top counterbores (`18 mm` spacing parallel to X beam), `0.8 mm` top chamfers |
| [ATC_Front_HardStop_Mount_60x18x63.step](3d-print/ATC_Front_HardStop_Mount_60x18x63.step) | 2 | `60 × 18 × 61.7` | 30.3 | PETG / ABS / Nylon-CF (3D print) | Monolithic front hard-stop + `CY3B10-200` mount straddling `HGR15` rail (identical Qty 2): low-profile `2 ×` M6 bolt ears, `4.5 mm` nose web + `Ø19` nut pocket, `3.5 mm` wiper-seal relief |
| [ATC_Rear_Mount_ParkStop_Left_60x69x63.step](3d-print/ATC_Rear_Mount_ParkStop_Left_60x69x63.step) | 1 | `60 × 65 × 60.6` | 68.4 | PETG / ABS / Nylon-CF (3D print) | Left monolithic rear `CY3B10-200` mount + parked hard stop: low-profile rail bridge (`2 ×` open M6 bolt ears), outboard wall, compact `13 mm` nose saddle with open rear nut/air-fitting access |
| [ATC_Rear_Mount_ParkStop_Right_60x69x63.step](3d-print/ATC_Rear_Mount_ParkStop_Right_60x69x63.step) | 1 | `60 × 65 × 60.6` | 68.4 | PETG / ABS / Nylon-CF (3D print) | Right mirrored rear `CY3B10-200` mount + parked hard stop |


## `V6 Mod Y-Roller` edge holes (drilled and tapped by the owner through a printed jig, D-426)

Read from live `Type_0_v6` on 10 Dec 2026 (P2 step 1c). The JLCCNC plates are ordered **face-only**: these holes are not in their STEPs (`special-deal/ModYRoller_*_FaceOnly_6061.step`, exported 10 Dec 2026; see `special-deal/README.md`). **Y1 and Y2 are the same**, and each plate's holes are mirror-symmetric across its 64 mm width, so one jig per plate type serves both edges and both rollers.

Coordinates are plate-local, as exported: origin = the plate's min corner; `x` across the 64 width (holes go in from the `x = 0` and `x = 64` edge faces, along x); `y` / `z` as in the model (`y` = machine Y, `z` = up). Hole size is the tap drill; depth is the drilled depth from the edge face.

| Plate (per roller) | Holes | Tap / drill | Depth from each edge | Positions on each 64-wide edge face |
|---|---:|---|---:|---|
| `Bottom_Plate` `64 × 170 × 15` | 8 (4 per edge) | M5, `Ø4.2` | 12.5 | `z = 7.5` (mid-thickness); `y = 66.75, 86.75, 117.50, 154.75` |
| `Front_Plate` `64 × 10 × 185` | 8 (4 per edge) | M4, `Ø3.3` | 11.0 | `y = 5.0` (mid-thickness); `z = 45, 80, 130, 177` |
| `Back_Plate` `64 × 10 × 175` | 8 (4 per edge) | M4, `Ø3.3` | 11.0 | `y = 5.0` (mid-thickness); `z = 35, 70, 120, 167` |

Per roller: `8× M5` (Sideplates → Bottom) + `16× M4` (Sideplates → Front/Back), matching `Mod Y-Roller Fasteners`. Both rollers: 16 M5 + 32 M4 edge holes.
