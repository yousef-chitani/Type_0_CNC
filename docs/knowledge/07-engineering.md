# 07 Engineering studies and outside feedback: what matters for V6 and was not acted on

Reader: Claude subagent, area `docs/` engineering studies. Read-only; nothing in the repo changed. File:line pointers are to `D:/Repos/Type_0_CNC/docs/` unless stated. "V6 today" = what I checked in decisions.md, bom.csv, NEXT_PROMPT, the plans and specs. I could not open Fusion, so geometry is from the docs.

Most of the studies in this area (V1 to V4) were written for the cast tub, the fixed gantry or the V3 moving gantry. Where a number does not transfer to V6, I say so.

---

## 1. The +/-0.02 target has never been shown reachable on V6, and the only error budget is V3's, which used about 15 of 20 um before the rollers

**What.** The only stiffness sums for a moving gantry are for `Type_0_v3`: beam 0.9 um bending and about 3 um twist at 200 N, Z plate up to 10.9 um, total about 15 um at the top of Z "against 20", leaving about 5 um for rollers, screws in walls, blocks and clamp, all "not calculated". V5 wrote "+/-0.02 in steel on a stock PrintNC is not shown anywhere in the repo" and called it the biggest risk. V6 went back to the PrintNC layout (rails top and bottom of SHS 120x120x8) and nothing was added since.

**Evidence.**
- `machine-assessment.md:26-34` (section 3: "the parts that were calculated add up to about 15 um at the worst corner (top of Z), against 20 ... This is the weakest part of the case").
- `superpowers/specs/2026-11-26-v5-printnc-design.md` "Biggest risks": "+/-0.02 on a PrintNC is not shown anywhere in the repo".
- `v5-idea-matrix.md` "Things to check": moving gantry scores 3 on accuracy against V4's 5.
- `design-issues.md:6` item A1: "Stiffness budget is nearly used up".
- `spec-gaps.md` "Not checkable from the model: needs the mapping run on the built machine".
- **Beam alone, with V6's own levers (my arithmetic, inference).** Geometry from the repo: beam `XGantry` Y 556.5..676.5, Z 310..430 (`handover-archive.md:148`), so centre Y 616.5, Z 370; spindle axis Y 441.47 (fixes plan, same pose), so lever in front of the beam centre dy = 616.5 - 441.47 = 175; lowest nose Z 194.1 (D-398), so the nose is 370 - 194.1 = 176 below the beam centre (about 226 with a 50 mm tool, V3's assumption). Span about 730 (Y roller X -405..-325 and +325..+405, rail centres about +/-365). Section as `tools/v5_beam.py` (radii): I 6.77e6, J 11.56e6 mm^4; steel E 205 GPa, G 79 GPa; simply supported span, twist held at both ends: k = 4GJ/L = 5.0e9 N mm/rad. 200 N: Y force at lever 176: bending 200 x 730^3 / (48 x 205e3 x 6.77e6) = 1.17 um, twist 200 x 176^2 / 5.0e9 = 1.24 um, total 2.4 um (3.2 um at lever 226). Z force at dy 175: 1.17 + 1.22 = 2.4 um. This agrees with the V3 hand sum (0.9 + about 3). The V5 script row for this tube (0.5 / 2.0 / 1.9 um per 100 N) used V5's front-face levers and is not V6 geometry, so I do not use it. **Result: the beam is a small term, about 2.4 to 3.2 um of the 20; the budget is decided by the parts nobody calculated** (Z plate, rollers, joints, blocks, clamp, class C rails).
- The rail class alone is about the whole budget: HIWIN class C running parallelism (block to rail) is 17 um for rails 300-500, 20 um for 500-700, 22 um for 700-900, class H 12 / 13 / 15 (`v5-rail-seats.md:20-22`, HIWIN Table 3.14, source says so). X and Y rails are 625 long, so 20 um each in class C.
- The finished-machine tests the budget would be checked against (stiffness with a known weight and dial gauge, backlash, repeat homing, square and straight over full travel) are listed in `cnc-course-review.md:35` as missing from `linuxcnc.md`; temperature drift is already covered by `cnc-course-review.md` finding 7, not repeated here.

