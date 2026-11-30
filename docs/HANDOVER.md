# Type 0 CNC: handover (2026-11-30)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 30 Nov 2026 (63rd session): LinkedIn post and screenshots
- **Done:** 6 screenshots of live `Type_0_v6` in `docs/img/linkedin/` (2400 × 1800) and a draft post in `docs/linkedin-post.md`. Component visibility was switched for the shots and restored (checked: all light bulbs as before, timeline 2084); camera restored. Not saved. No design change, no new D-number.
- **Then (owner asked):** `README.md` and `docs/requirements.md` rewritten for V6 (read-only model check of rails, blocks, screws, beam). No decision made; 7 conflicts are listed under "Not settled for V6" in `docs/requirements.md`.
- **LinkedIn draft:** owner edited it, polished and saved in `docs/linkedin-post.md`.
- **Left:** owner posts it, and settles items 1 (screw lead) and 2 (HGW20CC or HGH20CA) before the wave 1 LiMo order on 4 Jan 2027.
- **Next step:** unchanged, `.claude/NEXT_PROMPT.md`.

## 30 Nov 2026 (62nd session): `Type_0_v6` D-412 open-backplate adoption, `E02` on `2020 L604`, rear louvre, V6 BOM consolidation & bench cut-list
- **State at start:** `Type_0_v6` & `Untitled` open in Fusion (unsaved); D-411 open-backplate concept ready for decision; `docs/bom.csv` still carrying 23 V4 fixed-gantry lines (`Phase 1 £4,401.21`).
- **Decided (owner, live Fusion):** **D-412** adopts the `820 × 310 × 2 mm` open backplate in `Type_0_v6` (retiring `E12` `£109.04` RS PRO box), upgrades `Top Rail Right` to vertical **`2040 Vendor L870`** (`Z = 854..894`), shortens `ACP Upper Side Right (4mm)` to `Z = 540..854`, mounts `E02 Mini-PC` vertically on `+Y` of `2020 Vendor L604:2` (`Z = 320..520`), raises `120mm Rear Exhaust Fan` `+50 mm` (`Z = 742..862`), cuts `Ø116 mm` bore + `4 × Ø4.5 mm` M4 holes in `ACP HMI Bay Rear Panel (4mm)`, and adds a P1S-printable **`3D Printed 120mm Exhaust Louvre (PETG)`** (`128 × 128 × 18 mm`, `6 × 45°` slats).
- **Done (Fusion, NOT saved — owner saves):** Hid `V6 Electronics Assembly:1`; replaced `2020 Vendor L870:3` with real-profile `2040 Vendor L870:1`; shortened `ACP Upper Side Right (4mm)`; inserted unlinked (`0` linked components) `V6 Open Backplate Electronics (820x310, D-411):1`; moved `E02 Mini-PC (On 2020 L604)`; raised rear fan, cut rear ACP bore, and built `3D Printed 120mm Exhaust Louvre (PETG):1`; reparented all 17 drawer/keyboard-tray bodies (with `Pine` / matte black / satin steel appearances) into `V6 Bench & Under-Bench Sump → V6 Bench Drawers & Keyboard Tray (D-408)`; added hinged `Door - Bench Wet Bay (Right Side):1` (`658 × 719 × 12 mm` ply + handle + 2 hinges + working As-Built Revolute Joint `0..115°`, `health=0`) closing the `+X` wet-bay opening.
- **Done (BOM, schedule & cut-list):** Retired 23 V4-only lines (`F25..F33`, `G01`, `G07..G15`, `M17`, `X23..X25`) + retired `E12` box (`£109.04 → PRICE PENDING` steel sheet), aligned `M01..M09` to live `Type_0_v6` lengths (`Y/X 625→650 mm HGR20`, `Z 350 mm HGR15`, 4× ballscrews `725/725/725/300`, 3× `M09` NEMA 24 kits), updated `P01..P03` for D-410 SMC panel, synced `docs/phase1-schedule.md` (`Wave 1 £1,887.61`, `Phase 1 £3,466.57`), wrote `docs/v6-bench-cutlist.md`, refreshed `docs/owner-todo.txt`, and ran all 5 BOM generators (`wave1-order-sheet.md £1,887.61 == schedule`).
- **Left:** Owner saves `Type_0_v6`; Dyfed Steels quote (`G16` + `E12` steel sheet), `docs/price-check-task-19.md` browser prices, and Wave 1 LiMo/StepperOnline basket refresh before 4 Jan 2027.

## 5. Owner's rules
- **Use the Q&A tool heavily** before decisions. Ask, don't assume. The owner pushes back on design details: take it seriously and check mouldability and casting orientation (e.g. D-113).
- **Only prices confirmed from a live page** (or given by the owner), with the date. Never estimate prices.
- **No eBay.** Few vendors; prefer B&Q / Screwfix (local), then RS. Flag swaps costing > 10% or £5 more.
- Supplier sites block this cloud session. Prices and vendor CAD come from the owner's **local browser session** via task files (`docs/price-check-task-N.md`, `docs/cad-download-task.md`). The owner logs in themselves; the session never handles credentials.
- **Cast, not welded.** Keep the frame in carriable pieces.
- Write plainly; record every decision in `docs/decisions.md` with a D-number (last: **D-373**).
- Design small low-load parts for printing (PETG) rather than buying (D-100, D-101).
- The owner uses **Fusion 360**; deliver CAD as STEP with named components.

## 8. Key files
| File | What |
|---|---|
| `docs/assembly.md`, `cad/v2/assembly.py`, `cad/v2/out/assembly/` | **Old** CadQuery assembly of the fixed-gantry design: superseded by the Fusion 360 models (D-137, D-183); **the live CAD is `Type_0_v5`** (V5, D-338 on; `docs/v5-model.md`). `cad/v2/out/assembly/cast_in_features.md` has a section for the old EG tub |
| `cad/vendor/` | Manufacturer STEP files (and the Z motor PDF) used by the assembly |
| `docs/decisions.md` | Decision log D-01 … D-373 |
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
- **Fusion 360 MCP:** configured in Antigravity via plugin `fusion-mcp` (`http://127.0.0.1:27182/mcp`). `Type_0_v5` is the live V5 design (`Type_0_v4` is frozen); do not save Fusion documents unless asked by the owner.
- **CadQuery** isn't preinstalled in the cloud container: `pip install cadquery` (about 1 minute). `python cad/v2/assembly.py` takes about 2–3 minutes (vendor STEP import + clash check at 3 positions); `--envelopes` skips the vendor models.
- After changing the assembly, also run `cad/v2/enclosure.py`, `cad/v2/bench.py` and `cad/v2/base_cores_sketch.py` (they read `cad/v2/out/assembly/assembly_data.json` or the assembly numbers), and regenerate `cast_in_features.md` from the `features` list in `assembly_data.json` (one table per casting; no script in the repo).
- **Views:** `python cad/v2/render_views.py` re-renders the PNG views in `cad/v2/out/assembly/` (about 3 minutes; run it after `assembly.py`).
- **Rendering:** the CadQuery SVG exporter gives rotated views; use the matplotlib tessellation render instead. To view SVG drawings, screenshot them with Playwright (preinstalled).
- `docs/bom.csv` uses **CRLF** line endings and CSV-escaped quotes (`""`): keep both when editing.
- LinuxCNC can be tested in a Debian 12 Docker container (2.9.10 from linuxcnc.org); see `docs/linuxcnc.md` section 4.
