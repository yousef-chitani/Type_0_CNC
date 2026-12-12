# High-priority fixes: gantry rub, tool changer, Wave 1

> **For agentic workers:** REQUIRED SUB-SKILL: use superpowers:executing-plans, task by task. Steps use checkboxes. Do not start Tasks 1 to 3 until the owner has answered "Decisions" below.

**Goal:** the gantry clears the splash tub, all 14 tools can be changed, and Wave 1 can be ordered on 4 Jan 2027 with confirmed prices.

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

Also found: the BOM buys the tub as **5 mm foam PVC** (`N02`), the model draws it 6 mm. The outer face is bolted flush to the frame either way, so the 0.0 gap stays.

Checked and fine: Z 200 to 230 between the tub and the sideplate plane is empty along the whole travel (room for problem 2's bolts).

## Decisions for the owner (before Tasks 1 to 3)

1. **Gap between tub and gantry.** Recommended: **2 mm spacer washers between the tub and the Y frame**. The tub becomes 4 narrower outside (X ±323). `M17` plates stay as exported. Alternative: inner sideplates 2 thinner, which means redoing 2 of the `M17` STEPs and rechecking their counterbores.
2. **Coolant jets.** Recommended: **drop the rear boss and the Loc-Lines; print short angled jets into the ring, nothing below Z 472.8 as modelled.** Fewer parts, and the `S10` nozzles go. The cost: jets cannot be re-aimed by hand. Alternative: turn the ring 180°; that clears the cover bare, but not once nozzles are fitted.
3. **Front stops 5 shorter (Y 344 to 339).** Recommended. Side effect: a front-row tool then backs out to Y 343.2, 18.2 behind the fixture plate. Tools hanging more than 48 below the nose must be **at most Ø36** there (Ø38 today); bigger ones go in the rear row.
4. **Front slot (D-273, "on hold, high priority").** It was set for the V3 tub. Does it still apply to V6? It must be answered before the base mould is drawn. Not planned here.

## Which parts each fix touches

| Fix | Files and BOM lines | Must be settled before |
|---|---|---|
| Tub spacers | `N02` panel cut sizes, splash extensions, front wall; `X18` (8 spacers) | Cutting tub panels; **quoting `M17`** (if the alternative is chosen) |
| Cover bolts | `A12` top-cover STEP and its JLCCNC price; curtain DXF width check | Ordering `A12` |
| Front stops | `ATC CY3B10 Stepped Mounts` print; the not-quoted 6061 `ATC_CY3B10_Front_Mount` STEP | Printing the mounts (P4) |
| Coolant ring | Ring print; `S10` | Printing the ring (P4) |
| Forks | 7 fork pairs | Making the forks; **needs the real spindle** |

## Global Constraints

- Never save Fusion documents: the owner saves. Never `exec` Fusion scripts with `python`.
- No stand-ins for real parts: if a bought nozzle is kept, stop and ask the owner for its STEP or drawing.
- Prices only from a live page (curl, never the browser) or from the owner, with the date. Never estimate.
- Each owner answer gets the next D-number in `docs/decisions.md` (next free: D-433).
- `docs/bom.csv`: CRLF; edit only the changed rows; run generators with `PYTHONUTF8=1`.
- Ask the owner before sending any message. Orders are placed by the owner, from 4 Jan 2027.

## Review Focus

1. Gantry away from home: bolts at Y 510 look clear at the modelled pose but are not. Task 1's check sweeps Y 0 to -400.
2. Ring fasteners, inlet fitting and hose, which the 12 Dec check left out. Task 2's check must include them.
3. Tool exit with a soft limit in front of home: require exit Y at most 439.5, not 441.47.
4. Long front-row tools against the fixture plate. Task 2 reports the largest diameter that clears.
5. `bom.csv` lines that hold an estimate but count as priced. Task 4 searches for `Est.`.

## Order

Task 4 steps 1 to 3 (quotes have lead time) → Task 1 → rest of Task 4 before 4 Jan → Tasks 2 and 3 before any ATC part is printed or ordered.

---

### Task 1: Gantry clears the tub and the cover bolts

**Files:** create `tools/fusion/v6_atc_change_check.py` (read-only). Change in Fusion: `Y Splash Shields`, `Splash Extension Left/Right`, `ATC Fixed Top Cover`, `ATC Top Cover (10x M5x16...)`.

**Produces:** `check_gantry()` and `check_tool_change()`, each printing one `PASS`/`FAIL` line per test; `run(_context)` calls both.

- [ ] **Step 1: Write `check_gantry()`.** On transient copies, move the gantry group by Y 0, -50 … -400. Assert: minimum distance from each `Sideplate_Inner` to the tub and splash extensions ≥ 1.5; overlap with every top-cover bolt, nut and washer = 0.
- [ ] **Step 2: Run it with `readOnly: true`.** Expected now: FAIL (gap 0.0; 6 bolts and 6 nuts hit over the sweep). If it passes, the check is wrong.
- [ ] **Step 3: Tub.** Draw the panels 5 thick, as bought (`N02`). Move each side panel and its extension 2 inboard (outer face X ±323); front wall, rear panel and top cover 4 narrower; 8 spacers, 2 thick, on the existing M6x20 screws. These still pass through the 6 mm frame wall (tip X ±335.4, wall ends ±331).
- [ ] **Step 4: Cover bolts.** Lengthen the cover's two side flanges downwards from Z 243 and put the 6 side bolts at Z 215, below the sideplates (Z 230).
- [ ] **Step 5: Run `check_gantry()`.** Expected: all PASS. Check the Fusion timeline has no new errors.
- [ ] **Step 6: Record** the D-number, new panel sizes in `N02`, spacers in `X18`; ask the owner to save; commit.

### Task 2: All 14 tools can be changed

**Files:** modify `tools/fusion/v6_atc_change_check.py`. Change in Fusion: `ATC CY3B10 Stepped Mounts`, `V6 KSS 80mm Coolant Ring`.

**Consumes:** Task 1's model and script.

- [ ] **Step 1: Write `check_tool_change()`.** For all 14 pockets (X -168 to 168 step 56; parked rows Y 513 and 578), rack out by the stroke read from the model, spindle Z -200.4. Poses: seated, 14.5 out, 16.5 out, then raised 60. Moving set: spindle (without its own `iso 10` holder), clamp, ring, ring screw and nut, inlet fitting if modelled. Fixed set: cover, curtain strip (not the soft curtain), forks, the other 13 holders, mounts, fixture plate. Assert overlap = 0, ring to cover gap ≥ 4, exit Y ≤ 439.5. Print the largest front-row tool diameter that clears the fixture plate.
- [ ] **Step 2: Run it.** Expected now: the rear 7 FAIL on exit Y (442.2) and on ring against cover.
- [ ] **Step 3: Stops.** Recess the front mounts' stop face from Y 344 to 339 over the carriage only (X ±193 to ±227, Z 140 to 164). The cylinder nut face stays at Y 344, leaving 13 of the 18 thickness.
- [ ] **Step 4: Ring.** Apply decision 2. Also take 1.0 off the ring's top face where it meets the tram plate (problem 7).
- [ ] **Step 5: Run the script.** Expected: 14 of 14 PASS, rear exit Y 437.2, cylinder slider about 19.7 short of its front nut.
- [ ] **Step 6: Export** the mounts and ring to `cad/v6/print/`, add them to `docs/printed-parts.md`, replace the 6061 front-mount STEP, re-export the top cover. Ask the owner to re-quote the `A12` sheet-metal pack and update `S10`. Remove the "do not print" warning from `docs/owner-todo.txt`. Commit.

### Task 3: Fork height (waits for the real spindle)

- [ ] **Step 1: Ask Jianken** (draft in `docs/supplier-messages.md`; the owner sends): "With an ISO20 holder clamped, what is the gap between the spindle nose face and the holder flange?"
- [ ] **Step 2: When the spindle and one holder arrive,** measure that gap with feeler gauges. Record it.
- [ ] **Step 3: Lower the fork tops** to at least 1.0 below the nose at pickup. If the flange sits flush, that is Z 211.15, 2 lower. The M5 screw heads (seat Z 207.65) must also stay below the new top: use low-head DIN 7984 screws (3.5 head) or a deeper seat.
- [ ] **Step 4: Print one fork pair** and try it by hand with the real holder and spindle before making the other six. Until then, no forks are made.

### Task 4: Wave 1 ready for 4 Jan

**Files:** `docs/bom.csv`, `docs/stock-metal-sourcing.md`, `docs/phase1-schedule.md`, 5 generated outputs.

- [ ] **Step 1: Divider.** Change `E12` and `docs/stock-metal-sourcing.md` from 150 × 302 to 150 × 300, and the Gmail draft to Phil. Show the owner the draft; send only on their yes.
- [ ] **Step 2: Owner quotes `M17` and `M18`** on JLCCNC (after decision 1), and says how the 10 promo pieces split. There are 19 candidates: `M17` 10, `M18` 5, `M12` 4 (2 BK12 risers, HM12 riser, tram plate).
- [ ] **Step 3: Owner refreshes the LiMo and StepperOnline baskets:** LiMo DDP sea shipping, HM12-60 hole spacing (49.5 or 50), StepperOnline German VAT and shipping.
- [ ] **Step 4: Replace the 4 estimates** (`E32`, `E34`, `T18` by curl; `E33` from Phil) with live prices, links and dates. Where curl fails, blank the price so it shows as unpriced.
- [ ] **Step 5: Re-price** `X18`, `X20`, `X21` from the owner's Westfield cart. First settle M5x16 or M5x20 for the rails: `X20` names one and prices the other.
- [ ] **Step 6: Regenerate and check.** `grep -c "Est\. £" docs/bom.csv` gives 0; unpriced Wave 1 lines = 0; totals in `docs/phase1-schedule.md` match `docs/phase1-cost.md`. Commit.
- [ ] **Step 7: Budget.** Put the new total to the owner against £5,500. Offer a saving only with a live price or quote behind it.
