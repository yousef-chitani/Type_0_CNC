# v7C against v7G: towards one final v7

Owner, 26 Dec 2026: work with Gemini, compare v7G with v7C in a weighted matrix and other tools, and end with one v7 with the most performance inside £5,500.
**State (26 Dec 2026): finished on both sides. Claude and Gemini agree on one design, `docs/superpowers/specs/2026-12-26-v7-final-design.md`. The owner approved it with 14 sliding tools (D-559).** This file is the record of how it was found; the design holds the final figures.
**Corrected since:** the mix below (blocks at 509 and 609, rails down to Z 254) does not fit, and v7G's own script does not reach its 22 %. See "Round 2 and 3".

## Same basis first
Prices: `python -X utf8 tools/v7_compare.py`.

| | v7C | v7G |
|---|---|---|
| Price list | £5,501.58 | £5,305.38 (its plan also says £5,263.38) |
| Of that, estimates | £351 on lines with an estimate in them | £2,033 on lines marked EST, frame and motion lines among them |
| Drawn in Fusion | whole machine, version 11, all checks pass | scripts written, not committed; state in Fusion not known |
| Tools in the rack | 14, sliding, two air cylinders | 10, fixed, no cylinders; 8 holders bought |
| Z axis | 350 rails, 1204 screw | 400 rails, blocks 100 apart, 1605 screw |
| Motors | 4 Nm | 3 Nm |
| Controller | Mesa 7I76EU | Mesa 7I96S, all 11 inputs used |

**The real price gap is smaller than £196.** v7G has no line for the exchange rate (£39 in v7C) or unlisted deliveries (£20), and its steel line looks about £60 low (two of its prices guessed by me). My guess: nearer £80. Its laser plates (£105) are not checked.

## Found so far
Calculated by hand or read in the files; nothing measured.

1. **v7C's Y rollers are too soft sideways.** Open 80 x 80 x 4 tubes, 165 long: about 7 to 10 N/µm each, so 200 N in X moves the pair 10 to 14 µm before the braces help. v7G closes its rollers with bolted 6 mm end plates. Take that into v7C whatever else is chosen. To check: the ball nut's way through the front plate, and the brace.
2. **v7G's "41 % stiffer" is too high.** Its v6.1 figure uses the old tram plate bending (6 to 50 µm), its own uses the corrected kind. Against the corrected v6.1 (8 to 25) I get about 27 % for the machine alone in Y at 200 N. Some of its other inputs are judgement, not calculation. Both v7s have a 12 mm steel tram plate, so that part is no difference between them.
3. **v7G's Z blocks 100 apart on 400 rails are its best idea.** A small extra on LiMo by its own estimate. It needs 50 more height in the Z plate and has not been tried in v7C's model.
4. **v7G's fixed rack is tight in height.** Holder nut at Z 175, cross-member top at Z 145 below it: under 30 for the tool. Its closed lid passes 9 below the X roller bracket.
5. **Neither bed is in v7G's stiffness model.** v7C's bed adds 2 to 11 µm in Y at 200 N (`tools/v7c_bed.py`).

## Claude's own weights and scores (written 26 Dec 2026, before Gemini's reply was opened)
Scores 0 to 10, each version **as it stands today**; 5 = as good as v6.1 on that line. Judgement, except where a number is named.

| Criterion | Weight | v7C | v7G | Why |
|---|---:|---:|---:|---|
| Stiffness at the tool | 22 | 4 | 7 | C: open Y rollers, 7 to 10 N/µm sideways. G: closed rollers, Z blocks 100 apart; its gain is smaller than claimed |
| Accuracy and tram | 14 | 6 | 6 | Same screws, rails, steel tram plate. C has no straightedge; G has £100 for rail seats but a laser-cut, not flat, Z plate |
| Tools: number, length, reliable change | 12 | 8 | 3 | 14 with a tested stroke, against 10 with under 30 mm for the tool as written |
| Drive force and speed | 5 | 7 | 6 | 4 against 3 Nm on the same screws; both far above the cutting load |
| Damping and ringing | 8 | 5 | 6 | Sand in both beds; G also in the gantry |
| Sureness of price | 12 | 8 | 4 | £351 against £2,033 on estimated lines |
| How proven | 8 | 8 | 3 | Drawn and checked against scripts not yet run |
| Building at home | 8 | 6 | 7 | C saws and drills its plates; G has them laser cut, but 16 cleats and 64 bolts more |
| Cleaning and servicing | 5 | 6 | 7 | C has two cylinders and a sealed floor with four risers through it; G has a pan and nothing that moves in the wet but a lid |
| Safety and electronics | 6 | 8 | 5 | 7I76EU is the board tested in simulation; 7I96S has no input left and joins signals in series |
| **Total out of 10** | **100** | **6.29** | **5.45** | |

My guess at the mix before any calculation: v7C's bed, rack, controller, price list; v7G's closed rollers and Z blocks 100 apart on 400 rails.

## Gemini's reply, round 1 (26 Dec 2026), in short
Full text: `node C:/Users/FQN/claude-antigravity/ask.mjs --wait 20261226212028-30dfb7`; conversation `4be2d8d2-5733-4991-9003-d300ee7d55ed`. **It also puts v7C ahead: 69.0 % against 61.6 %** (mine: 62.9 against 54.5).

