# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 10 Dec 2026 (71st session): repo cleanup
- **Done:** Moved the 10 old, unreferenced price-check files (`price-check-task.md`, `-2` … `-10`) to `docs/archive/price-checks/` (tasks 11–19 stay in `docs/`, still referenced). Added the owner's two reference STEP files (`PrintNC V4 Metalcutter V4.0.33 Elements to take.step`, `cad/v2/Facebutton v2 frame.step`) to `.gitignore` so they cannot be committed by mistake. Fixed stale facts: last D-number `D-373` → `D-425` and live CAD `Type_0_v5` → `Type_0_v6` (this file, sections 5 and 8); the tasks README eBay rule now matches the 69th-session policy (new items only) and its price line shows **Phase 1 £5,041.35 / Wave 1 £3,159.41**. Refreshed `.claude/CODEMAP.md` (`--check` passes). No CAD or BOM changes. **Owner answers (same day):** X/Y lead `1605` and `HGW20CC` blocks stand (D-414; BOM `M01`/`M02`/`M04`/`M05` already match); `Mod Y-Roller` edge holes by a printed jig, plates ordered face-only (**D-426**, added to `docs/printed-parts.md`). The Y1/Y2 ballnuts in `Type_0_v6` are still `SFU1610` and must be swapped for `cad/vendor/dfu1605_nut.step` (added to P2 in `.claude/NEXT_PROMPT.md`).
- **Left:** Unchanged from the 70th session: owner saves `Type_0_v6`; then P2, P3, P4 in `.claude/NEXT_PROMPT.md`.
- **Next step:** Owner saves `Type_0_v6`; then `.claude/NEXT_PROMPT.md` (still current).

## 10 Dec 2026 (70th session): `Type_0_v6` Mod Y-Roller mating, P1 CAD fixes, 2-part press-fit belt covers & 3-axis kinematics
- **Done (Fusion, NOT saved — owner saves `Type_0_v6`):**
  - **Mod Y-Roller ballnut & mount integration:** Suppressed legacy PrintNC constraints (`Rigid 38`, `Rigid Group 198`, `Rigid Group 49`) and shifted Y1 & Y2 `SFU1610` ballnuts `+37.50 mm` in `+Y` so flanges mate flush against `Front_Plate`; hid both Y ballnut 90° oilers (`M6-1.0 90 Grease Fitting:1` & `(Mirror):1`) cleanly with zero slots on `Sideplate_Inner`; cut `Ø5.00 mm` M6 tap through-holes on `Y2_Sideplate_Outer` (`4×`: `YAxis Cable Chain Travel End Support` + `Y2Roller Sensor Mount`) and `Y1_Sideplate_Outer` (`2×`: `YRoller Sensor Mount`); corrected `0.50 mm` sensor-mount penetration so both sit flush at `X = ±405.00`; added `Y2 4x M6x12 SHCS (CableChain+Sensor->Sideplate)` inside `Mod Y-Roller Fasteners`.
  - **P1 CAD cleanup (`0` new clashes, `0` new timeline warnings):** Hid `12` clashing inherited PrintNC `+X` `XGantryFasteners` screws; hid stray floating `M6x12 (3)` in `2Z Fasteners/M6x12 Bottom Roller (1)`; hid asymmetric `Kit M5x20 (2)(Mirror)`; cut `8× Ø2.50 mm` top M3 tap holes + `8× Ø5.50 mm` M5 base hold-down holes in `ATC CY3B10 Stepped Mounts`; rounded `calcYFrameLength` from `708.75 mm` → **`710.00 mm`** (`calcYRailLength + 85 mm`), extended `Steel Bottom Plate (810×710×6)`, `EG Base Casting`, and `Y Splash Shields` (all 4 bodies preserved) to exact `Y = 710.00 mm`, and cut `20× Ø6.60 mm` `YFrame` bolt holes in `Steel Bottom Plate` (`Y = 19, 60, 101, 609, 650, 691`).
  - **2-part press-fit Y belt covers & Y motor cable cleanup:** Replaced the old belt covers (and eliminated the `4× M6×20` `YFrame` cover bolts) with simple, support-free 2-part press-fit PETG covers (`Y1/Y2 Belt Cover Base`: `74 × 160 × 10 mm`, `2.0 mm` flat backplate mounting on existing `4× M5` motor bolts + `2× DIN 7984 M6×20` low-head BK12 riser bolts; `Y1/Y2 Belt Cover Lid`: `80.4 × 166.4 × 34 mm`, `0.20 mm`/side press-fit, `0` clashes). Split & hid the non-linear curved cables + GX16/DB9 connectors on `Y1`/`Y2` `24HS40` motors under `Y1-Y2 NEMA24 Motors (Cables Hidden)` (`Z = 113.38 mm`, `Y = 62.45 mm` — matching X motor `Body35` to `0.00 mm`).
  - **Full 3-axis alignment, attachments & live slide verification:** Shifted unattached V6 gantry/Z components (`V6 Mod Y-Rollers`, sensor mounts, `V6 X Motor & HM12-60` + 3 X-axis fastener groups, `2Z HGR15`, `2Z HGH15CA` + spindle, `V6 KSS 80mm Coolant Ring` + clamp) flush to the `710.00 mm` gantry/Z-plate; created healthy `V6_Gantry_Attached_Parts`, `V6_XCarriage_And_ZPlate`, `V6_Spindle_KSS_Ring`, and `V6_Z_Axis_Slider` (`-220..0 mm`, replacing suppressed broken `Slider 2`), grounded fixed V6 base assemblies + `13` fixed fastener sub-groups, and verified live `-100.00 mm` slides on **Y (`Slider 273`)**, **X (`Slider 275`)**, and **Z (`V6_Z_Axis_Slider`)** with `0.00 mm` drift and `0` clashes.
  - **Owner note:** `V6 KSS 80mm Coolant Ring (D-400)` will be **resin printed**.
