# Next session

## Context (≤5 lines)
112th session (25 Dec 2026) did the owner's eight jobs; two small ends are left. Each wave has a whole order week (D-506): Wave 1 18 to 24 Jan, Wave 2 25 to 31 Jan.
CAD: `Type_0_v6.1` in Fusion. Saved: the unsaved changes were the owner's (version 8); version 9 adds the cable entry box, version 10 the cable chains (D-503), versions 13 and 14 one simple cable hood with 15 cable run sections in place of the box (D-507).
Older waiting items, dead ends and Fusion notes: `git show 09b7fff:.claude/NEXT_PROMPT.md` (search it for the item, do not read it whole).

## Do this bundle: ends of the eight jobs
- [ ] **1. Z motor `M10` is out of stock** (Wave 1). Owner, 25 Dec: keep it and `E05` as they are and look again close to ordering. If it is not back by the week of 18 Jan: `24E1KBK20-30` fits (`docs/v6-part-a-checks.md`, "In stock instead"). **Also:** UK import VAT on the German order (`M09`, `M14`, `E36`) is in no total: about £54.
- [ ] **2. Consumables and collets: done 25 Dec (D-502), five things left to price.** Not in any line: shim stock, 7.8 mm drill (before the reamer `X28`), Z brake 2-core (C21, about 3.5 m), 48 V wiring (C11), step/dir pairs (C54).
- [ ] **3. Interlock bracket (`E15`, CZ-93B).** Antigravity found sizes only on a reseller's drawing that is not CNTD's own (31 x 92.5 x 31.5, 2 x M4 on 20). CNTD's own PDF is linked on https://www.cntd.com/limit-switch/safety-door-switch/cz-93-series/cz-93cpm , not opened yet: ask the owner before downloading it. No stand-in. It hangs under the front top rail (X -325 to 325, Y -100 to -80, Z 874 to 894).
- [x] **4. Cable chains in the model (D-503, version 10).** Left for when the real chain arrives: measure pitch and end connectors, add the connector holes to the 8 supports in `tools/fusion/v6_cable_chain.py`, then export and print them.
- [ ] **5. Task 19, LinuxCNC:** what is left is listed in `docs/tasks/19-linuxcnc-config-after-the-bench-tests.md` (VFD driver `hy_gt_vfd`, "PC alive" output, weld check, travel limits, `VOLATILE_HOME`).

## Owner answers waiting (113th session)
- [ ] **Smaller coolant tank:** yes or no to a 20 L bucket for about £44 instead of £111.40 (`docs/v6-part-a-checks.md`, "Smaller coolant tank"). On yes: change `S10`, the sump in the model, D-397 and D-400.
- [ ] **Cable entry hood (D-507):** in the model, STL made. Owner to say yes. On yes: `docs/bom.csv`: drop `E29` (£28.12) and the PowerCON set (£32.89 of `E28`), add the X motor's 2.7 m cable set (£14.39, with `E36`), price the 25 conduit; cut the two 25 holes in the lower front side panels in the model; mark D-507 as approved; re-order the cables ("What one hood loses"). All in `docs/v6-cable-schedule.md`, "Entry of all the cables".
- [ ] **Compressor (D-505):** `P07`, £361.87 budget line in Wave 5. Owner asks Jianken the air seal flow (`docs/owner-todo.txt`); then choose the model and correct `P07` and the totals.
- [ ] **JLCCNC $2 special:** read the prices in JLCONE; never press Submit Order.

## Files to load (exact paths + line ranges)
- `.claude/CODEMAP.md:1-20`; `docs/HANDOVER.md`: the top entry only.
- `docs/bom.csv`: single rows with Python's `csv`, never the whole file.
- `docs/v6-cable-schedule.md`: search "Chain drawn and checked".

## Already known (don't re-investigate)
- Fusion's own connection when the MathWorks service holds port 27182: find the port with `Get-NetTCPConnection -State Listen` for the Fusion360 process, then POST to `http://127.0.0.1:<port>/mcp` (57921 on 25 Dec). Big sweeps in Fusion block it for minutes: export bounding boxes once and calculate outside (`tools/v6_chain_clearance.py`).
- Works with curl: TLC-Direct, stepperonline.co.uk, Westfield Fasteners' price calculator, Motedis, MDP Supplies, Amazon `/dp/` pages. Blocked: omc-stepperonline.com, Toolstation, CPC, RS, Amazon search.
- `docs/bom.csv` is CRLF; run Python with `-X utf8`; after a script edit run the 5 generators by hand.
- `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the owner's untracked `*.step` files or `.superpowers/`.

## Done when
- The finished items are ticked here; the 5 BOM outputs are regenerated; `python tools/codemap.py --check` passes.

## Then
Hand over (CLAUDE.md), tick TASKS.md, write the next NEXT_PROMPT.md with this template.
