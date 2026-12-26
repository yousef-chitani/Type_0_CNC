# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 26 Dec 2026 (127th session, task 43): v7C bed drawn, CAD tasks 1 to 3 done (D-551)
- **Fusion:** `Type_0_v7C` is a copy of `Type_0_v6.1` version 24, saved as version 4. v6.1 was only opened and copied: still version 24. `docs/bom.csv` not changed.
- **Done:** 178 bodies v7C drops are hidden and marked, not deleted (`cad/v7c/dropped.json`). The bed is drawn in its own component, 175 bodies: 4 cross tubes, 4 risers, new Y tubes, tub, caps, screws, printed nut holders and sand plugs. Sketch: `docs/v7c/bed_sketch.png`.
- **Checked:** `python -X utf8 tools/fusion/v7c_bed_cad.py check` prints PASS: heights as v6.1, no overlap of the bed with itself or with the parts v7C keeps, a key or spanner reaches every screw. Left on purpose: the bench (moves down in task 7), two motor leads (task 7), the rack rails' old holes (task 8).
- **Design changed in three places** (D-551): floor round the risers, not under them; lead holes at Y 145; tub walls to the floor and a rear wall.
- **Money: £5,503.77.** The longer tub walls add £4.73 of PVC by area. **Owner: buy it, the £4 over the limit is accepted (D-552).** C5 screws stay; C7 only above £5,504.
- **Not proved:** the joints in a simulation, spanner access with a real tube, the seal round the risers. Nothing yet holds the cross tubes to the bench.
- **Exact next step:** `.claude/NEXT_PROMPT.md` (tasks 5 and 6; task 4 waits for LiMo's housing drawing).

## 26 Dec 2026 (126th session, task 43): v7C designed and priced, £5,499.04, CAD not started (D-549)
- **Branch `claude/v7c`, worktree `.claude/worktrees/v7c`.** `docs/bom.csv` and `Type_0_v6.1` are not changed: v7C's prices are in `docs/v7c/budget.csv`.
- **Done:** design, budget, bed calculation, CAD steps. The casting, base plate, machined rollers and JLCCNC plates are replaced by bolted stock steel; everything that moves stays as v6.1.
- **Money:** £0.96 under the hard £5,500, so no real room; £247 of it is estimated. £5,000 is not reached. Held back, each with a loss: C7 screws £209, cheaper spindle drive £44, louder compressor £39. **Owner, 26 Dec: C7 is the fallback, only if the total passes £5,500; C5 stays for now (D-550).**
- **Not proved:** LiMo's nut housing size, the spindle's seal air, VAT in the UK motor shop's basket (£46), spanner access in the tubes, bolted joints. Table in section 7 of the design.
- **Exact next step:** tasks 1 to 3 of `docs/superpowers/plans/2026-12-26-v7c-cad.md`, in a new session on this branch: see `.claude/NEXT_PROMPT.md`. Before it, or beside it: ask LiMo for the DFU1605 housing drawing.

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
| `docs/assembly.md`, `cad/v2/assembly.py`, `cad/v2/out/assembly/` | **Old** CadQuery assembly of the fixed-gantry design: superseded by the Fusion 360 models (D-137, D-183); **the live CAD is `Type_0_v6.1`** (D-488; `Type_0_v6` and older are prior versions). `cad/v2/out/assembly/cast_in_features.md` has a section for the old EG tub |
| `cad/vendor/` | Manufacturer STEP files (and the Z motor PDF) used by the assembly |
| `docs/decisions.md` | Decision log D-01 … D-463 |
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
| `docs/phase1-schedule.md` | Order waves (the dated plan is `docs/commissioning-timeline.md`) |
| `docs/price-check-task-*.md`, `docs/cad-download-task.md`, `docs/supplier-messages.md` | Task files for the owner's local session, message drafts |
| `docs/review-task-eg-design.md`, `docs/review-eg-design-report.md` | EG design review: brief and report |

## 9. Working notes for the next session
- **Fusion 360 MCP:** configured in Antigravity via plugin `fusion-mcp` (`http://127.0.0.1:27182/mcp`). `Type_0_v6.1` is the live design (D-488). Saving is allowed if the model is not broken (D-453), with a version note.
- **CadQuery** isn't preinstalled in the cloud container: `pip install cadquery` (about 1 minute). `python cad/v2/assembly.py` takes about 2–3 minutes (vendor STEP import + clash check at 3 positions); `--envelopes` skips the vendor models.
- After changing the assembly, also run `cad/v2/enclosure.py`, `cad/v2/bench.py` and `cad/v2/base_cores_sketch.py` (they read `cad/v2/out/assembly/assembly_data.json` or the assembly numbers), and regenerate `cast_in_features.md` from the `features` list in `assembly_data.json` (one table per casting; no script in the repo).
- **Views:** `python cad/v2/render_views.py` re-renders the PNG views in `cad/v2/out/assembly/` (about 3 minutes; run it after `assembly.py`).
- **Rendering:** the CadQuery SVG exporter gives rotated views; use the matplotlib tessellation render instead. To view SVG drawings, screenshot them with Playwright (preinstalled).
- `docs/bom.csv` uses **CRLF** line endings and CSV-escaped quotes (`""`): keep both when editing.
- LinuxCNC can be tested in a Debian 12 Docker container (2.9.10 from linuxcnc.org); see `docs/linuxcnc.md` section 4.
