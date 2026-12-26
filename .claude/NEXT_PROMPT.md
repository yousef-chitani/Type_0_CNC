# Next session

## Context (≤5 lines)
121st session (26 Dec 2026): the hole fixes for `Type_0_v6.1` are scripted, **not in the model** (Fusion crashed before a save). Before that: safety fixes in (D-515 to D-517), every screw numbered and checked (D-518), `hm2.hal` put right (D-519). Each wave has a whole order week (D-506): Wave 1 18 to 24 Jan, Wave 2 25 to 31 Jan.
CAD: `Type_0_v6.1` in Fusion. Saved: the unsaved changes were the owner's (version 8); version 9 adds the cable entry box, version 10 the cable chains (D-503), versions 13 to 19 one simple hood for signal, separate power routes, long runs in slotted trunking and the cable holes cut (D-507, D-508, D-510); 20 is the same, only the view saved. Version 21: trunking at the real size from the maker's data sheet, the piece under the Y chain 37.5 x 25; 22 is the same, only the view saved. **Version 23: 311 screws put back in (D-518).**
Older waiting items, dead ends and Fusion notes: `git show 09b7fff:.claude/NEXT_PROMPT.md` (search it for the item, do not read it whole).

## Do this bundle first: digital twin (D-511, task 40)
**Part 1 (electronics) is done; two choices wait for the owner.** Results: top of `docs/superpowers/specs/2026-12-25-digital-twin-part1-electronics-design.md`; checks in `tools/twin/`.
How: one export of `Type_0_v6.1` feeds four separate checks; each prints pass or fail against the line numbers of `docs/must-verify.md`. The real LinuxCNC setup drives the 3D machine. Not one big Simulink model, no Simscape Multibody. MATLAB does the physics, run without its window. **Never call `matlab -batch` directly:** its service then stays open and takes Fusion's port 27182. Use `& C:/Users/FQN/claude-matlab/matlab.ps1 -Batch "..."`, which closes the service after the run (`-Stop` closes it by hand, `-Status` shows it). PDE Toolbox (parts 3 and 4): the owner installs it; check before relying on it.
- [ ] **1. Electronics, owner's choices, before 18 Jan:** plug or 16 A circuit (2.3); red stop button out or wired (2.5); is `E21` 2 NO in the basket.
- [ ] **2a. Electronics in the model (from part 1):** second contactor `E07` with its `E06` block, fuse terminals `E37`, the small relay and an earth stud are not in `Type_0_v6.1`; the bay needs an inlet and an outlet (about 141 cm² each), and ways in for both pump leads, the network lead and the spindle drive's data cable.
- [x] **0. `hm2.hal`: fixed and merged (D-519).** Left: a `link-lost` check in `linuxcnc/type0/sim/test_sim.py`, then run it on a LinuxCNC PC. **Spindle drive: not changed, the owner kept it as it is (26 Dec);** lines ready in `docs/superpowers/specs/2026-12-26-vfd-driver.md`, needed before the spindle's bench test.
- [ ] **2. Assembly, in this order.** Results and tables a, b, c: `docs/superpowers/specs/2026-12-25-fastener-register-and-reach-design.md`, "Results so far".
  - [ ] **Do this first: put the holes right in the model (D-520).** All positions are in `tools/fusion/v61_holes_right.py`; nothing is in the model yet.
    1. The owner opens `Type_0_v6.1` and decides on any recovery offer. Check: version 23, `isModified` false, no other session on the model.
    2. Send the script as it is with `Fusion().script(text, True)` (`tools/twin/fusion_export.py`): it only checks. No "NO HOLE", "PLUG RIM NOT SOLID", "not solid" or "missing" allowed.
    3. Then set the `MODE, STAGES` line to `"do", ("casting",)`, then `("tubes",)`, `("rails",)`, `("move",)`, `("lengths",)`: one per call with `script(text, False)`, look at the numbers it prints, save with a version note after each. "rails", "move" and "lengths" have never run.
    4. Export, then `fasteners.py`, `fastener_check.py --register docs/fasteners.csv`, `fastener_counts.py`, `hole_check.py`. Expect 420 screws (4 new). Check that every old number is still the same screw. Before: 251 fit, 13 suppliers' own, 152 do not.
    5. Still expected to fail: F13, F14; rack rail screws under the carriages (two each in F02, F03) and F15-02, F15-04, F17-02, F17-04; F66, F109, F121, F122; table c.
    6. Thin walls round the moved holes; then the sketch with the questions in the top entry of `docs/HANDOVER.md`; then `docs/must-verify.md` 3.1, 4.3, 4.10.
  - [ ] **Look at three odd ones:** F66 (3 mm of metal), F121 and F122 (nothing under the head), F60 and F61 (slots). Draw the screws of the Z motor and its mount `HM10-60`: none are in the model.
  - [x] **Holes with no screw, and counts against `docs/bom.csv`: done (120th session),** `docs/superpowers/specs/2026-12-26-fastener-counts.md`. Left: 42 joints with no screw drawn, 683 slots and part-round faces. Run `tools/twin/fastener_counts.py` again after the parts list changes.
  - [ ] **Then reach and order:** tool and hand reach, order of assembly with covers last (sections 3 and 4). Start from Gemini's `steps_config.json` (`C:/Users/FQN/.gemini/antigravity/brain/9a698444-1355-4204-b897-12fbaf9fef2c/scratch/assembly-viewer/`). Its engine, Runout, is in `scratch/runout-venv` beside it; its own "TESS_ERROR" rule hides overlaps up to 0.45, so drop that rule.
  - **Fastener and hole numbers, tool and hand reach, covers last (D-513, D-514):** design `docs/superpowers/specs/2026-12-25-fastener-register-and-reach-design.md`; standard tool sizes are fine; published large-hand figures until the owner gives their own. Do the numbering first: the other checks use it. Then check early whether the splash tub and tool rack go in with the gantry on (line 4.12).
  - Not covered yet: 14 steps (bench, enclosure, electronics, console, pneumatics), tool access, smallest gaps. Runout's `poses` can do part 3's sweep.
