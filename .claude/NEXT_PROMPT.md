# Next session

## Context (≤5 lines)
**87th session (12 Dec 2026):** `X18`, `X20` (M5x20), `X21`, `T18` priced live; `E32`, `E34` blanked (RS blocks curl). `check_tool_change()` written; front stops cut to Y 339 (D-435): front 7 tools pass, rear 7 fail **only on the coolant ring**. The cut is **not saved** in Fusion (owner saves; never close or reload the document).
**D-441 (owner, 12 Dec):** both splash extensions dropped, bellows start at Z 270 (250 tall). Task 1 step 3 is free; not modelled yet. Before asking the owner to save, read `activeDocument.isModified`.
Phase 1 £4,904.37, Phase 1+2 £5,665.70 (£165.70 over the £5,500 target; `M17`, `M18`, `E32`, `E34` unpriced, `E33` still an estimate until Phil replies).

## Do this bundle: high-priority fixes (Wave 1 orders go out 4 Jan 2027)
- [ ] **0. HIGH PRIORITY: bellows price check, 250 tall** (`docs/price-check-task-20.md`). **Antigravity is running it (12 Dec): do not overwrite or commit that file half-finished;** Claude only reads the results table. `N01` holds 245 mm bellows said to stretch about 550; the front pair needs 627.
- [ ] **1. Plan Task 4 steps 1 to 3:** email to Phil is sent: put his prices in `G16`, `E12`, `E33`, `M11` when he replies (valid 24 h); owner quotes `M17`/`M18` on **Monday 14 Dec 2026** (leave unpriced, do not ask again); owner refreshes the LiMo and StepperOnline baskets.
- [ ] **2. Plan Task 1 steps 3 to 6** (D-441: delete both extensions, bellows from Z 270; add the X rail and X block to `check_gantry()`, whose assert of 5 tub bodies becomes 3), then Task 4 steps 6 to 8. Owner: RS basket prices for `E32`, `E34`.
- [ ] **3. START HERE, not blocked: plan Task 2 steps 4 and 4a** (coolant collar, jet check), then step 5 (expect 14 of 14). **Show the owner before exporting anything.** Task 3 waits for the real spindle.
- [ ] **4. Plan Task 5** (cable schedule, then all runs in Fusion, colour-coded), then **Task 6** (assembly rehearsal). Each is its own session or more.
- [ ] **5. P4 print and mould packs** (if time): STL/3MF from `Type_0_v6` (exhaust louvre, Y1/Y2 belt covers); EG base mould drawing pack (`F10`, D-397). Files in `cad/v6/print/`, listed in `docs/printed-parts.md`. The coolant ring and ATC mounts only after Task 2.

- Waiting on Wafer (Jianken): email sent 12 Dec, reply awaited, thread "Quote: JGL-80/2.2R24-20 spindle, DDP UK": pull stud and nose-to-flange gap (`docs/supplier-messages.md` §7).

## Files to load (exact paths + line ranges)
- `.claude/CODEMAP.md`
- `docs/superpowers/plans/2026-12-12-high-priority-fixes.md` (whole)
- For Task 4: `docs/stock-metal-sourcing.md`; `docs/bom.csv` rows `E12`, `E32`–`E34`, `T18`, `G16`, `X18`, `X20`, `X21`, `M11`, `M12`, `M17`, `M18`; `docs/phase1-schedule.md:30-37`

## Already known (don't re-investigate)
- The check does not cover the inlet fitting and hose (not modelled): model them with the collar (plan Review Focus 2). "Rack out" is tested at full stroke only, not swept.
- `check_tool_change()` takes 33 s, `check_gantry()` under a minute: run them in separate calls (5 min limit). It finds the ring by `Coolant Ring` in the component path: keep those words in the collar's name. The ring-to-cover gap of 4 is vertical; at 16.5 out a radius-43 collar is only about 0.6 in front of the curtain strip (Y 482.8).
- Ring now: component `V6 KSS 80mm Coolant Ring (D-400):1`, one body, X -296..-174, Y 374..502.5, Z 462.8..487.8; spindle axis X -235, Y 441.47; nose face Z 413.8; clamp underside Z 487.8; tram plate underside Z 487.3. Its M5x25 clamp screw and nut: `V6 Fasteners (Modeled)` > `KSS Coolant Ring Clamp`.
- `git commit` here needs `-c user.name=Claude -c user.email=noreply@anthropic.com`.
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
- Fusion: save only with the owner's approval for that save (owner, 12 Dec 2026), with a version note: what changed, D-number, check result. Saving by script with a note is untested: read the version and its `dataFile.description` back. Big scripts: one Fusion read can take minutes. No stand-ins for real parts. `git commit` needs `-c user.name=... -c user.email=...`. Never commit untracked owner `*.step` files.

## Done when
- The plan's checks pass; Wave 1 has 0 unpriced and 0 estimated lines; schedule synced; 5 BOM outputs regenerated; `python tools/codemap.py --check` passes.

## Then
Hand over (CLAUDE.md), tick TASKS.md, write the next NEXT_PROMPT.md with this template.
