# 06 BOM and electrical: does the BOM build the machine? (read 13 Dec 2026)

Scope: docs/bom.csv (all 112 rows, full text), bom-review.md, wave1-order-sheet.md, pre-wave1-plan.md, phase1-schedule.md, owner-todo.txt, electrical.md, linuxcnc.md, linuxcnc/type0/type0.ini + spindle.hal, io-list.md, v6-cable-schedule.md, price-check-task-19/20, v6-cost-savings, supplier-messages, stock-metal-sourcing, v6-bench-cutlist, limo-basket, the 12 Dec plan. Plus cad/vendor README, the two motor PDFs, drawings README and the LiMo BK12 end drawing. Outside the repo I read, by curl, only seller pages the BOM itself buys from: LiMo (rail, 1204 screw), Amazon B077KS9LRY (VFD), Amazon B0GMXZVS47 (Euro box). Mesa and StepperOnline pages were not reachable.

Ordered most useful first. "Known" = already in the brief's list, not repeated.

---

## 1. Z axis: the 1204 screw has BK10 ends, but the BOM buys a 12 mm bearing mount and a 10 x 10 coupling

**What.** M05 buys the Z screw as SFU1204 with BKBF10. M13 buys HM12-60-V mounts for X and Z (7001 bearing, 12 mm bore, coupling Ø10-14), and M08 buys D25L35 couplings bored 10 x 10 for "X, Z". A 1204 screw has a 12 mm outside diameter, so it cannot carry a 12 mm bearing journal. A 10 mm bearing seat and about 8 mm drive stub is what BK10 means.
**Evidence.** LiMo 1204 page (curl 13 Dec): "SFU1204 fit BK10+BF10. SFU1605 fit BK12+BF12". bom.csv M05 (line 21, "SFU1204 ... BKBF10"), M06 (22), M13, M08. docs/v5-parts.md:38: PrintNC's own Z (1204) used "Z HM10-57, Z BK10, Z D25L30 8-8mm Coupler". cad/vendor/drawings/README.md flag 1: HM12-60-V holds a 7001. The "Z-style Ø10 x 21.5 drive end + Ø12 x 37 journal" in owner-todo.txt:93-94 and decision D-211 was designed for the 1605 screw of V4/V5. D-246 said "PrintNC Z not used"; D-388 and D-414 brought the 1204 back ("Z stays 1204 x 300") without revisiting M13/M08.
**V6 today.** Not resolved anywhere I read. I could not see the Fusion model, so I do not know what the model draws on Z.
**Decisions checked.** D-390 (X: HM12-60 + inline 24HS40) and D-396 (X and Z inline, Z keeps the 24HS34 brake motor on top) fix the layout but name neither the Z mount size nor the Z screw end; D-414 only says "Z stays 1204 x 300". So no decision contradicts this finding.
**Do.** Before the LiMo order, decide one of: (a) Z mount HM10-60 (LiMo lists it, $18.86 in price-check-task-16.md:197) plus a plain 8 x 10 coupling (screw side 8, motor side 10); (b) Z screw becomes 1605 (then a nut-flange pocket problem, D-246); (c) a custom Ø12 journal on a Ø12 bar, which is not physically possible. (a) is the cheapest. Also confirm the X end (X has a 1605 screw, so HM12-60-V is right there): standard BK12 end is Ø10 x 15 (drawing), but the coupling grips 12.9 of shaft (D-186) and M05 does not say "custom Ø10 x 21.5 end" anywhere (see 2b).
**Cost/effort.** About £0 to a few £ (mount and coupling swap), 30 minutes of checking.
**Before 4 Jan order? Yes** (wrong parts arrive about March, after the sea shipping).
**Confidence.** Source says so (LiMo page and PrintNC list); that no one reconciled it is my reading of the repo.

## 2a. LiMo is closed 28 Jan to 14 Feb 2027; the 4 Jan order straddles it

