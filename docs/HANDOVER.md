# Type 0 CNC: handover (2026-12-02)

**Branch:** `claude/hopeful-sagan-28twty` on `yousef-chitani/Type_0_CNC` (holds everything from `claude/charming-cori-349jm7` plus the 16 and 17 Nov LiMo sessions). Everything below is committed and pushed. Earlier work: `claude/charming-cori-349jm7`, `claude/trusting-shannon-uwrpm9`, `claude/ecstatic-ramanujan-mhh3xe`.

> **Owner: your list is `docs/owner-todo.txt`.** **Sessions: start with `.claude/NEXT_PROMPT.md` and `.claude/CODEMAP.md`, then the rules in `docs/tasks/README.md`.** The work is split into small tasks, one per session, each listing the only files to read. This handover is background.

> **Older entries and sections 1-4, 6 and 7 are in `docs/handover-archive.md`.** Read it only if a task needs the history. Keep the two newest entries here.

## 23 Dec 2026 (108th session): smaller enclosure sketched (owner's idea, not approved)
- **Idea:** electronics where the bench drawers go, pneumatics at the back of the bench by the plumbing, so a narrower bench and a low right bay. **No decision, BOM line or `Type_0_v6` change.**
- **Done:** sketch from copies of the real `Type_0_v6` bodies in a new, unsaved Fusion document. Re-make it with `tools/fusion/v6_small_enclosure_sketch.py`. Pictures: `docs/sketches/v6-small-enclosure-open.png`, `-back.png`, `-closed.png`.
- **Result:** worktop 1035 x 910 (was 1220 x 1000), **flush with the enclosure on all four sides (owner, 23 Dec: the enclosure should be flush with the table)**; bench frame 2 in from X -425, 60 back at the front, 22 forward at the back; right wall X 610 (was 795), right bay top Z 540 (was 894); 2020 extrusion 15,547 mm (was 18,124); no drawers or keyboard tray. The 27" monitor stays on the front, 104 past the right wall.
- **Checked (body intersections):** nothing new clashes, and the X motor clears the bay over 400 of Y travel. One overlap is already in `Type_0_v6`: two `Body1` bodies in the right rear bellows (about 1,050 and 770 mm3). **Not checked:** cables, hoses, cabinet cooling, door swings, the joints of the new bars, the new prices.
- **Open if approved:** reopens D-405 to D-407, D-410, D-412, D-413; the cabinet needs sealing and a vent; the valves would sit in the wet bay and need a splash guard; the hose hole planned at (545, 690) would hit the moved right apron (X 560 to 598).
- **HMI (owner, 23 Dec): needs improving, maybe a smaller touchscreen.** Three ideas drawn in chat only, nothing chosen: A sloped console inside the 265 bay (15.6" portrait touch, buttons, key shelf; recommended), B landscape pendant on an arm, C flush 10.1" panel. Sizes are nominal; no screen or keyboard picked or priced. `E03` (27" monitor, keyboard, mouse) costs nothing, so any touchscreen adds cost.
- **Console A chosen (owner, 23 Dec):** sketched with **rough** screen, keyboard, knob and hold-button sizes (owner allowed rough sizes until the real ones are in); isolator and switch plate are the real bodies. `tools/fusion/v6_small_enclosure_console.py`, run after the enclosure sketch; pictures `docs/sketches/v6-console-a-machine.png`, `-close.png`. 254 wide (P1S bed 256), sticks out 212, keyboard sloped 30 degrees. No clashes with the frame; the right door opens to 95 degrees. Price check sent to Antigravity ("CNC console touchscreen and controls: prices and sizes"; answer in its `outbox/`): then put the real sizes in.
- **Console A prices in (Antigravity, 23 Dec 2026; full answer in its `outbox/20261223123300-68171b.json`). Nothing bought, no BOM line changed.** Checked by Claude with curl: Waveshare 15.6inch HDMI LCD open frame £184.99 (amazon.co.uk/dp/B08F3D5T8F; 379.1 x 225.4 from the maker's drawing, rear ports, 12 V, Ubuntu named) and UPERFECT J12+ £119.99 (B0FXGCRQDF; 354 x 230 x 10, VESA 75, matt; Linux not named, port edges unknown). Not checked by Claude (shops rate-limited curl): Adafruit 857 keyboard £28.80 + £3.99 at The Pi Hut (220 x 118 x 16, US layout, not splash-proof), IDEC YW1B-M1E10Y hold button £10.15 + £3.99. Encoder price £1.93 each seen on Bitsbox; with 2 knobs and post £7.10. Set: £239.02 with the Waveshare, £174.02 with the UPERFECT.
- **Console sketch now** has the Waveshare and keyboard sizes, a rough mushroom e-stop top left, the isolator moved below it, knobs beside it, and the 6 mm gap closed; the hold button would use the spare hole in the red plate (fit not checked). No clashes, right door to 95 degrees. **Unknown:** screen depth, whether the Mesa can read 5 V encoders on a free input, and which LinuxCNC screen works in portrait.
- **Extrusion tidied in the sketch (owner, 23 Dec):** out go the monitor spine and top bar, the right bay's three bottom rails and front mid rail; both 2040 rails become 2020. Now 23 pieces, 15,152 mm of 2020 and no 2040 (supersedes the 15,547 above). Bay posts and panels fix to the worktop; the console moved 5 left to sit against the front post, held by two straps (sketch only, joints not designed).
- **Tool locker over the low bay (proposed 23 Dec, owner to decide):** the owner dislikes the step above the right bay. Sketched a hinged sloped lid (910 x 439, 53 degrees) and a back triangle, about 0.45 m2 more ACM, no extra extrusion; the bay roof is the locker floor. No clashes closed. Hinges, stay and latch not picked or priced. `tools/fusion/v6_small_enclosure_locker.py`; pictures `docs/sketches/v6-locker-*.png`.
- **Lift-up door (XYZ 2-OP style): looked at and dropped (owner, 23 Dec, "not worth the effort").** Keep the two swing doors. CREU has a CO2 laser (owner believes): ply and acrylic only; no ACM, polycarbonate or PVC there.
- **Fusion MCP port:** if the `Autodesk_Fusion` tools are missing, MathWorksServiceHost (MATLAB) may hold port 27182; Fusion then uses another port (56219 this time).
- **Exact next step:** the owner says yes or no to this layout before the 15 January bench order. Otherwise as the entry below.

## 17 to 18 Dec 2026 (107th session): assembly rehearsal (Task 6) and cable data from new Antigravity chats; chain chosen (D-475)
- **Done:** read Gemini's 17 Dec work in the old chat `9a698444` (scratch folder `assembly-viewer/` in that chat's brain folder: 69-step order in `steps_config.json`, mesh sweep in `verification_report.json`: PASS 9, SEATED 3, TESS 27, CAD 11, CRASH 8). Sent the 19 CAD and CRASH items to a **new** chat `f123fd52-ae22-4edd-9795-dd21c4c74058` (task `20261217235209-9d3390`): confirm each on the real B-rep in Fusion, read only, and say which are real clashes and which are bolts in undrilled holes or mesh artefacts. Nothing in the repo or `Type_0_v6` changed.
- **Found and fixed (bridge, outside the repo):** with no `--conversation`, the bridge does open a new chat, but it took the first id in agentapi's output; this brief named the old chat's id, so the bridge watched the old chat. The running task was pointed at the new chat by hand; `bridge.mjs` now ignores ids the prompt names (needs the owner to turn **Claude bridge** off and on; README updated).
- **Not yet:** Task 5 (cables) is not done, so Task 6 cannot pass and no custom part is released (plan Task 6 step 6). The sweep left out the bench, enclosure, HMI, pneumatic panel, backplate and bulkhead, servicing, tool reach and BOM counts. Gemini's findings are not checked yet.
- **Task 5 (cables), queued behind it (owner: start once the rehearsal check is done, cheapest way):** Antigravity is asked for each run's cable outside diameter and bend radius (datasheets, no estimates) and its two end points on the real bodies in Fusion, read only, as one CSV (prompt title "Task 5 cables: sizes and end points"; its answer lands in `outbox/`). Cheap plan from there: Claude puts the CSV in `docs/v6-cable-runs.csv`, writes `tools/fusion/v6_cables.py` once to sweep every run from it and print one line per run (clash, bend); routing waits for the chain STEP, hose and plug choices (owner).
- **Rehearsal answer in (18 Dec, not yet checked by Claude):** `outbox/20261217235209-9d3390.json`. Gemini calls 8 of the 19 real clashes: 9 ATC rack path and bolts, 20 Y roller front plate (fit from +Z with the ballscrew instead), 27 BK12 internals 3.5 low, 35 X BF12 riser holes 0.75 off, 39 X motor mount (known HM12 swap), 45 Z plate rail holes 5 low, 49 three M6x30 in the wrong place, 50 spindle clamp washers and grubs, 55 pulley bores 6 on 10 mm shafts. The rest are bolts in undrilled holes (EG base needs 12 stud pockets, 8 M8 inserts, 10 M4 holes; Y frame and X gantry tubes miss 30 M6 holes) or artefacts. Also 10 tight tool-reach spots. **`Type_0_v6` shows `isModified: True` on version 68: unsaved changes of unknown origin; do not save until the owner says what they are.**
- **Cable data in (18 Dec, unchecked):** `docs/v6-cable-runs.csv`: 53 runs, 40 with both ends on real bodies, 17 with a cable size; gaps listed in the schedule. **Chain chosen, D-475:** MHTNC 25 x 77 R75 on X and Y (`E14` £59.18, Wave 5 now £1,639.92, Phase 1 £5,345.36). The X axis has 101 clear (Y 689 to 790), so the 96-wide chain fits once the supports and zip-tie plates are redrawn. Python `print` from Fusion scripts came back empty while Antigravity was using Fusion; TypeScript `adsk.result` worked.
- **Exact next step:** (1) redraw the X chain supports for the MHTNC chain and sweep the loop, after the owner says what the unsaved Fusion changes are; (2) check the real clashes above in Fusion, read only, once the cable task (chat `83d1d076`) has finished with Fusion; the answer is in (`C:/Users/FQN/claude-antigravity/outbox/20261217235209-9d3390.json`, or `ask.mjs --wait 20261217235209-9d3390`); check the REAL CLASH items in Fusion, read only; then write `docs/v6-assembly-steps.md` (plan Task 6 step 1) with a failure log of checked items only.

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
