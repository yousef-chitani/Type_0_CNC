# 01 Wiki, mechanical pages: what could improve Type 0 V6 (13 Dec 2026)

Scope: the mechanical pages of wiki.printnc.info, saved in `scratchpad/wiki/txt`, compared with `docs/assembly-steps.md`, `docs/printed-parts.md`, `docs/printnc-assessment.md`, `docs/decisions.md` (D-383 to D-452), `docs/bom.csv`, `docs/printnc-community-review.md`, `.claude/NEXT_PROMPT.md`.
Page names below are `file.txt` in that wiki folder (a__b.txt = wiki.printnc.info/en/a/b). Most of the wiki is V4 (3 mm steel, one block per rail, no coolant). Only the findings that still apply to V6 are listed. Findings are ordered most useful first.

---

## 1. `docs/assembly-steps.md` describes a different machine (fixed portal, table moves in Y)

- **What:** The only assembly doc in the repo (dated 15 Nov 2026) is for the V2/V3 casting: "base casting on 3 pads", "lower the portal over the 4 M12 rods", "square X to Y by turning the portal on its bolts", table on Y carriages. V6 is a moving gantry (XGantry SHS on bolted Mod Y-Rollers, YFrame tubes on a 6 mm plate on an EG base). Nothing in the doc matches V6 steps 6 to 8, and its squaring method is the one D-133 that the community review already says to replace.
- **Evidence:** `docs/assembly-steps.md` steps 1, 6, 8 and "After a move"; D-425, D-429 (Mod rollers), D-393 (YFrame on plate), D-438 (dress rehearsal not done yet).
- **V6 today:** no V6 assembly order found in `docs/` (searched `assembly*.md`, `docs/tasks`, `.claude/NEXT_PROMPT.md`). Item "Task 6 assembly rehearsal" is still open.
- **Do:** When the Task 6 rehearsal is done, write the V6 order using the wiki's proven sequence (v4__assembly.txt, v3__assembly2__yrails_alignement.txt, v3__assembly__Mounting_Z_Faceplate.txt). The parts of it that transfer:
  1. Check before precision work (v4__assembly "Frame alignment check"): tape measure along the two Y rails, parallel within 0.5 mm; then corner to corner equal. This is a coarse check done before the dial work.
  2. Rails go on with the first and last bolt only, then the rest ("soft anchors"), so the rail cannot slide while the rest are tightened (v4__assembly Step 3B, v3__assembly__Y-Axis_Linear_Rail_Prep).
  3. **Gantry as the alignment tool:** fit the gantry on the Y blocks of rail 1, leave rail 2 bolts loose, run the gantry the whole travel, then tighten rail 2 one bolt at a time with the gantry parked at that bolt (v3__assembly2__yrails_alignement). Use it as a second method next to the DTI procedure in assembly-steps step 2/7. Only valid once the gantry joint is square (it cannot cure racking).
  4. Blocks go on the rail before the plate is bolted to them, never after (Build-Guides.txt Q "order of operations", Logan).
  5. Final tightening with high-strength threadlocker only after squaring (see finding 4).
- **Cost/effort:** doc work only. **Before 4 Jan order? no** (but steps 2 to 5 below create small purchases that are yes).
- **Confidence:** the contradiction is verified; the transfer of the wiki order is my inference.

## 2. Z axis has no way to correct nod and roll (D-430 removed the tram bar)

