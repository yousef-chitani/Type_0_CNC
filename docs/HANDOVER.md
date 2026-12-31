# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 31 Dec 2026 (140th entry, task 44): vise upgrade noted (D-569), fixture plate in steel (D-570)
- **Done:** Xindian H90X-100ZT noted as the preferred vise for order 7 if money is left. Budget, parts list and model not changed.
- **Then:** the owner chose a steel plate; four pallet places and the H54L-8-88 vise are sketched, `docs/v7c/pallets_sketch.png` (`tools/v7c_pallets_sketch.py`), not approved, not in the model or the budget.
- **Then:** how a 75 % keyboard is held: `docs/v7c/keyboard_sketch.png` (`tools/v7c_keyboard_sketch.py`), redrawn with the owner's yes: rough both sides, rest, finish both sides (4 loads a half), scrap board under the block, one fixture for every case, switch plate laser cut. Case sizes are assumed. It needs 4 clamps (the kit has 2), M8 x 60 clamp screws and an aluminium fixture 430 x 220 x 15; none is in the budget.
- **Then:** pallet for 8 headset top caps: `docs/v7c/cap_pallet_sketch.png` (`tools/v7c_cap_pallet_sketch.py`). Cap sizes are assumed: measure a blank, change `CAP`, run it again. Pallet, M6 inserts and screws are not in the budget.
- **Then:** fly cutter asked for by the owner: priced in `docs/tooling-list.md` (Sorotec 16 mm carbide, €71.50). Not in the budget: £5.41 is left under the cap. Owner to say where the money comes from.
- **Open:** steel grade, flatness, a shop's price for the finished plate; the vise. The 6082 drawing `cad/drawings/fixture-plate-450x275x25.pdf` (on `claude/hopeful-sagan-28twty`) is out of date: do not send it.
- **Exact next step:** not changed: the cut list for order 1, from `.claude/NEXT_PROMPT.md`.

## 28 Dec 2026 (139th entry, task 44): the enclosure is one painted box (D-567)
- **Done:** redrawn in `Type_0_v7C` after the owner looked: one box 1047 x 910 x 884 flush with the bench, plywood back and left side for the braces, anthracite timber, mains lead with an inlet under the bench. £5,584.59, cap £5,590 (owner). Every v7C check passes. Picture: `docs/v7c/box.png`.
- **Read:** section 11 of `docs/superpowers/specs/2026-12-28-v7-enclosure-design.md`; D-567.
- **Then (D-568):** the 72 air holes are gone: fan `E18` in a printed panel at the right, four 65 holes under a printed grille at the left.
- **Open:** size and flow of `E18`; C14 inlet and box (room reserved, no part chosen), cover for the isolator terminals; from before: Y motor behind its front post, cable loops with real hoses.
- **Exact next step:** the cut list for order 1, from `.claude/NEXT_PROMPT.md`.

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
