# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 10 Dec 2026 (70th session): `Type_0_v6` Mod Y-Roller mating, P1 CAD fixes, 2-part press-fit belt covers & 3-axis kinematics
- **Done (Fusion, NOT saved — owner saves `Type_0_v6`):**
  - **Mod Y-Roller ballnut & mount integration:** Suppressed legacy PrintNC constraints (`Rigid 38`, `Rigid Group 198`, `Rigid Group 49`) and shifted Y1 & Y2 `SFU1610` ballnuts `+37.50 mm` in `+Y` so flanges mate flush against `Front_Plate`; hid both Y ballnut 90° oilers (`M6-1.0 90 Grease Fitting:1` & `(Mirror):1`) cleanly with zero slots on `Sideplate_Inner`; cut `Ø5.00 mm` M6 tap through-holes on `Y2_Sideplate_Outer` (`4×`: `YAxis Cable Chain Travel End Support` + `Y2Roller Sensor Mount`) and `Y1_Sideplate_Outer` (`2×`: `YRoller Sensor Mount`); corrected `0.50 mm` sensor-mount penetration so both sit flush at `X = ±405.00`; added `Y2 4x M6x12 SHCS (CableChain+Sensor->Sideplate)` inside `Mod Y-Roller Fasteners`.
  - **P1 CAD cleanup (`0` new clashes, `0` new timeline warnings):** Hid `12` clashing inherited PrintNC `+X` `XGantryFasteners` screws; hid stray floating `M6x12 (3)` in `2Z Fasteners/M6x12 Bottom Roller (1)`; hid asymmetric `Kit M5x20 (2)(Mirror)`; cut `8× Ø2.50 mm` top M3 tap holes + `8× Ø5.50 mm` M5 base hold-down holes in `ATC CY3B10 Stepped Mounts`; rounded `calcYFrameLength` from `708.75 mm` → **`710.00 mm`** (`calcYRailLength + 85 mm`), extended `Steel Bottom Plate (810×710×6)`, `EG Base Casting`, and `Y Splash Shields` (all 4 bodies preserved) to exact `Y = 710.00 mm`, and cut `20× Ø6.60 mm` `YFrame` bolt holes in `Steel Bottom Plate` (`Y = 19, 60, 101, 609, 650, 691`).
  - **2-part press-fit Y belt covers & Y motor cable cleanup:** Replaced the old belt covers (and eliminated the `4× M6×20` `YFrame` cover bolts) with simple, support-free 2-part press-fit PETG covers (`Y1/Y2 Belt Cover Base`: `74 × 160 × 10 mm`, `2.0 mm` flat backplate mounting on existing `4× M5` motor bolts + `2× DIN 7984 M6×20` low-head BK12 riser bolts; `Y1/Y2 Belt Cover Lid`: `80.4 × 166.4 × 34 mm`, `0.20 mm`/side press-fit, `0` clashes). Split & hid the non-linear curved cables + GX16/DB9 connectors on `Y1`/`Y2` `24HS40` motors under `Y1-Y2 NEMA24 Motors (Cables Hidden)` (`Z = 113.38 mm`, `Y = 62.45 mm` — matching X motor `Body35` to `0.00 mm`).
  - **Full 3-axis alignment, attachments & live slide verification:** Shifted unattached V6 gantry/Z components (`V6 Mod Y-Rollers`, sensor mounts, `V6 X Motor & HM12-60` + 3 X-axis fastener groups, `2Z HGR15`, `2Z HGH15CA` + spindle, `V6 KSS 80mm Coolant Ring` + clamp) flush to the `710.00 mm` gantry/Z-plate; created healthy `V6_Gantry_Attached_Parts`, `V6_XCarriage_And_ZPlate`, `V6_Spindle_KSS_Ring`, and `V6_Z_Axis_Slider` (`-220..0 mm`, replacing suppressed broken `Slider 2`), grounded fixed V6 base assemblies + `13` fixed fastener sub-groups, and verified live `-100.00 mm` slides on **Y (`Slider 273`)**, **X (`Slider 275`)**, and **Z (`V6_Z_Axis_Slider`)** with `0.00 mm` drift and `0` clashes.
  - **Owner note:** `V6 KSS 80mm Coolant Ring (D-400)` will be **resin printed**.
- **Left:** Owner saves `Type_0_v6`; then P2 (`V6 Mod Y-Roller` STEP exports & D-425 BOM adoption), P3 (Wave 1 pricing/quotes lock-in ahead of 4 Jan 2027), and P4 (resin/P1S print exports + EG base mould drawing pack).
- **Next step:** Owner saves `Type_0_v6`; then `.claude/NEXT_PROMPT.md`.

