# Hendrixx Design CNC course: what it is worth to the Type 0 (12 Dec 2026)

Source: https://github.com/H-XX-D/CNC-Engineering-Course- (CC BY-SA 4.0; nothing is copied here). Read: the skill's calculation checklist, and parts of modules 1, 2, 4, 6, 13 and appendix H. Not read: the rest of its 26 modules.

**Use it as a list of topics to check, not as a source of numbers.** It contradicts itself on cable screens (13.3 says both ends, 6.6 says the VFD end only). Its beam-bending formula for a temperature difference (1.7) is upside down: it has h/L where it should be L/h, so its own example comes out about 280 times too small. Every finding below rests on a maker's document or plain arithmetic instead.

**Nothing here is decided.** No BOM line, decision or model was changed.

## Findings, most urgent first

| # | Finding | Evidence | Proposed |
|---|---|---|---|
| 1 | **The 77 wide chain is too narrow for 14 mm water hoses.** `v6-cable-schedule.md` allowed 10 % spare on them; igus asks 15 to 20 % for media hoses, 10 % for round cables. | Table below. igus: [filling rule](https://www.igus.eu/energy-chain/wiki/filling-rule), [clearance](https://blog.igus.eu/knowledge-base/how-much-clearance-space-should-i-leave-in-the-e-chain/) | Fix the hose first (13 outside at most, 12 better), then buy the chain |
| 2 | **Spindle cable screen: connect it at both ends**, not only in the cabinet. Today's rule is the cabinet end for every cable (`electrical.md` section 8, `v6-cable-schedule.md` "Runs"). | Huanyang GT manual 4.6.3.1 ([copy](https://buildbotics.com/upload/vfd/Huanyang-GT-manual.pdf)): one side of the screen to earth, the other to the motor cover; clamped all round, never twisted into a tail. [ABB](https://library.e.abb.com/public/9fbb4caf4e7b4bf7970839b083ba5396/EN_Drive_systems_grounding_and_cabling_REF_D_A4.pdf) says the same | Change `C10` only: EMC gland at the bay, screen on the spindle plug's metal shell. Check that plug has one. Signal cables stay as they are |
| 3 | **Frost and corrosion in the spindle water.** No antifreeze or inhibitor is mentioned anywhere in `docs/`, and the machine is in a shed (D-90). Water left in the spindle can freeze and split it. | Searched `docs/`; course 6.4 raises it | Pick a premixed glycol coolant with inhibitor. Ask which is safe for the spindle and the pump |
| 4 | **RCD not considered.** The VFD and its filter leak current to earth in normal use and can trip an RCD. | The GT manual (4.6.3.4) warns of it; [Invertek](https://www.invertekdrives.com/downloads/elevator-core/Using%20RCDs%20with%20VFDs.pdf) says the RCD type matters. The leakage of `E09` is not known | Owner: see what protects the shed socket (type letter and mA on the RCD). Never remove the earth or the filter's earth to stop trips |
| 5 | **Switch-on current not checked against the C6 breakers.** `E05` draws 70 A for a moment on a cold start; a C6 can trip at 30 to 60 A. The pulse is very short, so it may well hold. `E04`'s figure was not found. | [Mean Well HDR-150](https://www.meanwell.com/Upload/PDF/HDR-150/HDR-150-SPEC.PDF); C curve = 5 to 10 x rated | Bench test: 10 cold starts. If one trips, look at a C10 with the 1.5 mm² wire |
| 6 | **No grease or grease interval anywhere** in the BOM or docs, for rails or screws. D-440 (no grease fittings) stands. | Searched `docs/`. General figures: THK and NTN about every 100 km or 3 to 6 months; LiMo's own not found | Ask LiMo: are the blocks greased when shipped, which grease, and can it go in through the fitting's hole? Do it before the bellows go on |
| 7 | **Temperature alone can use up the ±0.02.** Both figures are for 5 °C: steel screw over 450 mm, 0.026; aluminium part against steel screw over 400 mm, 0.023. The D-10 screw map is only right near the temperature it was made at. | Arithmetic: steel 11.5, aluminium 23 x 10⁻⁶ per °C | Note the temperature when mapping. Run a warm-up first. Measure close parts at the same temperature |
| 8 | **The water bucket warms up.** 20 L gains about 13 °C an hour at 300 W of spindle heat (assumed), before losses. The spindle grows as it warms, so Z drifts. D-135 already says to watch it. | Arithmetic | A cheap thermometer in the bucket; set tool length again after warm-up |
| 9 | **`electrical.md` is out of date:** it still has the SDR-480-48, the old Huanyang settings and `hy_vfd`, the XPSAC5121 relay and the 600 x 400 cabinet. | `bom.csv` `E04`, `S02`, `E06`, `E12` | Update it with plan Task 5, before any wiring |

## Chain width, redone
Three hoses in a row, the 11 mm spindle cable (+10 %), and the 19 kept for the small runs:

| Hose outside | Spare 15 % | Spare 20 % | In 77? |
|---|---|---|---|
| 14 | 79.4 | 81.5 | no (the space allows 78 at most) |
| 13 | 75.9 | 77.9 | only at 15 % |
| 12 | 72.5 | 74.3 | yes |

The 19 for the 10 small runs is itself a guess: the motor and encoder cables' outside sizes are still unknown. At 6 mm each plus 10 %, only 2 fit side by side and 3 high, so 6 of the 10. **Get those sizes too before buying the chain.** A second layer above the spindle cable or the hoses is not allowed for here.

## Worth using later
- **Tests for the finished machine** (2.11): stiffness with a known weight and a dial gauge, backlash at several points, homing five times over, square and straight over full travel. `linuxcnc.md` section 6 stops at the bench tests.
- **Calculation checklist** (`skills/cnc-machine-design/references/calculation-gates.md`): use it for the assembly rehearsal (D-438).

## Not useful here
- Its chain rules (40 % fill, bend radius 10 x the cable): the makers' figures are more exact.
- Its warm-up program: `G4 P120000` waits 120,000 seconds in LinuxCNC, not 2 minutes.
- The Codex skill: it sizes a machine from nothing; ours is past that. Not installed.
