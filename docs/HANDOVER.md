# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 25 Dec 2026 (111th session): brass plates sketched, on hold (D-493)
- **Done:** two plates sketched, no shared information: `docs/sketches/v6-nameplates.png`, from `tools/nameplate_sketch.py`. The owner wants them among the first parts milled on the machine.
- **Checked on the drawing only:** a 1 mm cutter reaches 99.9 % of the oval's background and 99.4 % of the data plate's open background; the data plate's small lettering needs an engraving cutter. The finest serif strokes are under 0.5 mm.
- **Left, not before commissioning:** confirm the wording ("Swansea", "001", "2027" are proposals), CAD of both parts, measured travels; price the brass and two cutters before the 6 Sep 2027 order (`docs/tooling-list.md`, end).
- **Exact next step:** unchanged by this: `.claude/NEXT_PROMPT.md`, job 1.

## 25 Dec 2026 (110th session): the owner's eight jobs, only prices read
- **The owner's list, in order of importance:** `.claude/NEXT_PROMPT.md`. **None of the eight jobs is finished**; no BOM line, CAD, LinuxCNC file or guide was changed. Stopped at about 194k tokens, late against the 130k rule: reading the start-up files whole took most of it.
- **Wave 2 prices read by curl, 25 Dec, inc VAT, TLC-Direct (not in the BOM yet):** 3-core 1.5 mm2 H07RN-F flex £1.94 a metre (`/Products/CAHO7RNF1dot5slash3.html`); Masterplug heavy duty 13 A plug, TL RPT13W, £2.04 (fuse not confirmed; `/Main_Index/Wiring_Accessories_Menu_Index/Plugs_Tops/index.html`); Cat5e lead 2 m £1.38, 3 m £1.50 (`/Products/CX302R.html`, `CX303R.html`); green-yellow 4 mm2 6491X £0.72 a metre, 6 mm2 £1.03, cut to length (`/Main_Index/Cable_Index/Singles_2/index.html`, `Singles_1`). `E31` comes from the same shop, so one basket. **Not seen:** TLC's delivery charge (its page fills in by script).
- **Still to find:** a flexible earth for the gantry (run C42; 6491X is not flexible, and TLC's tri-rated page shows 100 m reels only), DIN fuse terminals and 2 A fuses, the Z motor cable set, the colour of `E13`'s mains wire. Runs C11 (48 V) and C54 (step/dir twisted pairs) are in no BOM line either.
- **Blocked to curl:** StepperOnline, Toolstation, CPC, Amazon search. Sent to Antigravity as task `20261225094416-27f63a` (motor cables, fuse terminals, plug and flex); it was queued behind another session's task. Answer: `C:/Users/FQN/claude-antigravity/outbox/20261225094416-27f63a.json`.
- **Exact next step:** `.claude/NEXT_PROMPT.md`, job 1.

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
