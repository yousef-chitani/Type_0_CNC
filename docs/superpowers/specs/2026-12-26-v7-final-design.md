# Final v7: v7C, stiffened

**State: proposed, not approved by the owner. Nothing drawn, nothing ordered.** Claude and Gemini agree on it (26 Dec 2026).
Owner's task: the best of v7C and v7G, most performance inside £5,500. How it was compared: `docs/v7-compare.md`.

## 1. In short
- **v7C as drawn, with stiffer rollers and a better placed Z axis.** Everything else of v7C stays: bed, 14-tool sliding rack, 7I76EU, 4 Nm motors, bench, enclosure (`2026-12-26-v7c-design.md`).
- **The tool moves 19 % less than in v7C at the same force, 22 % less if the thicker tram plate fits.** Calculated, not measured. v6.1 was 3 % better than v7C, so this also beats v6.1, by about 17 to 20 %.
- **Price: @@TOTAL@@.**
- From v7G come the closed rollers and the wider Z blocks on 400 rails. Both had to be changed to fit.

## 2. What changes against v7C
mm; Z heights are those of the model, head at the top of its travel. Fixture plate top is Z 165.

| # | Part | v7C | Final v7 | Gain, µm |
|---|---|---|---|---:|
| 1 | Y rollers | open tube 80 x 80 x 4, 165 long | tube 153 long, a 6 mm steel plate 78 x 80 on each end, held by 4 M6 rods through the tube. Still 165 outside | 5.8 |
| 2 | X roller | open tube 120 x 80 x 5, 171 long | tube 159 long, 2 plates 120 x 78 x 6, 4 M6 rods. Still 171 outside | 1.3 to 1.6 |
| 3 | Z rails and blocks | rails 350, blocks 64 apart | rails 400 (Z 272.3 to 672.3), blocks 80 apart (Z 525 and 605) | 6.1 with rows 4 and 5 |
| 4 | Clamp on the spindle | 74 above the nose | 63.5 above the nose (Jianken allows 42 to 162, D-213); printed coolant ring 72 tall becomes 61.5 | 2.3 of the 6.1 |
| 5 | Height of the head | nose 29 to 249 above the fixture plate | **nose 46 to 266**, travel still 220; the tram plate sits 6.5 higher over the roller | makes room for row 3 |
| 6 | Tram plate | 130 x 12 bar | 130 x 15 bar, **only if** the rack's front stops can be 3 shorter (stroke 158.3); if not, 12 | 2.1 |
| 7 | Three far-end screw risers (BF12) | printed | sawn from the 60 x 30 bar | not in the model |
| 8 | Z screw | set with BK10 and BF10, which nothing in the model uses | screw, nut and aluminium nut housing only; the HM10-60 mount is the bearing | none, saves £9.02 |

Stay where they are: Z plate (390 long), Z motor, HM10-60 mount, Z screw, Z sensor. In the tram plate the screw nut's holes and the slot move 6.5 down, the two tram blocks 7 up.

**Why the lowest 17 of the old range is no loss:** the tool holder's nut ends about 40 below the nose, so a nose below 46 only helps beside the plate, not on it. At the top 17 are gained.
**It is still a change of a listed requirement** (`docs/requirements.md`: nose 29 to 249), so the owner must agree.

## 3. Stiffness
`python -X utf8 tools/twin/v7_final.py`. Movement at the tool at 200 N without the cutter, µm: mean of six cases (range).

| | X | Y | Z | Mean of X and Y | Against v7C |
|---|---|---|---|---:|---:|
| v6.1 | 64 (33 to 102) | 71 (37 to 107) | 30 | 67.7 | -3 % |
| v7C | 73 (42 to 110) | 67 (35 to 97) | 30 | 70.0 | |
| v7C, both rollers closed | 61 (31 to 97) | 65 (35 to 95) | 28 | 62.6 | -11 % |
| **Final v7, tram plate 12** | 55 (28 to 88) | 58 (32 to 83) | 28 | **56.5** | **-19 %** |
| **Final v7, tram plate 15** | 55 (28 to 88) | 54 (29 to 78) | 27 | **54.4** | **-22 %** |
| v7G as its plan wants it | 55 | 55 | 26 | 54.8 | -22 % |
| v7G as its script draws it | 58 | 80 | 29 | 68.7 | -2 % |

- v7G's script has the blocks 523 and 623 against the clamp, too high: the tram plate then bends far more. How much depends on its slot, which was taken as deep as ours; with no slot it would be about -16 %.
- What limits the machine now: the 6 mm cutter itself (47 µm, left out above), then spindle bearings and shaft, holder, X screw. None of these can be bought better inside the budget.
- Weak points of the model: rods through the tubes taken as a tenth of the ideal when soft (assumed); tram plate as a beam with a slot; nothing measured.

## 4. Matrix
`python -X utf8 tools/v7_matrix.py`. Weights agreed by both; scores 0 to 10, mean of Claude's and Gemini's; stiffness from the model.

