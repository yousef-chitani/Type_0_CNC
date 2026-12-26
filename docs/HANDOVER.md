# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 26 Dec 2026 (119th session, task 41): stages and eight orders are in every file
- **Branch:** `claude/build-stages-336518`, pushed; main (`claude/hopeful-sagan-28twty`) is merged into it. Merge back only when the owner says yes; fetch first.
- **Done:** Phase 1, Phase 2 and the waves are gone. `docs/bom.csv` has `stage` and `order`; the schedule, timeline, run-up page, owner list, requirements and must-verify follow it. Decisions D-534 to D-539. The file names (`phase1-*`, `wave1-order-sheet.md`) are kept so that links work.
- **Totals:** whole list £7,229.68. Orders 1 to 3 leave £17.27 of January's £2,500; order 6 goes £289.42 past the money, all eight £1,589.56 (job or loan, D-532).
- **Checks run:** `python tools/bom_orders.py` (every line to buy in exactly one order, sums equal to the schedule), the five generators, `python tools/codemap.py --check`. Prices of the new lines read live on 26 Dec by curl, except `X30` (Amazon search page only) and the parts already priced in December.
- **Not verified:** the M8 x 30 plate screws were checked from the model's coordinates, not in Fusion; `E40`'s key type and `E42`'s wire size are only in pictures; delivery for `E43` and for `E36` on its own.
- **Two gaps from the wire check, no line added:** the console's earth joint (runs C01 and C02; the 13 spare Wago connectors in `E31` may do, not checked for an earth), and the HDMI lead, taken to come with the monitor.
- **No price yet:** `F37`, `F38` (need the mould drawing), `F39` (needs the measured tubes), `X29` (needs a count from the model).
- **For the CAD session:** `Type_0_v6.1` still has M8 x 45 plate screws and no inserts, studs or tapped strips (D-534, D-535).
- **Exact next step:** the owner's yes or no to the air set in `docs/wave-review-2026-12-25.md`, "Air set for order 6" (£318.42, order 6 +£168.85). On a yes: change `P01` to `P07`, record it as D-540 (amends D-410), run the generators, and change every order 6 total (`python tools/bom_orders.py` checks the schedule table only). Then the owner's yes to merge. The next task for a new session stays the one in `.claude/NEXT_PROMPT.md` (task 40's file).

## 25 Dec 2026 (118th session, task 40): electronics simulated; fixes wait for the owner
- **Done:** every line of part 1 has a result, in `docs/must-verify.md` (1.1 to 1.4, 2.1 to 2.5). Details, limits and assumed values: top of `docs/superpowers/specs/2026-12-25-digital-twin-part1-electronics-design.md`. Checks: `tools/twin/` (all together under a minute). Simulated or calculated only: nothing is wired or measured, nothing was ordered, no e-stop, brake, BOM or CAD change. No D-number used.
- **Pass:** motor torque on all axes with the maker's curves, also for the Z motor that is in stock (`24E1KBK20-30`); size of the 48 V supply; Mesa pins against LinuxCNC.
- **Fail, with a fix each, for the owner:**
  1. **Safety circuit (1.1):** cannot start as drawn. Fix B passes: Mesa OUT3 switches a small relay that feeds both contactors, plus two drive settings.
  2. **Plug (2.3):** up to 19 A at full spindle power. Keep the plug and hold the spindle to about 900 W, or a 16 A circuit.
  3. **Bay heat (2.4):** 18 to 39 K over the shed when closed. An inlet and an outlet, about 141 cm² each.
  4. **Red stop button:** in no circuit. Leave it out.
  5. **LinuxCNC (1.3) passes, 33 of 33 in three runs,** but shows two risks: a stuck Y home sensor lets one Y motor drive on for 500 mm; after an e-stop the axes still count as homed. Tested fixes: e-stop at 5 mm between Y1 and Y2 (`machine.hal`), `VOLATILE_HOME = 1` (`type0.ini`). Not tried together with fix B.
- **Branch to merge, only on the owner's yes:** `claude/admiring-pasteur-e2ncuv` (8a3dccf: the LinuxCNC report, its output, 7 new checks). It conflicts only in `.claude/CODEMAP.md`: run `tools/codemap.py`.
- **For task 41 (parts list, not changed here):** one more `E23`-type relay (fix B); 8 cables in no line; 10 m more 18 AWG; about 3 m of 2.5 mm² for the spindle circuit; a joint for the console's earth. Lengths: the design page, "Wires".
- **Not verified:** `hm2.hal` with the real board, Z at 400 steps/mm. The CL57T V4.1 manual (the maker's site refuses automated readers). The current the drives keep while braking. `E21` is 2 NO (basket). Flow of fan `E18`.
- **Found for part 2:** the second contactor, the fuse terminals and the small relay are not in `Type_0_v6.1`; ways in for the pump leads, the network lead and the spindle drive's data cable are not drawn.
- **Exact next step:** the owner's yes or no on the three safety fixes (fix B, 5 mm Y check, `VOLATILE_HOME`), then put them in together (D-515) and test again. Then part 2, assembly: `.claude/NEXT_PROMPT.md`.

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