**What.** The banner on every LiMo page says it is closed 1/28 to 2/14 for Chinese New Year. The 4 Jan order has custom-cut screws (4 lengths) and custom 625 rails. Shipping text on the pages is "sea 15-35 workdays", while the schedule assumes 30-45 and arrival "mid-February to early March".
**Evidence.** limobearing.com/linear-guide-set-hgw15-20-25-30 and the 1204 page (curl 13 Dec): "LiMo will be closed 1/28-2/14 for the Chinese New Year Holiday". phase1-schedule.md "Watch points" (LiMo ... arrive mid-February to early March, measured before the moulds are finished in week 11).
**V6 today.** Not found: grep for "New Year" / "closed" in docs/*.md gives nothing relevant.
**Do.** Order on 4 Jan as planned, write "DDP" in the remark (LiMo's page says it must be requested outside the USA), and ask in the same message for dispatch before 27 Jan. If it is not dispatched by then, arrival moves from the schedule's early March to the end of March or April (my arithmetic: closure ends 14 Feb, plus 15-35 workdays = early March to mid-April), which is right when the base is cast (12 Apr) and the moulds are fixed by "measure the parts first" (weeks 9-11).
**Cost/effort.** Zero.
**Before 4 Jan? Yes.**
**Confidence.** Verified (page text); the delay effect is my inference.

## 2b. Custom shaft ends are not on the order sheet

**What.** Y1/Y2 pulleys (M15) are bored Ø10 and the vendor STEP is 26.2 mm long overall (htd5m_20t_15: 20.7 wide + hub 5.5). The standard BK12 end is a Ø10 x 15 stub (LiMo drawing). A 26.2 mm hub on a 15 mm stub overhangs 11 mm, or needs a custom longer end. The motor shaft is Ø10 x 21 +-1 (24hs40 PDF), so the two pulleys of one belt cannot both sit hub-in at the same belt plane without a custom length. Same for the X screw end (Ø10 x 21.5 was asked for in owner-todo.txt:93).
**Evidence.** cad/vendor/drawings/limo_1605_bk12_bf12_ends.png (Ø10 x 15, M12x1 x 14, Ø12 to 39); cad/vendor/README.md rows htd5m_20t_15 and 24hs40_motor; bom.csv M05 and wave1-order-sheet.md:54 (check column mentions shipping, housing size, code; nothing about ends); phase1-schedule.md watch point "standard BK12 end, so no stub drawings are needed (D-157, D-182)", which predates the belt drives (D-389).
**V6 today.** M05 says "BK12 front / BF12 rear" only.
**Do.** Measure the pulley hub and stub engagement in the model; if the end must be longer, write the drawing into the LiMo checkout note ("custom end machining: leave a note at checkout and email the drawing with the order number", LiMo page) for Y1, Y2 and X. Mark M05 with the exact end lengths.
**Cost/effort.** Zero to small. LiMo said earlier it would machine custom ends if sent a drawing (supplier-messages.md:106).
**Before 4 Jan? Yes.**
**Confidence.** My inference from drawings; the model may already show a longer end.

## 3. Wave 1 total omits UK import VAT on the German StepperOnline parcel (about £60), and the "keep the split cart" conclusion depends on it

**What.** M09, M14 and E04 are priced "DE warehouse, ex UK import VAT/duty on delivery". The Wave 1 sheet counts them at face value.
**Evidence.** bom.csv M09/M14 notes; wave1-order-sheet.md check column ("DE warehouse price ex UK import VAT/duty on delivery"); v6-cost-savings-2026-12-08.md "Checked and Rejected" (all-CN £473.88 vs split £402.43, "£71.45 more expensive").
**Arithmetic.** VAT base = 3 x £61.49 = £184.46 + £34.21 (M14) + £44.04 (E04) + £28.22 shipping + £10.00 est. shipping = £300.93. 20 % = **£60.19**, before any courier clearance fee (not stated anywhere). The comparison that rejected all-CN: split £402.43 had DE items 184.46 + 34.21 + 28.22 = £246.89 -> VAT £49.38 -> £451.81 versus all-CN £473.88: the gap shrinks from £71.45 to £22.07, and all-CN is DDP (no surprise bill) but slower (FedEx 17-23 Dec quoted on 2 Dec).
**V6 today.** Wave 1 £3,164.80 and Phase 1 £4,927.35 exclude it.
**Do.** Add the import VAT (and a clearance fee line once known) to M09/M14/E04, or move M09 and M14 to the CN DDP price (£51.34 each and £28.75, 2 Dec) and re-run the comparison.
**Cost/effort.** About +£60 on Phase 1 as the BOM stands; the all-CN route compared above is +£22 against the split cart once VAT is added to the split (E04 not in that test).
**Before 4 Jan? Yes.**
**Confidence.** Source says so (BOM text); the VAT rate is the standard 20 %.

## 4. Home sensors E10 still the old M12 PNP-NO part; decision D-448 changed it to M8 PNP-NC (ALREADY TRACKED; new part: quantity and range)

**What.** (Tracked in NEXT_PROMPT item 4.) E10 buys 6 x LJ12A3-4-Z/BY (M12, 4 mm, NO). D-448 (12 Dec) says M8, PNP, normally closed. E10 is in Wave 1 (AliExpress, shipping time).
**Evidence.** bom.csv E10 (line 131), D-448 (decisions.md:488), v6-cable-schedule.md "Owner's answers" 4, NEXT_PROMPT item 4.
**V6 today.** E10 not changed; "price to come".
**Also.** Qty 6 is stale: the text says "5 homing incl. Y2 + 1 ATC wheel index (A09)". The wheel is gone (D-250); V6 has X, Y1, Y2, Z = 4 homing, and E27 prints brackets for 4. The two ATC-rack cylinder reeds are separate parts in A12. Sensing range drops from 4 mm (M12) to about 2 mm for M8, which changes the flag gap; the LinuxCNC home inputs need inverting (known to the owner).
**Do.** Replace E10 with 4 + 1 spare M8 PNP NC before the order, and size flag gaps for the M8 range.
**Cost/effort.** About £10; 15 minutes of price search.
**Before 4 Jan? Yes.**
**Confidence.** Verified (repo text).

## 5. VFD S02 (Huanyang GT-2R2G-2): the listing the BOM buys contradicts the design in four places

**What.** From the Amazon B077KS9LRY page (curl 13 Dec, £171.37, in stock):
- "Support brake resistance installation" in one paragraph, and "The VFD does not support brake resistor installation. If needed, contact the seller before purchase for customization" in another. D-417's reason for choosing it names a braking resistor on P+/PB for fast spindle stop; BOM has no resistor.
- RS-485 is "optional MODBUS (RS485) extension" in one place and "RS485 communication port adopting standard international MODBUS" in another. S02/D-417 treat it as built in.
- "Circuit breaker suggestion 25A. Wire specification suggestion 13 AWG" (about 2.6 mm2). The BOM has a C16 MCB, 1.5 mm2 H07V-K (E13) and a 20 A filter. Only the 13 A plug fuse and the real cutting load keep this safe.
- Parameter names are P0.03, P2.02 (GT series), while electrical.md section 6 and spindle.hal use Huanyang HY names PD001-PD165 and LinuxCNC's `hy_vfd`. D-417 says `hy_gt_vfd`. Two answers (`hy_vfd` in two files, `hy_gt_vfd` in D-417).
**Evidence.** Amazon page text; bom.csv S02; decisions.md D-417 (line 458); electrical.md section 6; linuxcnc/type0/spindle.hal:1-13 and 15.
**V6 today.** linuxcnc/type0 still has `hy_vfd` and PD codes. (electrical.md out of date is known; this is the part-level conflict.)
**Do.** Before paying, message the seller (owner sends): "does this unit have RS-485 Modbus built in or need an extension card, and can a braking resistor be fitted?" Decide the LinuxCNC component from the manual that ships, and plan 2.5 mm2 on the VFD input leg C04 (cheap, in the same 10 m roll of cable).
**Cost/effort.** A message; maybe a few £ of cable.
**Before 4 Jan? Yes** (S02 is in Wave 1).
**Confidence.** Verified (listing text). I did not check whether `hy_gt_vfd` exists in LinuxCNC 2.9.

## 6. Phase 1 has an ISO20 pneumatic spindle but no Phase 1 air parts in the BOM

**What.** D-414 says Phase 1 runs "minimal air: regulator + manual drawbar button/valve + bearing air seal". Every air line (P01-P06) is stage 2 and sits in none of the four waves. No compressor appears anywhere in the repo.
**Evidence.** decisions.md D-414 (line 455); requirements.md:22; bom.csv P01-P06 stage 2; phase1-schedule.md waves list; `grep -i compressor docs/*.md docs/tasks .claude` returns nothing.
**Why it matters.** The Jianken's drawbar is spring-clamped; to put the first holder in, release air is needed. The bearing air seal needs air whenever coolant is near the spindle. The bench spindle test (schedule early March) runs the spindle with water only, so air is first needed when the spindle goes on the machine (weeks 23-24).
**Also.** P01, P02, P03 are priced as cheap stand-ins (£10.09, £39.16, £9.29) for genuine SMC parts, so Phase 2 is understated by an unknown amount (the BOM notes say so, v6-cable-schedule.md "Found"). Phase 2 in the CSV sums to £762.17; phase1-schedule.md prints £761.33 and combined £5,688.68 against the CSV's £5,689.52 (difference £0.84; NEXT_PROMPT has the right figure).
**Do.** Ask the owner whether a compressor exists (not in the "owner has" list in the brief). Add a Phase 1 air line (compressor if none, one regulator/filter, one 3/2 hand valve, 6 mm tube, fittings), dated to Wave 3 or 4, so the spindle can be loaded and the seal run.
**Cost/effort.** Unknown (not priced; do not guess). Ask Antigravity for live prices.
**Before 4 Jan? No** (nothing needs it before weeks 20-24), **but put it on the budget now.**
**Status.** D-414 knows Phase 1 needs "minimal air"; what is missing is the BOM line, the compressor question and the wave.
**Confidence.** Verified for the missing lines; need for air in Phase 1 is my reading of how the ISO20 drawbar works.

## 7. Air and water fittings and lengths do not match the parts they connect

**7a. P06 thread sizes are swapped against the SMC parts.** P06's spec says 6 mm x R1/8 and 8 mm x G1/4, but the priced ERGAOBOY packs are 10 x 6 mm x **1/4"** BSP and 10 x 8 mm x **1/8"** BSP. SMC's part codes: AW20-02 / AFM20-02 / AR20-02 / VHS20-02 are 1/4 ports ("02"), VK332-5G-01 and ISE30A-01 are 1/8 ports ("01"). So the 1/8 ports (4 valves x P and A, plus pressure switch, about 9) need 6 mm x 1/8" (the note shows a £8.49 pack exists, B097JZXYWY) and the 1/4 ports on the FRL need 8 mm x 1/4". Evidence: bom.csv P06 line 93; P01-P03; cable schedule A01 (8 x 5 shop air to the shutoff). Do: re-pick the two packs; check port size against `cad/vendor/smc_*.step`. Confidence: SMC naming convention (my knowledge) plus BOM text; not measured in the STEPs. Before 4 Jan: no (Phase 2).
**7b. Tube lengths.** P05: 10 m of 6 x 4 and 10 m of 8 x 5. Schedule says spindle air fittings are all 6.5 bore so take 6 mm tube. Runs A02-A05 are 4 lines to the spindle; the schedule's own figure for a run "from the Y chain on" is 2.6 m (its "Water hoses" paragraph), so 4 x 2.6 = 10.4 m already exceeds the 10 m bought, before the panel-to-Y-chain leg and the two rack-cylinder runs A06/A07: **over 10.4 m needed, 10 m bought**. Evidence: v6-cable-schedule.md "Runs" and "Checks done on paper". Inference, owner to confirm with the routing.
**7c. Hoses (ALREADY TRACKED, NEXT_PROMPT item e).** The schedule already says about 11 m of 8 mm hose are needed against 5 m (S05) and none in S10 (known to the project, NEXT_PROMPT item e; still not corrected). Two additions: (i) S05's pump is a 3000 L/h submersible fountain pump with a UK plug; the BOM lists barbs for 8 mm hose x 1/4" (for the flow switch) but no adapter from the pump's own outlet to 8 mm hose (I did not open the eBay listing; fountain pumps of this class normally have a 1/2" or 3/4" outlet, my inference); (ii) the hose outside diameter is 13-14 mm, against "8 mm x 1/4 barbs" and a Ø9.0 spindle barb, which is fine for push-on but needs a clamp, and the 12 clamps (10-16 mm, S05) cover that.
**Before 4 Jan? No** (S05 is in Wave 1, but hose is the cheap part: add the length when S05 is re-priced).

## 8. The Z brake's hardwired e-stop path has no part in the BOM, and E06 reads as finished (ALREADY TRACKED as D-446 / schedule question 1; new part: E25 and the fall risk)

**What.** electrical.md and linuxcnc.md section 3 still route the brake through safety relay output 23-24 (D-93). E06 (XPSAC5121) was dropped to £0 on 8 Dec. The owner's answer D-446 (cable schedule "Owner's answers" 1) says a cheap relay or aux block is fine, "Open: the part". With the PC hung and an e-stop pressed, the contactor drops the 48 V but Mesa OUT1 can still hold the brake released, so Z (about 8 kg spindle plus plate, 1204 screw back-drivable) is free to fall.
**Evidence.** bom.csv E06 (line 123), E07, E25; electrical.md section 2; v6-cable-schedule.md "Owner's answers" 1.
**V6 today.** No line for the LADN aux block, second contactor or safety relay. E25 (TVS) is bought for a contact that no longer exists in the BOM.
**Do.** Pick one of the three candidates (aux block clipped on E07, a second 24 V contactor, a cheap dual-channel safety relay), add its line to Wave 1. The two cheap options need the second wired to the same NC e-stop chain.
**Cost/effort.** Unpriced (Antigravity was asked on 12 Dec; answer not read).
**Before 4 Jan? Yes** (E07 is in Wave 1; the aux block must match its frame).
**Confidence.** Verified (documents); the fall risk is an engineering inference.

## 9. Motor, encoder and spindle connectors and cables are not in the BOM

**What.** The motors have pigtails of only about 300 mm ending in a GX16 4-pin female (motor) and a DB15 male (encoder); the brake motor adds a brake lead. The bulkhead is GX20-4 (motor) and GX16-6 (encoder). The cable between bulkhead and motor needs the mating GX16 male and DB15 female ends. E14 ("Cable chain and shielded motor cables", £16.09) prices only 1 m of chain; "Shielded motor cable NOT priced". Eight runs (4 motor, 4 encoder) of unknown length, plus the spindle-side plug, are missing. The cable schedule marks C12-C15 and C50-C53 "E14, not priced".
**Evidence.** cad/vendor/24hs40_motor.pdf (GX16 FEMALE, DB15 MALE, TRVV 4x0.52, TRVV 6x0.22, 2-300 pigtail) and 24hs34_brake_motor.pdf (4-pin GX16, 15-pin DB, 2-300 brake leads); bom.csv E14, E29, S04; schedule rows C12-C15, C50-C53.
**V6 today.** Phase 1 hint "stepper cables in motor kits / E14 (D-416)": I could not check whether the 1-CL57T-S40-V41 kit includes extension cables and their length (StepperOnline blocked). The schedule says the spindle cable needs about 3.6 m, 5 m bought, but the chain needs about 1.45 m against 1 m bought.
**Do.** Read the StepperOnline kit page for the included cables; then price extension cables with the matching plugs (or build from the motors' own TRVV cable, which is the high-flex type) for 8 runs + the spindle plug; chain length to 1.45 m or more (already in the schedule).
**Cost/effort.** Unpriced; a likely line of tens of pounds, not a guess of the figure.
**Before 4 Jan? Yes for the check; cables can be bought later**, but E29 (the GX connectors) is in Wave 1 and the plug family must be settled with it.
**Confidence.** Verified (motor PDFs and BOM text).

## 10. Rail screws for HGR15 (Z and ATC) are not in the BOM; X03 is a stale lot

**What.** Count, not a missing line: two HGR15 sets (Z, and A12's ATC rails) need 4 rails of 350 mm. HGR15 rails take M4 screws (my recall of the HIWIN catalogue: M4 x 16, 60 mm pitch, so about 6 per rail, about 24 in all; the repo gives only the HGR20 value, M5 x 16, in cad/vendor/README.md). X03's note says its M5 x 20 stock "remains for the Z rails", which would not fit an M4 rail bore. X18 has 16 x M4 x 12 and 10 x M4 x 20, X21 has M4 x 16 only for the X-roller walls; X18 counts "(+ 2Z/carriages A2)" are marked as extra, but none is assigned to the HGR15 rails. Check the model's count of rail bolts on the Z plate and the ATC rails against those M4 lines.
**Evidence.** bom.csv X03 (line 189), X18, X20, X21, M03, A12; README HGR20 row (M5 x 16).
**Also.** X03 (£31.33, dated 20 Nov) is mostly superseded: X20 buys the 44 M5 x 20 rail screws; X21 buys the structural M5/M6/M8; X03's M6 x 20 (50 A2) and M8 x 25 (50) have no V6 user in X18 or X21 (X21 uses M8 x 45). Its own note refers to "G05" and "v3 Z plate", which are gone.
**Do.** Replace X03 by one line "M4 x 16 SHCS x 30 (Z 12 + ATC 12 + spares)" after checking the HGR15 spec sheet in the LiMo rail kit; drop the M6/M8 lots unless the model counts need them.
**Cost/effort.** Probably a net saving up to the £31.33 minus a few £; confirm hole counts in the model (hole pitch 60 mm).
**Before 4 Jan? No** (Wave 2).
**Confidence.** M4 x 16 for HGR15 is my recall, not in the repo (low to medium); the X03 staleness is verified.

## 11. Spindle cable S04: RVVP is not for drag chains (ALREADY TRACKED in the schedule and plan Task 4 step 8; new part: hold the line on 4 Jan)

**What.** S04 is 4 x 1.5 mm2 RVVP screened, £21.49. The schedule's size table says one maker says RVVP is "not for drag chains (use RVVSP)", and the cable moves through both the Y and X chains. It is also 10.8-11.0 mm OD with a 65 mm bend radius, more than the 55 mm chain radius the BOM prices.
**Evidence.** v6-cable-schedule.md "Sizes" table; bom.csv S04, E14; high-priority plan Task 4 step 8.
**Do.** Do not buy S04 on 4 Jan; buy a flexible screened 4 x 1.5 (chain-rated) cable once the chain size and radius are chosen. A flexing solid-strand PVC screen cable is the usual cause of broken spindle phases and a screen that fails and lets VFD noise into the Mesa.
**Cost/effort.** Unpriced; same order of cost as S04.
**Before 4 Jan? Yes (hold the line).**
**Confidence.** Source says so (the schedule quotes it; I did not open the maker PDF).

## 12. Things V6 needs that have no BOM line at all (by sub-system)

I searched bom.csv for each; "none" means no row, in any stage.
- **Cutting tools:** none. income-plan-2027.md:94 says "to price". No end mills, drill or engraving cutters, and none for aluminium. ER16 collet set is 1-10 mm in whole mm, so check whether the 1-10 mm set covers a 3.175 mm (1/8") shank: ER16 collets cover a range of about 1 mm each, so it probably does; check the set's list.
- **Workholding:** D-51 designed for "a small precision vise". Only the fixture plate (M11, 54 x M8 grid, 8 x M8 x 45 hold-downs in X21) is bought. No clamps, step blocks, T-nuts or vise.
- **Measuring and zeroing:** tool length setter A05 (stage 2, "place not set"). **No workpiece touch probe or edge finder** (io-list.md draft had "touch probe"); with a +-0.02 mm target that is the zero reference. electrical.md leaves TB5 "probe" spare.
- **Coolant fluid:** none (no concentrate for the 30 L sump, no refractometer, no tramp-oil handling). Antifreeze was known; fluid is not the same thing.
- **Assembly tools:** none listed. The Y and X roller plates need hand drilling and tapping by the owner through printed jigs (D-426, D-431): M17 says 16 x M5 and 32 x M4 holes, M18 4 x M5 and 10 x M4, so about 20 M5 and 42 M4 tapped holes in 6061 (62 in all). No M4/M5 taps, tap drills (3.3, 4.2), tap handle, cutting fluid, or hardened drill bushes for the PETG jig (PETG alone wears and drifts). Also no thread-locker or anti-seize, hex key set, torque wrench, or lifting aid for the base plus plate (about 71 kg: 44 kg EG + 27 kg plate by my arithmetic: 810 x 710 x 6 x 7.85 = 27.1 kg), though Task 6 of the plan names a "hoist" for the rehearsal.
- **Mains side:** no plug or 3-core mains flex for the inlet lead (C01, C02 "not in BOM"); no brake-resistor if the VFD can take one; the 3rd PowerCON outlet (E28 has one IN and one OUT; the schedule wants a second OUT for the S05 pump, C08, "to add"); no 48 V wiring line (C11).
- **Spindle plugs:** the Jianken's own power and sensor connectors and their mating plugs. The drawing PDF I read has no connector data, and I do not know if the spindle comes with plugs.
- **Air:** see 6 (compressor, Phase 1 regulator).
- **Enclosure/bench:** drawer-front black paint (known, D-432). The bench has no machine-to-bench fixing hardware (T17 pads exist but see 14).
**Before 4 Jan?** Only the zero/workholding/cutters are "choose when the machine moves"; none need Wave 1.
**Confidence.** Verified for "no row"; whether the owner already holds the tools is not recorded (brief says hand tools and a pillar drill only).

## 13. JLCCNC lines depend on a quote and promo that will not exist on the Wave 4 date, and A12's shipping is not carried

**What.** M12 is priced from a 8 Dec quote, "11-day DHL Express DDP, est. ship 21 Dec 2026", £229.31 including £108.10 combined DHL for 8.84 kg shared with A12's 4-piece rack pack. In phase1-schedule.md M12, M17 and S06 are in Wave 4 on 29 Mar. A12 (Phase 2) is in no wave, so the shared box will not happen: A12 would need its own DHL shipment, which is not in the BOM. M17/M18's price relies on a "January 10-piece Special Deal allowance", 19 candidates for 10 places, split undecided (plan Task 4 step 2; NEXT_PROMPT item 1). A12's price includes a second LiMo HGR15 set (£22.08, 2 x 350 mm) but M03 is the Z set only, so it needs either the 4 Jan LiMo parcel or another LiMo shipment, whose shipping is in no line (LiMo's own USA table starts at $39 for 2.5 kg air).
**Evidence.** bom.csv M12, M17, M18, A12; phase1-schedule.md wave table; high-priority plan "Order" paragraph ("order M12, M17, M18, A12 only after Task 6 passes").
**Do.** (i) Put the A12 HGR15 set in the 4 Jan LiMo basket (M03 qty 2 sets) to avoid a second shipping fee; (ii) decide whether M12/M17/M18 and A12 ship together (then they are all Wave 4 or later and the quote must be redone) and re-quote on the real date; (iii) ask JLCCNC whether the Special Deal is monthly, since the schedule orders in March.
**Cost/effort.** Unknown until quoted; the schedule's budget will move.
**Before 4 Jan?** (i) yes, (ii)/(iii) no.
**Confidence.** Source says so (BOM text and schedule); the promo behaviour is my inference.

## 14. Electrics: smaller sizing checks

- **48 V PSU inrush on a C6 MCB** (extends the known HDR-150-24 case). E04 S-500-48 is a 500 W unbranded supply on the contactor's third pole behind a C6 breaker. A 500 W switched-mode supply often draws a much larger switch-on pulse than a 150 W one, and the contactor closes onto a cold supply every time the machine is switched on. Do: check the S-500-48 spec for inrush before wiring; a C10 on that leg, or an NTC, is the usual fix. Source: electrical.md section 1 diagram, bom.csv E04/E17. Confidence: my inference (inrush figure unseen, StepperOnline blocked).
- **48 V PSU current against four drives.** 4 x 24HS motors at 5.00 A per phase (24hs40 PDF, 24hs34 PDF); CL57T range 0-8 A. If the commonly quoted rule "supply current = 0.5-0.7 x phase current per motor" holds (stated by many stepper makers; I have not found it in the repo), 4 x 5 A x 0.5 to 0.7 = 10 to 14 A against 10.5 A. Idle holding current is far lower (closed loop), so it will work, but there is no margin for X, Y1, Y2 accelerating together. Confidence: low.
- **GX connector current.** The motor's own plug is a GX16 4-pin (PDF), so the bulkhead GX20-4 is no weaker than the motor end. Still, the E29 listing's rated current is not in the BOM and the motors are 5.00 A per phase; a quick look before the 4 Jan order (E29 is in Wave 1). Low priority.
- **Wire.** E13 buys 10 m of 1.5 mm2 BVR for mains: C04 (C16 to filter, contactor, VFD) at the seller's 25 A / 13 AWG advice for the VFD (see 5) needs 2.5 mm2. About 1.5 m of 2.5 mm2 would do.
- **Contactor.** LC1D09 has 3 power poles; the design uses all three (L and N to the VFD, L to the 48 V PSU), so a 4th pole for a second 48 V leg or a seal-in is not available; aux contacts come with the LC1D09 (1 NO + 1 NC) and E06 needs both. Fine, but no spare.
- **Third breaker.** The schedule says the S05 pump runs "from a third breaker". E17 buys exactly 3 MCBs (C16 + 2 x C6) and both C6 are already allocated (48 V leg; 24 V PSU, fan, pump relay). If "third breaker" means a 4th, add one; if it means the 24 V C6, S05 is on the same breaker as the Mesa's 24 V supply and a pump fault would drop the control power. Evidence: bom.csv E17; schedule C06, C08; electrical.md section 1.

**Do / Before 4 Jan / Confidence for section 14:** Do: read the S-500-48 and E29 sheets, fix the breaker or add an inrush limiter, 2.5 mm2 on the VFD leg, decide what "third breaker" means. Cost: a few £. Before 4 Jan: yes for E29 and the PSU check, because both are Wave 1. Confidence: my inference throughout (low) except the MCB/PowerCON counts, which are verified from the BOM.

## 15. Lines that no longer belong to V6, or text that is stale

- **A01** (8 ISO20 forks, "8 fit at r 89 (D-255)"): ATC-wheel text. V6 has a 14-tool rack of 7 fork pairs (plan Task 3). Reword to "7 pairs".
- **T17** (3 base support pads, "from the F07 40 x 10 bar, no cost"): F07 is not in the BOM, and the note itself says the cast-tub support plan is obsolete. The base is now a 6 mm plate on a 36 mm plywood top. Either define the pads or drop the line.
- **F14** vibration table: "run from the spindle kit VFD (S08)". S08 was dropped (D-414); the VFD is S02 (and it is the machine's VFD).
- **E10** (see 4), **E13** (title: "30 terminals + 5 end stops"; the priced pack is 20 UK2.5B + 2 clamps), **E22** (dropped, £0, still a row).
- **M13** title "replace the Z and X BK12" vs M06 "Z uses BKBF10"; **M08** "(X, Z, Y)" and "Y" in the title though the notes say Y is belt-driven.
- **S10, three mismatches (price_listed column).** (1) It buys "Screwfix 40mm x 3m pipe" (£4.88) while the spec, price-check-task-19 #5 and the bench model use a straight vertical Ø50 drop pipe from a Ø50 strainer, and a Ø65 bench cutout; a 40 mm pipe is not the Ø50 drop. (2) It still buys "4 x 1/4" nozzles" (£12.79) and a G1/8 barb, but D-434/D-443 replaced Loc-Line nozzles with printed jets on a collar fed by one inlet; nozzles are no longer needed, the barb is. (3) The title says a 600 x 400 x 270 Euro box, the spec and the bench model say 250; the Auer 56 L box bought (EG 64/27, B0GMXZVS47) is 600 x 400 x **270** outside, 570 x 370 x 265 inside (Amazon page). 20 mm taller than the bench cutlist (v6-bench-cutlist.md "rotated 400 W x 600 D x 250 H"). Probably harmless (lots of height), but update the model and the Ø50 drop.
- **docs/bom-review.md**: a V4-era table (£5,294.87, F07, E06 "used Pilz", E19/E20, S08, wheel parts). It contradicts bom.csv on every line; delete or stamp "history".
- **docs/io-list.md** is flagged out of date by its own banner; **owner-todo.txt** still says the backplate is "820 x 310" (BOM and cable schedule: 330) and keeps a Job 1-6 block from Nov (V3/V4 ballscrews, "G08 dowels") above the live items.
- **phase1-schedule.md:** Phase 2 £761.33 and combined £5,688.68 are 84p below the CSV. "Spindle price £217.39" and "8-9 weeks shipping" in the watch points are from the G-Penny kit, which D-414 dropped; the spindle is now the Jianken ($1,500 DDP, quote said 6 working days to make + about 15 to ship).
- **linuxcnc.md / type0.ini:** old 3-joint machine, `num_stepgens=3`, 320 steps/mm on all axes. Z is 1204 (4 mm lead): 1,600 / 4 = **400 steps/mm**; Y needs two joints; spindle.hal "G-Penny" text. (Known as "config not updated", task 19; the Z scale is the one that bites when the Z brake motor is first jogged.)
- **N01:** price-check-task-20.md shows the chosen 265 mm bellows at "3 left" on 12 Dec; four are needed. 245 mm had 5 left. If Phase 2 buys later, the cheap AliExpress item may be gone; Amazon 245 x 4 is £39.40 (not checked for the 1500 length question).

**Do / Before 4 Jan / Confidence for section 15:** Do: edit or delete each line (A01, T17, F14, E10, E13, M13/M08 titles, S10 nozzles and pipe, bom-review.md, io-list.md, phase1-schedule.md). Cost: saves a little (S10 nozzles £12.79; X03 up to £31.33). Before 4 Jan: only E10 and E13 text matter (Wave 1); rest later. Confidence: verified (text comparison).

## 16. Prices stale or uncertain for the 4 Jan order

- Dated before 4 Dec, in Wave 1: E01 Mesa 5 Nov (€309.31 = £257.74 "incl import VAT", "owner-confirmed price, not yet bought"; the store page would not load for me); E25 8 Nov; M13 17 Nov ("not re-read: LiMo 403 to curl", though LiMo does load by curl today); M08 24 Nov; and M01/M02/M03/M05/M09/M10/M14/E05/E23/E28/E30 on 2 Dec. The owner's own plan already says re-check on 28 Dec to 3 Jan. 
- **S01 Jianken $1,500 "VAT & duty included":** the only written quote in the repo is 18 Nov: $1,200 + $260 DDP = $1,460 with "tariff and customs duties are covered" and nothing on import VAT (supplier-messages.md:149-154). The 8 Dec $1,500 is "owner-confirmed" with no document. Ask Wafer for the invoice line before paying; import VAT at 20 % on £1,154 would be about £231 (my arithmetic: 1,154.36 x 0.2 = 230.87) if it is not included. Also the nose-to-flange gap and pull stud are open (known).
- Wave 2 bench lines dated 8 Nov (T02-T13, X10, X06) are 5 weeks old; B&Q ply at £37.30 a sheet looks low to me but I did not check.
- E32 unpriced and E33 estimate; M17/M18 unpriced (known).
- LiMo sea shipping $129 is from the old 3-screw basket (Checkout 7); the parcel is now 4 screws plus 3 rail sets (LiMo's own USA sea table: 10-22 kg $99, 22-30 kg $139; the UK figure depends on parcel weight). Known as "not re-checked".

---

**Do / Before 4 Jan / Confidence for section 16:** Do: on 28 Dec to 3 Jan re-check the Wave 1 rows listed; ask Wafer for an invoice line that states import VAT. Cost: none; the S01 VAT question is worth about £231 if the answer is no. Before 4 Jan: yes. Confidence: verified for the dates and quoted text; the £231 is my arithmetic.

## Checked, no finding
- **Belt and pulleys (M15/M16):** 20T HTD 5M pitch diameter 20 x 5 / pi = 31.83 mm; for 1:1 the belt length is 2C + pi d = 2 x 99.62 + 100.0 = 299.24 mm against the 300 mm (60T) belt, 0.76 mm of slack, well inside the +-4 mm slots. Pulley bore Ø10 matches the motor shaft Ø10 (-0.012) and the BK12 stub Ø10 (-0.015); length of the stub is finding 2b.
- **Screw lengths X/Y:** 725 mm; end machining at the BK12 end is 15 + 14 + 39 = 68 mm, BF12 end 11 mm plus its groove; nut 100 mm (DFU1605). Thread left about 725 - 68 - 20 = 637 mm, less the 100 mm nut = about 537 mm, over the 450 mm travel (arithmetic; the 20 mm BF allowance is my assumption). Z 300 mm: I could not do the same sum, because the 1204 end sizes are not in the repo; if the ends use about 60 mm and the nut is about 42 mm, the thread left would be about 300 - 60 - 20 - 42 = 178 mm against 220 mm travel. Treat as a question for the model, low confidence.
- **Pump against tank (S10):** the pump lifts 3 m at most (88th handover "Found, not fixed" 5, already tracked). Static lift is from the sump top Z -461 to the collar inlet Z 480 = 941 mm, about 31 % of the 3 m maximum, before 4.2 m of 8 mm hose and the jets; only the PETG flow test can settle it (plan Task 2 step 4b). The Euro box is 56 L gross, about 30 L working: pump 3000 L/h (50 L/min) at zero head would turn the working volume over in about 36 s, so the bypass valve (bought) is needed. No finding beyond the known one.
- **PSU current:** HDR-150-24 6.25 A against a 24 V budget under about 1 A plus 0.6 A of Phase 2 valves (electrical.md), fine. 7I76EU outputs 500 mA each, valves about 167 mA, fine.
- **Mesa channels:** 4 step/dir channels used of 5; outputs: enable, brake, pump, 5 valves = 8, fits TB6's 8 plus TB5.
- **Connector pin counts:** the schedule's own check; three short, already listed there.
- **Duplicated prices:** I found no line priced twice. The A12 HGR15 set (£22.08) is inside A12 only; M03 is the Z set only. F02 is £0 and covered by F01. The only drift is P01 (£10.09 vs the £6.50 in its note) and P03 (£9.29 vs £8.96), unexplained.

## Wrong or risky claims in the sources

1. bom.csv S02 / D-417: "standard RS-485 Modbus ... typically supports a braking resistor". The seller's own page says both yes and no on the resistor and "optional" on RS-485.
2. bom.csv M06: "X and Z BK12/BK10 are not used (replaced by HM12-60-V)". For Z with a 1204 screw the HM12-60-V cannot take the screw end (finding 1).
3. v6-cost-savings-2026-12-08.md "Checked and Rejected": "all-CN is £71.45 more expensive". It compares a DDP price to a price with import VAT left out (finding 3).
4. electrical.md section 6 and spindle.hal: Huanyang PD-code table and `hy_vfd`, for a GT-2R2G-2 whose listing shows P0.xx parameters.
5. electrical.md section 2 / linuxcnc.md section 3: Z brake "hardwired through safety output 23-24" while the safety relay is not in the BOM.
6. phase1-schedule.md watch points: "LiMo ... arrive mid-February to early March". Ignores LiMo's 28 Jan to 14 Feb closure.
7. phase1-schedule.md: spindle "£217.39 + shipping", "8-9 weeks" (G-Penny kit, dropped).
8. io-list.md "E-stop status ... touch probe" (old; V6 has no probe row).
9. bom.csv X03 says its M5 x 20 "remain for the Z rails": wrong screw for HGR15 (finding 10).
10. v6-cable-schedule.md uses "third breaker"/"third PowerCON OUT" for S05; BOM has 3 MCBs all allocated and 1 PowerCON out (finding 14).

## What I read / did not read

Read: bom.csv (every row; my first dump left out the source, price_listed and link columns, so I read price_listed afterwards only for P05, P06, S04-S06, S10, A05, A12, E13, E14, M12 and N01, and for Wave 1 rows through the order sheet; price_listed of the T, X, F rows was not read), bom-review.md, wave1-order-sheet.md, pre-wave1-plan.md, phase1-schedule.md, owner-todo.txt, electrical.md, io-list.md, v6-cable-schedule.md, limo-basket.txt, price-check-task-19.md, -20.md, v6-cost-savings-2026-12-08.md, stock-metal-sourcing.md, v6-bench-cutlist.md, supplier-messages.md (to the end of section 8), linuxcnc.md (sections 1-7), linuxcnc/type0/type0.ini, the first 40 lines of spindle.hal, the 12 Dec plan (to Task 6), NEXT_PROMPT.md, cad/vendor/README.md and drawings/README.md, both motor PDFs (text), the BK12/BF12 end drawing, selected lines of decisions.md (D-51, D-246, D-388, D-389, D-410, D-411, D-413, D-414, D-417, D-426, D-442, D-448, D-450-D-452).
Fetched: LiMo rail and 1204 pages, Amazon VFD and Euro box pages.
Not read: machine.hal, hm2.hal (only the source/sink lines), postgui.hal, panel.xml, shutdown.hal, tool.tbl, sim/; the rest of decisions.md; HANDOVER.md; docs/tasks/*; eg-mix-test-plan.md (I did not check the epoxy percentage arithmetic: F01's 5.62 / 6.01 / 6.41 / 6.78 kg for 10 / 11 / 12 / 13 % does not scale linearly with percent, which someone who owns the EG area should check); Fusion model (no access); the Jianken drawing beyond its data table; StepperOnline, Mesa, RS and AliExpress pages (blocked or not allowed); the Antigravity outbox files named in NEXT_PROMPT (relay, plugs, M8 sensors, spindle air ports).
Everything marked "my inference" or "my knowledge" is not in the repo and should be confirmed against the maker's sheet before it is acted on.