| Criterion | Weight, Claude | Weight, Gemini | Middle | Gemini v7C (of 5) | Gemini v7G (of 5) |
|---|---:|---:|---:|---:|---:|
| Stiffness at the tool | 22 | 18 | 20 | 3 | 4 |
| Accuracy and tram | 14 | 16 | 15 | 3 | 4 |
| Tools | 12 | 8 | 10 | 4 | 2 |
| Drive force and speed | 5 | 7 | 6 | 4 | 3 |
| Damping and ringing | 8 | 8 | 8 | 4 | 4 |
| Sureness of price | 12 | 13 | 12.5 | 4 | 2 |
| How proven | 8 | 10 | 9 | 4 | 1 |
| Building at home | 8 | 7 | 7.5 | 3 | 3 |
| Cleaning and servicing | 5 | 7 | 6 | 2 | 4 |
| Safety and electronics | 6 | 6 | 6 | 4 | 3 |

**Its choice per subsystem, £ against v7C** (R = read, G = its guess):
- **Agreed by both:** v7C's motors, 7I76EU, ply bench, own-drilled plates, price list; end plates on the Y rollers (+15 G) and X roller (+10 G); 400 Z rails with blocks 100 apart (+12 G); steel far-end risers (+8.04 R).
- **Open:** v7G's flush bed (+4); v7G's pan and three feet (+43 G); fixed 10-tool rack, moved clear of the cross-member (-82, its £50 is G); wipers instead of bellows (-16 G).
- Its total for all of that: £5,496.31. With the 7I96S (-110, an estimate) it would add a steel back plate, the straightedge and a 1605 screw on Z: £5,498.28.

**It confirms:** v7G is about 27 % stiffer in Y than the corrected v6.1, not 41 %; £2,230 of v7G's list is not a live price; its steel is £58 to £77 too low; its laser plates are nearer £140 to £220 than £105; no result of its Fusion check is saved.

## One stiffness model
`python -X utf8 tools/twin/v7_stiffness.py` (solid part: add `solid`, under a minute). It gives v6.1's figures from `tool_deflection.py` exactly. Calculated, not measured.
Movement at the tool at 200 N without the cutter itself, µm; stiffest to softest, and the mean of six cases:

| | X | Y | Z | Mean of X and Y, against v7C |
|---|---|---|---|---|
| v6.1 | 33 to 102 (64) | 37 to 107 (71) | 17 to 43 (30) | 67.7, 3 % less |
| v7C | 42 to 110 (73) | 35 to 97 (67) | 18 to 43 (30) | **70.0** |
| v7G | 27 to 89 (55) | 29 to 80 (55) | 14 to 38 (26) | **54.8, 22 % less** |
| v7C + closed Y rollers only | 32 to 97 (61) | 35 to 97 (67) | 18 to 43 (30) | 64.2, 8 % less |
| **Mix, bed of v7C** | 27 to 88 (54) | 30 to 84 (56) | 14 to 39 (27) | **55.1, 21 % less** |
| Mix, bed of v7G | 27 to 88 (54) | 29 to 79 (53) | 14 to 38 (26) | 53.8, 23 % less |

Mix = v7C with end plates on Y and X rollers, Z blocks 100 apart, and a brace behind the Z plate.

What it shows:
1. **Closing the Y rollers is the best single step:** 12.3 µm in X becomes 0.6.
2. **The Z blocks must spread both ways from the clamp** (centres 509 and 609 at the top of travel). Raising only the upper one gains nothing: the tram plate then bends twice as much (16.4 against 7.6). So the rails and Z plate reach **20 lower** (to Z 254) and 30 higher. To check: the plate's bottom over the work and vise.
3. **v7G's X end plates do not brace its Z plate as its plan says:** they stand at X ±85, the Z plate ends at ±62.5. My brace does reach: two pieces of angle 80 x 60 x 6, 60 long, behind the Z plate on top of the roller. To check: the Z sensor and motor mount there.
4. **The bed hardly matters:** v7G's is 1.3 µm better in the mean. Choose it on cleaning, price and proof.
5. A 1605 screw on Z gains only 1.8 µm, in Z alone. Not worth £37.

Weak points of the model: end plates on rods taken as a tenth of the ideal when soft (assumed); the tram plate for other block places is scaled by beam theory; the tubes' sideways give is the same for all, while Gemini takes half for v7G without a calculation.

## Round 2 and 3 with Gemini (26 Dec 2026)
Full text: `node C:/Users/FQN/claude-antigravity/ask.mjs --wait <id>`, ids `20261226213727-9ccb99` and round 3 right after it, same conversation.
- **Weights:** the middle column above, agreed.
- **Agreed at once:** v7C's bed; bellows, not wipers (Gemini had no part and no price); blocks spread both ways; v7G's end plates do not brace its Z plate.
- **What did not fit in the mix,** found by both: rails down to Z 254 hit the parked rack's cover (Z 268), pass 4 over the pull studs and 2 under the top of the vise. And the lower blocks' M4 screws land on the clamp's M6 (Claude, from the hole lists).
- **The way out:** the head rides 17 higher, the clamp sits 10.5 lower on the spindle, blocks 80 apart. Same stiffness within 2 µm, nothing in the way. The brace is then worth 0.5 µm only: dropped.
- **v7G's flip lid cannot open** with the Z carriage above the rack: the lid stands at Y 495, the carriage fills Y 480 to 550. Gemini agrees. So 10 fixed tools would stand open. Gemini's pick changed from 10 to 14.
- **v7G as its own script draws it** has the blocks at 523 and 623 against the clamp: 2 to 16 % better than v7C, not 22 %.
- **Tools made for this:** `tools/twin/v7_final.py` (stiffness), `tools/v7_matrix.py` (matrix, random weights), `tools/v7_options.py` (best set under £5,500).