- **What:** The wiki treats "Z axis square to the table" as its own adjustment, separate from spindle tramming. It gives two screw-adjusted joints: nod (rotation about X) by pushing the lower angle with a centre screw, and roll (about Y) by pushing the plate about a pivot bolt with screws in the tram bar (tuning.txt "Z-Axis Squaring"; v3__assembly__Mounting_Z_Faceplate). V6 D-430 drops PrintNC's `2Z ZPlate Tram Bar`, and the Z plate bolts flat onto the face-only, ISO 2768-m Mod X-Roller front wall (6x M6). D-360 says "shims + bought clamp" for the spindle only.
- **Arithmetic:** a nod error of 0.01 deg is tan(0.01 deg) = 1.75e-4, over 220 mm of Z stroke = 0.038 mm of Y shift between top and bottom of Z. The target is +/-0.02 mm, so the allowed total nod is about 0.005 deg (0.02 / 220 = 0.09 mrad). ISO 2768-m on a 10 mm plate face does not guarantee that, and the squareness of the Z rails to the X blocks adds to it.
- **Evidence:** tuning.txt (Z-Axis Squaring, Spindle Squaring); Troubleshooting101.txt ("Can't get Z axis plate nod adjusted"); decisions D-360, D-430; `docs/assembly-steps.md` step 13 corrects only the spindle (shim behind clamp, front/back).
- **V6 today:** BOM has the tools to measure it (X01 DTI + magnetic base, X10 300 mm engineer's square, X06 feeler set). Not found: any shim stock or adjustment feature at the Z plate to front wall joint. Searched "nod", "tram", "shim" in decisions and assembly docs.
- **Do:** (a) Add the wiki test to the assembly doc: DTI on the Z carriage reading the square standing on the fixture plate, jog Z over the stroke, record the change. (b) Provide the correction: buy assorted shim foil (0.02 to 0.1 mm), and make the front-wall M6 holes in the Z plate the only fixed points, with the shim packs between plate and wall (the Z plate holes are already Ø7 for M6, D-430). (c) Spindle tram must also correct left/right, not only front/back (assembly-steps step 13 only mentions front/back).
- **Cost/effort:** shim foil a few pounds (price not checked); assembly doc text. **Before 4 Jan order? yes** if the shim stock goes into a Wave 1 order; otherwise buy locally.
- **Confidence:** the lack of an adjustment is verified in the decisions; the tolerance stack is my inference.

## 3. Ball nut flange must be shimmed to the roller plate or the screw binds (rigid plates)

- **What:** The wiki says printed roller plates flex and hide misalignment, but "aluminium roller plates are much stiffer": if the plate face is not perpendicular to the screw, the nut binds when bolted. The fix is to find the gap with feeler gauges at the nut flange and add a shim cut from a feeler blade (v3__assembly__rollerplate-alignment.txt; also v4__assembly Step 4: the roller end face must be square or the nut binds; v4 FAQ "metal ballscrew plate may need shimming").
- **V6 today:** V6 uses rigid 6061 plates (Mod Y-Roller, Mod X-Roller) with the DFU1605 flange bolted on an end plate (D-425, D-429). The face-only CNC parts and the owner-drilled edge holes make a few hundredths of squareness error likely. The old text in assembly-steps step 4 ("bolt the nut housing first, BK and BF loose, tighten each end next to the nut") is the right idea but covers only screw support position, not nut flange shimming. No "shim" or "feeler" step for the nut in `docs/`. X06 feeler set (0.04 to 0.88) is in the BOM.
- **Do:** Add to the assembly doc: bolt flange with bolts only finger tight, check the gap round the flange with the feeler gauge, shim the open side with a piece of feeler blade, tighten, then spin the screw by hand over the full travel. Do it before the motor is coupled. Remember that the wiki's two other advice items apply: the BK12 must not be forced (Logan: open the riser holes with a 6 mm drill so bolts do not push BK12 and motor out of line, Build-Guides.txt wobbly steppers Q).
- **Cost/effort:** none (tools are in the BOM). **Before 4 Jan order? no.**
- **Confidence:** source says so; applying it to V6 plate squareness is my inference (no measured plate tolerance found).

## 4. No threadlocker anywhere in V6, and no torque wrench (D-161)

- **What:** The wiki says every bolt and nut should be locked against vibration. Blue (medium) can go on from the first assembly; high-strength only on the last tightening, "after painting and squaring the frame". tools.txt lists Loctite, "preferably 243".
- **Evidence:** v4__assembly.txt "Important Notes"; v3__assembly.txt; tools.txt.
- **V6 today:** not found. `grep -ri "loctite|threadlock|thread lock"` over `docs/` and `.claude/` (excluding `cad/`) returns nothing, and `docs/bom.csv` has no threadlocker line. D-161 dropped the torque wrench (X07). V6 has about 100 hand-tapped fasteners in 6061 (D-418, D-426, D-429), motor and belt-drive fixings, spindle cutting forces and a belt-driven Y axis.
- **Do:** Add one bottle of blue threadlocker (243-type) to the BOM and use it on all steel fasteners into tapped aluminium and on motor, riser, belt-plate and BK12/HM12 bolts. Leave the rail bolts and anything that will be re-squared until the end. Keep high strength off tapped aluminium and off anything you may need to take apart for the portal relocation (D-128).
- **Cost/effort:** one small bottle; price not checked. **Before 4 Jan order? yes** if it is to go in a Wave 1 order, otherwise a Screwfix purchase any time before assembly.
- **Confidence:** source says so; the missing line is verified by search.

## 5. Drilling and tapping consumables and a rail-hole jig are not in the BOM

- **What:** The owner will hand-tap all M4/M5/M6 tap-drill holes in the JLCCNC parts (D-418, D-426, "Threads = No") and drill and tap the rail holes in the 6 mm wall YFrame RHS and the 8 mm XGantry SHS (G16 is "cut to length" only). The wiki's practice: always use cutting or tapping fluid or the tap breaks and threads tear; drill a pilot 1.5 to 2 mm under size, check against the guide, then open up; sharp drill; a drill-tap combo bit saves time; a transfer punch or snug centre punch for marks (v4__assembly "Important Notes"; tools.txt; Build-Guides "drill bits for steel": low speed, reverse and lubricate when it sticks).
- **V6 today:** the BOM has no taps, tapping fluid, spiral-point or second-cut taps, transfer punches, drill bits or step drills (grep of `bom.csv` for tap, drill, cutting oil, step drill, deburr found nothing relevant). The owner has "hand tools, pillar drill" (brief), but whether they include M4/M5/M6 taps in blind-hole form is unknown. Edge holes are blind (D-428: Ø4.2 x 12.5 deep, Ø3.3 x 11 deep), so a bottoming tap or a spiral-flute tap is needed to cut full thread depth.
- **Count (arithmetic):** edge holes alone are 8 M5 + 16 M4 per Y roller (D-426) and 14 per X roller (X-Roller spec), so 16 + 32 + 14 = 62 tapped holes, plus the 6 M6 for the Z plate, risers (D-418/D-420, about 6 + 6 + 8) and the HGR20 rail holes at 60 mm pitch in steel (a 625 rail has 10 to 11 holes, 4 rails = about 40 to 44).
- **Do:** Ask the owner to confirm they own M4, M5, M6 taps (plug and bottoming or spiral flute), a set of sharp 3.3/4.2/5.0 drills, tapping fluid, a transfer-punch set, and a centre-punch; add whatever is missing to `bom.csv` Tools. Copy the wiki's rail drill method: mark the first and last hole, drill and bolt those, then mark the rest.
- **Cost/effort:** under about £30 by my guess (not priced). **Before 4 Jan order? yes** for items bought online; Screwfix any time otherwise.
- **Confidence:** source says so; the BOM gap is verified by search; the cost is a guess.

## 6. Rails: use a different marking per rail, not a copy (and a centering guide)

- **What:** The wiki says never reuse the first rail's marks for the other face: "the distance between the rail's side and the first/last holes can vary from one rail to another" (v3__assembly__X-Axis_Gantry_HGR20_Mount; v3__assembly2__xaxis_gantry_hgr20_mount). It also uses printed rail centring guides (two or more) and a centre line scribed with the V of a guide (v4__assembly Step 3A/3B), plus a printed transfer-punch holder for the rail holes (mods.txt, mods-new.txt "Rail Transfer punch holder").
- **V6 today:** the V5 notes did plan a "YRail Centering Guide" (`docs/v5-rail-seats.md:66`, D-375), but V6's `docs/printed-parts.md` lists no rail centring guide or transfer-punch holder, only the Mod roller edge jigs. The V6 rail holes are drilled by the owner into steel tubes, so the same errors apply (about 40 to 44 holes).
- **Do:** Print 2 or 3 PETG centring guides sized for the 120 wide faces and the HGR20, and a transfer-punch holder; mark each rail in the hole pattern of that rail (use that rail as its own template), not one rail for both faces. The Y rails are matched by anchoring first and last hole as in finding 1.
- **Cost/effort:** about 1 hour of print time. **Before 4 Jan order? no.**
- **Confidence:** source says so; no V6 equivalent found.

## 7. Paint or coating for the frame steel: no plan, and the machine is flood-cooled

- **What:** The wiki has a full steel prep and paint procedure: remove mill scale (sanding 120/180 grit, wire wheel, or vinegar or acid), degrease, etch primer then 1 to 2 coats, hang tubes from saw-horses, spray all four sides (v4__painting.txt, v3__painting.txt). It says to drill and tap, assemble, take apart, then paint, because drilling and tapping afterwards scratches the paint. It also says rails can be taped over before painting a rail-seat surface (mods__epoxy-leveling.txt). V4 builds are dry (or MQL).
- **V6 today:** the 6061 and 304SS plates are corrosion-resistant by choice (D-419, X18 A2 fasteners), but the YFrame RHS, XGantry SHS, the 6 mm base plate and the 20x6 ATC strips (G16, all mild steel) have no coating decision. Search for "paint", "primer", "rust", "corros" in `docs/decisions.md`, `docs/design-issues.md`, `docs/owner-todo.txt`, `docs/bom.csv` found only the bench drawers (D-432), the printed PETG UV note and the wet-zone fasteners. The flood coolant (D-397) and splash tub (D-398) wet the Y rails, risers and YFrame inner faces.
- **Do:** Decide before drilling: (a) degrease and wire-wheel, then an etch primer and a topcoat, applied after the holes are tapped, with the rail and riser faces and the base-plate EG contact face masked; (b) a coolant with a rust inhibitor. Estimate paint need: the V6 steel is about 1 m2 per coat (YFrame 2 x 0.71 m x 0.40 m perimeter = 0.57 m2, XGantry 0.81 x 0.48 = 0.39 m2); the wiki says one can of spray paint was enough for a V4 frame in one coat, so V6 is likely less (not measured).
- **Cost/effort:** 2 to 3 spray cans, a day of drying; by my guess. A coating for coolant (2-pack epoxy primer) is better than rattle can paint, but that is my inference, not in the wiki. **Before 4 Jan order? no** (buy in January; order of work matters: paint after tapping, before the rail-seat pour if seats are used).
- **Confidence:** the gap is verified by search; paint durability under coolant is my inference.

## 8. Starting feeds and speeds for aluminium and steel (V6 has none)

- **What:** `docs/` has no feeds and speeds (grep for chip load, Fz, single flute, DLC, TiAlN in `docs/` and `.claude/` finds only `v4-model.md`). The wiki gives a worked starter table for 6061 and a Discord rule set (CAD-CAM__machining.txt, bits.txt):

  | Tool | Vc m/min | Fz mm/tooth | rpm | Feed mm/min |
  |---|---|---|---|---|
  | 3.175 1-flute carbide | 180 | 0.05 | 18,048 | 902 |
  | 6 mm 1-flute | 300 | 0.05 | 15,918 | 796 |
  | 10 mm 3-flute | 376 | 0.077 | 12,000 | 2,800 |

  I rechecked: 300 000 / (pi x 6) = 15,915 rpm; 15,918 x 1 x 0.05 = 796; 12,000 x 3 x 0.077 = 2,772 (the page rounds to 2,800); Vc = pi x 10 x 12,000 / 1000 = 377. Adaptive clearing: optimal load 20% of diameter (0.67 mm for 3.175, 1.2 mm for 6 mm), step-down 2 to 4 mm. Discord: 20,340 rpm for single flutes, 12,000 minimum for 2 to 3 flutes; feed 3,500 mm/min for 8 mm, 3,500 to 2,000 for 6 mm, 2,000 to 1,200 for 4 mm; DOC 0.5 to 2 mm (chatter decides); "chip load figures may be raised 25 to 50% if rubbing".
- **Fits V6?** The JGL-80 runs 6,000 to 24,000 rpm (D-417 floor 6,000), 2.2 kW, ER16 collets take at most 10 mm shanks (D-40, D-439). So 3.175, 4, 6, 8 and 10 mm tools in the table are all usable. Wiki steel advice: "2 flutes, as short as possible, TiAlN, run without coolant"; and "no coating that contains aluminium (TiAlN) for aluminium; use DLC or uncoated". V6 uses flood coolant, which contradicts the wiki's steel advice (dry for TiAlN carbide; thermal shock risk is my inference). For aluminium under flood the wiki gives no figures.
- **Do:** Put this table, with the 25 to 50% adjustment note, into a "first cuts" page next to the CAM setup. Buy a handful of uncoated or DLC 1-flute 3.175 / 6 mm for aluminium; for steel keep two short 2-flute tools and test with flood off first, or confirm the tool maker's guidance for flood. Check that 3,500 mm/min fits D-13's rapid of about 6 to 7 m/min.
- **Cost/effort:** doc only. Tools: the wiki says DLC tools are under $10 on AliExpress (not checked). **Before 4 Jan order? no** (tools are not in Wave 1).
- **Confidence:** the figures are source says so and the arithmetic is checked; the flood versus TiAlN issue is my inference.

## 9. Carriage keepers and fitting steps for the blocks (wiper, cleaning, no spare keeper)

- **What:** Blocks arrive with rust-preventive oil and must be cleaned and lubricated before use (v3__assembly__Z-Axis_Mechanics_Assembly.txt). After the block is on the rail, loosen the wiper screws, roll the block the length of the rail so the wiper self-aligns, then retighten: "drastically improves their performance" (v3 Y, X and Z mechanics pages). Keep the plastic keeper that came in the block: without it the balls fall out when the block is lifted off; people had missing balls (v4__assembly "Important Notes"; Build-Guides "Q balls come out", hoges and banchad).
- **V6 today:** no step for it in the repo (searched "wiper", "keeper", "retainer", "dummy rail"). D-440 removed the grease fittings, so initial lubrication and cleaning are the only chance; the community review (finding 3) covers grease type and amounts. `docs/v4-model.md` mentions printed wipers only.
- **Do:** Add three lines to the assembly doc: clean and grease at fit; wiper roll-in; store the keepers in a labelled bag (needed for the portal relocation, D-128, if a block must come off).
- **Cost/effort:** none. **Before 4 Jan order? no.**
- **Confidence:** source says so.

## 10. Epoxy rail-seat method details, for open item 0a0 (the community review already raised seats)

This adds facts to an existing open item; it does not repeat it.
- The author used a precision level of 0.05 mm per metre, 315 mm long (about 75 euro), checked by flipping it 180 deg; self-levelling epoxy rated for 1 cm pours (EPO 652), target 3 to 5 mm, about 1.5 L per pour for a Y rail; cure about 5 days, and many epoxies need 22 C or more for the whole cure (mods__epoxy-leveling.txt). Check against V6: the shed in January is cold, and `docs/curing-heat.md` already addresses curing heat for the EG base, so the same tent could be reused (my inference).
- Two-face beams: the author pours face 1, then uses it as the reference to level face 2 (the beam cannot be levelled twice on its own). V6's XGantry has rails on two faces (top and bottom), so seats there need the same sequence (D-379 gives the X seats on a beam face in V5; check whether V6 keeps two faces).
- Practical: neutral-cure silicone only for the dams (acid-cure rusts steel) - V6 F18 is already "No Nonsense 291 neutral-cure"; use a carbide scribe not a punch in cured epoxy (cracks); tape over the cured seats and rails when painting.
- HIWIN's allowance of 0.13 mm mounting surface variation is quoted in the wiki (faq.txt, Steel.txt) as a service-life figure from a forum post, not verified. D-371's 0.02 mm along a seat is about 6 times stricter; keep D-371 for accuracy (the 0.13 figure is not an accuracy figure). Not verified in a HIWIN or LiMo catalogue: do that before relaxing anything.
- **Before 4 Jan order? yes** (the decision affects riser heights in M12, per the community review).
- **Confidence:** source says so (pour details); the link to D-379 is my inference.

## 11. Accuracy claim: the wiki's best case is 0.03 mm, V6 targets +/-0.02 mm

- **What:** performance.txt says PrintNC builds reach 0.1 to 0.03 mm, depending on squaring, material and time spent, and that the machine suits people with requirements "above 0.03 mm". V6 D-03 sets +/-0.02 mm, justified as "Realistic for DIY EG with good alignment". No measurement by the wiki supports 0.02 on a 3 mm steel frame.
- **V6 today:** D-03 stands; V6 is stiffer than V4 (EG base, 8 mm SHS beam, 6 mm RHS, ground C5 screws), so the wiki figure is a floor not a ceiling. But no thermal or tolerance budget for 0.02 mm was found (the brief already lists 5 C growth as found). Over a 450 mm work area 0.02 mm is 44 ppm; steel grows 11.7 um/m/C, so 450 mm x 11.7e-6 = 5.3 um per C, and a 4 C drift between a cold shed and a warm spindle day would already use the budget (my arithmetic).
- **Do:** Do not quote 0.02 mm to customers or in posts until measured; plan the first accuracy test (3 holes plus the four-point square) as the acceptance test of Phase 1.
- **Cost/effort:** none. **Before 4 Jan order? no.** **Confidence:** source says so (wiki range); arithmetic is mine.

---

## Checked and already covered: not findings

- Four-point squaring, grease amounts and type, antifreeze, no grease fittings, 5 C thermal growth, rail seats missing: already in the brief or in `docs/printnc-community-review.md`.
- Neutral-cure silicone for dams: already F18.
- Painting drawers: D-432 only.
- Z axis falling under gravity: V6 has a brake on the Z motor (24HS34 brake, D-396 and the TVS note), so the wiki's skateboard-bearing end-stop trick is not needed.
- Wasteboard, T-track, MDF: V6 uses a 25 mm 6082 fixture plate with an M8 grid and dowels (D-385), so the wiki's wasteboard advice does not apply. One item to keep: surface the new plate with the machine after tramming (wasteboard.txt) to make it parallel to the XY plane; I found no "skim the fixture plate" step in the repo (searched skim, fly cut), but a 25 mm 6082 plate on a 60 mm EG plinth is probably flat enough to start; this is optional.
- Y1/Y2 dual squaring offset: covered by the four-point method (V4 squaring page already reviewed).
- Troubleshooting101.txt "motors stall": the first checks (current switches, microsteps, steps per unit, remove roller plates and jog) are driver-specific; V6 uses CL57T and LinuxCNC, so only "uncouple the screw and test it free" remains useful (assembly-steps already says to turn the screw by hand).

## Wrong or risky claims in the sources

- **Squaring procedure on grblHAL** (v4__squaring.txt): the page's calculator is on jsfiddle and the `$171` offset is grblHAL-only; V6 is LinuxCNC (see community review).
- **"Deflection will basically double for every 25 mm of increased height"** (wip__FAQ.txt) and **"frame about 5x the gantry weight"** (wip__FAQ.txt): no source or derivation given. By my rough arithmetic V6's frame (EG base about 44 kg + 6 mm plate about 27 kg + two RHS about 25 kg = about 96 kg) over its moving gantry (beam 3584 mm2 x 0.81 m x 7.85 = 22.8 kg plus rollers, Z plate, spindle, wiki's Z assembly weight "about 18 kg") is roughly 2:1, not 5:1. I do not think this is a problem for a base clamped to a bench, but I did not compute the rapid-acceleration inertia force.
- **"HIWIN spec allows 0.13 mm variation in the mounting surface"** (faq.txt, Steel.txt): a quoted forum message, not a catalogue figure; do not use it to relax D-371.
- **"Tap the screw end on a piece of wood so the BK12 slides on"** (v3__assembly__Y-Axis_Mechanics_Assembly.txt): hits a C5 ground screw end and preloaded bearing; not a good method for LiMo's ground screws. Use a sleeve on the inner race and the lock nut.
- **"Steel is about 3x stiffer than aluminium"** (Steel.txt): E 210 / 69 GPa = 3.04, true for equal section; the same page's claim of "ALWAYS the same stiffness, +/-5%" is fine.
- **Pickling with hydrochloric acid, lemon, vinegar** (v4__painting.txt): hazardous or slow; the pickled inside of a tube is left unpainted and rusts, so for V6 use sanding and wire wheel only. The 2 to 3 day vinegar soak is the page's own gentler option.
- **Bits for steel "run without coolant"** (bits.txt): contradicts V6's flood coolant; see finding 8.
- **Cable chain and bellows pages** (Drag-Chains.txt, bellows.txt) are generic: "16 and 26 links for Y and X" is for the V4 Ali kit and not transferable.
- **faq.txt: "No performance loss with 1 block per rail"** is a design-review statement for V4 (3 mm steel), not tested for V6; V6's block count was not checked here.

