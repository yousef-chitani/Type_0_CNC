# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 12 Dec 2026 (82nd session): task 36 round 2, check stills sent, tool change studied
- **Done:** `tools/blender/render_setup.py` reworked: dark set, soft side light, bundled HDRI, edge bevels, wood grain, brushed/milled metal, 10 cameras at 75 to 85 mm with depth of field. 10 check stills in `cad/v6/render/r2_check/` (local). `render_stills()` added; `animate.py` no longer moves the fixed Y chain screws.
- **Found (tool change, modelled `Type_0_v6`):** front 7 pockets work. Rear 7 do not: the rack stroke is 150.3 mm (D-392 said 168), so a tool can only back out 13.8 mm before the Y limit, and the fork needs 14.5 mm. Likely fix: printed front stops 5 mm shorter. Table in `docs/tasks/36-blender-renders.md`. Not decided, nothing changed in Fusion.
- **Owner's answers:** lighting and framing approved; the wood must match the real B&Q plywood; hide the curtain in the first clip (cloth simulation later); front-row tool change only. Drawer fronts stay black: painted (D-432), paint not in the BOM, on the owner's list. Rear-row problem logged as HIGH PRIORITY in `.claude/TASKS.md`, `docs/tasks/README.md`, `docs/owner-todo.txt`.
- **Left:** plywood, bench still, final stills, motion clip, tool-change clip. Stopped here: the session was at 242k tokens, past the 130k limit. B&Q gives curl 503.
- **Exact next step:** "Round 2 finish" at the end of `docs/tasks/36-blender-renders.md`, item 1. The P3/P4 order bundle in `.claude/NEXT_PROMPT.md` is unchanged.

## 11 Dec 2026 (81st session): task 36 done, 5 Blender 5.3 renders of `Type_0_v6`
- **Done:** `Type_0_v6` (saved, mm) exported to STEP via the Fusion MCP → `tools/step_to_gltf.py` (OCP XDE → glb, names and colours kept, 370 meshes, bbox 1250 × 1000 × 1609 mm) → imported into Blender 5.3.1 via the Blender MCP. `tools/blender/render_setup.py`: Cycles on OptiX (RTX 3080; device pref switched from CUDA), **DLSS as the rendered-viewport denoiser** (picked from the enum `AUTO/OPTIX/OPENIMAGEDENOISE/DLSS`), OptiX denoiser for finals, AgX, materials by part name per D-397/D-404/D-407, studio lights, 5 cameras. `tools/blender/render_views.py`: deferred F12 renders.
- **Renders (1920 × 1080, 256 spp, ~6 s each):** `docs/img/renders/v6_hero_open.png`, `v6_hero_closed.png`, `v6_rear.png`, `v6_machine.png` (enclosure hidden), `v6_closeup.png` (spindle + ATC). Plan views changed: the ATC rack is behind the opaque rear ACP and the roof is opaque, so the plan's "rear shows ATC" and "top" views were replaced by `machine` and `closeup`.
- **Local only (gitignored `cad/v6/render/`):** STEP 117 MB, glb 116 MB, `Type_0_v6_render.blend`, drafts. Re-run: `exec(open(r"D:/Repos/Type_0_CNC/tools/blender/render_setup.py").read()); result = run()` via the MCP (imports the glb if the scene is empty).
- **Found:** Blender crashed once (my bug: changing visibility while iterating `all_objects`; fixed). The MCP add-on and Online access were lost with the crash until the owner re-enabled them and saved preferences. Bench in the model is 1220 × 1000 (D-408), not the plan's 1220 × 1220.
- **Motion render:** `docs/img/renders/v6_machine_moving.mp4` (7.5 s, 180 frames, 1920 × 1080, 24 fps): rapid, plunge, rectangular pass over the fixture plate, retract, home. `tools/blender/animate.py` sorts 131 parts into X/Y/Z axes by name (Z rides on X, X on Y), travel inside the modelled rails. It is an illustrative air move, not a real toolpath; ballscrews and spindle do not turn; cable chains are not modelled.
- **Owner feedback:** scene far too bright; wants darker light, better surfaces, more camera angles, check stills first, better motion, and a tool-change study. Not started: the session was past the 130k limit.
- **Exact next step:** "Round 2 brief" in `docs/tasks/36-blender-renders.md`, starting with lighting and check stills. The P3/P4 order bundle in `.claude/NEXT_PROMPT.md` is unchanged and comes after, or in its own session.

## 5. Owner's rules
- **Use the Q&A tool heavily** before decisions. Ask, don't assume. The owner pushes back on design details: take it seriously and check mouldability and casting orientation (e.g. D-113).
- **Only prices confirmed from a live page** (or given by the owner), with the date. Never estimate prices.
- **eBay allowed for new items only (no second-hand).** Few vendors; prefer B&Q / Screwfix (local), then RS. Flag swaps costing > 10% or £5 more.
- Supplier sites block this cloud session. Prices and vendor CAD come from the owner's **local browser session** via task files (`docs/price-check-task-N.md`, `docs/cad-download-task.md`). The owner logs in themselves; the session never handles credentials.
- **Cast, not welded.** Keep the frame in carriable pieces.
- Write plainly; record every decision in `docs/decisions.md` with a D-number (last: **D-432**).
- Design small low-load parts for printing (PETG) rather than buying (D-100, D-101).
- The owner uses **Fusion 360**; deliver CAD as STEP with named components.

## 8. Key files
| File | What |
|---|---|
| `docs/assembly.md`, `cad/v2/assembly.py`, `cad/v2/out/assembly/` | **Old** CadQuery assembly of the fixed-gantry design: superseded by the Fusion 360 models (D-137, D-183); **the live CAD is `Type_0_v6`** (V6, D-383 on; `Type_0_v5` and `Type_0_v4` are prior versions). `cad/v2/out/assembly/cast_in_features.md` has a section for the old EG tub |
| `cad/vendor/` | Manufacturer STEP files (and the Z motor PDF) used by the assembly |
| `docs/decisions.md` | Decision log D-01 … D-432 |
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
