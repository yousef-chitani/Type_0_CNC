# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 12 Dec 2026 (83rd session): task 36 done, final stills and both clips
- **Done:** 10 final stills (`docs/img/renders/v6_*.png`, 256 samples), motion clip `v6_machine_moving.mp4` (15.2 s: turning screws, constant feed, motion blur, slow orbit) and front-row tool change `v6_tool_change.mp4` (14 s, curtain hidden). Round 1 files `v6_hero_open.png` and `v6_closeup.png` removed.
- **Plywood:** rotary-cut faces, plies only on cut edges (7 per 18 mm sheet, 5 per 12 mm), gloss varnish. **Colour and ply count are a guess:** B&Q still answers curl with 503 (5 tries). A bench still was sent to the owner. Also fixed: the drain pipe and the keyboard-tray slides were drawn as plywood.
- **Not real in the clips:** the spindle blur is not the real speed; motors and belt pulleys do not turn; no cutters are modelled; the motion clip borrows one rack holder for the spindle.
- **Scripts:** `animate.py` has `motion_clip()` and `tool_change_clip()`; new `tools/blender/render_clip.py` renders them in a headless Blender (about 3 to 4 s a frame at 1080p, 48 samples, was 9 s; a stopped run resumes).
- **Blender on the owner's PC hung** (deadlock, 0 % CPU) while the clip rig was built under the live Cycles viewport. It was left open: close it without saving, the scripts rebuild everything from the saved `.blend`.
- **Clips redone after the owner's review:** the spindle STEP carries its own ISO20 holder, which I had taken for the nose. Hidden in the clips; rack tools now seat on the real nose (Z -200.4, was -168.6).
- **One-shot film** (owner's storyboard): `docs/img/renders/v6_film.mp4`, 30 s: hero closed, doors open, hero open, front open, tool change, back to hero closed. `film_clip()` in `animate.py`, rendered with `render_clip.py -- film`. Curtain hidden throughout; the side bellows are one rigid CAD part, so the gantry ends pass through them instead of folding them.
- **New design problems from the corrected seat (not changed in Fusion):** rear 7 tools: the coolant ring also hits the ATC top cover, so shorter front stops alone do not fix them; fork tops are 0.95 mm above the holder flange face; top-cover side bolts run 7 mm into the Y roller sideplates. Details: "Seat height corrected" in the task file, and `.claude/TASKS.md`.
- **Left (later):** cloth simulation of the curtain (owner would like it). The ATC rear-row fix stays HIGH PRIORITY in `.claude/TASKS.md`.
- **Exact next step:** the E12 + P3/P4 bundle in `.claude/NEXT_PROMPT.md` (unchanged).

## 12 Dec 2026 (82nd session): task 36 round 2, check stills sent, tool change studied
- **Done:** `tools/blender/render_setup.py` reworked: dark set, soft side light, bundled HDRI, edge bevels, wood grain, brushed/milled metal, 10 cameras at 75 to 85 mm with depth of field. 10 check stills in `cad/v6/render/r2_check/` (local). `render_stills()` added; `animate.py` no longer moves the fixed Y chain screws.
- **Found (tool change, modelled `Type_0_v6`):** front 7 pockets work. Rear 7 do not: the rack stroke is 150.3 mm (D-392 said 168), so a tool can only back out 13.8 mm before the Y limit, and the fork needs 14.5 mm. Likely fix: printed front stops 5 mm shorter. Table in `docs/tasks/36-blender-renders.md`. Not decided, nothing changed in Fusion.
- **Owner's answers:** lighting and framing approved; the wood must match the real B&Q plywood; hide the curtain in the first clip (cloth simulation later); front-row tool change only. Drawer fronts stay black: painted (D-432), paint not in the BOM, on the owner's list. Rear-row problem logged as HIGH PRIORITY in `.claude/TASKS.md`, `docs/tasks/README.md`, `docs/owner-todo.txt`.
- **Left:** plywood, bench still, final stills, motion clip, tool-change clip. Stopped here: the session was at 242k tokens, past the 130k limit. B&Q gives curl 503.
- **Exact next step:** "Round 2 finish" at the end of `docs/tasks/36-blender-renders.md`, item 1. The P3/P4 order bundle in `.claude/NEXT_PROMPT.md` is unchanged.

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
