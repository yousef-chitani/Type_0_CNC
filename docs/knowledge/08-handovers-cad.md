# 08 Handovers, task files and V6 CAD scripts: what was found and never closed

Read-only pass over D:/Repos/Type_0_CNC. Nothing changed, Fusion not touched. "Handover" = `docs/HANDOVER.md` + `docs/handover-archive.md` (V6 entries, 56th to 93rd session, read in full; older ones only grepped).

Format per finding: What / Evidence / V6 today / Do / Cost / Before 4 Jan? / Confidence. Findings the brief lists as already found are left out (25x77 chain, screens, antifreeze, RCD, inrush, grease policy, 5 C growth, bucket, electrical.md, four-point squaring; the general "no flat rail seats" gap is only used under Q5).

---------------------------------------------------------------------
## PART A. Top findings (most useful to V6 first)

### A1. Fixings into the EG base have no part, no BOM line and (for most) no model: inserts, M8 studs, "cast-in inserts"
- **What:** D-385 says the fixture plate's 8 M8 hold-downs go "into cast-in inserts". D-383 says the 6 mm bottom plate is on "M8 upward shear studs" (12). The ATC rails (2 x 5 = 10 M4 x 20) and the plate's 9 x 6 grid are tapped or screwed into something. Nothing buys or models an insert, stud or threaded insert for an epoxy-granite pour that is poured once.
- **Evidence:** `docs/decisions.md:426` (D-385, "cast-in inserts"), `:424` (D-383, studs); `tools/fusion/v6_fasteners.py:166-173` (8 x M8x45 end at Z 156, nothing under them) and `:299-307` (10 x M4x20 at Z 149.7 into "EG base"); `docs/tasks/README.md` rule 6 (castings keep simple, no cast-in features); BOM search for insert/stud/anchor/helicoil: only `T09` (wood inserts for bench legs) and `F19` (printed locators, "design pending", £0). `docs/eg-moulds.md:57` still describes the V3 insert bars.
- **V6 today:** not found. Searched `docs/bom.csv`, `docs/decisions.md` D-383 to D-452, `tools/fusion/v6_*.py`, `docs/printed-parts.md`. `F10` mould drawing pack is on the "if time" list (`.claude/NEXT_PROMPT.md` item 5).
- **Do:** Before the pour is planned, list every thread the EG base must take (8 M8, 10 M4 or M5, the 12 studs, any drain fitting), say whether each is a cast-in insert, a drilled-and-bonded insert or a stud, and add BOM lines. If bonded inserts are chosen afterwards, the pour needs only plugs/dummy screws (as `docs/v4-pour.md:46` did).
- **Cost/effort:** a few pounds of inserts or stainless studs; one session to write the list; no cost if decided now, a lot if found with the pour done.
- **Before 4 Jan?** The decision yes (it shapes the mould), the purchase no unless inserts come from Wave 1.
- **Confidence:** verified that nothing is in the BOM or scripts; my inference that they are unresolved rather than decided somewhere I did not read (docs/eg-mix-test-plan.md and docs/v4-pour.md were not read in full).

### A2. The assembly rehearsal (Task 6) is the gate for ordering `M12`, `M17`, `M18`, `A12`, and it does not exist; wave 1 is 4 Jan
- **What:** The plan says order `M12`, `M17`, `M18`, `A12` and the collar "only after Task 6 passes, unless the owner decides otherwise". Task 6 needs `docs/v6-assembly-steps.md` and `tools/fusion/v6_rehearsal.py`; neither exists. Task 5 (cables) comes first and is blocked on a chain STEP, hose size and prices. So by the plan's own rule the JLCCNC parts cannot be ordered by 4 Jan.
- **Evidence:** `docs/superpowers/plans/2026-12-12-high-priority-fixes.md:81` and `:159-171`; `.claude/NEXT_PROMPT.md` (items 0 to 4); `ls docs` shows no `v6-assembly-steps.md`; `tools/fusion` has no `v6_rehearsal.py`.
- **V6 today:** `docs/assembly-steps.md` (15 Nov) describes the V2/V3 fixed-gantry cast machine (base on 3 pads, portal on 4 M12 rods, steps 1 to 14); `docs/assembly.md` is the same era (CadQuery assembly, `cad/v2`). Both are history. No usable V6 order exists (see Part C for a draft).
- **Do:** Either the owner decides now which parts are released without the rehearsal (the risers, plates and belt plates have been through per-part DFA checks, `tools/fusion/v6_mod_x_roller_check.py` step 6, "0 trapped fasteners across 46 SHCS per side" in the 68th entry), or the draft in Part C is rehearsed first. The mechanical (not electrical) part of the rehearsal does not need the chain STEP.
- **Cost/effort:** one Fusion session for the mechanical steps.
- **Before 4 Jan?** Yes.
- **Confidence:** verified.

