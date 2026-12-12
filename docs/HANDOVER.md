# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 12 Dec 2026 (91st session): fluid runs planned first, colours and X limit decided
- **Owner's answers (voice):** colours approved (D-449); X soft limit -225 (D-450, checked: the work area, rack and fixture plate stay whole); coolant and air runs before the electrical ones (D-451).
- **Fusion:** nothing to save. The 265 bellows are in version 65 (12 Dec, 07:55), read back with no unsaved changes. No model change this session.
- **Fluid runs, done:** end points of H01 to H03 and A01 to A07 measured, with three proposals, in `docs/v6-cable-schedule.md` ("Fluid runs first") and `docs/sketches/v6-fluid-runs.png`. **Not approved yet, nothing routed.**
- **Found:** about 11 m of 8 mm hose needed, BOM has 5 (`S05`; `S10` lists none); all 4 spindle air fittings take 6 mm tube; nobody has written down what each of the 4 does (ask Jianken); BOM prices cheap air parts where the model shows SMC.
- **Antigravity bridge is healthy.** The log's EPERM lines are caught and retried 2 s later: no restart needed. Bellows so far: listing, manual (read by Claude) and 35 reviews give no squashed length and nothing on cutting; ends are resin plates. **So keep 4 bellows.** Cable/chain sizes and relay/plug/sensor prices still to come, in `C:/Users/FQN/claude-antigravity/outbox/` (`20261212074404-301bcd.json`, `20261212075025-8c7d64.json`). Do not send them again.
- **Later the same session:** D-452 (air entries). Hose, tube and cable sizes are in; **the 25 x 38 cable chain is too small** for three 13 to 14 mm hoses, even without cables.
- **Bigger chain, worked out on paper, nothing modelled:** about 77 inside, 94 outside at most, radius 75; it fits Y easily and X only just. It is not a drop-in: moving ends rise about 42 on both axes. Sketch `docs/sketches/v6-chain-too-small.png`; room, changes and prices in `docs/v6-cable-schedule.md`.
- **Found:** with any chain size, the X chain's loop reaches X -372 and the left rear bellows start at -310: move its moving bracket about 75 (radius 55) to 90 (radius 75) to the right.
- **Prices, 2 m with end brackets:** igus 2400.07.075.0 £179.30 (recommended: 93 wide, free STEP), Amazon generic £114.08 (outside size not stated). `E14` (£16.09) not changed.
- **All Antigravity answers are in, none outstanding.** Not read yet: relay, plugs, M8 sensors (`20261212075025-8c7d64.json`), and spindle air ports and wall seals (`20261212083604-5b8fd3.json`).
- **Stopped exactly here, waiting for the owner:** (1) which chain, and the OK to download igus's STEP; (2) the bench hole at (545, 690); (3) the shop air spot on the right side. Then the wall seal and the relay, once those answers are checked. The fluid sketch still shows the old shop air entry.
- **Exact next step:** `.claude/NEXT_PROMPT.md`.

## 12 Dec 2026 (90th session): bellows fit checked, cable schedule drafted
- **Bellows, done:** `tools/fusion/v6_bellows_check.py` (read-only) and the results table in `docs/price-check-task-20.md`. 15 deep folds fit if they grow inwards (X 325 to 310); 245 and 265 clash with the same things. 265 stands at Z 270 to 535 and laps the top rail by 15; 245 leaves 5 to 10 open. Sketch: `docs/sketches/v6-bellows-245-vs-265.png`. `N01` now says 1500 long.
- **Found:** (1) at spindle X -235 the clamp is 1.0 from 15 deep folds and nothing stops it there: proposed soft limit X -225 (not decided); (2) the X chain's fixed-end support and zip-tie plate go through the right rear bellows (already with 12 deep): move it at least 15 inwards; (3) one 1500 bellows may make a front and a rear, so 2 pieces might do instead of 4, if it can be cut and squashes enough.
- **Cables, done:** `docs/v6-cable-schedule.md`, a draft of plan Task 5 step 1, checked for pins, chain length and spindle cable length. `S04` 5 m is enough (about 3.6). **Too short or missing:** `E14` buys 1 m of chain, about 1.45 needed; `S05` 5 m of hose for two water runs; HMI plug 2 pins short, spare plug 1 short, no plug for the LED bar.
- **Found, safety:** the BOM dropped the safety relay (`E06`, 8 Dec) but D-35 and D-93 still need it: the Z brake has no hardwired release on an e-stop.
- **Owner answered by voice (D-446):** cheap relay or second contactor, bigger plugs, water pump on the machine's mains, probably M8 sensors (must be PNP, normally closed, for the Mesa). Prices asked of Antigravity.
- **Stopped exactly here:** Task 5 step 2: the owner's OK on the colours (`docs/sketches/v6-cable-colours.png`), and the relay part. Decided since: M8 PNP-NC sensors (D-448), bellows 265 (D-447; `N01` £0.84 dearer, Phase 1+2 £5,689.52). Nothing routed in Fusion. Routing also needs a STEP of the cable chain (none in the repo) and real outside diameters (asked of Antigravity; answers go in the schedule).
- **Fusion:** saved as version 64 (owner's OK, 12 Dec): coolant ring black, plus whatever was already unsaved. **After that, not saved:** bellows 265 tall, 15 deep (D-447, `tools/fusion/v6_bellows_265.py`, run once). Both left ones and the right front are clear except the known 0.2 touch of the belt cover lids (1 mm³); the right rear still meets the X chain support and zip-tie plate (1,051 and 771 mm³), to be moved with the cables. Timeline 2313, 99 not healthy, as before.
- **Exact next step:** `.claude/NEXT_PROMPT.md`.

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
| `docs/decisions.md` | Decision log D-01 … D-440 |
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
