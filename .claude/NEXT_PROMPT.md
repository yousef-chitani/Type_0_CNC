# Next session

## Context (≤5 lines)
**85th session (12 Dec 2026):** high-priority issues measured in Fusion (read-only) and planned in `docs/superpowers/plans/2026-12-12-high-priority-fixes.md`. The owner's answers are D-433 to D-438. Nothing changed yet in the model or the BOM.
**79th session (11 Dec 2026):** steel split applied (`G16` £263.13, `E12` £83.20). Phase 1 £4,892.60, Phase 1+2 £5,653.93 (£153.93 over the £5,500 target, `M17`/`M18` unpriced). A Gmail draft to Phil (Express) is **not sent**: plate 810×710, E12 galv 820×330 + 150×302, E33 alu 820×170×3, M11 6082 450×280×25.

## Do this bundle: high-priority fixes (Wave 1 orders go out 4 Jan 2027)
- [ ] **0. Settle ER16 or ER20** (owner said ER20 on 12 Dec; `S06`/`S07`/D-414 say ER16). See "Open, owner" in the plan.
- [ ] **1. Plan Task 4 steps 1 to 3** (quotes first: they have lead time). Ask before sending the draft to Phil.
- [ ] **2. Plan Task 1** (gantry against tub and cover bolts), then the rest of Task 4.
- [ ] **3. Plan Task 2** (all 14 tools). Task 3 waits for the real spindle.
- [ ] **4. Plan Task 5** (cable schedule, then all runs in Fusion, colour-coded), then **Task 6** (assembly rehearsal). Each is its own session or more.
- [ ] **5. P4 print and mould packs** (if time): STL/3MF from `Type_0_v6` (exhaust louvre, Y1/Y2 belt covers); EG base mould drawing pack (`F10`, D-397). Files in `cad/v6/print/`, listed in `docs/printed-parts.md`. The coolant ring and ATC mounts only after Task 2.

## Files to load (exact paths + line ranges)
- `.claude/CODEMAP.md`
- `docs/superpowers/plans/2026-12-12-high-priority-fixes.md` (whole)
- For Task 4: `docs/stock-metal-sourcing.md`; `docs/bom.csv` rows `E12`, `E32`–`E34`, `T18`, `G16`, `X18`, `X20`, `X21`, `M11`, `M12`, `M17`, `M18`; `docs/phase1-schedule.md:30-37`

## Already known (don't re-investigate)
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
