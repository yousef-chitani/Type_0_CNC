# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 25 Dec 2026 (113th session, retired by the owner): compressor, JLCCNC special, money
- **State:** retired; nothing of it is running or uncommitted. Its cable box, print files and cable proposal were replaced by D-507, D-508 and D-510.
- **Compressor (D-505, `P07`, £361.87, Wave 5):** budget line, no model chosen. Seal air flow is not in Jianken's papers; HSD states about 48 L/min for a bigger spindle. Einhell TE-AC 270/50 £288.95 (10 bar, back in stock 22 Jan, rated to run half the time); Hyundai HY27550X £298.99 is 7 bar maximum with no restart pressure stated, too low to be sure of the 6 to 7 bar tool release. Links and catches: the `P07` row. The full comparison is only in `C:/Users/FQN/claude-antigravity/outbox/20261225101455-00e825.json`.
- **JLCCNC $2 special (JLCONE, tab "Monthly CNC Prototyping", read 25 Dec):** all 10 uploaded plates priced, **$76.36 for one of each**, 6 days, DHL £19.92 at 0.96 kg. Read: ModX Back Wall £2.96, Front Wall £2.12, both Ends £4.94 each, Floor £8.32; one ModY sideplate £8.04, ModY Back £2.96; three rows below the view not read. Compare `M17` + `M18`: £283.85 + £87.32 DHL. **Not in the parts list:** three rows still say "Threads: Please select" (must be None), and `M17`'s Bottom and Front are not uploaded.
- **To finish it:** the page holds 10 files, so take some off first; upload `cad/v6/jlc-step/special-deal/ModYRoller_Bottom_Plate...` and `...Front_Plate...` as copies with names of 50 characters at most. That needs the owner's OK for screen control. 15 pieces are needed (ModY Bottom, Front and Back are 2 each) and the limit is 10 a month, so two orders in two months. Never press Submit Order.
- **Money (owner covers the gap with paid shifts, Wave 6 stays):** Waves 4 to 6 about £502 over, £589 with JLCCNC delivery. Testing the tool rack also needs Phase 2 lines `A12`, `P01`, `P02`, `P03`, `P05`, `P06`, £268.65, partly old placeholder prices: **about £858 by the week of 6 Sep.** UK import VAT on the German order (about £54) is on top.
- **Owner to do, after the exams (7 and 14 Jan):** one message to Jianken: seal air flow and pressure, is glycol allowed, which pull stud (`docs/owner-todo.txt`).
- **Left open:** Fusion may still hold an unsaved document with "EXAMPLE cables": close it without saving. Pump plugs `C07`, `C08`.
- **Exact next step:** `.claude/NEXT_PROMPT.md`, "Owner answers waiting"; the digital twin bundle there comes first.

## 25 Dec 2026 (115th session): MUST VERIFY list before ordering (D-511)
- **Done:** `docs/must-verify.md`: one table per order wave, each line marked simulate, ask, measure, test or decide, with today's state and source. The owner's rule: no wave is paid until its lines are ticked. Built from the repo's audits; **nothing was simulated or measured this session**, and no BOM, CAD or config was changed.
- **Fails already on paper:** the safety circuit cannot start (1.1), no vent in the electronics bay (2.4), no V6 mould drawing and no studs or inserts in the casting (3.1, 3.2), Z plate too short for its motor mount (4.2), X home switch too late (4.6).
- **Found again:** Gemini's clash report of 18 Dec (`C:/Users/FQN/claude-antigravity/outbox/20261217235209-9d3390.json`) was never checked. Its 69-step assembly order and viewer are only in `C:/Users/FQN/.gemini/antigravity/brain/9a698444-1355-4204-b897-12fbaf9fef2c/scratch/assembly-viewer/`, not in git.
- **On this PC:** MATLAB R2026b with Simulink, Stateflow and Simscape Electrical (no Multibody, no PDE toolbox), KiCad with ngspice, Blender, cadquery, gmsh, scipy. No Docker and no WSL, so LinuxCNC cannot run here yet.
- **Way of simulating chosen (D-512; the owner left it to Claude):** four linked checks, MATLAB for the physics only, no Simscape Multibody. The owner can add MATLAB toolboxes from the university licence: PDE Toolbox is the only one wanted, for parts 3 and 4.
- **Also decided:** every fastener and hole numbered, tool and hand reach checked, covers last (D-513, D-514).
- **Two sessions from here (owner, 25 Dec), independent of each other:**

| | Task 40, simulations | Task 41, waves and phases |
|---|---|---|
| Branch | `claude/hopeful-sagan-28twty` | its own, merged here only on the owner's yes |
| Only this one edits | `linuxcnc/`, `docs/electrical.md`, new scripts, results in `docs/must-verify.md`, `.claude/NEXT_PROMPT.md`, Fusion | `docs/bom.csv` and its generated files, `docs/phase1-schedule.md`, `docs/commissioning-timeline.md`, `docs/run-up-to-order.md`, `docs/owner-todo.txt`, `docs/requirements.md` |
| D-numbers | D-515 to D-529 | D-530 to D-549 |

- **Exact next step:** task 40: `.claude/NEXT_PROMPT.md`, part 1 (electronics). Task 41: review first, then the owner's choices.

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
