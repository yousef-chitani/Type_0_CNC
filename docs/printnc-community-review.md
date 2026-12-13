# PrintNC wiki and community tips: what they are worth to the Type 0 (13 Dec 2026)

Sent by the owner: the PrintNC wiki, a laser-level measuring method, two gantry-squaring PDFs, a UK parts list and a list of tool tips. **Nothing here is decided.** No BOM line, decision or model was changed. Nothing is copied into the repo; the wiki is linked.

## Findings, most urgent first

| # | Finding | Evidence | Proposed |
|---|---|---|---|
| 1 | **No plan found for making V6's rail seats flat.** V5 had 3 mm epoxy seats and a pass mark (D-342, D-363, D-371). No V6 decision, part or script found mentions seats on the 120 x 80 and 120 x 120 tubes. `requirements.md` ("Not settled" item 1) says the Y rails sit straight on the tubes. | The wiki's [steel page](https://wiki.printnc.info/en/v3/metal/steel/steel_in_depth) gives EN 10219: bow 0.15 % of length, so up to 0.94 over a 625 rail; hollow or crowned face 0.8 %, so up to 0.64 on the 80 face and 0.96 on the 120. D-371 asks for 0.02 along a seat | Look in `Type_0_v6` first. If there are no seats, **the owner chooses before 4 Jan**: seats raise the rails, which changes the riser heights in `M12`, part of Wave 1 |
| 2 | **Square the gantry with the four-point method**, not the 300 mm square of D-133. One strip with two pins, laid along each diagonal; the length between the pins need not be known. | [Wiki page](https://wiki.printnc.info/en/v4/squaring) and the owner's PDF. Formula checked here with made-up errors of 0.5 and -0.2 mm: it gives them back. With a probe good to 0.01: about 0.015 over 450, 0.042 at worst | Replace D-133's method. Needs a 3D probe or a centring indicator (none in `bom.csv`). The two X rails must be parallel first |
| 3 | **Grease: some figures for finding 6 of `cnc-course-review.md`.** Lithium soap grease, NLGI 2, no graphite or MoS2; about every 100 km; 0.5 cm³ per rail block, 0.8 per 1604 nut, 0.2 per 1204. | [Maintenance page](https://wiki.printnc.info/en/Maintenence), from HIWIN's instructions. Our parts are LiMo's | Grease the blocks before they go on. Still ask LiMo. With no fittings (D-440) and bellows on, decide how they get greased later |
| 4 | **Spindle water:** the wiki says distilled water plus an anti-fungal, or RV/waterline antifreeze. Only the antifreeze helps in a cold shed (finding 3 of the course review). | [V4 FAQ](https://wiki.printnc.info/en/wip/FAQ) | Antifreeze; check that it suits the spindle |
| 5 | **Bench-test the electronics before fitting them.** | [Draft checklist](https://wiki.printnc.info/en/v4/Draft_Electronics_Bench_Test) (grblHAL, but the order suits us) | Use it as the base of our own list; add the 10 cold starts |
| 6 | **VFD by Modbus straight from a Mesa card** needs LinuxCNC 2.9.3 and the card reflashed with its `pktv2` firmware. Written for the 7I96S; not checked for our 7I76EU. | [Wiki page](https://wiki.printnc.info/en/controllers/linuxcnc/mesacard-vfd) | Read it when `electrical.md` and the config are updated |

## Gantry-squaring PDFs
**Four-Probe Method: use this one.** `Y offset = 0.5 x S x (a² + b² - c² - d²) / (a b + c d)`, with S the distance between the Y screws (about 730 here), a and b the X and Y distances between the pins from front left to rear right, c and d from front right to rear left. In LinuxCNC the result goes into the Y2 joint's homing offset, not grblHAL's `$171`; try the sign with a small value first.

**Using a Probe Workflow (grblHAL): do not follow it as written.**
- It measures 1248 between the screws, then puts 1428 in the calculator. If 1248 is right, its answer of 2.866 should be 2.505; if 1248 is the typo, the answer stands.
- It sets the offset from one face of the block. That also includes any error in how the block sits. Both faces must be probed and added, as it does only in its last step.
- Its reference is small. The wiki puts the error of a 123-block-sized reference at 10 to 15 times the probe's, against about 2 for four points.

## Laser level and webcam
A lens-less webcam on a block reads the height of a laser line. Use the current program, [laser-level-webcam](https://github.com/bhowiebkr/laser-level-webcam) (version 2, MIT, Windows app), not the two old Java ones in the pasted post.
- **The program's claim:** repeat readings within 0.5 to 2 µm. That is repeatability, not accuracy.
- **The catch:** the Java version's author later [wrote](https://mycncuk.com/threads/diy-laser-levelling-using-webcam-and-laser-level.12966/) that the line from a normal laser level is not straight enough to bring two rails into one plane. He straightened one rail with a stretched wire and a USB microscope, and poured epoxy. Only 7 of the thread's 17 later pages were read.
- **For us:** do not buy one. The whole thread has now been gone through: laser lines were out by 40 µm or more, a stretched wire by about 5 (`docs/knowledge/04-metrology.md`). Check those with the level (`X02`) and indicator (`X01`).
- The 500 mm straightedge (`X05`, 0.033 mm/m) is shorter than the 625 rails, so a second method is useful. Buy nothing until finding 1 is answered.

## UK parts list (March 2025)
[Sheet](https://docs.google.com/spreadsheets/d/17n6kspK7SNKL1zwpAPZLu4GatAAmlVzYX_aDVZ8Nngg), total £1,352.67. It is not like for like: 1610 screws, open-loop motors, no tool changer, flood coolant or enclosure, and several cable and fastener lines are at £0. Prices are 21 months old, so none go in the BOM. One idea: ask HLTNC for one quote for all the motion parts, as a check on LiMo (C5 ground and ZA preload must be stated).

## Tool tips
One person's opinions; shops and prices not checked.
- **Face mills (25 and 45 mm): check the shank first.** Our ER16 holders take 10 at most (D-40), and the spindle is 2.2 kW.
- **Mitutoyo 513-404 indicator (£76.50):** the BOM has a £21.09 lever indicator reading 0.01 (`X01`). Worth it only if `X01` turns out poor.
- **No cutters, calipers or wire strippers are in `bom.csv`.** Fine if the owner has them; otherwise they are missing from the budget.

## What was read
208 of the wiki's 217 pages were downloaded on 13 Dec; 3 did not come through (`v4/getting_started`, `v4/parameters`, `wip/sterling-test`) and the rest were Chinese, German or left out. Read in whole or part: epoxy levelling, squaring, maintenance, bellows, cable chains, V4 FAQ, assembly warnings, purchasing, bench test, tuning, Y rail alignment, steel tolerances, Mesa Modbus, sensors, mods. The rest was not read: mostly grblHAL, old V3 steps and buying pages.