**V6 today.** No V6 error budget anywhere. Searched `stiff|deflect|um` in decisions.md D-383..D-452, `docs/tasks/README.md`, `.claude/TASKS.md`, the two V6 plans and the mod-x-roller spec. The only V6 stiffness line is the section ratio for the X roller (finding 3). Class C is "ZA, class C" (brief); LiMo reply 6a said Class H is available at about +10 % (`open-questions.md` item 9, reply 6a, "class of the listed sets not stated; Class H not chosen"), never decided for V6.

**Do.** Before the order, write one page (the beam is a small term; the sum is decided by the uncalculated parts): tool movement per 200 N in X, Y, Z for V6's own geometry with these terms: beam, Z plate (finding 2), both rollers (finding 3), joints (finding 4), blocks, plus rail running error from class C against H. Re-use `tools/v5_beam.py` and `tools/z_plate_stiffness.py` with V6 inputs. Then decide class H on X and Y with that page in hand. Also tell the owner honestly that +/-0.02 is a target to be measured (D-10 mapping run), not a proven spec.

**Cost/effort.** About one session of Python; class H about 10 % on the X/Y rail line (not priced; ask LiMo).
**Before 4 Jan order?** Yes for the rail class (it is bought in wave 1, D-136). The budget page can be done first.
**Confidence.** Facts verified; the V6 span and the 10 % are source or inference as marked.

---

## 2. The Z plate check (D-202) was for a 20 mm 6082 plate; V6 buys a 12 mm 6061 plate on smaller HGR15 rails

**What.** `z-plate-stiffness.md` kept "6082 x 20" because it moved the tool 3.5 to 10.9 um in Y at 200 N at the top of Z (2.2 um or less low down). V6's Z plate is `M12_2Z_ZPlate 125x350x12` and PrintNC's Z plate is 12 thick. Z rails are HGR15 x 350 with 1204 screw, not HGR20 / DFU1605.

**Evidence.**
- `z-plate-stiffness.md` table: 6082 x 20: Y 3.5 to 10.9 um at nose 250 (200 N, V3 geometry). Same table: steel x 12 gives 4.2 to 12.1 um. A 12 mm 6061 plate is the steel x 12 row times the modulus ratio 205/70 = 2.9, so about 4.2 x 2.9 = 12 to 12.1 x 2.9 = 35 um (crude: V3 plate size, V3 HGR20 rails and risers, and the plate is not pure bending, so rails and risers add stiffness; treat as an order of magnitude, my inference). Even the low end is over half the 20 um budget at the top of Z.
- BOM M12 (`bom.csv:31`): "M12_2Z_ZPlate 125x350x12 (£32.92)" in the 6061-T6 pack. `z-axis-assessment.md` table: PrintNC fixed plate 12, moving plate 12; D-184: "6082 in Phase 1".
- `superpowers/specs/2026-12-10-mod-x-roller-design.md`: "`2Z 350mm ZPlate` (X -297.5..-172.5, Y 536.5..548.5, Z 274..624)": 12 thick.

**V6 today.** The Z plate is a non-goal of the X-roller task ("The Z plate stays", same file). No V6 plate calc found.

**Do.** Re-run `tools/z_plate_stiffness.py` with plate 12 mm 6061, HGR15 spacing and block pitch, and the real spindle overhang (nose 29 to 249). If the top-of-Z figure is more than a few um, change the plate to 20 mm before the M12 order. The price difference is a quote on the same JLCCNC page.

**Cost/effort.** Half a session; plate price rise unknown (do not guess).
**Before 4 Jan order?** Yes (M12 is ordered only after Task 6, but the plate thickness is a quote input).
**Confidence.** Facts verified; the scaled figure is my inference.

---

## 3. The V6 box rollers lose a lot of stiffness on paper; no tool-level figure and no joint estimate exist

**What.** The 5-plate X roller has "torsion GJ 0.023 x the old RHS, vertical bending 0.47 x, horizontal 1.03 x" (section only), and the front wall is held against pull-off by only 4 x M4 into its ends. The owner was told a lid "closes it (owner's call)"; the printed lid is PETG and "not structural" (D-431). For the Y roller (D-425) no stiffness figure at all was found. Nobody has estimated the beam-to-roller or Z-plate-to-roller joints.

