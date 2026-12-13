# 05 - docs/decisions.md audit (D-01 to D-452): lost, contradicted, left open

Reader: Claude (decisions area). All of `docs/decisions.md` read (lines 1-493, in ranges). Checked later items against `docs/bom.csv` (parsed with Python), `docs/requirements.md`, `docs/open-questions.md`, `docs/supplier-messages.md`, `docs/v6-cable-schedule.md`, `docs/v6-cost-savings-2026-12-08.md`, `docs/tasks/README.md`, `.claude/NEXT_PROMPT.md`, `docs/linuxcnc.md`, `docs/income-plan-2027.md`, `docs/curing-heat.md`, `docs/eg-moulds.md`. Handover archives were only grepped.
Not repeated (already known): epoxy rail seats D-342/D-363/D-371, 25x77 chain, spindle screen, antifreeze, RCD, HDR-150 inrush, no grease, 5 C growth, bucket warming, electrical.md stale, four-point squaring.

Key pattern: from 8 to 12 Dec a batch of BOM "cost-reduction swaps" (`docs/v6-cost-savings-2026-12-08.md`) was applied to `bom.csv` with no D-number. Several of them quietly undo V1-V5 requirements (findings 1, 2, 7, 8). `decisions.md` is silent on them, so a reader of decisions.md alone thinks the old rule still stands.

---
## A. REALLY LOST or left open (no later decision replaces it)

### 1. Z-brake hardwire and dual-channel safety relay were dropped by a BOM swap; D-446(1) wants them back but nothing is bought
- **What:** V1-V2 decided a dual-channel safety relay (D-35, D-84: "E-stops 2 NC for the dual-channel relay") and a Z brake hardwired through its contacts (D-93, "closes open question 14"). V6 kept the XPSAC5121 (D-409 "E06 at owner-confirmed £98.99"). On 8 Dec the BOM replaced it by "hardwired latching circuit on the E07 contactor aux, no separate safety relay" for £0.00. On 12 Dec D-446(1) says the Z brake must be hardwired again ("the XPSAC5121 went only because of its price"), part "open until priced".
- **Chain:** D-35 -> D-84 -> D-93 -> D-409/D-413 (still XPSAC) -> [8 Dec BOM swap, no D-number] -> D-446(1) (open). `open-questions.md` "Closed" list still says "Z brake hardwiring: done (D-93)". `requirements.md` Control row still says "Safety relay XPSAC5121 (E06)". `bom.csv` E08 still says "2 NC needed for dual-channel E06".
- **Evidence:** `decisions.md:116` (D-93), `:107` (D-84), `:490` (D-446); `bom.csv` E06 row ("no separate safety relay", saves £98.99); `v6-cost-savings-2026-12-08.md` section 1 row E06; `v6-cable-schedule.md:44` (C21 "Mesa OUT1 through the safety contact", "not in BOM") and `:167` (a single contactor that welds shut still leaves the drives live; candidates: Schneider LADN aux block, second 24 V contactor, cheap dual-channel safety relay); `.claude/NEXT_PROMPT.md:22` (relay still to be put to owner).
- **V6 today:** E06 = single latching circuit on E07 (LC1D09BDC, "Genuine not verified", BOM E07). No Z-brake contact line in the BOM. E15 door switch "CZ-93B key interlock, No safety standard stated".
- **Do:** Decide the part now and give it a BOM line before the wave-1 electronics order: a second contactor or a small dual-channel safety relay (the XPSAC5121 was £98.99; the cable schedule lists cheaper options). Write one D-number that replaces D-35/D-93 wording, and fix the three stale lines above. Wire the Z brake coil (+ E25 TVS) through it, and decide whether E15 must be in the same chain.
- **Cost:** £11 to £99 depending on part; 1 session.
- **Before 4 Jan order?** Yes (E06/E07/E08 are wave 1; the cabinet is wired weeks 3-6).
- **Confidence:** verified (documents); the safety judgement is mine.

