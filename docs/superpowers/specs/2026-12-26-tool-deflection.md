# How far the tool moves under load, and speeds to avoid (26 Dec 2026)

> **Corrected 26 Dec by a plate model (`2026-12-26-tram-plate.md`):** the 12 mm tram plate bends 8 to 25 µm in Y at 200 N, not 6 to 50, and 20 mm bends 1.6 to 2.3 times less, not 4.6. Y totals become 64 to 173 at 200 N and 16 to 43 at 50 N. The 20 N row and the "without the tool" columns below still use the old figure.

**Result: ±0.02 is likely at 20 N, not shown at 50 N, and not met at 200 N.** This is push by the cut only; rail straightness, squareness and heat come on top (`docs/v6-part-a-checks.md`, A6 part 2). Script: `python -X utf8 tools/twin/tool_deflection.py`. Calculated, nothing measured.

Movement at the tool tip in µm, stiffest to softest guess, over all Z heights, 6 mm carbide mill 25 out of the nut:

| Force | X | Y | Z | Without the tool's own bending: X | Y | Z |
|---|---|---|---|---|---|---|
| 20 N | 6 to 17 | 6 to 20 | 2 to 5 | 3 to 10 | 3 to 13 | 2 to 5 |
| 50 N | 15 to 42 | 15 to 49 | 4 to 12 | 8 to 25 | 9 to 33 | 4 to 12 |
| 200 N | 60 to 168 | 62 to 198 | 17 to 47 | 33 to 102 | 34 to 131 | 17 to 46 |

These are higher than A6 (X 25 to 46, Y 23 to 76) because A6 had no tool, spindle, tram plate, clamp, nuts or screw bearings.

## What moves most (µm at 200 N, mean of three heights)

| Rank | Part | X | Y | Z | What helps |
|---|---|---|---|---|---|
| 1 | The tool itself | 27 to 67 | 27 to 67 | under 1 | Shortest stick-out (20 instead of 25 halves it), or a thicker tool |
| 2 | Tram plate bending, 12 mm 6061 | 0 | **6 to 50** | 1 to 6 | 20 mm is 4.6 times stiffer (thickness cubed), but moves the spindle 8 forward |
| 3 | Z plate, rails, X roller | 4 to 13 | 8 to 16 | 3 to 6 | Already changed to 15 mm steel (D-457) |
| 4 | Spindle shaft and bearings | 7 to 21 | 7 to 21 | 2 to 7 | Fixed by the spindle bought |
| 5 | Z blocks | 6 to 11 | 6 to 11 | 1 to 2 | Further apart than 64; costs Z travel |
| 6 | X blocks | 6 to 12 | 1 | 1 | Preload ZA, as ordered |
| 7 | Collet, holder, taper | 2 to 10 | 2 to 10 | 1 to 4 | Assumed |