### A3. Y-roller block screws and other fasteners sit inside closed boxes: order matters and nothing says so
- **What:** In the Mod Y-Roller the 8 M6x25 that join the 15 mm Bottom plate to the HGW20CC blocks are driven from above (heads in the box), and the gantry tube bolts down onto the roller's Front/Back plates. In the Mod X-Roller the 8 M6x25 block screws go through the Floor from above, and the Z-plate screws must go in "before the spindle clamp, 2Z Tram Plate and coolant ring".
- **Evidence:** `cad/v6/mod_x_roller.py:BLOCK` (8 x Ø6.5 through the floor, entry at Z 475); `cad/v6/jlc-step/special-deal/README.md` (Bottom plate "8x Ø6.5 through (M6x25 to HGW20CC)"); `docs/superpowers/specs/2026-12-10-mod-x-roller-design.md:72` (Z plate order, "as PrintNC"); `tools/fusion/v6_mod_x_roller_check.py` header step 6 (reach is "report only"; Z-plate screws may be blocked, to be reported "as assembly order").
- **V6 today:** the reach report was never written into a doc (not found, searched the 77th/78th entries and plan). So the order is known only in the head of the session that built it.
- **Do:** put these constraints into the V6 order (Part C steps 7 and 9) and rehearse them.
- **Cost:** none beyond the rehearsal. **Before 4 Jan?** Yes (it decides whether any plate needs a change). **Confidence:** verified for X, my inference for the Y roller order.

### A4. The 20 bolts that join the YFrame to the 6 mm bottom plate, and the 12 studs, are in no BOM line or fastener group
- **What:** The model has 20 x Ø6.6 holes in the bottom plate at Y 19, 60, 101, 609, 650, 691 (70th entry), but `v6_fasteners.py` has no group for them and no `X` line counts them. D-399 puts the plate directly on the bench top, so heads under the plate cannot be reached once the machine is on the bench.
- **Evidence:** `docs/handover-archive.md` 70th session ("cut 20x Ø6.60 mm YFrame bolt holes in Steel Bottom Plate"); `tools/fusion/v6_fasteners.py:166-355` (17 groups, none for it); `docs/bom.csv` X03, X18, X20, X21 text; D-399 (`docs/decisions.md:440`).
- **V6 today:** not found. Searched `docs/bom.csv`, `tools/fusion/v6_fasteners.py`.
- **Do:** decide size, grade, direction (up through the tube floor, or down from inside the tube) and add to `X21`; if heads are below, the plate-to-tube joint must be made before the base goes on the bench (Part C step 4).
- **Cost:** about 20 M6 screws, under £10 (no live price taken: I give none). **Before 4 Jan?** Yes, `X21` is Wave 2 but the direction fixes the order. **Confidence:** verified absence; direction is my inference.

### A5. Rail bolts are A2-70 stainless M5 x 20, although the project's own rule for rail bolts was grade 12.9
- **What:** `X20` buys 44 x M5x20 "A2-70 SHCS" for all HGR20 rails. `docs/open-questions.md` item 4a (D-133/D-134) says the rail bolts are "100 x M5 x 20 grade 12.9". A2-70 is a much weaker class (my knowledge, not in the repo: A2-70 minimum tensile 700 MPa vs 1220 MPa for 12.9; yield about 450 vs about 1100). The rail is clamped by these bolts and the preload sets the stiffness joint on Y and X.
- **Evidence:** `docs/bom.csv` line `X20` ("A2-70 SHCS ... M5 x 16 would reach only 6.5 mm"); `docs/open-questions.md:24-26` (4a); `docs/bom.csv` X03 note ("D-305 ... X20"). Also X21 note: "M5x14 low-head (priced in A2-70, the only grade at 14 mm)", used for the Mod Y-Roller sideplate-to-bottom joints (`docs/bom.csv` X21).
- **V6 today:** the model's wall depth fit is right (10.5 mm below rail base, through the 6 and 8 mm walls). Grade not decided in any D-number I found.
- **Do:** ask HIWIN/LiMo what rail screw class and torque they require for the HGR20, then pick; A2-70 may be fine for torque limits but it is a choice nobody wrote down.
- **Cost:** a few pounds. **Before 4 Jan?** Yes (Westfield order is Wave 2, but decide with the seats). **Confidence:** the mismatch is verified; the strength numbers are my general knowledge; whether it matters is my inference.

### A6. HM12-60 motor hole square (49.4 / 49.5 / 50) was never answered and V6 still has an HM12-60 on the X motor
- **What:** The HM12-60 STEP has 49.4, the seller's drawing 49.5, the 24HS40 motor 50. The question to LiMo is drafted but marked "still not answered".
- **Evidence:** `docs/supplier-messages.md:123-129` (6b); `docs/handover-archive.md` 48th session "Ask LiMo which is right"; D-390 (X HM12-60 + inline 24HS40, `docs/decisions.md`).
- **V6 today:** not closed. The X motor is bolted by 4 x M5x20 (`X21`) into the HM12-60 and the HM12 riser (`X_HM12_Riser` JLCCNC part) sits on a custom hole pattern.
- **Do:** owner sends 6b with the wave 1 LiMo order (or checks the size on receipt); Ø5 holes on a 50 square vs 49.5 is only 0.35 mm diagonal, so it may just need Ø5.5 clearance on the motor side, but the repo does not say which side is tapped.
- **Cost:** one email. **Before 4 Jan?** Yes (LiMo order is the 4 Jan one). **Confidence:** verified open.