### 2. Post-cure tent downgraded from 50 mm PIR to foil-backed cardboard, with no heat-balance (D-124 / D-129 vs F22 / F23)
- **What:** D-122/D-124/D-129 require 16 h at 50 C after at least 48 h at 18 C or more (Tg 74 C instead of 57 C room-cured), in a tent of "50 mm foil-faced PIR board", heater 500 W-1 kW, "polystyrene is unsuitable at 50 C". On 9 Dec BOM F22 became "owner foil-backed cardboard box" (drops the PIR, -£45) and F23 a 500 W domestic oil radiator through the Inkbird (F24). No D-number.
- **Arithmetic (my estimate, assumptions stated):** tent about 0.9 x 1.0 x 0.5 m, 3.0 m2 of wall excluding floor. Cardboard + foil R about 0.25 m2K/W (5 mm corrugated at about 0.06 W/mK + air films) so U about 4 W/m2K. Loss at 50 C inside, 5 C outside = 4 x 3.0 x 45 = 540 W; at 12 C outside = 456 W. The radiator is 500 W, so the box cannot hold 50 C in a cold shed. With 50 mm PIR (k about 0.022) U about 0.4 and loss about 54 W, which is what D-124 sized for. The post-cure is planned for April-May nights below 18 C (`curing-heat.md:53`).
- **V6 today:** `bom.csv` F22 (4.99), F23 (0.00), F24 Inkbird ITC-308. F01 Ampreg 30 is the only structural resin.
- **Do:** Either restore insulation (one sheet of 25-50 mm foil-faced PIR, about £25-45) or log a cold-box test with the Inkbird before the pour day (the thermostat shows whether 50 C is reached). Keep the oil heater away from the cardboard.
- **Cost:** £0-45.  **Before 4 Jan?** No (castings are March-May), but price is now.  **Confidence:** inference (U-values are textbook, not measured).

### 3. No place for the tool-length setter now that the ATC spindle is Phase 1 (D-19 lost with the rack carrier)
- **What:** D-19 put the setter on the rack carrier, "measures each tool right after pickup". Its place died with the wheel/carrier. BOM A05 says "Place not set: the old rack carrier (D-19) is gone" and is Phase 2; cable schedule C61 "place not set, Phase 2". But D-414 moved the Jianken ISO20 spindle and 8 ER16 holders to Phase 1 (manual changes), so every manual tool change in Phase 1 needs a length reference. D-19's replacement was never decided.
- **Evidence:** `bom.csv` A05 (stage 2, £16.49); `v6-cable-schedule.md:64`; `decisions.md:42` (D-19), `:455` (D-414).
- **Do:** Choose a spot (a fixed setter on the plinth beside the fixture plate, inside the Z-reach and outside chip fall; or a rack-carrier position), record it as a D-number, and move A05 to stage 1. Without it the target +-0.02 mm has no tool-length method; the X01 dial test indicator is the only fallback.
- **Cost:** £16.49 already priced; one placement decision.  **Before 4 Jan?** Yes for moving to stage 1 (cheap, AliExpress); placement can follow.  **Confidence:** verified.

### 4. Fixture plate and base hardware named in decisions but absent from the BOM (inserts, dowels, studs)
- **What:** D-385 (live): 32 x Ø8 H7 dowels, 8 x M8 hold-downs into "cast-in inserts", 9 x 6 M8 grid. D-383/`tasks/README.md:14`: `YFrame` on a 6 mm plate "with 12 x M8 shear studs". D-237/D-239 had the insert part (M8 x 24 hex connector nuts, X15) and back-plugs (X17); D-118 the insert prep rules (abrade, degrease, plug threads from the back, short anchor screws, no welding, resin-rich fine mix tamped under). In the BOM: `X21` has 8 x M8 x 45 hold-down screws but no inserts, no Ø8 dowel pins, no H7 reamer, no M8 tap, no studs. A grep of `bom.csv` for "stud" finds only pull studs (S06); "dowel"/"hold-down" only M11 spec text, F19 and X21.
- **V6 today:** `eg-moulds.md` (status line: "notes for mould drawings tasks 10 and 11") is V2 text; nothing V6-specific carries D-118/D-120. D-383 even says "embedded steel Y-pads and ATC rail strips", but G16 notes "80x8 cast-base Y pads not bought (D-393)" and ATC strips are 20x6 x 2 x 360 (G16).
- **Do:** (a) Add BOM lines: 8 hex inserts (or other M8 insert) + 8 plugs, 32 dowels (Ø8 h6/m6, about 32 pcs), Ø8 H7 reamer, M8 tap; (b) decide how the 12 shear studs are fixed to the plate (screw-in, not welded, per D-118 / "no weld stress") and add them; (c) write one V6 mould note that restates D-118 (abrade, degrease, plug, tamp fine mix under flat inserts, vent holes) for the plinth inserts, the ATC strips and the studs.
- **Cost:** about £30-60 of parts (my estimate, unpriced); half a session.  **Before 4 Jan?** The inserts and studs are needed at the pour (March-May), but the dowels, reamer and any AliExpress items should join a wave-1/2 basket.  **Confidence:** verified for the missing lines.