Rest, each 6 or less: beam, beam joints, screws, nuts, screw bearings, clamp screws, Y blocks, Y tubes, Y rollers (script, part B, with each part's stiffness, share and source).

**Tram plate:** the low figure needs the clamp's foot to sit flat and hold the plate straight. The high one is the plate held only at the four screws. So check the foot is flat, or consider a thicker plate before `M12` is ordered.

## Speeds to avoid (spindle 6,000 to 24,000 rpm, `S01`, `S02`)

| What rings | Frequency | 1x, or 1 edge | 2 edges | 3 edges | 4 edges |
|---|---|---|---|---|---|
| Gantry on its screws and blocks | 75 to 170 Hz | 6,000 to 10,200 | none | none | none |
| Spindle head swinging in X | 270 to 430 Hz | 16,200 to 24,000 | 8,100 to 12,800 | 6,000 to 8,500 | 6,000 to 6,400 |

The bands are wide because the joints are unknown; a real machine has narrow peaks inside them. Y has weaker modes at 190 to 460 Hz, in much the same bands. With 3 edges, 9,500 rpm and up clears all of these; a weak mode at 630 to 670 Hz is left (12,600 to 13,400 rpm). Damping is taken as 1 to 2 % (measured on a gantry mill, [Turin thesis](https://webthesis.biblio.polito.it/34328/1/tesi.pdf), section 4), so exactly on a peak that mode moves 25 to 50 times as far as under a still force. These are not chatter limits.

## Inputs and sources
- **Blocks:** HG15C 196 to 365, HG20C 232 to 460 N/µm ([HIWIN catalogue](https://www.narvija.com/wp-content/uploads/2025/07/HIWIN-CATALOGUE-LINEAR-GUIDEWAYS.pdf), stiffness table). LiMo's are assumed equal.
- **Spindle:** 2 x 7006 and 1 x 7004, 7.8 kg (`cad/vendor/drawings/jianken_jgl80_2.2r24_drawing.pdf`). Pair stiffness along the axis: NSK [7006C](https://docs.rs-online.com/d63a/A700000014903649.pdf) and [catalogue e1254](https://www.nsk.com/content/dam/nsk/common/catalogs/ctrgPdf/bearings/e1254.pdf). Sideways from contact angle (own sum). **Assumed:** Jianken's preload, bearing places, shaft 30 to 38.
- **Screw bearings:** NSK 7000A 44 to 94, 7001A 48 to 104 N/µm (same catalogue, read from its text). **Assumed** that LiMo's mounts hold this type.
- **Nuts:** 26 and 32 kgf/µm ([size table](https://www.1obc.com/AllFiles/UploadPartPdf/faafa495-fe21-45bb-87c2-5c354bec1123.pdf)), lowered by [THK's rule](https://www.thk.com/jp/en/products/ball_screw/selection/0011/). **Assumed:** double nut 157 to 628 N/µm.
- **Tool:** 600 GPa, core 80 % ([calculator page](https://cnchub.theindustrialmaker.com/tools/tool-deflection-calculator)); stick-out 25 **assumed**.
- **Z plate and roller:** `tools/v6_z_stiffness.py`, 15 mm steel, glued to screws only. **Beam:** `tools/v5_beam.py`. **Beam joints:** 1e9 to 1e10 N mm/rad, **assumed**, as A6.
- **Screwed joints:** screw alone, up to screw plus clamped cone (Shigley's formula, from memory). Positions from the tram plate STEP.
- **Masses:** 61 kg moving, from volumes and `cad/v6/v61_boxes_2026-12-25.json`; motors, mounts and small parts estimated.
- **Left out:** base, bench, fixture plate and vise; clamp casting flex; motor and coupling twist; screw play; the tool's own ringing. The real movement can so be higher.

## Checks done
- Beam at 200 N: 0.3, 1.5, 2.6 µm at the top of travel, the same as A6 (same formulas). `docs/knowledge/07-engineering.md` gives 2.4 to 3.2 in Y because it takes the lowest nose.
- Whole gantry on the two Y screws by hand, √(k/m)/2π: 130.7 Hz; model with all else rigid: 130.7 Hz.
- The modes add up to the still movement, so none is missing.

## Test on the finished machine
1. **Pull:** motors on, dial gauge (0.001 if possible) on the table touching a 10 mm steel pin 25 out of the nut. Pull with a luggage scale: 5, 10, then 20 kg (49, 98, 196 N), in X and Y, at top and bottom of Z. Expect 33 to 102 in X and 34 to 131 in Y at 20 kg, plus the pin's own bending of about 10. Then put the gauge on the clamp, tram plate and Z plate in turn: the jump between two shows the soft part.
2. **Tap:** phone firmly taped to the clamp, vibration app at its fastest rate, tap the holder with a plastic mallet in X, then Y. Look for peaks at 75 to 170 and 270 to 430 Hz. Many phones sample too slowly to see above about 200 Hz: check the app's rate, or record the sound as well. Avoid 60 x peak / number of edges.