### A7. Plan-gating owner choices still open that change JLC/other parts
- Rail seat decision (Q5). The risers `Y_Drive_BK12_Riser` (30 high) and `PrintNC_BF12_Riser` (30) in `M12` were exported from a model with 0 seat.
- The bellows (`N01`): no seller states the squashed length or that they can be cut; the front pair must stretch from the squashed length to 627, the rear pair needs 114 or less (`docs/handover-archive.md` 89th entry). Evidence: 89th, 90th, 91st entries. V6 today: 4 pieces kept as a guess ("keep 4"). Do: ask a seller, or buy one and measure, before the enclosure is ordered. Before 4 Jan? No (N01 is Phase 2). Confidence: source says so.
- Wafer's answer (pull stud and nose-to-flange gap) gates `S06` holders and the 7 fork pairs: fork tops sit 0.95 to 1.0 above the holder flange (plan problem 6). Not closed.

---------------------------------------------------------------------
## PART B. Q1: every problem found in a V6 session and never closed

"Open" means: not fixed, or fixed in the model but the BOM/doc/owner step is still pending. Sessions are numbered as in the archive.

| # | Session | Problem | Status found now |
|---|---|---|---|
| 1 | 63rd, `requirements.md` | Rail seats: V6 model has Y rails straight on the tubes, no 3 mm seat (D-363) | Open. `docs/requirements.md:31`; 93rd handover; `NEXT_PROMPT.md` item 0a0 asks to measure |
| 2 | 58th | Claude's three design concerns "on hold": D-393 base mass, flood coolant vs D-37 cabinet, CY3B10 slider in chip well | Not closed anywhere I found (searched decisions, tasks README, owner-todo) |
| 3 | 61st/64th | Docs/BOM lag for D-407 to D-413 | BOM done (D-415, D-416). D-413 plates not in `jlc-step` (fine) |
| 4 | 69th | Y PETG belt covers had 6 mm gap to YFrame, Y1 cover hidden | Replaced in 70th by 2-part press-fit covers; BOM `F34` text still describes the old "stadium shrouds ... Y -39..-6, R_out 25" and `docs/printed-parts.md` has no belt-cover row |
| 5 | 69th | StepperOnline DE `M09/M14/E04` are ex import VAT | Not found closed (searched handovers) |
| 6 | 70th | Owner note: coolant ring "will be resin printed" | Now PETG tuning (D-443), but plan line 81 still says "SLA collar". Material undecided in writing |
| 7 | 74th | JLCCNC $2 promo quota: 10 pieces in January vs 15 candidates (+5 X plates since) | Open: "owner decides the split (P3)". `M17`, `M18` unpriced |
| 8 | 77th | Mod X-Roller open-top box torsion 2.3 % of the old RHS, vertical bending 47 %, horizontal 103 %; front wall pull-off held only by 4 x M4 into its ends | Owner approved (D-429/D-431); lid is "not structural". No later stiffness check on the real gantry |
| 9 | 78th | `M12_XRoller_Shim_125x80x8` STEP still in `cad/v6/jlc-step/mill-6061/` and `special-deal/` after D-431 dropped it | Marked "do not order" in the special-deal README only; `cad/v6/jlc-step/README.md` (4 Dec) still lists it in the table |
| 10 | 79th | `E33` 3 mm alu sub-plate still an estimate (£18.00); `E32` unpriced; quote to Express re `E12`/`E33`/`M11` (divider now 300) | Open (`NEXT_PROMPT.md` Context, item 1) |
| 11 | 82nd/85th | Loc-Line nozzles never modelled, would hit forks | Dropped (D-434). OK |
| 12 | 83rd | Top cover side bolts run 7 mm into the sideplates | Fixed in 88th (bolts lowered to Z 215) |
| 13 | 83rd | Rendered plywood colour/ply count a guess; spindle blur and motion not real; curtain hidden | Only matters for LinkedIn/renders; B&Q curl 503 |
| 14 | 85th | Plan problem 6: fork tops 1.0 above holder flange; nose-to-flange gap not on Jianken drawing | Open (Task 3 waits for spindle; Wafer email 12 Dec) |
| 15 | 85th/87th | 4 estimates in BOM | `E34`, `T18` since priced; `E33` still estimated, `E32` blank |
| 16 | 85th | LiMo $129 sea shipping not re-checked | Not found re-checked |
| 17 | 86th | Pull stud match to Jianken drawbar | Open, Wafer |
| 18 | 86th/88th | Lower rear cheeks overlap tub's last 1.2 mm in Y; tub sides 3.2 inside cheeks leave a 3.2 step at Y 0 and Y 710 to seal | Open ("found, not fixed" 3) |
| 19 | 87th | `X21` three lines are not sold as 12.9 zinc (M5x14 low-head A2-70, M5x18 12.9 black needs oil, M6x20 low-head 10.9 black) | Owner "to accept these three or change the lengths": not recorded as decided |
| 20 | 88th | Belt cover lids reach 0.2 mm into the front bellows plane (X +-324.8, Z 270..283), 1 mm3 | Open ("known 0.2 touch", 90th) |
| 21 | 88th/90th | X chain fixed-end support and zip-tie plate cut the right rear bellows (1,051 and 771 mm3); with any chain size its loop reaches X -372 while the left rear bellows start at -310 | Open; depends on chain STEP |
| 22 | 88th | Pump lifts 3 m at most, hose 8 mm: jet flow untested | Open; PETG flow test in January |
| 23 | 88th | Inlet fitting and hose not modelled (no STEP); fitting <= 15.0 across corners under the clamp | Open; "no STEP" is the stop rule in CLAUDE.md |
| 24 | 90th | Safety: Z brake has no hardwired release (relay dropped with the XPSAC5121, D-446 says cheap relay or second contactor) | Part open: relay part not chosen or priced (`E06`, `NEXT_PROMPT.md` item 4) |
| 25 | 90th | `E14` buys 1 m chain, about 1.45 m needed; `S05` 5 m hose vs about 11 m (`S10` lists none); HMI plug 2 pins short, spare plug 1 short, no plug for LED bar | Open (`NEXT_PROMPT.md` 0e) |
| 26 | 91st | Nobody wrote down what each of the 4 spindle air ports does; D-452 says look it up online, no email | Open; not in any file I read |
| 27 | 91st | BOM prices cheap air parts where the model shows SMC | Open, no D-number |
| 28 | 91st | Fluid sketch still shows old shop-air entry | Open |
| 29 | 93rd | Rail seats (same as 1) and 4-point squaring | Open |
| 30 | 72nd | Fusion timeline "99 not healthy" vs "72 warnings" in the 67th entry, "49 warnings" in the 78th | Unexplained rise; each session says "same as before". Different counters possibly; I could not tell |
| 31 | 56th | EG base: 44 kg and mould via table-saw ("F10 mould drawing pack") | Pack not made |
| 32 | docs | `docs/layout.md`, `docs/assembly.md`, `docs/assembly-steps.md`: V1 to V3 machine, not marked stale at the top | `HANDOVER.md` section 8 says "Old" for assembly.md; assembly-steps.md and layout.md are not flagged anywhere |
| 33 | 89th/`A12` | 2 mm silicone sheet (about 700 x 200) for the compliant curtain: "PRICE PENDING" | Open. Curtain DXFs done (D-444) |
| 34 | `docs/open-questions.md` | Header says "D-01 to D-372, Phase 1 £4,386.61"; items 1, 2, 3, 4 (Fusion review of V2 assembly), 5 (HM12 on Z) are V3 | Stale, listed under "Before wave 1" |