## 10 Dec 2026 (69th session): BOM audit/cleanup, overlaps resolved & `Type_0_v6` fasteners modelled
- **Done (BOM cleanup & overlaps):** Audited `docs/bom.csv` (110 rows) and all 4 order waves; updated owner's eBay policy to **new items allowed, no second-hand** (`docs/HANDOVER.md`, `tools/gen_phase1_cost.py`). Resolved both BOM overlaps: dropped redundant 40 A DIN isolator (`-£4.83`) from `E17` (keeping external 63 A rotary isolator in `E34`), and deduplicated the 5/2 ATC valve (`P02` now `4×` 3/2 NC valves; sole 5/2 ATC valve in `A12`). Fixed `S04` qty/unit formatting (`1 × 5 m`), `E09`/`M06`/`M07`/`A12`/`X20` stale notes, removed deleted IDs (`F11`, `F09`, `X11`) from Wave 2, assigned all 9 previously unassigned Phase 1 lines (`E31–E34` → Wave 1; `G16`, `T18`, `X18`, `X20`, `X21` → Wave 2), synced `docs/phase1-schedule.md` + `tools/gen_wave1_sheet.py`, and regenerated all 5 BOM outputs (**Phase 1 `£5,041.35`**, **Wave 1 `£3,159.41`**, **Phase 1+2 `£5,802.68`**).
- **Done (Fusion, NOT saved — owner saves `Type_0_v6`):** Applied standardized fastener rules (ISO 4762 SHCS, Class 12.9 structural vs A2-70 wet-zone, `≥1.0×d` steel / `≥1.5×d` Alu engagement, washers on PC/slotted steel/PETG, DIN 985 nyloc on through-bolts) and created **`V6 Fasteners (Modeled):1`** (17 sub-groups, **186 parts** = 127 screws + 34 washers + 25 nuts) via `tools/fusion/v6_fasteners.py` with **0 clashes** against belts, pulleys, ISO20 holders, and ATC way covers. Updated `X18`, `X20`, `X21` specs in `docs/bom.csv` to V6 counts (holding existing Westfield prices until re-quoted).
- **Issues found & logged for follow-up:** (1) `Y Motor Belt Plate` standard M6 SHCS + washer clashed `1.0 mm` into `HTD 5M-300` belts — fixed in model with **DIN 7984 M6×20 low-head SHCS** (`1.0 mm` clear); (2) `ATC CY3B10` front M3 slider holes (`Y=537.5`) sit directly over `HGH15CA` carriages (`Z=164.0`) — modelled as flush **ISO 10642 M3×12 CSK** assembled before mounting rack to carriages; (3) `Y PETG Belt Covers` holes (`Z=95, Y=-12..-6`) have a `6 mm` air gap to `YFrame` (`Y=0`) and `Y1` cover is hidden; (4) 10 inherited PrintNC `+X` HM12-57/riser screws in `Fasteners:1/XGantryFasteners:1` clash with new `X HM12-60 Riser` (hide them); (5) stray floating screw `M6x12 (3)` in `2Z Fasteners/M6x12 Bottom Roller (1)` at `(440, 709, -425.3)`; (6) `YRollerFasteners` `Kit M5x20 (2)` asymmetric (hidden on Y1, visible on Y2); (7) missing mating holes in `ATC CY3B10 Stepped Mounts` (top M3 + base hold-downs) and `Steel Bottom Plate` (`YFrame` bolts); (8) shipping/VAT flags: RS Wave 1 (`£46.87`) is now under £60 free delivery after `E04` moved to StepperOnline, `E12` free metals4U delivery requires bundling with `G16`, StepperOnline DE (`M09`/`M14`/`E04`) is ex UK import VAT, and `E32`/`E33`/`E34`/`T18` (£117.99) still need live prices/links.
- **Left:** Owner saves `Type_0_v6`; hide the 10 clashing PrintNC X-axis screws & fix stray `2Z` screw; resolve `Y PETG Belt Cover` 6 mm gap & missing `CY3B10` mount / `Steel Bottom Plate` holes; confirm live prices for `E32–E34`/`T18`, `G16`/`E33` local steel quote, and Westfield V6 fastener cart (`X18`/`X20`/`X21` + D-425 `92` SHCS if adopted).
- **Next step:** Owner saves `Type_0_v6`; then `.claude/NEXT_PROMPT.md`.

## 5. Owner's rules
- **Use the Q&A tool heavily** before decisions. Ask, don't assume. The owner pushes back on design details: take it seriously and check mouldability and casting orientation (e.g. D-113).
- **Only prices confirmed from a live page** (or given by the owner), with the date. Never estimate prices.
- **eBay allowed for new items only (no second-hand).** Few vendors; prefer B&Q / Screwfix (local), then RS. Flag swaps costing > 10% or £5 more.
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
