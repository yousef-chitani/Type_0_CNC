# Tram plate thickness (`M12`, 26 Dec 2026)

**Result: 15 mm 6061 is the one worth having, but the gain is small. Measure the clamp `S03` first.** The 12 mm plate bends 8 to 25 µm in Y at 200 N, not 6 to 50. 15 mm takes 2 to 8 µm off. Calculated, nothing measured. Script: `python -X utf8 tools/twin/tram_plate.py`.

Plate bending only, µm at the tool tip in Y (worse of push and pull); 50 N is a quarter of 200 N. X is under 0.4 µm in every case.

| Plate | Weight | Clamp on 4 screws, plate on screws only | Clamp on 4 screws, contact round screws | Flat clamp foot, screws only | Flat foot, contact | At 50 N | Whole tool tip in Y, 200 N | 50 N |
|---|---|---|---|---|---|---|---|---|
| 12 mm 6061 | 0.47 kg | 25.4 | 16.2 | 12.6 | 8.0 | 2.0 to 6.4 | 64 to 173 | 16 to 43 |
| **15 mm 6061** | 0.60 kg | 17.6 | 11.4 | 10.0 | 6.5 | 1.6 to 4.4 | 63 to 165 | 16 to 41 |
| 16 mm 6061 | 0.64 kg | 15.9 | 10.4 | 9.3 | 6.1 | 1.5 to 4.0 | 62 to 164 | 16 to 41 |
| 20 mm 6061 | 0.80 kg | 11.0 | 7.5 | 7.2 | 4.9 | 1.2 to 2.8 | 61 to 159 | 15 to 40 |
| 12 mm steel | 1.38 kg | 12.5 | 7.8 | 7.2 | 4.6 | 1.1 to 3.1 | 61 to 160 | 15 to 40 |

`tool_deflection.py` gives 62 to 198 (200 N) and 15 to 49 (50 N) in Y; its own plate part is swapped for this one. X stays 60 to 169.

- **A flat foot is worth more than 3 mm of plate:** it about halves the bending at 12 mm. Check it with a straight edge, and file or shim it.
- **Why 15:** the clamp is said to hold the spindle 5 closer to the gantry than the model (`docs/pre-order-audit-2026-12-24.md`, question 7). A 15 plate gives 3 of those back. 15 is also the thickest the JLCCNC special deal takes (`docs/handover-archive.md`, line 474). If the clamp turns out as modelled, 12 mm is good enough.

## What else changes at 15 mm
- **Spindle and clamp 3 forward** (4 at 16, 8 at 20). Not checked: coolant ring, doors, tool rack. The rack front stop moved 1 for the last 3 (D-457).
- **Screws:** deepen the M4 and nut block counterbores by 3, and the same screws fit. The clamp's M6 stay the same length.
- **Weight on Z:** +0.13 kg (steel 12 mm: +0.9 kg).
- The 3 deep pocket in the back stays 3 deep.

## Model and sources
- **Shape:** `cad/v6/jlc-step/mill-6061/M12_2Z_Tram_Plate_145x125x12_6061.step`: 62 wide slot open at the top, 3 deep pocket behind, all holes. The old beam sum used the full 145 width. Model volume 175.8 cm³, STEP 175.1.
- **Clamp:** foot 148 wide, 13 thick (`cad/vendor/drawings/spindle_clamp_80.png`); 79 long, face at Y 493.47 (`cad/v6/v61_boxes_2026-12-25.json`). **Blocks:** places from the STEP holes; steel body 34 x 39.4, M4 threads 5 deep ([HIWIN catalogue](https://www.narvija.com/wp-content/uploads/2025/07/HIWIN-CATALOGUE-LINEAR-GUIDEWAYS.pdf), table 3.6; LiMo's assumed equal).
- **Spindle axis, tool tip, screw stiffness, 6061 and steel E:** `tools/twin/tool_deflection.py`, lines 16 to 33.
- **Assumed:** touching faces as stiff as the plate's own thickness (E/t), push only, no preload; clamp body and blocks rigid; steel Poisson 0.29; counterbores deepened.
- **Left out:** sideways stretch of the plate and the clamp casting's own flex.

## Checks
- Square plate, edges resting: +0.03 % against the Navier series. Edges clamped: +0.58 % against Timoshenko's 0.00126 q a⁴/D (figure from memory). Strip held at one end: -0.02 % against the beam formula.
- Mesh 5, 2.5, 1.5 mm, with the screws: 30.4, 31.9, 32.3 (softest) and 9.7, 10.0, 10.2 (stiffest). Results use 2.5.
- Rigid plate on its screws: 6.45 µm, by hand 6.48.
- Touching faces 5 times softer or stiffer: 12 mm gives 15.9 to 16.6 (4 screws) and 7.3 to 9.0 (flat foot); 15 mm stays 2 to 5 better.
- Foot 60 long instead of 79: 1.6 more at 12 mm (script, part 5). The hand sum and the softer/stiffer runs are not in the script.

## Unknown until the clamp is measured
Hole places (it comes with none, same audit), foot length and flatness, and spindle height.
