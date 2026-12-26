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

## How to finish
1. Write Claude's own weights and scores **before** opening Gemini's reply. Criteria, the same as in the brief sent to Gemini:
   stiffness at the tool; accuracy and tram; tools (number, length, reliable change); drive force and speed; damping and ringing; sureness of price; how proven; building at home; cleaning and servicing; safety and electronics.
2. Read Gemini's round 1: `node C:/Users/FQN/claude-antigravity/ask.mjs --wait 20261226212028-30dfb7`. It has the same criteria, a choice per subsystem, and eight questions on v7G.
3. One stiffness model for v6.1, v7C, v7G and the mix: `tools/twin/tool_deflection.py` with the same assumptions for all, only sizes changed, tram plate corrected, open and closed rollers, and the bed in it.
4. Agree weights with Gemini; score; vary the weights at random to see whether the winner holds.
5. Per subsystem, list each option's gain and price, and let a script pick the best set under £5,500.
6. Price the mix on live pages, check that the parts fit each other, and write the design for the owner to approve. No CAD before that.
