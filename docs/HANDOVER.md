# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 10 Dec 2026 (74th session): P2 steps 1d and 1f done
- **Done:** the owner had saved `Type_0_v6` (checked: DFU1605 nuts, `Mod Y-Roller Fasteners (98 SHCS)` present, document unmodified at the end).
  - **1d. 7 STEPs for 10 plates** in `cad/v6/jlc-step/special-deal/` (`ModYRoller_*.step`, table in its `README.md`): Bottom, Front and Back ×2 each (Y1 = Y2, checked by volume, area and centre of mass), **face-only** (edge holes healed with Delete Face in the export copy only: volume up by exactly the holes); 4 different sideplates ×1 (inner pair are mirrors; outer Y1 has 2, Y2 4 M6 sensor holes). One solid each, mm, min corner at origin. Script: `tools/fusion/v6_mod_y_roller_export.py` (scratch document per part, closed unsaved).
  - **Gotcha:** Fusion writes STEP from an unsaved scratch document in **cm** whatever the units; `tools/step_to_mm.py` rewrites the files in mm and checks bbox and volume. Noted in `.claude/CODEMAP.md`.
  - **1f. BOM:** new `M17` Mod Y-Roller plates (10 pcs, JLCCNC, **not priced**: owner quotes; in Wave 4 beside `M12`). `G16`: dropped `YRollerBrace` (−£8.34) and the `80×80×3` SHS from the spec; the SHS's share of the K I Metals £192.41 is not recorded, so it falls out at the P3 re-quote. `X21`: +98 Mod Y-Roller SHCS (not in the held £18.75: re-price in P3). `X18`: −4× M6×20 + washers (old belt covers). `M05` names DFU1605. Outputs regenerated: Phase 1 **£5,033.01** (94/95 priced), Wave 1 unchanged £3,159.41 (0 unpriced). Schedule synced.
  - Removed `M12_YRoller_Brace` STEP (file + README rows) and the `Y_1610_Nut/Fill_Plate` Tier 2 rows (D-425); their files stay in `special-deal/not-quoted/high-priority/`.
- **Left:** 1e (PETG edge drill/tap jig: questions below), then P3, P4. The owner's unsaved `Type_0_v6_Mod_Y_Roller` was left untouched.
- **Questions for the owner (1e):** one jig per plate type (3: Bottom M5, Front M4, Back M4) or one adjustable jig; plain printed guide holes or pressed steel drill bushes; hand drill or pillar drill; a tap guide too?
- **Next step:** owner answers the jig questions; then `.claude/NEXT_PROMPT.md` step 1e.

## 10 Dec 2026 (73rd session): P2 steps 1a–1c done
- **Done (Fusion, NOT saved: owner saves `Type_0_v6`):**
  - **1a. All 3 ballnuts are now the real DFU1605** (`cad/vendor/dfu1605_nut.step`, D-427): `Y1 DFU1605 Nut`, `Y2 DFU1605 Nut` and `X DFU1605 Nut` are child occurrences *inside* the old `Y SFU1610 Nut`, `Y2 SFU1610 Nut` and `X SFU1610 Nut` components, so they ride the same joints and rigid groups. The SFU1610 bodies are hidden, not deleted, and the vendor 130 mm screw piece is hidden. The 40 mm flats are cut (`DFU flats 40`, as in V5). Script: `tools/fusion/v6_dfu1605_swap.py`; check: `tools/fusion/v6_dfu1605_check.py` (read-only).
  - **Fit, measured:** Y1/Y2 flanges sit flush on `Front_Plate` (Y 536.5..546.5); the 6 flange holes line up with the plate's `6× Ø4.2` on PCD 38 to 0.1 mm; nut Y 536.5..636.5. The flange flat seats on the `Bottom_Plate` channel at Z 235, a 0.00 mm contact, as designed. The Ø28 body is **1.00 mm** above the trough floor and 13.5 mm short of the trough end (Y 650); the `Back_Plate` is 40 mm clear. `M5×18`: the 10 mm flange is the same as SFU, and the plate holes are through, so there is no bottoming. X: flange face X -142.5 on `X 1610 Nut Plate`; the holes match its pattern; the body runs 100 mm to X -242.5 (56 mm longer than SFU). **0 clashes** for all 3 nuts at `Slider 273` = 0 / -460 and `Slider 275` = 0 / -455 (both ends), so no X travel is lost. The Y1 nut followed a -100 mm Y slide with 0 drift. No plate changes needed. Sliders are back at 0.
  - **1b.** Added `Y1 2x M6x12 SHCS (Sensor->Sideplate)` (copied from the Y2 pair). The group is renamed `Mod Y-Roller Fasteners (98 SHCS)`. PrintNC's duplicate `M6x12 (8)` in the same holes is hidden. The only overlap is thread in the tap-drill hole (69 mm³ each, the same as Y2). Script: `tools/fusion/v6_y1_sensor_screws.py`.
  - **1c.** Edge-hole coordinates (Y1 = Y2; each plate is symmetric across its 64 mm width) are in `cad/v6/jlc-step/README.md`, last section.
  - **Gotcha found:** a Move feature built from the root context applies its matrix in **world** space, even for bodies in a nested component. Use `M_world · W⁻¹`, not the parent-frame matrix. Noted in `.claude/CODEMAP.md`.
- **Left:** P2 1d (plate STEP exports, face-only `Bottom`/`Front`/`Back`), 1e (PETG edge jig), 1f (BOM); then P3, P4.
- **Next step:** Owner saves `Type_0_v6`; then `.claude/NEXT_PROMPT.md` step 1d.

## 5. Owner's rules
- **Use the Q&A tool heavily** before decisions. Ask, don't assume. The owner pushes back on design details: take it seriously and check mouldability and casting orientation (e.g. D-113).
- **Only prices confirmed from a live page** (or given by the owner), with the date. Never estimate prices.
- **eBay allowed for new items only (no second-hand).** Few vendors; prefer B&Q / Screwfix (local), then RS. Flag swaps costing > 10% or £5 more.
- Supplier sites block this cloud session. Prices and vendor CAD come from the owner's **local browser session** via task files (`docs/price-check-task-N.md`, `docs/cad-download-task.md`). The owner logs in themselves; the session never handles credentials.
- **Cast, not welded.** Keep the frame in carriable pieces.
- Write plainly; record every decision in `docs/decisions.md` with a D-number (last: **D-427**).
- Design small low-load parts for printing (PETG) rather than buying (D-100, D-101).
- The owner uses **Fusion 360**; deliver CAD as STEP with named components.

## 8. Key files
| File | What |
|---|---|
| `docs/assembly.md`, `cad/v2/assembly.py`, `cad/v2/out/assembly/` | **Old** CadQuery assembly of the fixed-gantry design: superseded by the Fusion 360 models (D-137, D-183); **the live CAD is `Type_0_v6`** (V6, D-383 on; `Type_0_v5` and `Type_0_v4` are prior versions). `cad/v2/out/assembly/cast_in_features.md` has a section for the old EG tub |
| `cad/vendor/` | Manufacturer STEP files (and the Z motor PDF) used by the assembly |
| `docs/decisions.md` | Decision log D-01 … D-427 |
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
