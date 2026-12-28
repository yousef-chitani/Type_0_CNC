# Final v7: v7C, stiffened

**State: approved by the owner with 14 sliding tools (26 Dec 2026, D-559). Drawn in `Type_0_v7C`, all checks pass (D-560, D-561); nothing ordered.**
**What is drawn differs: sections 11 and 12. Where sections disagree, the later one is right: 13, 12, then 11.**
Owner's task: the best of v7C and v7G, most performance inside £5,500. How it was compared: `docs/v7-compare.md`.

## 1. In short
- **v7C as drawn, with stiffer rollers and a better placed Z axis.** Everything else of v7C stays: bed, 14-tool sliding rack, 7I76EU, 4 Nm motors, bench, enclosure (`2026-12-26-v7c-design.md`).
- **The tool moves 19 % less than in v7C at the same force, 22 % less if the thicker tram plate fits.** Calculated, not measured. v6.1 was 3 % better than v7C, so this also beats v6.1, by about 17 to 20 %.
- **Price: £5,499.03,** £0.97 under the limit. That is no reserve: see section 6.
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
| 7 | Enclosure doors | 6 mm polycarbonate | 4 mm, as v7G | none, saves £14.62 |
| 8 | Three far-end screw risers (BF12) | printed | sawn from the 60 x 30 bar | not in the model |
| 9 | Z screw | set with BK10 and BF10, which nothing in the model uses | screw, nut and aluminium nut housing only; the HM10-60 mount is the bearing | none, saves £9.02 |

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