**Evidence.**
- `superpowers/specs/2026-12-10-mod-x-roller-design.md` "Builder decisions (77th session)": the ratios and "Pull-off ... The section stiffness figures do not cover that joint."
- D-431 (decisions.md:472): lid is PETG, "Not structural".
- D-425 (decisions.md:466): "1 rigid shear-keyed 6061-T6 box", no number.
- V4 precedent that a soft joint doubles nose compliance: `feedback-discord-2026-11-25.md` joint sweep: both joints rigid 1.6 um per 100 N in X, likely joints (1e9 N mm/rad) 3.0 um (table) and 3.7 (wheel); "That joint is the likely real weak point". Tool: `tools/v4_joint_sweep.py`.
- `v5-model.md:91`: "the beam-to-roller joint is not modelled".

**V6 today.** Beam to Y roller: 8 x M6x16 Front/Back into the 8 mm SHS wall (D-425). Z plate to X roller: 6 x M6 (D-430). Neither joint has a stiffness estimate.

**Do.** (a) Put the roller sections into the finding-1 sum as um at the tool, not as ratios. (b) Take the 0.023x torsion ratio seriously: ask whether a 6th 6061 plate (closed top) or a stiffer lid fits the JLCCNC special deal. (c) Estimate the two bolt-group joints with the `v4_joint_sweep` method (rotation spring, range 1e9 to 1e10 N mm/rad) to see the spread.

**Cost/effort.** One session of Python; a 6th plate is a few pounds if it fits the deal (not priced).
**Before 4 Jan order?** Yes: M17/M18 plates are not yet quoted, so a thicker or closed design costs nothing in rework now.
**Confidence.** Source says so; V4 numbers are V4 geometry, used only to show the size of the effect.

---

## 4. The 6 mm steel plate bonded to the EG: bow, thermal drift, air traps, plate flatness (no test exists)

**What.** The base is EG (44 kg) cast with a 6 mm hot-rolled plate 810 x 710 on 12 x M8 studs (D-383, BOM G16), and the Y frame tubes, so the Y rails, sit on that plate (D-393). Every test that would show shrink-bow, expansion mismatch or bond quality was dropped (D-160), and the old warnings about flat inserts and air traps have no V6 counterpart.

**Evidence.**
- D-383 (decisions.md:424), D-393, BOM G16 (`bom.csv:105`): plate "810x710 mm cut to size", 6 mm HR mild steel, Express Metals, collect only.
- D-160 (decisions.md:188): "no heat brick or pull test, no stiffness prisms, no expansion test (supersedes D-149)".
- `beam-assessment.md` bow table: a stiff steel bar cast in EG bows 80 um (600 mm) to 175 um (890 mm) from 0.3 mm/m shrinkage alone; "D-115 already expects cast-in bars to bow 0.1-0.3 mm"; DaBit's strips bowed 0.12 to 0.3 mm (`review-eg-design-report.md`, row 9).
- Expansion: steel 12e-6, mineral casting 12 to 16e-6, "our 11-12 % hand mix ... unmeasured" (`beam-assessment.md`, thermal table). Neat Ampreg shrinkage 1.64 % (`epoxy-options.md`).
- Air traps under flat inserts: `review-eg-design-report.md` row 5 (medium): "Drill 6-8 mm vent holes through the joint bars and support plates ... a resin-rich fine mix". D-118 applied this to the V2 bars; I found no vent holes on the V6 plate (grepped "vent hole", "bleed" in decisions and BOM: only D-116, D-118).
- My calculation (my inference, Timoshenko bimetal): steel 6 mm, E 205 GPa, bonded to 30 mm EG, E 25 GPa (the project pass mark; 14 GPa gives the same within 4 %), length 710. Bow = kappa L^2 / 8 gives 0.75 mm at 0.3 mm/m differential strain, 0.15 mm at 6e-5 (a 30 K swing at a mismatch of 2e-6 per K, such as cooling from the 50 C post-cure), and 0.04 mm for a 5 K room swing at 3e-6 per K mismatch. The stiff YFrame tubes and the studs will reduce the bow by locking stress in instead. The point is that the size of these effects is the same as, or larger than, the 0.02 mm target, and the plate is the datum for both Y rails.
- Plate flatness: HR plate is not specified flat anywhere. The rail height difference allowed across the Y rails is S1 = 1.7e-4 x 730 = 0.124 mm (ZA, K 1.7e-4, `v5-rail-seats.md:16`; the V5 pass mark across was 0.05 mm, D-371).

**V6 today.** F10/F12 pour method (melamine, wax, tape, hand-tamped lean mix, bricks A1 to A4 judged on surface and voids). Nothing on plate flatness, plate-to-EG bond, bow, or venting.

