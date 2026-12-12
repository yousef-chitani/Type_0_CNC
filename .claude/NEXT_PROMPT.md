# Next session

## Context (≤5 lines)
**86th session (12 Dec 2026):** divider `E12` now 150 × 300 (BOM, docs, email to Phil **sent 12 Dec**: look for his reply in Gmail). `tools/fusion/v6_atc_change_check.py` has `check_gantry()` (fails as it should). Model: only the 9 grease fittings hidden (D-440) and the X-roller lid text removed, **not saved**.
**Blocked:** plan Task 1 step 3. The splash extensions (Z 270 to 305) cut the X rail end, and D-433's move makes it worse (plan problem 10). Ask the owner first: drop them and start the bellows at Z 270? Record as D-441. Sketch: `docs/sketches/v6-splash-strip-clash.png`.
Phase 1 £4,892.60, Phase 1+2 £5,653.93 (£153.93 over the £5,500 target, `M17`/`M18` unpriced).

## Do this bundle: high-priority fixes (Wave 1 orders go out 4 Jan 2027)
- [ ] **0. HIGH PRIORITY: bellows price check, 250 tall** (`docs/price-check-task-20.md`). **The owner gives this to Antigravity; Claude does not run it,** only reads the results table. `N01` holds 245 mm bellows said to stretch about 550; the front pair needs 627.
- [ ] **1. Plan Task 4 steps 1 to 3:** email to Phil is sent: put his prices in `G16`, `E12`, `E33`, `M11` when he replies (valid 24 h); owner quotes `M17`/`M18`; owner refreshes the LiMo and StepperOnline baskets.
- [ ] **2. Plan Task 1 steps 3 to 6** (after the owner's answer), then Task 4 steps 4 to 8.
- [ ] **3. Plan Task 2** (all 14 tools). Task 3 waits for the real spindle.
- [ ] **4. Plan Task 5** (cable schedule, then all runs in Fusion, colour-coded), then **Task 6** (assembly rehearsal). Each is its own session or more.
- [ ] **5. P4 print and mould packs** (if time): STL/3MF from `Type_0_v6` (exhaust louvre, Y1/Y2 belt covers); EG base mould drawing pack (`F10`, D-397). Files in `cad/v6/print/`, listed in `docs/printed-parts.md`. The coolant ring and ATC mounts only after Task 2.

- Waiting on the owner: Gmail draft to Wafer (Jianken), pull stud and nose-to-flange gap (`docs/supplier-messages.md` §7).

## Files to load (exact paths + line ranges)
- `.claude/CODEMAP.md`
- `docs/superpowers/plans/2026-12-12-high-priority-fixes.md` (whole)
- For Task 4: `docs/stock-metal-sourcing.md`; `docs/bom.csv` rows `E12`, `E32`–`E34`, `T18`, `G16`, `X18`, `X20`, `X21`, `M11`, `M12`, `M17`, `M18`; `docs/phase1-schedule.md:30-37`

## Already known (don't re-investigate)
- Run the check: `exec` the repo file inside `fusion_mcp_execute` (readOnly) and call `run(None)`. Takes well under a minute. Keep printed output short: the full body list is long.
- Model: `Y Splash Shields` is made of 6 extrudes, a move and an extend (sketch-driven); top cover, its bolts and the M6 tub bolts are Base Features. The timeline has 99 items not healthy **before** any change: compare against 99.
- Top cover now: flanges X ±319 outside, Z 243 to 268, holes Ø5.5 at Y 510/590/670, Z 251. Tub sides and extensions X ±319..325; the left one hits the rail.
- The Ø22 nut STEP is in `cad/vendor/er16m_nut_22.step` (committed 67d4dab; measured, the jets clear it by 2.0 mm, see the plan).
- The plan's measurements. Straight jets from the ring's present height cannot reach the tool; use the close collar (radius ≤ 43). The Jianken drawing does not give the nose-to-flange gap.
- Express Metals: collect only, quotes valid 24 h, hollow sections and flat bar only as full bars. The 80×80×3 SHS and 80×8 flat are not needed.
- K I Metals: Store API works by curl (`/wp-json/wc/store/products?search=<SKU>`): per metre ex VAT, 2 cuts free then £1. RHS 120×80×6 £45.28, SHS 120×120×8 £67.05, flat 20×6 £2.31 (11 Dec).
- EG blend P1 (`docs/eg-mix-test-plan.md`): 50 % quartz / 40 % sand / 10 % whiting; resin 10–13 %. Bag counts in F03/F04/F06 are right.
- Bead-blast saving in `v6-cost-savings-2026-12-08.md` is not evidenced: don't use it.
- Run BOM generators with `PYTHONUTF8=1`. `docs/bom.csv`: CRLF; edit only the changed rows.
- Fusion: never save documents. Big scripts: one Fusion read can take minutes. No stand-ins for real parts. `git commit` needs `-c user.name=... -c user.email=...`. Never commit untracked owner `*.step` files.

## Done when
- The plan's checks pass; Wave 1 has 0 unpriced and 0 estimated lines; schedule synced; 5 BOM outputs regenerated; `python tools/codemap.py --check` passes.

## Then
Hand over (CLAUDE.md), tick TASKS.md, write the next NEXT_PROMPT.md with this template.
