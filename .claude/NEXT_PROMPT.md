# Next session

## Context (≤5 lines)
112th session (25 Dec 2026) did the owner's eight jobs; two small ends are left. Orders go out 15 Jan (Wave 1) and 25 Jan (Wave 2).
CAD: `Type_0_v6.1` in Fusion. Saved: the unsaved changes were the owner's (version 8); version 9 adds the cable entry box, version 10 the cable chains (D-503), versions 11 and 12 the cable box as a grommet (D-504).
Older waiting items, dead ends and Fusion notes: `git show 09b7fff:.claude/NEXT_PROMPT.md` (search it for the item, do not read it whole).

## Do this bundle: ends of the eight jobs
- [ ] **1. Z motor `M10` is out of stock** (15 Jan order). **A drop-in one is in stock: `24E1KBK20-30`** (`docs/v6-part-a-checks.md`, "In stock instead"). The owner was asked on 25 Dec: Germany (1 left, with `M09`, then `E05` from the UK) or China (11). On the answer: change `M10`, `E05`, D-41, D-488 and the wave totals. **Also:** UK import VAT on the German order (`M09`, `M14`, `E36`) is in no total: about £54.
- [ ] **2. Consumables and collets: done 25 Dec (D-502), five things left to price.** Not in any line: shim stock, 7.8 mm drill (before the reamer `X28`), Z brake 2-core (C21, about 3.5 m), 48 V wiring (C11), step/dir pairs (C54).
- [ ] **3. Interlock bracket (`E15`, CZ-93B).** Antigravity found sizes only on a reseller's drawing that is not CNTD's own (31 x 92.5 x 31.5, 2 x M4 on 20). CNTD's own PDF is linked on https://www.cntd.com/limit-switch/safety-door-switch/cz-93-series/cz-93cpm , not opened yet: ask the owner before downloading it. No stand-in. It hangs under the front top rail (X -325 to 325, Y -100 to -80, Z 874 to 894).
- [x] **4. Cable chains in the model (D-503, version 10).** Left for when the real chain arrives: measure pitch and end connectors, add the connector holes to the 8 supports in `tools/fusion/v6_cable_chain.py`, then export and print them.
- [ ] **5. Task 19, LinuxCNC:** what is left is listed in `docs/tasks/19-linuxcnc-config-after-the-bench-tests.md` (VFD driver `hy_gt_vfd`, "PC alive" output, weld check, travel limits, `VOLATILE_HOME`).

## Owner answers waiting (113th session)
- [ ] **Smaller coolant tank:** yes or no to a 20 L bucket for about £44 instead of £111.40 (`docs/v6-part-a-checks.md`, "Smaller coolant tank"). On yes: change `S10`, the sump in the model, D-397 and D-400. Then read "SLA quote for coolant collar" in the Antigravity `outbox/`.
- [ ] **Cable entry:** box, now also the grommet of its hole, in the model and STL files made (D-500, D-504). Owner to say yes to it. Owner to answer the proposal for the other cables (`docs/v6-cable-schedule.md`, "Entry of the other cables"); then `E28`, `E29`, `E32`, `S10` from the "Parts found" table below it.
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