| Criterion | Weight | v7C | v7G | Final, 14 sliding | Final, 10 fixed, open |
|---|---:|---:|---:|---:|---:|
| Stiffness at the tool | 20 | 4.4 | 6.4 | 8.1 | 8.1 |
| Accuracy and tram | 15 | 6.0 | 7.0 | 6.5 | 6.2 |
| Tools | 10 | 8.0 | 3.5 | 8.5 | 5.0 |
| Drive force and speed | 6 | 7.5 | 6.0 | 7.5 | 7.5 |
| Damping and ringing | 8 | 6.5 | 7.0 | 6.5 | 6.5 |
| Sureness of price | 12.5 | 8.0 | 4.0 | 7.2 | 8.2 |
| How proven | 9 | 8.0 | 2.5 | 6.8 | 5.5 |
| Building at home | 7.5 | 6.0 | 6.5 | 5.8 | 6.0 |
| Cleaning and servicing | 6 | 5.0 | 7.5 | 5.5 | 5.8 |
| Safety and electronics | 6 | 8.0 | 5.5 | 8.0 | 8.0 |
| **Total** | **100** | **6.50** | **5.60** | **7.16** | **6.82** |

It wins with either side's scores alone. With each weight varied by up to half at random it wins every time; with the scores varied by 1.5 as well, 74 % (10 fixed: 20 %, v7C: 6 %); with any weights at all, 69 %.

## 5. Tools: 14 sliding or 10 fixed (owner's choice)
**Both sides advise the 14.** v7G's fixed rack was approved with a lid that opens by itself. **That lid cannot open:** with the spindle on a tool, the Z carriage fills Y 480 to 550 from Z 278 up, and the open lid stands at Y 495. Hinged at the front it blocks the spindle.
So the choice is really 14 tools, covered, or 10 tools open to chips and coolant, for @@FIXED@@ less.
A lid that slides back would clear on paper (Gemini: 6 over the pull studs, 12 under the rails) but needs rails and springs, about £20 to £35 (its guess), and is not drawn.

## 6. Money
@@MONEY@@

## 7. Fit, checked by size
Boxes of all 1,932 visible bodies of `Type_0_v7C`, read from Fusion on 26 Dec 2026 without changing it, against the new parts. Not a solid check: CAD must repeat it.

| What | Room |
|---|---|
| Lower rail ends over the parked rack's cover (Z 268) | 4.3 |
| Lower rail ends over the vise (Z 256) and the pull studs (Z 258) | 16 and 14 |
| Lower block past the rail end at the bottom of travel | none: 2.0 left, as in v6.1 |
| Nose below the tool pick-up height at the bottom of travel | 2.6 |
| Lower block screws (M4, head 8) to the clamp's M6 | 3.5 of steel between them |
| Top row of block screws to the tram plate's edge | only 1.8: move the plate's outline 1.5 up |
| Rear end plate to the BF12 riser | 1.0, as today. The tubes must be filed to 153: K I Metals cuts to 2 to 3 mm |
| Rod nuts at the front end of Y travel to the BK12 riser | 3.3 past its end, and higher than it |
| X rods' nuts to the enclosure rail at X -325 | **touch if the rods sit above Z 512:** put them at Z 472 and 508 |
| Y rods beside the nut housing and the M6 heads | 2.5 and 2 at Z 245. **On the home sensor's side the rod must go to about Z 275,** its screws come through the wall |
| Head's tail to the roof | 112; the motor does not move |

Order of building: nut and screw into the roller, bolt the nut, then slide the front plate over the screw's end.

## 8. To be proved in CAD, before any steel is ordered
1. All of section 7 with solids, over the whole travel, and the spindle on all 14 tools with the head 17 higher.
2. Tram plate 15: rack stroke 158.3, front row tools of more than 48 below the nose then at most Ø30, not Ø36 (D-435); doors, bellows, coolant ring 3 further forward. If one fails: 12 thick.
3. Coolant ring 61.5 tall: its nozzles and its clamping band still fit.
4. LiMo: the 1204 nut fits the DSG1204 housing (inside 22), and the screw comes with the same end machining as in the set.
5. Everything still open for v7C (its section 7) stays open.

## 9. Not taken, and why
| Idea | Why not |
|---|---|
| v7G's flush bed | 1.3 µm better, not drawn, 16 cleats and 64 bolts more. Both agree |
| v7G's coolant pan, £43 | Most of the gain for about £5: slope strips under the PVC floor so that the machine stands level, printed collars round the four risers |
| Wipers instead of bellows | No part, no price, chips reach the front rails. Gemini withdrew it |
| Brace behind the Z plate | 0.5 µm once the X roller is closed |
| Blocks 100 apart | The lower blocks' screws land on the clamp's screws, or the rails hit the rack cover. 90 apart is no better |
| 1605 screw on Z, £37 | 1.8 µm in Z only |
| Plate behind the beam | The beam moves 0.5 to 2.7 µm in all |
| Mesa 7I96S | No input left; the 7I76EU is the board tested in simulation |
| Laser-cut plates | Dearer than sawn bar: £140 to £220 by Gemini's own later guess |

## 10. Gemini's last word
"AGREE with final-14 as the final v7", if these pass: 153 long tubes against the cutting tolerance, the lower rods beside the housing, the coolant ring's nozzles, the moved nut holes, the 15 mm plate against doors, bellows and stroke; BF12 risers in the price; C7 screws kept as the last reserve. All are in sections 6 to 8. No open objection.
Two of its figures rest on a slip in Claude's message (tram plate 17 higher; it is 6.5) and on v7G's shorter coolant ring (25, ours is 72): corrected above.
