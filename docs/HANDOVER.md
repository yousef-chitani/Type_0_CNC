# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 12 Dec 2026 (86th session): divider 300, gantry check script, splash extension clash found
- **Done:** `E12` divider 150 × 302 -> 150 × 300 in the BOM, the sourcing doc and the email to Phil (Express), **sent 12 Dec 2026 with the owner's OK**, no attachments; waiting for his reply. New read-only `tools/fusion/v6_atc_change_check.py` with `check_gantry()`; run on the model it FAILS as expected (gap 0.00 both sides; 6 bolts and 6 nuts hit). Plan Task 4 step 1 edits and Task 1 steps 1 and 2 done. In Fusion only the 9 grease fittings were hidden (**D-440**, owner; **model not saved**).
- **New finding (plan problem 10):** the left splash extension (X -325..-319, Z 270..305) already cuts the X rail end (X -320, Z 292; 206 mm³) and the X block's grease fitting (X -319.7, Z 281; 21 mm³). Moving it in by the D-433 washers makes it 660 and 173 mm³, and the HGW20CC (X -316.9) then touches. So **Task 1 step 3 cannot be done as written**. Lowest gantry part in that zone: M6 heads Z 270 (inboard, X -302.5); beyond |X| 303 the lowest is Z 277. The tub sides themselves (Z 110..270) clear everything; their bottoms must follow the sloped floor (Z 122 -> 110). The lower rear cheeks (X ±319..325, from Y 708.8) already overlap the tub's last 1.2 mm in Y and must be suited too.
- **Sketch:** `docs/sketches/v6-splash-strip-clash.png`. The grease fitting clash no longer counts (D-440); the rail and block remain.
- **Proposed, needs the owner:** drop both splash extensions and start the bellows at Z 270 instead of 305 (250 tall, `N01` says 215). Not modelled or priced.
- **X-roller lid:** engraved text removed (owner) in `cad/v6/mod_x_roller_lid.py`, the STEP/STL and `Type_0_v6` (not saved). Fit check all OK; size unchanged. The lid body was already hidden in the model and stays hidden.
- **`S06` settled (owner):** the BOM listing already offers the 35MS with the mini nut; no re-price. The pull stud match to the Jianken drawbar is still open: not in Jianken's emails or online; Gmail draft to Wafer ready, **not sent** (`docs/supplier-messages.md` §7, also asks the nose-to-flange gap).
- **Price check for Antigravity (high priority, owner):** `docs/price-check-task-20.md`, bellows 250 tall. New: the front pair must stretch to 627, `N01` says about 550.
- **Left:** all other steps of the plan. `M17`, `M18` still unpriced; 4 estimates still in the BOM.
- **Exact next step:** `.claude/NEXT_PROMPT.md`: get the owner's answer on the extensions, then Task 1 steps 3 to 6.

## 12 Dec 2026 (85th session): high-priority issues measured, plan written
- **Done:** plan `docs/superpowers/plans/2026-12-12-high-priority-fixes.md` (9 problems with evidence, 6 tasks). Owner's answers recorded as **D-433 to D-439** (D-439: holders stay ER16): washers behind the tub, printed jets, stops 5 shorter, front slot dropped, then all cable runs modelled and colour-coded, then a dress rehearsal of the assembly. Fusion read-only; no model, BOM or order change.
- **New findings:** the gantry sideplates rub the splash tub (0.0 gap, both sides); only the coolant ring's single rear boss hits the ATC cover; the Loc-Line nozzles were never modelled and would hit the forks, so "the front 7 work" holds only without nozzles; the tub is 6 mm in the model but 5 mm in `N02`; 4 BOM lines hold estimates (£117.99: `E32`–`E34` in Wave 1, `T18` in Wave 2).
- **Coolant jets:** straight jets from the present ring height are blocked by the spindle nose. A collar of radius 43 down to nose level is clear in every tool-change pose tested; jets from there clear the Ø22 mini nut of `S06` (35MS) and land near the tip by geometry. Nut STEP: `cad/vendor/er16m_nut_22.step`; the jets clear it by 2.0 with its face 35 below the nose. Shape not modelled, flow not tested.
- **Confirmed:** rear 7 tools need Y 442.2, home is 441.47; forks 1.0 above the flange; cover bolts hit the sideplates. The `E12` divider can be 300 instead of 302.
- **Left:** everything in the plan. The fix poses were tested on the bare ring only (no nozzles, hose or clamp screw).
- **Exact next step:** `.claude/NEXT_PROMPT.md`: plan Task 4 steps 1 to 3, then Task 1.

## 5. Owner's rules
- **Use the Q&A tool heavily** before decisions. Ask, don't assume. The owner pushes back on design details: take it seriously and check mouldability and casting orientation (e.g. D-113).
- **Only prices confirmed from a live page** (or given by the owner), with the date. Never estimate prices.
- **eBay allowed for new items only (no second-hand).** Few vendors; prefer B&Q / Screwfix (local), then RS. Flag swaps costing > 10% or £5 more.
- Supplier sites block this cloud session. Prices and vendor CAD come from the owner's **local browser session** via task files (`docs/price-check-task-N.md`, `docs/cad-download-task.md`). The owner logs in themselves; the session never handles credentials.
- **Cast, not welded.** Keep the frame in carriable pieces.
- Write plainly; record every decision in `docs/decisions.md` with a D-number (last: **D-440**).
- Design small low-load parts for printing (PETG) rather than buying (D-100, D-101).
- The owner uses **Fusion 360**; deliver CAD as STEP with named components.

## 8. Key files
| File | What |
|---|---|
| `docs/assembly.md`, `cad/v2/assembly.py`, `cad/v2/out/assembly/` | **Old** CadQuery assembly of the fixed-gantry design: superseded by the Fusion 360 models (D-137, D-183); **the live CAD is `Type_0_v6`** (V6, D-383 on; `Type_0_v5` and `Type_0_v4` are prior versions). `cad/v2/out/assembly/cast_in_features.md` has a section for the old EG tub |
| `cad/vendor/` | Manufacturer STEP files (and the Z motor PDF) used by the assembly |
| `docs/decisions.md` | Decision log D-01 … D-440 |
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
