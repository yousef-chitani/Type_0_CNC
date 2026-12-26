# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 26 Dec 2026 (122nd session, tasks 41 and 42): cost pass done, whole list £6,829.16, merged into main
- **Merged into main** (`claude/hopeful-sagan-28twty`) on the owner's yes, 26 Dec: tasks 41 and 42, from `claude/build-stages-336518` and `claude/exciting-bhaskara-ade2a4`. Six notes files clashed; both sides are kept.
- **Done:** air set (D-540), then two batches of savings, all approved by the owner on 26 Dec: D-541, D-542 (orders 1 and 2) and D-543 to D-545 (orders 3 to 8), and three delivery fixes (D-546, +£6.21). **£7,262.97 to £6,829.16, £433.81 less.** Orders 1 to 3 leave £122.17 of January (the fixture plate `M11` moved from order 7 to 2); order 6 is £151.62 short, all eight £1,189.04. Every line that costs money has a result in `docs/bom-cost-cut.md`.
- **Checks run on the merged files:** `python tools/bom_orders.py`, the safety circuit, HAL and `hm2` scripts pass. `fastener_counts.py` and `wires.py` still report the gaps they reported before the merge. Also run: the five generators, `python tools/codemap.py --check`. Prices read live on 26 Dec by curl. Read by Antigravity only: `M11`, `E12`, `N02`'s foam and doors, `M14`, and the 8 bar maximum of `P07`.
- **Still over the target:** £1,329.16 above £5,500 (D-468), with `F37`, `F39`, `X29` not priced.
- **Costs not in the sum** (`docs/bom-cost-cut.md`, "Costs that are missing"): delivery of `G16` from Birmingham, UK VAT on the JLCCNC plates (about £103 if the quotes leave it out), TLA delivery.
- **For the CAD session:** `M11` is 25.4 thick, not 25; the `F35` nuts are 30 long, not 25, with M8 x 10 plugs; an adapter from the pump outlet (21 or 24 inside) to the 8 mm hose, twice; pulls `T18` and stops `T19` to be printed; `E34` has no red button (hole in the console plate); `E23`'s pump relay is wider; the mould floor is wider than the 600 mm boards of `F10`, so it needs a sealed joint. The clamp range of the `E28` gland is not known (9.5 mm cable).
- **For task 40:** `docs/electrical.md` line 53 still names the red button; `docs/v6-wire-list.csv` (`tools/twin/wires.py`) still takes the mains wire from `E13`, it comes from `E35` now.
- **For the parts list, from main's screw count and mould review, not done here:** `X18` needs 12 M4 x 20, not 10; the short and missing screws of `2026-12-26-fastener-counts.md`; the 3 M8 x 45 of the spindle clamp, in no line since D-534 (the plate screws are M8 x 30 now); the `X25` note says to screw the Y tubes on before the pour, the review says after; the tent fails as bought (`F22`) and needs a second cut-out.
- **Exact next step (parts list):** price the screws above and `X29` together, and show the owner. For the machine: the 121st entry below. `.claude/NEXT_PROMPT.md` is not changed: it belongs to task 40.

## 26 Dec 2026 (121st session, task 40): hole fixes scripted, not in the model yet (D-520)
- **`Type_0_v6.1` is still version 23, with none of the fixes.** Fusion crashed at 02:08 while hole faces were being moved, before anything was saved. After the restart no document was open. An unsaved "Untitled" document (not Claude's) was open at the crash.
- **The screw check has not been run again:** still 416 screws, 251 fit, 13 suppliers' own, 152 do not. No sketch yet.
- **The planned Z plate fix was wrong (D-520).** The plate's rail holes are right; the drawn 350 rails are wrong. The rack rails are the same, so **the casting needs 12 M4 holes at Y 351 to 651 every 60, not 10.**
- **Done:** `tools/fusion/v61_holes_right.py` holds every position and fix. The two M6 holes in both BF12 riser STEP files are moved 0.75 (all three risers had the fault). `fastener_check.py` keeps a screw's number when its length or place changes; tested only on the old model, where the register came out the same.
- **Tried so far:** 56 holes passed the read-only check with the old M4 places. The casting and tube stages ran once before the crash and removed the right amount of metal. Never tried: the new M4 places, and the rail, riser and screw length stages.
- **Found, nothing changed:**
  - The 12 casting studs only touch the base plate; no fixing is drawn. Studs 2 and 3 leave 8.4 to the plate screw holes at X -75 and 75, so the M8 inserts (not chosen) must be slim, or shorter than 28. The 2 rack strips are not drawn; the 2 front corner blocks are still on the casting.
  - The rack carriages are drawn 4 too low on their rails, so the rack and its tools would sit 4 higher than drawn.
  - F13 and F14 (8 M3 in the rack cylinder sliders) are left out: the model has them 16 x 16 and 6 deep, SMC's American table (NCY3B10) says 28.7 x 16 and 4.6 deep. The metric CY3B10 is not confirmed.
  - M4 x 8 in the rack carriages reaches exactly the 5 mm thread depth: a thin washer helps. The Y tubes are drawn with 6.3 walls, 6.0 is bought. 4 M6 x 50 for the Y BF12 blocks are not drawn.
- **For task 41 (parts list, not changed here):** `X18` needs 12 M4 x 20 for the rack rails, not 10. The Z rails' 12 M4 x 16 are right.
- **Questions for the owner, to go with the sketch:** how the studs are fixed to the base plate; which M8 insert; draw the rack strips; 20 vent holes of 8 in the base plate; more tube screws between the tube ends; a thicker tram plate; raise the rack carriages 4.
- **Exact next step:** the owner opens `Type_0_v6.1` in Fusion, then the steps under "2. Assembly" in `.claude/NEXT_PROMPT.md`, in a new session.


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
