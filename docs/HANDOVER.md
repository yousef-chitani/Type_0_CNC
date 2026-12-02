# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 2 Dec 2026 (64th session): `Type_0_v6` D-413 sealed upper electronics bay, hybrid bulkhead connectors, square standoffs & split right doors
- **State at start:** `Type_0_v6` open (D-412); owner shared Discord feedback on coolant aerosol/chip ingress past the right bellows and bench-testing modularity while keeping a monolithic machine.
- **Decided (owner, live Fusion):** **D-413** seals the upper electronics bay (`Z = 528..886`) from the lower mechanical/pneumatic bay (`Z = 74..520`) via an upgraded vertical **`2040 Vendor L870`** `Bellows Top Track Right` (`Z = 520..560`), matching outer `2020` bulkhead rail (`X = 775..795, Z = 520..540`), `4 mm` ACP sealed floor (`Z = 528..532`), and a removable bolted **`820 × 170 × 3 mm` Alu hybrid connector sub-plate** (`X = 575..745`) carrying **16 real vendor STEP connectors & 14 mating plugs** (`Zone 3`: `4 × DT04-4P` steppers, `6 × DT04-6P` encoders/HMI/spare, `1 × DT04-08PA` solenoids/brake, `1 × DT04-12PA` limits/probe/interlock, `1 × Neutrik NAHDMI` [wireless dongle, no USB cutout]; `Zone 2`: `2 × Neutrik PowerCON True1` mains IN / pump OUT; `Zone 1`: `1 × M20 × 1.5` 360° EMC brass gland [RS-485 stays internal]); replaces the 8 protruding backplate ears with **8 compact `16 × 16 × 20 mm` square standoffs** (`Z = 550` & `Z = 864`) on an `820 × 330 mm` plate; moves `E02 Mini-PC` up into the sealed bay (`Z = 570..770`); centers rear `120 mm` fan + PETG louvre + `Ø116 mm` rear ACP bore at `(X = 560, Z = 707)` with a solid front wall behind the 27" monitor; and splits the right service door into **`Door - Upper Electronics Bay (Right)`** (`Z = 542..872`, hinges `Z = 600 & 815`) and **`Door - Lower Mechanical Bay (Right)`** (`Z = 96..518`, hinges `Z = 220 & 484`), both with working `0..115°` outward revolute joints.
- **Done (Fusion, NOT saved — owner saves):** Built and iterated sealed upper bay, slide-out & 19" `3U+4U` rack concepts in `Untitled`, then integrated **D-413** cleanly into live **`Type_0_v6`** (all clearances verified: `18.8 mm` clear of inline X-motor `X ≤ 556.2`, `11.2 mm` clear above `AW20-02BG-D` FRL, zero floor penetration, old static right-door/hinge bodies in `V6 Enclosure Finish Panels` removed).
- **Done (vendor CAD, sketches & docs):** Archived 12 real vendor STEP files (`deutsch_dt04_{4p,6p,08pa,12pa}_l012.step`, `deutsch_dt06_{4s,6s,08sa,12s}.step`, `neutrik_nahdmi.step`, `neutrik_nac3fpx_1.step`, `neutrik_nac3mx_w_top.step`, `emc_gland_m20x1.5.step`) + `neutrik_nahdmi_d_series.jpg` in `cad/vendor/`; generated 3 concept sketches (`v6_sealed_upper_bay_hybrid`, `v6_slideout_options`, `v6_rack_mount_3u4u`) in `docs/sketches/`; logged **D-413** in `docs/decisions.md`; ran `tools/codemap.py`.
- **Left:** Owner saves `Type_0_v6`; add D-413 bulkhead connectors (Deutsch DT, PowerCON True1 `NAC3MPX-TOP`/`NAC3FPX-TOP`, `NAHDMI`, `M20` EMC gland, extra `2040`/`2020` rail & `1` extra hinge) to `docs/bom.csv` during the next BOM pass; plus existing Wave 1 bundle (`.claude/NEXT_PROMPT.md`).
- **Next step:** Owner saves `Type_0_v6`; then `.claude/NEXT_PROMPT.md`.