Older sessions, grepped: the one still-live V5 item is the HM12-60 49.4/50 hole question (A6). The V5 Task 7/E2 rail-seat pour plan for X was never done (TASKS.md E2 for X "folds into C", C never finished; V5 abandoned for V6).

---------------------------------------------------------------------
## PART C. Q3: is there a usable V6 assembly order? No. Draft below

**Verdict:** `docs/assembly-steps.md` is for the fixed-gantry cast V2/V3 (base on 3 pads, 4 M12 rods, rails seated in resin, X squared by turning the portal on its rods). None of its steps applies. `docs/assembly.md` and `docs/layout.md` are also V2. The only written V6 plan is the one-step intent in `docs/superpowers/plans/2026-12-12-high-priority-fixes.md:163` (a list of headings) and `docs/v6-bench-cutlist.md` (bench only). The per-part notes are scattered: Mod X-Roller DFA (spec :72), `tools/fusion/v6_mod_x_roller_check.py` step 6, and the 12 Dec handovers.

Rough masses (my arithmetic, not in the repo): EG base 19.66 L at about 2.25 kg/L = 44 kg (the repo says about 44 kg); 6 mm plate 810 x 710 = 0.575 m2 x 0.006 x 7850 = 27 kg; two YFrame RHS 120x80x6 x 710: area 120x80 - 108x68 = 9600 - 7344 = 2256 mm2, x 710 = 1.60 dm3 x 7.85 = 12.6 kg each, 25 kg both; XGantry 120x120x8 x 810: 14400 - 104x104 = 3584 mm2, x 810 = 2.90 dm3 = 22.8 kg. So base + plate + tubes about 96 kg, gantry tube 23 kg: two people for the first, one for the second.

Marks: **[LATE-NO]** = impossible or very costly if done after a later step; **[CHECK]** = I could not confirm from the repo.