### 5. 6000 rpm floor (D-417) has no source; the datasheet check was never closed
- **What:** `open-questions.md:76` Q19 "Spindle minimum rpm (config uses 6,000). Who: owner, from the spindle's sheet" and `linuxcnc.md:31` "CHECK the minimum on the spindle sheet" were never closed. D-417 then "enforces 100 Hz (6,000 RPM) minimum" and gives only a VFD torque reason. `income-plan-2027.md:157-160` accepts the consequence: Ti only with 2-4 mm cutters.
- **Why it matters:** surface speed at 6000 rpm = pi x D x rpm: Ø10 = 188 m/min, Ø6 = 113 m/min, Ø3 = 57 m/min. Fine for carbide in aluminium and mild steel, wrong for large HSS drills/cutters, tapping, stainless, tool steels and Ti. D-39 and D-40 chose the R24 spindle "better for steel and brass" and "cutters up to 10 mm".
- **Do:** Ask Wafer (Jianken) in the open thread (`supplier-messages.md` section 7, pull-stud question sent 12 Dec) for the minimum continuous rpm and the torque curve; if there is no floor, lower the floor in the VFD/LinuxCNC config to what the sheet allows.
- **Cost:** free.  **Before 4 Jan?** No (config), but ask now while the reply is awaited.  **Confidence:** the gap is verified; the rpm-vs-material statement is my arithmetic.

### 6. HM12-60 footprint never confirmed, yet a custom riser is drilled to the CAD model
- **What:** the HM12-60-V is unconfirmed: motor holes 49.5 (seller drawing) / 49.4 (third-party STEP) / 50 (24HS40); 95 long vs 90 in the STEP; bearing 7001 vs 7901. Chain: D-136 ("before ordering: LiMo 6a answers") -> D-151 -> D-207 -> D-211 -> D-276 ("ask seller") -> D-320 -> D-365 ("confirm the real mount with LiMo before drilling") -> D-420/D-424 (X_HM12_Riser `99 x 60 x 30`, holes at X 348.2/361.2/391.2, Y 592.25/638.25 taken from the CAD, to JLCCNC).
- **Evidence:** `supplier-messages.md:122-123` ("Still not answered by LiMo (6a, question 2)", 26 Nov); `bom.csv` M13 "PROVISIONAL ... asked LiMo to drill to 50 (reply 6a)", price "17 Nov basket price, not re-read"; `open-questions.md:23` Q5.
- **Also:** BOM M12 text still says X_HM12_Riser "intentionally omitted ... printed first then self-milled" while D-424 (10 Dec) put it into the JLC promo order; the two plans disagree.
- **Do:** Get the real HM12-60-V drawing or a part in hand before the riser holes are fixed (the riser holes decide the X motor alignment). If JLC makes the riser first, add 0.5 mm of slot/clearance or drill the riser holes after the mount arrives (owner drills, D-418 style).
- **Cost:** one LiMo message; maybe a re-order of a £6.77 riser.  **Before 4 Jan?** Yes (JLC order and LiMo wave-1 order both go in January).  **Confidence:** verified.

### 7. Aggregate swapped to the fallback grading without a decision (D-125 / D-26 vs F03)
- **What:** D-125 chose 2-5 mm kiln-dried quartz, with 1-3 mm quartz explicitly "the fallback if no blend packs well enough" (D-160 then cut all packing tests). F03 on 8 Dec became "IWE 1-3 mm Filter Gravel" 2 x 25 kg (£50). D-26/D-46/D-63 required kiln-dried, graded quartz; BOM spec says "washed, kiln-dried quartz/filter gravel", while the listing is an aquarium/filter gravel (dryness and silica content not stated in the BOM).
- **Risks:** moisture in the stone weakens the epoxy bond (D-26 "kiln-dried"); finer top size lowers the packing fraction, and D-114 / the review rule ("stone <= 1/5 of the thinnest wall") does not require it, so the V6 30 mm floor is not a reason for fine stone.
- **Also F01:** 7.18 kg Ampreg covers a 13 % pour of 19.66 L + 4 bricks at 6.78 kg (F01 note), a 6 % margin, and `v6-cost-savings...` calls it "tight". No spare for a failed brick or a second batch. D-336 had 9.32 kg.
- **Do:** Dry-check the delivered bags (weigh a sample, oven or sun-dry, re-weigh); keep one extra 1.26 kg Ampreg pack (about £25-30, my estimate, unpriced) or write a D-number accepting the margin.
- **Cost:** small.  **Before 4 Jan?** F01/F03 are wave-1-ish: decide by then.  **Confidence:** verified (documents); moisture risk is source says so (D-26).

