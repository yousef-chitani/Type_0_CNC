# Type 0 CNC: handover (2026-11-28)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 28 Nov 2026 (60th session): `Type_0_v6` 2020 + PC French-door enclosure, `1220 × 1220` bench & pull-out sump zoning, park-Y check & BOM refresh
- **State at start:** `Type_0_v6` open (`1487` timeline items, unsaved); D-396..D-400 settled; enclosure, bench/sump layout, park-Y check & BOM refresh next.
- **Park-Y verified (live Fusion `Type_0_v6`):** front row ISO20 holders `Y = 496.5..529.5` (centre **`513.0 mm`**), rear row `Y = 561.5..594.5` (centre **`578.0 mm`**, `65 mm` row pitch) — confirms **D-392 (`513 / 578 mm`)** is the live geometry, superseding D-386 (`525 / 605 mm`).
- **Decided (owner, Q&A):** **D-401** `2020` aluminium extrusion + clear PC enclosure (`1080 W × 950 D × 820 H` outside, `X = -470..+610`, `Y = -120..+830`, `Z = 74..894`, internal `1040 × 910 × 800`, `≥30.5 mm` side/front/rear clearances, `49 mm` headroom above `Z_top ≈ 825`) with `4 mm` clear PC side/rear panels + opaque `4 mm` ACP/ply roof (not PC), **`6 mm` clear PC double French swing doors** (`2 × 518 × 776`, 3 hinges/side, centre overlap seal, `E15` top interlock, internal bottom drip lip), lower rear-right cable/pneumatic/coolant bulkhead, and roof cross-brace + `N03` LED bar; **D-402** **`1220 × 1220 mm` bench top** (`2 × 18 mm` ply from 1 full `2440 × 1220` sheet cut in half, `X = -470..+750`, `Y = -390..+830`, top `Z = 74`, floor `Z = -711`) with CNC & enclosure aligned **flush back (`Y = +830`) and flush left (`X = -470`)** (`270 mm` front workbench ledge + `140 mm` right side ledge), `Ø65 mm` drain cutout at `(0, 660)` (`89.5 mm` clear of rear CLS apron), sealed `12 mm` plywood **straight full-width watertight cross-partition** (`Y = -100..-88`, zero pipe penetrations) separating the **front dry bay** (`E12` D-37 `600 × 200 × 400` cabinet + `E02` Mini-PC) from the **rear unified wet section** (open on the `+X` right side for direct access, no slides needed: stationary `600 W × 400 D × 250 H` 3-stage Euro-box sump directly under a 100% straight vertical `Ø50 mm` drain drop + `S05` 20 L spindle-cooling bucket in the same wet section).
- **Done (Fusion, NOT saved — owner saves):** Built `V6 Bench & Under-Bench Sump (1220x1220, D-402):1` (flush back-left alignment, stationary side-accessed sump, straight vertical `Ø50` drain, single straight cross-partition), `V6 Enclosure (690x910 Inboard Bellows, D-404):1` (41 bodies via `tools/fusion/v6_inboard_enclosure.py`: compact `690 × 910 × 820` `2020` + white `4 mm` ACP + `6 mm` PC French doors + 4× pleated black accordion bellows at `Z = 305..520` keeping Y rails/screws/motors & X motor 100% outside in the dry), imported owner's `Electronics Stack v3` unlinked (`V6 Electronics Enclosure (500x500x200, D-403):1`), replaced the `4 × CL86Y` with `4 ×` real `CL57T-V41` (`cad/vendor/cl57t_v41.step`, `48 mm` pitch), built `V6 Mesa 7I76EU & DIN Plate (D-403):1` (`165.1 × 101.6 mm` from owner drawing), and relocated the entire electronics cabinet up onto the right bench top (`X = +585..+785`, `Y = +180..+680`, `Z = +104..+604`, door facing `+X`, `28.8 mm` clear of X motor, bench shifted `+45 mm` right to `X = -425..+795`, **D-405**), plus added `V6 HMI Console (27in Portrait + Controls, D-406):1` (`+450 mm` `2020` bay carrying a 27" portrait monitor `366×628` with `15 mm` bezel + lower `63 A` isolator, E-stop, Reset/Stop & HY VFD remote panel). **`Type_0_v6`: `1753` timeline items** (verified visually via iso, front & right screenshots).
- **Done (docs & BOM):** Refreshed `docs/bom.csv` (`F01`/`F02` `19.66 L` / `5.4 kg` epoxy, `F10` melamine+MDF mould stock, `N01`/`N02` 2020 extrusion + 4/6 mm PC panels/doors/splash tub, `T05`/`T06` `1220 × 1220` bench + partition, `A12` D-392 spec, `S10` single `Ø50` strainer + Euro-box sump + KSS ring nozzles, added `S11` P1S-printed `KSS 80mm Coolant Ring` £0.00) and ran all 5 BOM generators (`Phase 1 £4,386.61`, `147/162` priced); refreshed `docs/price-check-task-19.md` for D-391..D-402; logged D-401..D-402 in `docs/decisions.md`; updated `docs/tasks/README.md` & `.claude/CODEMAP.md` (`codemap.py --check` passed).
- **Left:** Owner saves `Type_0_v6`; owner runs browser price checks (`docs/price-check-task-19.md` + Dyfed Steels quote `docs/supplier-messages.md §8`); then V6 BOM consolidation (replace V4 steel/plate/rail lines with V6 Dyfed Steels & LiMo V6 lengths, update `wave1-order-sheet.md` before 4 Jan 2027) and V6 mould/bench cut-list drawings.
- **Exact next step:** Owner saves `Type_0_v6`; then `.claude/NEXT_PROMPT.md` (V6 BOM consolidation, V6 rail/screw lengths & Wave 1 order sheet refresh).