**Draft V6 order (evidence in brackets; all steps are my inference from the model coordinates and decisions unless stated).**

0. **Settle before anything is made:** rail seats yes/no (Q5); inserts/studs list (A1); bolt grade (A5); HM12-60 holes (A6); cable chain and hose size (course review); the order of A4.
1. **Bench** (timber, 1220 x 1000, top 785 above the floor, D-408; `docs/v6-bench-cutlist.md`): build first, because the plate sits directly on the top (D-399) and the base is about 96 kg. Cut the Ø65 drain hole at (0, 660) and the Ø cable hole (545, 690, unconfirmed). Put the sump under it. **[LATE-NO]** both holes.
2. **EG base pour** (F10 mould, F01 resin, blend P1): in the mould with the studs/inserts of A1 in place. 48 h at 18 C or more, post-cure 16 h at 50 C (D-122). **[LATE-NO]** inserts and studs.
3. **Frame bench job (off the machine):** drill and tap the rail holes (M5, 11 per Y rail in 6.0 or 6.3 mm wall, 11 per X rail in the 8 mm wall); decide and pour or fit rail seats; grease the 4 + 4 + 4 blocks by hand (no fittings, D-440) before they are on rails. **[LATE-NO]** greasing, tapping.
4. **Plate and YFrame:** tubes onto the 6 mm plate with the 20 bolts from below (A4) before the plate goes on the bench; then EG base onto plate studs. Seal EG to plate. Lift to the bench (2 people, or a hoist). Connect drain pipe to the Ø50 port (seal) **[LATE-NO]** after the tub is in.
5. **Y rails and blocks:** rails on the tubes (X20 screws), first rail to a straightedge, second set to the first with the dial; slide the HGW20CC blocks on from the rail ends before any BK12/BF12/stops are fitted. **[LATE-NO]** rail bolt access once blocks are on and the roller is fitted.
6. **Y drive hardware:** `Y_Drive_BK12_Riser` x2 (4 + 2 M6 into YFrame), BK12 x2, belt plates (low-head M6x20), motors (M5x16), pulleys, belts; BF12 risers x2. Belt covers last (press-fit PETG). Note Y blocks clear the BF12 risers by only +1.0 to +1.5 mm at limit (plan problem 3).
7. **Mod Y-Rollers x2:** Bottom plate onto blocks (8 x M6x25 from above) **before** the sideplates/front/back are closed and before the gantry is on [LATE-NO]; DFU1605 nut into the front plate (6 x M5, PCD 38; nut body 1.00 above the trough floor); ballscrew in, BK12 and BF12 fixed; check by hand over full travel; Y1 and Y2 synchronised by the Mesa gantry joint later, not by this step.
8. **XGantry on its rollers:** 120x120x8 SHS (X rails already fitted on its bench, step 3 [LATE-NO] for the bottom rail screws), then bolt it down with the Front/Back plate M6; **square it (four-point)** at this step.
9. **X axis:** Mod X-Roller (Floor on the 2 top blocks, 8 x M6x25 from above) **before** the Z plate; DFU1605 nut flange on End_Plus_X (6 x M5); X HM12-60 + riser + motor at +X; BF12 riser at the other end; screw in. Z plate (6 x M6 into the Front_Wall) **before** the spindle clamp, tram plate and coolant collar (spec :72). `XRoller Bottom` bent 304SS bolts to the lower blocks.
10. **Z axis and spindle:** HGR15 350 rails, HGH15CA blocks, 1204 screw, brake motor; JGL-80 in the 80 mm clamp; tram (dial, off-centre sweep) **[LATE-NO]** after the collar is on, because shimming the clamp moves the collar. Water and air hoses to the spindle go through the chains (step 12).
11. **Tub and ATC (Phase 2 hardware, but the tub is needed for any cutting):** 4 foam-PVC panels glued and silicone-sealed to the EG floor, 8 M6x20 into YFrame through 2 washers each (3.2 mm gap, D-433). ATC rails (10 M4x20 into EG, A1), blocks, bent rack, cylinders, printed stops, top cover (side bolts Y 510/590/670, Z 215; rear bolts X +-85, +-250, Z 251). **[LATE-NO]** the tub is a closed box once the ATC cover flanges are bolted.
12. **Fluid and cable runs (D-451, fluid first):** Y chains x2, X chain, hoses, spindle cable. **[LATE-NO]** after the bellows: chains reach into the bellows zone on X. Open item: chain STEP and the 77 mm chain size.
13. **Fixture plate** on the 60 mm plinth (8 x M8x45, A1); fly-cut or skim on the machine once the spindle runs (D-139 era; not re-decided for V6, [CHECK]).
14. **Bellows x4** and **enclosure frame** (2020 flush X +-345, roof Z 882 to 894): the bellows attach to the gantry faces (front Y 547, rear Y 676.5 at home) and to the top track; their folds hide the X rails (Z 292..310 and 430..448). **[LATE-NO]** everything on the X rails and X chain: rail bolts, greasing, any block change, chain. Squaring, tramming, first alignment check **before** this step.
15. **Electronics bay, bulkhead plate, cabling, pneumatic panel,** bench-test the electronics before they go in (wiki draft checklist, `docs/printnc-community-review.md` finding 5).
16. **Commissioning:** LinuxCNC, tune, probe-based square (four-point), spindle run-in, coolant flow test with the PETG collar.