### 8. 48 V PSU cost-swap contradicts D-416 and D-409
- **What:** D-416 (2 Dec): "keeps E04 Mean Well SDR-480-48 at RS" and "genuine Mean Well 48 V PSU". D-409 builds the cabinet around SDR-480-48. BOM E04 (8 Dec): StepperOnline S-500-48 (£44.04), "panel-mount, not DIN-rail, verify mounting holes on E12 backplate".
- **V6 today:** `bom.csv` E04 £54.04 incl. estimated shipping; E12 backplate drawn for DIN rails and 16x16x20 standoffs.
- **Do:** Record it as a decision (or reverse it) and check that the open backplate carries a 500 W enclosed PSU with its fan.
- **Cost:** saves £82 vs the Mean Well.  **Before 4 Jan?** Yes (StepperOnline DE parcel with M09/M14).  **Confidence:** verified.

### 9. Unbranded main isolator (D-442) and unchecked door interlock
- **What:** D-91 / D-35 e-stops and 13 A plug; D-442: "unbranded 63 A 4-pole panel-mount from Amazon (£14.99) for now", the sole main isolator (E34, DIN isolator dropped from E17). E15 door switch "CZ-93B key interlock, 2 NC. No safety standard stated". The BOM already gives a check list for arrival (IEC 60947-3, CE or UKCA, both live and neutral open when OFF).
- **Do:** keep that arrival check as a gate before the first mains power-up; do not wire E15 into the spindle-enable chain until its contact rating is read. One extra RS or Screwfix branded isolator is about £20-30 more (my estimate, unpriced).
- **Before 4 Jan?** No (arrival check).  **Confidence:** verified for text; the safety weight is my judgement.

### 10. Z axis downgraded from preloaded double-nut DFU to SFU1204 with no decision
- **What:** D-13 "preloaded DFU nuts on all three axes", D-136 Z 350 DFU1605, D-179/D-246 "keep Type 0 Z". BOM M05 now buys "Z 300 mm (SFU1204 C5 in Zaxis Dual Carriage)", an aluminium 1204 nut housing, and the Z rails are HGR15 (D-388, D-414). The brake (D-16/D-41/D-396) remains. No D-number says "Z screw becomes SFU1204 single nut".
- **Do:** Note it in decisions and decide whether the single nut's axial play is acceptable under +-0.02 mm on Z reversals (check the LiMo listing's stated backlash/preload).
- **Before 4 Jan?** Yes (LiMo order).  **Confidence:** verified for the change; backlash effect is my inference.

### 11. D-350 / D-352 "longest tool 100 below the nose" quietly shrank to 78.15 mm
- **What:** V5 set the longest tool at 100 below the nose (D-350). D-423 (V6) claims "uniform 78.15 mm tool stickout x Ø38 clearance on all 14 stations"; D-435 (12 Dec) then limits tools hanging more than 48 mm below the nose to Ø36 in the front row. Neither says the longest-tool requirement dropped. D-9 also wanted "a vise, a part and a long tool". D-439 keeps ER16 up to Ø10 shanks.
- **Do:** State the V6 limit once (max tool length below nose, max Ø, per row) and check it against the ER16 holder length (35 MS, S06) plus cutter.
- **Before 4 Jan?** No.  **Confidence:** verified for the text.

