# Next session

## Context (≤5 lines)
**97th (14 Dec):** taller Z plate support, error budget, tube, A10 to A12: `docs/v6-part-a-checks.md`. **98th (14 Dec): D-453 to D-456; Fusion saved as version 66. 99th: D-457 to D-459. 100th: 15 mm plate drawn, Fusion version 67.** **95th:** night check, Fusion part done. **91st session (12 Dec 2026):** colours approved (D-449), X limit -225 (D-450), fluid runs go first (D-451) and are planned, not routed. **88th:** coolant collar (D-434) and tub changes (D-433, D-441) are in `Type_0_v6`. `check_gantry()` passes; the tool change passes 7 of 14 until the rack stop is settled (0.7 short on reach, no contact), **without the coolant inlet fitting and hose**, which are not modelled (no STEP). Nothing exported.
Saved in Fusion as version 67 (15 mm Z plate). Never close or reload the document.
Waiting for the owner: fitting STEP (January, D-443), hose diameter and bend radius.
Phase 1 £4,926.44, Phase 1+2 £5,688.61, £188.61 over £5,500 (`M17`, `M18`, `E32` unpriced, `E33` still an estimate until Phil replies).

**Order of work until 4 January: `docs/run-up-to-order.md`. Follow its steps 1 to 7; the items below are the detail.** The owner also wants a cheaper water tube (end of that page).

**Every CAD change: run `docs/cad-check-list.md` before showing or exporting it** (owner, 14 Dec).

