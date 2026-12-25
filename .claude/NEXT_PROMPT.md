# Next session

## Context (≤5 lines)
110th session (25 Dec 2026) read some Wave 2 prices and changed nothing else; none of the eight jobs below is finished. The orders go out 15 Jan (Wave 1, ready, D-487) and 25 Jan (Wave 2).
CAD: only `Type_0_v6.1` in Fusion (saved, project CNC mill), 11 components of plain solid copies, no timeline.
Older waiting items, dead ends and Fusion notes: `git show 09b7fff:.claude/NEXT_PROMPT.md` (search it for the item, do not read it whole).

## Do this bundle: the owner's eight jobs, in order (one job or pair per session)
- [ ] **1. Wave 2 parts list (before 25 Jan).** Read the Antigravity answer `20261225094416-27f63a` first, in its `outbox/`; do not ask again. Add one new line to `docs/bom.csv`: 13 A plug, mains flex, 24 V fuses and holders, earth wire, network cable; and the Z motor cable set (motor, encoder, 2-core for the brake). Prices already read: HANDOVER, 110th entry. Then the wave table in `docs/phase1-schedule.md`. Correct `E12`'s fixing text: it names the "2040 Top Rail Right" and "Bellows Top Track Right", gone since D-476.
- [ ] **2. LinuxCNC config.** Z `SCALE` 320 to 400; invert the four home inputs; second Y motor. LinuxCNC is not on this PC: say it is untested. `docs/linuxcnc.md`: the bench test must expect 4 mm a turn on Z.
- [ ] **3. `docs/electrical.md`** (same session as 1 if there is room). Corrections found are listed below. **Report e-stop problems, do not change them.**
- [ ] **4. Parts list clean-up.** Add missing screws, extra 6 mm collets, consumables; drop `X03` (£31.33); re-price the enclosure (`N01`, `N02`) for the smaller layout.
- [ ] **5. Cable chain model** from the seller's size table (`E14`, MHTNC 25 x 77 R75, `docs/v6-cable-schedule.md`), checked over full X travel. Fusion.
- [ ] **6. Interlock bracket and mini PC bracket** drafted in `Type_0_v6.1`, sketch to the owner. The mini PC's holes need checking when it arrives. Fusion, same session as 5.
- [ ] **7. Misleading pages:** `docs/owner-todo.txt`, `docs/phase1-schedule.md`, `docs/commissioning-timeline.md` (audit section 5, last list), then `python tools/codemap.py` and the code map's hand-written lines (it still names `Type_0_v6` as the live CAD).
- [ ] **8. Keyboard firmware:** first QMK version; cannot be tested until the board exists.

## Files to load (exact paths + line ranges)
- `.claude/CODEMAP.md:1-20` and `:301-376` only; grep its script index when you need a script.
- `docs/HANDOVER.md`: the top entry only.
- Audit `docs/pre-order-audit-2026-12-24.md`: `:64-93` for jobs 1 and 4, `:95-108` for 2 and 3, `:110-138` for 4 and 7.
- `docs/bom.csv`: single rows with Python's `csv`, never the whole file. Job 3: `docs/electrical.md` (whole, 180 lines).

## Already known (don't re-investigate)
- **Wrong in `docs/electrical.md`:** isolator is `E34`, not `E17`; 48 V supply is the S-500-48 set to 43 to 45 V (D-461), not the SDR-480-48; safety relay XPSAC5121 is gone (D-460) but still in sections 1, 4 and 7; home sensors are `E10` LJ8A3-2-Z/AY, PNP normally closed, not LJ12A3; Z is 4 mm a turn, so 400 steps/mm, not 320; `PD142` says about 10 A, the spindle is 6.0 A; the cabinet is no longer a 600 x 400 x 200 box; `E24`, `E25`, `E23` are priced. Section 6 gives Huanyang HY settings while section 2 names PC.04 and PC.05: check which drive it is against the VFD notes in `docs/v6-part-a-checks.md`.
- **E-stop problems to report, not change:** "PC alive" has no pin (audit suggests OUT3); IN3 has no contact of its own; one welded contactor reads as "power OK".
- X, Y1, Y2 kits may include 1.7 m cables, not confirmed; the Z motor is bare. All motors: 300 mm leads (Z brake motor 180), GX16 4-pin female and 15-pin DB male plugs (D-490).
- TLC-Direct works with curl by category page; StepperOnline, Toolstation, CPC and Amazon search are blocked.
- `docs/bom.csv` is CRLF; run Python with `-X utf8`; the hook runs the 5 generators after a Write or Edit, otherwise run them by hand.
- Fusion: if port 27182 is taken by the MathWorks service, Fusion answers on its own port (`http://127.0.0.1:<port>/mcp`). Run `docs/cad-check-list.md` before showing any CAD.
- `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the owner's untracked `*.step` files or `.superpowers/`.

## Done when
- Each finished job is ticked here; the 5 BOM outputs are regenerated; `python tools/codemap.py --check` passes.

## Then
Hand over (CLAUDE.md), tick TASKS.md, write the next NEXT_PROMPT.md with this template.
