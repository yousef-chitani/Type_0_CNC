# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 26 Dec 2026 (120th session, tasks 41 and 42): cost pass done, whole list £6,822.95
- **Branch:** `claude/exciting-bhaskara-ade2a4`, pushed; it holds `claude/build-stages-336518`. NOT merged into main (`claude/hopeful-sagan-28twty`, which has its own 120th and 121st session entries): only on the owner's yes; fetch first.
- **Done:** air set (D-540), then two batches of savings, all approved by the owner on 26 Dec: D-541, D-542 (orders 1 and 2) and D-543 to D-545 (orders 3 to 8). **£7,262.97 to £6,822.95, £440.02 less.** Orders 1 to 3 leave £128.38 of January (the fixture plate `M11` moved from order 7 to 2); order 6 is £117.60 short, all eight £1,182.83. Every line that costs money has a result in `docs/bom-cost-cut.md`.
- **Checks run:** `python tools/bom_orders.py`, the five generators, `python tools/codemap.py --check`. Prices read live on 26 Dec by curl. Read by Antigravity only: `M11`, `E12`, `N02`'s foam and doors, `M14`, and the 8 bar maximum of `P07`.
- **Still over the target:** £1,322.95 above £5,500 (D-468), with `F37`, `F39`, `X29` not priced.
- **Costs not in the sum** (`docs/bom-cost-cut.md`, "Costs that are missing"): delivery of `G16` from Birmingham, UK VAT on the JLCCNC plates (about £103 if the quotes leave it out), small deliveries at TLC, RS, Westfield and TLA. Three small fixes for those (one more metre of flex, `X18` in order 5, `E25` and `E28` from Amazon) wait for the owner.
- **For the CAD session:** `M11` is 25.4 thick, not 25; the `F35` nuts are 30 long, not 25, with M8 x 10 plugs; an adapter from the pump outlet (21 or 24 inside) to the 8 mm hose, twice; pulls `T18` and stops `T19` to be printed; `E34` has no red button (hole in the console plate); `E23`'s pump relay is wider; the mould floor is wider than the 600 mm boards of `F10`, so it needs a sealed joint.
- **For task 40:** `docs/electrical.md` line 53 still names the red button; `docs/v6-wire-list.csv` (`tools/twin/wires.py`) still takes the mains wire from `E13`, it comes from `E35` now.
- **For the parts list, from main's screw count and mould review, not done here:** `X18` needs 12 M4 x 20, not 10; the short and missing screws of `2026-12-26-fastener-counts.md`; the `X25` note says to screw the Y tubes on before the pour, the review says after; the tent fails as bought (`F22`) and needs a second cut-out.
- **Exact next step:** the owner's yes or no to the merge into main. Then price the screws above and `X29` together. `.claude/NEXT_PROMPT.md` is not changed: it belongs to task 40.

## 26 Dec 2026 (119th session, task 41): stages and eight orders are in every file
- **Branch:** `claude/build-stages-336518`, pushed; main (`claude/hopeful-sagan-28twty`) is merged into it. Merge back only when the owner says yes; fetch first.
- **Done:** Phase 1, Phase 2 and the waves are gone. `docs/bom.csv` has `stage` and `order`; the schedule, timeline, run-up page, owner list, requirements and must-verify follow it. Decisions D-534 to D-539. The file names (`phase1-*`, `wave1-order-sheet.md`) are kept so that links work.
- **Totals:** whole list £7,229.68. Orders 1 to 3 leave £17.27 of January's £2,500; order 6 goes £289.42 past the money, all eight £1,589.56 (job or loan, D-532).
- **Checks run:** `python tools/bom_orders.py` (every line to buy in exactly one order, sums equal to the schedule), the five generators, `python tools/codemap.py --check`. Prices of the new lines read live on 26 Dec by curl, except `X30` (Amazon search page only) and the parts already priced in December.
- **Not verified:** the M8 x 30 plate screws were checked from the model's coordinates, not in Fusion; `E40`'s key type and `E42`'s wire size are only in pictures; delivery for `E43` and for `E36` on its own.
- **Two gaps from the wire check, no line added:** the console's earth joint (runs C01 and C02; the 13 spare Wago connectors in `E31` may do, not checked for an earth), and the HDMI lead, taken to come with the monitor.
- **No price yet:** `F37`, `F38` (need the mould drawing), `F39` (needs the measured tubes), `X29` (needs a count from the model).
- **For the CAD session:** `Type_0_v6.1` still has M8 x 45 plate screws and no inserts, studs or tapped strips (D-534, D-535).
- **Exact next step:** the owner's yes or no to the air set in `docs/wave-review-2026-12-25.md`, "Air set for order 6" (£182.86, order 6 +£33.29). On a yes: change `P01` to `P07`, record it as D-540 (amends D-410), run the generators, and change every order 6 total (`python tools/bom_orders.py` checks the schedule table only). Then the owner's yes to merge. The next task for a new session stays the one in `.claude/NEXT_PROMPT.md` (task 40's file).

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
