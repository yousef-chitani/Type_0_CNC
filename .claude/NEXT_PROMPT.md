# Next session
## Context (≤5 lines)
61st session finished the `1220 × 1000 mm` bench & flush `1220 × 910 × 820` enclosure with real vendor `2020` extrusions, `38 × 30` hinges & 3 working door revolute joints (**D-407/D-408**), rebuilt the electronics cabinet to strict 3-zone isolation with real vendor DIN STEP parts (`E06` `XPSAC5121` updated to owner-confirmed **`£98.99`**, `E23` Phoenix, `3 × 18 mm` MCBs, **D-409**), mounted a zero-stand-in `320 × 320` SMC pneumatic panel (`7` official SMC STEP files) flush inside `ACP HMI Bay Rear Panel (4mm)` (**D-410**), and built a standalone zero-stand-in **`820 × 310 × 2 mm` open-backplate 3-zone electronics assembly** (in `Untitled`, with internal rear `120 mm` exhaust fan + vertical `2040` `Top Rail Right` detail, **D-411**). Both `Type_0_v6` and `Untitled` are **unsaved** (owner saves). Last D-number: **D-411**.

## Do this bundle: Finalize open-backplate choice + Type_0_v6 BOM consolidation & Wave 1 order sheet
- [ ] **1. Confirm electronics architecture (`D-409` `500 × 500` box vs `D-411` `820 × 310` open backplate):** If owner chooses `D-411`, swap `Top Rail Right` in `Type_0_v6` to vertical `2040 × 870` (`Z = 854..894`), trim `ACP Upper Side Right` to `Z = 540..854`, and mount the `820 × 310` open backplate + internal rear `120 mm` fan into `Type_0_v6` (replacing the `500 × 500` steel box).
- [ ] **2. Sync `docs/phase1-schedule.md` Wave 1 total (`£1,982.05 → £1,996.65`) & apply any owner prices** returned from `docs/price-check-task-19.md` and Dyfed Steels (`docs/supplier-messages.md §8`) into `docs/bom.csv` (with date, VAT basis & URL).
- [ ] **3. Retire V4-only BOM lines & align V6 motion lengths:** Audit `docs/bom.csv` (`M01..M17`, `F25..F33`, `G01..G15`, `X18..X25`, plus pneumatics `P01..P06` for `AFM20` coalescer / `AR20` `1.0 bar` air-seal regulator / `VHS20` shutoff if adopted) against `Type_0_v6`, mark V4-only lines `Not needed` (`0.00`), and verify exact LiMo order lengths for Wave 1 (4 Jan 2027).
- [ ] **4. Bench & EG mould cut-list export:** Write `docs/v6-bench-cutlist.md` for the D-408 `1220 × 1000` bench + keyboard tray + partition, and refresh `docs/owner-todo.txt` & `docs/wave1-order-sheet.md` via the 5 BOM generators.

## Files to load (exact paths + line ranges)
- `.claude/CODEMAP.md`
- `docs/HANDOVER.md:9-24` — 61st & 60th session summaries
- `docs/decisions.md:440-455` — D-405 to D-411 (`Type_0_v6` enclosure, electronics & pneumatics)
- `docs/bom.csv` — full BOM (`Phase 1 £4,401.21`, `Wave 1 £1,996.65`)
- `docs/price-check-task-19.md` — pending live browser prices

## Already known (don't re-investigate)
- `Type_0_v6` bench & enclosure (D-404..D-408): `1220 × 1000` bench (`X = -425..+795, Y = -170..+830, Z = 74`), flush `1220 × 910 × 820` `2020` + white ACP enclosure with `6 mm` clear PC French doors, 4× accordion bellows, 27" portrait monitor, real `RS PRO 63 A` isolator & `Switch Plate`, 6 front drawers + slide-out keyboard tray, rotated `400 × 600 × 250` Euro-box sump under straight `Ø50` drain at `(0, 660)`.
- Pneumatics (D-410): `320 × 320` SMC panel flush inside `ACP HMI Bay Rear Panel (4mm)` (`Y = 794..798, Z = 200..520`); `Mesa 7I76EU` `TB6` drives all 5 coils directly (`≤167 mA` vs `300 mA`, `1N4007` flyback diodes, no relays); needs both `AW20` (`6.0 bar`) and `AR20` (`1.0 bar` bearing air-seal).
- Open-backplate mounting (D-411): vertical `2040 × 870` `Top Rail Right` (`Z = 854..894`) gives open lower `+X` T-slot (`Z = 864`) matching `Bellows Top Track Right` (`Z = 530`) with `20 mm` spacers — zero roof cutouts, zero ACP holes.
- On hold (do not reopen unasked): D-393 base mass, `CY3B10-200` slider in the chip well.
- Never save Fusion documents; the owner saves them. No stand-ins for real parts. `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the 2 untracked owner `*.step` files.

## Done when
- `Type_0_v6` electronics architecture finalized, `docs/bom.csv` cleanly reflects `Type_0_v6`, all 5 BOM generators pass with matching `phase1-schedule.md` Wave 1 total, `python tools/codemap.py --check` prints "up to date".

## Then
Hand over (`CLAUDE.md`), tick `TASKS.md`, write the next `.claude/NEXT_PROMPT.md` with the template at the bottom of `.claude/TASKS.md`.