**Servicing notes:** removing a Y ballscrew means opening a Mod Y-Roller box after the gantry is on (screws into the gantry tube are under it); belt replacement needs the PETG cover lid off, not the cover base. Not rehearsed.

- **Do:** hand this draft to Task 6 and rehearse steps 7, 9 and 14 first; the others are conventional.
- **Cost/effort:** one session. **Before 4 Jan?** The rehearsal, yes (A2); the build order, no. **Confidence:** the constraints marked from Mod X-Roller spec and the bellows height are verified from the repo; the order itself is my inference and untested.

---------------------------------------------------------------------
## PART D. Q2: clearances, stand-ins and unverified dimensions still in V6

Numbers are the last values the handovers or scripts give; none was re-measured by me (Fusion not touched).

**Clearances, tight and still listed as "known":**
- Sideplate to tub 3.20 (min allowed 1.5); X rail and block 10.52 (`check_gantry`, 88th). The 3.2 comes from two M6 washers per bolt, not a measured tub flatness: the tub is 5 mm foam PVC, 633.6 wide, glued in four panels (a sheet of foam PVC bows).
- Y blocks hit the BF12 risers 1.0 to 1.5 beyond home: the travel stop margin (plan problem 3).
- Belt cover lid 0.2 into the bellows plane (1 mm3), kept as "known" in the 90th/91st entries.
- Spindle clamp 1.0 from the 15-deep bellows folds at X -235; soft limit -225 chosen (D-450) but the clearance at -225 not restated.
- Coolant collar: nearest holder 2.22, curtain strip 2.6 (0.6 at 2 mm overtravel), jets 2.0 from the Ø22 mini nut **assuming the nut face is 35 below the nose** (`NUT_FACE` in `tools/fusion/v6_coolant_collar.py`, comment "to be measured on the real holder"), wall beside the Ø80 body 2.75 (D-434's radius 43), 1.0 off the tram plate.
- Rack: front stop cut to Y 339 (D-435), stroke 155.3 (D-392 said 168), rear exit Y 437.2 vs home 441.47; cylinder slider 19.7 short of its nut.
- Lid skin 0.5 short of the Z plate; DFU nut body 1.00 above the Y-roller trough floor, 13.5 short of its end.
- Fork tops 0.95 to 1.0 above the holder flange face (plan problem 6).

**Stand-ins, placeholders and unmodelled things:**
- Cable chains (3), hoses, cables: none modelled (no STEP); motor cables trimmed to 25 mm stubs (D-420). Routing is untested.
- Coolant inlet fitting and hose: not modelled (stop rule: no STEP).
- 6 under-bench drawers are "placeholder" (`tools/fusion/v6_enclosure_finish.py:2`); drawers drawn in plywood with a guessed colour; bench keyboard-tray slides now real BOM (`T18`).
- Spindle clamp from a dimensioned drawing (`cad/vendor/drawings/spindle_clamp_80.png`), not a STEP (55th entry). HM12-60 STEP is "third-party" with holes 49.4 (A6).
- The tub is 5 mm in the BOM (`N02`) and 5 mm in the model after 88th; the first 6 mm model (85th) was changed.
- YFrame is 6.3 in D-388/D-398 and the model, 6.0 in the K I Metals order (`G16`: "YFrame 120x80x6.0 RHS", KIM147773). Rail bolt reach (X20) was set from the 6.0.
- The ATC curtain silicone and the 3 belt/bellows resin plates: price/size not fixed.
- Belt-cover and collar geometry exist only as Fusion bodies; their STEP/STL exports are not made ("Nothing exported", `NEXT_PROMPT.md`).

**Unverified dimensions in the BOM or STEP files:**
- 1500 mm bellows listing: squashed length not stated.
- X rail span: HGR20 height is 17.5 (HIWIN, my knowledge) but the model puts the X rails at Z 430 to 448 and 292 to 310, 18 high (`tools/fusion/v6_mod_x_roller_import.py:17` header). Either the vendor model is 18 or it is a 0.5 mm rounding; not stated. **Confidence: my inference; read the vendor STEP.**
- Nose-to-flange gap and drawbar pull stud: Wafer's reply pending.
- Tram plate STEP: "check Simulation Result for back 3 mm pocket" (`special-deal/README.md`): JLCCNC DFM note never closed.
- Anodised/bead-blasted face tolerance on the plates that carry the rail blocks (Mod Y-Roller Bottom, Mod X-Roller Floor): I found no required flatness for those faces in any doc (searched decisions, specs, plans, READMEs). Rail blocks want a flat, parallel mounting face; the repo does not say it was asked.

---------------------------------------------------------------------
## PART E. Q4: printed and JLC parts with unresolved fit or material

- **Coolant collar** (`S11`): PETG (BOM, D-443) vs SLA resin (70th, plan line 81); BOM text still describes the D-400 ring (87.1 cm3, 3 x 1/4" bosses at 120 deg) not the 88th collar (4 pipes, 6 jets); flow untested; inlet fitting <= 15.0; pump 3 m lift. No print file exported. Do: update the S11 text, export after the January fitting, flow-test in PETG. Confidence: verified.
- **Y1/Y2 belt covers** (`F34`): `docs/printed-parts.md` says motors run 50 to 80 C and PETG softens at 75 to 80, and says "don't print motor mounts"; the covers are press-fit PETG 0.2 mm per side next to the belt plate and motor. No temperature check for the covers; BOM text is the old shape; lid 0.2 mm into the bellows. Do: check lid fit on a test print and the motor case temperature; Confidence: my inference that heat may matter (the 50 to 80 C figure is from the repo).
- **ATC fork shoes** (7 + spares): "POM/Delrin CNC or PETG/Nylon" in `cad/v6/jlc-step/README.md`; BOM says printed. Material not decided; fork top height 0.95 to 1.0 above flange unresolved.
- **ATC CY3B10 mounts and parked stops** (4 stepped, 2 front, 2 rear): "PETG / ABS / Nylon-CF" in the README, PETG in the BOM, hard stops take the cylinder's end impact. No analysis. D-435 cut the front stop 5 mm; the STEP in `3d-print/` is the old length: re-export needed (not found as done).
- **Mod Y-Roller and Mod X-Roller edge jigs:** 62 edge holes (48 + 14) are drilled through PETG jigs with 0.2 mm guide clearance and tapped by hand without a tap guide (D-428 "drill guide only"). Fit-checked in CAD only, never on a printed jig and a real JLC plate. Do: first print, drill a scrap 6061 plate and check squareness of a tapped hole with a pin.
- **JLC files:** (a) stale files in `mill-6061/`, `special-deal/` (`M12_XRoller_Shim`, `Tier 2` rows) next to live ones; the 4 Dec `jlc-step/README.md` still lists the shim and the 6061 `M12_XRoller_Bottom` while the BOM buys the 3 mm 304SS bent one. (b) `M17`/`M18` unpriced and the promo quota 10 vs 15. (c) "Threads = None" for 15 plates and many tapped holes: owner taps M4/M6 by hand after anodising (anodising thickness in blind taps not discussed). (d) The Special Deal README says "Bead blasting + Anodizing", `M12` says bead-blasted; the saving of bead-blast was marked "not evidenced" by the owner.
- **`X21` fasteners:** three lines downgraded (A2-70 M5x14 low-head, M5x18 12.9 black, M6x20 low-head 10.9 black) for the structural roller and belt-plate joints: owner not recorded as having accepted.

---------------------------------------------------------------------
## PART F. Q5: V6 rail underside height compared with its tube face

- **No number exists** in any script or doc for Y rails. The only statements:
  - `docs/requirements.md:31` ("Not settled for V6" item 1): "the V6 model has the Y rails straight on the tubes, with no 3 mm seat (D-363)". Written in the 63rd session (30 Nov) after a read-only model check of rails, blocks, screws and beam (63rd entry, "read-only model check of rails, blocks, screws, beam"). No gap in mm is given.
  - `docs/printnc-community-review.md:9` and the 93rd handover: "Not checked in the model: Fusion was not reachable."
  - `.claude/NEXT_PROMPT.md` item 0a0: still unmeasured ("measure the gap between each HGR20 rail underside and its tube face. 0 means no seats").
- **X rails (coordinates, my arithmetic):** `tools/fusion/v6_mod_x_roller_import.py:17` header gives XGantry tube Z 310..430, top rail Z 430..448, bottom rail Z 292..310. So the rail bases touch the tube faces: gap 0 on both. `docs/bom.csv` X20 note agrees: screws reach 10.5 below the rail base "through the whole 6 mm (Y RHS) and 8 mm (X SHS) wall" (a seat would shorten the reach). Rail height in the model is 448 - 430 = 18 mm (HIWIN HGR20 is 17.5, my knowledge): see Part D.
- **Y rails:** consistent with 0 (requirements.md line, X20 note, `M12` Y risers `Y_Drive_BK12_Riser` 30 high designed against the rail height without a seat); no coordinate for the Y rail base or tube top was found in the files I read (not found, searched v6 scripts, docs/v6-*, requirements).
- **Why it matters:** adding a seat of t (V5 was 3.0, D-363) raises everything on that rail by t: the roller, the ballnut axis (Y roller trough designed at Z 255 with the nut Ø28 body 1.00 above the trough floor), the `Y_Drive_BK12_Riser` and `PrintNC_BF12_Riser` heights (30 each, in the JLC order `M12`), and the X gantry; it also uses up part of the 16 mm headroom of the ATC under `XRoller Bottom` (D-393) and the 12 to 16 mm under XRoller/ZPlate (D-423). X seats on the SHS would raise the X axis by t instead and use the same headroom. The risers are an order item for Wave 1.
- **Do:** run a read-only measurement in `Type_0_v6` (tube top Z vs rail base Z for each Y rail, X rails already 0 by coordinates), then the owner chooses: no seats (trust flatness: community numbers EN 10219 bow 0.15 % of 625 = 0.94 mm and face hollow 0.8 % of 120 = 0.96 mm are in the community review; D-371 asks 0.02 along), epoxy seats with new riser heights, or surface grinding. Do not order `M12` risers until it is decided. Cost: Fusion read, no money. **Before 4 Jan: yes. Confidence:** that nothing numeric exists in the repo: verified; the zero gap: X from coordinates, Y from a doc line.

---------------------------------------------------------------------
## Wrong or risky claims in the sources

1. `docs/printed-parts.md` still says "Printers: owner's 3 x Bambu P1S" and "Phase 1 priced total £3,313.52" (V3 text). The brief says the owner has "a Bambu P1S": printer count and every time estimate in the doc are unverified.
2. `docs/assembly-steps.md` and `docs/assembly.md`: not flagged as old at the top. A new session following them would build a V3 machine.
3. `docs/requirements.md:31` calls V6's rail seat situation "not settled", but `docs/tasks/README.md` row 37 and `NEXT_PROMPT.md` treat it as a find from the 93rd session; the 63rd entry already stated it, so the "most urgent" claim is 13 days old and was lost between handovers.
4. `.claude/NEXT_PROMPT.md` Context says "Saved in Fusion as version 65"; the 90th entry says "version 64" saved by owner with bellows 265 unsaved; 91st says version 65 read back. Version numbers consistent in the end; the intermediate claims were later superseded.
5. `X20`: "through the whole 6 mm (Y RHS)" against YFrame 6.3 in the model (D-388, D-398): two thicknesses used.
6. The 70th entry claims "0 clashes", "0 new warnings" and the 67th "warnings unchanged at 72", while 87th to 91st report "99 not healthy". These counts are not comparable as written.
7. `docs/printed-parts.md` "Kept as bought: Motor mounts" and "don't print motor mounts" contradict the PETG belt covers sitting on the motor plate and D-272 commissioning parts; fine as long as covers carry no load.
8. The plan says "order ... only after Task 6 passes" (line 81) while `NEXT_PROMPT.md` item 3 still lists the plan's Task 2 as "Can be done now" and plans quotes for M17/M18 on Monday 14 Dec: the gating rule and the order timetable disagree.
9. `docs/open-questions.md` header: "D-01 to D-372, £4,386.61", the file is 6 weeks stale, yet `.claude/CODEMAP.md` and HANDOVER section 8 still point to it as "What's still open".

## What I read / did not read

Read in full: `docs/HANDOVER.md`, `.claude/NEXT_PROMPT.md`, `docs/handover-archive.md` lines 1 to 340 (sessions 91st back to 50th; older ones grepped only for the HM12 question), `docs/assembly-steps.md`, `docs/assembly.md` (first 60 lines), `docs/layout.md`, `docs/printed-parts.md`, `cad/v6/mod_x_roller.py` (first 82 lines), `cad/v6/jlc-step/README.md`, `cad/v6/jlc-step/special-deal/README.md`, `.claude/TASKS.md` (all, mostly V5 history), `docs/tasks/README.md` (rules, rows 25 to 59 truncated), the plan `docs/superpowers/plans/2026-12-12-high-priority-fixes.md` (problem table, tasks 5 and 6).
Headers/constants only: `tools/fusion/v6_*.py` (fasteners, bellows, collar, tub spacers, atc check, dfu check, mod X check, cabinet, y1 sensor), `cad/v6/mod_*.py` (header only for the jigs/lid).
Grepped, not read: `docs/decisions.md` (D-383 to D-452 rows), `docs/bom.csv` (selected rows), `docs/requirements.md`, `docs/open-questions.md`, `docs/supplier-messages.md`, `docs/printnc-community-review.md` finding 1 and 2.
Not read: `.claude/CODEMAP.md` (32 KB), `docs/v6-cable-schedule.md` beyond grep, `docs/tasks/36-blender-renders.md` beyond grep, `docs/superpowers/specs/2026-12-10-mod-x-roller-design.md` beyond grep, `docs/eg-mix-test-plan.md`, `docs/v4-pour.md`, `docs/eg-moulds.md` beyond grep, other `cad/v6` scripts in full, any STEP file. Archive sessions before the 50th (V1 to V4) not read except by grep for "Found/Left" in the V6-era entries. No curl was used, no Fusion, no browser.
