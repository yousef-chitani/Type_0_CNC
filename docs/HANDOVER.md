# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 25 Dec 2026 (113th session): the "waiting for you" list
- **Decided:** contact blocks `LADN20` (D-494); hose braided PVC 8 x 12 (D-501, replaces D-495); **one e-stop only**, on the console, `E26` dropped (D-498).
- **Priced:** `E06` £18.90; `M17` £195.75 and `M18` £88.11 on JLCCNC, plus £87.32 DHL that no total includes. Nothing ordered or in the cart. The $2 monthly special took 10 of the 12 files (JLCONE, tab "Monthly CNC Prototyping"): no price when last seen; `M17`'s Bottom and Front still need uploading there, with file names of 50 characters at most.
- **Replaced by D-507: in the model (D-500, `Type_0_v6.1` version 9):** motor cable entry box beside the Y chain, with the real encoder sockets: `tools/fusion/v6_cable_entry.py`, `docs/sketches/v6-cable-entry.png`. No overlap with any body or the chain's whole sweep. Not checked: cable bends, reaching the plugs through the side door, the encoder plugs' real size.
- **Found:** no compressor is in the parts list, and Jianken's sheets in the repo give no air seal flow. Antigravity is asked ("Air compressor for the spindle").
- **Compressor (D-505):** `P07`, £361.87 budget line in Wave 5, model not chosen. Phase 1 £6,158.62; Waves 4 to 6 about £519 over, £606 with JLCCNC delivery. With the tool rack's Phase 2 lines (£268.65) the owner needs about £875 from shifts by 6 Sep; Waves 1 to 5 fit the money there is, with about £20 to spare.
- **Left:** Jianken's air seal flow, then the compressor choice; entry of the cables that are not motors (proposal and parts found: `docs/v6-cable-schedule.md`).
- **Exact next step:** `.claude/NEXT_PROMPT.md`, "Owner answers waiting".

## 25 Dec 2026 (112th session): the owner's eight jobs
- **Written, not run:** LinuxCNC (Z 400 steps/mm, home inputs inverted, second Y motor, D-496); keyboard firmware `firmware/keyboard/type0_60/` (never compiled). **In the model (D-503, `Type_0_v6.1` version 10):** both cable chains, their 8 printed supports, the mini PC's two screws, the X home sensor and chain bracket swapped, 6 gantry tube holes moved. No solid overlap; full travel checked with bounding boxes, smallest gap 5.
- **Parts list (D-497, D-499):** `E35` plug, flex, earth, network lead; `E36` Z motor cables; `E37` fuses; `X21` with the Z axis screws, `X25` new, `X03` dropped; `N01`, `N02` for the smaller enclosure; `E12` text. Later the same day (D-502): `E38` gantry earth, `S13` four 6 mm collets, `X26` to `X28` consumables and reamer. Phase 1 £5,796.75. Waves 4 to 6 are about £157 over the April payment, £244 with JLCCNC delivery.
- **`docs/electrical.md`** matches the parts list; spindle current 6.0 A; 5 open e-stop points at the end of its section 2, reported and not changed. `docs/owner-todo.txt` rewritten, old 28-week plan removed.
- **Found:** the Z motor `M10` (Wave 1) is out of stock; `24E1KBK20-30` fits in its place and is in stock (`docs/v6-part-a-checks.md`); owner: look again in the order week. UK import VAT on the German motor order (`M09`, `M14`, `E36`), about £54, is in no total. Not known until the chain arrives: link pitch and end connectors, so the supports have no connector holes yet (`docs/v6-cable-schedule.md`).
- **Later the same day (D-507, D-508, version 16):** the socket box is replaced by one simple hood for signal; power has its own way in at the rear, and Y1 and Y2 go straight up into their tubes. `docs/sketches/v6-cable-routes.png`. The box was a mistake: the motor cables have loose wires at the drive end. Found: the X motor needs a second 4.7 m cable set (£22.00). **Waits for the owner's yes:** these routes, and the smaller coolant tank (about £44 instead of £111.40, `docs/v6-part-a-checks.md`). Each wave has a whole order week (D-506). The jacket in SLA: $11.09 each, live.
- `Type_0_v6.1`: the unsaved changes were the owner's, saved as version 8.
- **Left:** interlock bracket (the model's `E15` is a plain box and no drawing was found); shim stock, a 7.8 mm drill and the Z brake cable are in no line. The answer lands in the Antigravity `outbox/`: the task "Interlock size, chain pitch, Z brake motor stock".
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
