# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 10 Dec 2026 (77th session): task 35 Mod X-Roller designed and modelled
- **Done:** design doc approved (**D-429**). Owner answers (**D-430**): tram bar dropped (it sat inside the roller and clashed with the old shim and tube), stray `M6x12 (2)` removed, Z plate joint = **6× M6** (X −267/−203 × Z 477/501/525). Plan: `docs/superpowers/plans/2026-12-10-mod-x-roller.md`.
- **Built (Fusion `Type_0_v6_Mod_X_Roller`, NOT saved: the owner saves it):** `V6 Mod X-Roller (6061-T6)` (Floor 145×118×15 with front rebate, 8× Ø6.5 block holes and 32×5 R4 nut trough; Front_Wall 145×10×75 with 6× M6; Back_Wall 145×10×80 with 4× M6 for sensor/chain + 2 CB; End_Minus_X Ø24; End_Plus_X Ø29 + 6× M5 flange) and `Mod X-Roller Fasteners` (34 SHCS: 8 M6×25, 6 M6×16, 10 M5×18, 10 M4×16; plus 4 old M6×12 reused). All data in `cad/v6/mod_x_roller.py` (`--check` passes); build `tools/fusion/v6_mod_x_roller_build.py`; checks `tools/fusion/v6_mod_x_roller_check.py` (read-only): 0 disallowed overlaps, front wall bears on the floor (1450 + 1448 mm²), inside old envelope, X travel −4.1..+459.1 mm 0 clashes. All plates face-only for JLCCNC; 14 edge holes for the owner's jigs.
- **For the owner to review:** the model. Stiffness (section only): torsion GJ 2.3 % of the old RHS (open top), vertical bending 47 %, horizontal 103 %; a lid would close it (owner's call, D-429). Front wall pull-off (−Y) is held only by the 4× M4 into its ends. Z plate screws must go in before the spindle clamp / `2Z Tram Plate` / coolant ring (as PrintNC). If `M12_2Z_Tram_Plate` in the BOM is the dropped bar, it leaves `M12` (the `2Z Tram Plate` part is a different, kept part).
- **Left:** owner review of the model; then STEP exports (face-only), BOM (`M12` loses the shim; new line for the X plates; fasteners in `X21`), edge jigs, port into `Type_0_v6`. Then P3/P4.
- **Next step:** `.claude/NEXT_PROMPT.md`.

## 10 Dec 2026 (76th session): new design `Type_0_v6_Mod_X_Roller` with the X roller's surroundings
- **Done (Fusion, NOT saved: the owner saves it):** owner asked for a new design holding the geometry needed to design a plate-built X roller like the Mod Y-Rollers (D-425). New document **`Type_0_v6_Mod_X_Roller`**, made by `tools/fusion/v6_mod_x_roller_import.py` (run with `Type_0_v6` active; it only copies visible bodies, `Type_0_v6` stayed unmodified). World coordinates = `Type_0_v6`, units mm, 120 components / 453 bodies, timeline healthy, every copy's centre of mass within 0.003 mm of its source.
  - `Reference (Type_0_v6)` / **Gantry & X drive (fixed)**: `XGantry` tube (Y 556.5..676.5, Z 310..430), both `X HGR20` (top Z 430..448, bottom Z 292..310), X 1610 screw, BF12 + riser, coupler, X motor + HM12-60 + riser, endcaps, trigger mount, chain support, gantry fasteners.
  - **Travel limits (fixed)**: both Mod Y-Rollers (plates + 98 SHCS, up to Z 420 at X ±325), ATC covers (top cover Z 268 = the floor).
  - **Carried by X roller**: 4 `X HGW20CC` (+ grease fittings), `X DFU1605 Nut`, X sensor + `XRoller Sensor Mount`, X chain travel end, the whole Z axis (`2Z 350mm ZPlate` at Y 536.5..548.5, HGR15/HGH15CA, 1204 screw, NEMA23, nut block, tram parts, spindle clamp, JGL-80 spindle), KSS coolant ring.
  - `Old PrintNC X roller (to replace)`, **hidden**: `XRollers` tube + `XRollerShim`, `M12_XRoller_Bottom` (304SS), `X 1610 Nut/Fill Plate`, `XRoller Fasteners`, the 2Z bottom/top roller screws.
  - Gotcha: occurrence and body bounding boxes are not tight on rotated curved bodies (1.7 mm on a grease fitting), so the script gates on high-accuracy centre of mass + volume.
- **Owner Q&A (same session):** X roller before P3. Why: RHS/SHS sourcing is dearer and more tedious than JLCCNC milled plates. **Keep the bent 304SS bottom** (`M12_XRoller_Bottom`) and the Z plate. Approach: **A, a 5-plate closed box** in the old tube's envelope (floor, front, back, −X end, +X nut end; face-only plates + printed edge jigs). The owner first said B (3 plates), then switched to A.
- **Design doc:** `docs/superpowers/specs/2026-12-10-mod-x-roller-design.md` (all measured interfaces, scope), builder-checked. **Not yet approved**; no D-number yet.
- **Owner answered the stiffness question:** either is fine; the aim is minimum complexity, simple to assemble, cheap to machine. So 5 plates, open top (in the doc). Doc still needs the owner's approval.
- **Left:** owner answer + doc approval → D-429 → `superpowers:writing-plans` → build in `Type_0_v6_Mod_X_Roller`. Then P3/P4.
- **Next step:** `.claude/NEXT_PROMPT.md`.

## 5. Owner's rules
- **Use the Q&A tool heavily** before decisions. Ask, don't assume. The owner pushes back on design details: take it seriously and check mouldability and casting orientation (e.g. D-113).
- **Only prices confirmed from a live page** (or given by the owner), with the date. Never estimate prices.
- **eBay allowed for new items only (no second-hand).** Few vendors; prefer B&Q / Screwfix (local), then RS. Flag swaps costing > 10% or £5 more.
- Supplier sites block this cloud session. Prices and vendor CAD come from the owner's **local browser session** via task files (`docs/price-check-task-N.md`, `docs/cad-download-task.md`). The owner logs in themselves; the session never handles credentials.
- **Cast, not welded.** Keep the frame in carriable pieces.
- Write plainly; record every decision in `docs/decisions.md` with a D-number (last: **D-430**).
- Design small low-load parts for printing (PETG) rather than buying (D-100, D-101).
- The owner uses **Fusion 360**; deliver CAD as STEP with named components.

## 8. Key files
| File | What |
|---|---|
| `docs/assembly.md`, `cad/v2/assembly.py`, `cad/v2/out/assembly/` | **Old** CadQuery assembly of the fixed-gantry design: superseded by the Fusion 360 models (D-137, D-183); **the live CAD is `Type_0_v6`** (V6, D-383 on; `Type_0_v5` and `Type_0_v4` are prior versions). `cad/v2/out/assembly/cast_in_features.md` has a section for the old EG tub |
| `cad/vendor/` | Manufacturer STEP files (and the Z motor PDF) used by the assembly |
| `docs/decisions.md` | Decision log D-01 … D-430 |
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