## 5. Tools: 14 sliding (the owner's choice, 26 Dec 2026), not 10 fixed
**Both sides advise the 14.** v7G's fixed rack was approved with a lid that opens by itself. **That lid cannot open:** with the spindle on a tool, the Z carriage fills Y 480 to 550 from Z 278 up, and the open lid stands at Y 495. Hinged at the front it blocks the spindle.
So the choice is really 14 tools, covered, or 10 tools open to chips and coolant, for about £82 less (£50 of that sum is Gemini's guess).
A lid that slides back would clear on paper (Gemini: 6 over the pull studs, 12 under the rails) but needs rails and springs, about £20 to £35 (its guess), and is not drawn.

## 6. Money
`python -X utf8 tools/v7_options.py` tries every set of options under £5,500. All its best sets hold the roller plates, the Z rails and the thicker tram plate.
Its first pick also swaps the quiet compressor for the Einhell (£39 less) and buys the steel risers, the brace and a plate behind the beam: worth 0.02 of a point in 10 more, on judged figures.
**Not taken:** the Einhell's flow at 6 bar and restart pressure are not stated, and releasing a tool depends on them. Prices inc VAT, 26 Dec 2026.

| | £ | Source |
|---|---:|---|
| v7C (D-558) | 5,501.58 | `tools/v7c_budget.py` at commit 02adf58; now it gives the final v7, 5,499.02 (rounding) |
| 4 end plates for the Y rollers, tubes 12 shorter | +4.06 | K I Metals, 80 x 6 flat £9.27 a metre ex VAT, one strip, one cut; the owner saws it |
| 2 end plates for the X roller, tube 12 shorter | +3.32 | the same |
| 3 m of M6 rod, nuts, washers | +9.95 | Toolstation [2.19 each](https://www.toolstation.com/x/p56775), 1.19, 2.19, in stock |
| Z rails 400, not 350 | +0.96 | [LiMo](https://limobearing.com/linear-guide-set-hgh15-20-25-30) $33.80 against $32.43 |
| Tram plate 130 x 15, not 12 | +1.31 | K I Metals, £37.64 a metre against 30.13 |
| Z screw [without bearing supports](https://limobearing.com/sfu1204-1605-1610-2005-2505-ground-c5-ball-screw) $54.89, with [housing](https://limobearing.com/aluminum-ball-screw-housing) $3.69 on offer, not the set at $71.39 | -9.02 | LiMo, live; £6.42 if the offer ends |
| Two doors 776 x 323 in 4 mm, not 6 | -14.62 | [Simply Plastics](https://www.simplyplastics.com/catalog/sheet/polycarbonate-sheet/clear-polycarbonate-sheet/c-24/c-90/p-256), 19.43 against 26.74 each, read in the browser |
| Three BF12 risers in steel | +8.04 | design of v7C, section 6 |
| Mini PC memory, 4 GB: [Hynix DDR4](https://www.amazon.co.uk/dp/B09B2L1KTV), not the Crucial at 31.55 | -6.55 | Amazon UK £25.00, curl, 15 left; no word of second-hand on the page; free delivery on a first order or over £35 |
| **Final v7, 14 sliding tools** | **5,499.03** | |
| With 10 fixed tools, open | about 5,417 | |

- LiMo at 10 % off and $1 = £0.782, as in v7C's list. Slope strips and riser collars are printed or cut from scrap: £0.
- If the memory goes back up, the BF12 risers are the first thing to print instead.
- Looked for and not found cheaper, new: disk, 200 mm level, 6 mm collets (Antigravity, 26 Dec 2026).
- **The risks of v7C stay:** up to £196 more (compressor 99, motor VAT 46, delivery 42, Z motor 9), and £351 of the list stands on lines with an estimate. The answer is v7C's rule (D-550): buy the ball screws last; if the total then passes £5,500, take the rolled C7 ones, £209 less, with a looser lead.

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

**Done, 26 Dec 2026: 1 to 3, results in section 11. 4 and 5 are open.**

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

## 11. As drawn (D-560)
**Section 12 is newer (D-561): roller ends, front cylinder mounts, front row tools, fixture plate, price.**

`Type_0_v7C` version 14. `python -X utf8 tools/v7c_check.py` passes all 14 checks, on solids.

| # | Design | Drawn | Why |
|---|---|---|---|
| 4 | clamp 10.5 lower on the spindle, coolant ring 61.5 tall | **clamp and 72 tall ring stay where v7C has them** | Lower, the ring's band is at Z 261.9 with the spindle on a tool, and the rack cover's front edge is at Z 268: they meet at all 7 rear tools. As drawn 4.4 clear |
| 5 | head 17 up, nose 46 to 266 | **head 6.5 up, nose 35.5 to 255.5,** travel still 220 | follows from row 4 |
| 2 | X end plates 120 x 78 | 120 x 80, the bar's own width, 1 higher (Z 461 to 541) | one cut less a plate, same room to the blocks |
| - | tram blocks 7 up | at Z 582, just over the clamp | 7 up, their M6 x 30 would not reach the clamp |
| 6 | stroke 158.3 if it fits | **15 mm plate and 158.3 fit** | see below |

- **Stiffness, calculated: 56.5 µm, 19 % less than v7C,** not 22 %: the lower clamp was worth the other 3 %.
- **Rack stop:** the pocket in the two front cylinder mounts is 3 deeper and their M5 go from Y 332.5 to 331. That leaves 2.25 of plastic on each side of the hole. It is pressed, not bent; print these two solid.
- **All 14 tools:** the whole machine that moves with the spindle against rack, cover and the other holders, in 84 positions: clear. The rear row leaves its forks with 1.28 of Y travel left. On a tool the nose is at Z 213.4, with 13.1 of Z travel left below.
- **Front row:** a tool that hangs more than 48 below the nose may be Ø30, not Ø36 (D-435).
- **Travel 452 x 452 x 220:** 162 pairs of parts come close and are clear on solids. 28 pairs meet as they did in v6.1: tool holder or coolant ring down onto the parked rack, its cover and cylinder mounts, or the front tub wall. LinuxCNC's limits must prevent that.
- **Rods as drawn:** Y at Z 290, below at 275 on the home sensor's side and 245 on the other; X at Z 472 and 508.
- Room below the lower rail ends and the vise is as in section 7. If the 15 mm bar must go: `TT = 12` in `tools/fusion/v7c_lib.py`, then `build` again.

## 12. After the owner looked at it (D-561)
`Type_0_v7C` version 15. `python -X utf8 tools/v7c_check.py` passes all 15 checks. The owner asked for three things: PrintNC's printed end caps instead of the steel plates, thicker front rack cylinder mounts, and every final part visible.

| What | Section 11 | Now | Why |
|---|---|---|---|
| Y roller ends | 4 steel plates, tubes 153 | **4 printed caps, tubes 150,** same 8 rods M6 x 180 | the owner's choice; the cap is 7.5 thick outside the tube, the plate was 6 |
| X roller ends | 2 steel plates, 4 rods, tube 159 | **2 printed caps pressed in, tube 163,** no rods | PrintNC's X cap is made to press in; 4 outside |
| Front rack cylinder mounts | 2.25 of plastic beside the screws, heads break out at the front edge | **3.75 beside the screws, at least 3 round the heads** | they looked thin to the owner, and were |
| Fixture plate | 450 x 280 x 25 | **450 x 277 x 25,** 3 off the rear edge, no hole lost | room for the thicker mounts |
| Rack risers | 360 long | 363 | they reach to the plate's new edge |
| Work area 400 x 250 | Y 60 to 310 | **Y 55 to 305** | the mounts' lip starts at Y 321.4 and the tool holder is Ø30 |
| Front row tools hanging more than 48 below the nose | at most Ø30 | **at most Ø36,** as in D-435 | follows from the new mounts |
| Front doors | drawn 6 thick | drawn 4 thick, as bought | the drawing was behind the price list |

- **PrintNC's caps, changed** (`tools/fusion/v7c_caps.py`, from its V4.0.33 file). Y, "Y 1610 Fill Plate": plug 71 wide for our 4 mm wall, its six M5 holes filled, six M6 holes for our rods, room for screw heads and nuts. One part does for all four ends, so two of its holes stay empty on each. X, "XGantry Endcap": a slot for the ball screw, left and right mirrored.
- **Print:** `cad/v7c/print/` as STL and STEP: `roller_cap_y` four times, `roller_cap_x_left` and `roller_cap_x_right` once each. About 460 g of PETG if solid.
- **Stiffness, calculated: 61.5 µm, 12 % less than v7C** (section 3's method). With steel plates it was 56.5 and 19 %; v6.1 is 67.7. If the Y rods work loose: 64.5 and 8 %. How well rods hold printed caps is assumed, not known. PETG creeps, so retighten the rods after the first weeks and look at them now and then.
- **Money: £5,488.39,** £10.63 less than before and £11.61 under the limit. The fixture plate is still priced at 280; 277 was not asked.
- **Visible:** 2,006 parts of the final design; 556 replaced ones stay hidden (`tools/fusion/v7c_show.py`, check `shown`).
- **For LinuxCNC's limits:** in the two rear corners of the work area the last 1.7 mm of Z would put the nose on the rack cover's four front M3 screws (8.2 in v6.1). Everywhere else the work area is free down to the lowest nose. The 28 pairs of section 11 stay.
- **Not proved:** the caps in print, their hold on the rods, anything measured.

## 13. Clean numbers and the bolted joints (D-562, 28 Dec 2026)
- **Nose 35 to 255** above the plate, travel 220. Nothing moves in the model: it stands 0.5 over the top limit, at 255.5.
- **Fixture plate 450 x 275 x 25**, Y 47 to 322. Holes are at least 8 from every edge. Price still that of 280.
- **Behind Y 290 the nose goes no lower than 38.** At 35 the coolant ring touches the rack cover's four front M3 heads (4 mm3 each). Tested on solids: free to 35 in front of Y 290, to 38 behind.
- **Bolted joints** (`tools/twin/v7_joints.py`, calculated, not measured): **62.1 µm** at 200 N, against 61.5 with the old assumptions; 65.1 if the Y caps' rods work loose. v6.1 is 67.7 and v7C 70.0, both still on the old assumptions, so the gains (8 and 11 %) are a little flattered.
- Softest joint: beam on the Y rollers, nose pitching: up to 16 µm in Z at 200 N in the soft limit. The braces halve it: do not leave them out. The bed gives up to 11 in Y and 5 in Z.
- Nothing slips or gaps at 200 N, nor at 1,000 N.
- **End cap rods:** about 1 Nm on each nut, no more: 800 N a rod is 10 N/mm2 under a 12 mm washer on PETG (creep limit assumed). Wider washers would allow more.