## 28 Nov 2026 (59th session): `Type_0_v6` X/Z motor fold verdict, sloped single-drain EG cast base + table-saw mould, 4-sided PC splash tub, bottom plate fix & KSS 80mm coolant ring
- **State at start:** `Type_0_v6` open (`1346` timeline items); D-394 (sump redo) and D-395 (splash shields redo) open; X/Z motor fold assessment, spindle shroud, drainage & enclosure bundle next.
- **Decided (owner, Q&A / live Fusion):** **D-396** X and Z motors stay inline (`X_max = +556.2`, `Z ≈ 810–825`; Z fold saved only 0–25 mm against JGL-80 hoses and risked belt failure below the brake; X fold saved only 51 mm unless the `+X` Y cable chain at `X = 505` moved); **D-397** single rear-centre `Ø50 mm` vertical drain (`X = 0, Y = 660`) + sloped EG floor feeding a pull-out under-bench 3-stage sump (`600 × 400 × 250 mm` Euro box, `~30 L` working, basket strainer → `100–200 µm` sock + magnet → under-over weir → M8/M9 pump + bypass); **D-398** glued 4-sided `6 mm` PC splash tub seated flush on the sloped EG floor (`Z = 122 → 110` sides `X = ±319..±325`, `Z = 110..270` rear, `Z = 122..190` front clearing `Z_min = 194.1` spindle nose), bolted directly into `YFrame` (`4 × M6` per side at `Y = 160, 330, 500, 670`, `Z = 160`); **D-399** separate under-machine drip pan & `12 mm` spacer pads dropped (glued PC tub serves as watertight catchment); **D-400** P1S-printed PETG `KSS 80mm Coolant Ring` (native B-Rep recreation of `KSS_Ring_klemmbar_fuer_Pinole_80mm.STL`) mounted under the JGL-80 clamp (`Z = 462.8..487.8`, `+2.9 mm` above all 14 ISO20 pull studs at `Z_engage`); no separate Z-axis guard or lower skirt.
- **Done (Fusion, NOT saved — owner saves):**
  - **`Type_0_v6` (`1487` timeline items, `0` new errors/warnings):** swapped in `EG Base Casting (D-397 Sloped, Single Drain)` (`19.66 L` / ~`44.2 kg`, `1.8%` sloped side troughs `Z = 122 → 110`, flat `Z = 110` ATC well for `CY3B10-200`, `Ø50` drain + `Ø72 × 3` strainer recess at `(0, 660)`), replaced `Steel Bottom Plate` with `Steel Bottom Plate (6mm, D-397 Single Drain)` (`~26.9 kg`, single aligned `Ø50` drain, `12 × M8` valid shear studs inside plinths — removed 8 clashing `X = ±365` studs), added `Y Splash Shields (4-sided, 6mm PC, Glued & Bolted to YFrame)`, and mounted `V6 KSS 80mm Coolant Ring (D-400)` on the JGL-80 spindle (`Ø80.5` bore, `Ø122` OD, front M5 split clamp with captive hex nut at `Y = -60`, `240°` C-gallery, tangential `G1/8"` inlet, `3 × 1/4"` tapered nozzle bosses).
  - **`Untitled` (unsaved standalone CAD):** refined `KSS 80mm Coolant Ring (Refined B-Rep)` (`87.1 cm³` / ~`111 g` PETG, `39` items, `0` errors) with live `Gallery Midplane (Z=17.5mm)` & `Vertical Centerline (X=0)` section analyses; also built the matching `18 mm` melamine + `12 mm` MDF table-saw pouring mould (`22` named boards, `100%` straight cuts/tilted ramps, zero resawing or inside notches) earlier in the session.
- **Done (docs & sketches):** `tools/v6_sump_sketch.py` → `docs/sketches/v6_drip_pan_sump.svg` / `.png`; logged D-396..D-400 in `docs/decisions.md` and updated `docs/tasks/README.md` + `.claude/CODEMAP.md`.
- **Left:** (1) Enclosure sizing & layout around `Type_0_v6` (`X = -419.5..+556.2`, `Y = -66..+775.3`, `Z_top ≈ 825`), bench & under-bench pull-out sump + D-37 cabinet partitioning; (2) park-Y check (D-386 vs D-392); (3) update `docs/bom.csv` for D-397/D-398/D-400 (single Ø50 strainer, 6 mm PC sheets, G1/8" + 3× 1/4" nozzles for KSS ring) and owner saves `Type_0_v6` & `Untitled`.
- **Exact next step:** Owner saves `Type_0_v6` (and `Untitled` if keeping the standalone KSS ring); then `.claude/NEXT_PROMPT.md` (enclosure layout & bench/sump integration).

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
