# v7C against v7G: towards one final v7

Owner, 26 Dec 2026: work with Gemini, compare v7G with v7C in a weighted matrix and other tools, and end with one v7 with the most performance inside £5,500.
**State: facts gathered, nothing scored, nothing decided.** The old rule that neither reads the other's plan has ended.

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

## How to finish
1. Write Claude's own weights and scores **before** opening Gemini's reply. Criteria, the same as in the brief sent to Gemini:
   stiffness at the tool; accuracy and tram; tools (number, length, reliable change); drive force and speed; damping and ringing; sureness of price; how proven; building at home; cleaning and servicing; safety and electronics.
2. Read Gemini's round 1: `node C:/Users/FQN/claude-antigravity/ask.mjs --wait 20261226212028-30dfb7`. It has the same criteria, a choice per subsystem, and eight questions on v7G.
3. One stiffness model for v6.1, v7C, v7G and the mix: `tools/twin/tool_deflection.py` with the same assumptions for all, only sizes changed, tram plate corrected, open and closed rollers, and the bed in it.
4. Agree weights with Gemini; score; vary the weights at random to see whether the winner holds.
5. Per subsystem, list each option's gain and price, and let a script pick the best set under £5,500.
6. Price the mix on live pages, check that the parts fit each other, and write the design for the owner to approve. No CAD before that.
