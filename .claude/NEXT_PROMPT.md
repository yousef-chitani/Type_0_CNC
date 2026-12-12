# Next session

## Context (≤5 lines)
**81st session (11 Dec 2026):** task 36 done (5 Blender renders in `docs/img/renders/`, `docs/HANDOVER.md` 81st entry). **Renders session: round 2 check stills are done (82nd session); after the owner's OK, follow "Left" at the end of `docs/tasks/36-blender-renders.md`; read only that file plus `tools/blender/*.py`.** The order bundle below is unchanged, for its own session.
**79th session (11 Dec 2026):** Express Metals quote 0000748600 checked; steel split applied (`G16` £263.13 = K I Metals tubes/flat £147.93 live + Express 6 mm plate £115.20; `E12` £83.20); `F01` +1 × 1.26 kg Ampreg (7.18 kg, covers blend P1 up to 13 %). Phase 1 £4,892.60, Phase 1+2 £5,653.93 (£153.93 over the £5,500 target, `M17`/`M18` unpriced). New `docs/stock-metal-sourcing.md`. A Gmail draft to Phil (Express) is **not sent**: re-quote plate 810×710, E12 galv 820×330 + 150×302, E33 alu 820×170×3, M11 6082 450×280×25. Details: `docs/HANDOVER.md` 79th entry.

## Do this bundle: E12 divider check, then P3 (Wave 1 order lock-in) + P4
- [ ] **0. Fusion first (needs the Fusion MCP up; it failed to start on 11 Dec).** In `Type_0_v6`, measure the 2 mm PE EMC divider on the open backplate (BOM says 150 × 302) and what it touches at each end of the 302 side. If nothing needs 302, the owner wants **300**: change `E12` in `bom.csv`, `docs/stock-metal-sourcing.md` and the Gmail draft to Phil (thread "Cut-to-length mild steel box section, flat bar & 6 mm plate quote", account chitani.yousef). Ask the owner before sending the draft.
- [ ] **1. P3: Wave 1 (4 Jan 2027) pricing & order lock-in.** When Phil replies: update `G16` (plate at 710), `E12`, `E33`, `M11`. Confirm live prices/links for `E32`, `E34`, `T18` (curl, never the browser). Apply the owner's Westfield V6 fastener cart `X18`/`X20`/`X21`, refreshed LiMo & StepperOnline baskets, and the JLCCNC quote for `M17` + `M18`. Resolve the RS £46.87 free-delivery / StepperOnline DE VAT flags. **Ask the owner** how to split the January JLCCNC promo (10 pcs) between `M12`, `M17`, `M18`, and whether `M11`/`M12`/`M17`/`M18` move to 4 Jan (D-427). Sync `docs/phase1-schedule.md`; regenerate the 5 BOM outputs.
- [ ] **2. P4: Print & mould packs** (if time): STL/3MF from `Type_0_v6` (exhaust louvre, Y1/Y2 belt covers for P1S, KSS coolant ring for resin); EG base mould drawing pack (`F10`, D-397). P1S files in `cad/v6/print/`, listed in `docs/printed-parts.md`.

## Files to load (exact paths + line ranges)
- `.claude/CODEMAP.md`
- `docs/HANDOVER.md:9-22` (79th entry)
- `docs/stock-metal-sourcing.md` (whole, short)
- `docs/bom.csv` rows `E12`, `E32`–`E34`, `T18`, `G16`, `X18`, `X20`, `X21`, `M11`, `M12`, `M17`, `M18`
- `docs/phase1-schedule.md:30-37` (wave rows)

## Already known (don't re-investigate)
- Express Metals: collect only (no home delivery), quotes valid 24 h, hollow sections and flat bar only as full bars (7.5/12/6 m). Website: galv and alu sheet stocked to 3 mm (2500 × 1250), alu plate "supplied" cut to size incl. 6082. The 80×80×3 SHS (D-425) and 80×8 flat (old cast-base pads, D-393) are not needed.
- K I Metals: Store API works by curl (`/wp-json/wc/store/products?search=<SKU>`): per metre ex VAT, 2 cuts free then £1. RHS 120×80×6 £45.28, SHS 120×120×8 £67.05, flat 20×6 £2.31 (11 Dec).
- EG blend P1 (`docs/eg-mix-test-plan.md`): 50 % quartz / 40 % sand / 10 % whiting; resin 10–13 % from the bricks. Aggregate bag counts in F03/F04/F06 are right.
- Bead-blast saving in `v6-cost-savings-2026-12-08.md` is not evidenced: don't use it.
- Run BOM generators with `PYTHONUTF8=1` (`gen_bom_md.py` crashes on cp1252 and truncates `bom.md` otherwise). `docs/bom.csv`: CRLF; edit only the changed rows.
- Fusion: never save documents. No stand-ins for real parts. `git commit` needs `-c user.name=... -c user.email=...` (no git identity on this PC). Never commit the 2 untracked owner `*.step` files.

## Done when
- Divider size settled; Wave 1 has 0 unpriced lines with the owner's quotes applied; schedule synced; 5 BOM outputs regenerated; `python tools/codemap.py --check` passes.

## Then
Hand over (CLAUDE.md), tick TASKS.md, write the next NEXT_PROMPT.md with this template.