### 12. D-448 sensor change has downstream items open
- **What:** D-448 (12 Dec): home sensors become M8 PNP normally-closed, "replaces the M12 PNP-NO LJ12A3 of E10"; "home inputs in LinuxCNC need inverting", "price to come". BOM E10 still buys 6 x LJ12A3-4 M12 NO ("5 homing incl. Y2 + 1 for the ATC wheel index A09"). The cable schedule counts 4 homes (`v6-cable-schedule.md:151`); the wheel index sensor belongs to a dead design. `linuxcnc.md` is out of date (D-285: config stays 3 joints until task 19) and the 23 simulator tests of D-92 do not cover the inverted logic.
- **Do:** price and buy the M8 NC set (4 homes plus any rack/probe needs) and drop the 6th (wheel index) and the M12 line before the order; note the sensing range: LJ12A3-4 is 4 mm (D-258/D-280 gaps are 1 mm), an M8 type is typically about 1.5-2 mm (my knowledge, not from the repo), so recheck the 1 mm trigger gaps.
- **Before 4 Jan?** Yes (E10 is wave 1).  **Confidence:** verified for the contradiction; range is my inference.

---
## B. Contradictions and stale lines inside D-383 to D-452 and against the BOM

| # | Item | Evidence | Status |
|---|---|---|---|
| B1 | Work area: "450 x 450" (summary row, `requirements.md:8`) vs D-344 400 x 250 (never replaced) vs D-385 plate 450 x 280 vs D-450 which cites "work area X -200..200 (D-344)" | `decisions.md:9, 380, 426, 486` | Open: 450x450 is nominal travel only; the usable fixtured area is 450 x 280 |
| B2 | EG volume: summary row/D-393 "18.6 L, about 42 kg"; `requirements.md`, BOM F01/F02, `tasks/README.md:14` "19.66 L, about 44.2 kg" | `decisions.md:10, 434` | No D-number for the change to 19.66 L |
| B3 | PSU E04: D-416 keeps Mean Well; BOM StepperOnline S-500-48 | see finding 8 | Contradiction |
| B4 | E06 safety relay: D-409/D-413/`requirements.md` XPSAC5121 vs BOM no relay vs D-446(1) | see finding 1 | Contradiction, open |
| B5 | ATC stroke: summary row "150-168", `requirements.md:20` "168 stroke, CY3B10-200", D-392 168, D-435 155.3 (amends D-422/D-423) | `decisions.md:14, 433, 476` | Stale lines |
| B6 | Summary table is stale: Spindle row still "Phase 1 G-Penny ER20 kit" (D-414 dropped S08/S09); Electronics row cites D-37/D-91..D-93 (D-37 superseded by D-412; D-93 by E06); Splash row cites D-387/D-395 (D-398/D-433/D-441 later); header says LIVE D-383-D-397 though live set runs to D-452 | `decisions.md:5-18, 420` | Doc debt |
| B7 | Frame wall: D-388 "120x80x6.3", BOM G16 "120x80x6.0 RHS (KIM147773)" | `decisions.md:429`, G16 | One of the two is wrong; matters for rail-bolt thread depth and tube mass |
| B8 | Z drive: D-396 "Z keeps inline 24HS34 on top"; D-414 "Z HGR15 + 1204 x 300"; D-207/D-211 HM12-60-V on Z (V3) and `M13` says it still replaces the Z BK12 | M13 row | M13 text is V3/V4; BOM M05 uses the PrintNC dual-carriage Z |
| B9 | X_HM12_Riser: D-424 "promo order, replaces print+self-mill" vs BOM M12 "omitted, owner prints first and self-mills" | see finding 6 | Disagree |
| B10 | JLC promo quota: D-424 "5 of 10 monthly pcs remaining"; D-427 "Jan allowance 10 < 15 candidates, split to be settled in P3"; M17/M18 unpriced | `decisions.md:465, 468`; M17, M18 rows | Open |
| B11 | S06 holders: "pull stud must match Jianken", 8 holders bought on AliExpress in wave 1; the pull-stud drawing was asked 18 Nov, never sent, re-asked 12 Dec | `supplier-messages.md:139-146` | Open, being chased |
| B12 | D-435 amends D-423's "uniform 78.15 x Ø38" without saying so in the V6 summary | see finding 11 | Stale |

---
## C. "To check / pending / open" ledger (D-01 to D-452): who closed what