- [ ] **3. Motion:** the whole machine swept over its travel, driven by LinuxCNC; tool change; bending and ringing.
- [ ] **4. Mould, before 1 March:** drawing and board cuts, build and demould order. Wall pressure, curing heat and plate bow are calculated (120th session, `docs/superpowers/specs/2026-12-26-mould-pressure.md`, `-cure-tent.md`, `-plate-bow.md`), then corrected by `-mould-review.md`: use the corrected rules in the drawing.

## Then this bundle: ends of the eight jobs
- [ ] **1. Z motor `M10` is out of stock** (Wave 1). Owner, 25 Dec: keep it and `E05` as they are and look again close to ordering. If it is not back by the week of 18 Jan: `24E1KBK20-30` fits (`docs/v6-part-a-checks.md`, "In stock instead"). **Also:** UK import VAT on the German order (`M09`, `M14`, `E36`) is in no total: about £54.
- [ ] **2. Consumables and collets: done 25 Dec (D-502), six things left to price.** Not in any line: plain M20 gland for the 11.9 mm mains flex (rear panel, D-508), shim stock, 7.8 mm drill (before the reamer `X28`), and the cables listed by `tools/twin/wires.py` (Z brake 2-core is 4.5 m, not 3.5).
- [ ] **3. Interlock bracket (`E15`, CZ-93B).** Antigravity found sizes only on a reseller's drawing that is not CNTD's own (31 x 92.5 x 31.5, 2 x M4 on 20). CNTD's own PDF is linked on https://www.cntd.com/limit-switch/safety-door-switch/cz-93-series/cz-93cpm , not opened yet: ask the owner before downloading it. No stand-in. It hangs under the front top rail (X -325 to 325, Y -100 to -80, Z 874 to 894).
- [x] **4. Cable chains in the model (D-503, version 10).** Left for when the real chain arrives: measure pitch and end connectors, add the connector holes to the 8 supports in `tools/fusion/v6_cable_chain.py`, then export and print them. **Only the 4 X supports for now:** Y is planned as a hanging loop (D-547), its 4 are printed only if the hose test (5.8) fails.
- [ ] **5. Task 19, LinuxCNC:** what is left is listed in `docs/tasks/19-linuxcnc-config-after-the-bench-tests.md` (VFD driver `hy_gt_vfd`: lines ready, see item 0; "PC alive" output, weld check, travel limits, `VOLATILE_HOME`).

