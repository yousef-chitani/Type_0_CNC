# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 25 Dec 2026 (117th session): what to lift from the TRAK 2OP and similar mills
- **Research only: no decision, no BOM, CAD, LinuxCNC or e-stop change.** Findings: `docs/market-2op-mills.md` (7 free ideas, 5 small parts, 5 for later, what we already have, what to leave).
- **Best three:** a known zero on the plate's dowel holes; the keyboard's feed knob driving the program for a first run (LinuxCNC `motion.adaptive-feed`); two low coolant jets at the tool rack's mouth.
- **Left:** the owner chooses which ideas to take; each one taken gets a D-number (last used D-514). Antigravity's wider search (Robodrill, Tormach, SYIL, Kira, Sugino, Kern) was still running: task `20261225231858-03a73f`, answer in `C:/Users/FQN/claude-antigravity/outbox/`. Check it and add only what is new.
- **Exact next step:** unchanged, `.claude/NEXT_PROMPT.md` (digital twin part 1, safety circuit).

## 25 Dec 2026 (116th session, task 40): part 1 designed, nothing simulated yet
- **Stopped early on the 130,000 token rule:** reading the sources for part 1 used it all. **No check was built or run, no line is ticked, nothing was ordered.** No BOM, CAD, LinuxCNC or e-stop change.
- **Done:** design and plan for part 1 with the facts from the long files gathered in one page: `docs/superpowers/specs/2026-12-25-digital-twin-part1-electronics-design.md`. Five steps, one session each.
- **Found by reading (not simulated):**
  - With "PC alive" only in channel 1, a welded K1 lets the reset button bring the mains back, and a dead PC no longer cuts it. A small relay feeding both channels should cure it (fix B in the design).
  - `docs/v6-cable-runs.csv` has no length, pin or wire size; 12 of its 43 wires miss an end; C11, C54, C21 and C30 are in no parts line.
  - No torque curve: stepperonline.co.uk answered 503 for both Z motor pages. Winding data for the motors is in the design.
- **Not verified:** the contactor's coil current, the contacts of `E21`, the audit's plug and heat figures (no working in the repo).
- **Owner to answer:** where the LinuxCNC test runs, a cloud session as on 8 Nov or WSL on this PC.
- **For task 41 (it owns the parts list):** nothing to change yet. Likely later: one more relay like `E23`, and cable for C11, C21, C30, C54.
- **Split with task 41 still holds:** task 40 edits `linuxcnc/`, `docs/electrical.md`, new scripts, `docs/must-verify.md`, `.claude/NEXT_PROMPT.md` and Fusion, with D-515 to D-529 (none used yet). Task 41 edits the parts list and its generated files, the schedules, `docs/owner-todo.txt` and `docs/requirements.md`, with D-530 to D-549. Full table: 115th session, `docs/handover-archive.md`.
- **Exact next step:** `.claude/NEXT_PROMPT.md`: step 1 of the plan, the safety circuit check. Part 2 (assembly) follows when part 1 is done.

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
| `docs/assembly.md`, `cad/v2/assembly.py`, `cad/v2/out/assembly/` | **Old** CadQuery assembly of the fixed-gantry design: superseded by the Fusion 360 models (D-137, D-183); **the live CAD is `Type_0_v6.1`** (D-488; `Type_0_v6` and older are prior versions). `cad/v2/out/assembly/cast_in_features.md` has a section for the old EG tub |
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
| `docs/phase1-schedule.md` | Order waves (the dated plan is `docs/commissioning-timeline.md`) |
| `docs/price-check-task-*.md`, `docs/cad-download-task.md`, `docs/supplier-messages.md` | Task files for the owner's local session, message drafts |
| `docs/review-task-eg-design.md`, `docs/review-eg-design-report.md` | EG design review: brief and report |

## 9. Working notes for the next session
- **Fusion 360 MCP:** configured in Antigravity via plugin `fusion-mcp` (`http://127.0.0.1:27182/mcp`). `Type_0_v6.1` is the live design (D-488). Saving is allowed if the model is not broken (D-453), with a version note.
- **CadQuery** isn't preinstalled in the cloud container: `pip install cadquery` (about 1 minute). `python cad/v2/assembly.py` takes about 2–3 minutes (vendor STEP import + clash check at 3 positions); `--envelopes` skips the vendor models.
- After changing the assembly, also run `cad/v2/enclosure.py`, `cad/v2/bench.py` and `cad/v2/base_cores_sketch.py` (they read `cad/v2/out/assembly/assembly_data.json` or the assembly numbers), and regenerate `cast_in_features.md` from the `features` list in `assembly_data.json` (one table per casting; no script in the repo).
- **Views:** `python cad/v2/render_views.py` re-renders the PNG views in `cad/v2/out/assembly/` (about 3 minutes; run it after `assembly.py`).
- **Rendering:** the CadQuery SVG exporter gives rotated views; use the matplotlib tessellation render instead. To view SVG drawings, screenshot them with Playwright (preinstalled).
- `docs/bom.csv` uses **CRLF** line endings and CSV-escaped quotes (`""`): keep both when editing.
- LinuxCNC can be tested in a Debian 12 Docker container (2.9.10 from linuxcnc.org); see `docs/linuxcnc.md` section 4.