## What I read and did not read

Read in full or nearly: v4__assembly, v4__squaring, v4__painting, v4__planning, planning, tuning (first half and tramming part), v3__tuning (index), v3__tuning__squaring_x_gantry (first half), performance, Troubleshooting101, Maintenence, EvaluationOfCuts, faq, wip__FAQ (nearly all), wasteboard, Workholding, CAD-CAM__machining, bits, Steel (all but the tolerance tables, skimmed), Build-Guides (nearly all), ball-screws, bellows, Drag-Chains, Fasteners, tools, mods (first 20k of 25k), mods-new (first 7k), mods__epoxy-leveling, mods__air-blast, v3__assembly__rollerplate-alignment, v3__assembly2__yrails_alignement, v3 Y/X/Z mechanics assembly pages (the three long ones).
Only keyword-scanned (warnings, torque, shim, bind): v3__assembly, v3__assembly2, v3 rail prep and gantry rail mount pages, Mounting_Z_Faceplate, Z-Axis_Motor_Mount, v3__painting, v4__purchasing, mods-new second half, steel_in_depth (searched for "chatter").
Not read: v3__metal*, v3__planning*, v3__tuning__stepper_scale_calibration, v4__metal, v4__printing, v4__Fusion, v4__wikitodolist, work_bench_plans, v3__buying*, v3__printing*, mods__FourAxis, mods__PNCPro, mods__Independent-Z-mounted-dustshoe, all Obsolete-Unfinished__* pages, CAD-CAM pages other than machining, the electronics, grbl and controllers folders (other agents' areas).
V6 side: read `docs/assembly-steps.md` and `docs/printnc-community-review.md` in full; `docs/printnc-assessment.md` about 70% (it is the V3 era Fusion log, 18 Nov, and mostly historical); D-383 to D-452 rows (truncated to about 1100 characters each, so some details may be missed); `docs/printed-parts.md` first 60 lines; `.claude/NEXT_PROMPT.md` first 30 lines; `docs/bom.csv` only by search, not read in full. I did not open the Fusion model, so V6 tolerances and bolt holes are taken from the decisions and the BOM text, not measured.