**Do.** (1) Drill 6 to 8 mm vent holes through the plate, in a grid, before the pour, and pack a resin-rich fine mix under it. (2) Before ordering the plate, ask Express Metals for a flatness figure, or consider whether a thicker plate or a ground/cold-rolled plate is possible (they sell "hollow sections and flat bar only as full bars", NEXT_PROMPT, so only HR plate; ask). (3) Make one extra small piece (the plate offcut with two studs on a 200 x 200 brick of the same mix), measure bow with a straightedge and feeler gauge before and after the post-cure and a 24 h warm-to-cool swing. (4) Write down whether the Y tubes are bolted to the plate before or after the pour; bolting afterwards avoids locking stress.

**Cost/effort.** Offcut and about 2 kg of mix; one session of planning.
**Before 4 Jan order?** Plate spec: yes (G16 plate choice). The test: no, it is a March job with the bricks.
**Confidence.** Facts verified; the bow numbers are my inference with assumed E and shrinkage.

---

## 5. The EG mix as bought is not the mix the tests were written for

**What.** The test plan and "blend P1" assume quartz 2 to 5 mm and whiting d50 9 um, d98 110 um, limited to about 8 to 10 % because fines raise the resin demand. On 8 Dec the BOM swapped both for cheaper Amazon items with different specs, and no document re-checks the blend. The resin pack has a margin of about 0.4 kg.

**Evidence.**
- F03 (`bom.csv:4`): "IWE 1-3 mm Filter Gravel" (2 x 25 kg, £50); `eg-mix-test-plan.md:15` lists 1-3 mm only as the fallback "if the packing test wants it", and D-160 removed the packing test.
- F06 (`bom.csv:6`): "Elixir Gardens 25 kg Calcium Carbonate Limestone Powder", particle size not given. `aggregates.md` "Whiting datasheet": d50 9 um, 4 % retained on 53 um, oil absorption 17 g/100 g, limit 8 to 10 % of the aggregate.
- `aggregates.md`: "Everything must be clean (no clay or silt) and completely dry"; weigh before and after oven drying.
- F01 (`bom.csv:2-3`): 7.18 kg binder; "covers blend P1 at up to 13 %: 6.78 kg at 13 %". Margin 7.18 - 6.78 = 0.40 kg (5.9 %). The bricks A1 to A4 are fixed at 10, 11, 12, 13 % and take about 1.1 kg of binder in all (`eg-mix-test-plan.md` section 7), so scale the base only. Base at 13 %: 19.66 L x 2.24 kg/L (table, `eg-mix-test-plan.md:31-37`) x 0.13 = 5.73 kg, plus 1.1 = 6.83 kg, matching the BOM's 6.78. Void-free density falls about 0.027 kg/L per percent (2.32 to 2.24 over 10 to 13 %), so extrapolated: 14 %: 19.66 x 2.215 x 0.14 = 6.10 + 1.1 = 7.20 kg, which is the whole 7.18 kg kit (nothing spare); 15 %: 19.66 x 2.19 x 0.15 = 6.46 + 1.1 = 7.56 kg, 0.38 kg short (extrapolated density, my inference). (`aggregates.md`: "1-2 mm gap is acceptable ... if the bricks show epoxy demand is too high, add GCL 1-3 mm".)
- NEXT_PROMPT "Already known": "EG blend P1 ...: Bag counts in F03/F04/F06 are right." They are right for P1 as written, but P1 says 2-5.

**V6 today.** Bricks are A1 to A4 at 10, 11, 12, 13 % in schedule weeks 12-13 (22 Mar to 4 Apr, `phase1-schedule.md:17`).

**Do.** Make the bricks from the bought bags, not from the plan's materials. Add to the pass marks: dry check by weighing before and after oven drying for the gravel and the powder, and a look at the powder under a sieve (53 um). If the leanest passing level is 14 % or more, there is no spare binder (and none for the seal coat of finding 8): order another 1.26 kg pack (F01 already uses two) before the base pour. Also note: with 1-3 mm the stone is finer, so it packs against the plate and the 30 mm floor easily, but resin demand rises.

**Cost/effort.** Nothing extra; one 1.26 kg pack if needed (priced in F01).
**Before 4 Jan order?** No (bricks are March), but the bags are already priced.
**Confidence.** Verified (BOM text); the demand effect is source says so (test plan and review).