## Do this bundle: high-priority fixes (Wave 1 orders go out 4 Jan 2027)
- [ ] **0a0. Part A of `docs/v6-improvements.md`, before any Wave 1 order.** Read `docs/v6-night-check-2026-12-14.md` first: A1 and A2 are measured, do not measure them again.
  - a. **Done (97th session), all in `docs/v6-part-a-checks.md`:** Z plate held higher up, V6 error budget, tube answer, A10, A11, A12. HM10-60 and HM12-60: LiMo has CAD files on its mount page (links and sizes in "LiMo message, cut down"); get the owner's yes, download to `cad/vendor/`, measure foot and motor holes. LiMo prices: site and basket first, email only for the rest (owner, 14 Dec). Do not redo these. **Still open, no owner needed:** 12 mm push-in fittings for the Festo tube (the `S05` barbs do not suit it), and how it joins the spindle's water ports.
  - a2. **Baskets and `E32`** (owner, 14 Dec: ask Antigravity). It failed: its browser needs the chat open in an Antigravity window. When the owner has opened it, ask again with `--conversation 5ceffca4-0d90-487e-ad6c-9746a021b9d2`, only for what "Not seen" lists. `M14` needs a new source: Germany is out of stock.
  - b0. **Antigravity answers** (`C:/Users/FQN/claude-antigravity/outbox/`). Tube: `20261214042955-20f057` timed out without an answer; its chat `fc2df838-6c51-45e2-b7ec-3cfb0555d584` was asked at 05:20 to finish, read the newest answer file. Still to come: `20261214043828-a7e351`, `...043830-681ac5`, `...043832-5fa0cb`, `...043834-beb3d8` (Z mount, steel plate, epoxy, safety relay + M8 sensors + chain cable). Do not ask again while they are in `inbox/` or `work/`. Check by curl before using any price.
  - b. **Decided (D-453 to D-456):** steel Z plate and no taller roller; best documented rail seats (epoxy) priced against a grinding quote; Z mount and coupling may change. All figures and drafts: the two "98th session" sections of `docs/v6-part-a-checks.md`.
  - b1. **Decided 14 Dec:** 15 mm steel plate (D-457), 12.9 rail screws (D-458, `X20` done), class H rails (D-459; LiMo's price still to come, the BOM shows class C). **Ask the owner, a few at a time, also as plain text for voice:** **put to the owner on 14 Dec, 100th session:** the rack stop (let the rear pockets come to 1.27 from home, or move a screw hole 2 and cut), the LiMo message (now two questions, only if the basket has no class H choice) (class H price is in it) the VFD message and A3. **Then** A10 to A14. Suggested: A10 keep `E04`, turned down to 43 to 45 V; A12 compare fresh baskets, the split saves only about £29; A13 buy `S04` only with the chain, chain-rated; A14 four M8 PNP-NC sensors and a spare. Do not press for the Gemmak email: the owner will do it later. Nothing has been sent.
  - c. **15 mm plate: drawn (version 67); do not run `tools/fusion/v6_zplate_15.py` again.** Left: the rack stop after the owner's choice (then 14 of 14), `M12` (take the plate out of the aluminium pack, with live steel price), and the Z sensor mount, drawn 1.3 into the back of the plate. **When the mount's drawing is in:** HM10 mount, 8 x 10 coupling and the NEMA 24 brake motor (STEP is in `cad/vendor/`).
  - Do not order `M12`, `M18`, `M13`, `M08`, `X20`, `S04`, `E10` as they stand.
- [ ] **0. Fluid runs, first (D-451).** Read "Fluid runs first" in `docs/v6-cable-schedule.md` and show `docs/sketches/v6-fluid-runs.png`. In this order:
  - a. Antigravity: the older answers are read; results in `docs/v6-part-a-checks.md`. Cable and chain sizes are in the schedule (open the makers' PDFs to check them).
  - b. **The 25 x 38 chain is too small:** a bigger one fits (about 77 inside, at most 94 outside, radius 75; see "Does a bigger chain fit?" in the schedule). Prices are in the schedule (igus 2400.07.075.0 £179.30, Amazon £114.08); get the owner's choice, then its STEP. The X loop also hits the left rear bellows: move its moving bracket right by 75 to 90, and raise both moving ends about 42. Sketch: `docs/sketches/v6-chain-too-small.png`.
  - b2. **Before buying the chain (92nd session):** 25 x 77 only fits water hoses of 13 outside or less (12 is safer). Hose suggested to the owner 14 Dec: 12 x 8 polyether polyurethane, Festo PUN-H-12X2-RT-25, with 12 mm push-in fittings instead of barbs (waiting for a yes). Then get the outside sizes of the motor and encoder cables. Sums: `docs/cnc-course-review.md`.
  - c. Owner: confirm the bench hole (545, 690); pick the shop air spot on the right side (D-452; only doors there now); pick the wall seal from 2 or 3 real parts. Never email Jianken about the ports.
  - d. When the chain STEP is in `cad/vendor/`: move the X chain's fixed-end support at least 15 inwards, out of the right rear bellows; then route A02 to A05 and H01 to H03, then A01, A06, A07. Check moving runs at both ends of travel (X -225 to 225).
  - e. Correct `S05`, `S10` (about 11 m of 8 mm hose, not 5) and `P05` with live prices.
- Bellows: done (D-447, version 65). Keep 4 pieces: no seller states the squashed length or that they can be cut.
- [ ] **1. Plan Task 4 steps 1 to 3:** email to Phil is sent: put his prices in `G16`, `E12`, `E33`, `M11` when he replies (valid 24 h); owner quotes `M17`/`M18` on **Monday 14 Dec 2026** (leave unpriced, do not ask again); owner refreshes the LiMo and StepperOnline baskets.
- [ ] **2. Plan Task 4 steps 6 to 8.** Owner: RS basket price for `E32`. (Plan Task 1 is done except the owner's save.)
- [ ] **3. Plan Task 2, rest.** Collar accepted (D-443). Can be done now: step 6 exports (collar for PETG, mounts, top cover; the curtain files are done, D-444), `docs/printed-parts.md`, `S10`, `S11`. **In January, with the real fittings:** model fitting and hose (words `Coolant Ring` in the component name), run `run()` of `tools/fusion/v6_coolant_collar.py` (expect 14 of 14 once the rack stop is settled), then step 4b, the PETG flow test, and tune. Task 3 waits for the real spindle.
- [ ] **4. Plan Task 5, electrical cables, after item 0.** Colours approved. Put the relay or second contactor and the plug prices to the owner; `E10` to M8 PNP-NC (D-448) when priced. Then route in Fusion (`tools/fusion/v6_cables.py`). Then **Task 6** (assembly rehearsal), its own session.
- [ ] **4b. Owner's answers on `docs/cnc-course-review.md`:** spindle cable screen at both ends, antifreeze, shed RCD; then bring `docs/electrical.md` up to date with the BOM (with item 4).
- [ ] **5. P4 print and mould packs** (if time): STL/3MF from `Type_0_v6` (exhaust louvre, Y1/Y2 belt covers); EG base mould drawing pack (`F10`, D-397). Files in `cad/v6/print/`, listed in `docs/printed-parts.md`. The coolant ring and ATC mounts only after Task 2.

- Waiting on Wafer (Jianken): email sent 12 Dec, reply awaited, thread "Quote: JGL-80/2.2R24-20 spindle, DDP UK": pull stud and nose-to-flange gap (`docs/supplier-messages.md` §7).

## Files to load (exact paths + line ranges)
- For item 0a0: `docs/v6-part-a-checks.md`, `docs/v6-night-check-2026-12-14.md`, `docs/v6-improvements.md`, `tools/v6_z_stiffness.py`
- For items 0 and 4: `docs/price-check-task-20.md`, `docs/v6-cable-schedule.md`
- `.claude/CODEMAP.md`
- `docs/superpowers/plans/2026-12-12-high-priority-fixes.md` (whole)
- For Task 4: `docs/stock-metal-sourcing.md`; `docs/bom.csv` rows `E12`, `E32`, `E33` (`E34` is decided, D-442), `T18`, `G16`, `X18`, `X20`, `X21`, `M11`, `M12`, `M17`, `M18`; `docs/phase1-schedule.md:30-37`

## Already known (don't re-investigate)
- Fitting: the inlet axis is +X at Y 491.97, Z 480.3, ending at X -175. The fitting must be 15.0 or less across the corners while under the spindle clamp (underside Z 487.8, to X -161), and fitting and hose 15.8 or less to stay 4 above the top cover. If the real one is bigger, move the inlet in `build()`. "Rack out" is tested at full stroke only, not swept.
- `check_tool_change()` and `check_gantry()`: run them in separate calls (5 min limit). The moving set is found by `Coolant Ring` in the component path.
- `tools/fusion/v6_tub_spacers.py` has been run: **do not run it again**. `write()` in `v6_coolant_collar.py` also runs once; to change the collar, edit `build()` and replace the body.
- Collar: 4 down pipes at 50/130/215/325° and jet bosses at 250/290°, to radius 51. Nothing may stand out past 43 at 90° (curtain strip, on the way up) or near 0/180° (neighbouring holders); the plan's radius 43 leaves only a 2.75 wall beside the Ø80 body.
- A STEP cannot be loaded in a read-only script: `cad/vendor/er16m_nut_22.smt` is the nut saved by Fusion for that.
- Found, not fixed: see "Found, not fixed" in the 88th handover entry (belt cover lids 0.2 into the bellows, cheek step 3.2, X chain support cuts the right rear bellows, pump flow).
- `git commit` here needs `-c user.name=Claude -c user.email=noreply@anthropic.com`.
- Run the check: `exec` the repo file inside `fusion_mcp_execute` (readOnly) and call `run(None)`. Takes well under a minute. Keep printed output short: the full body list is long.
- The timeline has 2318 items, 99 not healthy: compare against 99. The enclosure, pneumatic panel and cabinet are **hidden** in the model: a clash test of visible parts only skips them.
- Fusion API: moving a face fails (`featVec.size() > 0`), a body Move takes its vector in world axes. Moving linked parts: suppress the links, `transformOccurrences(..., True)`, snapshot, make the links again (`v6_zplate_15.py`).
- Tub and cover now: panels X ±316.8 to ±321.8, cover 633.6 wide, flanges Z 207 to 268, side bolts Y 510/590/670 at Z 215; rear bolts X ±85/±250 at Z 251.
- The Ø22 nut STEP is in `cad/vendor/er16m_nut_22.step` (committed 67d4dab; measured, the jets clear it by 2.0 mm, see the plan).
- The plan's measurements. Straight jets from the ring's present height cannot reach the tool; use the close collar (radius ≤ 43). The Jianken drawing does not give the nose-to-flange gap.
- Express Metals: collect only, quotes valid 24 h, hollow sections and flat bar only as full bars. The 80×80×3 SHS and 80×8 flat are not needed.
- K I Metals: Store API works by curl (`/wp-json/wc/store/products?search=<SKU>`): per metre ex VAT, 2 cuts free then £1. RHS 120×80×6 £45.28, SHS 120×120×8 £67.05, flat 20×6 £2.31 (11 Dec).
- EG blend P1 (`docs/eg-mix-test-plan.md`): 50 % quartz / 40 % sand / 10 % whiting; resin 10–13 %. Bag counts in F03/F04/F06 are right.
- Bead-blast saving in `v6-cost-savings-2026-12-08.md` is not evidenced: don't use it.
- Run BOM generators with `PYTHONUTF8=1`. `docs/bom.csv`: CRLF; edit only the changed rows.
- Fusion: saving is allowed if the model is not broken (D-453), with a version note: what changed, D-number, check result. Saving by script works (version 67; the new number shows a few seconds later): read the version and its `dataFile.description` back. Big scripts: one Fusion read can take minutes. No stand-ins for real parts. `git commit` needs `-c user.name=... -c user.email=...`. Never commit untracked owner `*.step` files.

## Done when
- The plan's checks pass; Wave 1 has 0 unpriced and 0 estimated lines; schedule synced; 5 BOM outputs regenerated; `python tools/codemap.py --check` passes.

## Then
Hand over (CLAUDE.md), tick TASKS.md, write the next NEXT_PROMPT.md with this template.
