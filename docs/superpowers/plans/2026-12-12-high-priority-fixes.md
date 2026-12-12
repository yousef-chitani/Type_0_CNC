# High-priority fixes: gantry rub, tool changer, Wave 1

> **For agentic workers:** REQUIRED SUB-SKILL: use superpowers:executing-plans, task by task. Steps use checkboxes. The owner's decisions are recorded below.

**Goal:** the gantry clears the splash tub, all 14 tools can be changed, Wave 1 can be ordered on 4 Jan 2027 with confirmed prices, and the whole machine, cables included, has been assembled once in Fusion before custom parts are bought.

**Architecture:** one read-only Fusion check script proves the faults first, then proves each fix. Fixes go into printed, sheet-metal or not-yet-ordered parts, so the `M17` Y-roller plates stay as exported.

**Tech Stack:** Fusion 360 through `fusion_mcp_execute`; `docs/bom.csv` and its 5 generators; curl for prices.

**Spec:** this file, "What is wrong". Background: `docs/tasks/36-blender-renders.md` ("Tool-change study", "Seat height corrected"), D-397 to D-400, D-421 to D-427.

## What is wrong (measured 12 Dec 2026 in the saved `Type_0_v6`, read-only)

Axes are the model's, in mm. The spindle axis is at Y 441.47 in the modelled (rear) pose.

| # | Problem | Evidence | Affects |
|---|---|---|---|
| 1 | **The gantry rubs the splash tub.** The Y-roller inner sideplates and the tub sides share the plane X ±325: 0.0 gap on both sides, for the whole Y travel | Minimum distance measured = 0.0, left and right | Phase 2: tub (`N02`). **Phase 1 too if the `M17` sideplates are changed instead**, so decide before `M17` is quoted |
| 2 | **The top-cover side bolts are in the gantry's path.** Bolts end at X ±332 and nuts at ±330; the sideplates fill X ±325 to ±333 from Z 230 up | 4 of the 6 side bolts cut the sideplates as modelled (137 mm³ each, nuts 237 mm³). The other 2 (Y 510) are just in front of them and are hit as soon as the gantry moves forward | Phase 2: `A12` top cover, `X18` |
| 3 | **The rear 7 tools cannot leave their forks.** The spindle must reach Y 442.2. Home is 441.47, and the Y blocks hit the BF12 risers between +1.0 and +1.5 beyond home | Rack stroke 150.3 (carriage seal Y 494.3 to stop Y 344); tool needs 14.5 to clear | Phase 2: printed front mounts |
| 4 | **The coolant ring hits the ATC top cover at the rear 7.** Only the **single rear nozzle boss** does: its bottom is at Z 262.4 with the spindle on a tool, the cover top is 268. The rest of the ring is at Z 272.4 and clears by 4.4 | Overlap 37 mm³ seated, 289 mm³ after backing out. With stops 5 shorter: 0 seated, 190 backing out, so **shorter stops alone do not fix it** | Phase 2: printed ring, `S10` |
| 5 | **The three 1/4" Loc-Line nozzles are not modelled and will not fit the tool changer** (new). `price-check-task-19.md` asks for about 100 mm of flexible nozzle. The fork tops are 49 below the bosses, and forks lie on both sides of each tool row's axis except the side it exits. So a long nozzle that clears one row hits the forks of the other | No nozzle body in the model. Boss bottoms Z 262.4, holder tops 258, fork tops 213.15. **The "front 7 work" result is for a ring without nozzles** | Phase 2: `S10` |
| 6 | **The spindle nose lands on the forks before the tool.** Fork tops are 1.0 above the holder's flange face (Z 213.15 against 212.15) | Faces read from the model. The real gap between nose and flange is not on Jianken's drawing | Phase 2: 7 fork pairs |
| 7 | The ring already overlaps the Z tram plate by 0.5 in height (Z 487.8 against 487.3) | 117 mm³ overlap | Printed ring |
| 8 | **Wave 1 is not ready to order (4 Jan, 23 days away).** `M17` and `M18` have no price. `E32`, `E33`, `E34` (£49.99) and Wave 2's `T18` (£68.00) carry **estimates**, which the price rule forbids; the BOM counts them as priced. The LiMo $129 sea shipping has not been re-checked | `docs/bom.csv`; Phase 1 £4,892.60, Phase 1+2 £5,653.93, already £153.93 over the £5,500 target. The only mail from Phil (Express) is the first quote: the re-quote request is still an unsent draft | Orders |
| 9 | EMC divider (`E12`): nothing touches either end. It runs Z 546 to 848 on a plate running 542 to 872, so **300 instead of 302 is fine** | Body search around the divider: only the backplate touches it | `E12`, draft to Phil |
| 10 | **The splash extensions are in the X axis's way** (found 12 Dec, 86th session). Left extension X -325 to -319, Z 270 to 305; X rail end at X -320 (Z 292), grease fitting at -319.7 (Z 281), X block at -316.9 | Sketch: `docs/sketches/v6-splash-strip-clash.png`. Fittings since hidden (D-440). Overlap 206 mm³ rail and 21 mm³ fitting as modelled; 660, 173 and 1 (block) with D-433's 3.2 move | Phase 2: extensions, bellows (`N01`). **Decided (D-441): drop both extensions, bellows from Z 270** ( price check `docs/price-check-task-20.md`) |

