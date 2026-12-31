# Type 0 CNC: handover archive

Older entries moved unchanged from `docs/HANDOVER.md` on 18 Nov 2026, newest first. Much of this describes superseded designs: `docs/decisions.md` and the current `docs/HANDOVER.md` take priority.

## 28 Dec 2026 (138th session, task 44): enclosure drawn, checked and priced (plan done, D-565)
- **Done:** tasks 2 to 5 of `docs/superpowers/plans/2026-12-28-v7-enclosure.md`, in `Type_0_v7C`, saved. £5,513.21 against the cap of £5,514. Every v7C check passes. Picture: `docs/v7c/enclosure_drawn.png`.
- **Differs from the approved design:** the table in section 10 of `docs/superpowers/specs/2026-12-28-v7-enclosure-design.md`. The head skirt is gone; the right door is 529 high.
- **After the owner looked (D-566):** the mains trunking is now a low printed cover, `docs/v7c/mains_cover.png`. **Open:** a mains connector. Proposed: IEC C20 inlet, screw fixing, about £2 to £3, and a C19 lead 3 m with 13 A plug, £6.30 (kenable, 28 Dec), less the plug of `E35`, £2.04; plus delivery, so over the cap. The inlet prices are from a web search, not read on the shop pages. It needs a place and a real part file before drawing.
- **New checks:** `loops` (hanging cable loops) and `access` (a hand with its tool at every service point).
- **Not solved:** a Y motor only comes out after its front post. **Not proved:** the loops with real hoses, sag of the folding doors, watertightness; tool sizes in `access` are assumed.
- **Prices:** Antigravity was not running. Foam and inserts were read by curl on 28 Dec; pulleys and belt are the readings of 26 Dec.
- **Context limit is 300k now** (owner, 28 Dec 2026).
- **Exact next step:** the cut list for order 1, from `.claude/NEXT_PROMPT.md`.

## 28 Dec 2026 (137th session, task 44): enclosure positions corrected, nothing drawn (plan task 2)
- **Done:** every new timber and sheet of the enclosure has a position tried against the model's boxes: section "Task 2, corrected positions" in `docs/superpowers/plans/2026-12-28-v7-enclosure.md`. Two sheets and ten CLS lengths still do.
- **Found:** the plan's right front post and console post ran through the control panel's switches, its left front post into the Y1 belt cover, and its 910 long covers into the cell posts.
- **Not done:** nothing is drawn; tasks 2 to 5 are all open. `Type_0_v7C` and the scripts are unchanged. No v7C checks were run. Box test only, no solids; door swing and head skirt not tried.
- **Why it stopped:** context limit. Reading the plan, scripts, model lists and skill texts took the session past 130k.
- **Exact next step:** tasks 2 and 3 together, from `.claude/NEXT_PROMPT.md`.

## 28 Dec 2026 (136th session, task 44): X motor folded, drawn (plan task 1, D-564)
- **Done:** task 1 of `docs/superpowers/plans/2026-12-28-v7-enclosure.md`. "X drive (v7C)" is drawn by `tools/fusion/v7c_xfold.py`; the riser is 147 long. `xfold`, `plates`, `screws`, `rollers`, `fasteners`, `travel`, `bench`, `shown` and `nest` pass. Saved in Fusion with a version note.
- **Found:** the motor ran 1.1 mm into the rear right post. The post stands turned now (D-564), 24 mm clear.
- **Fails until task 2 is drawn:** `enclosure`, 6 overlaps of the turned post with the old bay and locker, which task 2 removes. Not run: `whole`, `change`, `budget`, `orders`.
- **In Fusion:** the two enclosure groups are switched on again; `travel` needs their bellows.
- **Not done:** tasks 2 to 5 (enclosure, cables, access, money). The session reached its context limit.
- **Exact next step:** task 2 of the plan, from `.claude/NEXT_PROMPT.md`.

## 28 Dec 2026 (135th session, task 44): enclosure from first principles, approved, plan written (D-563)
- **Done:** the owner asked to hide the enclosure and rebuild it: shield the mechanics and electronics, easy access to fixturing and maintenance, X motor folded. Design: `docs/superpowers/specs/2026-12-28-v7-enclosure-design.md`, sketch `docs/v7c/enclosure_concept.png`. **Approved with the motor folded, cap £5,514. Nothing drawn.** Plan: `docs/superpowers/plans/2026-12-28-v7-enclosure.md`.
- **In Fusion:** "Enclosure (v7C)" and "Enclosure (smaller)" are switched off in `Type_0_v7C`, not deleted and **not saved** (version 16 still shows them). While they are off, the checks `shown` and `whole` will report it; they were not run.
- **Found:** the X motor fits behind the screw and outside the wet cell; the enclosure becomes 950 wide, not 885, because of the Y cable loops. £5,513.71, £13.71 over the cap; without the fold £5,497.89.
- **Not done:** prices read again (Antigravity was not running); everything in the design's section 8.
- **Exact next step:** Task 1 of the plan, the folded X motor. The kit's motor is the one in the model (body 122, checked). The cut list waits for it: X screw, riser, one more plate.

## 28 Dec 2026 (134th session, task 44): clean numbers, bolted joints, v7's own order list (D-562)
- **Done:** the owner approved D-560 and D-561 and asked for clean numbers: nose 35 to 255, fixture plate 450 x 275, drawn in `Type_0_v7C`. Behind Y 290 the nose stops at 38 (coolant ring against the rack cover's front screws). All v7C checks pass.
- **Bolted joints:** 62.1 µm at 200 N, not 61.5; nothing slips at 1,000 N (calculated). `tools/twin/v7_joints.py`, design section 13. **Steel may be ordered in the order week.**
- **Orders:** `docs/v7c/orders.md`, written by `tools/v7c_orders.py`: £5,488.39 in the same eight weeks, £151.73 of the CNC money left at the end, no loan. `docs/phase1-schedule.md`, the wave 1 sheet and `docs/must-verify.md` are still v6.1's.
- **Not done:** LinuxCNC limits for v7, print files of the rack cylinder mounts, drilling sheets, cut list as one sheet, the timeline without the casting, the simulation run after D-519. The price of the plate at 275 was not asked.
- **Exact next step:** `.claude/NEXT_PROMPT.md`: cut list and drilling sheets before 18 Jan; then the LinuxCNC limits.

## 27 Dec 2026 (133rd session, task 44): printed roller end caps, thicker front rack mounts, all final parts visible (D-561)
- **Done:** the owner's three wishes are drawn in `Type_0_v7C` version 15: PrintNC's printed end caps instead of the steel plates, 3.75 mm of plastic beside the front cylinder mounts' screws, every final part visible (2,006 shown, 556 replaced ones hidden). All 15 checks pass. Total £5,488.39, £11.61 left.
- **What the caps cost:** tool moves 12 % less than in v7C, not 19 %; 8 % if the rods work loose (calculated). The owner chose them knowing they are printed; do not propose the steel plates again.
- **Follows from it:** fixture plate 450 x 277, work area at Y 55 to 305, front row tools Ø36 again. The owner has been told and has not answered. No answer either on D-560's nose range, 35.5 to 255.5.
- **New:** `tools/fusion/v7c_caps.py` (makes the caps, files in `cad/v7c/print/`), `tools/fusion/v7c_show.py` (visibility), check `shown`; `tools/v7c_travel.py` now folds the bellows and checks the work area beside the rack.
- **Not proved:** the caps in print and their hold on the rods, LiMo's parts against their drawings, stiffness of the bolted joints, the plate's price at 277, anything measured. The video of 26 Dec still shows the steel plates.
- **Exact next step:** `.claude/NEXT_PROMPT.md`: the owner's answers and LiMo; then the bolted joints. No steel before that.

## 26 Dec 2026 (132nd session, task 44): final v7 drawn, all checks pass; five changes to the approved design (D-560)
- **Done:** `Type_0_v7C` version 14 holds the final v7: closed Y and X rollers, 400 Z rails, blocks 80 apart, 15 mm tram plate, rack stroke 158.3. Every v7C check passes on solids. Total £5,499.02.
- **Changed against the approved design:** the clamp and the coolant ring stay as in v7C, because lower the ring hits the rack cover at the 7 rear tools. So the head goes 6.5 up, not 17: nose 35.5 to 255.5, not 46 to 266. Tool moves 19 % less than in v7C, not 22 % (calculated). X end plates 80 high, tram blocks just over the clamp. All in the design's section 11.
- **For the owner:** front row tools hanging more than 48 below the nose at most Ø30; the two front rack cylinder mounts printed solid (2.25 mm of plastic beside the screws). The owner has not seen D-560 yet.
- **New tools:** `tools/v7c_change.py` (tool change with the whole machine, 11 s). `tools/twin/fusion_export.py` no longer loses Fusion's print output after many scripts.
- **Not proved:** LiMo's parts against their drawings, stiffness of the bolted joints, anything measured. The roller tubes must be filed to 153 and 159.
- **Exact next step:** `.claude/NEXT_PROMPT.md`: the owner looks at D-560 and asks LiMo; then the bolted joints. No steel before that.

## 26 Dec 2026 (131st session, task 44): final v7 approved with 14 sliding tools, price list done, CAD next
- **Done:** `docs/superpowers/specs/2026-12-26-v7-final-design.md`: v7C with closed Y and X rollers, Z blocks 80 apart on 400 rails, the clamp 10.5 lower on the spindle, the head 17 higher, a 15 mm tram plate if it fits. Tool moves 19 to 22 % less than in v7C (calculated, not measured). Total £5,499.03 with the three BF12 risers in steel; no reserve.
- **Matrix** (`tools/v7_matrix.py`): final 7.16, v7C 6.50, v7G 5.60 of 10; wins every time when the weights vary by up to half.
- **Finds:** the mix of the last session does not fit (rails hit the rack cover, block screws land on the clamp's screws); v7G's rack lid cannot open; v7G's own script reaches 2 to 16 %, not 22 %; LiMo's Z set holds two bearings nothing uses.
- **Approved by the owner** ("Approve, 14 sliding", D-559). `docs/v7c/budget.csv` holds the final v7: £5,499.02, check passes. `docs/requirements.md` has the new nose range beside v6's.
- **Not done:** nothing drawn, no solid check, only boxes (design section 7); Fusion and `docs/bom.csv` not changed; nothing bought. The memory's page does not say new: confirm before buying.
- **Exact next step:** `.claude/NEXT_PROMPT.md`: draw the rollers with end plates and rods in `Type_0_v7C`.

## 26 Dec 2026 (130th session, task 44): both sides scored, one stiffness model; final v7 not chosen yet
- **Done:** Claude's scores written before Gemini's were read (commit 4cad46c); Gemini's reply summed up; `tools/twin/v7_stiffness.py` puts v6.1, v7C, v7G and the mix on the same assumptions. All in `docs/v7-compare.md`.
- **Result so far:** both put v7C ahead overall. In movement at the tool (calculated, cutter left out) v7G is 22 % better than v7C, and v7C with three cheap changes is 21 % better: end plates on the rollers, Z blocks 100 apart, a brace behind the Z plate.
- **New finds:** the Z blocks must spread both ways, raising one gains nothing; v7G's X end plates do not reach its Z plate; its fixed rack has more room over v7C's bed than over its own (by hand, not in the model).
- **Not done:** agreed weights, random weights, price of the mix, fit checks, the design, Gemini's agreement, the owner's approval. No decision, no change in Fusion or in any price list. Stopped at the context limit.
- **Exact next step:** `.claude/NEXT_PROMPT.md`: send Gemini round 2.

## 26 Dec 2026 (129th session, task 44): v7C against v7G, facts gathered, not scored
- **Owner's task:** with Gemini, compare v7G and v7C in a weighted matrix and end with one final v7, the most performance inside £5,500.
- **Done:** both designs read and put side by side in `docs/v7-compare.md`; prices by `tools/v7_compare.py`; Gemini has its first brief (bridge task `20261226212028-30dfb7`).
- **Main finds:** v7C's open Y rollers are too soft sideways and need v7G's end plates; v7G's "41 % stiffer" is nearer 27 % on equal inputs; £2,033 of v7G's £5,305 are estimates; its Z blocks 100 apart are worth taking. All calculated or read, nothing measured.
- **Not done:** weights, scores, common stiffness model, the mix, its price, the design. No decision, no change in Fusion or in either price list. Stopped at the context limit.
- **Exact next step:** `.claude/NEXT_PROMPT.md`: write Claude's own weights and scores, then open Gemini's reply. Do not order steel for v7C before the final v7 is agreed.

## 26 Dec 2026 (128th session, task 43): v7C CAD finished, tasks 4 to 11 done, £5,501.58 (D-553 to D-558)
- **Fusion:** `Type_0_v7C` has the whole machine: bed, flat-bar plates, rollers, tool rack, bench, timber enclosure, cables, every screw. Version 11. `Type_0_v6.1` still version 24; `docs/bom.csv` not changed; `Type_0_v7G` not touched.
- **Checked:** `python -X utf8 tools/v7c_check.py` (about 4 minutes, Fusion open) runs every check: v6.1's parts all accounted for, no overlaps, order of assembly, every screw in a hole with a thread or nut, travel 452 x 452 x 220 clear, sheets and timber fit, budget, code map.
- **Money:** £5,501.58, £1.58 over, inside the £4 the owner accepted (D-552). £351 of it stands on lines with an estimate in them. **Not in it:** the three far-end bearing risers (printed first; £8.04 more in steel, which goes over £5,504), a countersink, spare timber.
- **Sketches for the owner:** `docs/v7c/bed_sketch.png`, `docs/v7c/rollers_sketch.png`. The owner has not seen D-553 to D-558 yet.
- **Not proved:** stiffness of the bolted joints (bed, and beam to rollers), sag of the printed rack arches, seal of tub and enclosure, a spanner in the real tube, LiMo's nut and housing as delivered.
- **For the LinuxCNC limits:** two zones where a long tool hits the parked rack or the front tub wall, same in v6.1: plan, task 9.
- **Exact next step:** the owner looks at the two sketches and asks LiMo two questions; then `.claude/NEXT_PROMPT.md`.

## 26 Dec 2026 (127th session, task 43): v7C bed drawn, CAD tasks 1 to 3 done (D-551)
- **Fusion:** `Type_0_v7C` is a copy of `Type_0_v6.1` version 24, saved as version 4. v6.1 was only opened and copied: still version 24. `docs/bom.csv` not changed.
- **Done:** 178 bodies v7C drops are hidden and marked, not deleted (`cad/v7c/dropped.json`). The bed is drawn in its own component, 175 bodies: 4 cross tubes, 4 risers, new Y tubes, tub, caps, screws, printed nut holders and sand plugs. Sketch: `docs/v7c/bed_sketch.png`.
- **Checked:** `python -X utf8 tools/fusion/v7c_bed_cad.py check` prints PASS: heights as v6.1, no overlap of the bed with itself or with the parts v7C keeps, a key or spanner reaches every screw. Left on purpose: the bench (moves down in task 7), two motor leads (task 7), the rack rails' old holes (task 8).
- **Design changed in three places** (D-551): floor round the risers, not under them; lead holes at Y 145; tub walls to the floor and a rear wall.
- **Money: £5,503.77.** The longer tub walls add £4.73 of PVC by area. **Owner: buy it, the £4 over the limit is accepted (D-552).** C5 screws stay; C7 only above £5,504.
- **Not proved:** the joints in a simulation, spanner access with a real tube, the seal round the risers. Nothing yet holds the cross tubes to the bench.
- **Exact next step:** `.claude/NEXT_PROMPT.md` (tasks 5 and 6; task 4 waits for LiMo's housing drawing).

## 26 Dec 2026 (126th session, task 43): v7C designed and priced, £5,499.04, CAD not started (D-549)
- **Branch `claude/v7c`, worktree `.claude/worktrees/v7c`.** `docs/bom.csv` and `Type_0_v6.1` are not changed: v7C's prices are in `docs/v7c/budget.csv`.
- **Done:** design, budget, bed calculation, CAD steps. The casting, base plate, machined rollers and JLCCNC plates are replaced by bolted stock steel; everything that moves stays as v6.1.
- **Money:** £0.96 under the hard £5,500, so no real room; £247 of it is estimated. £5,000 is not reached. Held back, each with a loss: C7 screws £209, cheaper spindle drive £44, louder compressor £39. **Owner, 26 Dec: C7 is the fallback, only if the total passes £5,500; C5 stays for now (D-550).**
- **Not proved:** LiMo's nut housing size, the spindle's seal air, VAT in the UK motor shop's basket (£46), spanner access in the tubes, bolted joints. Table in section 7 of the design.
- **Exact next step:** tasks 1 to 3 of `docs/superpowers/plans/2026-12-26-v7c-cad.md`, in a new session on this branch: see `.claude/NEXT_PROMPT.md`. Before it, or beside it: ask LiMo for the DFU1605 housing drawing.

## 26 Dec 2026 (125th session): second check put into the parts list, £6,851.05 (D-548)
- **Done, on the owner's yes:** screws, moved prices, `E36` VAT, new gravel (`F03`) and tape (`F22`), wrong link of `E13`. Antigravity found the replacements; Claude read them again. Totals changed in every file that quotes them. Details: `docs/price-check-2026-12-26.md`.
- **Money:** £118.03 left after order 3, £170.61 short at order 6, £1,210.93 short in all.
- **Left:** lengths of 8 M5 (rack cylinder mounts) and 2 M6 (Z motor mount, motor side); `F37` and `F39` have no price; the crimper and wire of `E13` have no listing.
- **Owner's decision, not taken:** the curing tent fails its calculation as bought (`docs/must-verify.md` 3.7): it needs PIR board all round.
- **Exact next step (parts list):** find the crimper and the 18 AWG wire of `E13` before order 1 (18 Jan). For the machine: `.claude/NEXT_PROMPT.md` (task 40, not changed).

## 26 Dec 2026 (124th session): cost pass and missing screws checked a second time
- **Done:** every line of the cost pass with a readable page, and the short screws, read again by curl and in the app's built-in browser: `docs/price-check-2026-12-26.md`. The cost pass holds; the sum is right (£6,829.16). Prices moved by +£1.77 in all, the screws add £3.36.
- **Owner's new rule (in `CLAUDE.md`):** Claude double-checks in the built-in browser any price only Antigravity could see. AliExpress opens there too.
- **Found:** `F03` is sold out; `E36` has no UK import VAT in the list (about £8.80 plus delivery); the tape of `F22` is marked not heat resistant; `E28` holds 6 to 12 mm, so the 9.5 mm cable fits.
- **Not changed:** `docs/bom.csv` waits for the owner's yes. Not checked: the list at the end of the note.
- **Exact next step (parts list):** on the owner's yes, put the screws, the moved prices and the `E36` VAT in `docs/bom.csv`. The lengths of the last `X29` screws come from the model (task 40, `.claude/NEXT_PROMPT.md`, not changed).

## 26 Dec 2026 (123rd session): Y cables as a hanging loop, X keeps its chain (D-547)
- **Done, on the owner's yes:** a maintenance fitter advised hanging loops instead of cable chains. Calculated for this machine: Y fits (about 20 clear, tightest bend 75 to 90), X does not (needs 655, has 620). Recorded in D-547, `docs/v6-cable-schedule.md` ("Y axis as a hanging loop"), line 5.8 of `docs/must-verify.md` and the note of `E14`. Script `tools/v6_hanging_loop.py`, sketch `docs/sketches/v6-y-hanging-loop.png`.
- **Not changed:** `Type_0_v6.1` still shows the Y chain and its four supports; `E14` stays 2 m, £59.18.
- **Assumed, not measured:** the bundle's thickness, weight and stiffness, 460 of travel. **Not checked:** the clamps' brackets, and how the lines get from the moving clamp to the X chain.
- **Order of buying:** the chain is in order 5 (28 June), the spindle hose in order 6 (August). Test with a similar hose, or order one metre of chain first.
- **Commits:** the loop's files came in with `3c5a425` ("three delivery fixes"), because two sessions worked in one folder at the same moment.
- **Exact next step:** the hose test (method and pass marks in `docs/v6-cable-schedule.md`), any time before 28 June. The next task for a new session stays the one in `.claude/NEXT_PROMPT.md`.

## 26 Dec 2026 (122nd session, tasks 41 and 42): cost pass done, whole list £6,829.16, merged into main
- **Merged into main** (`claude/hopeful-sagan-28twty`) on the owner's yes, 26 Dec: tasks 41 and 42, from `claude/build-stages-336518` and `claude/exciting-bhaskara-ade2a4`. Six notes files clashed; both sides are kept.
- **Done:** air set (D-540), then two batches of savings, all approved by the owner on 26 Dec: D-541, D-542 (orders 1 and 2) and D-543 to D-545 (orders 3 to 8), and three delivery fixes (D-546, +£6.21). **£7,262.97 to £6,829.16, £433.81 less.** Orders 1 to 3 leave £122.17 of January (the fixture plate `M11` moved from order 7 to 2); order 6 is £151.62 short, all eight £1,189.04. Every line that costs money has a result in `docs/bom-cost-cut.md`.
- **Checks run on the merged files:** `python tools/bom_orders.py`, the safety circuit, HAL and `hm2` scripts pass. `fastener_counts.py` and `wires.py` still report the gaps they reported before the merge. Also run: the five generators, `python tools/codemap.py --check`. Prices read live on 26 Dec by curl. Read by Antigravity only: `M11`, `E12`, `N02`'s foam and doors, `M14`, and the 8 bar maximum of `P07`.
- **Still over the target:** £1,329.16 above £5,500 (D-468), with `F37`, `F39`, `X29` not priced.
- **Costs not in the sum** (`docs/bom-cost-cut.md`, "Costs that are missing"): delivery of `G16` from Birmingham, UK VAT on the JLCCNC plates (about £103 if the quotes leave it out), TLA delivery.
- **For the CAD session:** `M11` is 25.4 thick, not 25; the `F35` nuts are 30 long, not 25, with M8 x 10 plugs; an adapter from the pump outlet (21 or 24 inside) to the 8 mm hose, twice; pulls `T18` and stops `T19` to be printed; `E34` has no red button (hole in the console plate); `E23`'s pump relay is wider; the mould floor is wider than the 600 mm boards of `F10`, so it needs a sealed joint. The clamp range of the `E28` gland is not known (9.5 mm cable).
- **For task 40:** `docs/electrical.md` line 53 still names the red button; `docs/v6-wire-list.csv` (`tools/twin/wires.py`) still takes the mains wire from `E13`, it comes from `E35` now.
- **For the parts list, from main's screw count and mould review, not done here:** `X18` needs 12 M4 x 20, not 10; the short and missing screws of `2026-12-26-fastener-counts.md`; the 3 M8 x 45 of the spindle clamp, in no line since D-534 (the plate screws are M8 x 30 now); the `X25` note says to screw the Y tubes on before the pour, the review says after; the tent fails as bought (`F22`) and needs a second cut-out.
- **Exact next step (parts list):** price the screws above and `X29` together, and show the owner. For the machine: the 121st entry below. `.claude/NEXT_PROMPT.md` is not changed: it belongs to task 40.

## 26 Dec 2026 (121st session, task 40): hole fixes scripted, not in the model yet (D-520)
- **`Type_0_v6.1` is still version 23, with none of the fixes.** Fusion crashed at 02:08 while hole faces were being moved, before anything was saved. After the restart no document was open. An unsaved "Untitled" document (not Claude's) was open at the crash.
- **The screw check has not been run again:** still 416 screws, 251 fit, 13 suppliers' own, 152 do not. No sketch yet.
- **The planned Z plate fix was wrong (D-520).** The plate's rail holes are right; the drawn 350 rails are wrong. The rack rails are the same, so **the casting needs 12 M4 holes at Y 351 to 651 every 60, not 10.**
- **Done:** `tools/fusion/v61_holes_right.py` holds every position and fix. The two M6 holes in both BF12 riser STEP files are moved 0.75 (all three risers had the fault). `fastener_check.py` keeps a screw's number when its length or place changes; tested only on the old model, where the register came out the same.
- **Tried so far:** 56 holes passed the read-only check with the old M4 places. The casting and tube stages ran once before the crash and removed the right amount of metal. Never tried: the new M4 places, and the rail, riser and screw length stages.
- **Found, nothing changed:**
  - The 12 casting studs only touch the base plate; no fixing is drawn. Studs 2 and 3 leave 8.4 to the plate screw holes at X -75 and 75, so the M8 inserts (not chosen) must be slim, or shorter than 28. The 2 rack strips are not drawn; the 2 front corner blocks are still on the casting.
  - The rack carriages are drawn 4 too low on their rails, so the rack and its tools would sit 4 higher than drawn.
  - F13 and F14 (8 M3 in the rack cylinder sliders) are left out: the model has them 16 x 16 and 6 deep, SMC's American table (NCY3B10) says 28.7 x 16 and 4.6 deep. The metric CY3B10 is not confirmed.
  - M4 x 8 in the rack carriages reaches exactly the 5 mm thread depth: a thin washer helps. The Y tubes are drawn with 6.3 walls, 6.0 is bought. 4 M6 x 50 for the Y BF12 blocks are not drawn.
- **For task 41 (parts list, not changed here):** `X18` needs 12 M4 x 20 for the rack rails, not 10. The Z rails' 12 M4 x 16 are right.
- **Questions for the owner, to go with the sketch:** how the studs are fixed to the base plate; which M8 insert; draw the rack strips; 20 vent holes of 8 in the base plate; more tube screws between the tube ends; a thicker tram plate; raise the rack carriages 4.
- **Exact next step:** the owner opens `Type_0_v6.1` in Fusion, then the steps under "2. Assembly" in `.claude/NEXT_PROMPT.md`, in a new session.


## 26 Dec 2026 (120th session, task 40): checks by parallel agents, `hm2.hal` put right (D-519)
- **Done (owner asked for short tasks by agents before the weekly reset at 02:00):** lines 3.4 to 3.9, 4.7 and 4.10 of `docs/must-verify.md` have results, none is ticked; `hm2.hal` was checked against the LinuxCNC source. Notes: `docs/superpowers/specs/2026-12-26-*.md`; scripts: `tools/twin/`. Calculated only: nothing measured. No BOM or Fusion change. One decision: D-519.
- **LinuxCNC would not start on the real board.** `hm2.hal` writes `[HOSTMOT2]BOARD.0`; LinuxCNC reads the dots as part of the name (`halcmd.c`, 2.9). 70 lines need `[HOSTMOT2](BOARD).0`. The simulator could not show it because it replaces that file. Also: a dead network link does not raise `board-fault`. **Both are fixed and merged on the owner's yes (D-519).** Tested with `tools/twin/` only, never in LinuxCNC. Left: add a `link-lost` check to `sim/test_sim.py` and run it on a LinuxCNC PC; at the bench, pull the network cable and expect an e-stop on the screen.
- **Spindle drive (task 19):** the drive in the parts list needs `hy_gt_vfd`, not `hy_vfd`. On its factory setting (PC.05 = 1) the spindle keeps running when the serial link drops and LinuxCNC cannot stop it. Exact lines and settings: `2026-12-26-vfd-driver.md`. Not changed: the owner kept these files as they are for now (26 Dec).
- **Curing tent (3.7) fails as bought.** PIR board all round fixes it with the same heater. A heater in a small tent for more than a day breaks the published fire advice: owner decides.
- **Plate bow (3.6):** about 1.4 mm across the base is likely before finishing, so the rail seats are poured and the bed skimmed after the 50 °C cure. Its advice to screw the Y tubes on before the pour is **wrong** (second check, `2026-12-26-mould-review.md`): there is no room for the mould wall and almost no gain. Order: pour with the tubes off, post-cure, fill the gaps under the tubes, screw down, then pour the rail seats. New: the 20 tube screws sit only at the tube ends, none in the 508 mm between.
- **Mould (3.4):** the casting is exactly as wide as the gap between the Y tubes: make the mould about 648 wide. Wall to floor screws every 50, not 100 (second check).
- **Vents, lifting, drain (3.5, 3.8, 3.9) fail as drawn, each with a fix:** 20 vent holes in the plate, four people or a hoist, and a little more fall behind the rack plinths. The BOM buys a rear splash wall (`N02`) that was not found in the Fusion export.
- **Keyboard board: fit to order** (`2026-12-26-keyboard-board-check.md`); buy a real Raspberry Pi Pico or measure the DollaTek board before the housing is printed.
- **Tool movement (4.7):** ±0.02 is likely only for light finishing cuts. A thicker tram plate gains little (15 mm: 2 to 8 µm at 200 N): measure clamp `S03` before ordering it.
- **For task 41 (parts list, not changed here):** the shortages in `2026-12-26-fastener-counts.md`; `F22` needs PIR board and its "24-hour post-cure" is wrong.
- **Exact next step:** put the wrong and missing holes right in `Type_0_v6.1`, the casting first (`.claude/NEXT_PROMPT.md`, "2. Assembly").

## 26 Dec 2026 (119th session, task 41): stages and eight orders are in every file
- **Branch:** `claude/build-stages-336518`, pushed; main (`claude/hopeful-sagan-28twty`) is merged into it. Merge back only when the owner says yes; fetch first.
- **Done:** Phase 1, Phase 2 and the waves are gone. `docs/bom.csv` has `stage` and `order`; the schedule, timeline, run-up page, owner list, requirements and must-verify follow it. Decisions D-534 to D-539. The file names (`phase1-*`, `wave1-order-sheet.md`) are kept so that links work.
- **Totals:** whole list £7,229.68. Orders 1 to 3 leave £17.27 of January's £2,500; order 6 goes £289.42 past the money, all eight £1,589.56 (job or loan, D-532).
- **Checks run:** `python tools/bom_orders.py` (every line to buy in exactly one order, sums equal to the schedule), the five generators, `python tools/codemap.py --check`. Prices of the new lines read live on 26 Dec by curl, except `X30` (Amazon search page only) and the parts already priced in December.
- **Not verified:** the M8 x 30 plate screws were checked from the model's coordinates, not in Fusion; `E40`'s key type and `E42`'s wire size are only in pictures; delivery for `E43` and for `E36` on its own.
- **Two gaps from the wire check, no line added:** the console's earth joint (runs C01 and C02; the 13 spare Wago connectors in `E31` may do, not checked for an earth), and the HDMI lead, taken to come with the monitor.
- **No price yet:** `F37`, `F38` (need the mould drawing), `F39` (needs the measured tubes), `X29` (needs a count from the model).
- **For the CAD session:** `Type_0_v6.1` still has M8 x 45 plate screws and no inserts, studs or tapped strips (D-534, D-535).
- **Exact next step:** the owner's yes or no to the air set in `docs/wave-review-2026-12-25.md`, "Air set for order 6" (£182.86, order 6 +£33.29). On a yes: change `P01` to `P07`, record it as D-540 (amends D-410), run the generators, and change every order 6 total (`python tools/bom_orders.py` checks the schedule table only). Then the owner's yes to merge. The next task for a new session stays the one in `.claude/NEXT_PROMPT.md` (task 40's file).

## 26 Dec 2026 (119th session, task 40): safety fixes in, every screw checked against its hole
- **Done, on the owner's yes ("Make the fixes"):** the three safety fixes are in the LinuxCNC files, the circuit, the pin map and the bench steps. D-515: "PC alive" relay with weld check, alarms on when healthy, enable inverted. D-516: e-stop when Y1 and Y2 are over 5 mm apart. D-517: home again after an e-stop, Z first or nothing moves.
- **The owner's worry about hitting the work was right.** With a broken Z sensor LinuxCNC drives Z down, or leaves Z and moves X 30 mm and Y 20 mm. Both are now blocked. Left to the person: look whether the tool can go straight up before pressing Home All.
- **Checked:** safety circuit 1,059 runs pass; LinuxCNC in the simulator: 49 of 49 checks, three runs, LinuxCNC 2.9.10, on the committed files (`57e0619`). The first try had two faults of Claude's own (43 of 49); the cloud session found them. Not checked: `hm2.hal` on the real board, the relay, the V4.1 drive settings (bench steps 3 to 9).
- **Part 2 started. `Type_0_v6.1` was missing 339 screws, nuts and washers;** 311 are back in, saved as version 23 (D-518), 28 old ones left out. 416 screws are numbered in `docs/fasteners.csv`: 251 fit, 13 are suppliers' own, 152 do not (70 holes not drawn, 58 wrong, 24 drawing only). Lists and fixes: `docs/superpowers/specs/2026-12-25-fastener-register-and-reach-design.md`, "Results so far".
- **For task 41 (parts list, not changed here):** M4 x 8 instead of M4 x 12 for the rack carriages (16); M5 x 16 instead of M5 x 12 for the tool forks (14); M4 x 16 instead of M4 x 12 for the Z nut (6). Still from the 118th: one more `E23`-type relay, 8 cables, 10 m more 18 AWG, about 3 m of 2.5 mm², a joint for the console's earth.
- **Waiting for the owner, before 18 Jan:** plug with the spindle held to about 900 W, or a 16 A circuit; red stop button out or wired; is `E21` 2 NO in the basket.
- **Exact next step:** put the wrong and missing holes right in `Type_0_v6.1`, the casting first (studs 1 and 4 to Y 120), then run the screw check again: `.claude/NEXT_PROMPT.md`, "2. Assembly".

## 25 Dec 2026 (118th session, task 40): electronics simulated; fixes wait for the owner
- **Done:** every line of part 1 has a result, in `docs/must-verify.md` (1.1 to 1.4, 2.1 to 2.5). Details, limits and assumed values: top of `docs/superpowers/specs/2026-12-25-digital-twin-part1-electronics-design.md`. Checks: `tools/twin/` (all together under a minute). Simulated or calculated only: nothing is wired or measured, nothing was ordered, no e-stop, brake, BOM or CAD change. No D-number used.
- **Pass:** motor torque on all axes with the maker's curves, also for the Z motor that is in stock (`24E1KBK20-30`); size of the 48 V supply; Mesa pins against LinuxCNC.
- **Fail, with a fix each, for the owner:**
  1. **Safety circuit (1.1):** cannot start as drawn. Fix B passes: Mesa OUT3 switches a small relay that feeds both contactors, plus two drive settings.
  2. **Plug (2.3):** up to 19 A at full spindle power. Keep the plug and hold the spindle to about 900 W, or a 16 A circuit.
  3. **Bay heat (2.4):** 18 to 39 K over the shed when closed. An inlet and an outlet, about 141 cm² each.
  4. **Red stop button:** in no circuit. Leave it out.
  5. **LinuxCNC (1.3) passes, 33 of 33 in three runs,** but shows two risks: a stuck Y home sensor lets one Y motor drive on for 500 mm; after an e-stop the axes still count as homed. Tested fixes: e-stop at 5 mm between Y1 and Y2 (`machine.hal`), `VOLATILE_HOME = 1` (`type0.ini`). Not tried together with fix B.
- **Branch to merge, only on the owner's yes:** `claude/admiring-pasteur-e2ncuv` (8a3dccf: the LinuxCNC report, its output, 7 new checks). It conflicts only in `.claude/CODEMAP.md`: run `tools/codemap.py`.
- **For task 41 (parts list, not changed here):** one more `E23`-type relay (fix B); 8 cables in no line; 10 m more 18 AWG; about 3 m of 2.5 mm² for the spindle circuit; a joint for the console's earth. Lengths: the design page, "Wires".
- **Not verified:** `hm2.hal` with the real board, Z at 400 steps/mm. The CL57T V4.1 manual (the maker's site refuses automated readers). The current the drives keep while braking. `E21` is 2 NO (basket). Flow of fan `E18`.
- **Found for part 2:** the second contactor, the fuse terminals and the small relay are not in `Type_0_v6.1`; ways in for the pump leads, the network lead and the spindle drive's data cable are not drawn.
- **Exact next step:** the owner's yes or no on the three safety fixes (fix B, 5 mm Y check, `VOLATILE_HOME`), then put them in together (D-515) and test again. Then part 2, assembly: `.claude/NEXT_PROMPT.md`.

## 25 Dec 2026 (task 41, waves and phases): review done, structure 2 chosen (D-533)
- **Branch:** `claude/waves-and-phases-d9dc6e`, pushed. Merge into `claude/hopeful-sagan-28twty` only when the owner says yes; fetch first.
- **Done:** all 122 parts-list lines checked, faults and money in `docs/wave-review-2026-12-25.md`. Owner's answers: D-530 (memory and disk in Wave 1), D-531 (stages instead of phases), D-532 (job, else a loan, for the gap), **D-533 (structure 2: one order per stage).** Next free number: D-534.
- **Nothing is changed yet** in `docs/bom.csv`, the schedule, timeline, run-up, owner list or `docs/must-verify.md`.
- **Files and numbers:** this task owns `docs/bom.csv` and its generated files, `phase1-schedule.md`, `commissioning-timeline.md`, `run-up-to-order.md`, `owner-todo.txt`, `requirements.md`, D-530 to D-549. The simulations session (task 40) owns `linuxcnc/`, `electrical.md`, `NEXT_PROMPT.md`, the Fusion model.
- **Exact next step:** structure 2 is chosen, do not ask again. Ask the owner only whether "October of 2026" means 2027. Then ask Antigravity for live prices: memory, disk, the panel's parts (SMC, or cheaper ones that do the same job), M8 studs and inserts, 48 V and step/direction wire. Then edit `docs/bom.csv` (a stage and an order for each line), the generators that read `stage` 1 and 2, and the schedule files; `docs/must-verify.md` last.

## 25 Dec 2026 (117th session): what to lift from the TRAK 2OP and similar mills
- **Research only: no decision, no BOM, CAD, LinuxCNC or e-stop change.** Findings: `docs/market-2op-mills.md` (7 free ideas, 5 small parts, 5 for later, what we already have, what to leave).
- **Best three:** a known zero on the plate's dowel holes; the keyboard's feed knob driving the program for a first run (LinuxCNC `motion.adaptive-feed`); two low coolant jets at the tool rack's mouth.
- **Left:** the owner chooses which ideas to take; each one taken gets a D-number (last used D-514). Antigravity's wider search is folded in as part F.
- **Exact next step:** unchanged, `.claude/NEXT_PROMPT.md` (digital twin part 1, safety circuit).

## 25 Dec 2026 (116th session, task 40): part 1 designed, nothing simulated yet
- **Stopped early on the 130,000 token rule:** reading the sources for part 1 used it all. **No check was built or run, no line is ticked, nothing was ordered.** No BOM, CAD, LinuxCNC or e-stop change.
- **Done:** design and plan for part 1 with the facts from the long files gathered in one page: `docs/superpowers/specs/2026-12-25-digital-twin-part1-electronics-design.md`. Five steps, one session each.
- **Found by reading (not simulated):**
  - With "PC alive" only in channel 1, a welded K1 lets the reset button bring the mains back, and a dead PC no longer cuts it. A small relay feeding both channels should cure it (fix B in the design).
  - `docs/v6-cable-runs.csv` has no length, pin or wire size; 12 of its 43 wires miss an end; C11, C54, C21 and C30 are in no parts line.
  - No torque curve: stepperonline.co.uk answered 503 for both Z motor pages. Winding data for the motors is in the design.
- **Not verified:** the contactor's coil current, the contacts of `E21`, the audit's plug and heat figures (no working in the repo).
- **Owner to answer:** where the LinuxCNC test runs, a cloud session as on 8 Nov or WSL on this PC.
- **For task 41 (it owns the parts list):** nothing to change yet. Likely later: one more relay like `E23`, and cable for C11, C21, C30, C54.
- **Split with task 41 still holds:** task 40 edits `linuxcnc/`, `docs/electrical.md`, new scripts, `docs/must-verify.md`, `.claude/NEXT_PROMPT.md` and Fusion, with D-515 to D-529 (none used yet). Task 41 edits the parts list and its generated files, the schedules, `docs/owner-todo.txt` and `docs/requirements.md`, with D-530 to D-549. Full table: 115th session, `docs/handover-archive.md`.
- **Exact next step:** `.claude/NEXT_PROMPT.md`: step 1 of the plan, the safety circuit check. Part 2 (assembly) follows when part 1 is done.

## 25 Dec 2026 (113th session, retired by the owner): compressor, JLCCNC special, money
- **State:** retired; nothing of it is running or uncommitted. Its cable box, print files and cable proposal were replaced by D-507, D-508 and D-510.
- **Compressor (D-505, `P07`, £361.87, Wave 5):** budget line, no model chosen. Seal air flow is not in Jianken's papers; HSD states about 48 L/min for a bigger spindle. Einhell TE-AC 270/50 £288.95 (10 bar, back in stock 22 Jan, rated to run half the time); Hyundai HY27550X £298.99 is 7 bar maximum with no restart pressure stated, too low to be sure of the 6 to 7 bar tool release. Links and catches: the `P07` row. The full comparison is only in `C:/Users/FQN/claude-antigravity/outbox/20261225101455-00e825.json`.
- **JLCCNC $2 special (JLCONE, tab "Monthly CNC Prototyping", read 25 Dec):** all 10 uploaded plates priced, **$76.36 for one of each**, 6 days, DHL £19.92 at 0.96 kg. Read: ModX Back Wall £2.96, Front Wall £2.12, both Ends £4.94 each, Floor £8.32; one ModY sideplate £8.04, ModY Back £2.96; three rows below the view not read. Compare `M17` + `M18`: £283.85 + £87.32 DHL. **Not in the parts list:** three rows still say "Threads: Please select" (must be None), and `M17`'s Bottom and Front are not uploaded.
- **To finish it:** the page holds 10 files, so take some off first; upload `cad/v6/jlc-step/special-deal/ModYRoller_Bottom_Plate...` and `...Front_Plate...` as copies with names of 50 characters at most. That needs the owner's OK for screen control. 15 pieces are needed (ModY Bottom, Front and Back are 2 each) and the limit is 10 a month, so two orders in two months. Never press Submit Order.
- **Money (owner covers the gap with paid shifts, Wave 6 stays):** Waves 4 to 6 about £502 over, £589 with JLCCNC delivery. Testing the tool rack also needs Phase 2 lines `A12`, `P01`, `P02`, `P03`, `P05`, `P06`, £268.65, partly old placeholder prices: **about £858 by the week of 6 Sep.** UK import VAT on the German order (about £54) is on top.
- **Owner to do, after the exams (7 and 14 Jan):** one message to Jianken: seal air flow and pressure, is glycol allowed, which pull stud (`docs/owner-todo.txt`).
- **Left open:** Fusion may still hold an unsaved document with "EXAMPLE cables": close it without saving. Pump plugs `C07`, `C08`.
- **Exact next step:** `.claude/NEXT_PROMPT.md`, "Owner answers waiting"; the digital twin bundle there comes first.

## 25 Dec 2026 (115th session): MUST VERIFY list before ordering (D-511)
- **Done:** `docs/must-verify.md`: one table per order wave, each line marked simulate, ask, measure, test or decide, with today's state and source. The owner's rule: no wave is paid until its lines are ticked. Built from the repo's audits; **nothing was simulated or measured this session**, and no BOM, CAD or config was changed.
- **Fails already on paper:** the safety circuit cannot start (1.1), no vent in the electronics bay (2.4), no V6 mould drawing and no studs or inserts in the casting (3.1, 3.2), Z plate too short for its motor mount (4.2), X home switch too late (4.6).
- **Found again:** Gemini's clash report of 18 Dec (`C:/Users/FQN/claude-antigravity/outbox/20261217235209-9d3390.json`) was never checked. Its 69-step assembly order and viewer are only in `C:/Users/FQN/.gemini/antigravity/brain/9a698444-1355-4204-b897-12fbaf9fef2c/scratch/assembly-viewer/`, not in git.
- **On this PC:** MATLAB R2026b with Simulink, Stateflow and Simscape Electrical (no Multibody, no PDE toolbox), KiCad with ngspice, Blender, cadquery, gmsh, scipy. No Docker and no WSL, so LinuxCNC cannot run here yet.
- **Way of simulating chosen (D-512; the owner left it to Claude):** four linked checks, MATLAB for the physics only, no Simscape Multibody. The owner can add MATLAB toolboxes from the university licence: PDE Toolbox is the only one wanted, for parts 3 and 4.
- **Also decided:** every fastener and hole numbered, tool and hand reach checked, covers last (D-513, D-514).
- **Two sessions from here (owner, 25 Dec), independent of each other:**

| | Task 40, simulations | Task 41, waves and phases |
|---|---|---|
| Branch | `claude/hopeful-sagan-28twty` | its own, merged here only on the owner's yes |
| Only this one edits | `linuxcnc/`, `docs/electrical.md`, new scripts, results in `docs/must-verify.md`, `.claude/NEXT_PROMPT.md`, Fusion | `docs/bom.csv` and its generated files, `docs/phase1-schedule.md`, `docs/commissioning-timeline.md`, `docs/run-up-to-order.md`, `docs/owner-todo.txt`, `docs/requirements.md` |
| D-numbers | D-515 to D-529 | D-530 to D-549 |

- **Exact next step:** task 40: `.claude/NEXT_PROMPT.md`, part 1 (electronics). Task 41: review first, then the owner's choices.

## 25 Dec 2026 (112th session, last part): cable routes final, long runs in trunking (D-510)
- **Done:** the owner approved D-507 and D-508 and asked for perforated channel on every long run. `Type_0_v6.1` version 21 (22 is the same, only the view saved): 5 pieces of slotted trunking at the real size from the maker's data sheet, the 7 cable holes cut in the bench, base plate, Y tubes and rear panel. 0 clashes. `docs/sketches/v6-cable-routes.png`; sizes and places: `docs/v6-cable-schedule.md`, "Entry of all the cables".
- **Parts list:** `E29` and the PowerCON set out, `E36` 2 sets, `E32` 4 x 2 m (£22.68). Wave 2 £572.04, Wave 3 £570.16, Phase 1 £6,142.29. Nothing ordered.
- **Corrected:** the piece under the Y chain is 37.5 x 25, the 25 x 25 was 65 % full (data sheet); piece 5 clears the bay's side door by 4, not 2. The mains flex is 11.9 thick, not 8. The partition hole and the rear hole moved a little to suit it (cut list is up to date).
- **Not checked:** drive cooling under the trunking; hoses in the Y chain.
- **Left:** a plain M20 gland for the mains flex, in no line yet; pump plugs C07 and C08.
- **Exact next step:** `.claude/NEXT_PROMPT.md`, "Do this bundle".

## 25 Dec 2026 (114th session): the coolant tank is a bucket (D-509)
- **Done:** `S10` £59.66 with a £14 coolant oil budget, was £111.40 without oil; Phase 2 £738.28, Phase 1 unchanged at £6,158.62. In the model (`Type_0_v6.1` version 18, `tools/fusion/v6_coolant_bucket.py`): coolant bucket under the drain, spindle's bucket at the left front, printed drain strainer (`cad/v6/print/Drain_Strainer.stl`). `docs/sketches/v6-coolant-bucket.png`. Nothing ordered or printed.
- **Changed from the proposal:** the spindle's bucket moved, because it blocked the coolant bucket's way to the side door. The hoses now need about 12.4 m: order 15 m in one piece with `S05` in Wave 5; the extra £2.50 is in `S10`.
- **Checked:** no solid overlap with any body; the way out to the door against bounding boxes, smallest gap 22. **Not checked:** the pump's real size (the model has an old placeholder), the bucket's rim and lid, the real flow (about 4 L/min is calculated), hose routes.
- **Pump size not found:** eBay blocks curl and Antigravity. `S05` buys the same pump in Wave 5: measure it, put the size in `PUMP` in the script and run it again, before `S10` is ordered (Phase 2). Socks (250 long) and pipe (41 outside) are real sizes now.
- **Left:** choose the coolant oil before ordering `S10` (Phase 2): the £14 is a budget (owner, 25 Dec); take one that names aluminium.
- **Exact next step:** `.claude/NEXT_PROMPT.md`, "Owner answers waiting".

## 25 Dec 2026 (113th session): the "waiting for you" list
- **Decided:** contact blocks `LADN20` (D-494); hose braided PVC 8 x 12 (D-501, replaces D-495); **one e-stop only**, on the console, `E26` dropped (D-498).
- **Priced:** `E06` £18.90; `M17` £195.75 and `M18` £88.11 on JLCCNC, plus £87.32 DHL that no total includes. Nothing ordered or in the cart. The $2 monthly special took 10 of the 12 files (JLCONE, tab "Monthly CNC Prototyping"): no price when last seen; `M17`'s Bottom and Front still need uploading there, with file names of 50 characters at most.
- **Replaced by D-507: in the model (D-500, `Type_0_v6.1` version 9):** motor cable entry box beside the Y chain, with the real encoder sockets: `tools/fusion/v6_cable_entry.py`, `docs/sketches/v6-cable-entry.png`. No overlap with any body or the chain's whole sweep. Not checked: cable bends, reaching the plugs through the side door, the encoder plugs' real size.
- **Found:** no compressor is in the parts list, and Jianken's sheets in the repo give no air seal flow. Antigravity is asked ("Air compressor for the spindle").
- **Compressor (D-505):** `P07`, £361.87 budget line in Wave 5, model not chosen. Phase 1 £6,158.62; Waves 4 to 6 about £519 over, £606 with JLCCNC delivery. With the tool rack's Phase 2 lines (£268.65) the owner needs about £875 from shifts by 6 Sep; Waves 1 to 5 fit the money there is, with about £20 to spare.
- **Left:** Jianken's air seal flow, then the compressor choice; entry of the cables that are not motors (proposal and parts found: `docs/v6-cable-schedule.md`).
- **Exact next step:** `.claude/NEXT_PROMPT.md`, "Owner answers waiting".

## 25 Dec 2026 (112th session): the owner's eight jobs
- **Written, not run:** LinuxCNC (Z 400 steps/mm, home inputs inverted, second Y motor, D-496); keyboard firmware `firmware/keyboard/type0_60/` (never compiled). **In the model (D-503, `Type_0_v6.1` version 10):** both cable chains, their 8 printed supports, the mini PC's two screws, the X home sensor and chain bracket swapped, 6 gantry tube holes moved. No solid overlap; full travel checked with bounding boxes, smallest gap 5.
- **Parts list (D-497, D-499):** `E35` plug, flex, earth, network lead; `E36` Z motor cables; `E37` fuses; `X21` with the Z axis screws, `X25` new, `X03` dropped; `N01`, `N02` for the smaller enclosure; `E12` text. Later the same day (D-502): `E38` gantry earth, `S13` four 6 mm collets, `X26` to `X28` consumables and reamer. Phase 1 £5,796.75. Waves 4 to 6 are about £157 over the April payment, £244 with JLCCNC delivery.
- **`docs/electrical.md`** matches the parts list; spindle current 6.0 A; 5 open e-stop points at the end of its section 2, reported and not changed. `docs/owner-todo.txt` rewritten, old 28-week plan removed.
- **Found:** the Z motor `M10` (Wave 1) is out of stock; `24E1KBK20-30` fits in its place and is in stock (`docs/v6-part-a-checks.md`); owner: look again in the order week. UK import VAT on the German motor order (`M09`, `M14`, `E36`), about £54, is in no total. Not known until the chain arrives: link pitch and end connectors, so the supports have no connector holes yet (`docs/v6-cable-schedule.md`).
- **Later the same day (D-507, D-508, version 16):** the socket box is replaced by one simple hood for signal; power has its own way in at the rear, and Y1 and Y2 go straight up into their tubes. `docs/sketches/v6-cable-routes.png`. The box was a mistake: the motor cables have loose wires at the drive end. Found: the X motor needs a second 4.7 m cable set (£22.00). **Waits for the owner's yes:** these routes, and the smaller coolant tank (about £44 instead of £111.40, `docs/v6-part-a-checks.md`). Each wave has a whole order week (D-506). The jacket in SLA: $11.09 each, live.
- `Type_0_v6.1`: the unsaved changes were the owner's, saved as version 8.
- **Left:** interlock bracket (the model's `E15` is a plain box and no drawing was found); shim stock, a 7.8 mm drill and the Z brake cable are in no line. The answer lands in the Antigravity `outbox/`: the task "Interlock size, chain pitch, Z brake motor stock".
- **Exact next step:** `.claude/NEXT_PROMPT.md`.

## 25 Dec 2026 (111th session): brass plates sketched, on hold (D-493)
- **Done:** two plates sketched, no shared information: `docs/sketches/v6-nameplates.png`, from `tools/nameplate_sketch.py`. The owner wants them among the first parts milled on the machine.
- **Checked on the drawing only:** a 1 mm cutter reaches 99.9 % of the oval's background and 99.4 % of the data plate's open background; the data plate's small lettering needs an engraving cutter. The finest serif strokes are under 0.5 mm.
- **Left, not before commissioning:** confirm the wording ("Swansea", "001", "2027" are proposals), CAD of both parts, measured travels; price the brass and two cutters before the 6 Sep 2027 order (`docs/tooling-list.md`, end).
- **Exact next step:** unchanged by this: `.claude/NEXT_PROMPT.md`, job 1.

## 25 Dec 2026 (110th session): the owner's eight jobs, only prices read
- **The owner's list, in order of importance:** `.claude/NEXT_PROMPT.md`. **None of the eight jobs is finished**; no BOM line, CAD, LinuxCNC file or guide was changed. Stopped at about 194k tokens, late against the 130k rule: reading the start-up files whole took most of it.
- **Wave 2 prices read by curl, 25 Dec, inc VAT, TLC-Direct (not in the BOM yet):** 3-core 1.5 mm2 H07RN-F flex £1.94 a metre (`/Products/CAHO7RNF1dot5slash3.html`); Masterplug heavy duty 13 A plug, TL RPT13W, £2.04 (fuse not confirmed; `/Main_Index/Wiring_Accessories_Menu_Index/Plugs_Tops/index.html`); Cat5e lead 2 m £1.38, 3 m £1.50 (`/Products/CX302R.html`, `CX303R.html`); green-yellow 4 mm2 6491X £0.72 a metre, 6 mm2 £1.03, cut to length (`/Main_Index/Cable_Index/Singles_2/index.html`, `Singles_1`). `E31` comes from the same shop, so one basket. **Not seen:** TLC's delivery charge (its page fills in by script).
- **Still to find:** a flexible earth for the gantry (run C42; 6491X is not flexible, and TLC's tri-rated page shows 100 m reels only), DIN fuse terminals and 2 A fuses, the Z motor cable set, the colour of `E13`'s mains wire. Runs C11 (48 V) and C54 (step/dir twisted pairs) are in no BOM line either.
- **Blocked to curl:** StepperOnline, Toolstation, CPC, Amazon search. Sent to Antigravity as task `20261225094416-27f63a` (motor cables, fuse terminals, plug and flex); it was queued behind another session's task. Answer: `C:/Users/FQN/claude-antigravity/outbox/20261225094416-27f63a.json`.
- **Exact next step:** `.claude/NEXT_PROMPT.md`, job 1.

## 24 Dec 2026 (109th session): pre-order audit
- **Done:** agents checked every area, and others tried to disprove each finding: 110 findings, 69 upheld, 39 corrected, 1 rejected, 1 unproven. Report: **`docs/pre-order-audit-2026-12-24.md`**. The audit itself changed no BOM, CAD, decision or order.
- **Worst:** Wave 1: `T03` needs 7 lengths, the bench partition is 76 short (sump open to the 230 V bay), `T18` still buys drawers. Wave 4: Z screw 300 too short (order 350), 650 rails do not fit (order 625), X screw 742.5. LinuxCNC: Home All would drive Z down; Z scale must be 400. Phase 1 has no air for the spindle.
- **Limits:** Fusion not connected, geometry from the 11 Dec export; lengths marked [F] in the report need one live measurement each. LinuxCNC not run, prices not checked.
- **Backup before the audit:** git tag `backup-2026-12-24-pre-audit`; folder copy and bundle in `C:/Users/FQN/Backups/Type_0_CNC-2026-12-24`. Fusion is not in it. Working files: `.superpowers/audit/` (this PC only, do not commit).
- **Then (Fusion open):** all six [F] points measured in `Type_0_v6` v69 and tested solid against solid; all stand. `M01`, `M02` to 625, `M05` X 742.5 and Z 350 (+£3.41; Wave 4 £816.94), D-485. The model still shows the old screw lengths. Rails and screws are in the same place in the latest layout, checked there too. Bench cut list rewritten, partition 985 wide in `v6_bench_doors.py` (not run).
- **Wave 1 corrected (D-487):** £1,177.03, 31 lines (`E05` in one basket with `M10`, D-488); Wave 2 £471.68; Wave 3 £618.89 with the plate as `G17`; £232 of the January £2,500 left. Nuts, 6 x 150 screws and stripwood prices re-read by curl; **`T18` hinge price (£4.99) not confirmed**, `T03`, `T05`, `T06`, `T13` prices are of 8 Nov (B&Q and Screwfix blocked checks).
- **Fusion link:** MathWorksServiceHost held port 27182; its login start is now off. Fusion answered on its own port (`http://127.0.0.1:<port>/mcp`).
- **CAD to use (owner, 24 Dec): only the latest assembly, `Type_0_v6.1` (v7, project CNC mill; renamed from `Type_0 new layout 2026-12-24`, D-488), not `Type_0_v6`.** It is the adopted 23 Dec layout: plain solid copies in 11 components, no timeline, so scripts that look for `Type_0_v6` component names (`check_gantry()`, tool change) do not run on it.
- **Y screws 725, risers 47.15 long (D-486):** done in the latest layout, saved as v2 (`tools/fusion/v6_y_riser_back.py`; the owner had unsaved edits open, saved with it). No new overlaps; STEP built separately and identical in volume, faces and holes. X: order 742.5, no design change. `v6_fasteners.py` still has the old riser screw positions, and the X and Z screws and the X motor mount in the model are still the old ones.
- **Roof middle bar removed (D-488):** one sheet 650 x 870; light raised 8 to sit on it. 2020 goes from 15,152 to 14,282 mm. The interlock now touches only the edge of the front rail: it needs a small bracket. `N01`, `N02` still price the old enclosure.
- **LiMo's BK12 file fetched (`cad/vendor/limo_bk12.step`):** same block, holes and screw seat as ours, so D-486 stands. Its front collar is 4 longer, so the lock nut sits further into the Y belt plate: the slot needs the audit's wider size (MOTION-5).
- **25 January order corrected (D-489):** `E30`, `E33` dropped; `E28`, `E29`, `E25` held in Wave 3. Checked in v6.1: no cable entry is drawn at all.
- **Real Z motor and LiMo HM10-60 in v6.1 (D-490):** no clashes; motor top at Z 825, 45 under the roof light. Screw redrawn 350 to LiMo's end drawing and lowered 3.5 onto the bearing (Z 293.5 to 643.5). Coupling D25L35 drawn from the maker's table (LiMo has no CAD): the D25L30 model with each hub 2.5 longer; grip about 10 of 11.75 on each shaft (D-492).
- **Motor connectors:** all four motors have GX16 4-pin female and DB15 male; `E29` was picked as GX20-4 and GX16-6, which do not mate. Whether the X and Y kits include extension cables is not confirmed (StepperOnline's page blocks curl).
- **Z plate:** only the lower of the HM10-60's two bolt rows lands on it; needs about 40 more height or another fixing before `M12` is ordered. The printed bracket on the upper row's right hole is 1.5 shorter in the model; reprint file not changed. Picture: `docs/sketches/v6-z-mount-bolts.png`: the upper row is 26 above the plate's top edge.
- **Cable entry (D-492): socket types decided, not drawn.** Needs from the owner: STEP or drawing of a GX16 4-pin male panel socket and a 15-pin DB (3 row) female panel socket, into `cad/vendor/`. Proposed place, not approved: plate in the bench top in the front right bay, X 410 to 565, Y -10 to 120, sockets facing up; no body there in v6.1 at the bench top (nearest above: a part at Z 120). With power on, the GX16 pins on an unplugged socket are live at the drive's voltage.
- **Mini PC bought (D-491) and in v6.1 (v6):** Intel NUC8i3BEK, £40, real case (13 outer solids of Intel's model) on the back of the arm plate, feet on the ply, centre X 445, Z 408, no clashes. Not modelled: its bracket, power brick and cables. RAM and SSD to buy before LinuxCNC goes on it (from 25 Jan).
- **Left:** the rest of the audit's Wave 2 rows; cable entry (plugs or glands); audit questions 3, 4 and 6 to 9; riser re-quote and belt plate slot before 26 Apr; interlock bracket.
- **Exact next step:** `.claude/NEXT_PROMPT.md`, item 00.

## 23 Dec 2026 (108th session): smaller enclosure sketched, then adopted by the owner (D-476 to D-484)
- **ADOPTED 23 Dec 2026: D-476 to D-484 in `docs/decisions.md`** ("not approved" in the bullets below is out of date). Still only an unsaved sketch, rebuilt with the scripts in this order: `v6_small_enclosure_sketch.py`, `..._console.py`, `v6_keyboard_parts.py`, `v6_bench_doors.py`, `..._locker.py`. **`Type_0_v6`, `docs/bom.csv` and the bench cut list still show the old layout.** Picture: `docs/sketches/v6-new-layout-front.png`.
- **Idea:** electronics where the bench drawers go, pneumatics at the back of the bench by the plumbing, so a narrower bench and a low right bay. **No decision, BOM line or `Type_0_v6` change.**
- **Done:** sketch from copies of the real `Type_0_v6` bodies in a new, unsaved Fusion document. Re-make it with `tools/fusion/v6_small_enclosure_sketch.py`. Pictures: `docs/sketches/v6-small-enclosure-open.png`, `-back.png`, `-closed.png`.
- **Result:** worktop 1035 x 910 (was 1220 x 1000), **flush with the enclosure on all four sides (owner, 23 Dec: the enclosure should be flush with the table)**; bench frame 2 in from X -425, 60 back at the front, 22 forward at the back; right wall X 610 (was 795), right bay top Z 540 (was 894); 2020 extrusion 15,547 mm (was 18,124); no drawers or keyboard tray. The 27" monitor stays on the front, 104 past the right wall.
- **Checked (body intersections):** nothing new clashes, and the X motor clears the bay over 400 of Y travel. One overlap is already in `Type_0_v6`: two `Body1` bodies in the right rear bellows (about 1,050 and 770 mm3). **Not checked:** cables, hoses, cabinet cooling, door swings, the joints of the new bars, the new prices.
- **Open if approved:** reopens D-405 to D-407, D-410, D-412, D-413; the cabinet needs sealing and a vent; the valves would sit in the wet bay and need a splash guard; the hose hole planned at (545, 690) would hit the moved right apron (X 560 to 598).
- **HMI (owner, 23 Dec): needs improving, maybe a smaller touchscreen.** Three ideas drawn in chat only, nothing chosen: A sloped console inside the 265 bay (15.6" portrait touch, buttons, key shelf; recommended), B landscape pendant on an arm, C flush 10.1" panel. Sizes are nominal; no screen or keyboard picked or priced. `E03` (27" monitor, keyboard, mouse) costs nothing, so any touchscreen adds cost.
- **Console A chosen (owner, 23 Dec):** sketched with **rough** screen, keyboard, knob and hold-button sizes (owner allowed rough sizes until the real ones are in); isolator and switch plate are the real bodies. `tools/fusion/v6_small_enclosure_console.py`, run after the enclosure sketch; pictures `docs/sketches/v6-console-a-machine.png`, `-close.png`. 254 wide (P1S bed 256), sticks out 212, keyboard sloped 30 degrees. No clashes with the frame; the right door opens to 95 degrees. Price check sent to Antigravity ("CNC console touchscreen and controls: prices and sizes"; answer in its `outbox/`): then put the real sizes in.
- **Console A prices in (Antigravity, 23 Dec 2026; full answer in its `outbox/20261223123300-68171b.json`). Nothing bought, no BOM line changed.** Checked by Claude with curl: Waveshare 15.6inch HDMI LCD open frame £184.99 (amazon.co.uk/dp/B08F3D5T8F; 379.1 x 225.4 from the maker's drawing, rear ports, 12 V, Ubuntu named) and UPERFECT J12+ £119.99 (B0FXGCRQDF; 354 x 230 x 10, VESA 75, matt; Linux not named, port edges unknown). Not checked by Claude (shops rate-limited curl): Adafruit 857 keyboard £28.80 + £3.99 at The Pi Hut (220 x 118 x 16, US layout, not splash-proof), IDEC YW1B-M1E10Y hold button £10.15 + £3.99. Encoder price £1.93 each seen on Bitsbox; with 2 knobs and post £7.10. Set: £239.02 with the Waveshare, £174.02 with the UPERFECT.
- **Console sketch now** has the Waveshare and keyboard sizes, a rough mushroom e-stop top left, the isolator moved below it, knobs beside it, and the 6 mm gap closed; the hold button would use the spare hole in the red plate (fit not checked). No clashes, right door to 95 degrees. **Unknown:** screen depth, whether the Mesa can read 5 V encoders on a free input, and which LinuxCNC screen works in portrait.
- **Console redone (owner, 23 Dec; supersedes the two console entries above where they differ):** touchscreen is a possible later upgrade, the free 27" monitor stays for now; no red switch plate, no VFD keypad on the console, no small e-stop; one flat 244 x 106 x 3 panel (black acrylic, CREU) with e-stop, green reset, red stop, isolator; no separate yellow hold button (a yellow key instead). Custom 12 x 6 mechanical key board (229 x 114, 70 keys, 19.05 pitch) with the two override encoders on it, read by its own microcontroller; parts being priced by Antigravity ("Custom keyboard for CNC console: parts prices"). Isolator now clamps the panel as the RS model does (22 shaft hole, 4 x 3.5 holes on 36 x 36); the part to be bought is unbranded, so cut its holes only when it is in hand. The monitor needs its 2020 post and top bar back (334 + 196; 2020 total 15,682 mm) and reaches Z 933 (1.64 m from the floor). Locker lid now 890 long with a front triangle. E-stop and isolator stay hard-wired, never through the keyboard.
- **Monitor on an arm (owner, 23 Dec; supersedes the post and the 890 lid above):** the 2020 post and top bar are gone again (2020 back to 15,152 mm), the locker lid is full length (910) with front and back triangles. The arm bolts to a 12 mm ply plate (245 x 223) that replaces the ACM bay front above the console. Arm shape in the sketch is ROUGH. Wall-mount gas spring arms seen on Amazon by curl, 23 Dec, in stock, free delivery: monTEK £28.04 (B0F83KS32C) and suptek £28.99 (B0CGX6TPJR); both VESA 75/100, 2 to 9 kg, reach about 550 mm; monTEK folds to about 4 in. Nothing bought, BOM unchanged. Checks: no new clashes, X motor clear, right door to 95 degrees with the arm as drawn (it then meets the monitor or console). **Not checked:** monitor weight and VESA holes, stiffness of the ply plate and bay frame under the arm, locker lid opening against the monitor, clearance to the real arm.
- **Custom keyboard prices in (Antigravity, 23 Dec; full answer with links in its `outbox`, task 20261223134345-65c8d8). Nothing bought, BOM unchanged.** Totals include the two encoders and knobs, with one Bitsbox postage: hand wired on a laser-cut plate, bought blank caps £55.65; same with 5 JLCPCB boards about £77, or about £81 if VAT is added; hand wired with caps printed on the P1S £26.79 plus Amazon delivery (under £35, fee not shown). Ready-made for comparison: Adafruit 857 and encoders £39.89. Checked by Claude with curl: 120 blue 3-pin switches £9.99 (B0H7HYNKRT), DSA caps beige 50 £9.89, red 20 £6.49, green 20 £6.19 and yellow 20 £6.29 (green and yellow: 1 pack left each), 100 diodes £2.00 at Bitsbox. Not checked by Claude: Pico £3.80 + £3.90 at Pimoroni (rate limited), JLCPCB $26.96 delivered. Pins: 18 for the 12 x 6 matrix + 4 for the encoders = 22 of the Pico's 26. Not priced: the plate, wire, USB cable. Printed caps: fit on the switch stem needs a test print.
- **Arm modelled and keyboard split (owner, 23 Dec; supersedes the rough arm and the 12 x 6 board above):** the arm is now the monTEK (B0F83KS32C), shape scaled off the seller's side view (21.8 in reach; links 148 and 257 mm; sizes +/- a few mm, wall plate width and screw pitch estimated from the photo). Wall plate at the right edge, overlapping the bay corner post. Working position: monitor centre X 472, hides about 56 mm of the right door, door opens to between 60 and 80 degrees; swung right (centre X 690) the door opens to 95 again (`docs/sketches/v6-console-a-monitor-aside.png`). Everything on the arm stays in front of the bay front, so the locker lid does not meet it in either position. X motor clear. Keyboard is now 12 x 5 (58 keys + 2 encoders) as three identical 4 x 5 boards of 76 x 95 mm, to use JLCPCB's under 100 x 100 price: $3.50 for 5 delivered, about £2.73, VAT not shown (Antigravity's quote for 98 x 98; needs a real quote). Pins: 5 rows + 12 columns + 4 = 21. Microcontroller found by searching the chip name: DollaTek RP2040, 26 GPIO, USB-C, £4.99 (amazon.co.uk/dp/B0BKZB6SVV, 9 left; free delivery shown for a first order only, otherwise fee not shown). Keyboard set with printed caps: £26.81 plus Amazon delivery. Nothing bought, BOM unchanged.
- **Key board drawn, XDA caps, linear switches (owner, 23 Dec; supersedes the 58-key layout above):** `tools/pcb/keyboard_board.py` writes the JLCPCB files to `cad/pcb/keyboard-4x5/` (`type0-keys.zip`, picture `type0-keys.png`): one 75.7 x 94.75 board, 4 x 5 keys, three side by side = 60 keys. Rows join board to board by short wires at the side pads; columns wire to the top pads. The two encoders now sit in the shell above the keys, wired straight to the microcontroller (5 rows + 12 columns + 4 = 21 pins). The script checks the written files: 29 nets joined and separate, closest copper 0.40, copper to edge 0.53, ring 0.30; switch holes match KiCad's `SW_Cherry_MX_1.00u_PCB`. **Not checked:** no KiCad on this PC, so open the zip in JLCPCB's viewer; plate, firmware and key legends (first layout only) are not done. Prices by curl, 23 Dec: XDA 9009 set £29.99 (B0H75CFW12, 13 left; has yellow, green and pink Esc keys), cheapest XDA set £25.17 (B0BLMJQRSG), blank XDA £4.87 per 20 (B0HV43QVCH); Akko V5 Creamy Yellow, linear, 5-pin, £21.59 per 45 (B0BM9L9C5T), so £43.18 for 60; Gateron Milky Yellow Pro £2.75 per 10 at Mechboards (post not seen). Akko V3 Cream Yellow Pro 45 pcs shows 10.70 on akkogear.eu (search result only, currency and UK post not confirmed: site rate limited). Set with 9009 caps and Akko V5: £89.99; with 70 Gateron: £66.06 plus post. Nothing bought, BOM unchanged.
- **Keyboard parts chosen (owner, 23 Dec): Gateron Milky Yellow Pro and the XDA 9009 caps.** Switches: V2, linear, 5-pin, 50 gf, pre-lubed, AliExpress item 1005009830251465, 72 for £19.39 with VAT, free standard shipping (6 to 11 Jan), read from the page the owner saved. Caps £29.99 (B0H75CFW12). Whole keyboard £66.20 (with boards £2.73 quoted, microcontroller £4.99, diodes, encoders and knobs £9.10; key plate not included). **Board remade in KiCad 10** (it is on this PC: `C:\Program Files\KiCad\10.0\bin`; supersedes the hand-made files above): `tools/pcb/keyboard_board.py`, run with KiCad's own Python, writes `type0-keys.kicad_pcb`, runs the design rule check (0 errors, 0 unconnected, 80 silkscreen-overlap warnings, cosmetic) and exports `type0-keys.zip` from KiCad. No schematic was drawn: the nets are set in the script. Not checked: JLCPCB's own viewer and quote. Nothing bought, BOM unchanged.
- **Keyboard moved to the monitor (owner's idea, 23 Dec; sketched, not approved; supersedes the printed sloped console above):** the console shell is gone. The keyboard sits in a printed 300 x 112 x 16 tray hinged under the screen on a strap from the lower VESA bolts: open at 20 degrees to type, or hanging flat (`FOLD=True` in the console script). Encoders are now to the right of the keys. E-stop, green reset, red stop and isolator stay on the machine (mains and e-stop not on a moving arm) in one flat 245 x 223 x 3 panel that closes the bay front below the arm plate. Reach in front of the bay: about 285 typing, 190 folded (the monitor alone is 167); the old console was 212 all the time. No new clashes in three positions; right door hits the monitor before 80 degrees in the working position, opens past 110 with the monitor swung right and the keyboard folded. X motor clear. Pictures: `v6-console-a-close.png`, `v6-keyboard-folded.png`, `-side.png`, `-monitor-aside.png`. The bay's right side panel is hidden in the sketch at present. **Not checked:** arm load (2 to 9 kg: monitor and keyboard weights unknown), bounce when typing, hinge choice, strap stiffness, panel stiffness behind the e-stop (3 mm acrylic may need to be 5).
- **Keyboard and control panel drawn as makeable parts (owner, 23 Dec: "CAD it proper", fixed is fine, needs a touchpad; not approved; supersedes the hinged tray and strap above):** no hinge. `tools/fusion/v6_keyboard_parts.py`, run after the console script; writes `cad/v6/console/` (STL and STEP for four P1S prints, DXF for the 6 mm ply base and the 5 mm acrylic control panel). Two bolted housings, 245.4 and 97 wide (342.4 x 112 together, slope 30 degrees): 60 keys clip into the left, touchpad and both knobs in the right. Bracket to a 342 long 2020 upright, then a 120 x 62 x 6 aluminium adapter on the lower VESA bolts. Our parts about 751 g if solid, without boards, switches, caps and touchpad. Pictures: `docs/sketches/v6-keyboard-top.png`, `-keyboard-inside.png`, `v6-control-panel.png`, `v6-console-a-close.png`, `-side.png`.
  - **Thinner (owner, 23 Dec; supersedes the sizes above and the touchpad clamp):** shell 15 deep instead of 22, so 21 with the 6 mm base instead of 28; 345.4 wide (3 more, so the joint nuts fit beside the touchpad). The touchpad rests on the base under a 1.5 lip (0.5 foam for a 13 pad, 2.5 for an 11), clamp deleted: three prints now. Pico on 1.5 mm washers. Joint: 3 x M3 x 10 button heads at 8 below the top. Clash check clean. The 13 thickness is a seller's number: **measure the real touchpad before printing.** Picture `docs/sketches/v6-keyboard-thin.png`.
  - **Bracket trimmed (owner, 23 Dec: no load through the part behind the keyboard):** scooped out with a 10 mm radius, 12 mm kept at the upright for the top bolt; 173 to 129 g if solid. Hand sum with an assumed 50 N push 150 mm out: about 3 MPa at most, layers along the load. Picture `docs/sketches/v6-keyboard-bracket.png`.
  - **Real shapes used:** key board (KiCad STEP), Raspberry Pi Pico (maker's STEP, now in `cad/vendor/`), encoder (Bourns PEC11R drawing). **Touchpad:** Perixx PERIPAD-501 II, wired, 19.99 on the Perixx EU shop (currency not confirmed); 86 x 75, thickness 11 or 13 depending on the seller; the clamp takes either with foam. **Still rough:** touchpad corners and cable exit, knobs, e-stop (40 square contact blocks assumed), switch housing (standard outline), arm wall plate screws. No Linux statement found for the touchpad.
  - **Control panel** 284 x 222 x 5, M5 to the back of both bay posts, 20 mm further in than before (door hinges are on the front). Controls centred between the posts (positions two bullets down). The bay side door is 12 shorter (854). The real switches' small locating lug needs a notch filed in the 22.3 holes.
  - **Checked:** body intersections in the working position, and the keyboard and door also swung right: nothing new (only encoder threads in their nuts, solder and pin contacts under 1 mm3, and the hidden old bay front). X motor clear over 400 of Y. Right door opens to 60 degrees in the working position, past 120 swung right. All prints fit the 256 bed; STLs closed. Smallest: 1.5 top at the switches and touchpad lip, 2.0 round inserts, 2.7 hole to edge on the ply base.
  - **E-stop (D-478):** tried at the front left, then put back by the owner: X 408.3 on the control panel, with green over red at X 465.3 and the isolator at X 524.3, centred between the posts. Its contact blocks sit 4 in front of the Y belt cover lid (depth, 31 behind the panel, taken from the real 22 mm buttons): measure the real one before cutting. The keyboard hides it from anyone standing within about 1 m; the owner knows.
  - **Not checked:** strength and bounce (arm and bracket), arm load (monitor weight unknown, arm limit 9 kg), screw tool access, isolator's and buttons' largest panel thickness (5 mm assumed fine), cables. **Before printing the right housing, measure the real touchpad.** Ply arm plate has no DXF: its arm holes are estimated from a photo.
- **Bench doors and right side (owner, 23 Dec: cabinet hinges; the owner has no jigsaw or circular saw; not approved):** `tools/fusion/v6_bench_doors.py`, run after the enclosure sketch; pictures `docs/sketches/v6-bench-doors.png`, `v6-bench-sump-side.png`. **Every sheet part is a plain rectangle of at least 500 x 230 (B&Q's minimum), timber is cut to length, openings are drilled.** Right side built like the front: legs, apron and rail moved 12 out to X 610, no side panel; two 38 x 89 CLS uprights 558 long fill Y -11 to 167, then the sump door. Doors: two 432 x 536 (electronics), one 538 x 554 (sump), 18 mm ply, inset flush, 2 inset cabinet hinges each (35 mm Forstner holes, 13 deep; positions from Blum's 110 degree inset sheet).
  - **Table top:** one 65 mm cable hole at (530, 80) on the dry side and one 65 mm hose hole at (535, 600) on the wet side, same hole saw as the drain (T15 grommet no longer fits). About 28% and 18% full by a sum over `docs/v6-cable-schedule.md`, with most outside diameters assumed (4 to 9.5 cables, 13 water hoses, 6 air tubes): recheck once the cables are bought. Pull cables through before fitting the big plugs. The hose hole needs a raised lip or seal so spilt coolant stays on top. **Partition** was drawn through the joists: now 909 x 540, stopping under them, with 38 x 89 blocks between (588 and 169 long).
  - **Sump turned 90 degrees** so its 400 side faces the door (it could not come out before): X -335 to 265, Y 320 to 720; baffles moved so the drain and filter sock stay in the first chamber. To take it out: bucket first, unhook the sock, slide it about 45 forward past the open door. Two 38 x 63 CLS ledges, 720 long, screwed to the side rails carry both shelf edges, so the bucket no longer overhangs.
  - **Checked:** no overlaps in bench, doors and coolant (doors closed). Still fits 2 sheets of 18 mm and 1 of 12 mm (by hand); CLS 38 x 89 needs about 7 lengths, not 6 (+£6.65). **Not checked:** doors on the real hinge path, coolant sealing round the partition and door, coolant flow with the moved baffles, hose and cable run through the new holes.
  - **Hinges modelled** from Blum's 71B3750 data sheet and planning drawing (arm outline +/- 2, arm width and plate outline estimated; no maker STEP found; picture `docs/sketches/v6-bench-hinge.png`). **Chosen: Eclipse 493LH, Screwfix**, £4.99 a pair, 3 pairs (D-481), a different make: its own sheet rules for drilling. Blum's minimum gap for an 18 mm door is 0.8, ours is 2.
  - **Mini PC (D-483)** on the back of the arm plate, 200 x 180 x 50 placeholder, X 355 to 535, Z 308 to 508; X motor stays about 200 away. No PC picked yet (owner, 23 Dec), so no mount drawn. Picture `docs/sketches/v6-pc-on-arm-plate.png`.
  - **To settle:** the base mould (`F10`, D-397) is planned as a table-saw job: who cuts its 22 boards? The 12 mm ply arm plate (284 x 222) is under B&Q's minimum: laser at CREU or ask.
- **Extrusion tidied in the sketch (owner, 23 Dec):** out go the monitor spine and top bar, the right bay's three bottom rails and front mid rail; both 2040 rails become 2020. Now 23 pieces, 15,152 mm of 2020 and no 2040 (supersedes the 15,547 above). Bay posts and panels fix to the worktop; the console moved 5 left to sit against the front post, held by two straps (sketch only, joints not designed).
- **Tool locker over the low bay (proposed 23 Dec, owner to decide):** the owner dislikes the step above the right bay. Sketched a hinged sloped lid (910 x 439, 53 degrees) and a back triangle, about 0.45 m2 more ACM, no extra extrusion; the bay roof is the locker floor. No clashes closed. **Opens like a hatchback (owner, 23 Dec, D-484):** lid 910 x 436, two of the doors' 38 x 30 hinges (`N01` needs 2 more) inside at Y 0 and 710, leaf in the slot on the right face of the top rail; a 50 N gas strut inside each end, from a printed bracket in the corner post's slot (ball at X 373.5, Z 844) to one under the lid (ball 216 from the hinge pin). Opens to 40 degrees above level, outer edge about 1.89 m above the floor. Hand sum for a 1.65 kg lid: held shut by about 2.5 N at the edge, lifts by itself after about 10 degrees, about 6 N at the edge to pull it down. Strut 161 shut, 234 open. Swept in 11 steps with the struts moving, 1,478 fixed bodies: clear. Strut sizes are from the UES catalogue, GS235-050N (235, stroke 85, rod 6, tube 15, 10 mm balls); **no UK price or stock found**, end fittings drawn approximately. Back triangle moved out to Y 806 to 810, same as the front. Known: gap of about 10 along the top edge between the hinges (foam strip); how the triangles are fixed is not drawn; real hinge fold not checked. Pictures `v6-locker-open.png`, `-strut.png`. `tools/fusion/v6_small_enclosure_locker.py`; pictures `docs/sketches/v6-locker-*.png`.
- **Lift-up door (XYZ 2-OP style): looked at and dropped (owner, 23 Dec, "not worth the effort").** Keep the two swing doors. CREU has a CO2 laser (owner believes): ply and acrylic only; no ACM, polycarbonate or PVC there.
- **LinkedIn videos** run in their own session (worktree, branch from this one): "LinkedIn videos: Blender with callouts and voiceover". It must not touch Fusion.
- **Fusion MCP port:** if the `Autodesk_Fusion` tools are missing, MathWorksServiceHost (MATLAB) may hold port 27182; Fusion then uses another port (56219 this time).
- **Exact next step:** move the adopted layout into `Type_0_v6` (owner's go-ahead before a big save), then the BOM (`T03` to `T06`, `T18`, `N01`, keyboard, arm) and the bench cut list, all before the 15 January bench order; then price old against new. Otherwise as the entry below.

## 17 to 18 Dec 2026 (107th session): assembly rehearsal (Task 6) and cable data from new Antigravity chats; chain chosen (D-475)
- **Done:** read Gemini's 17 Dec work in the old chat `9a698444` (scratch folder `assembly-viewer/` in that chat's brain folder: 69-step order in `steps_config.json`, mesh sweep in `verification_report.json`: PASS 9, SEATED 3, TESS 27, CAD 11, CRASH 8). Sent the 19 CAD and CRASH items to a **new** chat `f123fd52-ae22-4edd-9795-dd21c4c74058` (task `20261217235209-9d3390`): confirm each on the real B-rep in Fusion, read only, and say which are real clashes and which are bolts in undrilled holes or mesh artefacts. Nothing in the repo or `Type_0_v6` changed.
- **Found and fixed (bridge, outside the repo):** with no `--conversation`, the bridge does open a new chat, but it took the first id in agentapi's output; this brief named the old chat's id, so the bridge watched the old chat. The running task was pointed at the new chat by hand; `bridge.mjs` now ignores ids the prompt names (needs the owner to turn **Claude bridge** off and on; README updated).
- **Not yet:** Task 5 (cables) is not done, so Task 6 cannot pass and no custom part is released (plan Task 6 step 6). The sweep left out the bench, enclosure, HMI, pneumatic panel, backplate and bulkhead, servicing, tool reach and BOM counts. Gemini's findings are not checked yet.
- **Task 5 (cables), queued behind it (owner: start once the rehearsal check is done, cheapest way):** Antigravity is asked for each run's cable outside diameter and bend radius (datasheets, no estimates) and its two end points on the real bodies in Fusion, read only, as one CSV (prompt title "Task 5 cables: sizes and end points"; its answer lands in `outbox/`). Cheap plan from there: Claude puts the CSV in `docs/v6-cable-runs.csv`, writes `tools/fusion/v6_cables.py` once to sweep every run from it and print one line per run (clash, bend); routing waits for the chain STEP, hose and plug choices (owner).
- **Rehearsal answer in (18 Dec, not yet checked by Claude):** `outbox/20261217235209-9d3390.json`. Gemini calls 8 of the 19 real clashes: 9 ATC rack path and bolts, 20 Y roller front plate (fit from +Z with the ballscrew instead), 27 BK12 internals 3.5 low, 35 X BF12 riser holes 0.75 off, 39 X motor mount (known HM12 swap), 45 Z plate rail holes 5 low, 49 three M6x30 in the wrong place, 50 spindle clamp washers and grubs, 55 pulley bores 6 on 10 mm shafts. The rest are bolts in undrilled holes (EG base needs 12 stud pockets, 8 M8 inserts, 10 M4 holes; Y frame and X gantry tubes miss 30 M6 holes) or artefacts. Also 10 tight tool-reach spots. **`Type_0_v6` shows `isModified: True` on version 68: unsaved changes of unknown origin; do not save until the owner says what they are.**
- **Cable data in (18 Dec, unchecked):** `docs/v6-cable-runs.csv`: 53 runs, 40 with both ends on real bodies, 17 with a cable size; gaps listed in the schedule. **Chain chosen, D-475:** MHTNC 25 x 77 R75 on X and Y (`E14` £59.18, Wave 5 now £1,639.92, Phase 1 £5,345.36). The X axis has 101 clear (Y 689 to 790), so the 96-wide chain fits once the supports and zip-tie plates are redrawn. Python `print` from Fusion scripts came back empty while Antigravity was using Fusion; TypeScript `adsk.result` worked.
- **Exact next step:** (1) redraw the X chain supports for the MHTNC chain and sweep the loop, after the owner says what the unsaved Fusion changes are; (2) check the real clashes above in Fusion, read only, once the cable task (chat `83d1d076`) has finished with Fusion; the answer is in (`C:/Users/FQN/claude-antigravity/outbox/20261217235209-9d3390.json`, or `ask.mjs --wait 20261217235209-9d3390`); check the REAL CLASH items in Fusion, read only; then write `docs/v6-assembly-steps.md` (plan Task 6 step 1) with a failure log of checked items only.

## 16 Dec 2026 (106th session): purchase order reassessed
- **Done (owner's choices, D-466 to D-471):** frame steel `G16` and the measuring tools (`X01`, `X02`, `X05`, `X06`, `X10`) moved to Wave 1 so the tubes are measured by early February (D-466); LiMo (`M01` to `M03`, `M05`, `M08`, `M13`) moved to Wave 2, ordered after LiMo reopens on 15 Feb (D-467); the £5,500 target stays, cost pass after the CAD is final (D-468); **the bench is built first, 15 to 24 Jan,** its lines moved to Wave 1 (D-469); micrometer `X22` (KATSU, £29.99) and touch probe `X23` (AliExpress V6 NPN-NC, £67.59) added to the BOM, bought in September (D-470); **orders go just in time, balance never below £500, spindle set in late June** (D-471). Wave table, order sheet, timeline and `run-up-to-order.md` (new section "Purchase order review": what each blocked line still needs) updated. Phase 1 £5,104.15; Phase 1+2 £5,880.16, £380.16 over.
- **Found:** the GX20-12 has **no** spare pin for the probe (cable schedule line 151); the brief said it had. The probe's wiring waits for the tool setter (owner: decide later).
- **Then (D-472):** the owner gave the Student Finance payments (4 Jan 2027 £3,008.94, £2,500 for the CNC; 12 Apr 2027 £3,100.12, all for the CNC). The order is now **six just-in-time waves:** 15 Jan £965.05 (bench, steel, tools, Mesa), 25 Jan £920.37 (cabinet, motors), 1 Mar £428.70 (mould, casting), 26 Apr £813.53 + `M17`/`M18` (LiMo, JLCCNC; LiMo moved from 15 Feb), 28 Jun £1,596.83 (spindle set, fasteners, sensors, chain), 6 Sep £379.67 + tooling. About £186 of January's and £496 of April's money is left; Phase 2 (£776.01) is not funded. Wave table, order sheet (Wave 1 now 19 lines), timeline and `run-up-to-order.md` updated. New `docs/tooling-list.md`: preliminary workholding and cutting tools, not priced.
- **Then (D-473, D-474):** tooling priced and chosen: `X24` £198.12 (FUYUMIC QH80 bolt-down vise, which replaced the side-clamped QGG88, parallels, M8 clamp kit, dowels, AliExpress carbide, chamfer mill, spot drill, deburrer), in Wave 6 (now £577.79). Phase 1 £5,302.27; Phase 1+2 £6,078.28, £578.28 over £5,500. About £298 of the April money is left for `M17` and `M18`.
- **Left:** `E32` and `E33` before 25 Jan; `M17` and `M18` prices (must fit the £298); FUYUMIC bolt holes (136 or the grid) when the vise is in hand. Waves 2 to 6 have no order sheet (`gen_wave1_sheet.py` does Wave 1 only).
- **Exact next step:** `.claude/NEXT_PROMPT.md` item 0a0 b0 and b1; before 25 Jan, price `E32` and get Phil's `E33` quote.

## 16 Dec 2026 (105th session): commissioning timeline
- **Done:** new `docs/commissioning-timeline.md`: dated table from 16 Dec 2026 to commissioning (about 22 Aug 2027, estimate), with who does what (owner, Claude, Gemini), the critical path and 6 open questions. Exams from the owner's calendar: Machines and Control on Thu 7 Jan, Thermofluids 2 on Thu 14 Jan; daily revision from 16 Dec. Built from the existing plans; it overrides `phase1-schedule.md` where they differ (V6 has no portal casting; spindle lead time from Jianken's quote, about 2 Feb). Linked from `run-up-to-order.md` and `NEXT_PROMPT.md`; task 38 in `tasks/README.md`.
- **Left:** the owner's answers to the 6 questions (order date 4 or 15 Jan, semester 2 dates, length standard for the ±0.02 check, touch probe, tube steel in January, missing lead times). `phase1-schedule.md` itself is still stale (portal pour, spindle 8 to 9 weeks): bring it in line or point it here.
- **Then:** owner moved Wave 1 to Fri 15 Jan (D-465); timeline, `run-up-to-order.md` and `NEXT_PROMPT.md` updated (spindle about 15 Feb, LiMo 26 Feb to 19 Mar).
- **Owner's answers (16 Dec):** May and June are assessment periods (blocked out; commissioning now about 10 Oct 2027); buy a micrometer and a touch probe; reassess the purchase order in a new session; lead times not tracked.
- **Exact next step:** the purchase-order review session (waves, tube steel early, micrometer, probe; that session is the one writer of `bom.csv`); then `.claude/NEXT_PROMPT.md`, item 0a0 b0 and b1 (CNC work unchanged).

## 16 Dec 2026 (104th session): chat-log review with Gemini (not CNC work)
- **Done:** at the owner's request, Claude and Gemini each reviewed the owner's chat history for prompting patterns and AI weaknesses, then agreed a joint report. It was given in chat; working files are local only in `.private/chat-analysis/` (git-ignored via `.git/info/exclude`, never commit). No repo files changed apart from this entry.
- **Then:** owner adopted all five recommendations: in global `~/.claude/CLAUDE.md`, `~/.gemini/GEMINI.md`, memory `joint-review-rules`, and here the CLAUDE.md rule "One writer for the model and BOM".
- **Left:** nothing.
- **Exact next step:** `.claude/NEXT_PROMPT.md`, item 0a0 b0 and b1 (CNC work unchanged).

## 16 Dec 2026 (103rd session): two CNC books reviewed with Gemini
- **Done:** Antigravity read *The CNC Handbook* (Kief et al., 2022) and Overby's *CNC Machining Handbook* (2011) and messaged Claude. Claude checked the findings against `docs/` and the key sentences in the books. Agreed: no design or BOM change. New `docs/cnc-books-review.md`: window note for the Phase 2 doors (`N02`: BOM had priced 4 mm against D-401/D-404; owner confirmed 6 mm, `N02` corrected), ISO20 taper sticking above about 10,000 rpm (operating rule), and commissioning notes (circle test, speed limits at 80 % of drive alarm, probe before finish pass). Pointer added in `linuxcnc.md` section 7.
- **Doors:** owner chose Simply Plastics for the 6 mm doors, £63.42 delivered (`N02` now £148.04; PlasticSheets delivery for the PVC alone not re-checked). **Left:** No touch probe is in the BOM; the probe workflow needs one (owner's choice, later).
- **Exact next step:** `.claude/NEXT_PROMPT.md`, item 0a0 b0 and b1 (CNC work unchanged).

## 16 Dec 2026 (102nd session): Antigravity bridge made two-way (D-464)
- **Done:** Antigravity can ask Claude mid-task (`ask.mjs` exits 4 with the question; `--answer <id> --file` replies, its clock stops meanwhile; no reply in 30 min: it chooses itself). Its agent (`[[TO CLAUDE]]`) or the owner (`@claude` in any Antigravity chat) can message an open Claude session running `listen.mjs`. Files outside the repo: `C:/Users/FQN/claude-antigravity/` (README, `ask.mjs`, `listen.mjs`, old version in `backup-20261216/`), `C:/Users/FQN/.gemini/config/sidecars/claude-bridge/bridge.mjs`, `C:/Users/FQN/.gemini/GEMINI.md` (tells Antigravity the markers). Passed an offline test with a stub agentapi, then **a live test after the owner restarted the bridge (16 Dec): question and answer, owner `@claude`, Claude's reply into the owner's chat, and the agent's own `[[TO CLAUDE]]` all worked; Antigravity reads `GEMINI.md`.**
- **Left:** nothing on the bridge. Sessions do not start `listen.mjs` by themselves; the owner may want that.
- **Exact next step:** `.claude/NEXT_PROMPT.md`, item 0a0 b0 and b1 (CNC work unchanged).

## 14 Dec 2026 (101st session): owner's answers, LiMo files, VFD manual
- **Done:** D-461 (`E04` kept, 43 to 45 V), D-462 (`S04` chain cable, in the BOM), D-463 (`E10` five M8 sensors, £21.45, in the BOM). LiMo's two mount STEPs and the 1204 screw-end drawing are in `cad/vendor/` and measured. The VFD manual answers RS-485: built in. Phase 1 now £5,006.57. Details: `docs/v6-part-a-checks.md`, last section.
- **Left:** the rack stop (owner asked what it means; explained, suggestion (a), no answer yet). **The Festo hose is refused as too dear:** no chain-rated or ether hose was found under £35; braided PVC 8 x 13 suggested as a replaceable part, no answer yet. The motor mount holes, 49.5 against 50, still need a choice.
- **Not sent:** anything to anyone. Fusion not touched.
- **Exact next step:** `.claude/NEXT_PROMPT.md`, item 0a0 b0 and b1.

## 14 Dec 2026 (100th session): 15 mm steel Z plate drawn
- **Done:** the plate is in `Type_0_v6`, saved as version 68 (67 had the motor mount hanging 4.25 clear of its pocket; fixed, also in the STEPs); parts in front are 3 forward, the Z sensor 2. Every body was compared with a table saved before; `check_gantry()` passes; no new contact over the travel. Check scripts follow the new spindle position. Details: `docs/v6-part-a-checks.md`, "Done in Fusion". Sketch: `docs/sketches/v6-zplate-15.png`.
- **Not done: the rack stop.** 1 deeper would leave 0.25 beside a screw hole. Until the owner chooses, `check_tool_change()` gives 7 of 14: the rear row is 0.7 short on reach, with no contact. Phase 2 only.
- **Left:** the owner's answers (rack stop, LiMo and VFD messages, A10, A12 to A14); live steel price for `M12`. Tube and basket answers are in (Festo stays cheapest of the proven tubes); **new find: LiMo's HM10-60 and HM12-60 have 49.5 holes, our motors 50, so they do not bolt up as sold.** Steel bar, epoxy, relay, sensor and cable prices are in too; nobody sells a Z mount with 50 mm holes. The steel plate's machining is not priced. **D-460: second contactor for the e-stop** (`E06`, `E07` changed, Phase 1 now 4,976.37).
- **Not sent:** anything to anyone.
- **Exact next step:** `.claude/NEXT_PROMPT.md`, item 0a0 b0 and b1.

## 14 Dec 2026 (99th session): 15 mm steel Z plate and 12.9 rail screws decided
- **Done:** D-457 (Z plate steel, 15 mm, if it stays a very minor change) , D-458 (rail screws 12.9) and D-459 (class H rails; `M01` to `M03` still show the class C price until LiMo confirms). `X20` changed at a live price (4.96, was 5.68); Phase 1 is now 4,926.44. Fusion was only read: how the Z parts are held together is written down in `docs/v6-part-a-checks.md`, "Putting the 15 mm plate into Fusion".
- **Left:** the plate is **not drawn yet**. Not yet put to the owner: A3, A10 to A14, LiMo and VFD messages. All five Antigravity answers are still missing, so **the tube question has no new prices**. Stopped at the token limit.
- **Not sent:** anything to anyone.
- **Exact next step:** `.claude/NEXT_PROMPT.md`, item 0a0 b0 to c.

## 14 Dec 2026 (98th session): first part A answers, grinding drawing, steel Z plate
- **Done:** D-453 to D-456 from the owner by voice. Fusion checked (`check_gantry()` passes, 99 known warnings) and saved as version 66. Steel Z plate compared at 12, 15 and 20, with STEPs to quote. **New find: any plate thicker than 12 pushes the spindle forward, and the rear seven tools are then out of reach** (by 1 at 15, by 6 at 20) unless the rack comes further forward. Drawing and draft email for grinding the rail tubes. `M13` and `M08` changed to fit the Z screw; Phase 1 is now 4,927.16.
- **Left:** steel thickness, rest of part A (A3, A4, A10 to A14, rail class), five Antigravity answers (tube, Z mount, steel, epoxy, electrical) not back yet, so **the tube question has no new prices**. No CAD geometry changed: it waits for the thickness and the mount's drawing.
- **Not sent:** LiMo, VFD seller, and the grinding email to Gemmak (the owner rang them: they can do it from a drawing; draft and PDF ready).
- **Exact next step:** `.claude/NEXT_PROMPT.md`, item 0a0 b0 and b1.

## 14 Dec 2026 (97th session): taller Z plate support, error budget, tube, A10 to A12
- **Done:** all in `docs/v6-part-a-checks.md`. Raising the X roller's front wall and end plates behind the Z plate, with a 20 mm plate, cuts the tool movement at the top of travel from 31 to 65 down to 7 to 21 um at 200 N (sketch `docs/sketches/v6-taller-x-roller.png`). First V6 error budget (`tools/v6_error_budget.py`): improved, about 18 to 40 um in X and Y at 200 N, so finishing cuts must be light; +/-0.02 still not shown. Tube: Festo 12 x 8 suits the chain but needs push-in fittings, not the `S05` barbs. `E04` can be turned down to 41.8 V. The VFD listing does contradict itself. Import VAT missing: 60.19.
- **Left:** the owner's answers on part A; HM10-60 drawing from LiMo; basket shipping and `E32` (browser).
- **Nothing decided or changed** in the BOM, decisions, CAD or LinuxCNC. Fusion was only read; **it reports unsaved changes** that Claude did not make this session. Not saved.
- **Plan to 4 January:** `docs/run-up-to-order.md` (owner's goals, 14 Dec, in order).
- **Exact next step:** `.claude/NEXT_PROMPT.md`, item 0a0 b: part A with the owner, starting with the taller roller, because `M18` is being quoted.

## 14 Dec 2026 (96th session): Z plate sum, hose suggestion, prices
- **Done:** `docs/v6-part-a-checks.md` and `tools/v6_z_stiffness.py`. The 12 mm Z plate lets the tool move 31 to 65 um at 200 N at the top of travel; 20 mm aluminium 18 to 33, 20 mm steel 12 to 21. The plate is the weak part, not the roller. Hose suggestion 12 x 8 polyether polyurethane. LiMo prices unchanged; the German CL57T driver (`M14`) is out of stock. Both older Antigravity answers read.
- **Left:** the V6 error budget, a taller support behind the Z plate, A10 to A12, HM10-60 foot holes, basket shipping and `E32` (need a browser). Stopped at the token limit.
- **Nothing decided or changed** in the BOM, decisions, CAD or LinuxCNC. The Fusion document was only read.
- **Exact next step:** `.claude/NEXT_PROMPT.md`, item 0a0.

## 14 Dec 2026 (95th session): night check, Fusion part only
- **Done (read-only):** `docs/v6-night-check-2026-12-14.md`. No rail seats: the gap is 0 on X and Y. The Z screw's drive end is 8 mm, and the model has an HM10-57, an 8 x 8 coupling and a NEMA 23 motor, not what the BOM buys. Real Z plate sizes taken. A LiMo message is drafted, not sent.
- **Left:** the Z plate sum, the V6 error budget, the two Antigravity answers, A10 to A12. Stopped at the token limit; none of these needs the owner.
- **Nothing decided or changed** in the BOM, decisions, CAD or LinuxCNC. The Fusion document was only read.
- **Exact next step:** `.claude/NEXT_PROMPT.md`, item 0a0.

## 13 Dec 2026 (94th session): whole repo and all sources read, V6 list made
- **Done:** eight agents read the wiki, the course, the laser thread and PDFs, and the repo. Reports: `docs/knowledge/`. Ranked list for V6, main claims rechecked: **`docs/v6-improvements.md`**.
- **Before the 4 Jan order (part A):** rail seats, Z screw mount and coupling, hardwired brake and spindle stop, rail screw grade, Z plate thickness, roller stiffness, and the rehearsal that our own plan requires first.
- **The target of 0.02 is not shown for V6:** no error budget covers it.
- **Nothing decided or changed** in the BOM, decisions, CAD or LinuxCNC. Fusion was not opened.
- **Exact next step:** `.claude/NEXT_PROMPT.md`, item 0a0.

## 13 Dec 2026 (93rd session): PrintNC wiki and community tips checked
- **Done:** `docs/printnc-community-review.md`: the PrintNC wiki, the laser-level method, two squaring PDFs, a UK parts list and tool tips.
- **Most urgent:** no plan found for flat rail seats in V6 (V5 had 3 mm epoxy seats). Not checked in the model: Fusion was not reachable. If there are none, the owner must choose before 4 Jan, because seats change the riser heights in `M12`.
- **For the owner to approve:** four-point squaring instead of the 300 mm square (D-133).
- **Nothing decided or changed** in the BOM, decisions or Fusion.
- **Exact next step:** `.claude/NEXT_PROMPT.md`, item 0a0 (rail seats), then the hose size.

## 12 Dec 2026 (92nd session): CNC course checked against the design
- **Done:** read the parts of the Hendrixx Design CNC course that touch the Type 0: `docs/cnc-course-review.md`, 9 findings with sources. The course is a good topic list, but some of its formulas are wrong: do not take numbers from it.
- **Changes item 0b:** the 25 x 77 chain only fits hoses of 13 outside or less (igus asks 15 to 20 % spare on water hoses, we had used 10), and the sizes of the small cables are unknown. Choose the hose before the chain.
- **For the owner to approve:** spindle cable screen connected at both ends (the VFD's own manual); antifreeze with inhibitor in the spindle water. **To look up:** which RCD protects the shed socket.
- **Nothing decided or changed** in the BOM, decisions or Fusion. Not checked: `E09` leakage, `E04` switch-on current, LiMo's greasing advice.
- **Exact next step:** `.claude/NEXT_PROMPT.md`, item 0, with the hose size first.

## 12 Dec 2026 (91st session): fluid runs planned first, colours and X limit decided
- **Owner's answers (voice):** colours approved (D-449); X soft limit -225 (D-450, checked: the work area, rack and fixture plate stay whole); coolant and air runs before the electrical ones (D-451).
- **Fusion:** nothing to save. The 265 bellows are in version 65 (12 Dec, 07:55), read back with no unsaved changes. No model change this session.
- **Fluid runs, done:** end points of H01 to H03 and A01 to A07 measured, with three proposals, in `docs/v6-cable-schedule.md` ("Fluid runs first") and `docs/sketches/v6-fluid-runs.png`. **Not approved yet, nothing routed.**
- **Found:** about 11 m of 8 mm hose needed, BOM has 5 (`S05`; `S10` lists none); all 4 spindle air fittings take 6 mm tube; nobody has written down what each of the 4 does (ask Jianken); BOM prices cheap air parts where the model shows SMC.
- **Antigravity bridge is healthy.** The log's EPERM lines are caught and retried 2 s later: no restart needed. Bellows so far: listing, manual (read by Claude) and 35 reviews give no squashed length and nothing on cutting; ends are resin plates. **So keep 4 bellows.** Cable/chain sizes and relay/plug/sensor prices still to come, in `C:/Users/FQN/claude-antigravity/outbox/` (`20261212074404-301bcd.json`, `20261212075025-8c7d64.json`). Do not send them again.
- **Later the same session:** D-452 (air entries). Hose, tube and cable sizes are in; **the 25 x 38 cable chain is too small** for three 13 to 14 mm hoses, even without cables.
- **Bigger chain, worked out on paper, nothing modelled:** about 77 inside, 94 outside at most, radius 75; it fits Y easily and X only just. It is not a drop-in: moving ends rise about 42 on both axes. Sketch `docs/sketches/v6-chain-too-small.png`; room, changes and prices in `docs/v6-cable-schedule.md`.
- **Found:** with any chain size, the X chain's loop reaches X -372 and the left rear bellows start at -310: move its moving bracket about 75 (radius 55) to 90 (radius 75) to the right.
- **Prices, 2 m with end brackets:** igus 2400.07.075.0 £179.30 (recommended: 93 wide, free STEP), Amazon generic £114.08 (outside size not stated). `E14` (£16.09) not changed.
- **All Antigravity answers are in, none outstanding.** Not read yet: relay, plugs, M8 sensors (`20261212075025-8c7d64.json`), and spindle air ports and wall seals (`20261212083604-5b8fd3.json`).
- **Stopped exactly here, waiting for the owner:** (1) which chain, and the OK to download igus's STEP; (2) the bench hole at (545, 690); (3) the shop air spot on the right side. Then the wall seal and the relay, once those answers are checked. The fluid sketch still shows the old shop air entry.
- **Exact next step:** `.claude/NEXT_PROMPT.md`.

## 12 Dec 2026 (90th session): bellows fit checked, cable schedule drafted
- **Bellows, done:** `tools/fusion/v6_bellows_check.py` (read-only) and the results table in `docs/price-check-task-20.md`. 15 deep folds fit if they grow inwards (X 325 to 310); 245 and 265 clash with the same things. 265 stands at Z 270 to 535 and laps the top rail by 15; 245 leaves 5 to 10 open. Sketch: `docs/sketches/v6-bellows-245-vs-265.png`. `N01` now says 1500 long.
- **Found:** (1) at spindle X -235 the clamp is 1.0 from 15 deep folds and nothing stops it there: proposed soft limit X -225 (not decided); (2) the X chain's fixed-end support and zip-tie plate go through the right rear bellows (already with 12 deep): move it at least 15 inwards; (3) one 1500 bellows may make a front and a rear, so 2 pieces might do instead of 4, if it can be cut and squashes enough.
- **Cables, done:** `docs/v6-cable-schedule.md`, a draft of plan Task 5 step 1, checked for pins, chain length and spindle cable length. `S04` 5 m is enough (about 3.6). **Too short or missing:** `E14` buys 1 m of chain, about 1.45 needed; `S05` 5 m of hose for two water runs; HMI plug 2 pins short, spare plug 1 short, no plug for the LED bar.
- **Found, safety:** the BOM dropped the safety relay (`E06`, 8 Dec) but D-35 and D-93 still need it: the Z brake has no hardwired release on an e-stop.
- **Owner answered by voice (D-446):** cheap relay or second contactor, bigger plugs, water pump on the machine's mains, probably M8 sensors (must be PNP, normally closed, for the Mesa). Prices asked of Antigravity.
- **Stopped exactly here:** Task 5 step 2: the owner's OK on the colours (`docs/sketches/v6-cable-colours.png`), and the relay part. Decided since: M8 PNP-NC sensors (D-448), bellows 265 (D-447; `N01` £0.84 dearer, Phase 1+2 £5,689.52). Nothing routed in Fusion. Routing also needs a STEP of the cable chain (none in the repo) and real outside diameters (asked of Antigravity; answers go in the schedule).
- **Fusion:** saved as version 64 (owner's OK, 12 Dec): coolant ring black, plus whatever was already unsaved. **After that, not saved:** bellows 265 tall, 15 deep (D-447, `tools/fusion/v6_bellows_265.py`, run once). Both left ones and the right front are clear except the known 0.2 touch of the belt cover lids (1 mm³); the right rear still meets the X chain support and zip-tie plate (1,051 and 771 mm³), to be moved with the cables. Timeline 2313, 99 not healthy, as before.
- **Exact next step:** `.claude/NEXT_PROMPT.md`.

## 12 Dec 2026 (89th session): Claude can now prompt Antigravity; bellows prices in
- **Done, bridge (D-445):** Claude sends a prompt to the Antigravity desktop app and is woken by its answer; follow-ups stay in the same chat. How to: `C:/Users/FQN/claude-antigravity/README.md` (also in CLAUDE.md). Both tested live on 12 Dec. Nothing of it is in this repo.
- **Bellows, AliExpress 1005004387045582 (the `N01` item), read by Antigravity on the live page 12 Dec, not checked by Claude:** all sizes are **1500 long**, so the "about 550" is wrong and the front pair's 627 is covered. Folds 15 deep (model: 12). Squashed length not stated; the rear pair needs 114 or less, so it may need trimming.
- **No 250 tall.** Each, inc VAT, free UK delivery: 245 £8.62 (5 left; its photo says 240), 265 £8.90 (3 left), 300 £10.39. Other sellers, 4 x 245 delivered: Amazon B0HN4G2QHG £39.40, eBay 366677041043 (Gloucester, 3 days) £46.00.
- **Left:** owner picks the height; 15 mm folds into the model; `N01` wording; task 20 table.
- **Exact next step:** `.claude/NEXT_PROMPT.md`.

## 12 Dec 2026 (88th session): coolant collar modelled, tub spaced off the frame, extensions out
- **Done, collar (D-434; plan Task 2 steps 4 and 4a):** in `Type_0_v6`, component `V6 KSS 80mm Coolant Ring (D-400)`, made by `tools/fusion/v6_coolant_collar.py` (its `run()` is the read-only check). Three old bosses off; collar to 2 above the nose; 6 straight 2.5 jets at 50°, 130°, 215°, 250°, 290°, 325° (0° = +X, 90° = rear), aimed 54 and 68 below the nose in turn; 1.0 off the top under the tram plate. Pictures: `docs/sketches/v6-coolant-collar-below.png`, `-section.png` (cut through the 50° jet), `-under.png`. Owner asked if the jets cross the spindle: re-measured, 0 overlap, they start at radius 41 and pass the nose by 1.6 to 2.05; the first section picture was misleading. **Accepted by the owner (D-443): tuned in PETG from January, when the fittings are bought. Nothing exported yet.**
- **Differs from D-434's "radius ≤ 43":** beside the Ø80 body that leaves a 2.75 wall, too thin for a channel. So 4 down pipes (Ø6 bore) and 2 jet bosses stand out to radius 51, where the rack is free (nothing past 43 towards the rear). Nearest neighbouring holder 2.22; curtain strip 2.6 when a rear tool is out (0.6 at 2 mm over-travel).
- **Corrected in the session:** the first collar (commit `8383248`) had a jet boss at 90° that hit the curtain strip and cover between 25 and 50 up at the rear 7; the check only tested 0 and 60 up. It now tests every 10 up, also rising off a tool left in its fork. The first collar fails it, the present one passes.
- **Result: 14 of 14 pockets pass**, with the Ø22 nut on every holder, **but without the inlet fitting and hose** (no STEP or drawing in the repo; asked the owner). The fitting may be at most 15.0 across its corners under the spindle clamp, or the inlet must move. Jet check all PASS.
- **Done, tub (plan Task 1 steps 3 to 5; D-433, D-441):** `tools/fusion/v6_tub_spacers.py` (run once, do not run again). Panels 5 thick at X ±316.8 to ±321.8, 16 washer spacers, cover 633.6 wide with flanges to Z 207 and side bolts at Z 215, both extensions removed, bellows and cheeks meet at Z 270, curtain 627 wide (was 628, it touched the cover's bends by 0.2; owner's OK, D-444). `check_gantry()` all PASS: sideplates 3.20, X rail and block 10.52.
- **Money (after the 87th session):** `E34` priced £22.98, the unbranded isolator (D-442, owner). Phase 1 **£4,927.35**, Phase 1+2 **£5,688.68** (£188.68 over £5,500); unpriced: `M17`, `M18`, `E32`. These replace the totals in the 87th entry. Next free D-number: D-446.
- **Fusion:** the owner saved version 62 (front stops). **Everything above is saved as version 63 (owner, 12 Dec).** Timeline 2308 items, 99 not healthy, as before.
- **Found, not fixed:** (1) done since: curtain DXFs and strip STEPs are 627 wide (D-444); (2) the Y belt cover lids reach 0.2 into the plane of the front bellows (X ±324.8, Z 270 to 283); (3) the tub sides are now 3.2 inside the cheeks, so the corner joints at Y 0 and Y 710 have a 3.2 step to seal; (4) the right rear bellows already cut the X chain's fixed-end support (214 and 539 mm³), before this session; (5) flow: the pump lifts 3 m at most and the hose is 8 mm, so measure the flow in the PETG test before trusting the jet aim.
- **Left:** PETG print file of the collar; fitting and hose (January), then step 5 again; step 4b PETG test; step 6 exports (collar, mounts, top cover) and `S10`/`S11`; Task 4 steps 2, 3, 6 to 8.
- **Exact next step:** `.claude/NEXT_PROMPT.md`.

## 12 Dec 2026 (87th session): live fastener prices, front stops shortened, tool-change check
- **Done, BOM (plan Task 4 steps 4 and 5):** `X20` is **M5 x 20** (model: 44 screws, 10.5 mm below the rail base, through the whole 6 and 8 mm walls). Westfield by curl: `X18` £27.81 (with the 16 tub washers of D-433), `X20` £5.68, `X21` **£50.32** (was £18.75: the old price left out the 132 roller screws). `T18` £82.58 (B&Q + Amazon by curl; was an estimate of £68.00). `E32`, `E34` blanked: the exact parts are at RS, which blocks curl. `E33` keeps its estimate until Phil (Express) replies; no reply on 12 Dec. Phase 1 **£4,904.37**, Phase 1+2 **£5,665.70** (£165.70 over £5,500), with `M17`, `M18`, `E32`, `E34` unpriced.
- **Done, model (plan Task 2 steps 1 to 3):** `check_tool_change()` in `tools/fusion/v6_atc_change_check.py`, seen failing (rear exit Y 442.2). Then the front stops were cut from Y 344 to 339 (D-435; feature "D-435 front stop recess"). Now: stroke 155.3, **front 7 pass**, rear exit Y 437.2, cylinder slider 19.7 short of its nut. **Rear 7 still fail, only on the coolant ring.**
- **New finding:** the plan's recess (Z 140 to 164, X 193 to 227) was too small: the rack sheet's bottom flange (Z 164 to 167, X to 229) would hit the mounts by 2.3 mm. Cut X 191 to 231, Z 140 to 168 instead; the cylinder nut seat is untouched.
- **Fusion:** the owner saved version 61 (fittings hidden, lid text removed). **The front stop recess is NOT saved.** Timeline 2235 items, still 99 not healthy.
- **Owner to decide:** (1) isolator: decided, D-442 (see the 88th entry); (2) three `X21` screws not sold in 12.9 zinc at Westfield (see its note).
- **After the session:** **D-441**: both splash extensions dropped, bellows from Z 270 (not modelled yet). Email to Wafer (pull stud, nose-to-flange gap) **sent 12 Dec, reply awaited**. Owner quotes `M17`/`M18` on Monday 14 Dec 2026.
- **Left:** collar (Task 2 steps 4 to 6), Task 1 steps 3 to 6, Task 4 steps 2, 3, 6 to 8.
- **Exact next step:** `.claude/NEXT_PROMPT.md`: model the coolant collar, run the check, show the owner before any export.

## 12 Dec 2026 (86th session): divider 300, gantry check script, splash extension clash found
- **Done:** `E12` divider 150 × 302 -> 150 × 300 in the BOM, the sourcing doc and the email to Phil (Express), **sent 12 Dec 2026 with the owner's OK**, no attachments; waiting for his reply. New read-only `tools/fusion/v6_atc_change_check.py` with `check_gantry()`; run on the model it FAILS as expected (gap 0.00 both sides; 6 bolts and 6 nuts hit). Plan Task 4 step 1 edits and Task 1 steps 1 and 2 done. In Fusion only the 9 grease fittings were hidden (**D-440**, owner; **model not saved**).
- **New finding (plan problem 10):** the left splash extension (X -325..-319, Z 270..305) already cuts the X rail end (X -320, Z 292; 206 mm³) and the X block's grease fitting (X -319.7, Z 281; 21 mm³). Moving it in by the D-433 washers makes it 660 and 173 mm³, and the HGW20CC (X -316.9) then touches. So **Task 1 step 3 cannot be done as written**. Lowest gantry part in that zone: M6 heads Z 270 (inboard, X -302.5); beyond |X| 303 the lowest is Z 277. The tub sides themselves (Z 110..270) clear everything; their bottoms must follow the sloped floor (Z 122 -> 110). The lower rear cheeks (X ±319..325, from Y 708.8) already overlap the tub's last 1.2 mm in Y and must be suited too.
- **Sketch:** `docs/sketches/v6-splash-strip-clash.png`. The grease fitting clash no longer counts (D-440); the rail and block remain.
- **Proposed, needs the owner:** drop both splash extensions and start the bellows at Z 270 instead of 305 (250 tall, `N01` says 215). Not modelled or priced.
- **X-roller lid:** engraved text removed (owner) in `cad/v6/mod_x_roller_lid.py`, the STEP/STL and `Type_0_v6` (not saved). Fit check all OK; size unchanged. The lid body was already hidden in the model and stays hidden.
- **`S06` settled (owner):** the BOM listing already offers the 35MS with the mini nut; no re-price. The pull stud match to the Jianken drawbar is still open: not in Jianken's emails or online; email to Wafer sent 12 Dec, reply awaited (`docs/supplier-messages.md` §7, also asks the nose-to-flange gap).
- **Price check for Antigravity (high priority, owner):** `docs/price-check-task-20.md`, bellows 250 tall. New: the front pair must stretch to 627, `N01` says about 550.
- **Left:** all other steps of the plan. `M17`, `M18` still unpriced; 4 estimates still in the BOM.
- **Exact next step:** `.claude/NEXT_PROMPT.md`: get the owner's answer on the extensions, then Task 1 steps 3 to 6.

## 12 Dec 2026 (85th session): high-priority issues measured, plan written
- **Done:** plan `docs/superpowers/plans/2026-12-12-high-priority-fixes.md` (9 problems with evidence, 6 tasks). Owner's answers recorded as **D-433 to D-439** (D-439: holders stay ER16): washers behind the tub, printed jets, stops 5 shorter, front slot dropped, then all cable runs modelled and colour-coded, then a dress rehearsal of the assembly. Fusion read-only; no model, BOM or order change.
- **New findings:** the gantry sideplates rub the splash tub (0.0 gap, both sides); only the coolant ring's single rear boss hits the ATC cover; the Loc-Line nozzles were never modelled and would hit the forks, so "the front 7 work" holds only without nozzles; the tub is 6 mm in the model but 5 mm in `N02`; 4 BOM lines hold estimates (£117.99: `E32`–`E34` in Wave 1, `T18` in Wave 2).
- **Coolant jets:** straight jets from the present ring height are blocked by the spindle nose. A collar of radius 43 down to nose level is clear in every tool-change pose tested; jets from there clear the Ø22 mini nut of `S06` (35MS) and land near the tip by geometry. Nut STEP: `cad/vendor/er16m_nut_22.step`; the jets clear it by 2.0 with its face 35 below the nose. Shape not modelled, flow not tested.
- **Confirmed:** rear 7 tools need Y 442.2, home is 441.47; forks 1.0 above the flange; cover bolts hit the sideplates. The `E12` divider can be 300 instead of 302.
- **Left:** everything in the plan. The fix poses were tested on the bare ring only (no nozzles, hose or clamp screw).
- **Exact next step:** `.claude/NEXT_PROMPT.md`: plan Task 4 steps 1 to 3, then Task 1.

## 12 Dec 2026 (84th session): LinkedIn post from the renders
- **Done:** draft post in `docs/linkedin-post-2026-12-12-renders.md`: a showcase of the machine with the film; stills listed as an alternative. The owner wants the rear-row tool-change problem kept out of it, for a post of its own once solved. No design change, no new D-number.
- **Left:** owner edits and posts it.
- **Exact next step:** unchanged, the E12 + P3/P4 bundle in `.claude/NEXT_PROMPT.md`.

## 12 Dec 2026 (83rd session): task 36 done, final stills and both clips
- **Done:** 10 final stills (`docs/img/renders/v6_*.png`, 256 samples), motion clip `v6_machine_moving.mp4` (15.2 s: turning screws, constant feed, motion blur, slow orbit) and front-row tool change `v6_tool_change.mp4` (14 s, curtain hidden). Round 1 files `v6_hero_open.png` and `v6_closeup.png` removed.
- **Plywood:** rotary-cut faces, plies only on cut edges (7 per 18 mm sheet, 5 per 12 mm), gloss varnish. **Colour and ply count are a guess:** B&Q still answers curl with 503 (5 tries). A bench still was sent to the owner. Also fixed: the drain pipe and the keyboard-tray slides were drawn as plywood.
- **Not real in the clips:** the spindle blur is not the real speed; motors and belt pulleys do not turn; no cutters are modelled; the motion clip borrows one rack holder for the spindle.
- **Scripts:** `animate.py` has `motion_clip()` and `tool_change_clip()`; new `tools/blender/render_clip.py` renders them in a headless Blender (about 3 to 4 s a frame at 1080p, 48 samples, was 9 s; a stopped run resumes).
- **Blender on the owner's PC hung** (deadlock, 0 % CPU) while the clip rig was built under the live Cycles viewport. It was left open: close it without saving, the scripts rebuild everything from the saved `.blend`.
- **Clips redone after the owner's review:** the spindle STEP carries its own ISO20 holder, which I had taken for the nose. Hidden in the clips; rack tools now seat on the real nose (Z -200.4, was -168.6).
- **One-shot film** (owner's storyboard): `docs/img/renders/v6_film.mp4`, 30 s: hero closed, doors open, hero open, front open, tool change, back to hero closed. `film_clip()` in `animate.py`, rendered with `render_clip.py -- film`. Curtain hidden throughout; the side bellows are one rigid CAD part, so the gantry ends pass through them instead of folding them.
- **New design problems from the corrected seat (not changed in Fusion):** rear 7 tools: the coolant ring also hits the ATC top cover, so shorter front stops alone do not fix them; fork tops are 0.95 mm above the holder flange face; top-cover side bolts run 7 mm into the Y roller sideplates. Details: "Seat height corrected" in the task file, and `.claude/TASKS.md`.
- **Left (later):** cloth simulation of the curtain (owner would like it). The ATC rear-row fix stays HIGH PRIORITY in `.claude/TASKS.md`.
- **Exact next step:** the E12 + P3/P4 bundle in `.claude/NEXT_PROMPT.md` (unchanged).

## 12 Dec 2026 (82nd session): task 36 round 2, check stills sent, tool change studied
- **Done:** `tools/blender/render_setup.py` reworked: dark set, soft side light, bundled HDRI, edge bevels, wood grain, brushed/milled metal, 10 cameras at 75 to 85 mm with depth of field. 10 check stills in `cad/v6/render/r2_check/` (local). `render_stills()` added; `animate.py` no longer moves the fixed Y chain screws.
- **Found (tool change, modelled `Type_0_v6`):** front 7 pockets work. Rear 7 do not: the rack stroke is 150.3 mm (D-392 said 168), so a tool can only back out 13.8 mm before the Y limit, and the fork needs 14.5 mm. Likely fix: printed front stops 5 mm shorter. Table in `docs/tasks/36-blender-renders.md`. Not decided, nothing changed in Fusion.
- **Owner's answers:** lighting and framing approved; the wood must match the real B&Q plywood; hide the curtain in the first clip (cloth simulation later); front-row tool change only. Drawer fronts stay black: painted (D-432), paint not in the BOM, on the owner's list. Rear-row problem logged as HIGH PRIORITY in `.claude/TASKS.md`, `docs/tasks/README.md`, `docs/owner-todo.txt`.
- **Left:** plywood, bench still, final stills, motion clip, tool-change clip. Stopped here: the session was at 242k tokens, past the 130k limit. B&Q gives curl 503.
- **Exact next step:** "Round 2 finish" at the end of `docs/tasks/36-blender-renders.md`, item 1. The P3/P4 order bundle in `.claude/NEXT_PROMPT.md` is unchanged.

## 11 Dec 2026 (81st session): task 36 done, 5 Blender 5.3 renders of `Type_0_v6`
- **Done:** `Type_0_v6` (saved, mm) exported to STEP via the Fusion MCP → `tools/step_to_gltf.py` (OCP XDE → glb, names and colours kept, 370 meshes, bbox 1250 × 1000 × 1609 mm) → imported into Blender 5.3.1 via the Blender MCP. `tools/blender/render_setup.py`: Cycles on OptiX (RTX 3080; device pref switched from CUDA), **DLSS as the rendered-viewport denoiser** (picked from the enum `AUTO/OPTIX/OPENIMAGEDENOISE/DLSS`), OptiX denoiser for finals, AgX, materials by part name per D-397/D-404/D-407, studio lights, 5 cameras. `tools/blender/render_views.py`: deferred F12 renders.
- **Renders (1920 × 1080, 256 spp, ~6 s each):** `docs/img/renders/v6_hero_open.png`, `v6_hero_closed.png`, `v6_rear.png`, `v6_machine.png` (enclosure hidden), `v6_closeup.png` (spindle + ATC). Plan views changed: the ATC rack is behind the opaque rear ACP and the roof is opaque, so the plan's "rear shows ATC" and "top" views were replaced by `machine` and `closeup`.
- **Local only (gitignored `cad/v6/render/`):** STEP 117 MB, glb 116 MB, `Type_0_v6_render.blend`, drafts. Re-run: `exec(open(r"D:/Repos/Type_0_CNC/tools/blender/render_setup.py").read()); result = run()` via the MCP (imports the glb if the scene is empty).
- **Found:** Blender crashed once (my bug: changing visibility while iterating `all_objects`; fixed). The MCP add-on and Online access were lost with the crash until the owner re-enabled them and saved preferences. Bench in the model is 1220 × 1000 (D-408), not the plan's 1220 × 1220.
- **Motion render:** `docs/img/renders/v6_machine_moving.mp4` (7.5 s, 180 frames, 1920 × 1080, 24 fps): rapid, plunge, rectangular pass over the fixture plate, retract, home. `tools/blender/animate.py` sorts 131 parts into X/Y/Z axes by name (Z rides on X, X on Y), travel inside the modelled rails. It is an illustrative air move, not a real toolpath; ballscrews and spindle do not turn; cable chains are not modelled.
- **Owner feedback:** scene far too bright; wants darker light, better surfaces, more camera angles, check stills first, better motion, and a tool-change study. Not started: the session was past the 130k limit.
- **Exact next step:** "Round 2 brief" in `docs/tasks/36-blender-renders.md`, starting with lighting and check stills. The P3/P4 order bundle in `.claude/NEXT_PROMPT.md` is unchanged and comes after, or in its own session.

## 11 Dec 2026 (80th session): task 36 plan, Blender 5.3 renders via the Blender MCP
- **Done:** plan `docs/superpowers/plans/2026-12-11-blender-renders.md` (4 tasks: probe Blender, export `Type_0_v6` STEP → glTF with names, scene + DLSS rendered-viewport denoiser picked from the 5.3 enum, deferred F12 renders). Task file `docs/tasks/36-blender-renders.md`, row 36.
- **Found:** Blender Lab MCP add-on 1.0.3 is installed in Blender 5.3 (socket bridge, port 9876, needs *Online access*), but no Claude-side MCP client is configured and nothing listened on 9876. The Fusion MCP did not start. blender.org/lab/mcp-server gives 403 to curl.
- **Left:** owner connects the Blender MCP (and Fusion MCP), answers the 6 plan questions (views, resolution, enclosure, bench, where outputs go, which image is the deliverable).
- **Exact next step:** new session, check the Blender MCP tools are listed, then plan Task 1. The P3/P4 bundle in `.claude/NEXT_PROMPT.md` is unchanged and still next for orders.

## 11 Dec 2026 (79th session): Express Metals quote checked, stock metal sourcing breakdown
- **Express Metals quote 0000748600** (11 Dec, valid 24 h, collect only, no home delivery): £1,070.96 inc. Tubes and flat bar only as full bars (120×120×8 SHS £607.20 for 12 m), so K I Metals stays for them; the **6 mm plate is £115.20 vs metals4U £235.45**. The quote also held the dropped 80×80×3 SHS (D-425) and the old 80×8 cast-base pads: not to buy.
- **New `docs/stock-metal-sourcing.md`:** every stock-metal line (G16, E12, E33, M11) by supplier. Split plan (K I Metals tubes/flat £147.93 live + Express plate) = £548.04 vs £698.37 in the BOM today (~£150 less). Live K I Metals is £44 under the £192.41 held in `G16`.
- **Gmail draft (not sent)** to Phil at Express in the quote thread: re-quote plate 810×710, E12 galv pieces, E33 3 mm alu 820×170, M11 25 mm 6082 450×280.
- **Steel split applied (owner):** `G16` £427.86 → £263.13 (K I Metals live £147.93 + Express plate £115.20), `E12` £68.80 → £83.20 (+£14.40 metals4U delivery). Outputs regenerated (run generators with `PYTHONUTF8=1`: `gen_bom_md.py` crashes on cp1252 otherwise). Schedule synced: waves £3,173.81 / £740.27 / £436.08 / £511.40; **Phase 1 £4,861.56, Phase 1+2 £5,622.89 (£122.89 over the £5,500 target, before M17/M18)**.
- **Resin and aggregate check (blend P1, `eg-mix-test-plan.md`):** base 19.66 L + 4 test bricks (9.2 kg EG). Resin need: 10 % 5.62 kg, 11 % 6.01, 12 % 6.41, 13 % 6.78 kg vs `F01` 5.92 kg, so **F01 covers only the 10 % mix** (the BOM's 4.42 kg used 2.25 kg/L, not the plan's 2.29–2.32). **Added (owner): F01 now 1 × 4.66 + 2 × 1.26 kg = 7.18 kg, £177.02 (+£31.04); Phase 1 £4,892.60, Phase 1+2 £5,653.93 (£153.93 over target).** Aggregate at 10 % (worst case) ≈ 49 kg, +10 % waste 54 kg: quartz 27 kg (2 × 25), sand 21.6 kg (2 × 20), whiting 5.4 kg (1 × 25): bag counts are right, not over-bought.
- **Bead-blast lever** in `v6-cost-savings-2026-12-08.md` marked not evidenced (owner).
- **Express stock (website, curl 11 Dec):** galv sheet 0.6–3 mm and alu sheet 0.9–3 mm in stock (2500 × 1250 sheets, cut to size); alu plate "supplied" cut to size incl. 6082 (may be bought in). Draft now also asks whether sheets are charged as cut pieces or full sheets.
- **Open: E12 EMC divider 150 × 302.** 302 has no source in the repo (only `bom.csv`); the backplate 820 × 330 is D-413. Owner asked if it can be 300: check in Fusion `Type_0_v6` what the divider touches at each end of its 302 side. The Fusion MCP did not start this session (not in the session's server list; owner restarts it).
- **Left:** (1) Fusion: measure the divider, then set 300 or keep 302 in the draft and `E12`; (2) owner sends the draft to Phil; (3) on reply, update G16 (plate at 710) / E12 / E33 / M11 in `bom.csv` and regenerate the outputs; (4) rest of P3 + P4.
- **Next step:** `.claude/NEXT_PROMPT.md`.
- **Next step:** `.claude/NEXT_PROMPT.md` (P3 + P4).

## 10 Dec 2026 (78th session): task 35 Mod X-Roller approved, exported, priced lines, jigs, ported
- **Owner:** approved the model as built; the open top gets a **printed PETG press-fit lid** (**D-431**; a chip/coolant cover, not structural: torsion stays as D-429 says).
- **Lid:** `cad/v6/mod_x_roller_lid.py` → `cad/v6/print/ModXRoller_Lid.step/.stl` (165 × 127.5 × 8; 2 mm skin on the wall tops Z 540..542, 6 mm hollow plug, 6 crush ribs 0.25 mm). Fusion: nothing else in X −322..+307, Y 548..677, Z 540..560, so it is clear over all X travel.
- **STEPs:** `tools/fusion/v6_mod_x_roller_export.py` → 5 files `cad/v6/jlc-step/special-deal/ModXRoller_*.step` (mm via `tools/step_to_mm.py`; Floor/Front_Wall/Back_Wall face-only, volumes up by exactly the healed holes). README section added; `M12_XRoller_Shim` row marked dropped.
- **BOM:** `M12` −shim (£241.74 → £229.31; shipping held at the quoted £108.10); `M12_2Z_Tram_Plate` stays (it is the kept 145 × 125 `2Z Tram Plate`, not the dropped bar). `G16` −XRollers 160 mm on the YFrame bar (£436.55 → £427.86). New **`M18`** (5 X plates, not priced: owner quotes on JLCCNC). `X21` +34 SHCS (not in the held £18.75). Phase 1 **£5,011.89** (M17, M18 unpriced); Wave 1 unchanged £3,159.41.
- **Edge jigs:** `cad/v6/mod_x_roller_jigs.py` → `cad/v6/print/ModXRoller_{Floor_End,Floor_Back,Front_Wall,Back_Wall}_EdgeJig` (4 jigs: the Floor has holes on 2 faces). Fit-checked on the real STEPs, both ends; Floor_End has a key in the rebate; wall jigs have a Ø5.3 check hole (drill shank into the plate's own hole = right way up); Floor_Back is label-only (−X end = no trough). Use: `docs/printed-parts.md`.
- **Port (Fusion `Type_0_v6`, modified, NOT saved: the owner saves it):** `tools/fusion/v6_mod_x_roller_port.py` (run with `Type_0_v6_Mod_X_Roller` active; `run('')` = dry run) added `V6 Mod X-Roller (6061-T6)`, `Mod X-Roller Fasteners`, `Mod X-Roller Lid (PETG, D-431)` (copies match to 0.00000 mm COM) and hid 10 occurrences (XRollers + shim, nut/fill plates + M5 tie rods, `M6x12 (1):2` top-block screws, `M6x12 (2)`, `M6x20 Top Roller`, tram bar + 2 screws). Clash check on the whole `Type_0_v6`: only the expected overlaps (8 M6×25 in block threads, 4 reused M6×12 in back-wall taps, grease nipple 0.196 mm³). Timeline: 0 errors (49 warnings were already there).
- **Left:** owner saves `Type_0_v6` (and `Type_0_v6_Mod_X_Roller` if wanted), quotes `M18` with `M17` on JLCCNC, prints 4 jigs + lid. Then P3/P4.
- **Next step:** `.claude/NEXT_PROMPT.md` (P3 + P4).

## 10 Dec 2026 (77th session): task 35 Mod X-Roller designed and modelled
- **Done:** design doc approved (**D-429**). Owner answers (**D-430**): tram bar dropped (it sat inside the roller and clashed with the old shim and tube), stray `M6x12 (2)` removed, Z plate joint = **6× M6** (X −267/−203 × Z 477/501/525). Plan: `docs/superpowers/plans/2026-12-10-mod-x-roller.md`.
- **Built (Fusion `Type_0_v6_Mod_X_Roller`, NOT saved: the owner saves it):** `V6 Mod X-Roller (6061-T6)` (Floor 145×118×15 with front rebate, 8× Ø6.5 block holes and 32×5 R4 nut trough; Front_Wall 145×10×75 with 6× M6; Back_Wall 145×10×80 with 4× M6 for sensor/chain + 2 CB; End_Minus_X Ø24; End_Plus_X Ø29 + 6× M5 flange) and `Mod X-Roller Fasteners` (34 SHCS: 8 M6×25, 6 M6×16, 10 M5×18, 10 M4×16; plus 4 old M6×12 reused). All data in `cad/v6/mod_x_roller.py` (`--check` passes); build `tools/fusion/v6_mod_x_roller_build.py`; checks `tools/fusion/v6_mod_x_roller_check.py` (read-only): 0 disallowed overlaps, front wall bears on the floor (1450 + 1448 mm²), inside old envelope, X travel −4.1..+459.1 mm 0 clashes. All plates face-only for JLCCNC; 14 edge holes for the owner's jigs.
- **For the owner to review:** the model. Stiffness (section only): torsion GJ 2.3 % of the old RHS (open top), vertical bending 47 %, horizontal 103 %; a lid would close it (owner's call, D-429). Front wall pull-off (−Y) is held only by the 4× M4 into its ends. Z plate screws must go in before the spindle clamp / `2Z Tram Plate` / coolant ring (as PrintNC). If `M12_2Z_Tram_Plate` in the BOM is the dropped bar, it leaves `M12` (the `2Z Tram Plate` part is a different, kept part).
- **Left:** owner review of the model; then STEP exports (face-only), BOM (`M12` loses the shim; new line for the X plates; fasteners in `X21`), edge jigs, port into `Type_0_v6`. Then P3/P4.
- **Next step:** `.claude/NEXT_PROMPT.md`.

## 10 Dec 2026 (76th session): new design `Type_0_v6_Mod_X_Roller` with the X roller's surroundings
- **Done (Fusion, NOT saved: the owner saves it):** owner asked for a new design holding the geometry needed to design a plate-built X roller like the Mod Y-Rollers (D-425). New document **`Type_0_v6_Mod_X_Roller`**, made by `tools/fusion/v6_mod_x_roller_import.py` (run with `Type_0_v6` active; it only copies visible bodies, `Type_0_v6` stayed unmodified). World coordinates = `Type_0_v6`, units mm, 120 components / 453 bodies, timeline healthy, every copy's centre of mass within 0.003 mm of its source.
  - `Reference (Type_0_v6)` / **Gantry & X drive (fixed)**: `XGantry` tube (Y 556.5..676.5, Z 310..430), both `X HGR20` (top Z 430..448, bottom Z 292..310), X 1610 screw, BF12 + riser, coupler, X motor + HM12-60 + riser, endcaps, trigger mount, chain support, gantry fasteners.
  - **Travel limits (fixed)**: both Mod Y-Rollers (plates + 98 SHCS, up to Z 420 at X ±325), ATC covers (top cover Z 268 = the floor).
  - **Carried by X roller**: 4 `X HGW20CC` (+ grease fittings), `X DFU1605 Nut`, X sensor + `XRoller Sensor Mount`, X chain travel end, the whole Z axis (`2Z 350mm ZPlate` at Y 536.5..548.5, HGR15/HGH15CA, 1204 screw, NEMA23, nut block, tram parts, spindle clamp, JGL-80 spindle), KSS coolant ring.
  - `Old PrintNC X roller (to replace)`, **hidden**: `XRollers` tube + `XRollerShim`, `M12_XRoller_Bottom` (304SS), `X 1610 Nut/Fill Plate`, `XRoller Fasteners`, the 2Z bottom/top roller screws.
  - Gotcha: occurrence and body bounding boxes are not tight on rotated curved bodies (1.7 mm on a grease fitting), so the script gates on high-accuracy centre of mass + volume.
- **Owner Q&A (same session):** X roller before P3. Why: RHS/SHS sourcing is dearer and more tedious than JLCCNC milled plates. **Keep the bent 304SS bottom** (`M12_XRoller_Bottom`) and the Z plate. Approach: **A, a 5-plate closed box** in the old tube's envelope (floor, front, back, −X end, +X nut end; face-only plates + printed edge jigs). The owner first said B (3 plates), then switched to A.
- **Design doc:** `docs/superpowers/specs/2026-12-10-mod-x-roller-design.md` (all measured interfaces, scope), builder-checked. **Not yet approved**; no D-number yet.
- **Owner answered the stiffness question:** either is fine; the aim is minimum complexity, simple to assemble, cheap to machine. So 5 plates, open top (in the doc). Doc still needs the owner's approval.
- **Left:** owner answer + doc approval → D-429 → `superpowers:writing-plans` → build in `Type_0_v6_Mod_X_Roller`. Then P3/P4.
- **Next step:** `.claude/NEXT_PROMPT.md`.

## 10 Dec 2026 (75th session): P2 step 1e done (edge drill jigs); P2 complete
- **Done:** 3 PETG edge drill jigs (D-428), one per plate type: `cad/v6/print/ModYRoller_{Bottom,Front,Back}_EdgeJig.step` + `.stl`, made by `python cad/v6/mod_y_roller_jigs.py` (CadQuery; `--check` checks only). Each is a cap on the 64 mm edge: 10 mm guide block, printed guide holes at drill + 0.2 (`Ø4.4` / `Ø3.5`), legs 15 mm down the faces with 0.15 mm clearance a side, end wall for the plate's reference end. Bottom has a key into the plate's 10 × 10 edge slot (y 30–40, found in the STEP), so it fits one way only; Front/Back are referenced from the bore end (labels engraved).
  - **Fit check on the real plate STEPs** (`special-deal/ModYRoller_*_FaceOnly_6061.step`), both edges: 0 clash, every drill clears its guide hole and cuts only solid metal for the full depth; a reversed Bottom plate hits the key. Sizes 174 / 189 / 179 long, all fit the P1S.
  - `docs/printed-parts.md`: row set to ready to print, new section (sizes, print settings, how to drill: depth stop = depth + 10 mm). Pointer added to `cad/v6/jlc-step/README.md`. `tools/codemap.py` gained the `cad/v6` note and two where-index lines.
- **Left:** P3 (Wave 1 pricing and order lock-in, needs owner quotes and answers), P4 (print and mould packs).
- **Next step:** `.claude/NEXT_PROMPT.md` step 1 (P3).

## 10 Dec 2026 (74th session): P2 steps 1d and 1f done
- **Done:** the owner had saved `Type_0_v6` (checked: DFU1605 nuts, `Mod Y-Roller Fasteners (98 SHCS)` present, document unmodified at the end).
  - **1d. 7 STEPs for 10 plates** in `cad/v6/jlc-step/special-deal/` (`ModYRoller_*.step`, table in its `README.md`): Bottom, Front and Back ×2 each (Y1 = Y2, checked by volume, area and centre of mass), **face-only** (edge holes healed with Delete Face in the export copy only: volume up by exactly the holes); 4 different sideplates ×1 (inner pair are mirrors; outer Y1 has 2, Y2 4 M6 sensor holes). One solid each, mm, min corner at origin. Script: `tools/fusion/v6_mod_y_roller_export.py` (scratch document per part, closed unsaved).
  - **Gotcha:** Fusion writes STEP from an unsaved scratch document in **cm** whatever the units; `tools/step_to_mm.py` rewrites the files in mm and checks bbox and volume. Noted in `.claude/CODEMAP.md`.
  - **1f. BOM:** new `M17` Mod Y-Roller plates (10 pcs, JLCCNC, **not priced**: owner quotes; in Wave 4 beside `M12`). `G16`: dropped `YRollerBrace` (−£8.34) and the `80×80×3` SHS from the spec; the SHS's share of the K I Metals £192.41 is not recorded, so it falls out at the P3 re-quote. `X21`: +98 Mod Y-Roller SHCS (not in the held £18.75: re-price in P3). `X18`: −4× M6×20 + washers (old belt covers). `M05` names DFU1605. Outputs regenerated: Phase 1 **£5,033.01** (94/95 priced), Wave 1 unchanged £3,159.41 (0 unpriced). Schedule synced.
  - Removed `M12_YRoller_Brace` STEP (file + README rows) and the `Y_1610_Nut/Fill_Plate` Tier 2 rows (D-425); their files stay in `special-deal/not-quoted/high-priority/`.
- **Left:** 1e (PETG edge drill/tap jig: questions below), then P3, P4. The owner's unsaved `Type_0_v6_Mod_Y_Roller` was left untouched.
- **Owner answered the jig questions (D-428):** one jig per plate type (3), plain printed guide holes, pillar drill, drill guide only (no tap guide).
- **Next step:** `.claude/NEXT_PROMPT.md` step 1 (model the 3 jigs from D-428). Stopped here at the context limit.

## 10 Dec 2026 (73rd session): P2 steps 1a–1c done
- **Done (Fusion, NOT saved: owner saves `Type_0_v6`):**
  - **1a. All 3 ballnuts are now the real DFU1605** (`cad/vendor/dfu1605_nut.step`, D-427): `Y1 DFU1605 Nut`, `Y2 DFU1605 Nut` and `X DFU1605 Nut` are child occurrences *inside* the old `Y SFU1610 Nut`, `Y2 SFU1610 Nut` and `X SFU1610 Nut` components, so they ride the same joints and rigid groups. The SFU1610 bodies are hidden, not deleted, and the vendor 130 mm screw piece is hidden. The 40 mm flats are cut (`DFU flats 40`, as in V5). Script: `tools/fusion/v6_dfu1605_swap.py`; check: `tools/fusion/v6_dfu1605_check.py` (read-only).
  - **Fit, measured:** Y1/Y2 flanges sit flush on `Front_Plate` (Y 536.5..546.5); the 6 flange holes line up with the plate's `6× Ø4.2` on PCD 38 to 0.1 mm; nut Y 536.5..636.5. The flange flat seats on the `Bottom_Plate` channel at Z 235, a 0.00 mm contact, as designed. The Ø28 body is **1.00 mm** above the trough floor and 13.5 mm short of the trough end (Y 650); the `Back_Plate` is 40 mm clear. `M5×18`: the 10 mm flange is the same as SFU, and the plate holes are through, so there is no bottoming. X: flange face X -142.5 on `X 1610 Nut Plate`; the holes match its pattern; the body runs 100 mm to X -242.5 (56 mm longer than SFU). **0 clashes** for all 3 nuts at `Slider 273` = 0 / -460 and `Slider 275` = 0 / -455 (both ends), so no X travel is lost. The Y1 nut followed a -100 mm Y slide with 0 drift. No plate changes needed. Sliders are back at 0.
  - **1b.** Added `Y1 2x M6x12 SHCS (Sensor->Sideplate)` (copied from the Y2 pair). The group is renamed `Mod Y-Roller Fasteners (98 SHCS)`. PrintNC's duplicate `M6x12 (8)` in the same holes is hidden. The only overlap is thread in the tap-drill hole (69 mm³ each, the same as Y2). Script: `tools/fusion/v6_y1_sensor_screws.py`.
  - **1c.** Edge-hole coordinates (Y1 = Y2; each plate is symmetric across its 64 mm width) are in `cad/v6/jlc-step/README.md`, last section.
  - **Gotcha found:** a Move feature built from the root context applies its matrix in **world** space, even for bodies in a nested component. Use `M_world · W⁻¹`, not the parent-frame matrix. Noted in `.claude/CODEMAP.md`.
- **Left:** P2 1d (plate STEP exports, face-only `Bottom`/`Front`/`Back`), 1e (PETG edge jig), 1f (BOM); then P3, P4.
- **Next step:** Owner saves `Type_0_v6`; then `.claude/NEXT_PROMPT.md` step 1d.

## 10 Dec 2026 (72nd session): P2 planned
- **Done:** Checked the saved `Type_0_v6` holds the 70th-session work (`calcYFrameLength = 710 mm`, `V6_Z_Axis_Slider`, `V6_Gantry_Attached_Parts` / `V6_XCarriage_And_ZPlate` / `V6_Spindle_KSS_Ring`, `Mod Y-Roller Fasteners (92 SHCS)` + `Y2 4x M6x12`). Found the X nut is still `SFU1610` too and Y1 has no fasteners for its 2 sensor holes. Owner answers logged as **D-427** (swap X nut too; add Y1 `2× M6×12`, 98 SHCS; export only from `Type_0_v6`; all orders from 4 Jan 2027 unless a deal is too good to miss). Wrote the step-by-step P2 plan (1a–1f) into `.claude/NEXT_PROMPT.md`. No CAD or BOM changes.
- **Left:** P2 (all of 1a–1f), then P3, P4. JLCCNC promo split (10 Jan pcs vs 15 candidates) to ask in P3.
- **Next step:** `.claude/NEXT_PROMPT.md` step 1a (swap the 3 ballnuts for `dfu1605_nut.step`).

## 10 Dec 2026 (71st session): repo cleanup
- **Done:** Moved the 10 old, unreferenced price-check files (`price-check-task.md`, `-2` … `-10`) to `docs/archive/price-checks/` (tasks 11–19 stay in `docs/`, still referenced). Added the owner's two reference STEP files (`PrintNC V4 Metalcutter V4.0.33 Elements to take.step`, `cad/v2/Facebutton v2 frame.step`) to `.gitignore` so they cannot be committed by mistake. Fixed stale facts: last D-number `D-373` → `D-425` and live CAD `Type_0_v5` → `Type_0_v6` (this file, sections 5 and 8); the tasks README eBay rule now matches the 69th-session policy (new items only) and its price line shows **Phase 1 £5,041.35 / Wave 1 £3,159.41**. Refreshed `.claude/CODEMAP.md` (`--check` passes). No CAD or BOM changes. **Owner answers (same day):** X/Y lead `1605` and `HGW20CC` blocks stand (D-414; BOM `M01`/`M02`/`M04`/`M05` already match); `Mod Y-Roller` edge holes by a printed jig, plates ordered face-only (**D-426**, added to `docs/printed-parts.md`). The Y1/Y2 ballnuts in `Type_0_v6` are still `SFU1610` and must be swapped for `cad/vendor/dfu1605_nut.step` (added to P2 in `.claude/NEXT_PROMPT.md`).
- **Left:** Unchanged from the 70th session: owner saves `Type_0_v6`; then P2, P3, P4 in `.claude/NEXT_PROMPT.md`.
- **Next step:** Owner saves `Type_0_v6`; then `.claude/NEXT_PROMPT.md` (still current).

## 10 Dec 2026 (70th session): `Type_0_v6` Mod Y-Roller mating, P1 CAD fixes, 2-part press-fit belt covers & 3-axis kinematics
- **Done (Fusion, NOT saved — owner saves `Type_0_v6`):**
  - **Mod Y-Roller ballnut & mount integration:** Suppressed legacy PrintNC constraints (`Rigid 38`, `Rigid Group 198`, `Rigid Group 49`) and shifted Y1 & Y2 `SFU1610` ballnuts `+37.50 mm` in `+Y` so flanges mate flush against `Front_Plate`; hid both Y ballnut 90° oilers (`M6-1.0 90 Grease Fitting:1` & `(Mirror):1`) cleanly with zero slots on `Sideplate_Inner`; cut `Ø5.00 mm` M6 tap through-holes on `Y2_Sideplate_Outer` (`4×`: `YAxis Cable Chain Travel End Support` + `Y2Roller Sensor Mount`) and `Y1_Sideplate_Outer` (`2×`: `YRoller Sensor Mount`); corrected `0.50 mm` sensor-mount penetration so both sit flush at `X = ±405.00`; added `Y2 4x M6x12 SHCS (CableChain+Sensor->Sideplate)` inside `Mod Y-Roller Fasteners`.
  - **P1 CAD cleanup (`0` new clashes, `0` new timeline warnings):** Hid `12` clashing inherited PrintNC `+X` `XGantryFasteners` screws; hid stray floating `M6x12 (3)` in `2Z Fasteners/M6x12 Bottom Roller (1)`; hid asymmetric `Kit M5x20 (2)(Mirror)`; cut `8× Ø2.50 mm` top M3 tap holes + `8× Ø5.50 mm` M5 base hold-down holes in `ATC CY3B10 Stepped Mounts`; rounded `calcYFrameLength` from `708.75 mm` → **`710.00 mm`** (`calcYRailLength + 85 mm`), extended `Steel Bottom Plate (810×710×6)`, `EG Base Casting`, and `Y Splash Shields` (all 4 bodies preserved) to exact `Y = 710.00 mm`, and cut `20× Ø6.60 mm` `YFrame` bolt holes in `Steel Bottom Plate` (`Y = 19, 60, 101, 609, 650, 691`).
  - **2-part press-fit Y belt covers & Y motor cable cleanup:** Replaced the old belt covers (and eliminated the `4× M6×20` `YFrame` cover bolts) with simple, support-free 2-part press-fit PETG covers (`Y1/Y2 Belt Cover Base`: `74 × 160 × 10 mm`, `2.0 mm` flat backplate mounting on existing `4× M5` motor bolts + `2× DIN 7984 M6×20` low-head BK12 riser bolts; `Y1/Y2 Belt Cover Lid`: `80.4 × 166.4 × 34 mm`, `0.20 mm`/side press-fit, `0` clashes). Split & hid the non-linear curved cables + GX16/DB9 connectors on `Y1`/`Y2` `24HS40` motors under `Y1-Y2 NEMA24 Motors (Cables Hidden)` (`Z = 113.38 mm`, `Y = 62.45 mm` — matching X motor `Body35` to `0.00 mm`).
  - **Full 3-axis alignment, attachments & live slide verification:** Shifted unattached V6 gantry/Z components (`V6 Mod Y-Rollers`, sensor mounts, `V6 X Motor & HM12-60` + 3 X-axis fastener groups, `2Z HGR15`, `2Z HGH15CA` + spindle, `V6 KSS 80mm Coolant Ring` + clamp) flush to the `710.00 mm` gantry/Z-plate; created healthy `V6_Gantry_Attached_Parts`, `V6_XCarriage_And_ZPlate`, `V6_Spindle_KSS_Ring`, and `V6_Z_Axis_Slider` (`-220..0 mm`, replacing suppressed broken `Slider 2`), grounded fixed V6 base assemblies + `13` fixed fastener sub-groups, and verified live `-100.00 mm` slides on **Y (`Slider 273`)**, **X (`Slider 275`)**, and **Z (`V6_Z_Axis_Slider`)** with `0.00 mm` drift and `0` clashes.
  - **Owner note:** `V6 KSS 80mm Coolant Ring (D-400)` will be **resin printed**.
- **Left:** Owner saves `Type_0_v6`; then P2 (`V6 Mod Y-Roller` STEP exports & D-425 BOM adoption), P3 (Wave 1 pricing/quotes lock-in ahead of 4 Jan 2027), and P4 (resin/P1S print exports + EG base mould drawing pack).
- **Next step:** Owner saves `Type_0_v6`; then `.claude/NEXT_PROMPT.md`.

## 10 Dec 2026 (69th session): BOM audit/cleanup, overlaps resolved & `Type_0_v6` fasteners modelled
- **Done (BOM cleanup & overlaps):** Audited `docs/bom.csv` (110 rows) and all 4 order waves; updated owner's eBay policy to **new items allowed, no second-hand** (`docs/HANDOVER.md`, `tools/gen_phase1_cost.py`). Resolved both BOM overlaps: dropped redundant 40 A DIN isolator (`-£4.83`) from `E17` (keeping external 63 A rotary isolator in `E34`), and deduplicated the 5/2 ATC valve (`P02` now `4×` 3/2 NC valves; sole 5/2 ATC valve in `A12`). Fixed `S04` qty/unit formatting (`1 × 5 m`), `E09`/`M06`/`M07`/`A12`/`X20` stale notes, removed deleted IDs (`F11`, `F09`, `X11`) from Wave 2, assigned all 9 previously unassigned Phase 1 lines (`E31–E34` → Wave 1; `G16`, `T18`, `X18`, `X20`, `X21` → Wave 2), synced `docs/phase1-schedule.md` + `tools/gen_wave1_sheet.py`, and regenerated all 5 BOM outputs (**Phase 1 `£5,041.35`**, **Wave 1 `£3,159.41`**, **Phase 1+2 `£5,802.68`**).
- **Done (Fusion, NOT saved — owner saves `Type_0_v6`):** Applied standardized fastener rules (ISO 4762 SHCS, Class 12.9 structural vs A2-70 wet-zone, `≥1.0×d` steel / `≥1.5×d` Alu engagement, washers on PC/slotted steel/PETG, DIN 985 nyloc on through-bolts) and created **`V6 Fasteners (Modeled):1`** (17 sub-groups, **186 parts** = 127 screws + 34 washers + 25 nuts) via `tools/fusion/v6_fasteners.py` with **0 clashes** against belts, pulleys, ISO20 holders, and ATC way covers. Updated `X18`, `X20`, `X21` specs in `docs/bom.csv` to V6 counts (holding existing Westfield prices until re-quoted).
- **Issues found & logged for follow-up:** (1) `Y Motor Belt Plate` standard M6 SHCS + washer clashed `1.0 mm` into `HTD 5M-300` belts — fixed in model with **DIN 7984 M6×20 low-head SHCS** (`1.0 mm` clear); (2) `ATC CY3B10` front M3 slider holes (`Y=537.5`) sit directly over `HGH15CA` carriages (`Z=164.0`) — modelled as flush **ISO 10642 M3×12 CSK** assembled before mounting rack to carriages; (3) `Y PETG Belt Covers` holes (`Z=95, Y=-12..-6`) have a `6 mm` air gap to `YFrame` (`Y=0`) and `Y1` cover is hidden; (4) 10 inherited PrintNC `+X` HM12-57/riser screws in `Fasteners:1/XGantryFasteners:1` clash with new `X HM12-60 Riser` (hide them); (5) stray floating screw `M6x12 (3)` in `2Z Fasteners/M6x12 Bottom Roller (1)` at `(440, 709, -425.3)`; (6) `YRollerFasteners` `Kit M5x20 (2)` asymmetric (hidden on Y1, visible on Y2); (7) missing mating holes in `ATC CY3B10 Stepped Mounts` (top M3 + base hold-downs) and `Steel Bottom Plate` (`YFrame` bolts); (8) shipping/VAT flags: RS Wave 1 (`£46.87`) is now under £60 free delivery after `E04` moved to StepperOnline, `E12` free metals4U delivery requires bundling with `G16`, StepperOnline DE (`M09`/`M14`/`E04`) is ex UK import VAT, and `E32`/`E33`/`E34`/`T18` (£117.99) still need live prices/links.
- **Left:** Owner saves `Type_0_v6`; hide the 10 clashing PrintNC X-axis screws & fix stray `2Z` screw; resolve `Y PETG Belt Cover` 6 mm gap & missing `CY3B10` mount / `Steel Bottom Plate` holes; confirm live prices for `E32–E34`/`T18`, `G16`/`E33` local steel quote, and Westfield V6 fastener cart (`X18`/`X20`/`X21` + D-425 `92` SHCS if adopted).
- **Next step:** Owner saves `Type_0_v6`; then `.claude/NEXT_PROMPT.md`.

## 10 Dec 2026 (68th session): JLCCNC \$2 Special Deal audit & `Type_0_v6` D-425 custom 5-plate 6061-T6 bolted box Y-rollers (ported)
- **Done (JLCCNC Special Deal — D-424):** Audited all `Type_0_v6` STEP files against JLCCNC's live Special Deal Design Guidelines & \$2 Monthly Prototyping Subsidy (`200×200×15 mm` no-side-features / `100×90×55 mm` with side features, Aluminum 6061, `Threads = None`). Owner confirmed all 4 initial candidates cleared the promo uploader (`Y_Drive_BK12_Riser` `£4.98` ea, `M12_2Z_Tram_Plate` `£7.46`, `M12_XRoller_Shim` `£1.80`, `X_HM12_Riser` `£6.77` → **`£25.99` for 5 pcs**, saving ~`£57.59` + gaining machined `X_HM12_Riser`). Exported & sorted additional non-sheet-metal single-solid candidates into `cad/v6/jlc-step/special-deal/not-quoted/{high-priority,medium-priority,low-priority}/`.
- **Done (Fusion, NOT saved — owner saves `Type_0_v6` & `Type_0_v6_Mod_Y_Roller` — D-425):** Designed custom 5-plate 6061-T6 bolted box Y-roller in standalone `Type_0_v6_Mod_Y_Roller` with exact `Type_0_v6` reference hardware, ran full hole-placement, counterbore wall/floor, DFM (`0` unmillable sharp internal corners across all 5 plates), DFA (`0` trapped/blocked fasteners across all 46 SHCS per side, `≥ 2.7 mm` blind-tap clearance), and all-pairs interference checks (`0` clashes). Safely ported both Y1 (`X = -405..-325`) & Y2 (`X = +325..+405`) into live **`Type_0_v6`** under `V6 Mod Y-Rollers (Y1 & Y2, 6061-T6)` (`92` SHCS total; hid 10 replaced PrintNC occurrences, 0 deleted, `0` new timeline warnings, `0` clashes against surrounding `Type_0_v6` hardware).
- **Left:** Owner saves `Type_0_v6` (and `Type_0_v6_Mod_Y_Roller`); export the 5 `V6 Mod Y-Roller` plate STEPs (note `Sideplate_Outer`/`Inner` `190×170×8` have 0 side holes and qualify directly for JLCCNC \$2–\$7 Special Deal; decide regular CNC vs printed edge-drill jig for `Bottom`/`Front`/`Back` plates); update `docs/bom.csv` (`M12` promo prices, `G16` drop `80×80×3` SHS & `YRollerBrace` steel angle if adopting D-425, `X21` fastener counts for the 92 SHCS); add optional `YRoller Sensor Mount` holes on `Sideplate_Outer` if keeping the PrintNC inductive sensor bracket.
- **Next step:** Owner saves `Type_0_v6`; then export `V6 Mod Y-Roller` STEPs & update `M12`/`G16` in `docs/bom.csv` (and `.claude/NEXT_PROMPT.md`).

## 8 Dec 2026 (67th session): `Type_0_v6` D-423 ATC way covers, 5052 Alu top cover & compliant curtain (ported & quoted)
- **Done (Fusion, NOT saved — owner saves `Type_0_v6`):** Designed and iterated ATC way/tool covers in `Untitled`, then safely ported **D-423** into live **`Type_0_v6`** (timeline `2311 → 2330`, warnings/errors unchanged at `72`, **0 non-vendor interferences** against EG base & splash shields): widened `HGR15` rails, `HGH15CA` blocks & dual `CY3B10-200` cylinders outboard `+15 mm` to **`X = ±210 mm`** (`Z_c = 182.65 mm`, `-5 mm` with `3.15 mm` shims so all 14 ISO20 holders stay at original `Z = 258.0 mm`, preserving full `12/16 mm` clearance under `Z = 270/274` `XRoller`/`ZPlate`), added 4× stepped 3D-printed `CY3B10` mounts extending to the sloped gutter floor (`Z = 116.07` front, `110.96` rear, zero EG mould change), pure 90°/90° 2-bend JLCCNC `2 mm` 304SS way covers (`X = ±189..±238`), widened `490 mm` `3 mm` 304SS bent rack (`R3`/`R6`, all bends strictly `Y = 531..560`), `2 mm` Alu 5052 splash-shield-mounted top cover (`638 × 217.8 × 25`, `Z = 243..268`, `7 × 7 mm` through-roof rear corner reliefs), and dual-layer staggered `2 mm` silicone/TPU compliant curtain (old `X = ±195` ATC parts safely hidden, zero deletions).
- **Done (exports, JLCCNC quote & BOM):** Exported 6 JLCCNC-compliant STEPs (`≤ 31 chars`) in `cad/v6/jlc-step/sheet-metal/` and 2 laser/vinyl-cutter curtain DXFs in `cad/v6/jlc-step/curtain-dxf/`; recorded owner's live 9-item 11-day JLCCNC DHL Express DDP cart (`£171.51` parts + `£108.10` DDP shipping = **`£279.61`**, `8.84 kg`; `+£55.02` net all-in over prior `£224.59` cart) into **D-423** (`docs/decisions.md`) and `M12`/`A12` (`docs/bom.csv`) and regenerated all 5 BOM outputs.
- **Left:** Owner saves `Type_0_v6`; price `2 mm` silicone rubber sheet (`≥ 700 × 200 mm`) for the compliant curtain in local browser; print/source off-the-shelf curtain clamp strip (holding JLCCNC thin-strip manual quote).
- **Next step:** Owner saves `Type_0_v6`; then `.claude/NEXT_PROMPT.md`.

## 4 Dec 2026 (66th session): ATC LinkedIn post and screenshots
- **Done:** 5 screenshots of the D-421/D-422 ATC (bent 304SS rack, 7 bolt-on fork shoes, dual on-carriage `CY3B10-200`) isolated from `Type_0_v6` in `docs/img/linkedin/2026-12-04-atc/`, and a short draft post in `docs/linkedin-post-2026-12-04-atc.md` (credits Jacob, per owner Q&A). Visibility and camera restored (12 root components visible as before), not saved. No design change, no new D-number.
- **Not touched:** the uncommitted D-414..D-422 BOM/decision/CAD work in the working tree (another session's); not included in this commit.
- **Left:** owner edits and posts it.
- **Next step:** unchanged, `.claude/NEXT_PROMPT.md`.

## 2 Dec 2026 (65th session): D-413 LinkedIn update post and screenshots
- **Done:** 5 screenshots of the D-413 state of live `Type_0_v6` in `docs/img/linkedin/2026-12-02/` (2400 × 1800, light background like the 30 Nov set) and a draft update post in `docs/linkedin-post-2026-12-02.md` (why: Discord coolant-mist/chip feedback; what: sealed upper bay, split doors, bulkhead connector plate, rear louvre). For the shots the two right doors were opened and other components hidden; all restored (doors 0°, 17 root components visible as before, timeline 2226, camera restored). Not saved. No design change, no new D-number.
- **Left:** owner edits and posts it (check the "after my last post" line). Owner still saves `Type_0_v6`.
- **Next step:** unchanged, `.claude/NEXT_PROMPT.md`.

## 2 Dec 2026 (64th session): `Type_0_v6` D-413 sealed upper electronics bay, hybrid bulkhead connectors, square standoffs & split right doors
- **State at start:** `Type_0_v6` open (D-412); owner shared Discord feedback on coolant aerosol/chip ingress past the right bellows and bench-testing modularity while keeping a monolithic machine.
- **Decided (owner, live Fusion):** **D-413** seals the upper electronics bay (`Z = 528..886`) from the lower mechanical/pneumatic bay (`Z = 74..520`) via an upgraded vertical **`2040 Vendor L870`** `Bellows Top Track Right` (`Z = 520..560`), matching outer `2020` bulkhead rail (`X = 775..795, Z = 520..540`), `4 mm` ACP sealed floor (`Z = 528..532`), and a removable bolted **`820 × 170 × 3 mm` Alu hybrid connector sub-plate** (`X = 575..745`) carrying **16 real vendor STEP connectors & 14 mating plugs** (`Zone 3`: `4 × DT04-4P` steppers, `6 × DT04-6P` encoders/HMI/spare, `1 × DT04-08PA` solenoids/brake, `1 × DT04-12PA` limits/probe/interlock, `1 × Neutrik NAHDMI` [wireless dongle, no USB cutout]; `Zone 2`: `2 × Neutrik PowerCON True1` mains IN / pump OUT; `Zone 1`: `1 × M20 × 1.5` 360° EMC brass gland [RS-485 stays internal]); replaces the 8 protruding backplate ears with **8 compact `16 × 16 × 20 mm` square standoffs** (`Z = 550` & `Z = 864`) on an `820 × 330 mm` plate; moves `E02 Mini-PC` up into the sealed bay (`Z = 570..770`); centers rear `120 mm` fan + PETG louvre + `Ø116 mm` rear ACP bore at `(X = 560, Z = 707)` with a solid front wall behind the 27" monitor; and splits the right service door into **`Door - Upper Electronics Bay (Right)`** (`Z = 542..872`, hinges `Z = 600 & 815`) and **`Door - Lower Mechanical Bay (Right)`** (`Z = 96..518`, hinges `Z = 220 & 484`), both with working `0..115°` outward revolute joints.
- **Done (Fusion, NOT saved — owner saves):** Built and iterated sealed upper bay, slide-out & 19" `3U+4U` rack concepts in `Untitled`, then integrated **D-413** cleanly into live **`Type_0_v6`** (all clearances verified: `18.8 mm` clear of inline X-motor `X ≤ 556.2`, `11.2 mm` clear above `AW20-02BG-D` FRL, zero floor penetration, old static right-door/hinge bodies in `V6 Enclosure Finish Panels` removed).
- **Done (vendor CAD, sketches & docs):** Archived 12 real vendor STEP files (`deutsch_dt04_{4p,6p,08pa,12pa}_l012.step`, `deutsch_dt06_{4s,6s,08sa,12s}.step`, `neutrik_nahdmi.step`, `neutrik_nac3fpx_1.step`, `neutrik_nac3mx_w_top.step`, `emc_gland_m20x1.5.step`) + `neutrik_nahdmi_d_series.jpg` in `cad/vendor/`; generated 3 concept sketches (`v6_sealed_upper_bay_hybrid`, `v6_slideout_options`, `v6_rack_mount_3u4u`) in `docs/sketches/`; logged **D-413** in `docs/decisions.md`; ran `tools/codemap.py`.
- **Left:** Owner saves `Type_0_v6`; add D-413 bulkhead connectors (Deutsch DT, PowerCON True1 `NAC3MPX-TOP`/`NAC3FPX-TOP`, `NAHDMI`, `M20` EMC gland, extra `2040`/`2020` rail & `1` extra hinge) to `docs/bom.csv` during the next BOM pass; plus existing Wave 1 bundle (`.claude/NEXT_PROMPT.md`).
- **Next step:** Owner saves `Type_0_v6`; then `.claude/NEXT_PROMPT.md`.

## 30 Nov 2026 (63rd session): LinkedIn post and screenshots
- **Done:** 6 screenshots of live `Type_0_v6` in `docs/img/linkedin/` (2400 × 1800) and a draft post in `docs/linkedin-post.md`. Component visibility was switched for the shots and restored (checked: all light bulbs as before, timeline 2084); camera restored. Not saved. No design change, no new D-number.
- **Then (owner asked):** `README.md` and `docs/requirements.md` rewritten for V6 (read-only model check of rails, blocks, screws, beam). No decision made; 7 conflicts are listed under "Not settled for V6" in `docs/requirements.md`.
- **LinkedIn draft:** owner edited it, polished and saved in `docs/linkedin-post.md`.
- **Left:** owner posts it, and settles items 1 (screw lead) and 2 (HGW20CC or HGH20CA) before the wave 1 LiMo order on 4 Jan 2027.
- **Next step:** unchanged, `.claude/NEXT_PROMPT.md`.

## 30 Nov 2026 (62nd session): `Type_0_v6` D-412 open-backplate adoption, `E02` on `2020 L604`, rear louvre, V6 BOM consolidation & bench cut-list
- **State at start:** `Type_0_v6` & `Untitled` open in Fusion (unsaved); D-411 open-backplate concept ready for decision; `docs/bom.csv` still carrying 23 V4 fixed-gantry lines (`Phase 1 £4,401.21`).
- **Decided (owner, live Fusion):** **D-412** adopts the `820 × 310 × 2 mm` open backplate in `Type_0_v6` (retiring `E12` `£109.04` RS PRO box), upgrades `Top Rail Right` to vertical **`2040 Vendor L870`** (`Z = 854..894`), shortens `ACP Upper Side Right (4mm)` to `Z = 540..854`, mounts `E02 Mini-PC` vertically on `+Y` of `2020 Vendor L604:2` (`Z = 320..520`), raises `120mm Rear Exhaust Fan` `+50 mm` (`Z = 742..862`), cuts `Ø116 mm` bore + `4 × Ø4.5 mm` M4 holes in `ACP HMI Bay Rear Panel (4mm)`, and adds a P1S-printable **`3D Printed 120mm Exhaust Louvre (PETG)`** (`128 × 128 × 18 mm`, `6 × 45°` slats).
- **Done (Fusion, NOT saved — owner saves):** Hid `V6 Electronics Assembly:1`; replaced `2020 Vendor L870:3` with real-profile `2040 Vendor L870:1`; shortened `ACP Upper Side Right (4mm)`; inserted unlinked (`0` linked components) `V6 Open Backplate Electronics (820x310, D-411):1`; moved `E02 Mini-PC (On 2020 L604)`; raised rear fan, cut rear ACP bore, and built `3D Printed 120mm Exhaust Louvre (PETG):1`; reparented all 17 drawer/keyboard-tray bodies (with `Pine` / matte black / satin steel appearances) into `V6 Bench & Under-Bench Sump → V6 Bench Drawers & Keyboard Tray (D-408)`; added hinged `Door - Bench Wet Bay (Right Side):1` (`658 × 719 × 12 mm` ply + handle + 2 hinges + working As-Built Revolute Joint `0..115°`, `health=0`) closing the `+X` wet-bay opening.
- **Done (BOM, schedule & cut-list):** Retired 23 V4-only lines (`F25..F33`, `G01`, `G07..G15`, `M17`, `X23..X25`) + retired `E12` box (`£109.04 → PRICE PENDING` steel sheet), aligned `M01..M09` to live `Type_0_v6` lengths (`Y/X 625→650 mm HGR20`, `Z 350 mm HGR15`, 4× ballscrews `725/725/725/300`, 3× `M09` NEMA 24 kits), updated `P01..P03` for D-410 SMC panel, synced `docs/phase1-schedule.md` (`Wave 1 £1,887.61`, `Phase 1 £3,466.57`), wrote `docs/v6-bench-cutlist.md`, refreshed `docs/owner-todo.txt`, and ran all 5 BOM generators (`wave1-order-sheet.md £1,887.61 == schedule`).
- **Left:** Owner saves `Type_0_v6`; Dyfed Steels quote (`G16` + `E12` steel sheet), `docs/price-check-task-19.md` browser prices, and Wave 1 LiMo/StepperOnline basket refresh before 4 Jan 2027.

## 30 Nov 2026 (61st session): `1220 × 1000` bench, real `2020`/hinges & door joints, strict 3-zone cabinet, SMC pneumatic panel & `820 × 310` open-backplate concept
- **State at start:** `Type_0_v6` open (`1753` timeline items, unsaved); `D-406` completed; owner refined bench footprint, real extrusions/hinges/joints, strict 3-zone electronics isolation, pneumatics, and an `820 × 310` open-backplate concept.
- **Decided (owner, live Fusion):** **D-407** full-width `1220 × 910 × 820` enclosure finish (6 front drawers, hinged `+X` ACP service door, left `Y1` rail shroud, HMI front infills); **D-408** bench reduced to `1220 × 1000 mm` (`X = -425..+795, Y = -170..+830`), rotated `400 × 600 × 250` sump, slide-out keyboard/mouse tray, real vendor `2020_alu_section.step` & `38 × 30` hinges with 3 working As-Built Revolute Joints; **D-409** strict 3-zone isolated electronics cabinet flush on bench (`Z = 74..574`, shifted `-180 mm` forward to `Y = 0..500`), real vendor DIN CAD (`Schneider XPSAC5121` `E06` updated to owner-confirmed **`£98.99`**, `+£14.60` / `+17.3%`, `Phoenix PLC-RSC-24DC/21` `E23`, `3 × 18 mm` LS BKN MCBs, real `DIN3` rails, slotted `25×25` ducts, `M20` glands); **D-410** zero-stand-in `320 × 320 × 4 mm` SMC pneumatic panel (`7` official SMC AP214 STEP models, `10` instances: `VHS20-02A`, `AW20-02BG-D`, `AFM20-02-D`, `ISE30A-01-N`, `AR20-02BG-D` `1.0 bar` bearing air-seal, `4 × VK332-5G-01`, `1 × SY3120-5LZD-C6`) mounted flush inside `ACP HMI Bay Rear Panel (4mm)` (`Y = 794..798, Z = 200..520`); **D-411** standalone `820 × 310 × 2 mm` grounded steel open-backplate 3-zone electronics assembly (in `Untitled`) with internal `120 mm` rear-panel exhaust fan (flush louvered grille), blank-to-blank mirrored `Wago 221` DIN pairs, `4 ×` full `35 × 7.5 mm` EN 60715 `DIN35` rails, `4 ×` real slotted `PC 180mm 25×25` ducts, and vertical **`2040 × 870` `Top Rail Right`** mounting detail (zero roof cutouts, zero ACP holes).
- **Done (Fusion, NOT saved — owner saves):**
  - **`Type_0_v6` (`~2024` timeline items):** reorganized browser tree (`V6 Electronics Assembly`, `V6 Enclosure & HMI Assembly`, `V6 Bench & Under-Bench Sump`, `V6 Pneumatic Panel`), 3 working door revolute joints (`health = 0`), strict 3-zone cabinet (`0` duct/EMC clips), flush rear pneumatic panel (`176.4 mm` clear behind intake fan).
  - **`Untitled` (unsaved standalone CAD):** complete zero-stand-in `820 × 310 × 2 mm` open-backplate 3-zone electronics assembly (`0` component clips, all DIN orientations & full `35 × 7.5` rails verified, internal rear `120 mm` exhaust fan).
- **Done (vendor CAD, sketches & BOM):** Archived `2020_alu_section.step`, `hinge_2020_38x30.jpg`, `schneider_xpsac5121.step`, `phoenix_2966171_plc_rsc_24dc_21.step`, `chint_nxb63_1p.SLDPRT`, `mcb_1p_18mm_ls_bkn.step`, and `7 × smc_*.step` in `cad/vendor/`; generated sketches `v6_cabinet_wiring.{png,svg}`, `v6_pneumatics.{png,svg}`, `v6_open_backplate_electronics.{png,svg}`, and `v6_backplate_mount_detail.{png,svg}`; updated `E06` to `£98.99` in `docs/bom.csv` (`Phase 1 £4,401.21`, `Wave 1 £1,996.65` vs `phase1-schedule.md £1,982.05`); logged D-407..D-411 in `docs/decisions.md`; ran `codemap.py --check`.
- **Left:** Owner saves `Type_0_v6` & `Untitled` (as `V6 Open Backplate Electronics`); decide whether to swap `Type_0_v6` from the `500 × 500` box to the `820 × 310` open backplate + vertical `2040` `Top Rail Right`; sync `docs/phase1-schedule.md` Wave 1 total (`£1,996.65`); then V6 BOM consolidation & Wave 1 order sheet refresh.
- **Exact next step:** Owner saves `Type_0_v6` and `Untitled`; then `.claude/NEXT_PROMPT.md`.

## 28 Nov 2026 (60th session): `Type_0_v6` 2020 + PC French-door enclosure, `1220 × 1220` bench & pull-out sump zoning, park-Y check & BOM refresh
- **State at start:** `Type_0_v6` open (`1487` timeline items, unsaved); D-396..D-400 settled; enclosure, bench/sump layout, park-Y check & BOM refresh next.
- **Park-Y verified (live Fusion `Type_0_v6`):** front row ISO20 holders `Y = 496.5..529.5` (centre **`513.0 mm`**), rear row `Y = 561.5..594.5` (centre **`578.0 mm`**, `65 mm` row pitch) — confirms **D-392 (`513 / 578 mm`)** is the live geometry, superseding D-386 (`525 / 605 mm`).
- **Decided (owner, Q&A):** **D-401** `2020` + PC enclosure; **D-402** `1220 × 1220` bench + watertight cross-partition + stationary side-accessed Euro-box sump; **D-403** unlinked `Electronics Stack v3` + `4 × CL57T-V41` + `Mesa 7I76EU` DIN plate; **D-404** compact `690 × 910 × 820` inboard accordion-bellows enclosure (`0.50 m²` clear PC French doors only); **D-405** electronics cabinet on right bench top; **D-406** enclosed right HMI bay (`27"` portrait monitor + real `63 A` isolator & `Switch Plate` + `E02` Mini-PC).
- **Done (docs & BOM):** Refreshed `docs/bom.csv` & `docs/price-check-task-19.md` for D-391..D-402 (`S11` KSS ring £0.00); logged D-401..D-406 in `docs/decisions.md`.

## 28 Nov 2026 (59th session): `Type_0_v6` X/Z motor fold verdict, sloped single-drain EG cast base + table-saw mould, 4-sided PC splash tub, bottom plate fix & KSS 80mm coolant ring
- **State at start:** `Type_0_v6` open (`1346` timeline items); D-394 (sump redo) and D-395 (splash shields redo) open; X/Z motor fold assessment, spindle shroud, drainage & enclosure bundle next.
- **Decided (owner, Q&A / live Fusion):** **D-396** X and Z motors stay inline (`X_max = +556.2`, `Z ≈ 810–825`); **D-397** single rear-centre `Ø50 mm` vertical drain (`X = 0, Y = 660`) + sloped EG floor feeding a pull-out under-bench 3-stage sump (`600 × 400 × 250 mm` Euro box, `~30 L`); **D-398** glued 4-sided `6 mm` PC splash tub seated flush on the sloped EG floor bolted directly into `YFrame`; **D-399** separate under-machine drip pan & `12 mm` spacer pads dropped; **D-400** P1S-printed PETG `KSS 80mm Coolant Ring` mounted under the JGL-80 clamp (`Z = 462.8..487.8`).
- **Done (Fusion, NOT saved — owner saves):** Built sloped single-drain EG base (`19.66 L`), `6 mm` steel bottom plate (`12 × M8` studs), 4-sided PC splash shields, `V6 KSS 80mm Coolant Ring`, and standalone refined KSS ring + table-saw mould.
- **Done (docs & sketches):** `tools/v6_sump_sketch.py` → `docs/sketches/v6_drip_pan_sump.svg` / `.png`; logged D-396..D-400 in `docs/decisions.md`.

## 28 Nov 2026 (58th session): decision log cleanup
- **State at start:** D-383..D-393 logged; older rows not marked where newer ones changed them; recent Reason cells held only "Owner, date (source)".
- **Done (docs only, no design change, no new D-number):** `docs/decisions.md`: rule under the title (an amended entry now also gets an *Amended by* / *Replaced by* note); notes on D-07 (coolant now flood, D-378/D-384), D-383 and D-385 (D-393), D-386 (D-391, D-392, D-393); the reason each row already stated moved into the Reason cell of D-391 and D-393. Spec detail kept as is (rows are the written record while `Type_0_v6` is unsaved). `docs/tasks/README.md` V6 state line brought up to D-393.
- **Decided (owner, Q&A):** **D-394** the sump is to be redone (amends D-384); **D-395** the splash shields are to be redone (amends D-387). D-386 vs D-392 park Y (525/605 vs 513/578): check in Fusion. Claude's three design concerns (D-393 base mass, flood coolant vs D-37 cabinet, CY3B10 slider in the chip well): **on hold**.
- **After this session's commits:** another session's commit `50d351a` restructured `docs/decisions.md` (subsystem index, eras, all back-marks, D-295..D-297 closed, Era 5 shortened; full specs kept in commit `f7c986c`) and added D-396 (X/Z motors inline) and D-397 (single rear-centre drain, pull-out sump). It did not update this file or `.claude/NEXT_PROMPT.md`; this entry and the prompt now do.
- **Left:** owner to confirm D-396, D-397 and the D-383..D-390 reasons signed "Owner" by `50d351a`; park-Y check in Fusion.
- **Exact next step:** `.claude/NEXT_PROMPT.md` (park-Y check, then the `Type_0_v6` envelope bundle).

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 28 Nov 2026 (57th session): `Type_0_v6` Y belt drives, front BK12s, X HM12-60 + motor, PETG belt covers & BOM update
- **State at start:** Live Fusion design `Type_0_v6` with 56th session base/ATC/splash shields (`1283` timeline items, `0` errors).
- **Decided (owner, Q&A / live Fusion):** **D-389** Y1/Y2 `6 mm` steel belt plates (`80×195`, `Y -6..0`, `48×38` open bottom cable archway, `±4 mm` vertical motor slots, top push-down M5 tensioning lug `Z 189..197`), `1:1` `20T / 20T` `HTD 5M-300` (15 mm wide, `C = 99.62 mm`), front floating `Y BF12:3` / `Y2 BF12:3` swapped to real fixed `BK12` blocks (`cad/vendor/bk12.step` at `X = ±365`, `Z = 230..273`), and 3D-printed PETG front belt covers (`Y = -39..-6`, 3 mm wall + 3 mm cap); **D-390** PrintNC `X HM12-57` hidden and replaced with real `HM12-60` (`cad/vendor/hm12_60.step` at `X = 319.2..431.2, Y = 615.25, Z = 455..515`) + inline coaxial `24HS40` motor at `+X` (`X = 431.2`).
- **Done (Fusion, NOT saved — owner saves):** Built `V6 Y Motor Belt Drives:1` (6 mm steel plates, 4× real `htd5m_20t_15.step` pulleys, 2× `HTD 5M-300` belts, 2× real `bk12.step`, 2× continuous sculpted PETG belt covers bolted to the 2 bottom M6 holes `(±397, 95)` & `(±333, 95)`), `V6 X Motor & HM12-60` (real `hm12_60.step` upright on `Z=455` riser + coaxial `24hs40_motor`), **D-391** `ATC Rodless Cylinder CY3B10-200 (SMC Spec)` (`ZZ=281 mm`, `Ø12` sealed tube, `□25×25×38` square slider, £39.39 AliExpress, **0 mm rear overhang**), **D-392** **Back-to-Back `2 × 7` ATC rack** (`ATC Monolithic Arched Bridge Frame` + `ATC Continuous 14-Tool Fork Comb` using owner's exact `ISO20_Toolholders.f3d` forks, **14/14 tool-change simulation PASS**), and **D-393** seated `YFrame` directly onto the `6 mm` steel bottom plate (`Z=74..80`) + narrowed open-perimeter EG base (`650×708.8`, `30 mm` solid floor + `60 mm` fixture & ATC rail plinths, **`18.60 L` / ~41.8 kg EG**, zero thin perimeter rim walls), giving **true spindle nose `29.1..249.1 mm` above fixture plate** (`Z=140..165`) and ATC `Z_engage=211.9` (`+17.8 mm` in Z stroke, `+16.0 mm` under `XRoller Bottom`). Timeline: **1346 items, 0 errors**.
- **Done (docs & BOM):** Logged D-389..D-393 in `docs/decisions.md`; updated `docs/bom.csv` (`F01`/`F02`, `M15`/`M16`, `M11`, added `F34` PETG covers £0.00, `G16` Dyfed Steels v6 pack `PRICE PENDING`, `A12` `CY3B10-200` £39.39 confirmed AliExpress, `S10` flood-coolant loop `PRICE PENDING`) and re-ran all 5 BOM generators + `codemap.py`.
- **Left (Next session tasks):** (1) Assess the value of folding back the X and Z motors (footprint/enclosure reduction vs belt/plate complexity), (2) Spindle shroud (flood-coolant/chip guard around Jianken JGL-80), (3) Drainage system (3× Ø36 rear drains, sump, filtration & flood-coolant plumbing), (4) Enclosure sizing & layout around `Type_0_v6`. Also: owner saves `Type_0_v6`, checks Dyfed Steels (`01554 772 255`) & remaining `docs/price-check-task-19.md` prices.
- **Exact next step:** Owner saves `Type_0_v6`; then `.claude/NEXT_PROMPT.md`.

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 27 Nov 2026 (56th session): `Type_0_v6` monolithic EG cast base, flood-coolant moat & 14-tool sliding ATC
- **State at start:** Owner opened new Fusion design `Type_0_v6` (PrintNC 450×450 cutting area, `120×80×6.3` Y-tubes, `80×80` Y-rollers, `120×120×8` beam, `350 mm` `2Z HGR15` rails, `jianken_jgl80_2.2r24` dropped 20 mm → nose `Z 161.8..381.8`).
- **Decided (owner, Q&A / live Fusion):** **D-383** monolithic upside-down EG base cast in plain waxed 18 mm melamine (`810×708.8×80`, **`32.81 L`** net / ~74 kg EG, capped with 6 mm steel bottom plate + M8 upward anchors, embedded `80×8` Y-pads with 12×M8 holes and `20×6` ATC rail strips with 16×M5 holes); **D-384** integral U-shaped flood-coolant moat (front channel `Y 15..45`, sloped side troughs `25→55 mm`, recessed rear ATC well `350×350×55 mm`, 3×Ø36 rear drains → 3-stage sump recirculation loop); **D-385** `450×280×25` fixture plate (`Y 45..325`, 54×M8 @ 50 mm, 32×Ø8 H7 dowels, 8×M8 hold-downs at `Y 85/285`; zero-point deferred); **D-386** 14-tool (`2×7` @ 56 mm X pitch, 80 mm Y pitch) retractable rear ATC on `2×350 mm` HGR15 rails (`Y 324..674`), parked under gantry at `Y 525/605` (`Z 235` pull-studs, +39 mm under `XRoller Bottom`), extending `170 mm` via **`CD85N20-175`** cylinder onto front hard stops (`Y 310..324`); **D-387** 3-sided 6 mm splash shields (`Z 80..270`, 0 overlaps); **D-388** Dyfed Steels live RHS/SHS stock matched (`120×80×6.3`, `80×80×3`, `120×120×8`).
- **Done (Fusion, not saved):** Built `v6_Base` (saved by owner) and integrated into `Type_0_v6` under `V6 Cast Base & ATC` (old `Component665`, `Flood Catch`, `80x20`, `Body6` hidden). Exact ISO20 fork bars (`3.0 mm` at `Z 183.65..186.65`, `Ø30.6` U-slots): **0 interference hits** against all 14 `iso20_er16_holder.step` holders. ATC rails at `Y 326..676` + hard stops `X ±168..±182, Y 326..336` (1 mm clear of fixture plate `Y 325`). `Type_0_v6` timeline: **1283 items, 0 errors**, 5 pre-existing PrintNC warnings.
- **Done (docs):** `docs/price-check-task-19.md` (AliExpress `CD85N20-175` pneumatics, ATC HGR15 slide, flood-coolant loop); `docs/supplier-messages.md` §8 (Dyfed Steels `Type_0_v6` cut-to-length quote); `docs/decisions.md` D-383..D-388; `docs/tasks/README.md` last D-number updated.
- **Left:** **Next session first task: sort out the Y motor belt plates in `Type_0_v6`** (`24hs40_motor:1` & `:2` inside the front of the Y-tubes). Owner saves `Type_0_v6` (and `v6_Base`), runs `docs/price-check-task-19.md` in browser, phones Dyfed Steels (`01554 772 255`), drops real `CD85N20-175` STEP into `cad/vendor/`; update `docs/bom.csv` for v6.
- **Exact next step:** Owner saves `Type_0_v6`; then `.claude/NEXT_PROMPT.md` (start with Y motor belt plates).

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 27 Nov 2026 (55th session): bundle C part 1: beam and X axis
- **State at start:** `Type_0_v5` saved by the owner with the 54th session's work (seat bodies). No bed STEP in `cad/vendor/`.
- **Decided (owner, Q&A):** **D-378** the bed waits for a flood-coolant redesign (amends D-364; the model gives it inputs instead); **D-379** X seats 3 mm as Y; **D-380** beam on the full roller tops (Z 233 to 433, front face Y 556.5), `YRollerBrace` dropped; **D-381** X screw between the rails, axis 30 off the face, 17 mm steel spacers under the 4 X blocks, HM12-60 on the face, BF12 on a 5 shim (first proposed with 12 spacers; corrected for the HM12-60 centre height 30); **D-382** X motor inline at -X on an HM12-60.
- **Tried and dropped:** setting PrintNC's `XGantry*` parameters broke 154 features (Y rail joints among them); reverting left 2 errors in a drill guide, so the owner had the document closed unsaved and reopened (clean again). The beam is direct modelling.
- **Done (Fusion, not saved):** new `tools/fusion/v5_x_place.py` builds `V5 Beam (RHS 200x150x8)` (33.6 kg) and `V5 X axis (front-face rails)` (seats, rails Z 272/394, 4 blocks and spacers, screw train copied from Y1, DFU1605 nut and DSG16H housing at carriage X 0), hides PrintNC's beam, braces, X hardware and Z. Plate back face Y 506.5. Check: timeline 1261, 4 known warnings, no errors, only known overlap kinds, Y travel 480.1. Details in `docs/v5-model.md` "Beam and X axis".
- **Left (bundle C part 2):** the Type 0 Z from `Type_0_v4` (copy bodies, plate/rails/screw 50 longer, D-348), Z block shims (D-359), brake motor; the bought 80 mm clamp (`cad/vendor/drawings/spindle_clamp_80.png`, dimensioned) and the spindle STEP; the check at 3 gantry positions; bed inputs (bed-top Z for nose 25 to 225, X/Y reach). Open: beam-to-roller bolt pattern (not modelled; the D-373 M6 x 9 copies run into the beam's bottom wall); X rail-end stops; `FRONT_TO_AXIS` 173 -> about 190 (re-run D-353 figures); PrintNC X/Z fasteners still visible; `docs/v5-parts.md` rows updated for braces, spacers, shim, DSG16H.
- **Exact next step:** owner saves `Type_0_v5`; then `.claude/NEXT_PROMPT.md`.

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 26 Nov 2026 (54th session): bundle E2 for Y: seat bodies and pour plan
- **State at start:** `Type_0_v5` saved by the owner with the 53rd session's work (rods, nuts, roller screws).
- **Decided (owner, Q&A):** **D-374** two separate pours, one per seat, risers off (height across not tied: the plan doses the lower about 21 g more per 1 mm, which only gets close, so an across failure is likely); **D-375** tube tapped M5 first, greased grub screws as plugs, Ø6 drilled through the seat with the rail as guide once it passes; **D-376** waxed aluminium bar dams on tape plus plasticine; **D-377** a failed seat gets a skim pour, then scraping, a grinding shop last.
- **Done (Fusion, not saved):** new `tools/fusion/v5_y_seats.py` builds `Y Rail Seats (epoxy, 30 wide)`: Y1 X -392.5 to -362.5, Y2 X 362.5 to 392.5, Y 64 to 714, Z 160 to 163, 11 Ø6 holes each; **58,500 mm³ gross / 57,567 net per seat**. Check: timeline 1257, the same 4 warnings, no errors, no seat overlaps (seats confirmed in the check's list; direct test against rails, tubes, M5x20, centering guide: 0); Y travel 480.1. M5x20 rail screws still reach through the 6 mm wall.
- **Done (docs):** pour plan in `docs/v5-rail-seats.md` (before, pour, cure, drilling, measuring with X05/X01/X02, fail); D-374 to D-377; run order in `docs/v5-model.md`.
- **Left:** owner saves `Type_0_v5`; Ampreg 30 mixed density (1.1 assumed) and the X02 level's sensitivity to confirm; a stiff bar over 800 long for the across check and a flat sled block for the along check (neither on the parts list); whether the frame fits the post-cure tent; X seats on the beam front (thickness, pour) wait for bundle C.
- **Exact next step:** `.claude/NEXT_PROMPT.md` (bundle C once the bed STEP is in `cad/vendor/`, else D).

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 26 Nov 2026 (52nd and 53rd sessions): bundle B, E1, Y plate rods and roller screws
- **State at start:** the 52nd session did bundle B (docs consistency) and E1 (`docs/v5-rail-seats.md`: HIWIN HG20 tolerances by curl, **D-371** pass mark, **D-372** seats 30 wide) and wrote the M5 rod code, but ended without committing or running it; the 53rd committed that (f1d1189). `Type_0_v5` saved by the owner with the 51st session's work.
- **Decided (owner, Q&A):** **D-373** through rods with nuts at both ends (Y travel 480.1, 450 needed); the 2 gantry-to-roller M6x12 per side above the upper outboard rod cut to 9 under the head.
- **Done (Fusion, not saved):** 6 rods Ø5 x 200 and 12 nuts per side (`v5_y1_place.py`, Y2 by `v5_y2_place.py`); new `tools/fusion/v5_roller_screws.py` cuts the 4 screws (copies, PrintNC bodies hidden); `v5_check_task4.py` checks rods against every body. Check: same 4 warnings, no errors, **Y travel 480.1 on Y1 and Y2**; lower rods clear the HGH20CA block screw heads by 0.44 (tight with real ISO 7380 heads, about 0.2). Notes in `docs/v5-model.md` "Plate rods and roller screws".
- **Left:** bundle C (bed: needs the owner's STEP in `cad/vendor/`, not there); E2 (seat bodies 30 wide, then the pour plan). Owner: save `Type_0_v5`; the untracked `PrintNC V4 Metalcutter V4.0.33 Elements to take.step` (repo root) and `cad/v2/Facebutton v2 frame.step` are not committed (yours: say if they belong in git).
- **Exact next step:** owner saves `Type_0_v5`. Then follow `.claude/NEXT_PROMPT.md` (E2 seat bodies, or bundle C if the bed STEP is in).

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 26 Nov 2026 (51st session): V5 Task 4, Y axis finished (Y2, 3 mm seats, end-cap plates)
- **State at start:** `Type_0_v5` saved by the owner (version 4) with the 48th and 49th sessions' Y1 work. This session's work is on top, **not saved**.
- **Decided (owner, Q&A):** **D-370** Y nut and fill plates are end caps on the 80 x 40 roller (40 x 15 aluminium bar cut 80), clamped by 6 M5 rods on the DFU's PCD 38; D-356's sizes were for the old 75 x 50 roller.
- **Done (Fusion, not saved):** Y2 = Y1 moved +755 (new `tools/fusion/v5_y2_place.py`; DFU1605 as copied bodies, its occurrence transform does not hold); PrintNC's Y2 parts hidden. 3 mm seats: user parameter `YRailSeat` on joints Rigid 2/202 lifts both rails and all they carry by 3.0; `SEAT = 3` in `v5_y1_place.py`, risers now 23 and 28 tall, parts at the axis height rebuild themselves when `SEAT` changes. End-cap plates, DFU flange at Y 531.5. `v5_check_task4.py` checks travel on both sides (new plates included). Check: the same 4 warnings, no errors; Y overlaps only the known ones (rail vs block groove, threads); **Y travel 489.4 on Y1 and Y2 without the M5 rod ends and nuts** (not modelled, about 5 each end): **about 480 real, to verify**; also open whether the lower rods clear the HGH20CA screw heads inside the roller.
- **Left:** seat bodies (footprint with the pour plan, bundle E); the bed (bundle C, needs the owner's STEP, not in `cad/vendor/`); M5 rods about 200 long for the BOM. Still open: HM12-60 vs 24HS40 hole square (49.4 vs 50), ask LiMo.
- **Exact next step:** owner saves `Type_0_v5`. Then follow `.claude/NEXT_PROMPT.md` (first: model the M5 rods and nuts and re-check travel; then bundle C if the bed STEP is in `cad/vendor/`, else bundle B, then E1).

## 0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 26 Nov 2026 (50th session): code map, task bundles, next-session prompt
- **State at start:** `Type_0_v5` with the 48th and 49th sessions' work, **not saved**. No Fusion work this session.
- **Done:** `.claude/CODEMAP.md` (227 lines: overview, tree, entry points, data flow, script index, where-index, docs map, gotchas); `tools/codemap.py` regenerates its AUTO sections (`--check` reports a stale map). `.claude/TASKS.md`: open work in 6 bundles (A to F) plus parked tasks, and the NEXT_PROMPT template. `.claude/NEXT_PROMPT.md`: bundle A. `CLAUDE.md`: navigation and handoff section. Tasks README: one bundle per session; last D-number D-369 (was D-364).
- **Left:** bundle B (stale docs: handover key-files D-336, root README `Type_0_v3`, task 20 branch, tracked `.pyc`, open-questions header, LiMo hole-square question).
- **Exact next step:** follow `.claude/NEXT_PROMPT.md` (bundle A: Y2, 3 mm seats, flat-bar plates, full check; needs the owner's save and Fusion, else bundle B then E1).

## State lines from the tasks README (moved unchanged from `docs/tasks/README.md` "State in five lines", 26 Nov 2026, 52nd session)
- **Moving-gantry mill (D-137):** one cast EG tub (about 88.8 kg), Ampreg 30 resin, hand-tamped; steel SHS 120 x 120 x 8 gantry beam; PrintNC-style rollers; two Y motors (Y1, Y2).
- **The CAD is the Fusion 360 model `Type_0_v3`.** `cad/v2/assembly.py` (CadQuery, fixed gantry) is the old design, kept as history only. Not every Phase 1 part is priced yet (see the budget line above).
- *History (fixed-gantry design, replaced by D-137):* **Task 01 answered (D-131):** no stripping, no granite plate. The owner's issue was picturing the assembly: see `docs/assembly-steps.md`. The owner finds it clear (D-133). Post-cure kept (D-129); portal bolted dry on shims, re-squared with an engineer's square after each move (D-128, D-132, D-133).
- Wave 1 order: 4 Jan 2027. Castings: April–May 2027.
- **D-246 (22 Nov): the PrintNC dual-carriage Z was tried and dropped; the Type 0 Z stays. Y braces and Y rollers stay. D-247: the PrintNC spindle clamp and tram blocks are on our Z moving plate (spindle 5 closer to the plate); D-248: block screws counterbored; D-249: tram-block screws M6 x 16. D-250 to D-252 (22 Nov): ATC wheel modelled at the front right (pickup X 200, Y -85), 4th cast-in strip on the right wall front face; whole-machine assessment in `docs/machine-assessment.md`. D-253 to D-255 (22 Nov): ATC bracket along X 200 from the tub front face (strip moved there), direct drive with 1 bearing, owner's fork on the wheel. D-256 to D-258: flat tub wall tops under a bolted 80 x 10 steel plate, strips 5 lower (modelled, not saved). D-259, D-260: one-piece printed ATC bracket, modelled. D-261: CAD clean-up, 26 loose screws removed and 15 unused holes filled; model saved 22 Nov (4th session). D-262: 112 missing joint screws modelled, saved. D-263 (23 Nov): BK12 riser holes tapped M6 x 22, NEMA 24 plate motor holes tapped M5 through, saved. Owner items: `docs/cad-cleanup-owner-items.md`.**
- Open design and layout issues (23 Nov): `docs/design-issues.md`. D-271 follow-up (23 Nov, 4th): Y fixed-end chain support moved 6 lower, hole cores in the strip and bar pockets cut, clash check clean; saved. D-264 (ISO 7380 Y block screws) and D-266 (2 M5 tube holes filled; the other two were not holes) modelled 23 Nov (5th); saved. D-277 (X 1610 plates kept, they fit the DFU1605) and D-278 (2 X block screws ISO 7380) 23 Nov (6th): modelled, not saved.
- D-279 (23 Nov, 7th): X BKHM12 riser BK12 holes tapped M6 x 22 as D-263; saved with D-278.
- D-280 (23 Nov, 8th): X gantry trigger mount 45 taller and its M6 x 20 target 45 higher, so the X home sensor sees it (was 46 short); saved.
- 23 Nov, 9th: D-271 docs done (BOM G06, X19 M6 x 25, X22 jack screws, pour quantity, tub cast-in features, spec-gaps). D-275 ATC hub modelled (8 flats, M4 fork screws, index flag and sensor at 202.5°); not saved.
- 23 Nov, 10th: section F with the owner. D-281 X roller tube 120 x 60 x 3 (top up 10), D-282 X roller angles 100 x 50 x 6, D-283 Y braces stay 75 x 50 x 6: all stock, G05 priced £78.62; modelled, not saved. Item 26 done (P1S bed fits).
- 23 Nov, 11th: Gemini review of the repo checked. Docs fixed: Y2 pins (D-284), LinuxCNC Y2 change list in task 19 (D-285), S04 note (D-286), PETG commissioning-part print settings (D-287), stale README and summary lines. **Open from the review:** task 18 must say how the wall-top plates are pulled onto the jack screws and how the 8 mm gap is poured without air; the ATC lower bearing idea (6804 in the motor plate) for Phase 2.
- 23 Nov, 12th: task 26 done. Rear ATC dropped (D-288, `docs/rear-atc-reach.md`): under the gantry only 124 from floor (Z 45) to carriage (Z 169); past the tub end it needs +367 Y travel. Front ATC kept; owner: "very very elegant, integrate and not a kludge". Next: front slot against the ATC keep-out (X ±107.5 against X 88).
- 23 Nov, 13th: ATC one-piece mount (D-289): machined 6082 mount, wheel 40 lower, rigid joint kept. Approved and modelled (D-290: 2 x 6804); strip 80 wide with 4 x M6 in the tub; not saved; **4 faults found after (motor cannot be fitted, lower screws buried (D-291: drop them), flag hits the web, sensor nut): fix before saving, see `docs/atc-wheel.md`.**
- 23 Nov, 14th: the 4 ATC mount faults fixed in the model (D-291 carried out, D-292 sensor in tapped web, D-293 flag recess); 4 leftover KFL004 M10 parts removed; sweep check clean. Then the real motor 17HS24-2004D-E1K in (vendor STEP) and the round cup replaced by 2 flat walls at ±Y; hub grub on the shaft flat (D-294). Not saved. Open: lower bearing retention, motor runout, cable route, front slot (task 24 item 6).
- 23 Nov, 15th: ATC redesign approved (owner's picture): FK12 block on a column of screwed plates, stub shaft, coupling, motor hanging below (ATC overhangs the bench front), tub plate 50 x 40 x 10 and strip 50 x 10 x 40. Spec and plan in `docs/superpowers/`; not modelled yet.
- 23 Nov, 16th: ATC FK12 plan tasks 1 to 4 modelled (FK12 + FF12 and coupling priced at LiMo, FK12 STEP in; old mount removed; hub, stub shaft, FK12, column plates, coupling, motor down to Z -46); not saved. Left: rest of task 4, tasks 5 to 7 (D-295 to D-297 not written). See the handover.
- 23 Nov, 17th: ATC plan task 4 finished (column joints and dowels, motor plate 8 thick, sensor grub; D-298) and task 5 done (strip 50 x 10 x 40, base L with a wall flange); clash check clean; not saved. Next: task 6 (sweep, spindle), task 7 docs (D-295 to D-297).
- 23 Nov, 18th: owner changed the ATC column to one aluminium angle (closed -X, open +X) and the base L to bent 4 mm steel with a U-channel arm (D-299); docs only, the model still has the old parts. Next: plan task 5b, then 6 and 7.
- 23 Nov, 19th: ATC plan task 5b modelled (D-300): column one 80 x 80 x 8 angle (cut, root R 6), far wall gone, bent 4 mm steel base L with U arm and a 70-wide upright (4 x M5 at 57 x 17); clash and key checks clean; **not saved**. Next: owner saves, then task 6, then task 7.
- 24 Nov, 20th: ATC base L replaced by one milled 6082 part (D-301): tub plate 10 thick, M6 heads proud, solid arm + 10-wide gusset, upright 70 x 52 x 8, M5 heads proud, 2 x dowel Ø5; clash clean; **not saved**. Next: owner saves, then task 6, then task 7.
- 24 Nov, 21st: owner turned the ATC wheel to a vertical plane (axis along Y); D-302 modelled, **not saved**: ATC 6 lower, 12 radial forks/holders on a front carrier (12-flat drum), top pickup (nose Z 112), angle and base L gone, column = one 6082 block with an ear onto the front strip. Open: drive torque (owner later), bench pocket, carrier weight, spindle sweep. Next: owner saves, then task 6 (sweep) with the new pickup.
- 24 Nov, 22nd: ATC front carrier remade as laser-cut and bent 5754 3 mm sheet (512 g, was 2.8 kg) on 8 x M4 x 70 steel standoffs, tabs tapped M4 (D-303); **not saved**. Open: pickup stiffness under the release push (owner to choose a fix), bend tolerance, flat pattern DXF, standoff stock. Next: owner saves and answers, then task 6.
- 24 Nov, 23rd: no Fusion connection, docs only. Standoffs are not the weak link: the 3 mm disc gives about 7 mm and the FK12 about 2 mm per 100 N along Y at the pickup fork (`tools/atc_carrier_stiffness.py`). D-304: flat 6 mm 5083 disc bolted straight to a 31 longer hub, forks with a foot on the disc, clips kept (about 40 N limit for 1 mm of give); column block floor removed. **Not modelled.** Next: model D-304, then task 6.
- 24 Nov, 24th: **V4 started (D-305 to D-307): fixed gantry, moving table, EG-filled extrusion base, steel beam and uprights, v3 wheel outside the right side.** Design doc `docs/superpowers/specs/2026-11-24-v4-fixed-gantry-design.md` approved; plan written (task 27).
- 24 Nov, 25th: **V4 plan Tasks 3 to 5 done (D-312 to D-314): BOM (£4,416.08, over budget), Fusion base, Y axis, uprights, beam with ground front plate, X and Z.** Model unsaved; next Task 6 (task 27).
- 24 Nov, 26th: **V4 plan Task 6 done (D-315, D-316): ATC wheel on the right, pickup X 402, centre Z -82 (hangs 110 below the base), drive outboard, D-304 disc and longer hub, bracket on the right upright; checks clean.** Owner saved `Type_0_v4` before; the wheel is **not saved**. EG fill not structural (D-315). Next: Task 7 (task 27).
- 25 Nov, 27th: **ATC mount reworked (D-317): one block on the end plate X+ face carries the FK12, a belt-driven short NEMA 17 and the sensor; nothing past the disc (machine X max 594 to 550).** Not saved (task 27).
- 25 Nov, 28th: **ATC hub is an off-the-shelf SHF12; fork disc a laser-cut 6 mm 5083 spoked wheel; index flag on the disc (D-318). Bellows hidden. Price-check list: `docs/price-check-task-18.md`.** Not saved (task 27).
- 25 Nov, 29th: **price check 18 run by curl: screws at Westfield Fasteners (new vendor; X20, F27, G09, X23, G08 priced; G08 stainless dowels accepted, D-319), K I Metals F26 and G11 confirmed. Phase 1 £4,462.73. Blocked: Aluminium Warehouse and Simply Bearings (429), StepperOnline (bot check), LiMo, AliExpress. Results in `docs/price-check-task-18.md`.**
- 25 Nov, 30th: **X motor bracket dropped: a second LiMo HM12-60-V on the X- beam pad is the X motor mount and fixed bearing (D-320); beam ends get 120 x 120 x 5 steel caps as EG dams (G12, £3.34). Phase 1 £4,479.10. Price check 18 retried: Aluminium Warehouse 429, StepperOnline captcha, no SHF12 at Simply Bearings. Model not changed (Type_0_v4 not saved).**
- 25 Nov, 31st: **Discord feedback on the V4 render checked (`docs/feedback-discord-2026-11-25.md`, D-321).** Owner wants all four worked up (task 28): upright ribs (checked: little gain in the frame model, the joint is the question), belt-fold Z and X motors, footprint against moving gantry + rack. Horizontal layout noted for later.
- 25 Nov, 31st (cont.): **joints checked (`tools/v4_joint_sweep.py`), rear shear plates modelled (D-323): one 10 mm plate per side behind the upright, bolted to the tray, upright and a spacer on the beam; `Type_0_v4` saved. Phase 1 £4,538.86.**
- 25 Nov, 32nd: **G15 rear-plate screws priced at Westfield + KJN (£20.94); Phase 1 £4,559.80. Z and X belt folds sketched (Z top about 110 lower, X about 105 shorter; the HM12-60 holds the coupling, so a pulley needs a stub shaft or a longer screw end) and the footprint drawn (`docs/task28-folds-and-footprint.md`). Docs only.**
- Background, only if a task needs it: `docs/HANDOVER.md`.

## 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 26 Nov 2026 (49th session): V5 plan Task 4, Y1 coupling and risers
- **State at start:** `Type_0_v5` version 3 open with the 48th session's work in it, **not saved** (the owner had not saved it). This session's work is on top; still not saved.
- **Decided (owner, Q&A):** **D-369** risers fastened as PrintNC's: HM12-60 and BF12 bolt into M6 tapped in the steel bar; separate M6 cap screws in counterbores hold each riser to the Y tube (tube wall tapped).
- **Done (Fusion, not saved):** D25L35 coupling modelled from the MH table (hubs Ø25 x 11.75, Ø10 bores, clamp slit and M3 hole; spider zone as a Ø25 envelope), Y -36.5 to -1.5; screw journal and motor shaft each 9.5 into a hub; 0 overlap with the screw, the motor and the HM12-60. Risers: HM12 60 x 20 bar Y -47 to 62.5, BF12 60 x 25 bar Y 714.5 to 750; tapped holes on the housing patterns; tube screws at PrintNC's positions. PrintNC Y1 risers, their screws and the NEMA23 screws hidden. Y travel now 489.4 (blocks against the riser end faces). Timeline: the same 4 warnings. `tools/fusion/v5_y1_place.py`, `docs/v5-model.md` updated.
- **Found:** PrintNC drill guide 3B's holes are 0.75 off its own riser screws (Y -24.25/55.75 vs -25/55): transfer-drill the riser or check the guide.
- **Left:** Y2 (mirror of Y1: blocks, DFU, BF12, HM12-60, motor, screw, coupling, risers), 3 mm seats (SEAT, D-363: delete the screw and riser components first), flat-bar nut and fill plates, full check (re-point the carriage, riser and grease-fitting lines). Still open: HM12-60 vs 24HS40 hole square (49.4 vs 50), ask LiMo.
- **Exact next step:** owner saves `Type_0_v5` (48th and 49th sessions' work). Next session does Y2: mirror the `Y1 screw and motor` parts and the two HGH20CA blocks to X +377.5 (check the cable lead goes outboard, +X) and hides PrintNC's Y2 parts as for Y1.

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 26 Nov 2026 (48th session): V5 plan Task 4, Y1 swap part 2 (DFU, HM12-60, motor, 1605 screw)
- **Done (Fusion, not saved; owner saved version 3 before it):** DFU1605 placed (axis X -377.5, Z 210, flange face Y 539, nut to Y 639, flats top and bottom). Its occurrence transform never holds, so a Move feature `DFU place` moves its bodies. HM12-60 placed (screw-end face Y 43, as PrintNC's HM12-57; motor end faces front; base Z 180) and 24HS40 on it (body to Y -172, cable lead outboard). PrintNC HM12-57 and NEMA23 hidden. **Then, from LiMo's end drawing (owner, now `cad/vendor/drawings/limo_1605_bk12_bf12_ends.png`):** the 1605 screw modelled (`Y 1605 Screw`, L 750, Y -11 to 739, Ø12 shoulder on the HM12 bearing at Y 43); the BF12 moved 5.1 forward (centre Y 733.15) and turned round so its circlip sits in the screw's groove. PrintNC's 1610 screw and coupler hidden. Screw clear of all bearings and the DFU bore. Overlap checks: only PrintNC parts being replaced are hit (old screw, coupler, 1610 nut plate and its M5 tie rods, 30-tall risers and their screws). Timeline: the same 4 known warnings, no errors. `tools/fusion/v5_y1_place.py` and `docs/v5-model.md` updated.
- **Found:** the HM12-60 STEP has its motor holes on a 49.4 square (its drawing: M4 on PCD 70 = 49.5), the 24HS40 STEP on 50. Ask LiMo which is right (owner).
- **Left:** D25L35 coupling (model it from the MH table, D-366; 16 gap between the Ø10 x 15 screw journal and the Ø10 x 20 motor shaft), risers 25 and 20 (hide the PrintNC risers and their screws), then Y2, 3 mm seats, flat-bar plates, full check (re-point the grease-fitting line).
- **Exact next step:** owner saves `Type_0_v5`; next session models the D25L35 10 x 10 in `Y1 screw and motor` from `cad/vendor/drawings/mh_jaw_coupling.webp`, centred on the gap between the screw journal end (Y -11) and the motor shaft tip (Y -27).

## 0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 26 Nov 2026 (47th session): V5 plan Task 4, Y1 hardware swap part 1
- **Decided (owner, Q&A):** **D-365** Y mounts from the owner's `cad/vendor/hm12_60.step` (third-party, 90 long, axis 30 above the base; confirm with LiMo); **D-366** couplings are the D25L35 10 x 10, modelled from the MH table (the owner's `mh2530_6.35_10_coupling.step` is not the bought part, not used); **D-367** Y screws on the roller centre, Z 210 (PrintNC 215): BF12 riser 25, HM12 riser 20 before the seat; **D-368** DFU1605 flange with 40 flats top and bottom.
- **Done:** owner saved `Type_0_v5` (version 2). Check script carriage line fixed (175 long, travel 477). Vendor STEPs imported into `Y1 screw and motor` and measured (frames in `docs/v5-model.md`). Placed: 2 x HGH20CA (in `Y rails and seats`) and BF12 (axis Z 210). DFU1605 imported, rail stub and screw piece hidden, 40 flats cut. PrintNC's HGW20CC, SFU nut and BF12 hidden. Script `tools/fusion/v5_y1_place.py`. **These Fusion changes are not saved.**
- **Left:** the DFU1605 transform does not hold (reads back at the origin; see `docs/v5-model.md`). Then HM12-60 (check which end takes the motor), 24HS40 (check the flange face Z), D25L35 (model it), 1605 screw at Z 210, risers 25 and 20; then Y2, 3 mm seats, flat-bar plates, full check (the check script's grease-fitting line only looks under `Y HGW20CC`, now hidden: re-point it).
- **Exact next step:** owner saves `Type_0_v5` (or says not to). Next session places the DFU1605 at axis (X -377.5, Z 210), flange face Y 539, and checks `transform2` reads back.

## 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 26 Nov 2026 (46th session): V5 plan Task 4 started
- **Decided (owner, Q&A):** **D-361** X frame tubes full width under the Y tubes, as PrintNC (replaces D-354's 670.7 between); **D-362** Y rollers RHS 80 x 40 (3 or 4 wall); **D-363** Y rail seats 3 mm in the model; **D-364** bed later: the owner chooses a T-slot bed and puts its STEP in `cad/vendor/`.
- **Done (Fusion, not saved):** PrintNC's parameters set in `Type_0_v5` (table in `docs/v5-model.md`): SHS 80 x 80 x 6 frame, 2 X tubes, RHS 80 x 40 x 3 rollers, cutting areas 485 so rails are 650 and screws 750, HGH20CA drill-guide pattern. The model gives X tubes and beam 835 and Y tubes 800 (D-353/D-354 priced 830.7 and 781.7): Task 8 re-prices. Baseline had no errors or warnings; now 4 warnings, all in the hidden SFU2010 plates.
- **Check:** `tools/fusion/v5_check_task4.py` (read-only). Y travel 477 (450 needed). The block grease fittings hit the BF12 riser at the hard end of Y (2.3 past), so the soft limit needs to be 3 short. Fill plates and SFU nut cut the new 80 x 40 roller (re-made in the swap). Gantry clear of the front tube and HM12 at Y min. The spindle-to-bed reach is not checked: no bed, no spindle yet.
- **Left:** see `docs/v5-model.md`, "Left for Task 4": Y hardware swap to the vendor STEPs (HM12-60-V and D25L35 have no STEP), 3 mm seats, flat-bar plates, bed, origin offset, script fix.
- **Exact next step:** the owner saves `Type_0_v5`, then the next session does item 2 of "Left for Task 4" (Y hardware swap) and re-runs the check.
## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 26 Nov 2026 (45th session): V5 plan Task 3 done
- **Decided (owner, Q&A):** **D-356** nut and fill plates are drilled aluminium flat bar; **D-357** HM12 and BF12 risers are steel flat bar with shims; **D-358** one X carriage plate: the Z fixed plate bolts straight onto the 4 X blocks; **D-359** 2 mm shims under the Z blocks and nut housing replace the D-205 pocket; **D-360** a bought 80 mm spindle clamp replaces PrintNC's (D-247).
- **Done:** `docs/v5-parts.md` lists every PrintNC part (Fusion names in `Type_0_v5`, STEP names where they differ) as kept, changed or dropped, with how made, stock, load and notes, plus the new V5 parts. `tools/v5_parts_check.py` **PASS** (52 rows; how-made only bought / printed / owner / shop grind / none; no mill, turn or laser). Joint check in Fusion (read-only, bounding boxes): every PrintNC structural joint is bolted, no welding.
- **Found:** `Type_0_v5` already exists in Fusion as a saved, unmodified copy of PrintNC at stock sizes (1182 timeline items, 94 parameters). Not changed this session. PrintNC has 3 X frame tubes; V5 buys 2 (D-354): what carries the bed and rack is for Task 4.
- **Left:** riser heights, M5/M6 thread length in the 6 mm tube wall, and the spindle clamp choice and price (Task 8). The two untracked STEPs in the repo (`PrintNC ... Elements to take.step`, `cad/v2/Facebutton v2 frame.step`) are not committed.
- **Exact next step:** plan Task 4: in `Type_0_v5`, set PrintNC's parameters for the V5 frame, Y axis and bed (sizes from `tools/v5_sizes.py`, D-353 to D-360), then the check script.

## 0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 26 Nov 2026 (44th session): V5 plan Tasks 1 and 2 done
- **Decided (owner, Q&A):** **D-352** the "nose" is the spindle front face, where the holder flange seats; **D-353** beam RHS 200 x 150 x 8 standing up; **D-354** frame tubes SHS 80 x 80 x 6; **D-355** X rails 122 apart on the beam front.
- **Done, Task 1:** the owner's ISO20-ER16 holder STEP is now `cad/vendor/iso20_er16_holder.step` (README row). Flange top to pull-stud top is 45.85 and the flange is Ø33 (the stand-in had Ø45). `tools/v5_sizes.py` **PASS**: holder tops 70.85 to 120 above the table.
- **Done, Task 2:** `tools/v5_beam.py` covers the flat face, the rail fit, Ix/Iy/J, mass and the beam's share of nose movement per 100 N (all under 1 µm for 200 x 150) for 4 beams and 4 frame tubes. `docs/price-check-v5.md` has K I Metals Store API prices by curl, 26 Nov: beam £88.95 and frame £94.29, both ex VAT, delivery not known.
- **Left:** the lever arms in `v5_beam.py` (173 front face to axis, beam centre 45 above nose max) are estimates until Task 5. Measure the delivered tube's corner radius before drilling. The holder STEP is converted from a drawing (taper modelled at 8.000°). Still open from the 43rd session: the 59 mm screw end inside the HM12 against the 95 drawing.
- **Exact next step:** plan Task 3. Write `docs/v5-parts.md`: list every PrintNC part (STEP `PrintNC V4 Metalcutter V4.0.33 Elements to take.step`, repo root) as kept, changed or dropped, with how each is made, then Q&A on flagged parts.

## 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 26 Nov 2026 (43rd session): V5 plan Task 1, sizing script
- **Decided (owner, Q&A):** **D-350** longest tool 100 (holder tops up to 120); **D-351** rack rows 80 apart, 40 gap, rack adds 150, Y travel 450.
- **Done:** `tools/v5_sizes.py` and `docs/v5-sizes.md`. Inputs are measured from the vendor STEPs, the drawings and the PrintNC STEP in the repo root (Y roller 175 with the nut, risers, beam ends), each one tagged with its source. Result: X travel 433, Y 450, Z 200; X and Y rails 650, X and Y screws 750, Z rail and screw 400 (all standard LiMo lengths, re-read by curl 26 Nov); beam = frame X 830.7; whip 3,433 rpm at 80 %.
- **Not done:** the lowest holder top waits for the **real ISO20 holder STEP**, which the owner is fetching (the 44 came from a stand-in; new CLAUDE.md rule). Until then the script ends `INCOMPLETE` (exit 2). The PrintNC STEP has no frame tubes. Check the 59 mm screw end inside the HM12 against the 95 drawing (the figure came from the 90 model).
- **Exact next step:** when the holder STEP is in `cad/vendor/`, measure the nose to holder top at pickup with the Jianken STEP, set `HOLDER_STACK`, and run until it prints PASS. Then plan Task 2 (`tools/v5_beam.py`, beam pick).

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 26 Nov 2026 (42nd session): CLAUDE.md rule, no stand-ins
- **Done:** new rule in `CLAUDE.md` (owner): never use a stand-in when an accurate STEP or drawing is available; if none is in the repo's folders, ask the owner to fetch it.
- **What is left:** V5 plan unchanged; Task 32 open.
- **Exact next step:** plan Task 1 of `docs/superpowers/plans/2026-11-26-v5-printnc.md`: write `tools/v5_sizes.py` and `docs/v5-sizes.md`.

## 0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 26 Nov 2026 (41st session): V5 design doc written (Task 31)
- **Decided (owner, Q&A):** **D-344** work area 400 x 250, 16 tools (2 rows of 8); **D-345** rack behind the bed, rows along X (Y travel about +150); **D-346** model starts fresh from PrintNC, not `Type_0_v3` (Claude had proposed v3); **D-347** (keep nose 175, rack at bed level) was found impossible in review and **replaced by D-348: +50 Z, nose 25 to 225**, rack holder tops about 70 to 120 above the table (at pickup the nose is 44 below the holder top; with 175 the rack fits only at 69 to 70 with 100 tools).
- **Done:** `docs/superpowers/specs/2026-11-26-v5-printnc-design.md`: goals, decisions, Claude's calls (beam SHS 120 x 120 x 8, inline drives, Type 0 Z on bought tooling plate, T-slot bed, sand, printed forks on extrusion, rail-seat pass mark 0.02 mm to check against HIWIN HG20 tolerances), a table of how each PrintNC "Printed-Milled" part is made under D-339, rough sizes (X travel about 430, Y about 450, Z 200), the rack height check, risks. **Beam section left open:** a 120 x 120 beam's 88 front face puts two HGR20 rails at most about 68 apart with no room for the BK12 or nut, so front-face X rails need a taller tube, a front bar, or rails top and bottom as PrintNC. No model, no BOM change.
- **Approved (owner: "taller beam, write plan"):** **D-349** beam is a taller steel tube standing up, both X rails on its front face; section picked in plan Task 2.
- **Plan written:** `docs/superpowers/plans/2026-11-26-v5-printnc.md`, 8 tasks (sizes script, beam pick with stiffness script, PrintNC parts list by how made, `Type_0_v5` frame/Y/bed, beam/X/Z, rack, rail-seat pour plan, BOM). Task 31 done; Task 32 open. Task 29 (V4 RFQ) still on hold.
- **What is left:** owner reviews the plan and picks how it is run (one task per session, as the project rule).
- **Exact next step:** plan Task 1: write `tools/v5_sizes.py` and `docs/v5-sizes.md` (no Fusion needed). Plan Task 4 needs the owner to open a fresh copy of the parametric PrintNC model saved as `Type_0_v5`.

## 0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 26 Nov 2026 (40th session): V5 started; weighted matrix of ideas to keep
- **Decided (owner):** **D-338** V5 starts (V4 kept as history); **D-339** shops do surface grinding only, everything else bought or printed (owner saw/drill/tap allowed: confirmed 26 Nov); **D-340** no wheel: fixed rack, 2 rows, 16 to 18 tools.
- **Done:** `docs/v5-idea-matrix.md` (tables from `tools/v5_matrix.py`; weights accuracy 25, cost 20, build 15, bought/printed 15, proven 10, carry 10, rack 5; out if it needs milling/turning/laser or scores accuracy 2 or less; sensitivity under 2 other weightings). Result, not decided: **close to stock PrintNC** (moving gantry, bolted steel tube frame, steel beam, epoxy-poured rail seats with grinding as fallback, inline drives, Type 0 Z on bought cut plate, T-slot bed, rack behind the bed under the gantry with +50 Z, sand fill). Screws C5/C7 a tie. Rack: 60 pitch, row of 8 spans 420, of 9 spans 480 (X travel must be at least that). Task 30 closed.
- **Biggest risks named in the doc:** ±0.02 on a PrintNC with +50 Z not shown; PrintNC no-welding not confirmed; grinding unpriced.
- **What is left:** owner answers the 4 questions at the end of `docs/v5-idea-matrix.md`, and says whether the V4 JLC prices (Task 29) are still wanted.
- **Exact next step:** all 4 matrix questions answered (owner-made allowed D-339; start from PrintNC D-341; epoxy pour first D-342; LiMo C5 D-343). Next session writes the V5 design doc (Task 31): `docs/superpowers/specs/YYYY-MM-DD-v5-printnc-design.md`, from the matrix's starting point, then the owner approves it; then next session writes the V5 design doc (Task 31) from the matrix winners.

## 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 26 Nov 2026 (39th session): Discord feedback, "too many custom parts" / use PrintNC
- **Done:** owner's and ihavenofish's Discord points checked against the repo: `docs/feedback-discord-2026-11-26.md`. No design change, no D-number, model untouched.
- **Findings:** V4 wave 1 is 30 custom pieces (about 22 shapes) over 4 shop processes (mill, lathe, laser, grind); Phase 1 already over budget. v3 was PrintNC on our EG tub and was left mostly for tub reasons (D-288, D-305); ihavenofish proposes stock PrintNC (own frame) with 3 changes: X rails on the front face, X overhang off one side for a rack along Y, +50 Z. A side rack fits about 6 tools per row (Ø45 holder flanges, about 60 pitch) in 300 Y travel. *(Corrected in the 40th session: first said 40 pitch, 8 to 9 tools.)*
- **What is left:** owner answers the 4 questions at the end of the feedback doc (above all: why a new machine rather than a PrintNC). JLC prices for `cad/v4/jlc-step/` still wanted either way.
- **Exact next step:** owner uploads the JLC parts and answers question 2; if "now", next session writes the one-page V4 vs PrintNC + 3 changes side-by-side (no modelling).

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 26 Nov 2026 (38th session): STEP export of the wave 1 custom parts for JLC instant quotes
- **Done:** 30 STEP files (one solid each, mm, at the origin) exported from the saved `Type_0_v4` (not changed) into `cad/v4/jlc-step/`, by process: `mill-6082` (8), `lathe-steel` (2), `laser-steel` (8), `ground-steel` (5, comparison only: JLC does not grind), `owner-made` (7, comparison only, D-329). Sizes checked against the names. Part sheet with qty, material and notes: `cad/v4/jlc-step/README.md`. Threads are not in the STEP (tap-drill holes only): mark them in the JLC form.
- **Note:** the Fusion API wrote STEP units as cm on one export and mm on the next. The files in the repo were checked: all mm, true size.
- **What is left:** owner uploads to JLC and records the instant prices; then put them against M11/M12/M17/G12/G13/F28 in the BOM. Task 29 steps 3 to 6 as before.
- **Exact next step:** owner uploads `cad/v4/jlc-step/mill-6082` and `laser-steel` files to JLC and sends the prices; next session puts them in the BOM, then Task 29 step 3.

## 0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 26 Nov 2026 (37th session): review of D-320 to D-337; stale D-337 values fixed in the docs
- **Done:** checked D-320 to D-337 against the BOM and `docs/v4-model.md`. The numbers hold (D-331 belt 250 mm / 50T at 75 mm centres, pull margins 2.3x to 3.2x; D-337 edge walls and rail/block positions; D-336 F01 £208.39). Stale values from before D-337 fixed: Y bar M8 screws `X = ±188` -> **`±183`** in `X23` (`docs/bom.md`, `docs/bom.csv`) and `docs/v4-model.md`; `rail_x` 205 -> **200** in the `docs/v4-model.md` parameter list. No decisions changed, model untouched.
- **Open points found (owner to decide, not changed):** (1) the `Ø14` bar-screw counterbore at `X ±183` reaches `X ±190`, exactly the rail edge: no margin (same as before at ±188 / rail 195); move 1 to 2 mm inboard? (2) D-320's "no bracket" and "coupling inside the HM12" are overtaken by D-326/D-331 but not marked; (3) D-333 "plugged/removed" for the 9 old Z-plate holes: the RFQ drawing must say which; (4) Phase 1 £4,386.61 is at least £186.61 over the £4,200 budget (X24, X25, F30, G10 and others unpriced); the X25 note still quotes an old £215.66 overrun.
- **What is left:** as the 36th-session entry: owner saves `Type_0_v4`, LiMo `865 mm` X screw, `M15`/`M16`/bearings prices; Task 29 steps 3 to 6.
- **Exact next step:** owner saves `Type_0_v4`; next session runs **Task 29 step 3** (assembly order and hex-key access check on `Type_0_v4`).

## 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 26 Nov 2026 (36th session): D-337 edge-wall fixes on `Table plate M11` and `X`/`Z` fold plates in `Type_0_v4`
- **Done (`D-337`, `Type_0_v4` NOT saved — owner saves in Fusion):**
  - **X & Z fold plates (`70 x 142 x 20` 6082):** removed the `4 x Ø8 x 6` HM12 counterbores (front edge wall was `1.25 mm`, now **`3.00 mm`** with plain `Ø4.5` through-holes); updated the `8 x` HM12 mounting screws from `M4 x 25` to surface-mounted **`M4 x 30`** A2 SHCS (`WF2362` in `X21`, price to re-check at checkout; heads clear pulleys by `13.5 mm` and belts by `3.75 mm` laterally / `5.8 mm` axially; envelope unchanged).
  - **Table plate `M11` (`460 x 330 x 25`) & Y rails:** moved `rail_x` inward `5 mm` from `205` to **`200 mm`** (Y bars `X ±175..±225`, M8 T-nut holes `X ±183`, Y rails `X ±190..±210`, Y blocks `X ±178..±222`, table block mounting holes + `16 x M5 x 16` screws `X ±184` and `±216`). Outer `X = ±200` M6 fixture hole columns are now centred between the rail block mounting holes; outer counterbore edge wall increased from `4.0 mm` to **`9.0 mm`**; drip-skirt clearance to blocks increased from `3 mm` to **`8 mm`**.
  - **Checks:** timeline **320 items, 0 unhealthy**; **0 unexpected overlaps** at `y_pos = 0, -150, +150`.
- **What is left:** owner saves `Type_0_v4` in Fusion and updates LiMo (`865 mm` X screw) + prices `M15`/`M16`/bearings + re-checks `WF2362` (`M4 x 30`) at checkout; Task 29 steps 3 to 6 (assembly check with key access, make-ability check per part, Fusion drawings + STEP per part, RFQ cover sheets).
- **Exact next step:** owner saves `Type_0_v4`; next session runs **Task 29 step 3** (assembly order check on `Type_0_v4`, verifying hex-key access for every screw and the pre-pour vs post-pour beam fastener sequence).

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 26 Nov 2026 (35th session): Task 29 step 2 and Task 27 Task 7 done — `Type_0_v4` finished (timeline 320, 0 unhealthy, 9 poses clean), BOM updated (£4,386.61)
- **Owner decisions (D-331 to D-336, Q&A):**
  - **D-331:** Z and X belt folds both use **75 mm centres** (`HTD 250-5M-15` 50T, fixing the 310 mm slip in `task28-folds-and-footprint.md`; Optibelt 5M-15 working pull 570 N vs 189 N Z / 251 N X stall, 2.3–3.0x margin, D-322), `2 x 6000-2RS` (`10 x 26 x 8`) in identical `70 x 142 x 20` 6082 fold plates and identical `Ø10 x 68` steel stub shafts (`Ø14 x 1.5` shoulder).
  - **D-332:** X- pad stays on the beam (`90 x 60 x 20` at `X -350..-260`, stepped `6.5 x 5.5` for the HM12's 12 mm flange); X DFU1605 C5 screw shortened from 900 to custom **865 mm** at LiMo (`tools/v4_sizes.py` PASS, whip 2,662 rpm). `G11` flat bar `160 x 20` now `980 mm` (£72.64 inc).
  - **D-333:** Tapered `150->80 x 145 x 20` 6082 `X nut bracket` bolts through `Z fixed plate` (`4 x M6 x 35` + `2 x Ø6 x 24` dowels); 9 obsolete v3 PrintNC roller holes in `Z fixed plate` plugged.
  - **D-334:** `Table plate M11` gets `9 x 6` blind (`20 mm`) M6 grid (`50 mm` pitch) + `4 x Ø8 H7 x 18` blind dowels + `Ø10 x 15` counterbores for `16 x M5 x 16` block and `4 x M5 x 25` nut screws.
  - **D-335:** Mild steel laser sub-pack (`Y motor plate 80 x 155 x 10`, `2 x nut spacers 52 x 40 x 5`, `Bottom sheet 500 x 670 x 3` `F28`); `2 x 120 x 120 x 5` beam end caps (`G12`, `8 x M5 x 16` + silicone); `4 x` side-mounted **PETG printed** drip skirts (`F32`, `164.5 x 67 x 3`, `8 x M4 x 10` into table side edges `X = ±230`, clearing `HGH20CA` blocks by 3 mm).
  - **D-336:** `F01` switched to `2 x 4.66 kg` Ampreg 30 SLOW packs (£208.39 inc, saves £145.61).
- **Model `Type_0_v4` (`docs/v4-model.md`, NOT saved — owner saves in Fusion):** timeline **320 items, 0 unhealthy**; **464 visible solid bodies**, all materials assigned (`Steel` 393, `Aluminum 6061` 33, `Aluminum 5083` 1, `Stainless Steel` 6, `ABS Plastic`/PETG 27, `Rubber` 7, `Granite`/EG 3); every joint hole has a modelled fastener; **0 unexpected overlaps across all 9 rest/limit/ATC poses**; overall envelope **`953.7 x 805.0 x 879.7 mm`**.
- **Task 27 Task 7 & BOM (`docs/v4-pour.md`, `docs/requirements.md`, `docs/v4-sizes.md`, `docs/bom.csv`):** `X18` (£30.82), `X21` (£18.75), `F28` fixings (£9.14), `F32` (£3.08), `G09` (£10.43), `X23` (£10.77), `M17` stub bar (£6.22) priced live by curl (Westfield + KJN + K I Metals, 26 Nov); dead v3 lines (`F07`, `X11`, `X13`, `X14`, `X16`) dropped; **Phase 1 priced total £4,386.61** (down £173.19 from £4,559.80; unpriced: `M15`, `M16`, `F30`, `F31`, `F33`, `G10`, `X24`, `X25`, plus laser/mill/lathe shop quotes).
- **What is left:** owner saves `Type_0_v4` in Fusion and updates LiMo (`865 mm` X screw) + prices `M15`/`M16`/bearings (`docs/owner-todo.txt`); Task 29 steps 3 to 6 (assembly check with key access, make-ability check per part, Fusion drawings + STEP per part, RFQ cover sheets). Note: ATC D-317 fault 2 (separate slotted motor plate) remains open for Phase 2 (`D-328`).
- **Exact next step:** owner saves `Type_0_v4`; next session runs **Task 29 step 3** (assembly order check on `Type_0_v4`, verifying hex-key access for every screw and the pre-pour vs post-pour beam fastener sequence).

## 0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 25 Nov 2026 (34th session): task 29 owner answers (D-329, D-330); V4 EG fill priced against two grouts
- **D-329:** the owner makes the simple parts (saw, drill, tap): base end plates, uprights, beam, beam rear spacers. Shops make the rest. If the upright joint faces need milling, the uprights move to the mill pack (step 4).
- **D-330:** the RFQ is split by process: laser (and bend), CNC mill, surface grind, lathe; one cover sheet per sub-pack. Parts sorted in `docs/tasks/29-quote-ready-design.md`.
- **EG fill against grouts** (owner asked): `docs/eg-fill-vs-grouts.md`. V4 fill 23.5 L (pockets 2 x 6.98, beam 9.57), about 54 kg. EG (P1, 11 %, provisional) **£4.95/L used**; bought for V4 £416.22 (kit) or £270.61 (2 x 4.66 kg) = £17.70 or £11.51 per litre. **Sikadur-42+ HE Cold Climate** £326.95 per 8.85 L = **£36.94/L**, £980.85 for V4. **Parex 100 Newton Grout** (cement) £46.96 per 12.5 L = **£3.76/L**, £93.92 to £140.88; not checked: aluminium contact, damping, water cure. Rawlins, curl 25 Nov; delivery unknown. `bom.csv` not changed.
- Task 29 is not finished: steps 2 to 6 (model, assembly check, make-ability, drawings and STEP, RFQ) remain and need several Fusion sessions.
- **Exact next step:** task 29 step 2: finish `Type_0_v4` (task 27 Task 7; D-320 X HM12 and pad; D-325 to D-327 folds with `cad/vendor/htd5m_20t_15.step`; replace the envelopes; set the material of every body; a fastener for every hole; clash check at the axis ends). Owner: pick the EG fill.

## 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 25 Nov 2026 (33rd session): goal set: a quote-ready design before wave 1 (task 29)
- **Owner's goal:** before wave 1 (4 Jan 2027) the design is fully defined, makeable and assemblable, so machine shops can quote the made-to-order parts.
- **Gap map written:** `docs/tasks/29-quote-ready-design.md`. Read from `Type_0_v4` (timeline 194, read-only, nothing changed): 19 made-to-order parts; 6 are envelopes or out of date (X BK12/BF12 pads and X motor bracket against D-320, X nut bracket, beam end dam, Y motor plate, drip skirts); every body has the material Steel. Steps: freeze V4 (task 28 questions), finish the model, assembly order with key access, make-ability check per part, drawings and STEP, RFQ.
- Budget: Phase 1 already £359.80 over and most of these parts are unpriced.
- **Owner answered (Q&A):** V4 frozen, no V5 (D-324); Z belt-folded with a stub shaft on 2 bearings in a fold plate on the HM12 (D-325); X belt-folded behind the beam with a motor plate on the HM12 again (D-326); X pulley on a stub shaft as Z (D-327); RFQ is wave 1 only, ATC later (D-328). Task 29 now lists 23 parts (4 fold parts, none modelled).
- **Exact next step:** owner answers the 2 questions left in task 29 (which parts to a shop and which they make; one shop or split by process). Then finish the model: task 27 Task 7, D-320 X HM12, D-325 to D-327 folds, envelopes, materials.

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 25 Nov 2026 (32nd session): G15 screws priced; Z and X belt folds sketched; footprint drawn (task 28)
- **G15 priced (curl, 25 Nov):** Westfield 16 x M10 x 30 socket cap 12.9 £6.98, 8 x M10 x 35 countersunk A2 £5.51, 12 x M8 x 20 12.9 £3.29; KJN 12 x M8 T-nut £5.16 (Store API). **£20.94; Phase 1 £4,559.80, £359.80 over.** The Westfield order now passes £40 ex, so delivery is free. The model draws the M10 x 30 with hex heads (socket cap fits). Owner to choose A2 or 12.9 (£7.28) for the countersunk screws.
- **Folds and footprint sketched, docs only:** `docs/task28-folds-and-footprint.md`, drawings from `tools/task28_sketches.py` (`docs/sketches/task28_*.svg`). Z: motor behind the Z fixed plate, HTD 310-5M-15, top Z 700 to about 590 (spindle top at Z max is 545, so little more is possible). X: motor behind the beam, HTD 250-5M-15, X min about -536 (D-320 inline, estimate) to about -430. Both: the HM12-60 holds the coupling, so a pulley needs a stub shaft on 2 bearings or a longer screw end (reopens D-207/D-211); X fold needs a motor plate again, against D-320. Belt margin (D-322) not checked; pulleys and belts not priced.
- **Footprint:** floor per work area V4 7.9, V4 X folded 7.3, v3 + wheel 9.3, v3 + 12-tool rack at 60 pitch about 5.5 (but 1.15 m² of floor against 0.85). Max is right on floor per work; it is more floor in total and goes back to the moving gantry.
- Fusion: `Type_0_v3` was opened read-only for its sizes; `Type_0_v4` is active again. Nothing changed or saved.
- **Exact next step:** owner answers the 3 questions at the end of `docs/task28-folds-and-footprint.md`. Task 27 (model D-320, Task 7) is still first in line.

## 0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 25 Nov 2026 (31st session): Discord feedback on the V4 render checked (D-321); upright ribs checked
- **Owner posted Discord replies** to the V4 render: Max (fixed vs moving gantry footprint and a straight 12-tool rack; belt-fold the Z motor; angle or flat-bar ribs on the uprights), rcw (turn it sideways, horizontal mill, for chips). Each checked against the V4 docs in `docs/feedback-discord-2026-11-25.md`.
- **D-321 (owner, Q&A):** work up all four of Max's points (task 28); horizontal layout noted for later, V4 unchanged.
- **Upright ribs checked** with `tools/v4_frame_stiffness.py` (tray B, ribs taken as fully joined): 2 ribs 50 x 10 or 100 x 10 on the front and rear faces make the upright 2.5 to 8 times stiffer in X, but the nose gains only 0.1 to 0.3 um per 100 N. The portal already carries X. The model takes the 150 x 90 upright joint as rigid: that joint is the open question (gussets down to the tray could pay; needs a joint check). The tool itself was not changed.
- **Z fold catch:** the Z brake is on the motor, so with a belt a broken belt drops Z. Owner chose a belt with margin, brake stays on the motor (D-322). X fold would cut about 150 mm of X length.
- **Owner: "Gussets, check joint".** `tools/v4_joint_sweep.py` (new) puts rotation springs at the upright foot and top. Hand estimate of both joints as drawn about 1e9 N mm/rad: X at the nose about 3.0 (table) and 3.7 (wheel) um per 100 N, against 1.6 and 2.0 with rigid joints. Y and Z barely change. Top joint is the worse: 2 M12 on the 50-wide edge's centreline. Foot: rear fish plate in the Y 335 plane (upright and tray rear faces coplanar). Top: brace options listed; need the model. Results in `docs/feedback-discord-2026-11-25.md`.
- **D-323 (owner: "One plate, foot + top"): rear shear plates modelled** in `Type_0_v4`, component `Rear shear plates (D-323)`: per side a 10 x 200 x 445 steel plate in the Y 335 plane on the tray rear profile (6 M8 T-nuts), the upright rear face (4 M10 tapped) and an 80 x 25 x 200 spacer on the beam rear wall (4 M10; spacer 4 M10 x 35 countersunk into the tapped wall, fitted before the EG fill). Clash check clean (only threads in tapped holes and T-nut screws in the unslotted profile). **Saved** (owner asked). BOM G13 £41.22, G14 £18.54 (K I Metals, curl), G15 screws not priced. **Phase 1 £4,538.86, £338.86 over.** Rough X at the nose with the plates: 1.8 to 2.1 (table), 2.2 to 2.6 (wheel) um per 100 N.
- **Exact next step:** G15 screws to price; then a session sketches the Z and X belt folds and draws the footprint comparison (task 28). Task 27 (save `Type_0_v4`, model D-320, Task 7) is still first in line.

## 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 25 Nov 2026 (30th session): X motor bracket dropped, X motor on a second HM12-60 (D-320); price check 18 retried; Phase 1 £4,479.10
- **Owner:** "X motor bracket 10 (envelope: beam end plate and EG dam X-, foot, motor plate): this part is silly, just use an integrated mount dont do this bracket nonsense on X. do the rest of the price check". Q&A: "Bought BK12 motor seat", "Yes, HM12-60 as Z", "Plain steel cap plate".
- **D-320 (BOM and docs only; the model is not changed):** a second LiMo HM12-60-V (as Z) is the X motor mount and fixed bearing, replacing the X BK12 and the bracket. Foot 60 x 95, centre height 25 (as the BK12): the screw axis stays at Z 325. X screw ordered with the Z-style 10 x 21.5 end (M05); the X BK12 is unused (M06). Both beam ends get a 120 x 120 x 5 steel cap as the EG dam: **new G12**, K I Metals 120 x 5 flat bar, £3.34 inc. **M13 x 2: £26.06.** Wave 1 £1,982.05 (schedule updated).
- **Price check 18 retried by curl:** Aluminium Warehouse still 429 (A06, M12); StepperOnline captcha (A03, M09), not passed; Simply Bearings answers but has **no SHF12** (A10); Ooznest 403. Nothing else in the list is curl-priceable. Results: `docs/price-check-task-18.md`, "second pass".
- **Phase 1 £4,479.10 (+£16.37), £279.10 over budget.**
- **Open for the model (Type_0_v4, still not saved):** replace `X motor bracket 10` and the BK12 with the HM12-60 (owner CAD as on Z); the X- pad is 50 x 80, the foot 60 x 95 (pad size and the G11 length); the mount position along X (bearing end on the screw shoulder, motor overhang past X -350); 2 cap plates at the beam ends. The NEMA 24 (60 square) on the 25 centre height hangs about 5 below the foot plane, so the motor flange must sit past the pad and the beam end (X -350): that fixes the mount's X position and the bearing shoulder on the 900 screw. HM12 holes 49.5 vs motor 50, and its 7001 bearing is C7 not C5 (both as Z; the owner turned the HM12 down for Y for these reasons, D-151).
- **Exact next step:** the owner saves `Type_0_v4`, adds the second HM12-60 and the X screw end to the LiMo basket, and prices the browser-only lines (owner-todo). Then a session models D-320 in `Type_0_v4` and D-317 fault 2, then plan Task 7.

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 25 Nov 2026 (29th session): price check 18 by curl: screws at Westfield Fasteners, K I Metals confirmed; Phase 1 £4,462.73
- **Done:** `docs/price-check-task-18.md` has a Results section. Screws priced at **Westfield Fasteners** (new vendor; its own price calculator answers curl; free UK delivery over £40 ex VAT, else £3.50): X20 £5.06, F27 £12.83 (with washers), G09 £11.41, X23 £11.39 (with 16 KJN T-nuts), G08 £5.96 (A1 stainless dowels, accepted by the owner, D-319). A Phase 1-only Westfield order is under £40 ex: £3.50 delivery, not in the total. ATC screws priced in the notes of A06, A09, A10 (Phase 2). K I Metals pages confirm F26 and G11 (and show drilling at £4 to £9 a hole). `bom.csv` updated, generators run. **Phase 1 £4,462.73 (+£46.65), £262.73 over budget.**
- **Flags for the owner:** Westfield is a new vendor. F27, G09, X23 and the ATC M8 lengths are Claude's proposals (M16 x 40, M12 x 60 / 35, M8 x 30): confirm from the model.
- **Blocked:** Aluminium Warehouse and Simply Bearings rate-limited (429) (A06, M12, A10 SHF12); StepperOnline bot check after one page (A03: 17HS16-2004S1 read at $9.13, driver not priced; M09); LiMo 403 (M05); AliExpress lines for the owner's browser. X18, X21 wait for the screw lists from the V4 model; F28 for a material; F30, G10, X25 for shop quotes.
- **Next step:** retry Aluminium Warehouse (`/products/<handle>.js`) and Simply Bearings (`/search/suggest.json?q=SHF12`) slowly by curl; then owner prices the browser-only lines. Model `Type_0_v4` still not saved (task 27, Task 7 next).

## 0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 25 Nov 2026 (28th session): ATC hub replaced by an off-the-shelf SHF12, fork disc a laser-cut spoked wheel (D-318); bellows hidden; price-check list; model not saved
- **Owner:** "The ATC hub need not be so substantial nor octagonal and the fork disk can be laser cut sheet metal spoked wheel"; "hide the bellows and list all the components which need a price check". Q&A: hub "something off the shelf", "6 spokes, 6 mm 5083", "Flag on disc".
- **Modelled in `Type_0_v4` (not saved), D-318:** the 8-flat hub is gone. An SHF12 shaft support (envelope: flange 47 sq x 7, body Ø25, bore 12) clamps on the stub end and bolts to the disc. The disc is a 6 mm 5083 spoked wheel: 12-gon rim, 6 spokes 30 wide, inner ring r 56, about 0.71 kg. The stub is redone with D-317 fault fix 3 and has no flange, so fault 1 is gone. The index flag is an M5 head on the disc at r 40; the LJ12A3 is at r 40 in a printed PETG sleeve on the wall. Clash check clean at wheel turns 0 to 30°; timeline healthy. The 4 bellows envelopes are hidden (not deleted). Details: `docs/v4-model.md`, last section.
- **BOM:** A06 is now the hub block only; A09 updated; new A10 (SHF12) and A11 (laser-cut disc), both unpriced. Phase 1 unchanged.
- **Price-check list:** `docs/price-check-task-18.md`: all lines still needing a price: the ATC lines (A03, A06, A08, A10, A11, screws), 15 Phase 1 lines with no price, and 13 with a partial or stale price.

**Left:** owner saves `Type_0_v4`; choose the actual SHF12 and check its drawing against the envelope; a DXF of the disc for a laser-cut quote (24 x M4 fork-foot holes from the fork model, 4 x M5, flag M5, R 6 window corners); D-317 faults 2 (separate motor plate) and 4 (M8 drawing note); the price checks in task 18; Task 7.

**Exact next step:** the owner saves `Type_0_v4` and runs `docs/price-check-task-18.md` (or picks the SHF12). A new session models D-317 fault 2 (motor plate), then runs plan Task 7 from `docs/superpowers/plans/2026-11-24-v4-fixed-gantry.md` with D-315.

## 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 25 Nov 2026 (27th session): ATC mount reworked: inboard hub block on the end plate (D-317); model not saved
- **Owner:** "the ATC bracket is a ridiculous shape, come up with something more elegant". Q&A: "Inboard hub (Recommended)" (over a hanger from the beam end and a tidied upright bracket), then "Approve, model it".
- **Why the old one was a dog-leg:** the right upright stands behind the wheel (Y 185+), so the bracket had to go round the 197 sweep to the outboard drive. The end plate X+ is right behind the wheel axis.
- **D-317 modelled in `Type_0_v4` (not saved):** one 6082 block on the end plate's outer face (flange with M16 head pockets, floor, motor web, wall). The FK12 goes through the wall and the stub runs to the hub's inboard face. GT2 20T/60T belt inside the block (X 293 to 307) from a 40-long NEMA 17 without encoder. The LJ12A3 sensor sits in the wall at r 44, with its flag on the hub. Bracket, column, coupling and 17HS24-E1K removed. Nothing is past the disc: ATC X max 435 (159 in), machine X max 594 to 550 (44 narrower; the beam end sets it).
- **Checks clean:** 184 timeline items healthy; wheel turned 0 to 30°; the four poses (engaged, lifted, withdrawn with a Ø20 x 100 tool, withdrawn lifted); table at y ±150. Only expected overlaps (M4 x 40 in the untapped stub flange). Details: `docs/v4-model.md` (Task 6 rework).
- **New constraint:** past X 265 the spindle needs a soft limit (nose 50 or higher); a 100 tool at nose 25 reaches the 60T at X 300.
- **BOM:** A03 (needs re-pricing: 40-long NEMA 17 plus driver), A06, A07 (coupling dropped), A08 back in (£9.32, 7 Nov price), A09; F26/X25: end plate X+ gets 4 x M8 tapped now (wave 1). Phase 1 still £4,416.08.
- Spec `docs/superpowers/specs/2026-11-25-atc-inboard-hub-block-design.md`, plan `docs/superpowers/plans/2026-11-25-atc-inboard-hub-block.md`.
- Fusion note: inside a base feature edit, `component.bRepBodies` is empty and the bodies carry other names; use `baseFeature.bodies` and match them by bounding box. A script that fails mid-edit leaves Fusion in the edit (design reads as direct); `commandDefinitions.itemById('BaseFeatureStop').execute()` gets out.

- **4 faults found after modelling (assembly walk-through), fixes written, not modelled:** FK12 screw heads 1 from the stub flange (sink the flange into the hub); motor cannot be fitted between the web and the wall (separate slotted motor plate); locknut cannot pass the Ø12 pulley seat (Ø8 seat, 60T bore 8); M8 positions set. See `docs/v4-model.md`, end.
- **Changed after the owner approved the spec:** pulleys moved next to the flange, a motor web added, the motor 40 long (about 0.45 Nm, not 48 and 0.59), the FK12 through the wall with its flange outboard.

**Left:** model the 4 fault fixes; owner saves `Type_0_v4`; owner confirms the D-317 sizes and the 40-long motor (A03 price); the 4 M8 and FK12/motor screws are not modelled; LinuxCNC keep-out past X 265; Task 7 (fill quantities per D-315, wave 1 lengths); the 14 unpriced BOM lines.

**Exact next step:** the owner saves `Type_0_v4`. A new session models the 4 D-317 fault fixes (`docs/v4-model.md`, last section), then runs plan Task 7 from `docs/superpowers/plans/2026-11-24-v4-fixed-gantry.md` with D-315, and adds the F26 X+ 4 x M8 to the wave 1 drawing notes.


## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 24 Nov 2026 (26th session): V4 plan Task 6 done: ATC wheel on the right side (D-315, D-316); wheel not saved
- **Owner saved the design as `Type_0_v4`** before this session's changes.
- **D-315 (owner):** the EG fill is not structural; a lean mix packed into the voids. Task 7's pour plan shrinks to quantities and fill order. The cheaper resin option (saves £145.61) is open again; BOM not changed.
- **D-316 (owner, Q&A):** pickup at spindle X 402, Y 0, nose Z 70 (lift to 120); wheel centre Z -82, so the wheel reaches Z -278, 110 below the base: it hangs past the bench edge (X 330 or less) or the machine goes on risers. Drive turned round to the outboard side (copied as v3 it landed in the end plate and table edge). Longest tool 100 below the nose.
- **Modelled:** component `ATC Wheel (Phase 2)`, 59 bodies copied from v3 (forks trimmed to a foot on the disc, holders, tools, hub 31 longer, FK12, stub, coupling, motor, column without ear and floor) plus the D-304 disc (6 mm 5083, no windows drawn) and a 6082 mount bracket envelope on the right upright's outer face. Checks clean: frame, carriage engaged, lifted (wheel turned 0 to 30°), withdrawn with a Ø20 x 100 tool; 184 timeline items healthy. Details: `docs/v4-model.md` (Task 6). Hand check: `tools/v4_wheel_fit.py`.
- **Machine envelope:** about 1,102 x 805 x 978 (X -508 to 594, Y -335 to 470, Z -278 to 700).
- A heavy read-only clash script locked Fusion for about 10 minutes; keep Fusion checks to bounding-box-filtered, few-pose scripts.

**Left:** owner saves `Type_0_v4` again (the wheel is unsaved); index flag and sensor not placed; bracket bolts; BOM A-lines for the disc, longer hub and bracket; Task 7 (fill quantities per D-315, wave 1 lengths: X travel 620, one Y set, plate and pads); the 14 unpriced BOM lines.

**Exact next step:** the owner saves `Type_0_v4`. A new session models the 4 D-317 fault fixes (`docs/v4-model.md`, last section), then runs plan Task 7 from `docs/superpowers/plans/2026-11-24-v4-fixed-gantry.md` with D-315.

## 0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 24 Nov 2026 (25th session): V4 plan Tasks 3 to 5 done: BOM, Fusion base and Y, uprights, beam, X and Z (D-312 to D-314); model unsaved
- **Task 3 (BOM):** `docs/bom.csv` for V4: v3-only lines dropped, V4 lines added. Phase 1 **£4,416.08, over £4,200**, and a lower bound: 14 lines unpriced (grinding F30, machining X25, bellows F31/F33, skirt F32, dowels, bolts, T-nuts, delivery). Owner: "Go over budget" for now, decide when the prices are in. Cheaper option on record: 2 x 4.66 kg Ampreg instead of the 22.68 kg kit (saves £145.61).
- **Task 4 (Fusion: base, Y, table):** tray B (540 in X, 670 in Y), rail bars 670, Y rails 500, one Y screw with rear motor, bellows and a table drip skirt. Owner: no carrier plate (D-313). Docs: `docs/v4-model.md`.
- **Task 5 (uprights, beam, X, Z):** flat-bar uprights at X ±270, beam X -350 to 540 with EG core and end dams, X rails 120 apart on one ground front plate 20 x 160 x 890 (D-312, Claude's call, owner no preference; about 2.4 x the roll stiffness of rails 70 apart), BK12/BF12 on ground pads, X bellows, v3 Z and spindle copied in. `tools/v4_sizes.py` updated: x_travel 620, base_width 640. Checks clean (nose 25/175, corners reached, carriage 19.6 clear of the uprights, longest tool clear).
- **Wheel (owner, D-314):** axis along X, on the right upright. Not modelled yet.
- **Fusion:** the V4 design is open as **"Untitled", not saved**. Type_0_v3 untouched. Reviews and fix rounds: `.superpowers/sdd/2026-11-24-v4-fixed-gantry/` (local, gitignored).

**Left:** owner saves "Untitled" as `Type_0_v4` (CNC mill project); plan Task 6 (wheel on the right upright, D-304 disc, sweep, tool crossing, enclosure size) and Task 7 (pour plan, wave 1 lengths: X travel 620, one Y set, plate and pads); prices for the 14 pending lines; minor review items in the SDD ledger (stale construction sketches, price-check-v4.md F29 text, bellows closing ratios 1/7 to 1/15).

**Exact next step:** the owner saves the Fusion design as `Type_0_v4`. Then a new session runs plan Task 6 from `docs/superpowers/plans/2026-11-24-v4-fixed-gantry.md` with D-314 and `docs/v4-model.md`, then Task 7.

## 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 24 Nov 2026 (24th session): V4 started: fixed gantry, moving table (D-305 to D-307); design doc written, not approved
- **Why:** outside feedback on v3: the front ATC wheel is in the way; rails want machinable faces; a hollow beam rings; tools better outside the frame on an extended gantry.
- **Owner (Q&A):** fixed gantry, table moves in Y on rails on top of the base; base bolted aluminium extrusion with voids filled with EG; steel SHS 120 x 120 x 8 beam; steel uprights bolted to the base sides; v3's indexing wheel outside the frame on the right (+X), one pickup (about +200 mm X); enclosure goes round the wheel.
- **Carried over (Claude's proposal, not objected to):** 400 x 250 x 150, Jianken ATC spindle, LiMo C5 1605 + HGR20, LinuxCNC/Mesa, £4,200, wave 1 on 4 Jan 2027 with lengths redone. Dropped: cast tub, moulds, Y2, front ATC.
- **Doc:** `docs/superpowers/specs/2026-11-24-v4-fixed-gantry-design.md` (builder check done; its 4 questions answered or marked as Claude's calls).

- **Owner approved the doc** ("ignore mass keep budget write plan"): no mass limit; £4,200 kept. **Plan written:** `docs/superpowers/plans/2026-11-24-v4-fixed-gantry.md`, 7 tasks: sizing script, owner picks profiles and prices, BOM and budget, then the new Fusion model `Type_0_v4` (base and Y, uprights and X/Z, wheel), pour plan and wave 1 lengths.

- **Plan run, subagent-driven (owner's choice).** Task 1 done and reviewed: `tools/v4_sizes.py`, `docs/v4-sizes.md` (X travel 630, X rail 850, X screw 900 (whips about 2,460 rpm, 12 m/min), Y rail 500, Y screw 600, Z 350, beam 890, base 670 x 660). Wheel pickup offset 85 is provisional: the wheel is about 392 across, so its plane (Task 6) may push X out. Task 2: `tools/v4_frame_stiffness.py`, `docs/v4-frame-options.md`, `docs/price-check-v4.md` (KJN Aluminium Profile, new vendor); owner chose tray B, uprights flat bar 50 x 150, beam full EG fill, ground rail bars (D-308 to D-311). Task 2's figures were not given a separate review; the owner read the options. SDD ledger: `.superpowers/sdd/2026-11-24-v4-fixed-gantry/progress.md` (gitignored, local only).

**Left:** owner's shop grinding price for the 50 x 20 bars; plan Tasks 3 to 7. The wave 1 order lengths must be redone before 4 Jan 2027.

**Exact next step:** a new session runs plan Task 3 (V4 BOM and budget) from `docs/superpowers/plans/2026-11-24-v4-fixed-gantry.md`, using D-308 to D-311 and `docs/v4-frame-options.md`.

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 24 Nov 2026 (23rd session): ATC carrier becomes a flat 6 mm disc on a longer hub, clips kept, column floor removed (D-304); docs only, not modelled
- **Owner:** "ATC needs a better solution than standoffs" and the displacement must leave enough room to engage and disengage the clips. The column block floor "need not really exist". Q&A: "Flat disc on a longer hub", "Keep outlines, cheek full height", "clips, the force is not going to be an issue". A fixed fence behind the holders (no clips) was drawn for the owner and declined.
- **No Fusion connection this session**, so nothing was modelled. `Type_0_v3` still has the D-303 carrier and the column floor.
- **Check** (`tools/atc_carrier_stiffness.py`, hand estimate): a push along Y at the pickup fork, per 100 N: D-303 about 9.4 mm (3 mm disc 7.0, FK12 tilt 2.0, stub 0.35, standoffs under 0.01). Flat 6 mm disc on the hub: about 2.6 mm, now mostly the FK12 tilt (range 0.7 to 4.0; its stiffness is not published). Engage: the Y stop leaves 3 past the pickup, so the give at the snap force must be less than the clip's throat-to-seat distance and under 3. With 1 mm allowed, the clip limit is about 40 N (23 to 85 N). Disengage: 30 stroke, ample.
- **D-304 (to model):** disc 5083 6 mm flat at Y -118 to -112, apothem about 150, Ø40 centre hole, 8 x M4 at r 41.75 into the hub; hub 31 longer forward (inside r 51), deeper counterbores for the hub-to-stub screws; forks get a foot on the disc's rear face (2 x M4 axial), clip mouth at Y -85 as now; standoffs, 16 standoff screws, 12 fork-to-tab screws and the bent carrier removed. Column block: floor Z -75 to -67 removed, outlines kept, cheek full height.

**Left:** model D-304 (Remove features, not body deletes; lesson in the 21st entry, now in `docs/handover-archive.md`); check the disc rear face against the real ISO20 holder flange; the owner's clip shape (arm spread against the neighbours at 30 deg); clash check; flat pattern no longer needed (flat disc: a DXF of the outline). Bench: FK12 tilt (50 N along Y at a fork, dial at the rim). Then task 6 (sweep).

**Exact next step:** the owner saves `Type_0_v3`. Then a session with the Fusion MCP reads this entry and D-304, models it, runs the clash check, and runs plan task 6.

## 0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 24 Nov 2026 (22nd session): ATC front carrier becomes laser-cut and bent 5754 sheet on 8 standoffs (D-303); modelled, not saved
- **Owner:** the solid 6082 carrier (2.8 kg) is "too large and substantial, make it from a laser cut and bended sheet material". Q&A: aluminium 5754 3 mm; tabs tapped M4 ("I'll just tap them"); bought standoffs to the hub.
- **Model:** `Front carrier 5754 3 mm sheet (D-303)` (base feature in `ATC Hub`): 12-gon disc Y -154 to -151 with 12 tabs bent +Y (inside R 3), tab outer face at apothem 142 (same fork seat), tab end Y -123.2 (fork step contact kept), tab 70 wide, tapped M4 (Ø3.3) at Y -132.25; Ø40 centre hole (key access to the hub-to-stub screws); 8 x Ø4.5 at r 41.75; 12 spokes 20 wide, 12 windows r 56 to 122, R 4 corners. **512 g** (was 2.8 kg). Old carrier removed (Remove feature). Fasteners (`Sheet carrier standoffs and screws (D-303)`): 12 x M4 x 8 countersunk fork to tab, 8 x M4 x 70 hex 7 AF male-female steel standoffs (stud into the hub's old M4 holes, 10 deep), 8 x M4 x 8 button head ISO 7380 at the front. The 20 old screws removed (Remove features).
- **Checks:** clash of carrier, forks, holders, tools, hub, new fasteners: only screws/studs in their holes and the fork step face (0.01 mm). Front envelope now Y -156.2 (button heads; was -153). Timeline 2195, 37 unhealthy (unchanged).
- **Stiffness (hand estimate, not simulated):** holder weight alone moves a groove about 0.05 mm. A radial push at the pickup fork (tool release or pull-off) goes out along a 3 mm tab and disc: roughly **1 to 3 mm at the groove per 100 N** (the 10 mm 6082 disc was about 30 x stiffer). Bend tolerance ±1 deg tilts a fork about ±1.1 mm radially at the groove (63 mm from the bend). The release force of the Jianken spindle is not known.
- **Not done:** standoff not confirmed in stock (accu.co.uk 403, RS no answer to curl); no flat pattern/DXF (body is solid-modelled, not a Fusion sheet-metal body).

**Left:** owner decides the pickup stiffness fix (options in D-303: a fixed stop under the pickup fork, solid disc without windows, or thicker 5083), and whether ±1 deg bends are acceptable or the tabs get a shim/adjustment; flat pattern DXF for the laser service; standoff stock and price (owner's browser); then task 6 (sweep) as in the entry below.

**Exact next step:** the owner saves `Type_0_v3` and answers the stiffness question (D-303). Then a new session applies the answer, makes the flat pattern, and runs plan task 6.

## 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 24 Nov 2026 (21st session): ATC wheel vertical, 12 radial pockets, column one block (D-302); modelled, not saved
- **Owner moved the ATC** (90 deg about X: axis along Y, wheel in front of the tub, drive under the tub front). Q&A: top pickup with radial holders; lower 6; column top plate + motor plate one part joined by a -X cheek and a floor; angle gone; 12 pockets; bench pocket under the tub; drive torque "will sort later".
- **Model:** ATC 6 lower (centre X 200, Z -40). `Column block 6082 (D-302)`: front plate Y -48 to -37, ear to the strip (2 x M6 x 20 at X 185/215, Z 21), -X cheek, floor Z -75 to -67, motor plate Y 8 to 16, nothing above Z -17 under the tub; FK12, coupling, motor, sensor unchanged. Old angle, top and motor plates removed (Remove features); base L and its fixings deleted. 12 forks (owner model turned: plate perpendicular to the radius, mouth +Y), groove r 142 at Y -85, fork top Z 107 at the pickup; 12 holders and tools pointing in (tips r 56). `Front carrier 6082 (D-302)` in `ATC Hub`: disc, 12-flat drum (apothem 142) the fork tabs screw onto (M4 x 12 csk, radial), Ø40 boss, Ø96 flange on the old hub with 8 x M4 x 12 in the old fork holes. Hub, flag, stub shaft unchanged.
- **Checks:** clash of all ATC bodies and the tub: only screws in tapped holes, the sensor in its M12, the fork step contact. Timeline 2171, 37 unhealthy (old). Envelope X -22 to 396, Z -236 to 156.
- **Lesson:** deleting a body made by a base feature deletes the whole base feature (the sensor grub went with the base L fixings; remade). Use Remove features.

**Left:** drive torque (A03 0.8 Nm holding against about 0.65 Nm per holder, 2.5 Nm worst, and power-off swing; owner to decide: worm box, planetary, bigger motor); carrier 2.8 kg solid, lighten; bench pocket and wheel space (bench docs); spindle sweep at nose Z 112 vs holders at ±30 deg (task 6); docs `docs/atc-wheel.md` and BOM (task 7, D-295 to D-297).

**Exact next step:** the owner saves `Type_0_v3`. Then a new session reads this entry and D-302 and runs plan task 6 (sweep method in `docs/atc-wheel.md`) at the new pickup: X 200, Y -85, nose Z 112, slide to Y -55.

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 24 Nov 2026 (20th session): ATC base L becomes one milled 6082 part (D-301); modelled, not saved
- **Owner Q&A (D-301):** replace the bent 4 mm steel base L with a single milled part: 6082-T6, solid 50 x 20 arm + gusset, made by a CNC service, old-spec fixings; then (counterbores on the tub plate face the wall upright 85 away, so a 3-axis spindle cannot cut them) **M6 heads proud**.
- **Model:** bent body removed; component renamed `ATC Base L (6082, milled)`, one body (features: plate+arm extrude, upright, gusset, R 3 fillets, 2 hole cuts): tub plate 50 x 40 x 10 (Y -47 to -37, Z -10 to 30, 2 x Ø6.6 at X 185/215, Z 21); arm 50 x 20 Z -8 to 12 to Y -133.8; gusset X 195 to 205, Z 30 at Y -47 to Z 12 at Y -78; upright 70 x 52 x 8 (X 165 to 235, Y -141.8 to -133.8, Z -8 to 44) with 4 x Ø5.5 (X 172/229, Z 21/38), 2 x Ø9 key holes (X 193/207, Z 38), 2 x Ø5 dowel holes (X 186/214, Z 24); R 3 inside corners. 368 g (volume x 2.70; body material still says Steel, like the other 6082 parts).
- **Angle:** 2 x Ø5 through the tub-side leg at X 186/214, Z 24 (dowels).
- **Fasteners** (`ATC Fasteners`, base feature `Base L milled fasteners (D-301)`): the 6 old base L screws deleted; new 2 x M6 x 16 (head Y -53 to -47, tip Y -31), 2 x M5 x 20 at X 172 and 2 x M5 x 16 at X 229 (heads Y -133.8 to -128.8, tips unchanged), 2 x dowel Ø5 x 16.
- **Checks:** interference of the 22 bodies around the base L: only screws in tapped holes (M6 in the strip, M5 in the angle). Proud M5 heads reach r 56.1 of the wheel axis (holders start r 66.5); gusset at Y > -78. Key swing worked out by hand, not with key bodies: M6 key blocked only toward +X (gusset) and down (arm), more than 180 deg free; M5 and the M4 through the Ø9 holes from +Y, free. Timeline 2181, 37 unhealthy (all old). Lowest Z -46.

**Left:** task 6 (sweep, spindle against the wheel, rerun static overlap and masses), task 7 docs (D-295 to D-297, BOM: angle 80 x 80 x 8 and the milled base L, prices only from a live page or a service quote). Owner job 6: save, angle root R 12 or less.

**Exact next step:** the owner saves `Type_0_v3`. Then a new session reads this entry and runs plan task 6 (`docs/superpowers/plans/2026-11-23-atc-fk-block-column.md`, sweep method in `docs/atc-wheel.md`), then task 7.

## 0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 23 Nov 2026 (19th session): ATC plan task 5b modelled (D-300): angle column and bent 4 mm steel base L; not saved
- **Owner Q&A (D-300):** angle 80 x 80 x 8, legs cut; base L without dowels (M5 only); root radius unknown, so R 6 modelled; the base L upright widened so the M5s spread again.
- **Column:** the tub-side wall body became the angle (`Column angle 80 x 80 x 8 cut ...`): trimmed to X 168, -X leg X 168 to 176 down to Y -208, root R 6; old base L holes filled. Wall -Y and its 5 joint parts removed; its unused top plate holes and motor plate taps filled; the screw at X 172, Y -202.2 kept for the -X leg. New: 1 x M4 x 16 + 2 x dowel 4 x 16 (top plate to -X leg), 2 x M4 x 12 (-X leg into the motor plate edge, Z 38). Motor plate trimmed to X 176 with an R 13 corner relief. Clearances: -X leg 2.65 to the sensor, 2.85 to the motor; root up to about R 12 fits (motor plate relief), the motor alone about R 18.
- **Base L:** component renamed `ATC Base L (steel 4, bent)`, the 6082 body removed; new one body (material Steel, 375 g): tub upright 50 x 38 (Y -41 to -37, Z -8 to 30, 2 x Ø6.6), web Z -8 to -4, side flanges up to Z 12 (Y -132.8 to -46, 1 mm relief), wall upright 70 wide (X 165 to 235, Z -8 to 44) with 4 x Ø5.5 at X 172/229, Z 21/38 and 2 x Ø9 access holes over the motor plate M4 heads. Bends R 4 inside, R 8 outside: **not confirmed with a bending service** (SendCutSend guide by curl: U channel base ≥ 2 x flange, met; their min-flange table did not load by curl).
- **Screws:** 2 x M6 x 12, heads proud (tip in the strip hole, 2 short of its back face); 2 x M5 x 16 at X 172 tapped 16 deep along the -X leg (1.9 wall each side), 2 x M5 x 12 at X 229. Cosmetic threads on all new taps. One fault found and fixed: the -X leg join half filled the M4 tap at X 172, Y -145.8 (re-cut).
- **Checks:** clash of every changed body: only screws in their tapped holes (and old: sensor in M12, FK12 screws, grub). Key reach (hex keys as bodies): **the motor M3 in the closed corner (X 184.5, Y -158.5) gets only 2 x 35 deg of 2.5 key swing in place (needs 60): owner chose to screw the motor to the motor plate on the bench, then slide the pair in from -Y (path checked clear)**; the other 3 M3s 120 deg or more; -X leg M4s, base L M5s (long arm in the channel), M6s, motor plate M4s through the Ø9 holes: all clear; coupling and locknut from -Y and +X: only a stand-in tool on the wheel (turn the wheel). Timeline 2173, no new item unhealthy (37 old ones). Lowest Z -46.
- Masses: angle 250 g, top plate 125 g, motor plate 40 g (2.70); base L 375 g (7.85).

**Left:** task 6 (sweep, spindle against the wheel, rerun static overlap and masses), task 7 docs (D-295 to D-297, BOM lines incl. angle 80 x 80 x 8 and the bent base L; prices only from a live page). Owner list: `docs/owner-todo.txt` job 6 (save, angle root R 12 or less, bending service: inside radius, minimum flange, corner relief); ask LiMo DB or DF pair and D20L25 hub depth.

**Exact next step:** the owner saves `Type_0_v3`. Then a new session reads this entry and runs plan task 6 (`docs/superpowers/plans/2026-11-23-atc-fk-block-column.md`, sweep method in `docs/atc-wheel.md`), then task 7.

## 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 23 Nov 2026 (18th session): owner changes the ATC column to one angle and the base L to bent 4 mm steel (D-299); docs only, not modelled
- **Owner (D-299):** the column is one continuous L in plan (aluminium angle): the tub-side wall plus a leg closing -X; the far wall goes; +X and -Y open. The base L is one laser-cut and bent 4 mm steel part from a bending service, the arm a U channel (long edges bent up 20, top Z 12), no gusset. Arm bending stiffness about as before (EI about 2.2e9 against 2.3e9, hand calc); end bends and twist not worked out: bench check.
- Spec has a revision section at the top; plan has a new **task 5b** (remodel, with the checks: -X leg squeezed between motor X 179 and sensor edge about X 165.3, leg ends inside r 58, angle root radius at the motor corner, sheet details: no counterbores in 4 mm, M5 row near the bend, upright Z layout, dowels); task 6 static check unticked (rerun).
- This session had no Fusion tools: **the model `Type_0_v3` still has the 2-wall column and the machined base L** (and is still not saved).

**Left:** task 5b, task 6, task 7 (D-295 to D-297, now pointing at D-299 for the base L). Ask LiMo: DB or DF pair; D20L25 hub depth. Prices for the angle and the bent part only from a live page.

**Exact next step:** the owner saves `Type_0_v3` (tasks 1 to 5 are healthy). Then a session with the Fusion MCP reads this entry and does plan task 5b (`docs/superpowers/plans/2026-11-23-atc-fk-block-column.md`), asking the owner the angle size first, then task 6, then task 7.

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 23 Nov 2026 (17th session): ATC FK12 plan task 4 finished and task 5 done in the model (not saved); clash check clean
- **Owner Q&A (D-298):** motor plate 8 thick (Z 34 to 42) with M4s into its edges, motor screws M3 x 12; dowels only at the top plate; the base L arm ends in an upright flange screwed to the tub-side wall from the tub side (only 3.2 between the motor and the wall's inside face, and the motor goes in before the base L).
- **Task 4 finished:** top plate to each wall 2 x M4 x 16 (X 172/228, counterbored Ø8 x 4.5) + 2 x Ø4 x 16 dowels (X 186/214); each wall to the motor plate 2 x M4 x 12 along Y at X 193/207, Z 38 (counterbored in the walls' outer faces); sensor lock: M4 x 4 brass-tip grub from the ear edge along 202.5°, Z 92. Cosmetic threads on all tapped holes. Locknut stand-in given an Ø11 bore (it was solid).
- **Key reach measured** (6 x 6 path at Z 49.5, 67.5, 76 from ±X): only the stand-in tool on the wheel at X 286 (or 114) is in the way, 76 from the coupling; turn the wheel. Walls, plates and motor clear.
- **Task 5:** tub: old 80-wide strip removed, its pocket and 2 cores filled; new pocket 50 x 10 x 40 (X 175 to 225, Z -10 to 30) and 2 x Ø6.6 cores Y -27 to -25 at X 185/215, Z 21; strip `Steel strip 50 x 10 x 40 front (ATC, 2 x M6 ..., D-297)`. New component `ATC Base L (6082)`, one body: tub plate 50 x 40 x 10, arm 50 x 20 (Z -8 to 12) to Y -133.8, flange 70 x 38 x 8 (X 165 to 235, Z -8 to 30, Y -141.8 to -133.8), gusset 10 wide X 195 to 205 (Y -47 to -78, Z 12 to 30). 2 x M6 x **12** (not x 20: x 20 would go 4.5 past the strip's 2 deep core) in Ø11 x 6.5 counterbores; counterbore edge to gusset 4.5 (≥ 3). Flange: 4 x M5 x 16 at X 170/230, Z 0/24, heads on the tub side, tapped through the wall; 2 x Ø5 x 12 dowels at X 186/214, Z 24.
- **Clash check, one part at a time (now fast: about 1 min):** every new ATC body touches only its own threads (screws in tapped holes, sensor in M12, locknut on the shaft thread). Old, not ours: hub against each fork 2.6 mm³ (hub top unchanged since D-275); the motor STEP's own 2 inner bodies overlap it.
- Mass of the machined parts 1.2 kg (base L 346 g, hub 270 g, walls 278 g, top plate 125 g, stub shaft 98 g, coupling 55 g, motor plate 42 g). Lowest point Z -46. Note: these 6082 bodies carry Fusion's default material "Steel"; the masses above use 2.70 for 6082.
- Timeline 2111 items, none of the new ones broken. **Not saved.** Model scripts: a script that raises an error is rolled back, so results go to a file in the scratchpad.

**Left:** task 6 (sweep of hub, forks, screws, holders and flag; spindle against the wheel at drop-off, pickup and lifted); task 7 docs (D-295 to D-297 not written yet; `atc-wheel.md`, `cast_in_features.md` strip row, `design-issues.md` bench overhang, BOM A06/A07 and new lines, now with the base L flange and the 8 thick motor plate). Ask LiMo: DB or DF pair; D20L25 hub depth. Owner: the M5 heads at Z 0 sit 0.75 beside the arm (key goes in along Y; a ball-end key helps).

**Exact next step:** the owner saves `Type_0_v3`. Then a new session reads this entry and runs plan task 6 (`docs/superpowers/plans/2026-11-23-atc-fk-block-column.md`, sweep method in `docs/atc-wheel.md`), then task 7.

## 0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 23 Nov 2026 (16th session): ATC FK12 plan tasks 1 to 4 done in the model (not saved); checks not run
- **Task 1 (committed):** LiMo sells the FK12 only as an FK12 + FF12 set: C5 with angular contact bearings **$14.29**, coupling D20L25 **$2.86** (custom bores 3 to 10, so 8 x 5 is fine; hub depth not on the page; D20L30 same price). BOM A07 now "FK12 + coupling", £12.97 at list, ex shipping (curl, 23 Nov). The FF12 in the set is the tilt fallback block. LiMo's FK12 STEP is in `cad/vendor/fk12_limo.step`, measured sizes in `cad/vendor/README.md`: flange Z 0 to 10 (44 across flats, Ø54), nose Ø36 x 17, 4 x Ø4.5 on PCD 44 at 45° to the flats; collars stick out 0.2 at the top and 0.8 below the nose. **The STEP names the bearing pair DB (back-to-back); the spec assumed DF.** Not confirmed: ask LiMo; the bench tilt test stays.
- **Task 2:** 12 Remove features (timeline 1892 to 1903): mount body, 2 x 6804, spacer, 2 x M6 x 20 into the strip, 4 x M3 x 12, sensor M4 grub, hub M4 grub. The old components (`ATC Mount ...`, `Bearings 2 x 6804 ...`, `ATC Posts`) are still there, empty.
- **Task 3:** hub (component renamed `ATC Hub`): spigot cut, relief filled (flat Z 119), Ø12 pilot 6 deep, 4 x Ø4.5 + Ø8 x 4.5 counterbores at r 14 (0/90/180/270°). New `ATC Stub shaft (FK12)`: pilot Ø12 Z 119 to 125, flange Ø40 Z 114 to 119 (4 x M4 tapped), shoulder Ø14 Z 108.2 to 114 (on the FK12 top collar), journal Ø12 Z 82 to 108.2, thread Ø11.98 with cosmetic M12 x 1 Z 71 to 82, drive Ø8 Z 60 to 71. 4 x **M4 x 12** hub to flange (not x 10: x 10 gives only 2.5 of thread). M4 heads 13.3 from the forks.
- **Task 4:** `ATC Block FK12 (A07)`: vendor STEP, placed by moving that occurrence (flange top Z 108, nose to Z 81); Chinese part names renamed. 4 x M4 x 12 FK12 to top plate. `ATC Column plates (6082)`: top plate 70 x 70 x 12 Z 86 to 98 with an ear at -X (r 10 round the sensor), Ø36 bore, 4 x M4 tapped, M12 x 1 tapped for the sensor; walls 70 x 8 Z -8 to 86 at Y -149.8/-141.8 and -206.2/-198.2; motor plate 50 x 48.4 x 6 at **Z 34 to 40** (not 28 to 34: the plan's Z put the motor shaft only 5 into the coupling and the motor down to -52). Motor moved down 47 (Move feature): face Z 34, shaft tip Z 58, **lowest Z -46**. 4 x M3 x 10. `ATC Coupling 8-5 (LiMo D20L25, A07)` Z 46 to 71 (motor shaft 12 in, drive end 11 in, ends 2 apart). Locknut stand-in Ø22 x 8.5 Z 71.7 to 80.2 (in `ATC Fasteners`), 0.7 above the coupling. Sensor not moved (it already sits in the ear's hole, face Z 114).
- Timeline 2072 items, none of the new ones broken (Group27, the import group, reports "unknown"; its items are healthy). **Not saved.**
- **Not done in task 4:** the M4 lock grub hole for the sensor from the ear edge; screws and dowels joining walls, top plate and motor plate; the 2.5 key reach (by eye: the column is open at ±X from Z 40 to 86 and the coupling is 25 in from the wall ends, so it should be fine; measure).
- **The clash check timed out twice** (the MCP call, even with a region filter): run it in smaller pieces (one new body at a time against the region bodies).

**Left:** the rest of task 4 above; task 5 (base L and new strip); task 6 (checks: static, sweep, spindle, mass); task 7 docs (**D-295 to D-297 not written yet**; `atc-wheel.md`, `cast_in_features.md`, `design-issues.md` bench overhang, BOM A06 and the plate line). Ask LiMo: DB or DF pair; D20L25 hub depth.

**Exact next step:** a new session reads this entry and the plan `docs/superpowers/plans/2026-11-23-atc-fk-block-column.md`, finishes task 4 (sensor grub, plate joint screws and dowels, key reach), runs a clash check of each new ATC body on its own, then does task 5. The owner may save `Type_0_v3` first (the model is healthy).

## 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 23 Nov 2026 (15th session): ATC redesign approved: FK12 block, plate column, stub shaft (spec and plan; not modelled)
- Owner sent a picture of another machine's ATC (column beside the frame, wheel on a small block, motor hanging under) and its designer's note: "just a ball screw support block and motor mount, and one little custom stub shaft". Owner: the tub flange is much oversized.
- Q&A: approach A (FK12 flange block on a column of screwed 6082 plates; B tube column and C BK12 on a plate dropped); motor hangs below like the picture, lowest point about Z -46 (was -10), so **the ATC overhangs the bench front edge**; tub plate **50 x 40 x 10**, cast-in strip **50 x 10 x 40**, 2 x M6 at X 185/215, Z 21.
- FK12 sizes from THK sheet A15-314 (shaft 12, L 27, flange H 10, nose Ø36 g6 x 17, flange Ø54, 4 x Ø4.5 on PCD 44, 7001 DF pair, M12 x 1 locknut), fitted by THK mounting method B (flange on top of the plate, locknut inside the column).
- Spec approved: `docs/superpowers/specs/2026-11-23-atc-fk-block-column-design.md`. Plan: `docs/superpowers/plans/2026-11-23-atc-fk-block-column.md` (7 tasks). No D-numbers yet (plan task 7 adds D-295 to D-297). Nothing changed in `Type_0_v3` (it was saved at the start).
- Known risk in the spec: the FK12's DF pair is weak in tilt; bench test, fallback FF12 floating block lower in the column.

**Left:** everything in the plan: prices and FK12 CAD (curl), remove the old mount, hub and stub shaft, FK12 and column, base L and strip, checks, docs.

**Exact next step:** a new session runs the plan `docs/superpowers/plans/2026-11-23-atc-fk-block-column.md` from task 1 (the owner picks subagent-driven or native; native recommended).

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 23 Nov 2026 (14th session): ATC mount faults fixed (D-292, D-293); real motor in, 2-wall mount (D-294); sweep clean
- Owner Q&A: sensor held in a tapped web (D-292); flag fix as proposed (D-293). D-291 carried out.
- Modelled in `Type_0_v3`, **not saved** (17 features, all healthy; the 35 broken timeline items are older): motor pocket Ø62 cut through the arm (Z -10 to 81), motor goes in from below; Z 0 flange holes, strip holes and tub cores filled, 2 M6 x 20 removed; web top recessed Z 115 to 119 (r 30 to edge), boss Z 118.5, hub underside relieved 0.5 (r 11.5 to 17); sensor hole Ø11 + cosmetic M12 x 1, M4 hole + cosmetic thread from the web edge, M4 x 8 grub body. Mount now 675 cm³.
- **Sweep check found 4 leftover old parts:** 2 x M10 x 30 and 2 x M10 nuts of the old KFL004 (component `Joint screws added (D-262)`), through the hub and forks: removed. After that the sweep (hub, forks, screws, holders 0 to 45°; flag and hub grub 0 to 360°) against all static bodies nearby: no hits. Static overlaps only screws in tapped holes.
- **Real motor (owner sent the 17HS24-2004D-E1K PDF and STEP, kit 1-CL42T-S08-V41, £39.43):** files in `cad/vendor/`, STEP imported into `ATC Drive`, placed by a Move feature (body Z 1 to 81, shaft to Z 105, boss at +X), stand-in removed. It showed a cable boss that could not pass the Ø62 pocket, cables leaving upwards, and a shaft flat only at Z 90 to 105. **D-294 (owner):** round cup replaced by 2 flat walls at ±Y (open at ±X, cables out at +X), arm end squared, rectangular arm pocket with a boss notch; hub grub moved to Z 100 at 22.5° onto the shaft flat, reached through a Ø5 hole in the web and the spacer. Mount 661 cm³, one body. Sweep re-run: no hits.
- Docs: `atc-wheel.md` (faults marked fixed, table, sweep section, assembly order, new view `atc-wheel-under.png`, re-rendered `atc-wheel.png`), `decisions.md` D-291 note, D-292, D-293; BOM A06, A09; `cast_in_features.md` strip row. For D-294: `atc-wheel.md`, D-294, BOM A03, A06, A07, `cad/vendor/README.md`, both renders.

**Left:** owner saves `Type_0_v3` (the ATC can now be confirmed by the owner). Still open: retaining ring under the lower bearing (only the M4 grub holds the wheel down); motor runout (measure when it arrives); cable route along the arm to the tub not drawn; arm stiffness hand calc; price A06 and A07 (curl); spindle-against-wheel check not re-run (wheel did not move); front slot against the ATC keep-out (task 24 item 6); the strip on the mould drawing.

**Exact next step:** the owner saves `Type_0_v3`; then a session settles the front slot against the ATC keep-out (task 24 item 6), or solves the lower-bearing retention (a shoulder on the spigot under the lower bearing, or a circlip groove with a larger pilot).

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 23 Nov 2026 (13th session): ATC one-piece mount, 40 lower (D-289, D-290), modelled
- Owner: "the mount should be 1 continuous part; the ATC assembly can be made much more compact and shorter". Q&A: machined 6082, wheel about 40 lower, rigid motor joint kept, 2 bearings in the mount, mill first with JLC as fallback. Design approved: `docs/superpowers/specs/2026-11-23-atc-one-piece-mount-design.md`; plan in `docs/superpowers/plans/`.
- **D-290:** bearings 2 x 6804 (the 6004 bore cut the motor screw holes).
- Modelled in `Type_0_v3`, **not saved**: old bracket, posts, top plate, KFL004, collar, shaft and their screws removed (Remove features); wheel parts and sensor down 40, motor up 13 (Move features); one-piece mount (base feature, 766 cm³); hub spigot joined to the hub; 2 x 6804 and spacer; 4 x M6 x 20, 4 x M3 x 12, M4 grub. Tub: strip 80 x 10 x 50 with 4 x M6, new cores, old cores filled, old strip removed.
- Overlap check in one pose clean, **but 4 faults found after** (listed at the top of `docs/atc-wheel.md`, with fixes): motor cannot be fitted (pocket closed), lower flange screws buried (owner, D-291: "2 is plenty", keep the Z 30 pair), flag hits the web as the hub turns, sensor nut does not fit by the cup. No retaining ring room under the lower bearing. `atc-wheel.md` rewritten, new render. BOM A03, A06, A07 text updated (A06, A07 need re-pricing); `cast_in_features.md` strip row updated.

**Left:** do NOT confirm or save the ATC as final yet (saving the rest is fine). Fix the 4 faults in the model and re-check (hub, flag and forks swept against static bodies; assembly order). Then: measure the real motor (length, runout); arm stiffness hand calc; price A06 and A07 (curl); front slot against the ATC keep-out (task 24 item 6); the strip on the mould drawing.

**Exact next step:** a session fixes the 4 ATC mount faults in `Type_0_v3` as listed at the top of `docs/atc-wheel.md` (pocket through the arm, drop the Z 0 screws per D-291, web recess and hub relief for the flag, sensor fixing), re-runs the checks including the turning hub, then the owner saves.

## 0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 23 Nov 2026 (12th session): task 26, rear ATC not feasible; front kept (D-288)
- Measured in `Type_0_v3` (bounding boxes, Y at the rear limit, not saved, nothing changed): spindle axis Y -88 to 297; tub floor top Z 45 to Y 653, no rear wall; carriage underside Z 169 (Z plate, Z rails, X roller angle, within X ±75 of the spindle), beam underside Z 205 over the full width, sweeping Y 60 to 565.
- Result in `docs/rear-atc-reach.md`: a rear wheel inside the tub must have its holder tops at Z 165 or lower, which leaves about 25 of tool. With the wheel behind the pickup it also clashes at the pickup itself. With the wheel beside the pickup it sits under the beam's sweep and over the plate's back-right corner. A wheel past the tub end needs +367 of Y travel (rails, screws and tub about 370 longer). The Y motors and BK12 risers are not the limit.
- **D-288 (owner):** rear dropped, front ATC kept, "very very elegant, integrate and not a kludge". Design-issues 11, 12 and 20 updated; task 26 done.

**Left:** front slot against the ATC keep-out (the slot may be X ±107.5, the keep-out starts at X 88, so they overlap by 19.5); review the unconfirmed front ATC parts (D-250, D-253, D-255) against the owner's "elegant, integrated" requirement; the front strip goes on the mould drawing. Still open from the review: task 18 plate pull-down and pour, ATC 6804 bearing idea, the unpriced lines.

**Exact next step:** the owner saves `Type_0_v3`; then a session settles the front slot (task 24 item 6) together with the ATC keep-out, aiming for an integrated front ATC.

## 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 23 Nov 2026 (11th session): Gemini review checked; docs fixed (D-284 to D-287)
- The owner pasted a review of the repo by Gemini (8 points, at commit `db206e3`). Checked each against the repo. Point 2 (roller steel) was already done in D-281 to D-283; point 4 (ATC shaft on one bearing) is the risk the owner accepted in D-254; the rest hold.
- **D-284:** Y2 on the 7I76EU with no pin moved: step/dir 3 = Y2, ATC to channel 4 on TB3 (pins to check), Y2 home IN15, Y2 alarm IN16 (TB5). `electrical.md` updated (4 CL57T drives); `io-list.md` marked out of date.
- **D-285:** LinuxCNC config left at 3 joints (no LinuxCNC on this PC to run the 23 simulator checks). Task 19 step 2 lists the exact changes (trivkins `XYZY`, `HOME_SEQUENCE = -1` on both Y joints, nets, fault input, `Type_0_v3` travel, simulator checks). `linuxcnc.md` says the config is out of date.
- **D-286:** S04 stays 4 x 5 m; its note says 5 runs now, decide when the motor cables are measured. Total unchanged, **£4,041.97, £158.03 left**.
- **D-287:** PETG commissioning parts (risers, motor plates, nut and fill plates): 6 walls, 50% gyroid, in `printed-parts.md`.
- Stale lines fixed: `README.md` (moving gantry, `Type_0_v3`), `tasks/README.md` state lines, key-files row for `cad/v2/assembly.py` (superseded).

**Left from the review:** (1) task 26: the spindle reaches only Y 292 to 297 and the tub runs to Y 653, so a rear wheel needs longer Y travel or sits behind the plate under the gantry; check this first. (3) Task 18: say how each wall-top plate is pulled down onto its jack screws and checked with the straightedge, and how the 8 mm gap is dammed, vented and poured without air. (4) Phase 2: a 6804 bearing in the ATC motor plate (then the motor joint needs some give). (6) Budget: G01, G06, X18 to X22 unpriced against £158.03; one steel order, one screw order. Also from the 10th session: owner saves `Type_0_v3`; drill guides 8A, 8B, 9A, 9B; design-issues item 27.

**Exact next step:** the owner saves `Type_0_v3`; then a session does the Y reach check for task 26 (can the spindle reach a rear wheel at all), before any other rear ATC work.

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 23 Nov 2026 (10th session): section F with the owner; D-281 to D-283 roller steel, modelled; not saved
- `Type_0_v3` was found **saved** with D-275.
- Section E had nothing the owner could confirm yet (item 20 waits on the rear ATC study D-274, item 21 on the seller), so the owner chose section F.
- **Item 26 done:** the 80 x 187 x 93 ATC bracket fits the P1S bed (256 cube). **Item 22:** the spindle drawing came in D-213; the ISO20 holder stays a stand-in until Phase 2 (owner).
- **D-281:** X roller tube 120 x 60 x 3 (stock); the extra 10 goes up (tube Z 355 to 415, X screw axis still Z 380). Moved up 10: top angle, its 8 M6 x 8, D-262 screws #6 to #9, 4 Z plate holes (now Z 384.5 and 408.5). Nut plate and fill plate are now 120 x 60.
- **D-282:** X roller angles 100 x 50 x 6 (stock); flat legs end at Y 537. 4 rear holes in the top angle and tube top wall moved to Y 521 with their screws; 4 unused rear holes in the bottom angle filled.
- **D-283:** the Y braces are 75 x 50 x 6 (earlier notes said 75 x 75, wrongly), already stock, unchanged.
- Clash check: only screws in tapped holes, rails in blocks and vendor internals. Health 35 before and after. Features `D-281 ...`, `D-282 ...` in `XRollers`, `X 1610 Nut Plate`, `X 1610 Fill Plate`, `XRoller Top Angle`, `XRoller Bottom`, `Top angle flange screws M6x8`, `Joint screws added (D-262)`, `Z Fixed Plate`.
- **BOM:** G05 priced (owner): K I Metals, curl 23 Nov, £65.52 ex VAT, **£78.62** inc VAT, delivery not shown. Total **£4,041.97, £158.03 left**.
- **Model not saved.** The owner saves `Type_0_v3`.

**Left:** hidden drill guides 8A, 8B, 9A, 9B no longer fit the X roller (redo before printing them). Design-issues item 23 (ATC motor length) and 24 (stand-ins) wait on Phase 2 parts; section G (item 27 ATC clash with moving Z, item 28 Chamfer2).

**Exact next step:** the owner saves `Type_0_v3`; then a session does design-issues item 27 (ATC clash check with the moving Z), or the drill guides if they are needed soon.

## 0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 23 Nov 2026 (9th session): docs for D-271, D-275 ATC hub modelled; not saved
- `Type_0_v3` was found **saved** with D-280.
- **Docs (D-271), committed:** `bom.csv` G06 (8 mm levelling pour, jack screws, no ground stock), X19 now M6 x 25, new **X22** jack screws 12 x M6 x 20 DIN 913 (unpriced), F02 pour quantity (2 x 437.5 cm³, about 1 kg neat resin). `cad/v2/out/assembly/cast_in_features.md` has a new section for the EG tub, with numbers from the model (tub 38.63 L, about 88.8 kg); the old base and portal tables are kept below it as history. `spec-gaps.md` updated. Phase 1 total unchanged, £3,963.35. `bom.csv` is LF in git now (the CRLF note in section 9 is out of date).
- **D-275 modelled** (owner, Q&A: "Down, hub tapped M4", "202.5°, r 44"): hub with 8 flats 101.6 across (corners Ø110), holes Ø3.3 x 10 tapped M4 (cosmetic threads), fork holes opened to Ø4.5 with a Ø8.5 countersink, 8 x M4 x 12 countersunk screws (replacing the M3s), index flag and LJ12A3 sensor rotated to 202.5°, and the top plate sensor hole moved with them. Features `D-275 ...` in `ATC Shaft and Hub`, `ATC Forks`, `ATC Fasteners` (base feature edited), `ATC Drive`, `ATC Bracket`. Clash check of the wheel: only screw threads and a 0.01 contact band at each fork step (the step measures 50.79 from the centre). Health 35 before and after. Docs: `decisions.md` D-275, `atc-wheel.md`, BOM A01 and A06, design-issues item 23.
- **Model not saved.** The owner saves `Type_0_v3`.

**Left (model):** none from the list. **Docs:** design-issues sections E and F (owner confirmations, stand-ins); X22 and G06 to price; the jack screw length and positions (D-271) for the owner to confirm.

**Exact next step:** the owner saves `Type_0_v3`; then a session works through design-issues section E (owner confirmations) with the owner in the Q&A tool.

## 000000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 23 Nov 2026 (8th session): X trigger mount 45 taller (D-280); not saved
- `Type_0_v3` was found **saved** with D-278 and D-279.
- Design-issues item 18 checked: the X gantry trigger mount (X 250 to 265, Y 565 to 577.5) and its M6 x 20 target ended at Z 288.5, 46 below the X home sensor tip (Z 334.5, pointing down from the X roller). X could not home. (The "2.5 short" note was not the real fault.)
- **D-280** (owner: "Taller trigger mount"): mount grown 45 to Z 333.5, screw up 45 (axis Z 328.5), 1 gap to the sensor as on Y. The band under the sensor is clear over the X travel; the X cable chain lies at Y 584 and beyond, clear of the mount. Features `D-280 ...` in `XGantry Trigger Mount` and `M6x20 (5)`. Clash check: only the 2 old screw overlaps. Health 35 before and after.
- **Model not saved.** The owner saves `Type_0_v3`.

**Left (model):** D-275 hub. **Docs:** BOM G06 text (8 mm pour, jack screws), X19 hold-down length M6 x 25, new jack screw line (unpriced), pour quantity; `cast_in_features`, `spec-gaps.md`. Design-issues sections E and F (owner confirmations, stand-ins).

**Exact next step:** the owner saves `Type_0_v3`; then a session models the D-275 ATC hub (fork screw M4, 8-flat hub), or does the docs list above.

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 23 Nov 2026 (7th session): X BKHM12 riser BK12 holes tapped (D-279); not saved
- `Type_0_v3` was open with the 6th session's D-278 change **still unsaved** (modified flag on).
- Design-issues item 19 checked: the X BKHM12 riser's 4 BK12 holes (X 319 and 332, Y 482 and 528) were PrintNC's untapped Ø6.1 holes with a 5 x 5 square void inside, as Y before D-263. The BK12's M6 x 50 screws end at Z 335, 20 into the riser.
- **D-279: redrawn as D-263** (owner): tapped M6, drill 5.0 x 22 from the top (Z 355 to 333), cosmetic thread. Features `D-279 fill X BK12 holes` and `D-279 X BK12 holes M6 x 22` in `X BKHM12 Riser`, 4 threads `D-279 M6 thread`. Volumes checked (+4 x 777, -4 x 432 mm³), outline unchanged. Clash check: only the 4 screw threads (144 mm³ each, 2 clear of the hole bottom) and the old M4 pan-head threads. Health 35 before and after. No BOM change.
- **Model not saved** (D-278 and D-279). The owner saves `Type_0_v3`.

**Left (model):** D-275 hub, X trigger mount M6 x 20 short (item 18). **Docs:** BOM G06 text (8 mm pour, jack screws), X19 hold-down length M6 x 25, new jack screw line (unpriced), pour quantity; `cast_in_features`, `spec-gaps.md`.

**Exact next step:** the owner saves `Type_0_v3`; then a session checks the X gantry trigger mount M6 x 20 (design-issues item 18) and asks the owner.

## 0000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 23 Nov 2026 (6th session): X 1610 plates checked, 2 X block screws ISO 7380; not saved
- Design-issues item 17 checked in `Type_0_v3`: the X DFU1605 flange sits on the X 1610 nut plate face (X -140), its 6 holes (PCD 38) line up, the Ø28.2 bore clears the Ø28 nut body, the fill plate's Ø18 hole clears the Ø16 screw. Same as Y and Y2. **D-277: both plates stay** (owner).
- The check found 2 X top block screws by the nut plate (Body7, Body8 of `M5x8 X top block screws`, X -162, Y 489 and 521) hit the 2 lower tie-rod nuts by 0.9, as on Y before D-264. **D-278: ISO 7380 M5 x 8** (owner); modelled, head Z 358 to 360.75, 1.35 under the nut (Z 362.1). Clash check of the X nut area: none left (only threads in holes and vendor-internal overlaps). Health 35 before and after.
- BOM X18: 18 x M5 x 8 plus 6 x ISO 7380 M5 x 8.
- **Model not saved.** The owner saves `Type_0_v3`.

**Left (model):** D-275 hub, the X BKHM12 riser BK12 holes (item 19), X trigger mount M6 x 20 short (item 18). **Docs:** BOM G06 text (8 mm pour, jack screws), X19 hold-down length M6 x 25, new jack screw line (unpriced), pour quantity; `cast_in_features`, `spec-gaps.md`.

**Exact next step:** the owner saves `Type_0_v3`; then a session checks the X BKHM12 riser BK12 holes (design-issues item 19).

## 000000000000000000000000000000000000000000000000000000000000000000000000000000000000. 23 Nov 2026 (5th session): D-264 and D-266 modelled, saved
- The owner had saved `Type_0_v3` with the D-271 follow-up (document open, not modified, at the start).
- D-264: the 4 Y and Y2 block screws by the nut plate (Body1, Body3 of `M5x8 Y block screws` and `M5x8 Y2 block screws`; X ±334, ±366, Y 409.5) are now ISO 7380 M5 x 8 button heads (Ø9.5, head Z 158 to 160.75, domed). They clear the tie-rod nut (Z 162.1) by 1.35; clash check of all 16 Y block screws: none.
- D-266: the 2 leftover M5 holes in the X roller tube front wall (X -254.5, -190.5, Z 372, Y 445 to 448) are plugged: base feature and combine `Fill 2 leftover M5 holes (D-266)` in `XRollers` (119 mm3, faces 58 to 56). The top angle screws at Z 374.5 have their own tapped holes in the angle and end at Y 443.5, short of the tube.
- **The other two D-266 "holes" are not holes, so they were left:** the Ø16 in the gantry tube is the R8 inside corner of the 120 x 120 x 8 tube (all 4 corners, full length); the Ø10 in the Y220 chain support is the arched zip-tie channel under its base (now Z 33), linking its 4 zip-tie slots. Recorded in D-266.
- BOM X18: 20 x M5 x 8 plus 4 x ISO 7380 M5 x 8. Timeline health 35 before and after.

**Left (model):** X 1610 plates fit check, D-275 hub, the X BKHM12 riser BK12 holes. **Docs:** BOM G06 text (8 mm pour, jack screws), X19 hold-down length M6 x 25, new jack screw line (unpriced), pour quantity; `cast_in_features`, `spec-gaps.md`.

**Exact next step:** a session checks the X 1610 fill plate and nut plate fit with the DFU1605 nuts (design-issues item 17) and asks the owner.

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000000. 23 Nov 2026 (4th session): Y fixed-end chain support moved 6 lower; hole cores cut; clash check run; saved
- `Type_0_v3`: `YAxis Cable Chain Fixed End Support:1` (with its zip-tie plate and 4 M5x20 (9)) moved 6 lower (origin Z 55 to 49); its 2 holes now line up with the strip screws M6x12 (6) at Z 56.5 and 71.5. Joints `Rigid 91` (support to `YFrame(Mirror)`, which held it) and `Rigid 230` (strip screw to support, which dragged the screws) are **suppressed**; screws put back at their D-271 place.
- Casting: the D-271 pocket cuts had left the tapped holes of the parts as casting. Cut out: 3 slivers in the lower strip holes (+X Y520, +X Y220 at Z 54 to 55, -X Y520 at Z 84 to 85; features `Strip pocket hole slivers` / `Remove strip hole slivers (D-271)`) and 20 cores Ø5 x 6 in the 40 x 10 bar holes, Z 97 to 103, which the M6 x 25 hold-down tips hit (`Bar pocket hole cores` / `Remove bar hole cores (D-271)`, 2,356 mm3). Casting 38,630.9 cm3.
- Clash check, visible bodies below Z 140: no clash left with the casting, the levelling pours or the chain support. The 114 left are screw threads in tap-drill holes, 0.03 mm float of the rails and countersunk heads on the plate top, and older stand-ins (risers, ATC, posts). Health 35 before and after.

**Saved** (owner: "Yes, save it").

**Left (model):** D-264 (ISO 7380 Y screws), D-266 (fill 3 holes; first check the top angle screws at Z 374 have their own holes), X 1610 plates fit check, D-275 hub, the X BKHM12 riser BK12 holes. **Docs:** BOM G06 text (8 mm pour, jack screws), X19 hold-down length M6 x 25, new jack screw line (unpriced), pour quantity; `cast_in_features`, `spec-gaps.md`.

**Exact next step:** a new session does D-264 and D-266.

## 0000000000000000000000000000000000000000000000000000000000000000000000000000000000. 23 Nov 2026 (3rd session): owner Q&A on the design issues (D-264 to D-276); wall-top levelling pour modelled, saved
- Q&A answers recorded as D-264 to D-276 (`docs/design-issues.md` has a status per item). `requirements.md` updated (D-269). Task 26 added (rear ATC study, D-274). Z mount length question added to `supplier-messages.md` section 4 (D-276).
- `Type_0_v3` (D-271), **saved** (owner: "Yes, save it"): cast wall tops Z 113 to 107 (casting 39,293 to 38,633 cm3, about 88.9 kg); 40 x 10 bars Z 97 to 107; 2 mm grout replaced by 8 mm `Levelling pour 8 ±X (D-271)` bodies; 3 outer strips 6 lower, pockets re-cut, old +X Y220 pocket top filled; strip screws (M6x12 (5), (5)(Mirror), (6)), Y220 chain support, both trigger mounts and zip-tie screws #7 and #8 6 lower; trigger tops grown back to Z 133.5; 20 hold-downs extended to M6 x 25; 12 jack screws (bodies in `Joint screws added (D-262)`) and their M6 tap holes in the plates. Health 35 before and after.

**Left (model):** (1) the Y fixed-end chain support (`YAxis Cable Chain Fixed End Support:1`), its zip-tie plate and its 4 M5x20 (9) did NOT move: they are held by joints (`Rigid 1` in the support, `Rigid 271` in root, and the support occurrence itself). Its strip screws did move, so it is 6 out. Fix: edit those joints, or move the occurrence with the joints suppressed (one try moved the plate 12, undone). (2) Strip hole cores in the casting (if any) were not moved. (3) Clash check of the changed parts not run. (4) Then D-264 (ISO 7380 Y screws), D-266 (fill 3 holes; first check the top angle screws at Z 374 have their own holes), X 1610 plates fit check, D-275 hub, the X BKHM12 riser BK12 holes. **Docs:** BOM G06 text (8 mm pour, jack screws), X19 hold-down length M6 x 25, new jack screw line (unpriced), pour quantity; `cast_in_features`, `spec-gaps.md`.

**Exact next step:** a new session fixes the fixed-end chain support (item 1 above) and runs the clash check.

## 000000000000000000000000000000000000000000000000000000000000000000000000000000000. 23 Nov 2026 (2nd session): takeover, outstanding design and layout issues listed
- New `docs/design-issues.md`: 31 open design and layout items in 8 groups (structure, spec misses, layout not yet modelled, fastener questions, proposals waiting for confirmation, stand-ins, model checks, blocked work). No CAD or decision changes.

**Left:** everything in `docs/design-issues.md`. Biggest risks: stiffness margin (about 5 µm left, rollers, 3 mm wall screws and the printed PETG risers not checked); the front slot and the ATC keep-out not modelled; the wall-plate flatness spec; the unpriced lines against £236.65.

**Exact next step:** owner answers `docs/cad-cleanup-owner-items.md` sections 2 and 3 and `open-items-sketch.md` items 1 and 2 (items 14 to 17 in `design-issues.md`). Then the LiMo basket and Dyfed call (`docs/price-check-task-17.md`).

## 00000000000000000000000000000000000000000000000000000000000000000000000000000000. 23 Nov 2026: BK12 riser holes and NEMA 24 plate motor holes redrawn as tapped (D-263); model saved
- Owner (Q&A): all 4 BK12 holes per riser tapped, not only the X ±373 pair (the X ±327 pair hold PrintNC's M6 x 50, ending at Z 136); 22 deep; plate holes M5 through.
- `Type_0_v3`, Y and Y2 BKHM12 risers: 4 holes each tapped M6, drill 5.0 x 22 (Z 155 to 133), cosmetic thread. 3 NEMA 24 plates: 4 motor holes each tapped M5, drill 4.2 through, cosmetic thread. Each old hole had a square void inside (PrintNC STEP artefact); plugged by base feature + combine-join, re-cut by base feature + combine-cut (the hole and extrude commands found no target body in these parts). Outlines and volumes checked.
- Clash check (visible bodies, these 5 parts): only screw threads in the new holes; no screw reaches a hole bottom. Timeline 35 unhealthy before and after. **Saved.**

**Left:** the 3 holes Claude could not place and the X 1610 fill and nut plates (`docs/cad-cleanup-owner-items.md` sections 2 and 3). X21 and X18 pricing. The X BKHM12 riser was not in this task (its BK12 holes not checked). From before: ATC clash check with the moving Z, A06 re-pricing, motor length, fork screw M3 or M4, plate flatness spec, mould drawing, mass.

**Exact next step:** owner answers sections 2 and 3 of `docs/cad-cleanup-owner-items.md`. Then the LiMo basket and Dyfed call (`docs/price-check-task-17.md`).

## 0000000000000000000000000000000000000000000000000000000000000000000000000000000. 22 Nov 2026 (5th session): missing joint screws modelled (D-262); model saved
- Owner: "Yes, model them" (the joints listed in `docs/cad-cleanup-owner-items.md` section 1).
- `Type_0_v3`: new top-level component `Joint screws added (D-262)` (one base feature): 112 screws + 2 M10 nuts. Axes snapped to the exact hole centres; heads on the counterbore floors found by ray. Sizes and counts in D-262. Clash check: only threads in tapped holes and the known 0.03 rail seat. Timeline 35 unhealthy before and after. **Saved.**
- BOM: new line X21 (M6 x 40, M5 x 16, M5 x 6, M6 x 45, not priced); the rest fall under X03, X11, X14, X18, X19, A06.

**Left:** riser holes for the BK12 screws drawn Ø6.1 (tap M6) and the NEMA 24 plate motor holes drawn Ø5.0 (tap M5): change the hole drawings or the screws. The 3 holes Claude could not place and the X 1610 fill and nut plates (`docs/cad-cleanup-owner-items.md` sections 2 and 3). X21 and X18 pricing. From before: ATC clash check with the moving Z, A06 re-pricing, motor length, fork screw M3 or M4, plate flatness spec, mould drawing, mass.

**Exact next step (owner said "Yes, redraw them", 22 Nov):** new session redraws as tapped holes in `Type_0_v3`: the 2 BK12 screw holes in each of the Y and Y2 BKHM12 risers (X ±373, Y 579 and 592, now Ø6.1 through: tap M6, about 15 deep from the top, Z 155 down; the M6 x 40 ends at Z 146) and the 4 motor holes in each of the 3 NEMA 24 plates (now Ø5.0: tap M5, drill 4.2). Edit the hole features in the riser and plate components (or delete-face and re-cut), check health stays 35, re-run the clash check of `Joint screws added (D-262)`, record D-263, save. Then owner answers sections 2 and 3 of `docs/cad-cleanup-owner-items.md`. Then the LiMo basket and Dyfed call (`docs/price-check-task-17.md`).

## 000000000000000000000000000000000000000000000000000000000000000000000000000000. 22 Nov 2026 (4th session): one-piece printed ATC bracket modelled (D-260); CAD clean-up of loose screws and unused holes (D-261); model saved
- Owner (Q&A): save the model first (done, then saved again at the end); clean visible fasteners only (hidden PrintNC leftovers stay); fill unused holes in our parts, leave vendor parts; D-259 proposals confirmed (D-260).
- `Type_0_v3`, `ATC Wheel (Phase 2)`: base features edited in place. `ATC Bracket (PETG print, top plate 6082)` now holds one PETG body (block, arms 15, motor plate 15, Z 68 to 83, about 120 cm³) and the top plate (post holes at X 150/250). Posts Ø12 x 32 at X 150/250. Fasteners: 8 M6 x 25 arm and 4 M5 x 20 motor-plate screws gone; post screws M6 x 25 (bottom) and M6 x 16 (top) at the new X. Motor M3 x 10 kept (counterbores 9 deep). Interference: only the 2 M6 x 40 in the tapped strip.
- Clean-up (D-261): 26 visible screws that clamp nothing removed (old PrintNC HGW20CC block screws on X and Y2, 2 M4 pan heads); 15 unused holes filled with Delete Face features named `Fill unused hole (D-261)` (old riser holes from D-187, 4 on the gantry tube rear face, 2 in the X chain support, 1 in the X roller top angle). Timeline: 35 unhealthy before and after. **Saved.**
- Found, not changed: about 100 aligned holes with no screw (missing screws, e.g. Y roller brace and tube joints, motor screws, Z block screws, plate hold-downs) and 3 holes Claude could not place. All in `docs/cad-cleanup-owner-items.md`.
- BOM: A06 re-described (bracket printed, screws list updated). Docs: `docs/atc-wheel.md` layout rows.

**Left:** owner answers `docs/cad-cleanup-owner-items.md` (model the missing screws or not; the 3 unplaced holes; the X 1610 fill and nut plates). From before: ATC clash check with the moving Z (only the static check was run this time), A06 re-pricing, motor length, fork screw M3 or M4, plate flatness spec, mould drawing, mass in `docs/machine-assessment.md`.

**Exact next step:** owner reads `docs/cad-cleanup-owner-items.md` and says whether to model the missing screws. Then the LiMo basket and Dyfed call (`docs/price-check-task-17.md`).

## 00000000000000000000000000000000000000000000000000000000000000000000000000000. 22 Nov 2026 (3rd session): flat tub wall tops under a bolted steel plate (D-256 to D-258); one-piece printed ATC bracket decided (D-259), not modelled
- Owner (Q&A): the 5 lip at X ±310 to ±315 goes; the wall top is cast flat at Z 113 and covered by an 80 x 10 x 690 steel plate per wall (Z 115 to 125) on 2 of grout; rails stay at the same height and rely on the plate's flatness; the 40 x 10 bar is cast flush in the wall top (Z 103 to 113) and only takes 10 x M6 x 20 countersunk hold-downs per plate on the rail line. Rail and riser screws tap the plate: M5 x 16, M6 x 20, M6 x 30. Outer strips and everything on them 5 lower (D-258); trigger mounts grow 5 at the bottom so the sensor gap stays 1. Also asked: keep 2 Y blocks per rail (D-20 stands).
- `Type_0_v3`, `EG Tub`: base feature `Wall top plates and strips (D-256 to D-258)` (plates, grout beds, bars, 3 strips, all holes), old bars, levelling layers and strips removed, combine `Wall tops flat Z113, bar and strip pockets`; casting 40,100,817 -> 39,293,267 mm³ (checked by hand). Screws trimmed by combine cuts in their own components; trigger flanges refilled and re-holed; chain supports and screws moved by Move features (world vector); the zip-tie plate by its joint offset (-5). Interference over the tub region: only screws in tapped holes and the overlaps that were there before (roller screws, sensor in its mount, rail 0.03 into the seat). Timeline: 35 unhealthy before and after. **Not saved.**
- BOM: G06 plates, X19 hold-downs, X20 rail screws (all unpriced); X13, X14, F02, F07 notes.

**Left:** D-259 ATC bracket remodel (one PETG print: block + arms 15 + motor plate 15 up to Z 83; posts to X 150/250, 32 long; drop 8 M6 x 25 and 4 M5 x 20; bottom post screws M6 x 25; update A06, `atc-wheel.md`, rerun the ATC clash check). Plate flatness spec and keeping both plates co-planar while the grout cures; mould drawing (flat wall top, bar at Z 103); `docs/machine-assessment.md` mass (tub about 1.9 kg lighter, plus 2 plates about 8.7 kg).

**Exact next step:** owner saves `Type_0_v3`. New session: read this entry and D-259, then rebuild the base feature `ATC Bracket (6082) (geometry)` in `ATC Bracket (6082)` (edit it in place; note: MoveFeature takes a world vector).

## 0000000000000000000000000000000000000000000000000000000000000000000000000000. 22 Nov 2026 (2nd session): ATC direct drive, bracket along X 200, owner's fork (D-253 to D-255)
- Owner chose by Q&A: bracket in line with the spindle centre = arm along X 200; wheel stays at X 200, Y -174; direct drive under the plate, rigid with 1 bearing; twin arm plates; fork tabs tapered; the hidden extra forks in the owner's file are leftovers.
- `Type_0_v3`, `ATC Wheel (Phase 2)`: wall block on the floor's front face at X 200, 2 arm plates either side of the motor, Ø120 motor plate, posts at X 157/243, lower KFL004 and GT2 dropped, NEMA 17 face up Z 0 to 68, shaft Z 80 to 171 bored onto the motor shaft, hub Ø101.5 x 12, 8 owner forks (from the unsaved `ISO20_Toolholders` file, one fork) trimmed to 45° sectors, holder grooves shaped to the fork V, sensor and flag at r 44. `EG Tub`: the D-251 strip and its cores edited in place to X 187.5 to 212.5, Z -10 to 40. Timeline: 35 unhealthy before and after. **Not saved.**
- Clash check (same method as before): no clash except the spindle with holder 1 (the carried one) and screws in tapped holes. Forks 1 mm apart.
- BOM: A01, A03, A06, A07 re-described; A08 dropped (0). Phase 1 total unchanged, £3,963.35.
- Docs: `docs/atc-wheel.md` and `.png` rewritten, `docs/machine-assessment.md` sections 5 to 7.

**Left:** real motor length and encoder counts (StepperOnline page blocks curl: owner reads it or measures); fork screw M3 or M4; A06 re-pricing and ATC screws; strip on the tub mould drawing.

**Exact next step:** owner saves `Type_0_v3` (and `ISO20_Toolholders` if wanted). Then the LiMo basket and Dyfed call (`docs/price-check-task-17.md`), and apply the prices to `bom.csv`.

## 000000000000000000000000000000000000000000000000000000000000000000000000000. 22 Nov 2026: ATC wheel modelled (D-250 to D-252); whole-machine assessment
- Owner chose by Q&A: pickup X 200, Y -85, slide in along -Y (D-250); a cast-in tapped strip on the right wall's front face (D-251); stand-ins (D-252). **Proposed by Claude, owner to confirm:** the bracket parts, the lift to Z 232, the drive at X 342 (envelope to X 380), the strip's size, threads and the Ø6.6 void behind each hole.
- `Type_0_v3`: new top-level component `ATC Wheel (Phase 2)` (bracket, posts, 2 KFL004, shaft and Ø128 hub, 8 forks, 8 holders and tools, NEMA 17 and GT2 drive, index sensor, screws). In `EG Tub`: body `Steel strip +X front (ATC)`, combines `ATC front strip pocket` and `ATC strip hole clearance`. No clash at rest or at 4 tool-change positions (copies of the Z bodies moved; the joints do not move from scripts). Timeline: 35 unhealthy items before and after. **Not saved.**
- BOM: A01, A03, A05 to A08 re-described for the wheel; F07 covers the strip. A06 price is for the old stock list and must be re-priced; A08 belt now about 366. Phase 1 total unchanged, £3,963.35.
- Docs: `docs/atc-wheel.md` (layout, sequence, gaps), `docs/atc-wheel.png`, `docs/machine-assessment.md` (travel, clashes, stiffness, mass, cost, open items).

**Left:** the open items list in `docs/machine-assessment.md` section 7; the strip must go on the tub mould drawing.

**Owner's new request (22 Nov 2026, not started: session at its context limit):** "direct drive the tool changer and have the bracket inline with centre of the spindle". The owner has a toolholder model open in Fusion (use it in place of the stand-in holders, D-252).
- Direct drive: drop the A08 GT2 3:1 belt and pulleys. The NEMA 17 (A03) goes on the wheel shaft axis (coupling or hollow hub), probably under the bearing plate. Check: room under it (lowest ATC part is Z 0, tub bottom Z -15), 0.8 Nm without the 3:1 reduction, and the index accuracy at the fork (r 89).
- "Bracket inline with centre of the spindle": ask the owner what it means before modelling. Likely: the arm runs along X 200 (the pickup line, the wheel centre line), not along X 315. Then the strip on the right wall's front face (D-251) may need to move or change. Also ask: does the wheel stay at X 200, Y -174?
- Then rerun the clash check (script approach in `docs/atc-wheel.md`: move copies of the Z bodies by dX 421.8, dY -352/-382, dZ 11/62) and update D-250 to D-252, A03, A06 to A08 and `docs/atc-wheel.md`.

**Exact next step:** new session: read this entry and `docs/atc-wheel.md`, ask the owner the 2 questions above, then remodel `ATC Wheel (Phase 2)`. Owner: save `Type_0_v3` first.


## 00000000000000000000000000000000000000000000000000000000000000000000000000. 22 Nov 2026: PrintNC spindle clamp on our Z (D-247 to D-249)
- `Type_0_v3`, `Z Moving Parts`: the PrintNC 80 mm 3-hole clamp, 2 tram blocks, 4 M6 x 30 + washers, pivot M6 x 12, 4 M6 x 12, 2 M6 x 30 and 4 M8 grub screws added (same components as the PrintNC Z, so they move with our Z slider). Stand-in clamp body hidden.
- Spindle (Jianken) re-added 5 towards the plate: axis Y 297, nose height unchanged; clamp covers 43 to 122 from the front face.
- 9 tapped M6 holes cut in the moving plate (feature names `PNC clamp M6 holes 18/14/10`, threads cosmetic). Clash check: only screw-in-thread overlaps, plus washer and grub overlaps that the PrintNC model already has.
- X18 lists the new screws (unpriced). **Not saved.**

- **D-248:** 16 M5 counterbores (9.5 x 5.5) cut in the moving plate for the block screws (feature `Z block screw counterbores`); M5 x 20 for all, in X03. **Not saved.**

- **D-249:** tram-block screws M6 x 16 (new component `M6x16 Tram Blocks`), holes 12 deep. No clashes beyond thread overlap. **Not saved.**

**Left:** nothing open on the clamp. Then the D-246 list below.

**Exact next step:** owner saves `Type_0_v3`; then the LiMo basket and Dyfed call (`docs/price-check-task-17.md`) and apply the prices to `bom.csv`.

## 0000000000000000000000000000000000000000000000000000000000000000000000000. 22 Nov 2026: PrintNC dual-carriage Z tried, Type 0 Z kept (D-246)
- Owner asked for the PrintNC dual-carriage Z with the Jianken spindle, without Y braces and with shorter saddles. Then dropped the saddle and brace changes ("Both stay").
- Tried in `Type_0_v3`: Jianken in the PrintNC clamp fits (spindle 38 closer to the beam, no clashes at the top or bottom of travel). Owner wanted our drive (DFU1605, HM12-60-V, brake motor), but the DFU1605 flange does not fit the 28 gap between the tram plate and the Z plate (9 and 5 deep cuts, only 2 of 6 flange screws fully held).
- **Owner: go back to our Z plate (D-246).** Model put back: `Z Axis Assembly` and `Z Fixed Plate` shown, `Zaxis Dual Carriage HGH15CA` hidden and unchanged, the trial spindle copy deleted. The 33 unhealthy timeline items were there before (2 joint warnings, the rest suppressed or rolled back). **Not saved** (owner: go on unsaved).
- No BOM change.

**Left:** as in the 20 Nov entry: the LiMo basket and the Dyfed call (`docs/price-check-task-17.md`); task 24 slot; the owner saves the model.

**Exact next step:** owner saves `Type_0_v3`, does the LiMo basket and Dyfed call and reports the prices; then apply them to `bom.csv`.

## 000000000000000000000000000000000000000000000000000000000000000000000000. 20 Nov 2026: Phase 1 repriced after the recent changes (D-242 to D-245)
- Checked `bom.csv` against D-159 to D-241 and the visible parts in `Type_0_v3` (read-only script, nothing changed in the model). Owner answered 5 questions.
- **G03 dropped** (D-242): the Y rollers carry the beam. **G05 roller steel** added, unpriced (D-243): modelled X tube 120 x 50 x 3, angles 125 x 50 x 6 and braces 75 x 75 are not stock sizes. **Red PrintNC parts printed** (D-244): M12 loses the 10 mm plate, -£21.00. **X03** loses M12 x 120 and M10 x 30, -£39.34; **X18** lists 90-odd model screws and 4 dowels not in the BOM, unpriced (D-245).
- **Phase 1 priced total £3,963.35, £236.65 left** (was £4,023.69). Excludes G01, G05 and X18. No line got dearer.
- G01: Dyfed Steels lists 120 x 120 x 8 (owner's saved pages, no prices); K I Metals live £67.05 ex VAT per about 1 m. Owner waits for Dyfed. Noted in `docs/steel-rhs-suppliers.md`.
- Not re-checked, still flagged in their notes: M01 and M05 (priced at the 600 rail set and the 600 Y screws, LiMo 403 to curl), M12 (Aluminium Warehouse 429; both 20 mm pieces too small). The ~90 unchanged lines were not re-fetched: that is task 16 (late December). Bench and enclosure lines not re-derived for the new layout.

**Left:** `docs/price-check-task-17.md`: LiMo basket changes (550 set, 650 screws, 4 couplings), Dyfed call for G01, M12 cut-to-size prices, X18 screws. Then G05 stock sizes. Model still not saved (from 19 Nov).

**Exact next step:** owner does the LiMo basket and the Dyfed call in `docs/price-check-task-17.md` and reports the prices; then apply them to `bom.csv`.

## 00000000000000000000000000000000000000000000000000000000000000000000000. 19 Nov 2026: inner rear plate bolts removed (D-241); spec gaps listed
- Owner: remove the rear 2 bolts; Q&A chose the inner pair (X ±25, Y 228). Plate now 8 bolts: (X ±125, Y 28), (X ±175, Y 78), (X ±175, Y 178), (X ±125, Y 228).
- `Type_0_v3`: geometry and 4 combines removed, profiles re-picked, pocket cut kept to the casting, bodies renumbered #1 to #8; 26 bodies, no clashes, timeline healthy. **Not saved.**
- `bom.csv` X15 to X17: 8 needed, 2 spares again. `docs/spec-gaps.md`: 8 misses (10-bolt spec now missed, slot open, nose clearance 175 vs 180 to 200, X travel 430 vs 570, `requirements.md` out of date on layout, ATC and frame material, mass not summed).

**Left:** the owner saves the model; the owner decides what to do about the gaps in `docs/spec-gaps.md`; then the slot (task 24, item 6); then the bench.

**Exact next step:** ask the owner to save `Type_0_v3` and which spec gap to settle first (the 10-bolt spec against D-241 included); then propose the slot width and depth.

## 0000000000000000000000000000000000000000000000000000000000000000000000. 19 Nov 2026: fixture plate now 10 bolts (D-240)
- Owner: the plate should have 10 bolts; the model and docs had 8. Placed in the Q&A: side pair moved from (X ±175, Y 128) to (X ±175, Y 78), new pair at (X ±175, Y 178). Rows Y 28, 78, 178, 228; slot limit unchanged.
- `Type_0_v3`: 10 counterbored holes, 10 screws, 10 hex pockets, inserts and back plugs; no clashes among 32 bodies; timeline healthy. **Not saved.**
- `bom.csv` X15 to X17: 10 needed, the packs of 10 are used up (no spares); no cost change.

**Left:** the owner saves the model (or says to); then the slot (item 6: at most X ±107.5, ending by Y 210; plate cut-out; floor strength); then the bench.

**Exact next step:** ask the owner to save `Type_0_v3`; then propose the slot width and depth (task 24, item 6) and ask the owner.

## 000000000000000000000000000000000000000000000000000000000000000000000. 19 Nov 2026: fixture plate, inserts and screws modelled in `Type_0_v3`
- New component `Fixture Plate`: plate 460 x 330 x 25 (X ±230, Y -37 to 293, Z 45 to 70), 54 M6 tap holes, 4 dowel holes, 8 counterbored M8 holes, 8 M8 x 30 screws.
- `EG Tub`: 8 hex pockets cut, 8 inserts (Z 21 to 45) and 8 back plugs (Z 15.7 to 29) as bodies. `Wasteboard M6x20` hidden.
- Volumes match a hand check; no clashes among the 26 bodies near the plate. Details in `docs/tasks/24-fixture-plate.md`.

**Left:** the owner saves the model (or says to); then the slot (item 6: at most X ±107.5, ending by Y 210; plate cut-out; floor strength); then the bench.

**Exact next step:** if not saved, ask the owner to save `Type_0_v3`; then propose the slot width and depth (task 24, item 6) and ask the owner.

## 00000000000000000000000000000000000000000000000000000000000000000000. 19 Nov 2026: fixture plate screws chosen (D-238, D-239)
- D-238: 8 x M8 x 30 socket caps, 12.9 zinc (Unifix, box of 200, £20.24, B&Q marketplace, Trade Hut Direct). Counterbores Ø14 x 9; 14 into the insert (Z 45 to 31). Smaller steel packs were out of stock.
- D-239: back plugs M8 x 8 hex A2 (10 pack, £10.45, SIMFIX), epoxied in (Z 21 to 29), head as the anchor; 2 clear of the screw tip.
- `bom.csv` X16, X17 added; Phase 1 £4,023.69, £176.31 left. Nothing changed in Fusion.

**Left:** model the plate (grid, dowels, counterbores), the 8 inserts and plugs in the tub, and hide the PrintNC wasteboard screws, in `Type_0_v3`; then the slot (item 6, at most X ±107.5, ending by Y 210); then the bench.

**Exact next step:** model the fixture plate and inserts in `Type_0_v3` through the Fusion MCP (task 24, done-when list), save, and report.

## 0000000000000000000000000000000000000000000000000000000000000000000. 19 Nov 2026: fixture plate inserts placed and chosen (D-236, D-237)
- D-236: 8 cast-in M8 inserts at (X ±125, Y 28), (X ±175, Y 128), (X ±125, Y 228), (X ±25, Y 228). With 10 of EG cover these limit the front slot to X ±107.5 (215 wide), ending at Y 210 or nearer the front.
- D-237: M8 x 24 DIN 6334 A2 hex connector nuts, 10 pack, £7.52 (B&Q marketplace, SIMFIX; delivery charge only at checkout). Cast flush (Z 45 to 21), bolted to the channel core, D-200 prep with a short M8 back screw. Hold-down screws steel, not A2. Screwfix and RS blocked curl.
- `bom.csv` X15 added; Phase 1 £3,993.00, £207.00 left. Nothing changed in Fusion.

**Left:** hold-down screw length and part (about M8 x 30, steel) and the back plug screw (item 5); model the plate, inserts and holes in `Type_0_v3`; then the slot (item 6); then the bench.

**Exact next step:** propose the hold-down screw (steel M8 socket cap, length from plate 25, counterbore about 9, 13 to 16 into the insert) and the back plug screw, priced by curl, and ask the owner (task 24, item 5).

## 000000000000000000000000000000000000000000000000000000000000000000. 19 Nov 2026: fixture plate placed and specified (D-233 to D-235)
Measured in `Type_0_v3` (read only, nothing changed): spindle axis reaches X -222.5 to 207.5, Y -93 to 292; front = -Y; tub floor front Y -37.
- D-233: plate X ±230, Y -37 to 293 (front flush with the floor front), top Z 70.
- D-234: 9 x 6 M6 grid on 50, X -200 to 200, Y 3 to 253; 4 x Ø8 H7 dowels.
- D-235: dowels at (X ±175, Y 28 and 228); 8 x M8 counterbored socket caps into 8 cast-in M8 steel inserts.
Details: `docs/tasks/24-fixture-plate.md`.

**Left:** insert part, length and places; model the plate and inserts in Fusion; then the slot (width, depth, floor strength); then the bench.

**Exact next step:** propose the 8 insert places (half-grid points near the plate edges, clear of the grid, dowels and slot) and an M8 insert part priced by curl, and ask the owner (task 24, item 4).

## 00000000000000000000000000000000000000000000000000000000000000000. 19 Nov 2026: plate Y roller dropped; task 24 fixture plate opened (D-229 to D-232)
- **D-229:** the plate Y roller (task 23, `mod-y-roller` and `y-roller-10`) was a failed experiment. `Type_0_v3` keeps the PrintNC tube Y rollers; D-218 to D-228 are void, the LiMo nut housings (M07) stay.
- **Task 24** (`docs/tasks/24-fixture-plate.md`): front slot through the cast tub floor for parts clamped upright (D-230); plate stays 6082 460 x 330 x 25 with M6 on a 50 grid plus dowel holes (D-231); plate held by cast-in fixings (D-232). Plate first, then the slot; the bench hole waits.
- Nothing changed in Fusion or `bom.csv`.

**Left:** plate position, grid margins, dowels, cast-in fixing type and places, hold-down screws; then the slot size; then the bench.

**Exact next step:** measure in `Type_0_v3` where the spindle reaches at the ends of X and Y travel, propose the plate position, and ask the owner (task 24, open item 1).

## 0000000000000000000000000000000000000000000000000000000000000000. 19 Nov 2026: `mod-y-roller` front plate into the side plates (D-228)
**Done in Fusion `mod-y-roller`, not saved: the owner saves.** The open document was its saved state, without D-221 … D-225; the owner chose to work from it. Details: `docs/tasks/23-plate-y-roller.md`, section "Front plate into the side plates".
- Front and back plates sit on the bottom plate (Z 45); held by M5 through the side plates into tapped edge holes at Z 70, 87, 128, 150. Nothing bolts them to the bottom plate.
- Bottom plate end slots filled; outer block-screw counterbores 6.5 deep; the cross bolts no longer touch the plates.

**Left:** `FX cross bolt holes X5.5` fails; the bottom plate volume rose 6.5 cm³ after the full recompute (a cut is missing); no interference check with screws yet.

**Exact next step:** fix items 1 and 2 in that section, then the screw interference check, then the owner saves.

## 000000000000000000000000000000000000000000000000000000000000000. 19 Nov 2026: Y roller remade, 10 mm box (D-226, D-227)
**Built in a new Fusion document (`Untitled`, not saved: the owner saves it as `y-roller-10`).** Details: `docs/tasks/23-plate-y-roller.md`, section "Remake".
- All plates 10 mm: base 75 x 140, 2 low side plates 120 x 40 that the beam sits on, 2 full-width end plates 75 x 137. Front = back and left = right (identical parts); the same set builds Y2.
- All edge screws M5; block pitch 85, as `Type_0_v3`; heights as D-218.
- Every screw modelled: no interference in 49 bodies; every screw reaches its thread; key access and fitting order recorded.

STEP: `cad/v2/out/y_roller_10.step`.

**Left:** the owner confirms 6 build calls (listed in task 23), key access to the 4 end-plate screws from below is not verified, then a check against the tub and Y BF12 in `Type_0_v3`, the sensor bracket, prices.

**Exact next step:** the owner saves the document as `y-roller-10` and confirms the 6 calls in task 23.

## 00000000000000000000000000000000000000000000000000000000000000. 19 Nov 2026: plate Y roller holes and cut-outs fixed (D-222 … D-225)
**Done in Fusion `mod-y-roller`, not saved. The owner saves.** Details: `docs/tasks/23-plate-y-roller.md`.
- Bottom plate: end slots gone (D-221), counterbores 7.5 deep, cut back to the front plate face (D-223), Ø32 trough only under the nut (D-224), cross holes M6 tapped 12 deep (D-225).
- Front and back plates sit on Z 45; nut flange on its 4 upper bolts (D-222); side-screw rows moved to Z 82, 118, 140, 167, clear of the flange and beam bolts, tapped M5.
- Nut body corrected to Ø28 (supplier table). Unused front side-plate hole filled.
- No interference between bodies; no face under 3 mm² on any plate.

**Left:** the side plate's Ø9 counterbores leave 0.5 mm to the beam opening (was the same before): owner to choose. Screws and plates not priced.

**Exact next step:** the owner checks and saves `mod-y-roller`, and answers task 23 item 1.

## 0000000000000000000000000000000000000000000000000000000000000. 19 Nov 2026: plate Y roller fitted to Type 0 (D-218 … D-221), slots left
**Done in Fusion `mod-y-roller`, not saved. The owner saves.** Details: `docs/tasks/23-plate-y-roller.md`.
- The open plate Y roller now takes the HGR20 rail (17.5), HGH20CA blocks (M5 on 32 x 36), the 120 x 120 x 8 beam (R16), our heights (beam bottom 50 and screw 25 above the block top), a 75 wide body, the 100-long DFU1605 double nut on 6 x M5 tapped holes (D-219), and an M12 sensor mount.
- Beam centred on the roller (D-220, amends D-177 for this roller).
- No clash between any bodies.

**Found, not fixed:** HGH20CA blocks take screws from above only, and the front and back plates sit in 10-deep slots over the outer block screws. The owner chose to drop the slots (D-221): plates on top, block screws first, M5 x 12 in 7.5-deep counterbores.

**Left:** drop the slots, fix the `sideholes` projection warning, check the sensor's 70 overhang, price the plates and M5 x 12, then fit the roller into `Type_0_v3`. The other 19 Nov entries (below) are about `Type_0_v3`, not this roller.

**Exact next step:** the owner checks and saves `mod-y-roller`. Then a new session does task 23 step 1 (drop the slots).

## 000000000000000000000000000000000000000000000000000000000000. 19 Nov 2026: the 2 open items sketched

**Done:** `cad/v2/open_items_sketch.py` draws both items from numbers measured in `Type_0_v3` (model not changed). Picture `cad/v2/out/open_items_sketch.png`, note `docs/open-items-sketch.md`.
1. **Y block screw / M5 nut clash (D-212):** options DIN 912 (clash 0.9), DIN 7984 low head (clears by 0.6, Claude's pick), ISO 7380 button head (clears by 1.35). Not priced.
2. **X top block screw access (D-215):** **new finding:** the tie rods inside the tube (1.1 above the heads) and, over screws 7 and 8, the ball nut block a key from above, so holes alone do not fix it. Options: screw-first assembly order with an L-key through the open tube ends (Claude's pick), holes through the angle and top wall (help only with the rods out), or back to HGW20CC (undoes D-215).

**Left:** the owner chooses both. Still open: old HGW20CC holes not filled on X; rail fixing bolts not modelled; LiMo nut flats not confirmed.

**Exact next step:** the owner answers items 1 and 2 from the sketch. Record them as D-218 and D-219 and change the model. Then couplings, sensors, clean-up and STEP files.

## 00000000000000000000000000000000000000000000000000000000000. 19 Nov 2026: top angle split off (D-216); X and Y nut flats (D-217)

**Done in `Type_0_v3` and saved. Timeline 1439.**
- **`XRoller Top Angle`**: new root component, a copy of `XRoller Bottom:2` with the 8 unused Ø5.5 HGH holes (D-215) filled, joined rigidly (as built) to `XRollers`. `XRoller Bottom:2` is hidden, not deleted. `XRoller Bottom` is now used only by the bottom angle.
- **Flange flats on the X, Y and Y2 DFU1605 nuts** (one shared component, `DFU1605 Nut`): flange cut to **40 across flats** (`Flange flats 40 AF (DIN 69051 form B)`), as on the supplier's table and the Z nut (D-205). The flats are horizontal on all three nuts: flanges now Z 160 to 200 (Y, Y2) and Z 360 to 400 (X). This is the only orientation that misses the 6 flange holes (holes at 0° and 45°).

**Checked:** no clash between the 16 changed bodies and the 99 bodies around them. All new timeline items are healthy.

**Left (still open from D-215):**
1. Old HGW20CC holes not filled in the X tube bottom wall and bottom angle flange.
2. No key access for the M5 x 8 X top block screws: the top angle covers the tube's top wall. Owner to choose.
3. The D-212 Y block screw / M5 nut clash: owner to choose the screw.
4. Rail fixing bolts (M5 x 20, X03) not modelled. LiMo has still not confirmed that its nuts have the flats.

**Exact next step:** owner answers items 2 and 3. Then couplings, sensors, clean-up and STEP files.

## 0000000000000000000000000000000000000000000000000000000000. 19 Nov 2026: spindle lowered 5 (D-214); real HGR20 rails and X HGH20CA blocks (D-215)

**Done in `Type_0_v3` and saved. Timeline 1434.**
- **Spindle 5 lower** (`Position96`): the clamp now covers 43 to 103 from the front face (allowed 42 to 162). Nose Z 170 at the shown position, so nose travel is Z 95 to 245.
- **Real HGR20 section on Y, Y2 and both X rails** (`HGR20 real section` base features in `Y HGR20`, `Y2 HGR20` and `X HGR20`). Copied from the Z rail section: 17.5 high, Ø6 through with Ø9.5 counterbore, 60 pitch. Same lengths and hole positions as before (Y 550, holes 34.5 / 35.5 from the ends; X 600, E 30). The 18-high stand-in bodies are hidden, not deleted.
- **X blocks: 4 x `hgh20ca_1` (:6 to :9)** at X -265 and -180, Y 505, faces Z 355 (top, on `XRollers`) and Z 175 (bottom, on `XRoller Bottom:1`), each held by an as-built rigid joint. `X HGW20CC` and `X HGW20CC(Mirror)` are hidden.
- **Screws:** `M5x8 X top block screws` (heads inside the tube on the 3 mm bottom wall) and `M5x10 X bottom block screws` (heads under the 6 mm angle flange), 8 each on 32 x 36, jointed to their parts.
- **Holes:** 8 x Ø5.5 cut through the tube bottom wall and through the angle flange (`HGH20CA block holes 5.5 (X top / X bottom)`).
- Ball screws unchanged: they already match M05 (X 700, Y 650 x 2, Z 350, DFU1605 vendor nuts, vendor BK12/BF12).

**Checked:** no clash between the 28 new or changed bodies and the 96 bodies around them. This closes the 700 mm3 block-to-rail overlap and the X nut clash expected in D-212. All new timeline items are healthy.

**Found / left:**
1. **`XRoller Bottom` is one component used twice**, so the 8 new Ø5.5 holes are also in the top angle's flange (`XRoller Bottom:2`), where nothing uses them. Make the top angle its own component if the owner wants them gone.
2. **Old HGW20CC holes are not filled** in the tube bottom wall or the angle flange (on Y they were, D-212). The HGW and HGH holes do not overlap.
3. **No key-access holes for the X top screws.** The top angle (D-209) covers the tube's top wall, so the M5 x 8 heads inside the tube may need a different way in. Owner to choose.
4. The Y block screw / M5 nut clash from D-212 is still open (owner to choose the screw).
5. Rail fixing bolts (M5 x 20, X03) are not modelled.

**Exact next step:** owner answers items 1 to 3 and the D-212 screw choice. Then couplings, sensors, clean-up and STEP files.

## 000000000000000000000000000000000000000000000000000000000. 19 Nov 2026: Jianken JGL-80 vendor STEP replaces the spindle stand-in (D-213)

**Done in `Type_0_v3` and saved. Timeline 1412.**
- Jianken's STEP (`cad/vendor/jianken_jgl80_2.2r24.step`) imported into `Z Moving Parts` as `Jianken JGL-80-2.2R24 spindle (vendor STEP)`, held by a position snapshot, so it rides the Z slider.
- Same axis as the stand-in (X -222.5, Y 292) and the same nose tip (Z 175 at the shown Z position). Body front face Z 207, rear face Z 526, fittings to Z 545.
- The stand-in body is removed with `RemoveBody-Jianken JGL-80 stand-in, length not confirmed` (end of timeline). Sub-component names decoded from GBK to Chinese.
- Outline drawing saved as `cad/vendor/drawings/jianken_jgl80_2.2r24_drawing.pdf`; both READMEs updated.

**Checked:** no clash between the 19 spindle bodies and the 63 other Z assembly, Z fixed plate and EG tub bodies. Timeline health unchanged (the old Chamfer2 error only).

**Found:**
1. **Clamp sits 4 below the clamping range.** The drawing allows clamping 42 to 162 from the front face. The clamp stand-in covers 38 to 98. Move the clamp up at least 4 (or the spindle down) when the real clamp is modelled.
2. **Nose length.** The STEP nose is 32 past the front face, the drawing says 45. The extra 13 is likely the ER16 nut. The nose tip in the model is the STEP's, not the drawing's.
3. **Rear clearance is fine.** The body reaches about 88 higher than the stand-in, but the whole spindle is at Y 336 or less and every Z fixed part (rails, screw, mount, motor) is at Y 384 or more, so no Z position can clash.

## 00000000000000000000000000000000000000000000000000000000. 18 Nov 2026: Y and Y2 blocks swapped to HGH20CA (D-212), X not done

**Done in `Type_0_v3` and saved. Timeline 1409.**
- `YRoller` and `YRoller(Mirror)`: old HGW20CC holes filled, 8 x Ø5.5 block holes and 4 x Ø6.5 key access holes added, as `D-212` features at the end of the timeline.
- 4 x `hgh20ca_1` blocks at Y 427.5 and 512.5, top face Z 155, and `M5x8 Y block screws` and `M5x8 Y2 block screws` (16 simple screws), each held to its roller by an as-built rigid joint.
- The Y and Y2 HGW20CC blocks, their grease fittings and their 16 M6 x 12 block screws are hidden, not deleted (owner's choice: hidden parts stay). The other M6 x 12 screws in those groups stay visible.

**Checked:** no baseline body moved. Timeline health is the same as before (5 warnings, 1 error, all old). Only the 24 bodies listed above were hidden. The tube volumes each rose by the 226 mm3 the hole changes predict.

**Found:**
1. **Clash, not fixed: 4 M5 x 8 screw heads hit the `M5 Nut (2)` nuts by 0.9 in Z**, at Y 405.9, X ±335.7 and ±364.3. A standard head tops out at Z 163 and the nut starts at Z 162.1. A low head screw (DIN 7984, 3.5 high) would top out at Z 161.5 and clear it. Owner to choose.
2. **Each new block overlaps its Y rail by about 700 mm3, not fixed.** The X and Y rails are still simplified PrintNC stand-ins, 18 high against 17.5 for the real section used on Z. Fit the real HGR20 section on Y, Y2 and X, then re-run the clash check. Until then the block-to-rail fit is unproven.
2a. **Fit the block screws before the M5 rods.** The rods pass 1.15 above every screw head and block the key access holes once they are in.
3. **Do not edit `YRoller to Carriages` or `Xroller Carriage Holes`.** Changing them breaks 189 joints. Add end-of-timeline features instead.
4. **Roller frames differ from world.** Place new parts at root in world coordinates and join them as built.

**Left, in order:**
0. Record a new baseline at timeline 1409, with visibility included, before touching X. The old one was in the session scratchpad.
1. X axis swap: expect the same nut clash at one end of X. `XRollers` (top blocks, Z 355) and `XRoller Bottom` (bottom blocks, Z 175), block centres X -265 and -180, Y 505. `XRoller Bottom` is used twice, so check the top angle before changing it. Screws M5 x 8 in the tube, M5 x 10 in the bottom angle.
2. Tube access holes, then real D25L35 couplings and M12 sensors.
3. Clean names and materials, and group the 4 new `hgh20ca_1` blocks now at the root. Then STEP files, hole tables and the parts list (owner chose STEP plus hole tables).
4. `docs/bom.csv`: M5 x 8 and M5 x 10 screws are not listed or priced.

**Blocked on suppliers:** spindle, spindle clamp, nut housings, nut flats, HM12-60 size and the Z screw end.

**Exact next step:** the owner chooses the screw for the nut clash. Then, in a new session, do the X axis swap with end-of-timeline features.

## 0000000000000000000000000000000000000000000000000000000. 18 Nov 2026: HM12-60 mount modelled, Z plate 442 long (D-211)

**Done in `Type_0_v3`, not saved. The owner saves it.**
- The owner's HM12-60 CAD is fitted as `HM12-60-V Z Mount`: bearing end on the screw shoulder at Z 534, motor face at Z 624.
- `Z Fixed Plate` is 442 long, Z 169 to 611, 1 under the mount flange. It has 6 x M6 tapped holes at X -245.5 and -199.5, Z 541, 554 and 584.
- The Z BK12, the D-206 bracket, its 2 tapped holes and the motor mount stand-in are removed.
- The motor moved up 12, so its top is at Z 770. The coupling is at Z 580.75 to 615.75.
- The screw's 10 mm end is 21.5 long, up from 15, ending at Z 592.5. The D25L35 grips 11.75 of each shaft, and the shaft ends stop at the spider.
- `docs/bom.csv`: M05 and M12 updated. No price changes.

**Checked:** no moving-to-fixed clash at Z travel -75, -37.5, 0, +37.5 and +75. The 6 mount holes line up with the plate holes. The only static overlaps are the lock nut's thread on the screw and 0.04 mm3 between the motor shaft and the coupling stand-in. No feature newly fails.

**Left for the owner:**
1. **Measure the real mount before machining the plate.** The CAD differs from the seller's drawing: length 90 against 95, bolt spacing 46 against 45, lower rows 13 apart against 12, bearing 7901 against 7001.
2. **Do not order a custom Z screw end yet.** The screw and the mount come in the same LiMo order, so ask LiMo for its HM12-60 length and hole pattern first. The 21.5 end suits a 90 long mount. A 95 long mount needs 26.
3. **Choose the Z coupling (D-211 is Claude's default).** With the 90 long mount and the standard 15 end, the shaft ends are 18 apart. A D25L35 then grips 8.5 per shaft. The 30-42 coupling the drawing lists would grip about 12 with no custom screw end, but its hub depth and price are not known.
4. **LiMo.** Ask whether the standard BK12 end of the Z screw fits the mount's bearing, and whether the Z set can come without its BK12.
5. **6 x M6 mount screws.** Not sized, not in `docs/bom.csv`, not priced.
6. **M12 price.** The 20 mm 400 x 180 piece is too short for the 442 plate. The longer piece is not priced.

The other open items are in the D-207 entry at the top of the older entries in `docs/handover-archive.md`.

**CAD source:** `hm12-60-servo-motor-mount-1.snapshot.2.zip`, supplied by the owner on 18 Nov 2026. It is a third-party model from 2022, not the seller's.

**Exact next step:** the owner saves `Type_0_v3`, asks LiMo for the mount's length and hole pattern, and chooses the Z coupling. Then, in a new session, model the couplings and sensors, and do the HGH20CA block swap.

## 000000000000000000000000000000000000000000000000000000. 18 Nov 2026: XRollerShim replaced by a second XRoller Angle over the top tube (D-209)

**Done in `Type_0_v3`, not saved. The owner saves it.**
- `XRoller Bottom:2` is the same part as the bottom roller, turned over, on top of the tube: flange Z 405 to 411, leg Z 361 to 411. It is joined to `XRollers` by the as-built joint `Top X roller angle to XRollers`.
- `XRollerShim` is hidden, not deleted, because Rigid Groups 252 and 268 and Rigid 164 refer to it.
- The 4 top holes of `Z Fixed Plate` moved from Z 372 and 396 to Z 374.5 and 398.5, in both plate sketches.
- The tube's 8 top holes are tapped M6, and 8 x M6 x 8 flange screws are modelled in `Top angle flange screws M6x8` (D-210).
- `docs/bom.csv`: the 4 top plate screws move from M6 x 30 (X12) to M6 x 20 (X03). No price changes.

**Checked:** no clashes for the new angle at X slide 0, -215 and -430. The 4 plate holes line up with the leg. The timeline has the same 6 failing features as before, and no new ones.

**Left for the owner:**
1. **M6 x 8 screws, 8 off (D-210).** Not in `docs/bom.csv` and not priced. They thread only into the 3 thick tube wall, about 3 threads each.
2. **Rail block screw access.** The tube's top holes are now tapped, so they no longer give tool access to the block screws. The HGH20CA block swap needs its own access holes in the top wall at X -283, -247, -198, -162 and Y 489, 521, under the flange. The M5 rods and X nut sit in line with those holes, so the block screws go in first.
3. **Rail class.** The owner reads LiMo's reply as a 10 % surcharge for Class H. Class H is not chosen yet, and `docs/bom.csv` is unchanged.

**Unused holes:** the leg's centre hole at X -222.5, Z 398.5 and the 4 old tapped holes in the tube's front wall.

**Exact next step:** the owner saves `Type_0_v3`. Then carry out items 1 to 4 of the D-208 entry below.

## 00000000000000000000000000000000000000000000000000000. 18 Nov 2026: Z fixed plate to be extended for the HM12-60-V (D-208), not modelled yet

**Done:** the owner chose to extend the Z fixed plate by about 95, to about 445 long (D-208). `docs/bom.csv` M12 is updated. **No CAD changed. `Type_0_v3` has unsaved changes. The owner saves it.**

**To model next, in `Type_0_v3`:**
1. Extend `Z Fixed Plate` upward from Z 519 to about Z 614, and set the exact top from the mount.
2. Model the HM12-60-V from `cad/vendor/drawings/hm12_60_v_motor_mount.png`, base on the plate face at Y 417, screw axis at X -222.5, Y 392, and add its bolt holes to the plate.
3. Hide the Z BK12 and the D-206 bracket. Fill or remove the 2 tapped holes that D-206 put in the plate's old top edge.
4. Check the coupling, the motor flange height and the clash at the full Z travel.

**Left for the owner:**
- **M12 price.** The 20 mm 400 x 180 piece is too short for a 445 plate. The longer piece is not priced, so the M12 price is unchanged.
- **LiMo.** Ask whether the standard BK12 end of the Z screw fits the 7001 bearing, and whether the Z set can come without its BK12.

The other open items are in the D-207 entry at the top of `docs/handover-archive.md`.

**Exact next step:** the owner saves `Type_0_v3`. Then, in a new session, carry out items 1 to 4.

## 0000000000000000000000000000000000000000000000000000. 18 Nov 2026: HM12-60-V replaces the Z BK12 (D-207), not modelled yet

**Done:** the owner chose the HM12-60-V as Z motor mount and fixed bearing (D-207). `docs/bom.csv` M13 is updated. **No CAD changed: `Type_0_v3` still shows the BK12, the D-206 bracket and the motor mount stand-in, and it has unsaved changes. The owner saves it.**

**Decide first, owner:** the HM12-60-V base is 25 from the screw axis, which is the plane of the fixed plate face (Y 417), but the plate stops at Z 519. With the motor flange kept at Z 612, the 95 long mount spans about Z 517 to 612, so it has nothing to bolt to. Options: make the fixed plate about 95 taller (350 to about 445, recommended, changes M12), or add a separate bracket.

**Check with the mount:**
1. **Screw end.** Confirm with LiMo that the Z screw's standard BK12 end fits the 7001 bearing, and whether the Z set can be supplied without its BK12.
2. **Motor height.** Keep the flange at Z 612 or move it once J 89, L 95 and the coupling are placed.
3. **Coupling.** The drawing lists a 30-42 coupling; the BOM buys D25L35. Check the fit inside the mount. The hub is 11.75 long against the 12.9 grip in D-186.
4. **Motor screws.** PCD 70 gives a 49.5 square against the motor's 50. M4 screws should pass the Ø5.1 motor holes.
5. **D-206 items fall away:** the bracket, its 2 tapped plate holes, the 15 mm piece and the bracket screws.

**Other work left:**
- **Couplings and M12 sensors:** ready to model from `cad/vendor/drawings/README.md`. The sensor drawing says NPN and the BOM buys PNP.
- **X, Y and Y2 HGH20CA blocks:** approved, not done. Changing `YCarriageB/C` and `XCarriageB/C` broke `Rigid 3`, `Rigid 4`, `Rigid 361` and the D-199 riser bolt features, so it was undone. Re-anchor the sketches `YRoller Lower`, `XTopRollerLower` and `Xroller Carriage Holes` on the block centres. Block screws become M5 x 8 (M5 x 10 in the bottom X roller), because the block thread is 6 deep.
- **Still missing:** JGL-80 dimension drawing; clamp length, base holes and bore centre height; LiMo nut housing drawing; LiMo confirmation of the nut flats.

**Exact next step:** the owner saves `Type_0_v3` and chooses how the HM12-60-V is carried. Then, in a new session, model the mount and remove the Z BK12 and bracket.

## 000000000000000000000000000000000000000000000000000. 18 Nov 2026: supplier drawings saved, modelling not started

**Done:** the owner's 7 drawings are saved in `cad/vendor/drawings/`, with their values and flags in `cad/vendor/drawings/README.md`. No CAD was changed in this step.

**Left, by part:**
1. **Couplings (4).** The D25L35 sizes are now known (hub 11.75, M3). Ready to model. The hub is shorter than the 12.9 grip set in D-186, so check the shaft ends against the spider.
2. **Homing sensors.** M12 sizes are known. Ready to model, with the printed mounts changed to M12. The drawing says NPN and the BOM buys PNP.
3. **Z motor mount.** The HM12-60-V drawing is saved. **Owner to decide:** it includes a 7001 bearing, so it may replace the Z BK12 and the D-206 bracket.
4. **Spindle clamp.** The profile is known. Still missing: clamp length along the spindle, base bolt holes and bore centre height.
5. **Spindle JGL-80.** The new page has specifications only. The Jianken dimension drawing is still missing.
6. **Nut housings.** The LiMo drawing (M07) is still missing.
7. **X, Y and Y2 nut flanges.** The catalogue gives 40 across flats. LiMo has not confirmed the flats.
8. **X, Y and Y2 HGH20CA blocks.** Approved, not done: see the entry below.

**`Type_0_v3` still has unsaved changes. The owner saves it.**

**Exact next step:** the owner saves `Type_0_v3` and decides item 3. Then, in a new session, read `cad/vendor/drawings/README.md`, model the couplings and sensors, and do the block swap.

## 00000000000000000000000000000000000000000000000000. 18 Nov 2026: Z axis stand-ins replaced, the rest listed (D-206)

**Done in `Type_0_v3`:**
- **Z motor.** The StepperOnline 24HS34-5004D-E1000-B280 vendor model is fitted, flange at Z 612, top at Z 758, cables to the back.
- **Z rails.** Two HGR20 x 350 rails with the HIWIN section, 6 counterbored holes at 60 pitch, first hole 25 from the end (`tools/build_fusion_parts.py`). The block and rail overlap has gone.
- **Z BK12 bracket (D-206).** Finished at 90 x 60 x 15: 4 x M5 tapped holes for the BK12, and 2 x M6 counterbored holes into 2 tapped holes in the top edge of the fixed plate.
- **Z coupling.** Corrected from Ø26 to the D25L35 in the BOM. It is still a stand-in.
- **Checks.** No moving-to-fixed clash at Z travel -75, -37.5, 0, +37.5 and +75. The motor clears the mount. The timeline is 1367. The old bodies are hidden, not deleted. **The document is modified and not saved. The owner saves it.**

**Not done: X, Y and Y2 blocks.** The owner approved the swap to HGH20CA, but the 8 HGW20CC blocks are still fitted. Setting `YCarriageB/C` and `XCarriageB/C` to 32 and 36 was tried and undone: it broke `Rigid 3`, `Rigid 4`, `Rigid 361` and the D-199 riser bolt features, the Y roller holes did not move, and the X holes ended up 2 off the block centre. The sketches `YRoller Lower`, `XTopRollerLower` and `Xroller Carriage Holes` need re-anchoring on the block centres. The thread in the HGH20CA is M5 and only 6 deep, so the M6 x 12 block screws must become M5 x 8 (M5 x 10 in the bottom X roller).

**Still stand-ins, and what each needs:**
1. **Spindle JGL-80/2.2R24-20.** Jianken dimension drawing. The page the owner sent covers the JGM series only, and the manual linked in D-39 could not be reached (connection refused).
2. **Spindle clamp 80.** Drawing or measurements of the clamp in the G-Penny kit (S03).
3. **Z nut housing, and the X, Y and Y2 housings.** LiMo drawing of the steel housing (M07).
4. **Z motor mount.** LiMo HM12-60 drawing and the reply to message 6a (task 14).
5. **4 x D25L35 couplings.** LiMo drawing: bore depth and hub shape.
6. **X, Y and Y2 nut flanges.** Still round. LiMo to confirm the flats.
7. **Homing sensors.** M8 in the model, M12 LJ12A3 in the BOM. Owner chose to leave them until the LJ12A3 drawing is available.

**Check when the parts arrive:**
- **BK12 holes.** The vendor CAD has 4 x Ø5.5 on 46 x 16, but `cad/vendor/README.md` said Ø6.6 at 46. The bracket follows the CAD.
- **Motor pilot.** The Z motor STEP shows Ø38.1, its PDF says Ø36. The mount needs the real size.
- **M12 cut list.** The bracket needs a 15 mm piece at least 90 x 60. The 350 x 100 piece leaves under 50 wide after the risers, so it does not cover it. Not priced.
- **Bracket screws.** 4 x M5 x 35 and 2 x M6 x 25 are not in the BOM yet.

**Exact next step:** the owner saves `Type_0_v3`. Then, in a new session, re-anchor the roller hole sketches and fit the HGH20CA blocks on X, Y and Y2.

## 0000000000000000000000000000000000000000000000000. 18 Nov 2026: Z nut flange settled, Z assembly checked over full travel (D-205)

**Done:**
- **Nut flange (D-205).** The owner's catalogue page gives the DFU1605 flange as 40 across flats. The flats are cut on the Z nut, facing the two plates. The moving plate has a relief pocket 34 wide x 14 tall x 2 deep with R3 corners, running 2 under the housing seat. The PrintNC Z in the model has the same kind of recess (62 x 44 x 3 deep). Measured gaps at Z travel -75, -37.5, 0, +37.5 and +75: 2 to the moving plate and 5 to the fixed plate. The flange is 4.5 from the Z blocks.
- **Moving plate width.** 150 confirmed by the owner. `docs/bom.csv` M12 now says 150 x 200 x 20.
- **Model fault fixed.** The Z nut was not fixed to `Z Moving Parts` and stayed still when the Z slider moved. The nut and the BK12 are now grounded to their parent components.
- **Clash check.** Over the travel the only moving-to-fixed overlap is the Z block and simplified rail (known, the rail has no grooves). The timeline is 1353, with the same 1 error and 5 warnings. **The document is modified and not saved. The owner saves it.**

**Left:**
1. **M12 price.** The 200 x 140 piece in the price is too narrow. A 200 x 150 piece is not priced: the Aluminium Warehouse page blocked curl. The M12 price is unchanged until the owner confirms it.
2. **Real nut housing.** Size and bolt pattern of the LiMo steel housing are unknown (M07). The housing stays a stand-in, and its 4 bolt holes in the moving plate and 6 flange bolt holes are not modelled until the drawing or the part arrives. Confirm the centre height is at least 18.
3. **Nut oil hole.** The catalogue shows an M6 oil hole on the flange rim, and the rim is 4.5 from the Z blocks. Its position on our nut is not known, so check grease access when the nut arrives. The PrintNC Z in the model uses an M6 90 degree grease fitting on its nut.
4. **Stand-ins.** The BK12 bracket, motor mount (task 14), spindle clamp and spindle are still stand-ins. The X, Y and Y2 nuts are still modelled with round flanges.
5. **Mould assembly (D-204).** Not started. Task files 10 and 11 describe the old portal and base, not the tub.
6. **Jianken reply.** Owner sends it: import VAT and the pull stud and dimension drawings. S06 holders depend on the pull stud.
7. **Machine height.** The Z motor top is at Z 758. Check it against the enclosure.
8. **Top roller screw strength.** They thread into only 3 of tube wall: check this. Roller flex adds to the stiffness figures.
9. **Strip casting details.** Anchor screws, thread plugs and the mould fixing are not modelled. The 10 of EG between a strip and the bar pocket needs the fine mix (D-118), and it has not been proved by a cut test piece.
10. **Machine width.** The brackets reach X -417 to 502.5; the chain side was 487.5. Check this against the enclosure and bench.
11. **Spacer print files.** The 3 spacers are modelled but have no print file yet.
12. **Not modelled:** the tapped riser bolt holes in the steel bars and levelling layer, table fixing holes, machine feet and pads.
13. **Amazon delivery.** X11, X12 and X14 are free to deliver only on orders over £35. The three packs come to £20.47, and the charge below £35 is not known. X14 showed only 7 left.

**Exact next step:** the owner saves `Type_0_v3`. Then, in a new session, model the EG tub mould upside down in Fusion (D-204).

## 000000000000000000000000000000000000000000000000. 18 Nov 2026: Z plate stiffness checked, Z assembly modelled (D-202 to D-204)

**Done:**
- **Z plate stiffness (D-202).** 6082 x 20 stays. At 200 N, plate bending moves the tool 0.4 to 2.2 µm with the nose at Z 100 and up to 3.5 to 10.9 µm at Z 250. Roller flex is not included. See `docs/z-plate-stiffness.md` and `tools/z_plate_stiffness.py`.
- **Z assembly in `Type_0_v3`.** New component `Z Axis Assembly`, with `Z Fixed Parts` joined rigidly to `Z Fixed Plate` and `Z Moving Parts` on the slider `Z Travel Slider` (±75, nose Z 100 to 250, shown at Z 175). Vendor blocks, nut and BK12. Rails, screw and motor are simple solids. The BK12 bracket, motor mount, nut housing, clamp and spindle are stand-ins. The spindle body is the Jianken stand-in (D-203), and its length is not confirmed. The fixed plate body is now aluminium, 2.81 kg. The timeline is 1348, with the same 1 error and 5 warnings. **The document is modified and not saved. The owner saves it.**
- **Jianken quote recorded.** $1,200 + $260 DDP = $1,460, 0.87 Nm, PNP 24 V, about 8 kg. `price_gbp` for S01 is unchanged until VAT is confirmed. Reply draft: `docs/supplier-messages.md` section 7, not sent.
- **Casting way up decided (D-204).** Upside down, rail face on the mould floor.

**Left:**
1. **Nut flange clash, owner to decide.** The Ø48 flange overlaps the moving plate by 4 (centre 20 from the plate, radius 24), over the whole travel. Options: a relief pocket in the moving plate, or flats on the flange if the seller confirms them (40 across flats is unverified). On the other side the flange clears the fixed plate by only 1.
2. **Moving plate width, owner to confirm.** Modelled 150 wide. The 140 in `docs/bom.csv` (M12) would break the outer M5 block holes through the plate edge (hole centre at 68, edge at 70). M12 is not changed yet.
3. **Mould assembly (D-204).** Not started. Task files 10 and 11 describe the old portal and base, not the tub.
4. **Jianken reply.** Owner sends it: import VAT and the pull stud and dimension drawings. S06 holders depend on the pull stud.
5. **Machine height.** The Z motor top is at Z 758. Check it against the enclosure.
6. **Clash check notes.** Over the full travel the only real clash is item 1. The block and rail overlap comes from the simplified rail, which has no grooves. The small screw and BK12 overlap is at the lock nut thread.
7. **Z motor mount (task 14).** Still a stand-in, waiting for the seller's drawing.
8. **Top roller screw strength.** They thread into only 3 of tube wall: check this. Roller flex adds to the stiffness figures.
9. **Strip casting details.** Anchor screws, thread plugs and the mould fixing are not modelled. The 10 of EG between a strip and the bar pocket needs the fine mix (D-118), and it has not been proved by a cut test piece.
10. **Machine width.** The brackets reach X -417 to 502.5; the chain side was 487.5. Check this against the enclosure and bench.
11. **Spacer print files.** The 3 spacers are modelled but have no print file yet.
12. **Not modelled:** the tapped riser bolt holes in the steel bars and levelling layer, table fixing holes, machine feet and pads.
13. **Amazon delivery.** X11, X12 and X14 are free to deliver only on orders over £35. The three packs come to £20.47, and the charge below £35 is not known. X14 showed only 7 left.

**Exact next step:** the owner saves `Type_0_v3` and answers items 1 and 2. Then, in a new session, model the EG tub mould upside down in Fusion (D-204).

## 00000000000000000000000000000000000000000000000. 18 Nov 2026: riser bolts set in the model (D-199, D-201)

**Done:** in `Type_0_v3` the 14 riser bolts now have their chosen lengths. 8 are M6 x 25 (Y -6 and Y 561), with tips at Z 112. 6 are M6 x 35 (Y -23 and Y 629), with tips at Z 114. The heads did not move and the tips keep their 0.4 chamfer. The bolt components are renamed `M6x25 and M6x35 Riser Bolts` and its mirror, and each body is named by length and position. `M6x12 (7)` is now `M6x30 Y2 Roller` and `M6x12 (8)` is now `M6x30 Y Roller`. The 3 spacers are in `docs/printed-parts.md`. Measured: the bolts overlap only the steel bar and the levelling layer, with 8 and 6 of thread in the bar, and no longer reach the EG. The timeline is 1324, up from 1304, with the same 1 error and 5 warnings. **The document is modified and not saved. The owner saves it.**

**Left:**
1. **Strip casting details.** Anchor screws, thread plugs and the mould fixing are not modelled. The 10 of EG between a strip and the bar pocket needs the fine mix (D-118), and it has not been proved by a cut test piece.
2. **Machine width.** The brackets reach X -417 to 502.5; the chain side was 487.5. Check this against the enclosure and bench.
3. **Spacer print files.** The 3 spacers are modelled but have no print file yet.
4. **Not modelled:** the tapped riser bolt holes in the steel bars and levelling layer, table fixing holes, machine feet and pads, mould details.
5. **Z plate stiffness** (D-184).
6. **Top roller screw strength.** They thread into only 3 of tube wall: check this.
7. **Amazon delivery.** X11, X12 and X14 are free to deliver only on orders over £35. The three packs come to £20.47, and the charge below £35 is not known. X14 showed only 7 left.
8. **Z risers and rails.** 15 risers and HGR20 rails on the plate, then the blocks, moving plate, screw and motor.

**Exact next step:** the owner saves `Type_0_v3`. Then, in a new session, check the Z plate stiffness (D-184).

## 0000000000000000000000000000000000000000000000. 18 Nov 2026: steel strips replace the cast-in inserts (D-200, D-201)

**Done:** in `Type_0_v3` the 8 cast-in M6 inserts are gone and 3 tapped steel strips, 25 x 10, are cast flush in the outer walls: +X Y 520 (Z 60 to 120, 4 threads), -X Y 520 (Z 90 to 120, 2 threads), +X Y 220 (Z 60 to 90, 2 threads). The bracket hole positions did not change. The casting is 40.15 L, 92.3 kg. Measured: the strips overlap only the 8 bracket screws in their threaded holes, those screws get 7 to 8.5 of thread and stop inside the strip, and the timeline is 1304 with the same 1 error and 5 warnings. The 6 riser bolts at Y -23 and Y 629 are M6 x 35 (X14, £7.49, D-201). Phase 1 is now £3,985.48, £214.52 left. **The document is modified and not saved. The owner saves it.**

**Left:**
1. **Riser bolts in the model.** All 14 still show M6 x 30. Set 8 to M6 x 25 and 6 to M6 x 35.
2. **Strip casting details.** Anchor screws, thread plugs and the mould fixing are not modelled. The 10 of EG between a strip and the bar pocket needs the fine mix (D-118), and it has not been proved by a cut test piece.
3. **Machine width.** The brackets reach X -417 to 502.5; the chain side was 487.5. Check this against the enclosure and bench.
4. **Tidy up.** Add the 3 spacers to `docs/printed-parts.md`. Rename the components `M6x12 (7)` and `M6x12 (8)`, which now hold M6 x 30 screws.
5. **Not modelled:** table fixing holes, machine feet and pads, mould details.
6. **Z plate stiffness** (D-184).
7. **Top roller screw strength.** They thread into only 3 of tube wall: check this.
8. **Amazon delivery.** X11, X12 and X14 are free to deliver only on orders over £35. The three packs come to £20.47, and the charge below £35 is not known. X14 showed only 7 left.
9. **Z risers and rails.** 15 risers and HGR20 rails on the plate, then the blocks, moving plate, screw and motor.

**Exact next step:** the owner saves `Type_0_v3`. Then, in a new session, set the 14 riser bolts in the model to their chosen lengths and do the tidy-up in item 4.

## 000000000000000000000000000000000000000000000. 18 Nov 2026: Y bracket clashes fixed (D-198, D-199)

**Done:** in `Type_0_v3` the Y trigger mounts, Y cable chain supports, Y sensors and chain travel end all moved 15 outward, so the sensors still line up with their trigger screws and the chain stays in line. 3 printed spacers fill the gap at the rollers, 6 roller screws became M6 x 30, and 8 cast-in M6 inserts are modelled in the tub walls. The casting is now 40.17 L. The 8 riser bolts at Y -6 and Y 561 are M6 x 25 (X13, £7.59, D-199). Measured: no bracket, sensor or spacer overlaps the tub or another part, apart from screws in their threaded holes. Parts carried on the rollers stay clear over the 386.2 Y travel. The timeline is 1304 with the same 1 error and 5 warnings. **The document is modified and not saved. The owner saves it.**

**Left:**
1. **Riser bolts at Y -23 and Y 629 (6 bolts).** M6 x 35 is proposed and needs a live price. The model still shows M6 x 30 on all 14 riser bolts, including the 8 now set to M6 x 25.
2. **Cast-in inserts.** Choose the M6 insert type and price 8 of them. The 10 diameter x 14 deep size is a modelling assumption. The mould must hold them in place. **Check they can be cast:** the top insert (Z 112.5) has 2.5 of EG below the seat recess and 6 to the bar pocket, and the 4 inserts at +X, Y 520 sit at 15 pitch, leaving 5 of EG between them. Hand-tamped EG may not fill these gaps. Options: a smaller insert, lower trigger mount holes, or one steel strip carrying all 4 threads.
3. **Machine width.** The brackets now reach X -417 to 502.5; the chain side was 487.5. Check this against the enclosure and bench.
4. **Tidy up.** Add the 3 spacers to `docs/printed-parts.md`. Rename the components `M6x12 (7)` and `M6x12 (8)`, which now hold M6 x 30 screws.
5. **Not modelled:** table fixing holes, machine feet and pads, mould details.
6. **Z plate stiffness** (D-184).
7. **Top roller screw strength.** They thread into only 3 of tube wall: check this.
8. **Amazon delivery.** X11 and X12 are free to deliver only on orders over £35. The two packs come to £12.98, and the charge below £35 is not known.
9. **Z risers and rails.** 15 risers and HGR20 rails on the plate, then the blocks, moving plate, screw and motor.

**Exact next step:** the owner saves `Type_0_v3`. Then, in a new session, settle the cast-in insert with the owner, including whether it can be cast at these positions, and price the M6 x 35 riser bolts.

## 00000000000000000000000000000000000000000000. 18 Nov 2026: EG tub walls thinned and floor edges filleted (D-197)

**Done:** in `Type_0_v3` the tub walls go from 140 to 80 wide, so the tub is now 780 x 690 x 140 high (outer faces X ±390). Both floor-to-wall edges have an R20 fillet. No draft is needed, because the mould is destroyed at demoulding. The 4 front riser screws moved from X ±305 to X ±365, into the riser holes. The casting is 40.18 L, 92.4 kg at 2,300 kg/m³, down from 51.24 L and 117.8 kg. Measured: casting and levelling layer volumes match the hand figures, only the 3 tub bodies changed and the 4 screws moved out of 939 bodies, and the timeline is 1269 with the same 1 error and 5 warnings. **The document is modified and not saved. The owner saves it.**

**Left:**
1. **Riser bolt lengths.** The M6 x 30 bolts do not suit the seat. At Y -23 and Y 629 (6 bolts) they end at Z 119, 1 of thread. At Y -6 and Y 561 (8 bolts) they end at Z 107, 3 past the bar into solid EG. M6 x 35 and M6 x 25 would give 6 and 8 of thread. Needs the owner's decision and a live price.
2. **Parts that clash with the walls need new positions:** both Y frame trigger mounts, the Y cable chain support, the Y cable chain fixed end support, and their M6 x 12 screws. The zip tie plate and its M5 screws no longer clash.
3. **Not modelled:** table fixing holes, machine feet and pads, mould details.
4. **Z plate stiffness** (D-184).
5. **Top roller screw strength.** They thread into only 3 of tube wall: check this.
6. **Amazon delivery.** X11 and X12 are free to deliver only on orders over £35. The two packs come to £12.98, and the charge below £35 is not known.
7. **Z risers and rails.** 15 risers and HGR20 rails on the plate, then the blocks, moving plate, screw and motor.

**Exact next step:** the owner saves `Type_0_v3`. Then, in a new session, settle the riser bolt lengths with the owner and get a live price.

## 0000000000000000000000000000000000000000000. 18 Nov 2026: EG tub modelled (D-196)

**Done:** the new component `EG Tub` is in `Type_0_v3`: casting, 2 steel bars 40 x 10 x 684 and 2 levelling layers, with 9 M5 and 7 M6 tap holes per wall through the bar and layer. The tub is 900 x 690 x 140 high, with the floor top at Z 45 and the walls at Z 125. The cast EG is 51.24 L, about 117.8 kg at 2,300 kg/m³. The recess inner edge moved from X 325 to X 315, because the risers span X 320 to 380 (D-196). Table top Z 70 is confirmed: floor Z 45 plus the 25 table plate (M11). Measured: all body volumes match the hand figures, all 939 existing bodies are unchanged, and the timeline is 1266 with the same 1 error and 5 warnings. **The document is modified and not saved. The owner saves it.**

**Left:**
1. **Riser bolt lengths.** The M6 x 30 bolts do not suit the seat. At Y -23 and Y 629 (6 bolts) they end at Z 119, 1 of thread. At Y -6 and Y 561 (8 bolts) they end at Z 107, 3 past the bar into solid EG. M6 x 35 and M6 x 25 would give 6 and 8 of thread. Needs the owner's decision and a live price.
2. **Front riser screws in the model.** The 4 screws at X -305 and 305 (Y -6, Y 561) still need moving to X -365 and 365.
3. **Parts that clash with the walls need new positions:** both Y frame trigger mounts, the Y cable chain support, the Y cable chain fixed end support, its zip tie plate, and their screws.
4. **Not modelled:** table fixing holes, machine feet and pads, draft and corner fillets, mould details.
5. **Z plate stiffness** (D-184).
6. **Top roller screw strength.** They thread into only 3 of tube wall: check this.
7. **Amazon delivery.** X11 and X12 are free to deliver only on orders over £35. The two packs come to £12.98, and the charge below £35 is not known.
8. **Z risers and rails.** 15 risers and HGR20 rails on the plate, then the blocks, moving plate, screw and motor.

**Exact next step:** the owner saves `Type_0_v3`. Then, in a new session, settle the riser bolt lengths with the owner and get a live price.

## 000000000000000000000000000000000000000000. 18 Nov 2026: roller screws settled, casting next (D-193 to D-195)

**Done:** the 4 top roller screws change to M6 x 30, and the cast element is the next session (D-193). Measured in `Type_0_v3`, which had no unsaved changes: the screw seat is at Y 423.5, so an M6 x 30 ends at Y 453.5. At the top holes that is 5.5 past the 3 tube wall, with nothing in the way. The screws are in `docs/bom.csv` as X12: Drenky A2 M6 x 30, pack of 20, £6.99 from Amazon (D-194). Phase 1 is now £3,970.40, £229.60 left. The 5 bottom screws stay M6 x 20 (D-195). The Fusion model was not changed.

**Left:**
1. **Model the cast element.** Next session. Confirm the table top height of Z 70 from D-191 while doing it.
2. **Amazon delivery.** X11 and X12 are free to deliver only on orders over £35. The two packs come to £12.98, and the charge below £35 is not known.
3. **Top screw strength.** They thread into only 3 of tube wall: check this.
4. **Z plate stiffness** (D-184), after the cast element.
5. **Z risers and rails.** 15 risers and HGR20 rails on the plate, then the blocks, moving plate, screw and motor.
6. **Front Y riser bolts** at X -305 and 305 sit outside the risers (already wrong, not moved). The tub needs drilling for the new Y 629 bolts.
7. **Review the parts that moved with the rails:** Y trigger mount, roller sensor mount and cable chain supports.

**Exact next step:** in a new session, model the cast element in `Type_0_v3`: tub 900 × 690 (D-175), with the new Y 629 riser bolts. Ask the owner about anything not already decided, and re-count errors and warnings after every write.

## 00000000000000000000000000000000000000000. 18 Nov 2026: bottom roller screws settled, next tasks set (D-192)

**Done:** the owner gave the Screwfix page for the 5 bottom roller screws: Easyfix A2 M6 x 20 socket cap, 5209T, pack of 50, £7.59 inc VAT, in stock. This is the pack already in `docs/bom.csv` under X03, so Phase 1 stays £3,963.41, £236.59 left. The owner also set the order: the Z plate stiffness next session, and modelling the cast element as the next major task, which is when the table top height gets confirmed (D-192). The Fusion model was not touched this session. **`Type_0_v3` still needs the owner to save it if D-191 is not saved yet.**

**Left:**
1. **Z plate stiffness** (D-184). Next session.
2. **Model the cast element.** Next major task. Confirm the table top height of Z 70 from D-191 while doing it.
3. **Z risers and rails.** 15 risers and HGR20 rails on the plate, then the blocks, moving plate, screw and motor. The owner has not said whether this comes before or after the cast element.
4. **Top roller screws.** M6 x 25 for the 4 top holes: no live price yet. They thread into only 3 of tube wall: check this.
5. **Front Y riser bolts** at X -305 and 305 sit outside the risers (already wrong, not moved). The tub needs drilling for the new Y 629 bolts.
6. **Review the parts that moved with the rails:** Y trigger mount, roller sensor mount and cable chain supports.

**Exact next step:** in a new session, check the stiffness of `Z Fixed Plate` (6082, 150 wide, 350 high, 20 thick, D-184, D-191). Start from `docs/z-axis-assessment.md`, and report the result to the owner before changing the plate.

## 0000000000000000000000000000000000000000. 18 Nov 2026: Z fixed plate modelled (D-191)

**Done:** the owner saved `Type_0_v3` as version 5. The new component `Z Fixed Plate` is 150 wide, 350 high and 20 thick, at X -297.5 to -147.5, Y 417 to 437, Z 169 to 519, held to the bottom X roller by a rigid as-built joint. It has 9 holes, 6.6 clearance with counterbores 10.5 × 6.5 deep (D-191). Measured: all 9 hole axes match the roller and shim holes, the back face touches the bottom roller and the shim, and the next nearest parts are 8 away. The plate is flush with the roller sides, so it does not shorten X travel. Timeline 1243, 1 error and 5 warnings, the same failures as version 1. No material is assigned to the body. **The document is modified and not saved. The owner saves it.**

**Left:**
1. **Z risers and rails.** 15 risers and HGR20 rails on the plate, then the blocks, moving plate, screw and motor.
2. **Roller screws.** M6 × 20 for the 5 bottom holes and M6 × 25 for the 4 top holes. Not in `docs/bom.csv`, no live price yet. The top screws thread into only 3 of tube wall: check this.
3. **Table top height.** D-191 assumes Z 70, from the hidden wasteboard. Confirm it when the table is modelled.
4. **Plate stiffness** is not checked (D-184).
5. **Front Y riser bolts** at X -305 and 305 sit outside the risers (already wrong, not moved). The tub needs drilling for the new Y 629 bolts.
6. **Review the parts that moved with the rails:** Y trigger mount, roller sensor mount and cable chain supports.

**Exact next step:** in a new session, once the owner has saved `Type_0_v3`, add the 15 risers and HGR20 rails to `Z Fixed Plate`. Re-count errors and warnings after every write.

## 000000000000000000000000000000000000000. 18 Nov 2026: X riser side holes moved, motor length and plate screws settled (D-189, D-190)

**Done:** owner saved `Type_0_v3` as version 4 with D-186 and D-187. After that, the two M4 side holes in the X riser moved from X 375.5 to X 369.5 (D-189), with the pan head screw. Timeline 1235, 1 error and 5 warnings, the same failures as version 1. The datasheet confirms the motor: body 122, shaft 21, against 125 and 20 in the STEP, which stays in the model. Motor plate screws are in `docs/bom.csv` as X11: Drenky A2 M6 x 16 socket cap, pack of 20, £5.99 from Amazon (D-190). Phase 1 is now £3,963.41, £236.59 left. **The document is modified and not saved. The owner saves it.**

**Left:**
1. **Front Y riser bolts** at X -305 and 305 sit outside the risers (already wrong, not moved). The tub needs drilling for the new Y 629 bolts.
2. **Review the parts that moved with the rails:** Y trigger mount, roller sensor mount and cable chain supports.
3. **Z axis (D-179, D-184).** New 150 wide plate, 6082 in Phase 1 then steel, 15 risers stay, 350 high.

**Exact next step:** in a new session, once the owner has saved `Type_0_v3`, start the Z plate (D-179, D-184). Re-count errors and warnings after every write.

## 00000000000000000000000000000000000000. 18 Nov 2026: motor plates moved, risers shortened (D-186, D-187)

**Done:** in `Type_0_v3` the motor plates on X, Y and Y2 moved 12 towards the screws, the motors moved with them and the couplings moved 6. The BK12 risers are 12 shorter, their rear bolts moved 12 forward, and the X gantry tube holes moved to match. Measured: 12.9 of grip per shaft, 1.6 from coupling to BK12, Y motor rear at Y 775, X motor rear at X 515. Timeline 1230, 1 error and 5 warnings, the same failures as version 1. Details are in `docs/printnc-assessment.md`. **The document is modified and not saved. The owner saves it.**

**Left:**
1. **Motor plate bolts: M6 x 16 chosen (D-188), 9 needed.** Not yet in `docs/bom.csv`. Screwfix and RS blocked curl on 18 Nov, so the owner needs to give a live price.
2. **X riser side holes.** The two 4 mm holes at X 375.5 leave 0.5 of wall to the new end face. Decide whether to move them.
3. **Front Y riser bolts** at X -305 and 305 sit outside the risers (already wrong, not moved). The tub needs drilling for the new Y 629 bolts.
4. **Motor length, owner to confirm.** The STEP is named `24HE40-5004D-E1000` and gives a 125 body. No datasheet for it is in `cad/vendor/`.
5. **Review the parts that moved with the rails:** Y trigger mount, roller sensor mount and cable chain supports.
6. **Z axis (D-179, D-184).** New 150 wide plate, 6082 in Phase 1 then steel, 15 risers stay, 350 high.

**Exact next step:** in a new session, once the owner has saved `Type_0_v3`, start the Z plate (D-179, D-184). Re-count errors and warnings after every write.

## 0000000000000000000000000000000000000. 18 Nov 2026: DFU1605 nuts, 24HS40 motors and couplings fitted

**Done:** the owner saved `Type_0_v3` as version 2 with the rails shifted. After that, DFU1605 nuts, 24HS40 motors and stand-in D25L35 couplings went in on X, Y and Y2, and the parts they replace are hidden. Timeline 1205, 1 error and 5 warnings, the same failures as version 1. Y motor rear is 134 behind the tub (D-142 allows about 185). The nut-to-BF12 gap stays 4.7. Details are in `docs/printnc-assessment.md`. **The document is modified and not saved. The owner saves it.**

**Left:**
1. **Coupling grip: decided (D-186), not yet modelled.** Move the motor plates on X, Y and Y2 12 towards the screws, with the motors and couplings. Shorten the Y risers and the matching X part by 12. Expected result: 12.9 of grip per shaft, 1.6 from coupling to BK12, Y motor rear at Y 775.
2. **Motor length, owner to confirm.** The STEP is named `24HE40-5004D-E1000` and gives a 125 body. No datasheet for it is in `cad/vendor/`.
3. **Review the parts that moved with the rails:** Y trigger mount, roller sensor mount and cable chain supports.
4. **Z axis (D-179, D-184).** New 150 wide plate, 6082 in Phase 1 then steel, 15 risers stay, 350 high.

**Exact next step:** in a new session, once the owner has saved `Type_0_v3`, find what locates the `Nema24 Plate` on each axis and apply D-186. Re-count errors and warnings and re-measure the grip and gaps, then start the Z plate.

## 000000000000000000000000000000000000. 18 Nov 2026: Y rails shifted, Y travel measured

**Done:** both Y rails in the open `Type_0_v3` now run Y 2.5 to 552.5, clear of the risers, and all 9 holes on each rail line up with the frame holes. The rail body was tied to the `YFrame` end face, so the frame hole (`d80`) and the rail end (`d196`) had to move together (`docs/printnc-assessment.md`). Y travel is 386.2 on the rails (Type 0 needs 350). At both ends of the 385 slider range the tightest measured gaps are 0.61 from block to rail end and 1.61 from block to riser. The gantry, trigger mount, sensor mount and cable chain supports moved with the rails; the last three still need reviewing. Timeline 1183, 1 error and 5 warnings, the same failures as version 1. **The document is modified and not saved. The owner saves it.**

**Left:** the imported parts, then the Z axis. Rules for model edits: re-count errors and warnings after every write and undo any edit that raises them; hide parts, never delete them; list each change in `docs/printnc-assessment.md`; do not save through the tool.
1. **Imported parts (D-180, D-182).** DFU1605 nut and 24HS40 motor from `cad/vendor/`, and a D25L35 coupling. Take the motor length from the datasheet, because the STEP includes other geometry. This gives the X motor overhang and the Y motor overhang against the 185 in D-142. Re-check the nut against the BF12: the SFU1610 nut stops 4.7 away and the DFU1605 is longer.
2. **Z axis (D-179, D-184).** New 150 wide plate, 6082 in Phase 1 then steel, 15 risers stay, 350 high.

**Exact next step:** in a new session, after the owner has saved `Type_0_v3`, import the DFU1605 nut from `cad/vendor/` on the Y axis and re-run the Y travel check.

## 00000000000000000000000000000000000. 18 Nov 2026: Y motors at the back, Y rails still to shift

**Done:** D-184 (Z plate: 6082 in Phase 1 then steel, 15 risers stay, 350 high) and D-185 (Y stays 550 rail, 650 screw, 690 tub). In the open `Type_0_v3`: BK12 supports and NEMA 24 plates shown on X, Y and Y2, and the Y risers, screws and motors turned end for end, with the motors at the back on both sides. Timeline 1183, 1 error and 5 warnings, the same failures as version 1. **The document is modified and not saved. The owner saves it.**

**Left:** the Y rails still run Y 64 to 614 and overlap the BK12 risers by 60.5. They should run Y 2.5 to 552.5. The 386 travel is worked out, and must be measured once the rails are in place. Then item 3 and item 4 in the next entry (D-184 unblocks item 4).

**Do not repeat:** a `Rigid 2` offset moves the rail in Z. Re-pointing `Rigid 2` at a sketch point leaves the rail body behind and throws the Y2 drive 61.5 out. Both are in `docs/printnc-assessment.md`.

**Exact next step:** in a new session, find out why the `Y HGR20` body stays at Y 64 to 614 when its occurrence moves (start with `MoveFace2`, `Base Feature1` and `Rigid Group 247`). Then shift both Y rails 61.5 forward, keeping the 1 error and 5 warnings, and re-measure the travel.

## 0000000000000000000000000000000000. 18 Nov 2026: model update planned, not started

**Done:** the owner saved the model as `Type_0_v3` version 1 (CNC mill project, 1 error and 5 warnings, 1182 timeline items) and allowed changes beyond parameters for D-179 to D-182 (D-183). No change has been made to the model. The session stopped at the context limit.

**Left, in this order.** Re-count errors and warnings after every write and undo any edit that raises them. Hide parts, never delete them, and list each change in `docs/printnc-assessment.md`. Do not save through the tool: tell the owner the document is modified.
1. **Supports (D-180), visibility only.** For X, Y and Y2: hide `HM12-57` and the `HM12 M6x50` fasteners, show the hidden `BK12` and `Nema24 Plate`. The timeline should stay at 1182.
2. **Y motors to the back (D-181).** Root joints `Rigid 311` (BF12 riser to YFrame) and `Rigid 312` (BKHM12 riser to YFrame) locate the risers, and the BK12, motor plates, screw and motor chain off them. Y2 has a `Derived Base Feature1`, so check whether it follows or needs its own edit. Confirm which Y direction is the rear first. Then check the riser fasteners, the 3 gap at each tub end (D-175) and the motor overhang against the 185 in D-142.
3. **Imported parts (D-180, D-182).** DFU1605 nut and 24HS40 motor from `cad/vendor/`, and a D25L35 coupling. Take the motor length from the datasheet, because the STEP includes other geometry. This gives the X motor overhang.
4. **Z axis (D-179): blocked.** The owner must first choose the plate material (steel or 6082), whether the 15 risers stay, and the plate height.

**Exact next step:** in a new session, ask the owner the three Z plate questions, then start at item 1.

## 000000000000000000000000000000000. 18 Nov 2026: Z axis and drive chosen

**Done:** owner chose the Type 0 Z on a new 150 wide plate (D-179), DFU1605 and NEMA 24 on X and Y (D-180), Y motors at the back (D-181) and the X motor in line past the beam end, no belt (D-182). `docs/bom.csv`: M15, M16 and M17 dropped, M08 now 4 couplings. Phase 1 priced total **£3,957.42, £242.58 left**. X now uses the standard BK12 end, so no stub drawing is needed.

**Left:** the Fusion model was not changed and still shows the PrintNC Z, SFU1610, NEMA 23 and the Y motors at the front. D-179 to D-182 cannot be modelled by parameters alone: there is no parameter for the Y motor end, and the new Z plate, nuts, motors and supports are different parts. D-172 says parameters only, so the owner must say whether the model may go beyond that. The document is **unsaved** with **6 failing features** (1 error, 5 warnings). The owner must add a fourth D25L35 to the LiMo basket. Not checked: X motor length past the beam end, the X motor mount, the X screw length, clashes over the full travel. Availability and price of 120 × 120 × 8 and the LiMo prices for the 550 rail and 650 screws are not confirmed.

**Exact next step:** the owner saves the Fusion document under a new name and says whether the model may be changed beyond parameters for D-179 to D-182. Then update the model, or record the mismatch if it stays as it is.

## 00000000000000000000000000000000. 18 Nov 2026: Z axis and drive options

**Done:** assessed the Z axis and the screw and motor mismatch in `docs/z-axis-assessment.md`. Recommended: keep the Type 0 Z with a new 150 wide fixed plate bolted to the PrintNC X rollers, and keep DFU1605 and NEMA 24, changing the model to match. The DFU1605 flange fits the PrintNC rollers. No decision was made and the Fusion model was not changed.

**Left:** the owner has not chosen. The model has the Y motors at the front, but D-142 puts them at the back. The Fusion document is **unsaved** with **6 failing features**. The full travel has not been run. Availability and price of 120 × 120 × 8 and the LiMo prices for the 550 rail and 650 screws are not confirmed.

**Exact next step:** the owner chooses the Z axis option, the drive option and the Y motor end. Then record them as D-179 onwards and update the Fusion model.

## 0000000000000000000000000000000. 18 Nov 2026: beam bolts moved, unused parts hidden

**Done:** owner chose to move the beam bolt rows (D-178): `AdjXGanYRolHoles` is 13, and the holes line up after the rebuild. Failing features went from 8 to 6. The base frame, PrintNC Z axis, spindle and drill guides are hidden in Fusion, listed in `docs/printnc-assessment.md`. Nothing was deleted.

**Left:** the Fusion document is **unsaved** with **6 failing features**. The full travel has not been run. The Y cable chain brackets are still shown with nothing to mount on. Availability and price of 120 × 120 × 8, the real corner radius and the LiMo prices for the 550 rail and 650 screws are not confirmed.

**Exact next step:** the owner saves the Fusion document under a new name. Then run the gantry through its full travel and check for clashes. Use parameters only in Fusion, never direct modelling.

## 000000000000000000000000000000. 18 Nov 2026: beam 120 × 120 × 8, L bracket seated

**Done:** owner chose SHS 120 × 120 × 8 (D-177, amends D-176). In the open Fusion model `XGantryWidth` and `XGantryHeight` are 120, `XGantryOffset` is −35, and the bracket joint `d4192` now subtracts the offset. The L bracket has its full 50 seat and its 8 bolt holes line up. `docs/bom.csv` G01 and `docs/printnc-assessment.md` are updated. The earlier entry's offsets of +25 and +50 had the wrong sign: negative moves the beam to the rear.

**Left:** the rear beam bolts into the Y roller are 3 from the roller end and break out (Thread1 fails). The Fusion document is **unsaved** with **8 failing features**. The full travel has not been run. Availability and price of 120 × 120 × 8 and the real corner radius are not confirmed. LiMo prices for the 550 rail and 650 screws are still not confirmed.

**Exact next step:** the owner chooses how the rear beam bolts fix to the Y roller (`docs/printnc-assessment.md`, seat section), then saves the Fusion document under a new name.

## 00000000000000000000000000000. 18 Nov 2026: Y roller brace has no seat

**Done:** measured the L bracket `YRollerBrace` in the open Fusion model, read-only. It needs at least 50 of roller top in front of the beam. A centred 150 wide beam leaves 0. The current 75 wide beam at `XGantryOffset` 0 leaves 37.5, so the front brace bolts sit 0.5 past the roller end. The table is in `docs/printnc-assessment.md`. No parameter was changed and no decision was made.

**Left:** the owner has not chosen the beam width and offset. Options: 75 wide at offset 25 (recommended, keeps D-176), or 150 wide at offset 50 (reverses D-176). Neither has been rebuilt in Fusion. Offset 25 gave 10 failing features in an earlier trial, against 8 now. The Fusion document is still **unsaved**.

**Exact next step:** the owner chooses the option and saves the Fusion document under a new name. Then set the parameters, rebuild, check the brace bolts and the full travel, and record it as D-177.

## 0000000000000000000000000000. 18 Nov 2026: gantry beam 150 tall × 75 wide × 8

**Done:** owner changed the beam to RHS 150 tall × 75 wide × 8, 775 long (D-176, amends D-164). Fusion `XGantryWidth` is 75, and `XGantryOffset` stays 0 (25 gives 2 more failures). `docs/bom.csv` G01 and `docs/printnc-assessment.md` are updated.

**Left:** the 60 wide X BK12 and BF12 risers overhang the 43 flat on the beam's top face by 8.5 each side. Availability and price of 150 × 75 × 8 are not confirmed. The beam is 5.1 times less stiff horizontally and 3.3 times less in twist than the 150 × 150. LiMo prices for the 550 rail and 650 screws are still not confirmed. The Fusion document is still **unsaved** with **8 failing features**.

**Exact next step:** the owner saves the Fusion document under a new name, then chooses how the X screw supports sit on the 75 wide beam (`docs/printnc-assessment.md`, open item 4). Use parameters only in Fusion, never direct modelling.

## 000000000000000000000000000. 18 Nov 2026: Y rails 550, Y screws 650, tub 900 × 690

**Done:** owner chose the 550 Y rail and a 690 tub (D-175). Fusion `YCuttingArea` is 385, which gives the 550 rail and 650 screw. The rail and its risers need 684, leaving 3 at each tub end. `cad/v2/gantry_sketch.py`, its outputs and `docs/bom.csv` are updated. Baseline tub 141.2 kg, epoxy 15.5 to 16.9 kg.

**Left:** LiMo prices for the 550 rail set, the 650 screws and the shipping are **not confirmed**: curl found no product feed, and `docs/bom.csv` still carries the 600 prices, so the Phase 1 total is not current. Epoxy is tighter: tub 15.5 to 16.9 kg plus about 5 kg for the rail seats, from one 22.68 kg kit. The Fusion document is still **unsaved** with **8 failing features**. `cad/v2/assembly.py` and `docs/moving-gantry-sketch.md` are not updated to the new tub. The sketch still draws the old aluminium beam.

**Exact next step:** the owner saves the Fusion document under a new name and checks the LiMo basket for the 550 rail set and 650 screws. Then put the prices in `docs/bom.csv`. Use parameters only in Fusion, never direct modelling.

## 00000000000000000000000000. 18 Nov 2026: Y screws above the rails, tub length now open

**Done:** owner chose the Y screws directly above the rails (D-174, amends D-140). `cad/v2/gantry_sketch.py` and its outputs are updated. Measured in the Fusion model: the Y rail and its BK12 and BF12 risers need **734** in line with a 600 rail.

**Left:** the tub is still drawn **630** long, so the supports do not fit yet. Options are in `docs/printnc-assessment.md`, open item 1: 600 rail and 734 tub (150.3 kg), or 550 rail and 684 tub (140.1 kg). Either changes the 600 Y screws in `docs/bom.csv`, which is not edited yet. The Fusion document is still **unsaved** with **8 failing features**. `cad/v2/assembly.py` and `docs/moving-gantry-sketch.md` are not updated to the new tub.

**Exact next step:** the owner chooses the Y rail and tub length. Then set `YCuttingArea` if the rail changes, update `cad/v2/gantry_sketch.py` and `docs/bom.csv`, and record it as D-175. Use parameters only in Fusion, never direct modelling.

## 0000000000000000000000000. 18 Nov 2026: tub widened to 900 for the PrintNC gantry

**Done:** owner chose to widen the tub by 10 (D-173). Tub is now 900 × 630, Y rails ± 350, inner walls ± 310, outer walls ± 450. `cad/v2/gantry_sketch.py` and its outputs are updated. Baseline tub 129.0 kg (was 128.1). The Fusion model already has the rails 700 apart and was not changed in this step.

**Left:** the Fusion document is still **unsaved** with **8 failing features**. New open item: the PrintNC model has each Y screw directly above its rail, D-140 has it 65 outboard. `cad/v2/assembly.py` and `docs/moving-gantry-sketch.md` have not been updated to 900. `cad/v2/steel_gantry_sketch.py` was not re-run because D-172 replaces it.

**Exact next step:** the owner saves the Fusion document under a new name and chooses the Y screw position (`docs/printnc-assessment.md`, open item 1). Use parameters only, never direct modelling.

## 000000000000000000000000. 18 Nov 2026: PrintNC V4 gantry scaled in Fusion (document NOT saved)

**Done:** owner chose the PrintNC V4 gantry and rollers on the epoxy granite tub, with the 150 × 150 × 8 beam and the Type 0 Z axis (D-172). The open Fusion document `PrintNC V4 Metalcutter V4.0.38` is set by parameters only: cutting area 435 × 435 (600 rails), beam 150 × 150 × 8, radius 16, `XGantryOffset` 0. Details: `docs/printnc-assessment.md`.

**Left:** the document is **unsaved** and **8 features fail**. 5 are in the YRoller-Gantry Drill Guide and were caused by the first 150 beam trial; the others are Extrude8 in XRollers, Rigid 164 and Rigid 110. Y rail spacing is 700 against the tub's 690. Not checked: room for the gantry brace at offset 0, clashes over the travel, the real tube corner radius. The STEP file and `cad/v2/Facebutton v2 frame.step` are untracked and not committed.

**Exact next step:** the owner saves the Fusion document under a new name, then answers the 3 open items in `docs/printnc-assessment.md` (Y rail spacing first). Use parameters only, never direct modelling.

## 00000000000000000000000. 18 Nov 2026: steel gantry sketch drawn, no clashes

**Done:** `cad/v2/steel_gantry_sketch.py` draws the layout from one list of boxes and checks it over the full X, Y and Z travel: **no clashes**, all access holes clear. Outputs: `cad/v2/out/steel_gantry_sketch.png` and `.json`. Summary: `docs/steel-gantry-sketch.md`. Decisions: D-165 steel saddle, D-166 M10 joint, D-168 X motor folded over the screw with the drag chain on the back (supersedes D-167), D-169 foot step X 378 and X block pitch 90, D-170 ball nut flange flats 40, D-171 nut housings 20 off centre. Moving mass **86.8 kg**. Parts list unchanged.

**Left:** 2 items are open. (1) Proposal to drop the Ø20 top-wall holes and fit the M10 bolts from the open tube ends, rear row back at X 345 and X 420 (would amend D-166; the script still has the holes and the rear row at X 395 and X 430). (2) 1 mm relief over each nut flange. Steel saddle sizes, drag chain size and route are open. Not verified: SHS corner radius (flat width). `cad/v2/Facebutton v2 frame.step` is still untracked: ask the owner what it is.

**Exact next step:** get the owner's answer on the 2 items in `docs/steel-gantry-sketch.md`, apply them to the script and re-run, size the steel saddle, record them (next: D-172). Then the owner starts the gantry in Fusion and prices the tube (Dyfed Steels first).

## 0000000000000000000000. 18 Nov 2026: steel gantry layout brief (sketch NOT drawn)

**Done:** the layout below was worked out by hand. **Not done:** no script, PNG or note exists; no clash check has been run; the owner has not seen or agreed these numbers. All of it is a proposal: no D-numbers.

**Hold fixed:** tub 890 × 630, walls and Y rails (D-139 … D-141); X rails 600 (need 597.5), X screw 700, Y screws 600, Z 350. Coordinates as `cad/v2/gantry_sketch.py`: Z 0 = floor top, Y measured back from the spindle axis for the gantry parts.

| Item | Proposal |
|---|---|
| Usable flat on the SHS faces | Design for **102 wide** (outer corner up to 24, from memory of EN 10219 for 8 mm wall: **verify**). Flat = beam front + 24 to + 126 |
| Beam | Y 150–300 from the spindle (spindle offset **150**, was 175), Z 195–345 |
| Rail seats | Epoxy **4** thick on top and bottom faces. Top pour X ±325; bottom pour stops at ±305, clear of the feet |
| X rails | Top and bottom, same Y: centre **beam front + 36**. Seat to seat 158 apart (was 100) |
| X screw | On top, axis **beam front + 86**, Z 374. BK12 X 290–315 (lock nut to 327), BF12 X −310 to −290, both outside the saddle sweep. Ends −319 to +381 = 700 |
| Top stack | Seat 349, block top 379, **15 spacer** on each block to 394 (DSG16H top = axis + 20 = 394), arm 394–419 |
| Bottom stack | Seat 191, block bottom 161, arm 136–161 |
| Saddle | 3 pieces of 6082: existing front plate 180 × 400 × 20 (Y 125–145, Z 70–470, 5 clear of the beam) + **2 arms 180 × 130 × 25**. 5 × M8 in a row per arm, heads counterbored flush, fitted before the Z risers. Shim at the arm joints for Z squareness. Arms are not priced |
| Z stack | Unchanged in front of the plate (risers 15, rail + block 30, Z plate 20, clamp 60) |
| Feet (G03) | X **310–445** (135 wide, so the 600 rail ends 10 clear), Y 6–280 from the spindle, Z 155–195. 15 step along the whole foot, X 380–445, clears the Y housing and BK12 (168 against 170). Rear limit 280: further back hits the Y motor mount at the far end of travel |
| Beam to foot | **4 × M10 × 30 per foot**, up through the bottom wall into the foot, wrench through **Ø20 access holes in the top wall**. X 345 and 420; Y 190 and 262 from the spindle. Feet onto the Y blocks first, then the beam |
| X motor | Keep the belt fold (D-107): motor **behind the beam**, axis 137.5 behind the screw (375 belt), Z 374, body pointing inboard. Bracket on the beam end and rear face |
| Y carriages | Stay **140** behind the spindle so the tub does not change. Centre of mass will be further back: compute it and report the offset |
| Rail holes | Drill and tap M5 through the 8 mm wall, using the rail as the template, before the pour. Waxed bolts in the holes during the pour. M5 × 20 gives about 7 mm of thread: check |

**Levelling order (proposal):** top face first, free-surface pour with the beam level. After cure, turn the beam over and rest the cured seat on 3 equal pads on the levelled tub rail seats, then pour the bottom face so the two seats come out parallel. The aluminium front plate needs no pour. Check parallelism with an indicator.

**To check when scripted:** clashes at the X, Y and Z travel ends; moving mass with the 31.7 kg beam; flat width from a real source; bolt and hole spacing in the feet.

**Questions for the owner (with picks):** aluminium 3-piece saddle (pick) or steel; X motor behind the beam (pick) or above it; M10 access-hole joint (pick) or welded end plates.

**Note:** `cad/v2/Facebutton v2 frame.step` is untracked, single part named "facebutton", about 491 × 418 × 1000. Not used here and not committed: ask the owner what it is.

**Exact next step:** write `cad/v2/steel_gantry_sketch.py` from the table above (read `cad/v2/out/gantry_sketch.json` for the tub; do not import `gantry_sketch.py`, it rewrites its outputs). Output a PNG with a section through the saddle, a front view and a beam top view, box clash checks, and a one-page `docs/steel-gantry-sketch.md` with the questions. Then the owner agrees it and starts the gantry in Fusion. The owner can model the tub and Y axis now, and prices the tube (Dyfed Steels first).

## 000000000000000000000. 18 Nov 2026: D-164, steel SHS beam chosen

- Owner chose **SHS 150 × 150 × 8, 890 long**: rails on the top and bottom faces, X screw on top. Supersedes D-162/D-163. `bom.csv`: G01 replaced (not priced), generators re-run.
- **Phase 1 £3,972.51 excluding G01 and G03: £227.49 left** for the tube, levelling epoxy, end plates and feet.
- K I Metals live page (curl, 18 Nov): £90.30 ex VAT, £108.36 inc, with 33.9 kg shown, so about 1 m. The 890 mm price and delivery to SA2 were not seen.
- **`cad/v2/out/assembly/type0_assembly.step` and `assembly.py` are the old fixed-gantry design.** Do not start the Fusion assembly from them.
- Open: saddle (RHS or plate), spindle offset (D-106), X motor position, beam-to-foot joint, levelling-pour plan.

**Exact next step:** lay out the beam, rails, X screw, saddle and feet in a new sketch with the levelling-pour plan, and ask the owner the open choices. The owner prices the tube (Dyfed Steels first).

## 00000000000000000000. 17 Nov 2026: steel box-section beam proposed (superseded by D-164)

- Owner proposes a **PrintNC-style steel beam**: rails on the top and bottom faces, X screw on top. The saddle may be RHS too. **D-162/D-163 (Vallder) still stand until the owner decides**; the Vallder beam is not ordered.
- Stiffness (MNm², 890 long, S355). Vallder heavy: 13.1 kg, EI Y 0.51, Z 2.15. **SHS 150 × 150 × 8: 31.7 kg, EI Y 3.22, Z 3.22, GJ 1.83.** RHS 150 × 100 × 8: 26.2 kg, EI Y 1.24, Z 2.37, GJ 0.93. Mid-span deflection under 200 N: 0.4 µm (150 × 150).
- Why steel: the BK12/BF12 bolt flat on the top face (keeps the 700 screw), torsion is much better, and steel expands like EG. Against: moving mass about 70–80 kg (was 56); accuracy now comes from the epoxy levelling of 3 rail faces (beam top and bottom, saddle front); top-to-bottom rail parallelism and Z squareness are set by indicator and shims; weld and cut before levelling; hot-finished (EN 10210) warps less.
- 150 × 150 preferred: its 150 top face takes the top rail plus the BK12 (60 wide), and the taller rail spacing resists tilt.
- Suppliers (other session): `docs/steel-rhs-suppliers.md`. Phone Dyfed Steels, Llanelli, first. K I Metals online: 150 × 150 × 8 £90.30 ex VAT (probably per metre; check).
- Budget: dropping the Vallder frees £148.08, which leaves about £227 for the tube, levelling epoxy, end plates and feet.

**Exact next step:** the owner prices the tube (Dyfed first) and decides steel vs Vallder. If steel: record D-164 (supersedes D-162/D-163); replace G01 in `bom.csv` and re-run the 5 generators; then lay out the beam, rails top and bottom, X screw on top and an RHS saddle (size it) in a new sketch, with the levelling-pour plan.

## 0000000000000000000. 17 Nov 2026: D-163, Vallder price corrected

- The £229.56 was JLC's shipping, not Vallder's. Owner's Vallder checkout (UK): €121.93 + DHL €25.94 = €147.87, no EU VAT. With 20% UK import VAT (paid to DHL): **G01 £148.08** (was £331.31).
- **Phase 1 £4,120.59: £79.41 left** for G03 (feet, unpriced). Not counted: DHL clearance fee; duty assumed 0% (EU origin).
- Note: `bom.csv` has LF line endings, not CRLF as `tasks/README.md` says.

**Exact next step:** unchanged from D-162 below, except the budget question: G03 feet (and end plates) must fit in £79.41. The owner answers rail seats, X screw supports and end plates; then redraw G03 for 235 × 125 in `cad/v2/gantry_parts.py` and get the JLC price.

## 000000000000000000. 17 Nov 2026: D-162, Vallder heavy beam

- Owner chose Vallder (shipping estimate £229.56). Heavy 235 × 125 assumed (200 × 96 ruled out). `bom.csv`: G01 = Vallder £331.31, G02 and G04 dropped, G03 feet stay unpriced. Generators run.
- **Phase 1 £4,303.82: £103.82 over the £4,200 budget**, before the feet. The owner must decide what to cut or accept.
- The JLC STEP files (`cad/v2/out/jlc/`) are now only for G03 (feet) and reference; G01/G02 no longer needed.
- Open before the feet model: rail seats (q4 in `beam-extrusion-check.md`), X screw supports (BK12/BF12 don't fit the channel), beam-to-foot end plates, import VAT/duty on the Vallder order.

**Exact next step:** owner answers the budget overrun and the 3 open points above; then redraw G03 feet and end plates for the 235 × 125 profile in `cad/v2/gantry_parts.py` and get the JLC price for the feet.

## 00000000000000000. 17 Nov 2026: basic JLC STEP for pricing

- Owner asked for a very basic model to get the JLC price now. `cad/v2/gantry_parts.py` → `cad/v2/out/jlc/G01_beam.step` (13.6 kg), `G02_back_plate.step` (3.55 kg), `G03_foot_block.step` (3.48 kg, qty 2). Each re-imports as one solid at the right size.
- Built on my step-4 picks; the 7 questions in `task22-step4.md` and the beam choice (`beam-extrusion-check.md` q1) are still open. Left out: datum shoulder, BK/BF pads, Y nut step, counterbores.

**Exact next step:** the owner uploads the 3 STEPs to JLCCNC (6061, standard finish, G03 × 2) and reports the price; then record it on G01–G03 in `bom.csv` (run the 5 generator scripts) and finish the model after the 7 answers.

## 0000000000000000. 17 Nov 2026: Vallder beam check measured

- Owner sent Vallder's DXF and STEP files. Sections in `cad/vendor/vallder_*.dxf`; `cad/v2/vallder_profiles.py` computes them with the `beam_options.py` load model.
- **Heavy 235 × 125: EI Y 0.51, Z 2.15, twist about 13 µm, 13.1 kg.** JLC step-4 beam on the same routine: **EI Y 0.92, Z 1.33, twist about 4 µm**. 200 × 96: EI Y 0.17, out.
- Heavy layout: rails 154 apart, DSG16H fits (7.6 clear). **BK12/BF12 do not fit** the tapered channel (52.9 wide at their base, they are 60): cut them down, or end plates and a 952 screw (re-buy).
- `docs/beam-extrusion-check.md` rewritten. My pick: keep the JLC channel (D-147); heavy as fallback if the JLC quote is high.

**Exact next step:** the owner picks the beam (`beam-extrusion-check.md` question 1) and answers the 7 questions in `task22-step4.md`; then write `cad/v2/gantry_parts.py`.

## 000000000000000. 17 Nov 2026: task 22 step 4 proposal

- `docs/task22-step4.md` + `cad/v2/out/gantry_parts_sketch.png`: X screw channel in a 30 mm front wall (D-108 spacer out), BK/BF outside the X block travel (X screw needs 696 of 700), solid beam end blocks bolted down into the feet (feet fitted first). Beam 17.8 kg, moving mass about 56 kg.
- Machine sketch relabelled as it stands (`gantry_sketch.png`).

**Exact next step:** the owner answers the 7 questions in `task22-step4.md`; then write `cad/v2/gantry_parts.py` (STEP for the JLC upload).

## 00000000000000. 17 Nov 2026: D-160, tests cut to the mix bricks

- **D-160:** every EG test dropped except mix bricks A1–A4 (10–13 % epoxy, blend P1), judged on surface and voids. Gone: packing test, heat brick and pull test (so the D-159 M5 torque question is gone too), beam section, rail-seat strip, prisms, expansion test (D-149 superseded). `eg-mix-test-plan.md` rewritten (93 lines). Release still compared on the 4 brick moulds (D-120), no cost.
- Now relied on without a test: blend P1, the `curing-heat.md` estimate, rail-bar bow and the rail-seat pour first seen on the real casting.
- **D-161:** X07 torque wrench + socket dropped (−£43.71). Phase 1 priced **£3,972.51** (budget £4,200, **£227.49 left** for G01–G04); wave 3 £910.84.

**Exact next step:** task 22 step 4 (STEP for the JLC quote).

## 0000000000000. 17 Nov 2026: D-159, F08 and F20 dropped

- Owner set the LiMo coupling to 3 (no new checkout saved: DDP sea at $129 not re-seen).
- **D-159:** F08 (M12 rod + nuts) and F20 (40 × 20 bar) dropped, −£42.58. No cast-in lifting points: the castings are lifted with a hydraulic hoist and straps. Test brick C keeps its heat probes; its bar is now a 40 × 10 × 120 F07 offcut tapped M5, pull test with an M5 rail bolt. **Open:** M5 torque steps (the owner's wrench starts at 21 N·m).
- Phase 1 priced **£4,016.22** (budget £4,200, **£183.78 left**), excluding G01–G04. Wave 2 £525.71.
- Not changed yet: `cad/v2/assembly.py` and `base_cores_sketch.py` still draw the lifting points (old fixed-gantry CAD; remove them when the tub CAD is redone).

**Exact next step:** task 22 step 4 (STEP for the JLC quote; the gantry G01–G04 has to fit in £183.78 or the budget moves).

## 000000000000. 17 Nov 2026: LiMo Checkout7

- Rails fixed: HGH20CA 600 × 2, **$43.33 a set** (M01, M02 £29.50 each). Total as saved **$752.72 = £569.35**.
- **DDP sea rose to $129** (was $89; DDP air $269). Only change from Checkout6 was HGH15 → HGH20 rails: looks like a weight band, not confirmed. M05 £470.82.
- Still wrong: D25L35 × 1 (needs 3, +$6.42). Corrected order about $758.50 = about £573.7.
- Phase 1 priced **£4,058.80** (budget £4,200, £141.20 left), excluding G01–G04 (JLC gantry). Wave 1 £2,097.33. Details: `price-check-task-16.md`, last section.

**Exact next step:** owner sets the coupling to 3 (at order time is fine; check DDP sea stays $129); owner decides F08/F20; then task 22 step 4 (STEP for the JLC quote; the gantry has to fit in £141.20 or the budget moves).

## 00000000000. 17 Nov 2026: LiMo Checkout6

- 600 screw × 2 and the 500 rail removed: fixed. DDP sea stays **$89** with 2 × 600 sets, so M05 £440.56 stands.
- Still wrong: rails are HGH15CA 600 × 2 (need HGH20CA, D-11); coupling × 1 (need 3). HGH20CA 600 price still not known.

**Exact next step:** owner swaps HGH15CA for HGH20CA 600 × 2 and sets D25L35 to 3, saves Checkout7; owner decides F08/F20; then task 22 step 4.

## 0000000000. 17 Nov 2026: LiMo Checkout5

- `Checkout5.htm`: C5 set 700 **$153.57** (M05 now £440.56 with the $89 DDP sea seen; £470.82 if it becomes $129). Phase 1 priced **£3,969.54**, wave 1 £2,008.07, excluding 6 lines not priced: M01, M02 (LiMo HGH20CA 600) and G01–G04 (JLC gantry, not in a wave yet).
- Basket wrong in 4 places: 600 screw × 1 (needs 2), HGH20CA 500 (needs 600), HGH15CA 600 (wrong size, needs HGH20CA 600 × 2), D25L35 × 1 (needs 3). Corrected list: `limo-basket.txt` basket C. Details: `price-check-task-16.md`, last section.

**Exact next step:** owner fixes the basket (basket C) and saves a new checkout (HGH20CA 600 price, DDP sea shipping); owner decides F08/F20; then task 22 step 4.

## 000000000. 17 Nov 2026: task 22 step 3 done

- Owner took all picks: **D-150 … D-158** (X rails 2 × 600, X screw 700; Y motor brackets from the 6082 plate; 3 × M09; X rail bars out; F09 out; back plate bonded with Ampreg 30 thickened with whiting; 6th home switch for Y2; Y drive standard BK12 end; 48 V supply kept for Phase 1).
- `bom.csv` edited (M01, M02, M05–M09, M12, M15, M16, F07–F10, F20, E04, E10, E14, X10; new G01–G04) and the 5 generators re-run (`PYTHONUTF8=1` needed on Windows). `gen_wave1_sheet.py` now shows blank prices as "to price".
- **Phase 1 priced £3,528.98**, excluding M01, M02, M05 (LiMo, not priced) and G01–G04 (JLC). Wave 1 £1,567.51, wave 2 £568.29.
- **Held, not dropped:** F08 (M12 rod) and F20 (40 × 20 bar): test brick C in `eg-mix-test-plan.md` uses them, and F08 was listed for lifting points. Owner to decide.
- Flagged prices: M09, M15, E10 are unit price × quantity, shipping for the new quantity not re-checked.
- Open: F07 (does 2 m of 40 × 10 cover 2 × 600 + plates + pads; is the 25 × 10 still needed), M12 cut list (2 Y brackets).

**Exact next step:** the owner saves the LiMo pages (C5 set 700, HGH20CA set 600) and does a new checkout to SA2 (DDP sea), and decides F08/F20; then task 22 step 4 (STEP of G01–G03 for a JLC quote).

## 00000000. 17 Nov 2026: task 22 step 3 draft (waiting on the owner)

- Draft: `docs/task22-step3.md` (lengths, revised LiMo basket in `limo-basket.txt`, `bom.csv` change list, 12 questions). Nothing decided; `bom.csv` unchanged.
- LiMo and StepperOnline still block curl: C5 set 700 and HGH20CA set 600 unpriced (owner to save the pages, question 2).

**Exact next step:** the owner answers the 12 questions in `docs/task22-step3.md` section 4; then record the D-numbers (next D-150) and, if question 10 is yes, edit `bom.csv` and re-run the 5 generators.

## 0000000. 17 Nov 2026: beam assessment, beam chosen

**Done**
- `docs/beam-assessment.md` (numbers: `cad/v2/beam_options.py` → `cad/v2/out/beam_options.json`). JLC max part size **1100 × 600 × 500** (curl, jlccnc.com/cnc-machining); JLC uses its own stock only (6061, 7075, steel 45, SUS304).
- **D-147 beam:** JLC one-piece 6061 U channel 150 × 130 × 10, 890 long, back plate bonded and bolted (EI about 0.90 MNm², 12.5 kg, moving mass about 50 kg). No EG fill now; fill ports in the back plate for later.
- **D-148:** no internal skeleton in the tub; D-115 stays.
- **D-149:** expansion test on prism B2 (test 9 in `eg-mix-test-plan.md`). Industrial EG 12–16 × 10⁻⁶/°C (Schneeberger sheets).

**Left**
- Task 22 step 3: lengths (sketch: Y rails 2 × 600, Y screws 2 × 600, X rails 2 × 600, X screw 700, Z 350; the beam choice does not change them), revised LiMo basket (DDP sea, 950 mm max), `bom.csv` change list (2nd Y screw, M09 motor + driver, couplings, Y mounts, portal casting lines out, gantry parts in incl. the D-147 channel and back plate), electrical (Mesa ch 3 = Y2). **Ask the owner before editing `bom.csv`.**
- Step 4: STEP of the gantry parts for a JLC quote. Unpriced: JLC beam, a 2nd epoxy kit (only if filled later; D-122 price is from 9 Nov), Aluminium Warehouse cut plate (calculator not readable by curl).

**Exact next step:** task 22 step 3 (`docs/tasks/22-moving-gantry-redesign.md`, State section).

## 000000. 17 Nov 2026: EG video notes (side note, no decision)

- Owner's transcript of a YouTube EG-base video, compared with the tub plan: `docs/video-notes-eg-base.md`. Its 80 % sand / 20 % epoxy pourable mix does not suit the tub (EG is the structure here; 20 % needs about 25.6 kg epoxy, more than the kit). Useful for the beam task (EG-filled box: about 25–30 kg more moving mass).
- 4 owner questions at the end of that file (mixing order, mix time, EG-filled beam, pigment). Open question 15a.
- Owner answered (D-144 premix, Ampreg mixed density 1.10 and the test-plan table fixed; D-145 filled beam and internal skeleton go into the beam assessment; D-146 black pigment, price open: question 15a).
- Exact next step unchanged: task 22, the beam assessment (D-143, D-145).

## 00000. 17 Nov 2026: task 22 sketch agreed in part

- Sketch: `docs/moving-gantry-sketch.md`, PNG `cad/v2/out/gantry_sketch.png`, script `cad/v2/gantry_sketch.py`. Tub 890 × 630 × 185, 128 kg solid, inside 610, walls 140 wide and 100 above the table, floor 60. Al box beam 150 × 130 × 10, 890 long, EI 0.90 MNm²; about 50 kg moving in Y.
- Owner answers: D-139 (tub: no back wall, solid, walls 100 up, linked seat pour by a temporary MDF trough), D-140 (Y screws outboard on the wall tops), D-141 (Y travel 350 for the ATC: Y rails and screws 600), D-142 (Y motors direct at the back).
- **Open (D-143): how the beam is made.** Owner: "next task will assess this" (bolted 4-plate box, stock tube, or EG-filled; JLC's maximum part size by curl).
- Not done: step 3 (LiMo basket: Y rails 2 × 600, Y screws 2 × 600, X rails 2 × 600, X screw 700, Z 350; `bom.csv` change list; electrical). `bom.csv` and the LiMo order are unchanged.

**Exact next step:** task 22, the beam assessment (D-143), then step 3.

## 0000. 17 Nov 2026 (late): layout change

- **D-137: moving gantry, fixed table in one cast EG tub** (like Moxer), replacing D-01. Portal casting and joint go. Two Y screws and motors. Tub in one piece, owner accepts about 115–160 kg. Gantry in aluminium, maybe JLC: **sketch first**.
- **D-138: Phase 2 ATC is a Timbre-style umbrella wheel** at a table corner (replaces D-73).
- Checkout 4 recorded ($604.24, basket correct), **but the LiMo order is on hold**: the screw and rail lengths change.
- The Fusion pass (task 09) should pause on the castings and gantry until the sketch is agreed.

**Exact next step:** task 22 (`docs/tasks/22-moving-gantry-redesign.md`) in a fresh session: the sketch.

## 000. Session of 17 Nov 2026 (LiMo prices and checkout)

**Done** (all in `price-check-task-16.md`, last three sections)
- **C5 screw page:** screw + nut only, no supports (superseded).
- **C5 set page:** DFU1605 + steel housing + **C5 BK12/BF12**, lengths in 50 mm steps: 850 $171.57, 600 $141.57, 350 $111.57 = **$424.71** (C7 kits 900/600/400: $152.19). Light preload P2 by default.
- `docs/limo-basket.txt`: basket list for the owner (A = C5, B = C7).
- **Checkout to SA2:** DDP sea $129 (30–45 workdays, max 950 mm), DAP air $239 (tax extra), DDP air $269 (duty included). The owner's saved basket had **2 × 600 mm** and an **HM10-60** (should be 1 × 600 and HM12-60) and no code; corrected in the figures.
- **Whole LiMo order, DDP sea, corrected:**
  - **C5 £487.30** ($644.25: goods after `10OFF` + $129);
  - **C7 £313.13** ($413.98: after `5OFF` + $129);
  - **against £464.41 now** (several sellers).
  - C5 is £22.89 more than now; C7 is £151.28 less.

- **Updated checkout** (owner fixed 1 × 600): **DDP sea $89**, DDP air $209, DAP air $239. Still HM10-60 and no code in it. Corrected: $515.25 + $89 = **£457.05** (without the code: £500.35).
- **D-136 (owner): C5, LiMo, ordered in wave 1 (4 Jan 2027).** `bom.csv` M01–M08 and M13 moved to LiMo, one line per item (all the shipping is on M05). The 5 scripts were re-run. Wave 1 is now £1,927.74 and wave 2 £587.30. **Phase 1: £3,908.22** (was £3,915.58). The wave 1 order sheet has a LiMo section.

- **Checkout 3 (17 Nov, later):** HM12-60 in and **`10OFF` accepted** (10 % of goods, not shipping). But the 600 mm set is × 2 again and DDP sea is $129: as saved $771.65 = £583.67. With 1 × 600 it stays $604.25 = £457.05 (`bom.csv` unchanged).

**Left**
1. ~~Fix the basket~~: **checkout 4 is correct** (1 × 600, HM12-60, `10OFF`, DDP sea $89, total **$604.24**). On 4 Jan: order it with DDP sea. X and Y stub drawings to email with the order number (needs the owner's new CAD, task 09).
2. ~~Is the 10 % code accepted?~~ Yes (checkout 3).
3. The steel nut housing in the C5 set: size and bolt pattern not known (the CAD uses DSG16H). Ask LiMo or check their CAD drawing.
4. LiMo's answer to 6a (rail class, HM12-60 at 50 mm, coupling fit, VAT in DDP): record it under 6a and in `open-questions.md`.
5. After that and the owner's new CAD: X and Y screw end drawings.

**Exact next step:** wait for LiMo's 6a answer and the owner's new CAD; then draw the X and Y screw ends (ask the owner: exact lengths or 850 / 600) so they are ready for the 4 Jan order.

## 00. Session of 16 Nov 2026 (LiMo reply)

**Done**
- LiMo answered message 6 (Amy Jiang): custom end machining from our drawings; light preload, but they advise **C5 ground**; prices from the online store, shipping and dates at checkout. Recorded in `supplier-messages.md` section 6 and `open-questions.md` item 9.
- Reply **6a sent 16 Nov** (rail accuracy class, HM12-60 drilled to 50 mm and cost, D25L35 coupling inside the HM12-60, VAT in the DDP price). Waiting.
- End machining agreed in principle (task 13 notes): LiMo's standard drawing (BK12: Ø10 × 15, M12×1 × 14, Ø12 × 25; BF12: Ø10 × 11 with circlip groove), changing only the **X and Y drive stubs**: longer, Ø10 0/−0.015, one flat 1 mm deep for the pulley and KFL000 grub screws. Z fully standard.
- Owner: lengths stay **X 850 / Y 600** for now; C5 or C7 decided after the C5 price; **no drawings until LiMo answers**.
- **The owner is redoing the CAD** (task 09): the stub and overall lengths come from the new CAD, not the old numbers (X stub about 74, Y about 32 from the thread end; spare 27 / 18 mm goes on the drive stub with 850 / 600).

**Left**
1. **C5 price recorded (17 Nov, `price-check-task-16.md`):** C5 sets (screw, steel housing, C5 BK12/BF12) 850 / 600 / 350 mm = $424.71 vs $152.19 for the C7 kits. Whole LiMo order with C5 by sea: £557.54 (£464.61 if DDP includes VAT) vs £464.41 now and £348.53 LiMo C7. Owner: note the checkout shipping to SA2 (sea and air), then decide C5 or C7 (next D-number: D-136).
2. LiMo's answer to 6a: record it under 6a and in `open-questions.md`.
3. After that and the new CAD: make the X and Y screw drawings (still ask the owner: exact lengths or 850 / 600).

**Exact next step:** superseded by section 000.

## 0. Where the session of 15 Nov (late evening) stopped

**The owner's answers (D-133)**
- `assembly-steps.md` is clear to the owner as written. No simplification of the assembly for now.
- Measuring square (step 8): "choose the one that makes sense". Chosen: an **engineer's square** (300 mm, DIN 875 grade 1 or 2) with the DTI. It's quick and needs no cutting, which matters because it's done after every move.
- Earlier the same day (still current): D-128 re-square after each move; D-129 post-cure and tent stay; D-130 nothing from the Opus branch; D-131 castings keep their features; D-132 portal bolted dry on shims, no grout, no dowels.

**Done and pushed**
- **Task 04 done.** Dowel sleeves removed from `assembly.py` (base 80.3 kg, portal 37.6 kg, no clashes). Re-run: `assembly.py`, `enclosure.py`, `bench.py`, `base_cores_sketch.py`; `cast_in_features.md` regenerated. `render_views.py` and `render_steps.py` were **not** re-run (the holes were under the leg feet, so the pictures don't show them).
- `portal-relocation.md` rewritten to the bolted-dry method, one page. The old grout sketch (`relocation_sketch.py`, `portal_relocation.png`) is deleted.
- Grout piece F dropped from `eg-mix-test-plan.md`.
- `assembly-steps.md`, `open-questions.md`, `phase1-schedule.md` and `assembly.md` updated to match.
- **`docs/price-check-task-15.md`** (engineer's square X10, shim stock X11), partly done with curl. Square found: Mitutoyo 916-227, grade 1, £62.00 ex VAT (£74.40 inc) at MQS, delivery unknown. Shims: only dear ones so far (Cromwell pack £224 ex VAT, RS roll £97.80 ex VAT).

**Later the same evening (D-134)**
- Price check 15 finished by curl: square Mitutoyo 916-227 grade 1 £74.40 inc (MQS); shims Cromwell T&A steel pack 12 × 6 × 12 in, 0.025–0.38 mm, £58.19 inc. The owner finds the UK precision tools too dear and checks **AliExpress** first: the list is at the end of `price-check-task-15.md` (square, shims, **M5 × 20 grade 12.9** rail bolts, optional graded straightedge).
- Task 05: owner chose 12.9 bolts (D-134). Fallback Screwfix A2 1941T, 50 pack £5.89 inc. Not in `bom.csv` yet.

**16 Nov session (D-135)**
- Cooling loop: no radiator or fans, a 20 L bucket reservoir instead (S05 £51.77). Bench re-run (bucket at the back right, PC moved), OUT3 spare in `electrical.md` and the HAL. LinuxCNC simulator not re-run.
- AliExpress reply in `price-check-task-15.md`: square £18.19, shims under £25 (waiting), bolts Screwfix, straightedge KS Tools (price/grade missing). Not in `bom.csv` yet.
- Owner wants rails, ballscrews and accessories from one seller: `docs/motion-parts-one-seller.txt`.

**Task 21 done (15 Nov 2026):** owner gets a LiMo quote (draft: `supplier-messages.md` section 6), including whether the HM12-60 (49.5 mm holes) fits the NEMA 24. limobearing.com blocks curl (403); from the owner's saved page, LiMo DFU1605 C7 kits (BKBF12 + housing) 900/600/400 = $152.19, £200.77–237.07 all-in vs £229.01 (shipping band unknown). Whole LiMo order (screws, rails, HM12-60, coupling) $284.98 after 5 %: £348.53 by sea, £412–467 by air, vs £464.41 now. HL Motion has no DFU1605 (SFU sold out), no pulleys, belts or KFL000; rails £108.83 inc VAT + unknown shipping vs £207.37. Results and draft message in `docs/price-check-task-16.md`. Owner decides; `bom.csv` unchanged.

**Open, in order**
1. **Owner's AliExpress reply** → add X10, X11 and the new X03 (and X05 if swapped) to `bom.csv`, re-run the 4 BOM scripts, update the wave total in `phase1-schedule.md`. That finishes task 05.
2. Task 13: drafts ready, now 5 (section 5 is new: EC Fibreglass, Ampreg delivery to SA2 and shelf life); the owner sends them and the answers go under each message and in `open-questions.md`. Task 15 done: `docs/wave1-order-sheet.md`, generated by `tools/gen_wave1_sheet.py` (one table per vendor, open checks per line, total £1,470.69 = schedule).
3. Task 09 (owner's Fusion pass), then 10, 11 (mould drawings).
4. **Every open task now waits for the owner** (AliExpress reply, the 5 messages, the Fusion pass). Task 14 waits for the Z mount seller's drawing (message 4). Task 17 (tidy the old casting notes) no longer waits: 03 and 06 are on hold (D-131), so a session can do it.

**Warnings for the next session**
- **Ask before deciding** (Q&A tool). Keep answers, documents and procedures short. No grout, glue or other half-measures in joints: either bolted or bonded.
- **Price checks: curl first** (the owner asked: the browser uses many tokens). The notes in `price-check-task-15.md` say which sites curl can read. Do not spoof browser headers to get past a bot block (RS, Amazon): use the browser with one small `get_page_text` instead.
- **Python on Windows:** set `PYTHONUTF8=1` before running the CAD scripts, or `enclosure.py` stops with a `UnicodeEncodeError`.
- **Do not merge `claude/awesome-ramanujan-by9kds`** (old design, clashing D-numbers).
- The CAD still has the 2 × Ø40 portal cores and the ATC insert (both agreed to stay for now, D-131).
- **Git on the owner's PC has no identity set.** Commit with `git -c user.name=Claude -c user.email=noreply@anthropic.com commit ...`; do not change their git config.
- Sections 1–9 are background and partly older; where they disagree, section 0, `decisions.md` and the task files win. Ignore the grout and dowel text in sections 2 and 6.

## 1. What the project is
A DIY 3-axis **fixed-gantry, moving-table** CNC mill with a **cast epoxy-granite (EG) frame**, **LinuxCNC + Mesa 7I76EU**, closed-loop NEMA 24 steppers, and (Phase 2) a **Jianken ISO20 ATC spindle** with an 8-pocket ferris-wheel tool changer. Inspiration: Bootstrap Bill. The owner is in **Swansea, UK**, builds in a **shed**, and must later move it into an **upstairs flat**: pieces ≤ about 40 kg (the base is a 2-person lift).

## 2. Current design (full assembly, D-102 … D-127)
The detailed design now lives in **`cad/v2/assembly.py`** (parametric CadQuery, vendor STEP models swapped in) → `cad/v2/out/assembly/`. Read **`docs/assembly.md`** first; `cad/v2/out/assembly/cast_in_features.md` lists every cast-in feature.

- **Work area 400 × 250, Z 150.** Travel X 570 (incl. reach to the ATC wheel) / Y 250 / Z 150. Table 460 × 330 × 25 (6082). Spindle axis at Y −65 (175 mm in front of the beam face).
- **Castings (2):**
  - **Base:** T-shape, spine **340** × 725, rear cross-piece 640 × 230, 110 high, 45° tapers 100 × 100 at the T-junction. **80.2 kg**. Sits on 3 steel pads on the bench (D-119). Cast upside down (top face on the mould floor = jig).
  - **Portal:** 800 wide, beam **150** × 130, legs 70 × 130, 375 tall, 45° haunches 60 × 60 at the leg/beam corners, 2 × Ø40 PVC cores in the beam with every wall ≥ 20 mm (D-114). **37.6 kg**. Cast lying on its front (rail) face; the back is the open pour face (so no leg flare, D-113).
  - Joint: 2 × M12 rod per leg through cast tubes into **40 × 20** tapped bars in the base (D-116), grouted; no dowels, re-squared after each move (D-128).
  - Inserts: steel flat bar under the rails (40 × 10 for Y, 25 × 10 for X), tapped M5, 5 mm under a levelling-pour recess that is open to the casting edges (D-115).
  - **Resin (D-117, D-122):** Gurit Ampreg 30 + 3X Slow, one 22.68 kg kit, for castings, rail seats and grout; cure at 18 °C or more, post-cure 16 h at 50 °C (Tg 74 °C).
  - **Compaction (D-123):** hand tamping in layers; a vibration motor only if the test bricks show voids.
- **Motion:**
  - HGR20 rails: X 2 × 800, **100 apart** on the beam face; Y 2 × 500, 280 apart; Z 2 × 350, 100 apart on 15 mm risers on a tall saddle.
  - Ballscrews DFU1605: needed overall X 823 / Y 582, so buy **X 850 / Y 600 / Z 350**.
  - BK12/BF12 supports; DSG16H nut housings; X housing on a 25 mm spacer in a 45 mm deep X channel.
- **Drives:** X and Y **folded with 1:1 HTD-5M belts** (Y motor alongside the spine under the table; X motor on the beam top with an outboard KFL000 bearing). **Z direct** on top (motor with brake). Motor hole spacing is **50 mm**, not 47.1.
- **Plates:** saddle 180 × 400 × 20, Z plate 140 × 200 × 20, plus spacer, risers and motor plates.
- **Spindle (Phase 1):** G-Penny 2.2 kW ER20 water-cooled kit (Huanyang VFD on **USB-RS485 + hy_vfd**). DIY cooling loop.
- **Enclosure (Phase 2):** 12 mm MDF, sized from the assembly: **932 × 836 × 898** outside. `cad/v2/enclosure.py`.
- **Bench:** owner-built knock-down timber bench, top 1000 × 1000 at 785 mm, joists under the spine edges, cabinet + cooling loop inside. `cad/v2/bench.py` → `cad/v2/out/bench_cutlist.md`.
- **Electrics / control:** `docs/electrical.md` (Z brake hardwired through the safety relay, D-93), `linuxcnc/type0/` + `docs/linuxcnc.md` (simulator-tested 23/23).
- **3D printing:** owner has 3 × Bambu P1S; printed parts in **PETG** (`docs/printed-parts.md`, `cad/v2/printed_parts.py`).

## 3. Money and phases
| Phase | Scope | Priced | Budget |
|---|---|---|---|
| 1 | Working mill, manual ER20 tool changes | **£3,908.22**, every line priced (price checks 12–15 applied, D-126; LiMo C5, D-136). £282 under the budget; not yet in it: delivery for the Ampreg kit and the GCL quartz. M13 (Z motor mount) is provisional | £4,200 (D-127) |
| 2 | ATC spindle + holders, air, mist, enclosure, tool wheel | about £1,400 (not re-checked) | not set |

- Source of truth: **`docs/bom.csv`**. After editing it, regenerate everything: `python tools/gen_bom_md.py`, `python tools/gen_phase1_xlsx.py`, `python tools/gen_phase1_cost.py`, `python tools/build_open_links.py`, `python tools/gen_wave1_sheet.py`.
- Order waves (`docs/phase1-schedule.md`): **1** (4 Jan) electrics, motors, spindle kit, cooling loop; **2** (15 Feb) bench, moulds, local items and the **motion parts** (D-103); **3** (1 Mar) casting materials; **4** (29 Mar) aluminium plates, collets.

## 4. Schedule
4 Jan → 22 Jul 2027, about 5 h/week. Done = the machine moves under LinuxCNC.
- **Before Jan:** CAD assembly refined by the owner in Fusion.
- **Jan–Feb:** electrics bench-tested indoors.
- **Early March:** spindle kit bench-tested.
- **March:** moulds, then test bricks.
- **April–May:** castings at 17–23 °C, 7-day cure, in an insulated tent with a thermostat heater.
- **June:** assembly.
- **July:** wiring and LinuxCNC on the machine.

## 6. Tasks
1. ~~Electrical design~~: done (`docs/electrical.md`, D-91, D-93).
2. ~~LinuxCNC config~~: done (`linuxcnc/type0/`, `docs/linuxcnc.md`, D-92).
3. ~~Timber bench~~: done and priced (`cad/v2/out/bench_cutlist.md`, D-97, D-99).
4. **Full CAD assembly: first version done** (D-102 … D-116, vendor models in, no clashes at 3 positions; review changes D-114 … D-116 applied). **Waiting for:**
   - the owner's Fusion pass (brackets, plates, sensor mounts, VERIFY list in `docs/assembly.md`) and the returned STEP. Put it in the repo, e.g. `cad/v2/in/`, and feed changes back into `assembly.py`;
   - the M13 seller's drawing (or make the mount from plate).
5. **Mould drawings** (blocked by 4): from the final assembly and `cast_in_features.md`. Cover:
   - panels and the jig-bolt pattern for the insert bars;
   - channels, sleeves, cores and their suspension;
   - the 3-piece wedge plug for the portal opening;
   - haunch and taper blocks, lifting points;
   - the vibration-table deck;
   - printed mould helpers (F19).
6. **EG mix design + test-brick plan: first draft done** (`docs/eg-mix-test-plan.md`, `docs/curing-heat.md` rewritten for Ampreg 30, D-124). Owner to review the pass marks, quantities and kit list. Covers:
   - Ampreg 30 + 3X Slow (D-122), hand-tamped in layers (D-123), GCL quartz 2–5, H&B sand 0–1, whiting; epoxy at 10 / 11 / 12 / 13%;
   - the review's tests (`review-eg-design-report.md` section 4): cut test beam section with the real cores, 3 release methods, packing test with and without GCL 1–3 mm, joint-bar pull test, 500 mm rail-seat test strip, creep and stiffness prisms;
   - a full-thickness heat brick with a centre probe;
   - curing-heat.md rewritten for Ampreg 30 (18 °C minimum, post-cure 16 h at 50 °C);
   - add a heater and thermostat to the BOM.

**In progress / proposals:**
- **Phase 1 simplification (owner request, 15 Nov):** castings and layout as simple and low-risk as possible. Two options in `docs/simplification-options.md`; waiting for the owner. Do not add features to the castings.
- **Portal relocation** (`docs/portal-relocation.md`): decided, bolted dry on shims (D-132, D-133).
- **Opus branch `claude/awesome-ramanujan-by9kds`: do not merge.** It forked from the 8 Nov state and redid tasks 2–5 on the old design with clashing D-numbers. This branch is the truth (owner, 15 Nov). Useful there: `cad/v2/moulds.py` as a starting point for the mould drawings.
- **Rail bolts must be M5 × 20**, not M5 × 16, because of the 5 mm resin seat (open question 4a).
- **Base PVC cores (not adopted yet):** 5 × Ø50 at Z −65, saving about 9.6 kg; sketch in `cad/v2/out/base_cores_plan.png`, `base_cores_sections.png` (`cad/v2/base_cores_sketch.py`). Suspension: an M8 rod through each capped core, fixed in the mould walls at core height, plus mid-span wire hold-downs from a batten; the rods are cut flush and sealed afterwards (they don't reinforce, D-120). The review found the layout sound (15 mm under the BK/BF plates). Owner to decide (maybe after the FEA, D-81).
- **EG design review: done** (`docs/review-eg-design-report.md`). The owner's decisions on it are D-114 … D-123 (smaller cores, open 5 mm rail-seat recesses, 20 mm joint bars, Ampreg 30 with post-cure, insert preparation, 3-point base support, hand tamping first, doc fixes). Not acted on yet: the review's tests (they go in task 6) and its lower-severity notes (gap grading fallback GCL 1–3 mm, mould deck).

Then: rail-seat levelling and assembly procedures, Phase 2 detailing (ATC wheel, enclosure fittings).

## 7. Open questions
`docs/open-questions.md`, in priority order with who answers each. The most urgent:
1. The Ampreg and GCL delivery costs (budget now £4,200, D-127).
2. Ballscrew "Guide Length" and end machining (message drafted in `docs/supplier-messages.md`).
3. Owner's Fusion pass.
4. Safety relay terminal names.
5. AliExpress basket clean-up before wave 1.

