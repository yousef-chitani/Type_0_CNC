# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 25 Dec 2026 (110th session): the owner's eight jobs, only prices read
- **The owner's list, in order of importance:** `.claude/NEXT_PROMPT.md`. **None of the eight jobs is finished**; no BOM line, CAD, LinuxCNC file or guide was changed. Stopped at about 194k tokens, late against the 130k rule: reading the start-up files whole took most of it.
- **Wave 2 prices read by curl, 25 Dec, inc VAT, TLC-Direct (not in the BOM yet):** 3-core 1.5 mm2 H07RN-F flex £1.94 a metre (`/Products/CAHO7RNF1dot5slash3.html`); Masterplug heavy duty 13 A plug, TL RPT13W, £2.04 (fuse not confirmed; `/Main_Index/Wiring_Accessories_Menu_Index/Plugs_Tops/index.html`); Cat5e lead 2 m £1.38, 3 m £1.50 (`/Products/CX302R.html`, `CX303R.html`); green-yellow 4 mm2 6491X £0.72 a metre, 6 mm2 £1.03, cut to length (`/Main_Index/Cable_Index/Singles_2/index.html`, `Singles_1`). `E31` comes from the same shop, so one basket. **Not seen:** TLC's delivery charge (its page fills in by script).
- **Still to find:** a flexible earth for the gantry (run C42; 6491X is not flexible, and TLC's tri-rated page shows 100 m reels only), DIN fuse terminals and 2 A fuses, the Z motor cable set, the colour of `E13`'s mains wire. Runs C11 (48 V) and C54 (step/dir twisted pairs) are in no BOM line either.
- **Blocked to curl:** StepperOnline, Toolstation, CPC, Amazon search. Sent to Antigravity as task `20261225094416-27f63a` (motor cables, fuse terminals, plug and flex); it was queued behind another session's task. Answer: `C:/Users/FQN/claude-antigravity/outbox/20261225094416-27f63a.json`.
- **Exact next step:** `.claude/NEXT_PROMPT.md`, job 1.

## 24 Dec 2026 (109th session): pre-order audit
- **Done:** agents checked every area, and others tried to disprove each finding: 110 findings, 69 upheld, 39 corrected, 1 rejected, 1 unproven. Report: **`docs/pre-order-audit-2026-12-24.md`**. The audit itself changed no BOM, CAD, decision or order.
- **Worst:** Wave 1: `T03` needs 7 lengths, the bench partition is 76 short (sump open to the 230 V bay), `T18` still buys drawers. Wave 4: Z screw 300 too short (order 350), 650 rails do not fit (order 625), X screw 742.5. LinuxCNC: Home All would drive Z down; Z scale must be 400. Phase 1 has no air for the spindle.
- **Limits:** Fusion not connected, geometry from the 11 Dec export; lengths marked [F] in the report need one live measurement each. LinuxCNC not run, prices not checked.
- **Backup before the audit:** git tag `backup-2026-12-24-pre-audit`; folder copy and bundle in `C:/Users/FQN/Backups/Type_0_CNC-2026-12-24`. Fusion is not in it. Working files: `.superpowers/audit/` (this PC only, do not commit).
- **Then (Fusion open):** all six [F] points measured in `Type_0_v6` v69 and tested solid against solid; all stand. `M01`, `M02` to 625, `M05` X 742.5 and Z 350 (+£3.41; Wave 4 £816.94), D-485. The model still shows the old screw lengths. Rails and screws are in the same place in the latest layout, checked there too. Bench cut list rewritten, partition 985 wide in `v6_bench_doors.py` (not run).
- **Wave 1 corrected (D-487):** £1,177.03, 31 lines (`E05` in one basket with `M10`, D-488); Wave 2 £471.68; Wave 3 £618.89 with the plate as `G17`; £232 of the January £2,500 left. Nuts, 6 x 150 screws and stripwood prices re-read by curl; **`T18` hinge price (£4.99) not confirmed**, `T03`, `T05`, `T06`, `T13` prices are of 8 Nov (B&Q and Screwfix blocked checks).
- **Fusion link:** MathWorksServiceHost held port 27182; its login start is now off. Fusion answered on its own port (`http://127.0.0.1:<port>/mcp`).
- **CAD to use (owner, 24 Dec): only the latest assembly, `Type_0_v6.1` (v7, project CNC mill; renamed from `Type_0 new layout 2026-12-24`, D-488), not `Type_0_v6`.** It is the adopted 23 Dec layout: plain solid copies in 11 components, no timeline, so scripts that look for `Type_0_v6` component names (`check_gantry()`, tool change) do not run on it.
- **Y screws 725, risers 47.15 long (D-486):** done in the latest layout, saved as v2 (`tools/fusion/v6_y_riser_back.py`; the owner had unsaved edits open, saved with it). No new overlaps; STEP built separately and identical in volume, faces and holes. X: order 742.5, no design change. `v6_fasteners.py` still has the old riser screw positions, and the X and Z screws and the X motor mount in the model are still the old ones.
- **Roof middle bar removed (D-488):** one sheet 650 x 870; light raised 8 to sit on it. 2020 goes from 15,152 to 14,282 mm. The interlock now touches only the edge of the front rail: it needs a small bracket. `N01`, `N02` still price the old enclosure.
- **LiMo's BK12 file fetched (`cad/vendor/limo_bk12.step`):** same block, holes and screw seat as ours, so D-486 stands. Its front collar is 4 longer, so the lock nut sits further into the Y belt plate: the slot needs the audit's wider size (MOTION-5).
- **25 January order corrected (D-489):** `E30`, `E33` dropped; `E28`, `E29`, `E25` held in Wave 3. Checked in v6.1: no cable entry is drawn at all.
- **Real Z motor and LiMo HM10-60 in v6.1 (D-490):** no clashes; motor top at Z 825, 45 under the roof light. Screw redrawn 350 to LiMo's end drawing and lowered 3.5 onto the bearing (Z 293.5 to 643.5). Coupling D25L35 drawn from the maker's table (LiMo has no CAD): the D25L30 model with each hub 2.5 longer; grip about 10 of 11.75 on each shaft (D-492).
- **Motor connectors:** all four motors have GX16 4-pin female and DB15 male; `E29` was picked as GX20-4 and GX16-6, which do not mate. Whether the X and Y kits include extension cables is not confirmed (StepperOnline's page blocks curl).
- **Z plate:** only the lower of the HM10-60's two bolt rows lands on it; needs about 40 more height or another fixing before `M12` is ordered. The printed bracket on the upper row's right hole is 1.5 shorter in the model; reprint file not changed. Picture: `docs/sketches/v6-z-mount-bolts.png`: the upper row is 26 above the plate's top edge.
- **Cable entry (D-492): socket types decided, not drawn.** Needs from the owner: STEP or drawing of a GX16 4-pin male panel socket and a 15-pin DB (3 row) female panel socket, into `cad/vendor/`. Proposed place, not approved: plate in the bench top in the front right bay, X 410 to 565, Y -10 to 120, sockets facing up; no body there in v6.1 at the bench top (nearest above: a part at Z 120). With power on, the GX16 pins on an unplugged socket are live at the drive's voltage.
- **Mini PC bought (D-491) and in v6.1 (v6):** Intel NUC8i3BEK, £40, real case (13 outer solids of Intel's model) on the back of the arm plate, feet on the ply, centre X 445, Z 408, no clashes. Not modelled: its bracket, power brick and cables. RAM and SSD to buy before LinuxCNC goes on it (from 25 Jan).
- **Left:** the rest of the audit's Wave 2 rows; cable entry (plugs or glands); audit questions 3, 4 and 6 to 9; riser re-quote and belt plate slot before 26 Apr; interlock bracket.
- **Exact next step:** `.claude/NEXT_PROMPT.md`, item 00.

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
