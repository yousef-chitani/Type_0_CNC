# Next session
## Context (≤5 lines)
60th session completed the `Type_0_v6` compact inboard accordion-bellows enclosure (`690 × 910 × 820`, opaque white splash shields & ACP panels, clear `6 mm` PC French doors only, **D-404**), `1220 × 1220` timber bench (`X = -425..+795`, `Y = -390..+830`, straight vertical `Ø50` drain into side-accessed Euro-box sump, **D-402**), and unlinked `Electronics Stack v3` + `4 × CL57T-V41` + `Mesa 7I76EU` DIN plate mounted **on the right bench top** (`X = +585..+785`, `28.8 mm` clear of X motor, **D-403/D-405**) behind an extended `2020` **HMI console bay** carrying a 27" portrait monitor (`366×628`, `15 mm` bezel) + lower `63 A` isolator / E-stop / VFD panel (**D-406**). `Type_0_v6` is **unsaved** (owner saves). Last D-number: **D-406**.

## Do this bundle: Type_0_v6 BOM consolidation, V6 rail/screw lengths & Wave 1 order sheet
- [ ] **1. Apply any owner prices returned from `docs/price-check-task-19.md` and Dyfed Steels (`docs/supplier-messages.md §8`)** into `docs/bom.csv` (with date, VAT basis & URL).
- [ ] **2. Retire V4-only BOM lines & align V6 motion lengths:** Audit `docs/bom.csv` (`M01..M17`, `F25..F33`, `G01..G15`, `X18..X25`) against `Type_0_v6` (PrintNC 450×450 moving gantry, dual Y rails/screws, 2× `24HS40` Y + 1× `24HS40` X + 1× `24HS34` Z, `350 mm` Z `HGR15` rails, Dyfed Steels `G16` pack), mark V4-only lines `Not needed` (`0.00`), and verify exact LiMo order lengths for Wave 1 (4 Jan 2027).
- [ ] **3. Bench & EG mould cut-list export:** Update `cad/v2/bench.py` (or write a concise `docs/v6-bench-cutlist.md`) for the D-402 `1220 × 1220` bench + `12 mm` partition cut list, and refresh `docs/owner-todo.txt` & `docs/wave1-order-sheet.md` via the 5 BOM generators.

## Files to load (exact paths + line ranges)
- `.claude/CODEMAP.md`
- `docs/HANDOVER.md:9-20` — 60th session summary
- `docs/decisions.md:434-444` — D-393 to D-402 (`Type_0_v6` spec)
- `docs/bom.csv` — full BOM (163 lines)
- `docs/price-check-task-19.md` — pending live browser prices

## Already known (don't re-investigate)
- `Type_0_v6` enclosure (D-401): `2020` extrusion (`1080 W × 950 D × 820 H` outside, internal `1040 × 910 × 800`, `≥30.5 mm` clearances, `49 mm` headroom), `4 mm` clear PC side/rear panels + opaque roof (not PC), `6 mm` clear PC double French swing doors (`2 × 518 × 776`), rear bulkhead plate, `E15` interlock, `N03` LED bar.
- `Type_0_v6` bench & sump (D-402): `1220 × 1220 mm` top (`2 × 18 mm` ply from 1 sheet, `X = -470..+750`, `Y = -390..+830`, `Z = 74`, floor `Z = -711`), CNC + enclosure aligned **flush back (`Y = +830`) & flush left (`X = -470`)** (`270 mm` front ledge, `140 mm` right ledge), `Ø65` drain cutout at `(0, 660)` (`89.5 mm` clear of rear apron), sealed `12 mm` ply **straight full-width watertight cross-partition** (`Y = -100..-88`, zero pipe penetrations) separating front dry bay (`E12` D-37 cabinet + `E02` Mini-PC) from rear unified wet section (open `+X` right side for direct access, no slides: stationary `600×400×250` 3-stage Euro-box sump directly under 100% straight vertical `Ø50` drain drop + `S05` 20 L spindle bucket).
- Park Y verified in `Type_0_v6`: **D-392 `513 / 578 mm`** (`65 mm` row pitch, `168 mm` stroke, `350 mm` HGR15).
- On hold (do not reopen unasked): D-393 base mass, flood coolant vs D-37 cabinet, `CY3B10-200` slider in the chip well.
- Never save Fusion documents; the owner saves them. `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`.

## Done when
- `docs/bom.csv` cleanly reflects `Type_0_v6` (no stale V4 active lines), all 5 BOM generators pass, `docs/wave1-order-sheet.md` & `docs/owner-todo.txt` refreshed, `python tools/codemap.py --check` prints "up to date".

## Then
Hand over (`CLAUDE.md`), tick `TASKS.md`, write the next `.claude/NEXT_PROMPT.md` with the template at the bottom of `.claude/TASKS.md`.
