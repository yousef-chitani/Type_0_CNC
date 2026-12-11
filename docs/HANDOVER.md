# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 11 Dec 2026 (80th session): task 36 plan, Blender 5.3 renders via the Blender MCP
- **Done:** plan `docs/superpowers/plans/2026-12-11-blender-renders.md` (4 tasks: probe Blender, export `Type_0_v6` STEP → glTF with names, scene + DLSS rendered-viewport denoiser picked from the 5.3 enum, deferred F12 renders). Task file `docs/tasks/36-blender-renders.md`, row 36.
- **Found:** Blender Lab MCP add-on 1.0.3 is installed in Blender 5.3 (socket bridge, port 9876, needs *Online access*), but no Claude-side MCP client is configured and nothing listened on 9876. The Fusion MCP did not start. blender.org/lab/mcp-server gives 403 to curl.
- **Left:** owner connects the Blender MCP (and Fusion MCP), answers the 6 plan questions (views, resolution, enclosure, bench, where outputs go, which image is the deliverable).
- **Exact next step:** new session, check the Blender MCP tools are listed, then plan Task 1. The P3/P4 bundle in `.claude/NEXT_PROMPT.md` is unchanged and still next for orders.

## 11 Dec 2026 (79th session): Express Metals quote checked, stock metal sourcing breakdown
- **Express Metals quote 0000748600** (11 Dec, valid 24 h, collect only, no home delivery): £1,070.96 inc. Tubes and flat bar only as full bars (120×120×8 SHS £607.20 for 12 m), so K I Metals stays for them; the **6 mm plate is £115.20 vs metals4U £235.45**. The quote also held the dropped 80×80×3 SHS (D-425) and the old 80×8 cast-base pads: not to buy.
- **New `docs/stock-metal-sourcing.md`:** every stock-metal line (G16, E12, E33, M11) by supplier. Split plan (K I Metals tubes/flat £147.93 live + Express plate) = £548.04 vs £698.37 in the BOM today (~£150 less). Live K I Metals is £44 under the £192.41 held in `G16`.
- **Gmail draft (not sent)** to Phil at Express in the quote thread: re-quote plate 810×710, E12 galv pieces, E33 3 mm alu 820×170, M11 25 mm 6082 450×280.
- **Steel split applied (owner):** `G16` £427.86 → £263.13 (K I Metals live £147.93 + Express plate £115.20), `E12` £68.80 → £83.20 (+£14.40 metals4U delivery). Outputs regenerated (run generators with `PYTHONUTF8=1`: `gen_bom_md.py` crashes on cp1252 otherwise). Schedule synced: waves £3,173.81 / £740.27 / £436.08 / £511.40; **Phase 1 £4,861.56, Phase 1+2 £5,622.89 (£122.89 over the £5,500 target, before M17/M18)**.
- **Resin and aggregate check (blend P1, `eg-mix-test-plan.md`):** base 19.66 L + 4 test bricks (9.2 kg EG). Resin need: 10 % 5.62 kg, 11 % 6.01, 12 % 6.41, 13 % 6.78 kg vs `F01` 5.92 kg, so **F01 covers only the 10 % mix** (the BOM's 4.42 kg used 2.25 kg/L, not the plan's 2.29–2.32). **Added (owner): F01 now 1 × 4.66 + 2 × 1.26 kg = 7.18 kg, £177.02 (+£31.04); Phase 1 £4,892.60, Phase 1+2 £5,653.93 (£153.93 over target).** Aggregate at 10 % (worst case) ≈ 49 kg, +10 % waste 54 kg: quartz 27 kg (2 × 25), sand 21.6 kg (2 × 20), whiting 5.4 kg (1 × 25): bag counts are right, not over-bought.
- **Bead-blast lever** in `v6-cost-savings-2026-12-08.md` marked not evidenced (owner).
- **Express stock (website, curl 11 Dec):** galv sheet 0.6–3 mm and alu sheet 0.9–3 mm in stock (2500 × 1250 sheets, cut to size); alu plate "supplied" cut to size incl. 6082 (may be bought in). Draft now also asks whether sheets are charged as cut pieces or full sheets.
- **Open: E12 EMC divider 150 × 302.** 302 has no source in the repo (only `bom.csv`); the backplate 820 × 330 is D-413. Owner asked if it can be 300: check in Fusion `Type_0_v6` what the divider touches at each end of its 302 side. The Fusion MCP did not start this session (not in the session's server list; owner restarts it).
- **Left:** (1) Fusion: measure the divider, then set 300 or keep 302 in the draft and `E12`; (2) owner sends the draft to Phil; (3) on reply, update G16 (plate at 710) / E12 / E33 / M11 in `bom.csv` and regenerate the outputs; (4) rest of P3 + P4.
- **Next step:** `.claude/NEXT_PROMPT.md`.
- **Next step:** `.claude/NEXT_PROMPT.md` (P3 + P4).

## 5. Owner's rules
- **Use the Q&A tool heavily** before decisions. Ask, don't assume. The owner pushes back on design details: take it seriously and check mouldability and casting orientation (e.g. D-113).
- **Only prices confirmed from a live page** (or given by the owner), with the date. Never estimate prices.
- **eBay allowed for new items only (no second-hand).** Few vendors; prefer B&Q / Screwfix (local), then RS. Flag swaps costing > 10% or £5 more.
- Supplier sites block this cloud session. Prices and vendor CAD come from the owner's **local browser session** via task files (`docs/price-check-task-N.md`, `docs/cad-download-task.md`). The owner logs in themselves; the session never handles credentials.
- **Cast, not welded.** Keep the frame in carriable pieces.
- Write plainly; record every decision in `docs/decisions.md` with a D-number (last: **D-431**).
- Design small low-load parts for printing (PETG) rather than buying (D-100, D-101).
- The owner uses **Fusion 360**; deliver CAD as STEP with named components.

## 8. Key files
| File | What |
|---|---|
| `docs/assembly.md`, `cad/v2/assembly.py`, `cad/v2/out/assembly/` | **Old** CadQuery assembly of the fixed-gantry design: superseded by the Fusion 360 models (D-137, D-183); **the live CAD is `Type_0_v6`** (V6, D-383 on; `Type_0_v5` and `Type_0_v4` are prior versions). `cad/v2/out/assembly/cast_in_features.md` has a section for the old EG tub |
| `cad/vendor/` | Manufacturer STEP files (and the Z motor PDF) used by the assembly |
| `docs/decisions.md` | Decision log D-01 … D-431 |
| `docs/open-questions.md` | What's still open, in priority order |
| `docs/portal-relocation.md` | Assessment: how the portal goes back in the same place after a move |
| `docs/handoff-opus-tasks.md` | Routine tasks with ready-to-paste briefs for a session on Opus 5.5 |
| `docs/pre-wave1-plan.md` | Week-by-week list of what to settle between 14 Nov 2026 and wave 1 (4 Jan 2027) |
| `docs/electrical.md` | Power, safety chain, 7I76EU pin map, VFD settings |
| `docs/linuxcnc.md`, `linuxcnc/type0/` | LinuxCNC config, simulator, PC set-up, bench tests |
| `cad/v2/bench.py`, `cad/v2/out/bench_*` | Timber bench: drawings, cut list, assembly |
| `cad/v2/enclosure.py`, `cad/v2/out/enclosure_*` | Enclosure (sized from the assembly) |
| `docs/printed-parts.md`, `cad/v2/printed_parts.py`, `cad/v2/out/print/` | Printed parts (PETG) |
| `docs/curing-heat.md`, `tools/cure_heat.py` | Cure process, self-heating estimate, post-cure, tent and heater (Ampreg 30, D-124), heat estimate, heater tent |
| `tools/portal_overhang.py` | Beam overhang check (D-95; beam is now 150 high, still fine) |
| `docs/eg-mix-test-plan.md` | **Mix design and test pieces** (task 6 draft): recipes, tests, pass marks, quantities, kit |
| `docs/v4-pour.md` | V4 lean EG fill quantities (`23.5 L`) and pour/tamping order (`D-315`, `D-336`) |
| `docs/eg-moulds.md`, `aggregates.md`, `epoxy-options.md` | Casting notes (partly v1 sizes: use the assembly for sizes) |
| `docs/bom.csv` + generated `bom.md`, `phase1-bom.xlsx`, `phase1-cost.md` | Parts and costs |
| `docs/phase1-schedule.md` | Timeline and order waves |
| `docs/price-check-task-*.md`, `docs/cad-download-task.md`, `docs/supplier-messages.md` | Task files for the owner's local session, message drafts |
| `docs/review-task-eg-design.md`, `docs/review-eg-design-report.md` | EG design review: brief and report |

## 9. Working notes for the next session
- **Fusion 360 MCP:** configured in Antigravity via plugin `fusion-mcp` (`http://127.0.0.1:27182/mcp`). `Type_0_v6` is the live V6 design (`Type_0_v5` and `Type_0_v4` are prior versions); do not save Fusion documents unless asked by the owner.
- **CadQuery** isn't preinstalled in the cloud container: `pip install cadquery` (about 1 minute). `python cad/v2/assembly.py` takes about 2–3 minutes (vendor STEP import + clash check at 3 positions); `--envelopes` skips the vendor models.
- After changing the assembly, also run `cad/v2/enclosure.py`, `cad/v2/bench.py` and `cad/v2/base_cores_sketch.py` (they read `cad/v2/out/assembly/assembly_data.json` or the assembly numbers), and regenerate `cast_in_features.md` from the `features` list in `assembly_data.json` (one table per casting; no script in the repo).
- **Views:** `python cad/v2/render_views.py` re-renders the PNG views in `cad/v2/out/assembly/` (about 3 minutes; run it after `assembly.py`).
- **Rendering:** the CadQuery SVG exporter gives rotated views; use the matplotlib tessellation render instead. To view SVG drawings, screenshot them with Playwright (preinstalled).
- `docs/bom.csv` uses **CRLF** line endings and CSV-escaped quotes (`""`): keep both when editing.
- LinuxCNC can be tested in a Debian 12 Docker container (2.9.10 from linuxcnc.org); see `docs/linuxcnc.md` section 4.
