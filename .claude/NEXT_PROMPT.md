# Next session

## Context (≤5 lines)
112th session (25 Dec 2026) did the owner's eight jobs; two small ends are left. Orders go out 15 Jan (Wave 1) and 25 Jan (Wave 2).
CAD: `Type_0_v6.1` in Fusion. **It has unsaved changes no session made: do not save, close or reload it until the owner says what they are.** Drafts sit in `Type_0_v6.1 cable chains DRAFT`.
Older waiting items, dead ends and Fusion notes: `git show 09b7fff:.claude/NEXT_PROMPT.md` (search it for the item, do not read it whole).

## Do this bundle: ends of the eight jobs, then the chain into the model
- [ ] **1. Z motor `M10` is out of stock** (15 Jan order). Read Antigravity's answer to "Interlock size, chain pitch, Z brake motor stock" in its `outbox/`; put the choice to the owner with links. A different motor must fit LiMo's HM10-60 and the 145 body length.
- [ ] **2. Consumables and collets.** Answer `20261225095308-66e9e9`: 4 extra 6 mm ER16 collets, threadlocker, grease, cutting fluid, antifreeze, 8 mm H7 reamer, shims, flexible 4 or 6 mm2 earth for the gantry (C42). Check each price, then `docs/bom.csv` and the wave table. Also not in any line: Z brake 2-core (C21, about 3.5 m), 48 V wiring (C11), step/dir pairs (C54).
- [ ] **3. Interlock bracket (`E15`, CZ-93B).** Needs the switch's real size: same Antigravity answer. If it is not there, ask the owner to fetch or measure it. No stand-in. It hangs under the front top rail (X -325 to 325, Y -100 to -80, Z 874 to 894).
- [ ] **4. After the owner approves the chain sketch:** set `TARGET = 'Type_0_v6.1'` in `tools/fusion/v6_cable_chain.py` and run it, hide the 10 old supports, move the X home sensor 100 left and its target to X 170, then the gantry tube's 6 holes.
- [ ] **5. Task 19, LinuxCNC:** what is left is listed in `docs/tasks/19-linuxcnc-config-after-the-bench-tests.md` (VFD driver `hy_gt_vfd`, "PC alive" output, weld check, travel limits, `VOLATILE_HOME`).

## Owner answers waiting (113th session)
- [ ] **Cable entry box** beside the Y chain approved? Then: real encoder socket (NorComp 180-M15 STEP, owner fetches it into `cad/vendor/`), `E29`, `docs/v6-cable-schedule.md`, a D-number, and the box into the model.
- [ ] **Compressor:** read the answer to "Air compressor for the spindle" in the Antigravity `outbox/`, check it by curl, offer options with links, then add a parts-list line and correct the wave totals.
- [ ] **Hose:** [8 x 12 braided PVC](https://siliconehoseuk.co.uk/products/pvc-polyester-reinforced-hose), 72 bend stated (Antigravity; curl gets 403), instead of D-495's 8 x 13? Then `S05`.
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
