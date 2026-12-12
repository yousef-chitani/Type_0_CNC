# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 12 Dec 2026 (88th session): coolant collar modelled, tub spaced off the frame, extensions out
- **Done, collar (D-434; plan Task 2 steps 4 and 4a):** in `Type_0_v6`, component `V6 KSS 80mm Coolant Ring (D-400)`, made by `tools/fusion/v6_coolant_collar.py` (its `run()` is the read-only check). Three old bosses off; collar to 2 above the nose; 6 straight 2.5 jets at 50°, 130°, 215°, 250°, 290°, 325° (0° = +X, 90° = rear), aimed 54 and 68 below the nose in turn; 1.0 off the top under the tram plate. Pictures: `docs/sketches/v6-coolant-collar-below.png`, `-section.png` (cut through the 50° jet), `-under.png`. Owner asked if the jets cross the spindle: re-measured, 0 overlap, they start at radius 41 and pass the nose by 1.6 to 2.05; the first section picture was misleading. **Accepted by the owner (D-443): tuned in PETG from January, when the fittings are bought. Nothing exported yet.**
- **Differs from D-434's "radius ≤ 43":** beside the Ø80 body that leaves a 2.75 wall, too thin for a channel. So 4 down pipes (Ø6 bore) and 2 jet bosses stand out to radius 51, where the rack is free (nothing past 43 towards the rear). Nearest neighbouring holder 2.22; curtain strip 2.6 when a rear tool is out (0.6 at 2 mm over-travel).
- **Corrected in the session:** the first collar (commit `8383248`) had a jet boss at 90° that hit the curtain strip and cover between 25 and 50 up at the rear 7; the check only tested 0 and 60 up. It now tests every 10 up, also rising off a tool left in its fork. The first collar fails it, the present one passes.
- **Result: 14 of 14 pockets pass**, with the Ø22 nut on every holder, **but without the inlet fitting and hose** (no STEP or drawing in the repo; asked the owner). The fitting may be at most 15.0 across its corners under the spindle clamp, or the inlet must move. Jet check all PASS.
- **Done, tub (plan Task 1 steps 3 to 5; D-433, D-441):** `tools/fusion/v6_tub_spacers.py` (run once, do not run again). Panels 5 thick at X ±316.8 to ±321.8, 16 washer spacers, cover 633.6 wide with flanges to Z 207 and side bolts at Z 215, both extensions removed, bellows and cheeks meet at Z 270, curtain 627 wide (was 628, it touched the cover's bends by 0.2; the owner's OK is asked). `check_gantry()` all PASS: sideplates 3.20, X rail and block 10.52.
- **Money (after the 87th session):** `E34` priced £22.98, the unbranded isolator (D-442, owner). Phase 1 **£4,927.35**, Phase 1+2 **£5,688.68** (£188.68 over £5,500); unpriced: `M17`, `M18`, `E32`. These replace the totals in the 87th entry. Next free D-number: D-444.
- **Fusion:** the owner saved version 62 (front stops). **Everything above is saved as version 63 (owner, 12 Dec).** Timeline 2308 items, 99 not healthy, as before.
- **Found, not fixed:** (1) the curtain DXFs (`cad/v6/jlc-step/curtain-dxf/`) are still 628 wide, the model is 627; (2) the Y belt cover lids reach 0.2 into the plane of the front bellows (X ±324.8, Z 270 to 283); (3) the tub sides are now 3.2 inside the cheeks, so the corner joints at Y 0 and Y 710 have a 3.2 step to seal; (4) the right rear bellows already cut the X chain's fixed-end support (214 and 539 mm³), before this session; (5) flow: the pump lifts 3 m at most and the hose is 8 mm, so measure the flow in the PETG test before trusting the jet aim.
- **Left:** PETG print file of the collar; fitting and hose (January), then step 5 again; step 4b PETG test; step 6 exports (collar, mounts, top cover, curtain DXFs) and `S10`/`S11`; Task 4 steps 2, 3, 6 to 8.
- **Exact next step:** `.claude/NEXT_PROMPT.md`.

## 12 Dec 2026 (87th session): live fastener prices, front stops shortened, tool-change check
- **Done, BOM (plan Task 4 steps 4 and 5):** `X20` is **M5 x 20** (model: 44 screws, 10.5 mm below the rail base, through the whole 6 and 8 mm walls). Westfield by curl: `X18` £27.81 (with the 16 tub washers of D-433), `X20` £5.68, `X21` **£50.32** (was £18.75: the old price left out the 132 roller screws). `T18` £82.58 (B&Q + Amazon by curl; was an estimate of £68.00). `E32`, `E34` blanked: the exact parts are at RS, which blocks curl. `E33` keeps its estimate until Phil (Express) replies; no reply on 12 Dec. Phase 1 **£4,904.37**, Phase 1+2 **£5,665.70** (£165.70 over £5,500), with `M17`, `M18`, `E32`, `E34` unpriced.
- **Done, model (plan Task 2 steps 1 to 3):** `check_tool_change()` in `tools/fusion/v6_atc_change_check.py`, seen failing (rear exit Y 442.2). Then the front stops were cut from Y 344 to 339 (D-435; feature "D-435 front stop recess"). Now: stroke 155.3, **front 7 pass**, rear exit Y 437.2, cylinder slider 19.7 short of its nut. **Rear 7 still fail, only on the coolant ring.**
- **New finding:** the plan's recess (Z 140 to 164, X 193 to 227) was too small: the rack sheet's bottom flange (Z 164 to 167, X to 229) would hit the mounts by 2.3 mm. Cut X 191 to 231, Z 140 to 168 instead; the cylinder nut seat is untouched.
- **Fusion:** the owner saved version 61 (fittings hidden, lid text removed). **The front stop recess is NOT saved.** Timeline 2235 items, still 99 not healthy.
- **Owner to decide:** (1) isolator: decided, D-442 (see the 88th entry); (2) three `X21` screws not sold in 12.9 zinc at Westfield (see its note).
- **After the session:** **D-441**: both splash extensions dropped, bellows from Z 270 (not modelled yet). Email to Wafer (pull stud, nose-to-flange gap) **sent 12 Dec, reply awaited**. Owner quotes `M17`/`M18` on Monday 14 Dec 2026.
- **Left:** collar (Task 2 steps 4 to 6), Task 1 steps 3 to 6, Task 4 steps 2, 3, 6 to 8.
- **Exact next step:** `.claude/NEXT_PROMPT.md`: model the coolant collar, run the check, show the owner before any export.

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