CLOSED (cite chain): D-06 rack Y overrun -> D-141/D-250/D-288 -> V6 rack. D-38 flow-alarm model -> D-85 brass flow switch G1/4 (S05). D-81 FEA -> never done, base replaced (D-383). D-119 "CHECK pads lift 10 mm" -> D-121. D-128 how to measure square -> D-133 engineer's square (X10 in BOM £9.58). D-136 LiMo "before ordering" list -> partly (see finding 6). D-154 hold -> D-159. D-206/D-211 owner to confirm -> still open as finding 6. D-230/D-273 front slot -> D-436 dropped. D-274 rear ATC -> D-288. D-426 jig to design -> D-428. D-430 tram plate "check at BOM step" -> BOM M12 note: kept as the 2Z Tram Plate. D-446(4) home sensors "to confirm" -> D-448.

STILL OPEN (nobody closed): D-93 re-opened (finding 1); D-211/D-276 HM12 (finding 6); D-246 "tabs" none; Q18 flow switch contact rating for a 24 V Mesa input (needed before wiring, `open-questions.md:74`); Q19 spindle min rpm (finding 5); Q21 pull-stud spec (being chased), PNP sensors (S01 notes "order the PNP variant"), import VAT (D-414 DDP, closed); D-414 PRICE PENDING for S02/S03/S05 (now priced in BOM: closed); D-417 "verify internal braking transistor (P+/PB) and RS-485 SW1 jumper on arrival" (open, on arrival; BOM S02 notes the same); D-432 paint product and price (open); D-434/D-443 coolant collar inlet fitting and hose "still to be checked" (open); D-441 N01 bellows price (partly; N01 £211.35); D-446(2) plugs may grow if price barely changes (open); D-448 price to come (finding 12); D-452 air-entry spot "to be approved" and bench hole "not confirmed" (open); D-427 P3 split of JLC promo pieces (open); D-415 sub-plate cutouts "update before fabrication" (E33 est. £18, in quote pending); D-437/D-438 cable modelling and assembly rehearsal (future tasks); D-142/D-181 etc. are V3 and moot.

---
## D. REPLACED BY DESIGN CHANGE (not lost; no action beyond the known epoxy-seat gap)

| V1-V5 decision | Why it is gone | Chain |
|---|---|---|
| D-12, D-115, D-256, D-271, D-342, D-363, D-371..D-377, D-379 epoxy rail seats and pass marks | V6 puts rails on steel faces; seats not replaced (KNOWN gap) | D-342 -> D-383/D-393 silent. Lost details worth re-using: D-371 pass marks (0.02 along, 0.05 across Y, 0.02 across X, using HIWIN S1 = a x 1.7e-4: 120 mm apart gives 0.020 mm, 755 apart 0.128 mm), D-374 dose by mass, D-375 greased grub plugs, D-376 dams, D-377 skim ladder; shim stock X11 and feeler 0.04 (D-132) - X06 feeler is in the BOM, X11 is not |
| D-128, D-132, D-133 re-square after each move | portal joint gone (D-137) | V6 monolith; squaring now by Y1/Y2 homing (D-156, D-285, four-point squaring KNOWN) |
| D-24, D-29, D-76 separate castings, grout | single monolith | D-383 |
| D-37, D-53 cabinet mitigations (sealed box, drip lip, filtered fan in, raised off floor, VFD at top) | open backplate in sealed upper bay | D-412/D-413; intake path not stated (D-413 names only an "exhaust fan"; BOM E18 is a 230 V "filter fan" qty 1, grille dropped); heat load of VFD + PSU + drives + Mini-PC in a "sealed" bay is not computed. Confidence low; my inference |
| D-87/D-88/D-89 MDF enclosure, 4 mm PC window | flood coolant | D-401/D-404 (PC 6 mm doors, ACP 4 mm elsewhere; N02 BOM uses 4 mm PC doors, not 6 mm - recheck) |
| D-97/D-99 timber bench 216 kg design load | bench rebuilt | D-402/D-408. My arithmetic: structure alone about 119 kg (EG 44.2 + 6 mm plate 810 x 710 about 27 + YFrame 2 x 710 x 17.7 kg/m about 25 + XGantry 810 x 28.1 kg/m about 23), plus enclosure, sump coolant, electronics: well over 216 kg; joist bending is still small (two 76 x 89 over 904 mm, 100 kg each, about 0.3 mm), so not a hazard, but `requirements.md` says "Total mass not re-added for V6" |
| D-71/D-76 40 kg carry limit | owner accepted weight (D-137) | V6 casting 44 kg, plate 27 kg: D-159 "hydraulic hoist and straps" appears in V3 text only; a hoist/trolley/straps are not in the BOM |
| D-19 tool-length sensor | see finding 3 | really lost |
| D-33/D-135 flow interlock | kept (S05 flow switch G1/4 NO); contact rating Q18 open | |
| D-91 home + soft limits only | kept; D-450 sets X soft limit -225 | |
| D-92 `hy_vfd` / USB RS485 | now `hy_gt_vfd` (D-417); E24 still bought | check the driver name before relying on it (see risky claims) |
| D-96/D-124 curing heat | kept (D-129) | but see finding 2 |
| D-120 "no silicone sprays in the shed" | F18 silicone sealant is in the BOM (tub seal D-399, possibly mould seams) | silicone on a surface that will be epoxied blocks the bond; keep it away from the mould and the plinths until the pour is done. Confidence: my inference |
| D-160 tests dropped except mix bricks | still stands; bricks "weeks 12-13" | F16 logger is "owner DIY, £0" |
| D-41/D-16 Z brake | kept (24HS34-B280 brake) | hardwire open (finding 1) |
| D-261..D-304 V3 ATC wheel, bent L, PETG bracket | V6 sliding rack | D-338 -> D-386 -> D-421..D-423 |
| D-39 clamp/unclamp sensors | S01 "order PNP sensor variant"; cable schedule has clamp sensors 2 + pressure 1 + reeds 2 on GX16-6 and flags the connector "1 short" (`v6-cable-schedule.md:153`) | open in the cable plan |