---

## 6. The cure plan in the BOM is no longer the cure plan in the decisions

**What.** D-124 and `curing-heat.md` say: 50 mm foil-faced PIR tent, 500 W to 1 kW low-surface-temperature heater, 48 h or more at 18 C or more, then ramp 10 C per hour to 50 C, hold 16 h, cool in the closed tent, demould at room temperature, run the tent empty once first, smoke alarm, RCD. On 9 Dec the BOM replaced the tent with owner foil-backed cardboard and the heater with a 500 W oil-filled radiator, for "the single 24-hour EG post-cure". No decision records this.

**Evidence.** D-124 (decisions.md:147); `curing-heat.md` "The tent and heater" ("Use 50 mm foil-faced PIR board ... not polystyrene ... holding 50 C takes about 150-200 W ... a 500 W heater is enough"); BOM F22, F23 (`bom.csv:14-15`); `curing-heat.md` table: base heats itself by +9 C to +28 C, "limit with no heat loss +58 C"; "Below 18 C the cure stalls and the surface can blush".

**V6 today.** F22/F23 exist; no D-number. The 150-200 W hold figure was for PIR; cardboard loses more heat, so the radiator will cycle harder, and cardboard near a heater is a fire question (my opinion). `phase1-schedule.md:19` still shows pours in April, the cold shed month.

**Do.** Record the change as a decision, or keep the PIR (£45, saved on 9 Dec). Run the empty-tent test with the probe at 50 C for 16 h and log power use before the pour; keep the plan's smoke alarm and RCD. Keep the "48 h or more at 18 C or more" step: "single 24 hour" cannot be the whole cure.

**Cost/effort.** £0 to £45.
**Before 4 Jan order?** No.
**Confidence.** Verified text; the fire comment is opinion.

---

## 7. Demoulding an upside-down casting with a drain former, plinth pockets and a plate on top: the old warnings were not carried over

**What.** The V2 moulds doc has hard-won rules: EG shrinks onto anything inside it ("the beam and legs shrink onto it on three sides, so a one-piece block would be very hard to get out"; three-piece wedge plug with 2 degree draft); remove jig bolts through the floor first; no silicone sprays; let it cool before demoulding; hoist and straps because there are no lifting points (D-159). V6 has a Ø50 drain former at (0, 660), 60 mm plinth pockets, ATC rail strips and a sloped floor in a table-saw mould (F10: 22 straight-cut boards). Nothing in the V6 notes says how they come out.

**Evidence.** `eg-moulds.md` "Building the moulds", "Pour and demould sequence", "Risks"; D-159; D-197 ("No draft: the mould is destroyed at demoulding", V3). D-383 text "no undercuts". BOM F10 "22-board straight-cut table-saw pouring mould" (joints not stated). No hoist line in the BOM (grep "hoist" found no BOM row).

**V6 today.** Mass to move: EG about 44 kg + plate 0.81 x 0.71 x 0.006 x 7850 = 27.1 kg (my arithmetic) = about 71 kg, plus the Y tubes if fitted.