## 30 Nov 2026 (63rd session): LinkedIn post and screenshots
- **Done:** 6 screenshots of live `Type_0_v6` in `docs/img/linkedin/` (2400 × 1800) and a draft post in `docs/linkedin-post.md`. Component visibility was switched for the shots and restored (checked: all light bulbs as before, timeline 2084); camera restored. Not saved. No design change, no new D-number.
- **Then (owner asked):** `README.md` and `docs/requirements.md` rewritten for V6 (read-only model check of rails, blocks, screws, beam). No decision made; 7 conflicts are listed under "Not settled for V6" in `docs/requirements.md`.
- **LinkedIn draft:** owner edited it, polished and saved in `docs/linkedin-post.md`.
- **Left:** owner posts it, and settles items 1 (screw lead) and 2 (HGW20CC or HGH20CA) before the wave 1 LiMo order on 4 Jan 2027.
- **Next step:** unchanged, `.claude/NEXT_PROMPT.md`.

## 5. Owner's rules
- **Use the Q&A tool heavily** before decisions. Ask, don't assume. The owner pushes back on design details: take it seriously and check mouldability and casting orientation (e.g. D-113).
- **Only prices confirmed from a live page** (or given by the owner), with the date. Never estimate prices.
- **No eBay.** Few vendors; prefer B&Q / Screwfix (local), then RS. Flag swaps costing > 10% or £5 more.
- Supplier sites block this cloud session. Prices and vendor CAD come from the owner's **local browser session** via task files (`docs/price-check-task-N.md`, `docs/cad-download-task.md`). The owner logs in themselves; the session never handles credentials.
- **Cast, not welded.** Keep the frame in carriable pieces.
- Write plainly; record every decision in `docs/decisions.md` with a D-number (last: **D-373**).
- Design small low-load parts for printing (PETG) rather than buying (D-100, D-101).
- The owner uses **Fusion 360**; deliver CAD as STEP with named components.

## 8. Key files
| File | What |
|---|---|
| `docs/assembly.md`, `cad/v2/assembly.py`, `cad/v2/out/assembly/` | **Old** CadQuery assembly of the fixed-gantry design: superseded by the Fusion 360 models (D-137, D-183); **the live CAD is `Type_0_v5`** (V5, D-338 on; `docs/v5-model.md`). `cad/v2/out/assembly/cast_in_features.md` has a section for the old EG tub |
| `cad/vendor/` | Manufacturer STEP files (and the Z motor PDF) used by the assembly |
| `docs/decisions.md` | Decision log D-01 … D-373 |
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
- **Fusion 360 MCP:** configured in Antigravity via plugin `fusion-mcp` (`http://127.0.0.1:27182/mcp`). `Type_0_v5` is the live V5 design (`Type_0_v4` is frozen); do not save Fusion documents unless asked by the owner.
- **CadQuery** isn't preinstalled in the cloud container: `pip install cadquery` (about 1 minute). `python cad/v2/assembly.py` takes about 2–3 minutes (vendor STEP import + clash check at 3 positions); `--envelopes` skips the vendor models.
- After changing the assembly, also run `cad/v2/enclosure.py`, `cad/v2/bench.py` and `cad/v2/base_cores_sketch.py` (they read `cad/v2/out/assembly/assembly_data.json` or the assembly numbers), and regenerate `cast_in_features.md` from the `features` list in `assembly_data.json` (one table per casting; no script in the repo).
- **Views:** `python cad/v2/render_views.py` re-renders the PNG views in `cad/v2/out/assembly/` (about 3 minutes; run it after `assembly.py`).
- **Rendering:** the CadQuery SVG exporter gives rotated views; use the matplotlib tessellation render instead. To view SVG drawings, screenshot them with Playwright (preinstalled).
- `docs/bom.csv` uses **CRLF** line endings and CSV-escaped quotes (`""`): keep both when editing.
- LinuxCNC can be tested in a Debian 12 Docker container (2.9.10 from linuxcnc.org); see `docs/linuxcnc.md` section 4.
