# Next session

## Context (≤5 lines)
**88th session (12 Dec 2026):** coolant collar (D-434) and tub changes (D-433, D-441) are in `Type_0_v6`. `check_gantry()` passes; 14 of 14 tools pass **without the coolant inlet fitting and hose**, which are not modelled (no STEP). Nothing exported.
**Not saved in Fusion** unless the owner has done it: version 62 holds only the front stops. Read `activeDocument.isModified` and the version first; never close or reload the document.
Waiting for the owner: save, OK on the collar (`docs/sketches/v6-coolant-collar-*.png`), fitting STEP, hose diameter and bend radius.
Phase 1 £4,927.35, Phase 1+2 £5,688.68, £188.68 over £5,500 (`M17`, `M18`, `E32` unpriced, `E33` still an estimate until Phil replies).

## Do this bundle: high-priority fixes (Wave 1 orders go out 4 Jan 2027)
- [ ] **0. HIGH PRIORITY: bellows price check, 250 tall** (`docs/price-check-task-20.md`). **Antigravity is running it (12 Dec): do not overwrite or commit that file half-finished;** Claude only reads the results table. `N01` holds 245 mm bellows said to stretch about 550; the front pair needs 627.
- [ ] **1. Plan Task 4 steps 1 to 3:** email to Phil is sent: put his prices in `G16`, `E12`, `E33`, `M11` when he replies (valid 24 h); owner quotes `M17`/`M18` on **Monday 14 Dec 2026** (leave unpriced, do not ask again); owner refreshes the LiMo and StepperOnline baskets.
- [ ] **2. Plan Task 4 steps 6 to 8.** Owner: RS basket price for `E32`. (Plan Task 1 is done except the owner's save.)
- [ ] **3. START HERE: plan Task 2, when the owner has answered.** Model the fitting and hose (real parts only) with the words `Coolant Ring` in the component name, then run `run()` of `tools/fusion/v6_coolant_collar.py` (expect 14 of 14). After the owner's OK on the collar: step 4b (PETG print file for the flow test), then step 6 exports, including the curtain DXFs (628 to 627 wide) and `S10`, `S11`. Task 3 waits for the real spindle. **If the owner has not answered, go to 4.**
- [ ] **4. Plan Task 5** (cable schedule, then all runs in Fusion, colour-coded), then **Task 6** (assembly rehearsal). Each is its own session or more.
- [ ] **5. P4 print and mould packs** (if time): STL/3MF from `Type_0_v6` (exhaust louvre, Y1/Y2 belt covers); EG base mould drawing pack (`F10`, D-397). Files in `cad/v6/print/`, listed in `docs/printed-parts.md`. The coolant ring and ATC mounts only after Task 2.

- Waiting on Wafer (Jianken): email sent 12 Dec, reply awaited, thread "Quote: JGL-80/2.2R24-20 spindle, DDP UK": pull stud and nose-to-flange gap (`docs/supplier-messages.md` §7).

## Files to load (exact paths + line ranges)
- `.claude/CODEMAP.md`
- `docs/superpowers/plans/2026-12-12-high-priority-fixes.md` (whole)
- For Task 4: `docs/stock-metal-sourcing.md`; `docs/bom.csv` rows `E12`, `E32`, `E33` (`E34` is decided, D-442), `T18`, `G16`, `X18`, `X20`, `X21`, `M11`, `M12`, `M17`, `M18`; `docs/phase1-schedule.md:30-37`

## Already known (don't re-investigate)
- Fitting: the inlet axis is +X at Y 491.97, Z 480.3, ending at X -175. The fitting must be 15.0 or less across the corners while under the spindle clamp (underside Z 487.8, to X -161), and fitting and hose 15.8 or less to stay 4 above the top cover. If the real one is bigger, move the inlet in `build()`. "Rack out" is tested at full stroke only, not swept.
- `check_tool_change()` and `check_gantry()`: run them in separate calls (5 min limit). The moving set is found by `Coolant Ring` in the component path.
- `tools/fusion/v6_tub_spacers.py` has been run: **do not run it again**. `write()` in `v6_coolant_collar.py` also runs once; to change the collar, edit `build()` and replace the body.
- Collar: 4 down pipes at 50/130/215/325° and jet bosses at 250/290°, to radius 51. Nothing may stand out past 43 at 90° (curtain strip, on the way up) or near 0/180° (neighbouring holders); the plan's radius 43 leaves only a 2.75 wall beside the Ø80 body.
- A STEP cannot be loaded in a read-only script: `cad/vendor/er16m_nut_22.smt` is the nut saved by Fusion for that.
- Found, not fixed: see "Found, not fixed" in the 88th handover entry (curtain DXFs, belt cover lids 0.2 into the bellows, cheek step 3.2, X chain support cuts the right rear bellows, pump flow).
- `git commit` here needs `-c user.name=Claude -c user.email=noreply@anthropic.com`.
- Run the check: `exec` the repo file inside `fusion_mcp_execute` (readOnly) and call `run(None)`. Takes well under a minute. Keep printed output short: the full body list is long.
- The timeline has 2308 items, 99 not healthy: compare against 99.
- Tub and cover now: panels X ±316.8 to ±321.8, cover 633.6 wide, flanges Z 207 to 268, side bolts Y 510/590/670 at Z 215; rear bolts X ±85/±250 at Z 251.
- The Ø22 nut STEP is in `cad/vendor/er16m_nut_22.step` (committed 67d4dab; measured, the jets clear it by 2.0 mm, see the plan).
- The plan's measurements. Straight jets from the ring's present height cannot reach the tool; use the close collar (radius ≤ 43). The Jianken drawing does not give the nose-to-flange gap.
- Express Metals: collect only, quotes valid 24 h, hollow sections and flat bar only as full bars. The 80×80×3 SHS and 80×8 flat are not needed.
- K I Metals: Store API works by curl (`/wp-json/wc/store/products?search=<SKU>`): per metre ex VAT, 2 cuts free then £1. RHS 120×80×6 £45.28, SHS 120×120×8 £67.05, flat 20×6 £2.31 (11 Dec).
- EG blend P1 (`docs/eg-mix-test-plan.md`): 50 % quartz / 40 % sand / 10 % whiting; resin 10–13 %. Bag counts in F03/F04/F06 are right.
- Bead-blast saving in `v6-cost-savings-2026-12-08.md` is not evidenced: don't use it.
- Run BOM generators with `PYTHONUTF8=1`. `docs/bom.csv`: CRLF; edit only the changed rows.
- Fusion: save only with the owner's approval for that save (owner, 12 Dec 2026), with a version note: what changed, D-number, check result. Saving by script with a note is untested: read the version and its `dataFile.description` back. Big scripts: one Fusion read can take minutes. No stand-ins for real parts. `git commit` needs `-c user.name=... -c user.email=...`. Never commit untracked owner `*.step` files.

## Done when
- The plan's checks pass; Wave 1 has 0 unpriced and 0 estimated lines; schedule synced; 5 BOM outputs regenerated; `python tools/codemap.py --check` passes.

## Then
Hand over (CLAUDE.md), tick TASKS.md, write the next NEXT_PROMPT.md with this template.