## Owner answers waiting (since the 113th session)
- [ ] **Ideas from the TRAK 2OP and similar mills:** which to take? `docs/market-2op-mills.md` (117th session; Antigravity's wider search is in it, part F).
- [x] **Smaller coolant tank: done (D-509, 114th session).** The pump's size could not be read anywhere: measure `S05`'s when it arrives (Wave 5), do not search again. Coolant oil: £14 budget is in `S10` (owner, 25 Dec); choose the oil before ordering, one that names aluminium.
- [x] **Cable routes: done (D-507, D-508, D-510, version 21).** One small end: `E32` at TLA, read in the basket whether the price is per metre and the delivery (shop opens 4 Jan). The maker's data sheet is read; the trunking is at its real size.
- [ ] **Compressor (D-505):** `P07`, £361.87 budget line in Wave 5. Owner asks Jianken the air seal flow (`docs/owner-todo.txt`); then choose the model and correct `P07` and the totals.
- [ ] **JLCCNC $2 special:** 10 of 12 files priced, $76.36 for one of each (`docs/HANDOVER.md`, 113th session). Left: threads to None on three rows, the last two `M17` files, two orders in two months; then `M17`, `M18` and the totals. Ask the owner before taking the screen; never press Submit Order.

## Files to load (exact paths + line ranges)
- Part 2: `docs/must-verify.md`, assembly lines only; `docs/superpowers/specs/2026-12-25-fastener-register-and-reach-design.md`.
- `.claude/CODEMAP.md:1-20`; `docs/HANDOVER.md`: the top entry only.
- `docs/bom.csv`: single rows with Python's `csv`, never the whole file.
- `docs/v6-cable-schedule.md`: search "Chain drawn and checked".

## Already known (don't re-investigate)
- **Never move hole faces with `moveFeatures`: it crashed Fusion (26 Dec).** Fill the hole and cut its shape again; save after every stage.
- 350 HGR15 rails have six holes, 25 from each end (LiMo). The Z plate is right (D-520).
- The maker's torque curves are on the stepperonline.co.uk product pages, saved in `tools/twin/motors.py`. The CL57T V4.1 manual is on a host that refuses automated readers: ask the owner or Antigravity.
- `docs/v6-wire-list.csv` is edited by hand (one row per core); `tools/twin/wires.py` checks it.
- Fusion's own connection when it is not on port 27182 (it started while the MathWorks service held it; restarting Fusion should put it back): find the port with `Get-NetTCPConnection -State Listen` for the Fusion360 process, then POST to `http://127.0.0.1:<port>/mcp` (57921 on 25 Dec). Big sweeps in Fusion block it for minutes: export bounding boxes once and calculate outside (`tools/v6_chain_clearance.py`).
- Works with curl: TLC-Direct, stepperonline.co.uk, Westfield Fasteners' price calculator, Motedis, MDP Supplies, Amazon `/dp/` pages. Blocked: omc-stepperonline.com, Toolstation, CPC, RS, Amazon search.
- `docs/bom.csv` is CRLF; run Python with `-X utf8`; after a script edit run the 5 generators by hand.
- `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the owner's untracked `*.step` files or `.superpowers/`.

## Done when
- The finished items are ticked here; the 5 BOM outputs are regenerated; `python tools/codemap.py --check` passes.

## Then
Hand over (CLAUDE.md), tick TASKS.md, write the next NEXT_PROMPT.md with this template.