---
## E. Wrong or risky claims in the sources
- D-417: the 6,000 rpm floor is stated as a requirement with no spindle-sheet citation (see finding 5). BOM S02 also says `hy_gt_vfd`; I could not confirm from the repo that LinuxCNC ships a component with that exact name for the GT series (the repo's `linuxcnc.md` and D-92 use `hy_vfd`, which D-92 itself says is for the classic HY protocol). Verify before buying the GT-2R2G-2 for the Modbus claim. Source says so (D-417), unverified.
- D-423: "uniform 78.15 mm tool stickout" is contradicted by D-435 the same week.
- D-416 says "genuine Mean Well 48 V PSU" is kept; BOM shows it was not (8 Dec).
- D-404's `Z 305..520` bellows window vs D-441/D-447 Z 270..535: consistent only if read in order; the V6 summary row still says nothing.
- BOM E04 note "mounts to E12 steel backplate": the E12 backplate is a 2 mm galvanised sheet on printed PETG standoffs (E12 row); a 500 W PSU's mass and heat on 16x16x20 PETG standoffs is not checked (PETG softens at about 75-80 C, D-101).
- `open-questions.md` header says refreshed 26 Nov, "many from V3": its "Closed" list still marks D-93 done.
- BOM X02 level: "AliExpress £35.94, sensitivity unit not confirmed" vs D-42 (Dasqua 0.05 mm/m, £68.50) and the V6 summary row naming "Dasqua level".
- D-444/D-433: mm-level fixes (627 vs 628, 3.2 mm washers) are recorded, but D-433's "Mod Y-Roller plates (M17) do not change" is a 0.0 mm gap measured in CAD; real tolerance stack of the cut plates is not shown.

## F. What I read / did not read
- Read in full: `docs/decisions.md` (all 493 lines).
- Read selectively: `docs/bom.csv` (parsed all 112 rows, read about 40 in full), `docs/requirements.md` lines 8-30, `docs/open-questions.md` (all), `docs/v6-cost-savings-2026-12-08.md` (top 41 lines), `docs/v6-cable-schedule.md` (grep + lines 44, 64, 150-153, 167), `docs/supplier-messages.md` (lines 45-146 by grep), `docs/tasks/README.md` lines 10-16, `.claude/NEXT_PROMPT.md` (grep), `docs/curing-heat.md`, `docs/eg-moulds.md`, `docs/linuxcnc.md` (header lines) by grep, `docs/income-plan-2027.md` lines 150-170.
- Only grepped: `docs/HANDOVER.md`, `docs/handover-archive.md`, `docs/tasks/*.md`, `docs/electrical.md`.
- Not read: `docs/archive/`, the individual task files, `cad/` contents, the Fusion model, the Jianken manual, any price check files. No datasheet fetched. Claims about heat loss, surface speed and sensor range are my own arithmetic or general knowledge and are labelled as such.