- **Left:** Owner saves `Type_0_v6`; then P2 (`V6 Mod Y-Roller` STEP exports & D-425 BOM adoption), P3 (Wave 1 pricing/quotes lock-in ahead of 4 Jan 2027), and P4 (resin/P1S print exports + EG base mould drawing pack).
- **Next step:** Owner saves `Type_0_v6`; then `.claude/NEXT_PROMPT.md`.

## 5. Owner's rules
- **Use the Q&A tool heavily** before decisions. Ask, don't assume. The owner pushes back on design details: take it seriously and check mouldability and casting orientation (e.g. D-113).
- **Only prices confirmed from a live page** (or given by the owner), with the date. Never estimate prices.
- **eBay allowed for new items only (no second-hand).** Few vendors; prefer B&Q / Screwfix (local), then RS. Flag swaps costing > 10% or £5 more.
- Supplier sites block this cloud session. Prices and vendor CAD come from the owner's **local browser session** via task files (`docs/price-check-task-N.md`, `docs/cad-download-task.md`). The owner logs in themselves; the session never handles credentials.
- **Cast, not welded.** Keep the frame in carriable pieces.
- Write plainly; record every decision in `docs/decisions.md` with a D-number (last: **D-426**).
- Design small low-load parts for printing (PETG) rather than buying (D-100, D-101).
- The owner uses **Fusion 360**; deliver CAD as STEP with named components.

## 8. Key files
| File | What |
|---|---|
| `docs/assembly.md`, `cad/v2/assembly.py`, `cad/v2/out/assembly/` | **Old** CadQuery assembly of the fixed-gantry design: superseded by the Fusion 360 models (D-137, D-183); **the live CAD is `Type_0_v6`** (V6, D-383 on; `Type_0_v5` and `Type_0_v4` are prior versions). `cad/v2/out/assembly/cast_in_features.md` has a section for the old EG tub |
| `cad/vendor/` | Manufacturer STEP files (and the Z motor PDF) used by the assembly |
| `docs/decisions.md` | Decision log D-01 … D-426 |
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