**Do.** Decide how the Ø50 drain former comes out (tapered, split, or a PVC pipe left in as the drain); fillet or taper the plinth pockets; screws only, no glue (that rule is in `eg-moulds.md` "Building the moulds"; the BOM row F10 only lists the boards, so the V6 mould's joint method is not written down); plan the lift: the plate is steel, so tapped holes for eyebolts in the plate (outside the EG footprint) give a lifting point that does not need to be cast in. Confirm the owner has a hoist, since none is on the BOM.

**Cost/effort.** Small; eyebolts a few pounds.
**Before 4 Jan order?** No.
**Confidence.** Source says so; the V6 application is my inference.

---

## 8. Coolant on hand-tamped EG: sealing, and the tub seal relies on silicone sticking to a wax-cast face; the two coolant-containment decisions contradict each other

**What.** (a) A lean hand-tamped mix "like damp sand" is porous. The test pass marks accept voids up to 2 mm and about 5 small ones per 100 x 100 face. Nothing seals the EG floor against flood coolant. (b) D-399 makes the silicone seam between the splash tub (D-398 PC; the BOM N02 now buys 5 mm foam PVC) and the EG floor the only coolant catchment ("separate drip pan dropped"). That seam sits on a face cast against carnauba wax and tape (F12) and the repo itself says wax and release leave a surface later pours will not bond to. (c) D-397's reason for the pan was "without relying on sealing the EG-to-YFrame seam"; D-399 reversed that.

**Evidence.** `eg-mix-test-plan.md` section 6 pass marks, and section 4: "At 10-12 % it looks like damp sand"; `eg-moulds.md`: "No silicone sprays: later pours will not bond"; D-120 / `eg-moulds.md`: before second pours "wash the surface with water, abrade and clean first"; BOM F12 (Simoniz Original Carnauba Car Wax, composition not checked); D-397 vs D-399 (decisions.md:438, 440); `review-eg-design-report.md` row 14 (amine blush: "a waxy film a day or two later" must be sanded off).

**V6 today.** Nothing found on sealing or surface prep for the silicone seam (searched "porous", "seal the EG", "gel coat").

**Do.** After the post-cure: wash, abrade (P80) and degrease the floor where the tub's silicone goes (and the troughs); brush a thin neat Ampreg seal coat over the floor and troughs (this draws on the same F01 margin of 0.40 kg as finding 5, which is gone if the bricks pick 14 % or more; coat mass not estimated here, buy the third pack in that case). Soak one brick in water for a week and weigh it. Reconsider a cheap under-machine tray or at least a lip on the bench top, since D-399 puts the only barrier between flood coolant and the drawers and electronics on a silicone joint.

**Cost/effort.** Resin from the F01 margin or one extra pack (finding 5); a tray is a few pounds (not priced).
**Before 4 Jan order?** No.
**Confidence.** Source says so (docs); porosity is my inference from the doc's own description of the mix.

---

## 9. Drainage slope has no source behind it, and the repo gives two descriptions of it

**What.** D-397 says 1 to 2 % front-to-back; the task README says "1.8 % sloped side troughs"; D-398 gives tub heights Z 122 down to 110 on the sides (12 mm over about 710 mm = 1.7 %, my arithmetic). No document gives a reason that this slope clears swarf and water, or says how it is made from straight-cut melamine boards. Review says wooden moulds give about +/-0.5 mm (`review-eg-design-report.md` row 11 quoting the CNCZone thread).

**Evidence.** decisions.md:438-439; `tasks/README.md:14`; `requirements.md:23`. Nothing in `docs/` justifies 1 to 2 % (grep "slope", "drain" in all the engineering docs found only the V6 decisions).

**V6 today.** Slope is a decision, not a tested result. My opinion (not from a source in the repo): flood-coolant beds with swarf usually use steeper falls and a flush nozzle, because chips sit on shallow slopes; I did not find a repo source either way.

**Do.** Pour water and a handful of swarf on the first real surface before the tub goes on; if chips sit, a flush line (the pump already exists, S10) is cheaper than re-casting. Decide whether the slope is front-to-back or side troughs in one place.

**Cost/effort.** Nil.
**Before 4 Jan order?** No.
**Confidence.** Fact on inconsistency verified; adequacy of slope unknown.

---

## 10. The 3-pad base support lesson was dropped; V6 sits the plate flat on a 4-foot ply bench

**What.** The EG review recommended 3 pads under the base so the bench cannot twist the rails (D-119). D-399 dropped the pads: "the 6 mm steel bottom plate sits directly on the bench top", on 2 x 18 mm ply on 4 levelling feet (T02), with joists under the Y tubes (D-402). The rail allowance across the two Y rails is S1 = 1.7e-4 x 730 = 0.124 mm (ZA), and the repo's own pass mark is 0.05 mm (D-371).

**Evidence.** `review-eg-design-report.md` row 8 ("Put 3 levelling pads ... The bench then cannot twist the rails"); D-119; D-399; D-402; `v6-bench-cutlist.md:7` ("4 x T02 M10 levelling feet").

**V6 today.** Four feet, no three-point rule. The plate/EG slab is stiff in twist but not as stiff as the allowance needs against a ply top with 4 feet (my inference).

**Do.** At first assembly measure the across-twist of the two Y rails with a level and bar (the method is in `v5-rail-seats.md` step 12), and shim at the feet, or use three support points under the plate.

**Cost/effort.** 0.
**Before 4 Jan order?** No.
**Confidence.** Source says so (review); fit to V6 is my inference.

---

## 11. Vibration and damping: no V6 figure, the beam-fill decision was never made for V6, and EG's role is not stated

**What.** V6 has a hollow SHS 120x120x8 beam. "Hollow beam rings" was a reason for leaving V3 (D-305). V4 filled it with EG (D-310), V5's matrix found dry sand 87 against no fill 86 (a tie, "close and cheap to change"), and V6 has no fill decision. There is no resonance or tap-test figure for any V6 part. D-315 said EG "is not structural, mass and damping only" for V4; V6's D-383 gives no such statement, so it is unclear what the 44 kg of EG is for in accuracy terms.

**Evidence.** D-305 (decisions.md:336); D-310 (341); `v5-idea-matrix.md` group J; `v4-frame-options.md` beam damping table (D3 dry sand +15.3 kg for the 890 beam, "damps by friction; no stiffness"; D1 full EG "Damping is the real gain"); `beam-assessment.md` ("Y resonance frequency falls by about 20 %" for a +58 % moving mass); `feedback-discord-2026-11-25.md` ("a tap test on the built frame would settle it").

**V6 today.** BOM G16 beam 810 long. If sand: bore about 104 x 104 mm; scale from the V4 figure 9.57 L for 890 gives 8.7 L (my scaling); at 1.6 kg/L that is about 14 kg of extra moving mass in Y (estimate: the 1.6 is V4's own "estimate"). Not recorded as decided or tested.

**Do.** Decide before the beam is drilled: all bolt holes and the screw tips must be in first (V4 pour rule, `v4-pour.md` C, "every hole ... drilled and tapped before the fill"). If the machine rings in the tap test, filling with dry sand through an end cap is cheap and reversible. Plan a phone-accelerometer tap test on the built frame, as the V4 notes did.

**Cost/effort.** About £7 of sand (F04 £6.38 per 20 kg); the tap test is free.
**Before 4 Jan order?** No (but drill the beam in the right order).
**Confidence.** Source says so; no V6 measurement.

---

## 12. Requirements V6 does not meet, and open questions still open

Requirements (`requirements.md`) not met or stale:
- **Budget:** says Phase 1 <= £4,200 (D-127). NEXT_PROMPT: Phase 1 £4,927.35, Phase 1+2 £5,689.52, £189.52 over a £5,500 target, with M17, M18, E32 unpriced. The requirements row still shows the old number.
- **Accuracy:** unproven (finding 1).
- **Not settled for V6 (the file's own list):** rail seats (already found), travel between stops (only an X soft limit exists: D-450), LinuxCNC config still 3 joints, X570/Y250/Z150, V6 needs 4 joints (X, Y1, Y2, Z), schedule still describes portal castings (`phase1-schedule.md:19-21` still has "Cast the PORTAL" and "Rail-seat levelling pours (base Y seats, portal X seats)").
- **Mass:** "Total mass not re-added for V6". Pieces: EG 44 kg, plate 27 kg (my arithmetic), YFrame, beam, motors. Only matters for the bench and the lift.
- **Work area:** requirements say 400 x 250, travel 450 x 450; fixture plate 450 x 280 is wider than the 400 work area (X -225..225 against -200..200, D-450), so the outer 25 mm each side is not machinable. Known and accepted (D-450), noted only.

Open questions still open that V6 has not closed (from `open-questions.md`, mostly V3-era; most items are obsolete):
- #4a: M5 x 16 or x 20 rail bolts (X20 names one, prices the other, Task 4 step 5). With no seat the shorter one is right; if seats come back (finding already known) it is the longer; VERIFY against the rail counterbore.
- #18: S05 flow-switch contact rating for a 24 V Mesa input.
- #20: Y home switch position (D-448 chose M8 PNP-NC sensors; the position question was not closed).
- #21: Jianken pull-stud spec (waiting for the reply of 12 Dec, `supplier-messages.md` section 7).
- #15 and #11c: test bricks and the epoxy margin (findings 5 and 6).
- Everything in `spec-gaps.md` and `design-issues.md` refers to V3 coordinates (tub, wheel, front slot). Treat as history. The front slot is dropped (D-436).

---

## Checked and not a gap

- Curing temperature, post-cure, release testing, vibration table: the V4 and V2 documents' content is already reflected in D-122/D-124/D-129 and the BOM kit (F16 probes, F24 thermostat), except finding 6.
- Screws threaded into 3 mm tube walls (design-issues A2): gone with the plate rollers.
- Rear ATC reach (`rear-atc-reach.md`): the V3 failure was height under the beam inside the tub; V6's sliding rack was checked 14 of 14 in Fusion (plan Task 2). Lesson "the limit is height, not reach" is already covered.
- Beam fill by EG and the Vallder extrusion beam (`beam-assessment.md`, `beam-extrusion-check.md`): history, V6 uses steel SHS.
- Discord 25 Nov points (ribs, belt folds): V6 D-396 settled folds; joint stiffness lesson used in finding 3.
- Discord 26 Nov "decide why you are making something new" and "moving gantry is more proven": followed (V6 is a moving gantry); the unmet part is "fixed will often be more rigid", now only answered by finding 1.

---

## Wrong or risky claims in the sources

- `z-plate-stiffness.md` "Result: 6082 x 20 is kept": true for V3, not for V6's 12 mm plate (finding 2).
- `machine-assessment.md` "Verdict: ... nothing found today blocks the design": the same file says the rollers and blocks were not calculated; for V6 the rollers were replaced by plates with 0.023x torsion (finding 3).
- `eg-fill-vs-grouts.md` / `v4-pour.md`: assume the V4 tray; their quantities (23.5 L, 2 x 4.66 kg) are not V6's (19.66 L, 7.18 kg). Do not reuse the quantities.
- `curing-heat.md` figure "150 to 200 W to hold 50 C" is for a PIR tent (not cardboard) and a 80 kg V2 base; it is ASSUMED in `tools/cure_heat.py`.
- `eg-moulds.md` gives V2 sizes (base 80 kg, portal 38 kg); `HANDOVER.md` section 8 repeats this and says "partly v1 sizes".
- `printnc-assessment.md` "Whether 120 x 120 x 8 tube can be bought" is old: bought from K I Metals (G16).
- `open-questions.md` item 9 (ballscrew guide length) and 13 (heat brick) are closed by D-136/D-160 but not struck through consistently.
- `beam-assessment.md` bow table: shrinkage row is the industrial 0.3 mm/m; the file says ours is "probably higher". The V6 estimate in finding 4 inherits that uncertainty.
- Source conflict, resolved: `eg-mix-test-plan.md` (premix resin and hardener) against the video notes (part A on the stone first) was settled by D-144 (premix); `eg-moulds.md` step 2 now matches. Mixing time still differs (test plan 3-4 min, video 5-10 min); the plan says to lengthen it if cut bricks show dry patches.

## What I read / did not read

Read in full: requirements.md, spec-gaps.md, open-questions.md, design-issues.md, both feedback-discord files, machine-assessment.md, printnc-assessment.md, beam-assessment.md, beam-extrusion-check.md, z-axis-assessment.md, z-plate-stiffness.md, portal-relocation.md, simplification-options.md, scale-down-options.md, v5-idea-matrix.md, v5-rail-seats.md, v5-sizes.md, eg-mix-test-plan.md (from line 30), eg-moulds.md, aggregates.md, epoxy-options.md, curing-heat.md, video-notes-eg-base.md, v4-pour.md, rear-atc-reach.md, cad-cleanup-owner-items.md, open-items-sketch.md, the mod-x-roller design spec (first 120 lines) and the high-priority-fixes plan (first 150 lines), review-eg-design-report.md (summary, findings and open-question sections; findings table cells truncated at 900 characters).

Read in part: v4-frame-options.md (first 100 lines), the V5 design spec (lines 40-100), decisions.md D-383..D-452 and selected earlier rows, HANDOVER.md, NEXT_PROMPT.md (first 80 lines), the BOM rows F01 to F24, G16, M12, M18.

Searched by grep only: v4-model.md, v5-model.md, v5-parts.md, v4-sizes.md, review-task-eg-design.md, atc-wheel.md, docs/superpowers specs for V4 and the EG tub and ATC, the V5 and mod-x-roller plans (stiffness lines only), docs/archive (only price-check files, not opened), handover-archive.md (V6 pour lines only), eg-fill-vs-grouts.md (first 40 lines).

Not read: the CNCZone thread and other outside sources behind the EG review (I used the review's summaries), the HIWIN catalogue itself (used the repo's copy of the figures), the Fusion model (geometry for V6 spans and lever arms is from docs and is marked as inference where used). I ran `tools/v5_beam.py` read-only (prints only). I did not re-run any V6 stiffness, because no V6 geometry file exists outside Fusion.