Also found: the BOM buys the tub as **5 mm foam PVC** (`N02`), the model draws it 6 mm. The outer face is bolted flush to the frame either way, so the 0.0 gap stays.

Checked and fine: Z 200 to 230 between the tub and the sideplate plane is empty along the whole travel (room for problem 2's bolts).

## Owner's decisions (12 Dec 2026)

1. **Tub gap (D-433):** ordinary washers or nuts as spacers between the tub and the Y frame. Used here: **2 stacked M6 washers (3.2 in all) on each of the 8 existing M6x20 screws**. The `M17` plates stay as exported and can be quoted now.
2. **Coolant (D-434):** short printed jets, no rear boss, no Loc-Lines. A wrong SLA print is dear and slow to replace, so the jets must meet in the useful range with high confidence, proven before SLA is ordered.
3. **Front stops 5 shorter, Y 344 to 339 (D-435).** Long tools in the front row (more than 48 below the nose): at most Ø36.
4. **Front slot dropped (D-436).**
5. After the fixes: **model and colour-code every cable run** (Task 5, D-437). Then a **dress rehearsal of the assembly in Fusion** (Task 6, D-438).

### Why the ring becomes a collar (measured 12 Dec)

Straight jets from the ring's present underside (59 above the nose) **cannot hit the tool**: the Ø80 body and Ø72 nose block them. Even from the ring's outer edge they first meet 135 below the nose; tool tips are at most about 78 below. The jets must start beside the nose.

- **Room:** a collar around the spindle down to nose level was tested as a plain keep-out cylinder, seated and at 7, 14.5 and 16.5 out, in 4 columns of both rows, with stops at 339. Radius **43: clear everywhere**. 45: touches only the curtain strip at 16.5 out. 47 and up: hits the neighbouring holders.
- **Nut (owner, 12 Dec):** `S06` is ISO20-ER16-**35MS**, mini nut **Ø22 × 18**: `cad/vendor/er16m_nut_22.step`. It fits the Ø19.06 nose of the modelled holder with no overlap. (`er16_nut_a.step`, Ø28, is not the machine's nut.)
- **Jets:** 6 holes, 2.5 bore, at radius 41 and 2 above the nose, every 60°, alternately aimed at **54 and 68 below the nose** (3 each). With the nut face 35 below the nose, the 54 jets clear the real nut by **2.0** after half the jet width (measured on the STEP, two methods). Face at 33: 3.2; at 37: 0.8. **So measure the nut face on the real holder before the collar is printed.**
- **Where they land, by geometry:** distance from the tool axis at tip depth is 6.6 at 45, 2.9 at 50, at most 4.4 from 50 to 70, 5.9 at 78. A 1° print error moves a jet about 1.3.
- **Not proven:** real spray shape, pump pressure and the nut's real height on the holder. Task 2 covers these.

## Which parts each fix touches

| Fix | Files and BOM lines | Must be settled before |
|---|---|---|
| Tub spacers | `N02` panel cut sizes, splash extensions, front wall; `X18` (16 extra M6 washers) | Cutting tub panels |
| Cover bolts | `A12` top-cover STEP and its JLCCNC price; curtain DXF width check | Ordering `A12` |
| Front stops | `ATC CY3B10 Stepped Mounts` print; the not-quoted 6061 `ATC_CY3B10_Front_Mount` STEP | Printing the mounts (P4) |
| Coolant ring | Ring print; `S10` | Printing the ring (P4) |
| Forks | 7 fork pairs | Making the forks; **needs the real spindle** |

## Global Constraints

- Fusion: save only with the owner's approval for that save (owner, 12 Dec 2026), with a version note. Never `exec` Fusion scripts with `python`.
- No stand-ins for real parts: if a bought nozzle is kept, stop and ask the owner for its STEP or drawing.
- Prices only from a live page (curl, never the browser) or from the owner, with the date. Never estimate.
- Each owner answer gets the next D-number in `docs/decisions.md` (next free: D-447).
- `docs/bom.csv`: CRLF; edit only the changed rows; run generators with `PYTHONUTF8=1`.
- Ask the owner before sending any message. Orders are placed by the owner, from 4 Jan 2027.

## Review Focus

1. Gantry away from home: bolts at Y 510 look clear at the modelled pose but are not. Task 1's check sweeps Y 0 to -400.
2. Ring fasteners, inlet fitting and hose, which the 12 Dec check left out. Task 2's check must include them.
3. Tool exit with a soft limit in front of home: require exit Y at most 439.5, not 441.47.
4. Long front-row tools against the fixture plate. Task 2 reports the largest diameter that clears.
5. `bom.csv` lines that hold an estimate but count as priced. Task 4 searches for `Est.`.

## Order

Task 4 steps 1 to 3 (quotes have lead time) → Task 1 → rest of Task 4 before 4 Jan → Task 2 → Task 5 (cables) → Task 6 (rehearsal). Task 3 waits for the spindle. Order `M12`, `M17`, `M18`, `A12` and the SLA collar only after Task 6 passes, unless the owner decides otherwise.

---

### Task 1: Gantry clears the tub and the cover bolts

**Files:** create `tools/fusion/v6_atc_change_check.py` (read-only). Change in Fusion: `Y Splash Shields`, `Splash Extension Left/Right`, `ATC Fixed Top Cover`, `ATC Top Cover (10x M5x16...)`.

**Produces:** `check_gantry()` and `check_tool_change()`, each printing one `PASS`/`FAIL` line per test; `run(_context)` calls both.

- [x] **Step 1: Write `check_gantry()`.** On transient copies, move the gantry group by Y 0, -50 … -400. Assert: minimum distance from each `Sideplate_Inner` to the tub and splash extensions ≥ 1.5; overlap with every top-cover bolt, nut and washer = 0.
- [x] **Step 2: Run it with `readOnly: true`.** (Done 12 Dec: FAIL as expected.) Expected now: FAIL (gap 0.0; 6 bolts and 6 nuts hit over the sweep). If it passes, the check is wrong.
- [x] **Step 3: Tub. (Done 12 Dec, 88th session: `tools/fusion/v6_tub_spacers.py`; model not saved. Also: cheeks cut to Z 270, cover rear flange to Y 705 to meet the 5 mm rear wall, curtain trimmed 628 to 627. Was: not blocked since D-441: delete `Splash Extension Left` and `Right`, start the bellows at Z 270, 250 tall. `check_gantry()` asserts 5 tub bodies: change to 3. Panel bottoms follow the sloped floor; add the X rail and X block to `check_gantry()`.)** Draw the panels 5 thick, as bought (`N02`). Put the outer face of each side panel and its extension at X ±321.8 (inner face ±316.8); front wall, rear panel and top cover to suit (cover 633.6 wide, was 638). Two M6 washers (3.2) behind the panel on each of the 8 M6x20 screws: 9.8 is taken by panel and washers, leaving 10.2 for the 6 mm frame wall. The curtain (X ±314) still fits.
- [x] **Step 4: Cover bolts. (Done: flanges down to Z 207.)** Lengthen the cover's two side flanges downwards from Z 243 and put the 6 side bolts at Z 215, below the sideplates (Z 230).
- [x] **Step 5: Run `check_gantry()`. (Done: all PASS; sideplates 3.20, X rail and block 10.52 from the tub; 99 not healthy, as before.)** Expected: all PASS. Check the Fusion timeline has no new errors.
- [ ] **Step 6: (Recorded 12 Dec; the owner's save is left.) Record** the D-number, new panel sizes in `N02`, spacers in `X18`; ask the owner to save; commit.

### Task 2: All 14 tools can be changed

**Files:** modify `tools/fusion/v6_atc_change_check.py`. Change in Fusion: `ATC CY3B10 Stepped Mounts`, `V6 KSS 80mm Coolant Ring`.

**Consumes:** Task 1's model and script.

- [x] **Step 1: Write `check_tool_change()`.** For all 14 pockets (X -168 to 168 step 56; parked rows Y 513 and 578), rack out by the stroke read from the model, spindle Z -200.4. Poses: seated, 14.5 out, 16.5 out, then raised 60. Moving set: spindle (without its own `iso 10` holder), clamp, ring, ring screw and nut, inlet fitting if modelled. Fixed set: cover, curtain strip (not the soft curtain), forks, the other 13 holders, mounts, fixture plate. Assert overlap = 0, ring to cover gap ≥ 4, exit Y ≤ 439.5. Print the largest front-row tool diameter that clears the fixture plate.
- [x] **Step 2: Run it.** (Done 12 Dec: FAIL as expected; 33 s a run.) Expected now: the rear 7 FAIL on exit Y (442.2) and on ring against cover.
- [x] **Step 3: Stops. (Done 12 Dec, model not saved. Cut larger than written: X ±191 to ±231, Z 140 to 168, because the rack flange at Z 164 to 167, X to ±229 would hit the mounts. Front 7 now pass.)** Recess the front mounts' stop face from Y 344 to 339 over the carriage only (X ±193 to ±227, Z 140 to 164). The cylinder nut face stays at Y 344, leaving 13 of the 18 thickness.
- [ ] **Step 4: Collar. (Modelled 12 Dec, 88th session: `tools/fusion/v6_coolant_collar.py`, pictures `docs/sketches/v6-coolant-collar-*.png`. Accepted by the owner, D-443. LEFT: the inlet fitting and hose, bought in January; they need a STEP or drawing. Radius 43 has room for a channel only beside the nose: the wall beside the Ø80 body is 2.75. So 4 down pipes Ø6 and 2 jet bosses stand out to radius 51 at 50°, 130°, 215°, 250°, 290°, 325°, where the rack is free. Not every 60°: a boss at 90° hits the curtain strip on the way up.)** Replace the three bosses with a close collar, outside radius at most 43 below Z 472.8, ending 2 above the nose, with the 6 jets above. Use the 7 mm between the Ø72 nose step and radius 43 for the gallery. Feed it from the existing inlet. Take 1.0 off the ring's top face where it meets the tram plate (problem 7). **Show the owner before exporting:** D-400 ruled out a lower spindle skirt because of chips; this is a close collar, not a dust boot, but they should see it.
- [x] **Step 4a: Jet check in Fusion. (Done 12 Dec: all PASS. The distance limits are met by the nearer 3 jets at each depth, which is how the plan's figures were worked out; the other 3 are up to 17.6 off at 78.)** Extend each jet axis as a 5 mm cylinder to 80 below the nose. Assert: no contact with the spindle, the holder or `cad/vendor/er16m_nut_22.step` with its face 35 below the nose; distance from the tool axis at most 7 at 45 below the nose, at most 5 from 50 to 70, at most 6 at 78. Also fit the nut to all 14 rack holders and re-run Step 1's check.
- [ ] **Step 4b: PETG flow test before any SLA order.** Print the collar on the P1S, fit it to the spindle or an Ø80/Ø72 printed dummy, run it from the `S10` pump, and mark where the jets land on a plate at 45, 50, 60, 70 and 78 below the nose. Pass: the jets land within 8 of the axis at 45 and 78 and within 6 at the other depths, and none touches the nut. Correct the angles and reprint until it passes. Order SLA from that exact file, and only if PETG is not good enough to keep.
- [ ] **Step 5: (12 Dec: 14 of 14 PASS with the nut on every holder and the rise checked every 10 mm, but WITHOUT the inlet fitting and hose. Run again with them: `run()` in `v6_coolant_collar.py`.) Run the script.** Expected: 14 of 14 PASS, rear exit Y 437.2, cylinder slider about 19.7 short of its front nut.
- [ ] **Step 6: Export** the mounts and ring to `cad/v6/print/`, add them to `docs/printed-parts.md`, replace the 6061 front-mount STEP, re-export the top cover. Ask the owner to re-quote the `A12` sheet-metal pack and update `S10`. Remove the "do not print" warning from `docs/owner-todo.txt`. Commit.

### Task 3: Fork height (waits for the real spindle)

- [x] **Step 1: Ask Jianken** (sent 12 Dec, reply awaited; text in `docs/supplier-messages.md` §7): "With an ISO20 holder clamped, what is the gap between the spindle nose face and the holder flange?"
- [ ] **Step 2: When the spindle and one holder arrive,** measure that gap with feeler gauges. Record it.
- [ ] **Step 3: Lower the fork tops** to at least 1.0 below the nose at pickup. If the flange sits flush, that is Z 211.15, 2 lower. The M5 screw heads (seat Z 207.65) must also stay below the new top: use low-head DIN 7984 screws (3.5 head) or a deeper seat.
- [ ] **Step 4: Print one fork pair** and try it by hand with the real holder and spindle before making the other six. Until then, no forks are made.

### Task 4: Wave 1 ready for 4 Jan

**Files:** `docs/bom.csv`, `docs/stock-metal-sourcing.md`, `docs/phase1-schedule.md`, 5 generated outputs.

- [x] **Step 1: Divider. (Done 12 Dec; email sent with the owner's OK.)** Change `E12` and `docs/stock-metal-sourcing.md` from 150 × 302 to 150 × 300, and the Gmail draft to Phil. Show the owner the draft; send only on their yes.
- [ ] **Step 2: Owner quotes `M17` and `M18`** on JLCCNC (after decision 1), and says how the 10 promo pieces split. There are 19 candidates: `M17` 10, `M18` 5, `M12` 4 (2 BK12 risers, HM12 riser, tram plate).
- [ ] **Step 3: Owner refreshes the LiMo and StepperOnline baskets:** LiMo DDP sea shipping, HM12-60 hole spacing (49.5 or 50), StepperOnline German VAT and shipping.
- [ ] **Step 4: (12 Dec: `T18` priced £82.58; `E34` priced £22.98, D-442; `E32` blanked, the exact part is at RS, which blocks curl; `E33` waits for Phil.) Replace the 4 estimates** (`E32`, `E34`, `T18` by curl; `E33` from Phil) with live prices, links and dates. Where curl fails, blank the price so it shows as unpriced.
- [x] **Step 5: (Done 12 Dec by curl: £27.81, £5.68, £50.32; M5x20.) Re-price** `X18`, `X20`, `X21` from the owner's Westfield cart. First settle M5x16 or M5x20 for the rails: `X20` names one and prices the other.
- [ ] **Step 6: Regenerate and check.** `grep -c "Est\. £" docs/bom.csv` gives 0; unpriced Wave 1 lines = 0; totals in `docs/phase1-schedule.md` match `docs/phase1-cost.md`. Commit.
- [ ] **Step 7: Budget.** Put the new total to the owner against £5,500. Offer a saving only with a live price or quote behind it.
- [ ] **Step 8: Cable lines.** Before ordering `S04` (1 × 5 m spindle cable) and `E14` (1 m of chain), check both lengths against Task 5. If Task 5 is not finished by 4 Jan, tell the owner those two lines are unproven.

### Task 5: Every cable run modelled and colour-coded (after Tasks 1 and 2)

**Files:** create `docs/v6-cable-schedule.md`, `tools/fusion/v6_cables.py`. Update `docs/electrical.md`: it still describes the old 600 × 400 cabinet and G-Penny VFD.

**Produces:** Fusion component `V6 Cables`, one body per run, named `C01 ...` as in the schedule.

- [ ] **Step 1: (Drafted 12 Dec, 90th session: `docs/v6-cable-schedule.md`. LEFT: outside diameters, bend radii, `docs/electrical.md`.) Schedule first.** One row per run: ID, from terminal, to terminal, bulkhead connector, cable type, real outside diameter and minimum bend radius (from a datasheet), fixed or moving, colour, BOM line. Sources: `docs/electrical.md` sections 1 to 8, then D-409 to D-417, which override it. Cover mains, PSUs, VFD and spindle, 4 motors and encoders, Z brake, sensors, e-stops and door interlock, Mesa, PC, monitor, pumps, fans, lights and valves. Include air and coolant hoses, as they share the routes. Ask the owner about any run the documents leave open.
- [ ] **Step 2: Owner approves the schedule and the colours.** Proposed model colours:

| Colour | Runs |
|---|---|
| Brown | 230 V mains |
| Red | VFD to spindle, screened |
| Orange | 48 V and motor phases |
| Dark blue | 24 V DC |
| Yellow | E-stop and door interlock |
| Green | Protective earth |
| Violet | Encoders, sensors, step/dir |
| Grey | Data: Ethernet, USB, HDMI, RS-485 |
| Light blue / white | Coolant hose / air hose |

These are labels for the model. Real mains cores keep the UK colours: brown, blue, green-yellow.
- [ ] **Step 3: Route.** Sweep each run at its real diameter through the existing chains, ducts, glands and connectors. Model ducts, clips and chains from real parts only.
- [ ] **Step 4: Check.** No overlap with any part; bends at or above the minimum radius; chain fill within the chain maker's limit; moving runs checked at both ends of X, Y and Z and with the rack in and out; VFD and spindle cable kept apart from signal runs, crossing only at right angles. List every failure and fix it.
- [ ] **Step 5: Lengths to the BOM.** Run length plus termination allowance per run; correct `S04`, `E13`, `E14` and connector counts. Owner saves; commit.

### Task 6: Dress rehearsal of the assembly in Fusion (after Task 5)

**Files:** create `docs/v6-assembly-steps.md` (the old `docs/assembly-steps.md` is for the fixed gantry), `tools/fusion/v6_rehearsal.py`.

- [ ] **Step 1: Write the order of assembly:** bench, base and bottom plate, Y frame and rails, Y drives, rollers, X gantry, X drive, Z, spindle, tub, enclosure, electronics, cables; then Phase 2: ATC, coolant, pneumatics. Each step lists parts, fasteners with sizes and counts, tools, and whether the sub-assembly is built on the bench first.
- [ ] **Step 2: Rehearse each step on transient copies,** showing only what is already fitted. Check: every part has a clear path in; every screw can be inserted along its axis; a hex key or socket (real tool sizes) reaches it and can turn; nuts can be held; alignment and tramming can be done with what is fitted; one person can lift it, or the hoist is named (mass from the model).
- [ ] **Step 3: Rehearse servicing:** remove the spindle, a ballscrew, a Y motor belt, the rack and the electronics backplate without stripping the machine.
- [ ] **Step 4: Compare counts.** Parts and fasteners used in the steps against `docs/bom.csv`: none missing, none left over.
- [ ] **Step 5: Log every failure** with the step, part and proposed fix. Ask the owner, fix, then repeat the affected steps.
- [ ] **Step 6: Pass** = every step done in order with no open failure. Save one screenshot per step. Only then release the custom parts for order.
