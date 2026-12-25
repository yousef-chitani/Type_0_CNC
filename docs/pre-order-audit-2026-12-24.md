# Pre-order audit (24 Dec 2026)

**Since 25 Dec (D-506) each wave has a whole order week: Wave 1 is 18 to 24 Jan, not 15 Jan; the other dates below are the Mondays of their weeks.**

Every part of the machine was checked on paper before the first order (Wave 1, 15 Jan 2027). Eleven agents each audited one area, then separate
agents tried to disprove every finding. **110 findings: 69 held up, 39 held up with corrections, 1 was thrown out and 1 could not be proved.** Several are the same fault found twice, so the
tables below are shorter than that.

**Nothing has been changed**: no BOM line, CAD, decision or order. The fixes here are proposals.

**Limits.** Fusion was not connected. Geometry comes from the 11 Dec model export (`cad/v6/render/Type_0_v6.step`), maker STEPs and the sketch
scripts, so lengths marked **[F]** need one measurement in the live model before ordering. LinuxCNC was not run. Live prices were not checked.
Codes like MOTION-1 are the finding numbers, for tracing back to the working files (`.superpowers/audit/`, on the owner's PC only, not in git).

## 1. Your decisions

| # | Needed by | Question | Recommendation |
|---|---|---|---|
| 1 | 15 Jan | Move the £115.20 base plate in `G16` from Wave 1 to Wave 3 (1 March)? The bow test that could change it is planned for March, and no job in January or February uses it. Amends D-466. (FRAME-2) | Yes. Tubes and flat bar stay in Wave 1. A changed plate is possible, not likely. |
| 2 | Now | Order the M8 barrel nuts in `T07` before 15 Jan, or from a UK shop? The AliExpress ones would probably land about 26 Jan to 3 Feb, after the bench build. That date is inferred from similar listings. (ORDERS-7) | UK shop, or order now. `X01` and `X02` are tight in the same way. |
| 3 | 25 Jan | **Answered 25 Dec: `LADN20`, D-494.** How should LinuxCNC read the two contactors? Either two separate inputs with the parts already chosen, or `LADN20` blocks in `E06`. (ELECTRICS-2, LINUXCNC-3) | `LADN20` if the price is similar: a broken wire then stops the machine. Price and fit not checked. |
| 4 | 25 Jan | **Answered 25 Dec: no second e-stop, D-498.** Does the second e-stop stay at the front of the bench? It is still decided (D-91) and still in the BOM, but the new layout has no place for it, and the keyboard hides the other one from close up (D-478). (ELECTRICS-8) | Keep it. |
| 5 | 15 Jan | Order the AliExpress cabinet parts and `M10` on 15 Jan, ahead of Chinese New Year (6 Feb)? (ORDERS-16) | Yes, and buy the 24 V supply `E05` from UK or EU stock: its 17-day pre-order misses the window anyway. |
| 6 | March | Rack stop (a) or (b)? Already open, but (b) moves a hole in the casting, so it now has a deadline: before the mould drawing. (ATC-2) | (a), as suggested before. |
| 7 | April | Buy the spindle clamp `S03` (£21.99) early and measure it? It has no mounting holes and holds the spindle 5 mm closer to the gantry than the model, and the plate it bolts to is ordered first. (SPINDLE-1) | Yes, before `M12` goes out on 26 April. |
| 8 | June | Do you have a compressor? What pressure and flow? (SPINDLE-2, PNEUMATICS-1) | See section 3: Phase 1 cannot load a tool without air. |
| 9 | June | Drawbar release in Phase 1: a plain hand valve, or one solenoid valve that only works with the spindle stopped? (PNEUMATICS-2, LINUXCNC-7) | The solenoid valve. It is a Phase 2 part bought early. |

## 2. Wave 1 (15 Jan): correct before ordering

All for the adopted 1035 x 910 bench. Quantities were worked out twice, separately.

| Line | Problem | Correction |
|---|---|---|
| `T03` | 6 lengths of 38 x 89 cannot make the bench, even with no saw waste. (BENCH-2) | **7 lengths**, +£6.65 |
| `T06`, partition | The "watertight" partition starts at the inside of the left legs, X -337, but the side panel is at X -413. That leaves a hole 76 wide and 540 high between the sump and the 230 V electronics. **New.** (BENCH-1) | Cut it **985 x 540**, not 909; add one 38 mm block and a 38 x 18 packer |
| `T18` | £73.59 of £82.58 buys drawers, runners and hinges that were dropped. (BENCH-4) | Keep the pulls; buy 3 pairs of 35 mm inset hinges (D-481). Price to confirm |
| `T05`, `T06` | Cut sizes are for the old bench. Sheet counts are right: 2 of 18 mm, 1 of 12 mm. (BENCH-8) | Use the cuts below: 16 cuts, £5.50 |
| `T11` | No screw is long enough for the side joints, and the right panel that stopped the frame racking has gone. (BENCH-3) | Add about 16 screws near 6 x 150. Racking was judged, not calculated |
| `T13` | One tin does not cover the top, shelf and partition. (BENCH-6) | 2 tins, +£11.99 |
| `T10` | Two brackets (£5.00) are for a cabinet that no longer exists. (BENCH-7) | Use them on the side infill, or drop them |
| `X02` | The level is bought with no stated sensitivity. (ORDERS-17) | Read it on the page before paying |
| Door stops | Two 18 x 18 stops (101 and 558 long) are drawn but not bought. | One length of stripwood |

**Fine to order as listed:** `E01` (Mesa: enough channels for both phases), `T04` (2 lengths, no spare for a wrong cut), the `G16` tubes and flat bar.
The Wave 1 sheet matches the BOM on all 19 lines, and every wave total adds up.

**Timber plan, 38 x 89 x 2400, 5 mm cuts, legs at 725.** Trim the legs once the `T02` feet are in hand, since their height is not known.

| Bar | Pieces | Left |
|---|---|---|
| 1 | 871, 558, 558, 169, 38 | 181 |
| 2 | 871 | 1524 |
| 3 | 822, 720, 588 | 255 |
| 4 | 822, 725, 720 | 118 |
| 5, 6 | 822, 725, 725 (each) | 113 |
| 7 | 725, 725, 725 | 210 |

38 x 63: 871, 720, 720 on each of two bars.

**Ply plan (B&Q cuts).** 18 mm sheet 1: rip at 910, then 1035 + 1035. 18 mm sheet 2: strips 871, 538, 536, trimmed to 898; 554; 432 + 432.
12 mm sheet: strips 719, 719, 540, trimmed to 1023, 910, 985. One waste strip on the 12 mm sheet is about 195 wide, under B&Q's 230 minimum: ask at the desk.

These sizes come from the sketch scripts. If the layout changes again, redo the plan.

## 3. Later waves: would cost money or time

| Wave | Line | Problem | Correction |
|---|---|---|---|
| 2 (25 Jan) | `E30`, `E33` (£30.99) | Made for the upper bay that D-476 removed. (ELECTRICS-1) | **Done 24 Dec, D-489.** Removed; `E28` and `E29` held in Wave 3 until the new cable entry is drawn |
| 2 | Not in the BOM | 13 A plug, mains flex, 24 V fuses, earth wire and network cable. (ELECTRICS-5) | One new line |
| 2 | Z motor leads | Z is a bare motor and driver, so it has no motor, encoder or brake cable. (ELECTRICS-4) | One cable set in the same order; read the kit page for X and Y |
| 3 (1 Mar) | Not in the BOM | 20 frame-to-base M6 screws come up through the base plate, which sits flat on the bench: no room for heads. (FRAME-3) | Countersunk M6, bought before the pour |
| 3 | Not in the BOM | Shear studs, plate inserts and frame bolts are needed for the 12 April pour but are in no wave. (ORDERS-10) | Settle by late February, add to Wave 3 |
| 3 | `F10` | 1.28 m² of board is bought; the 22-board mould plan assumed 2.98 m². (FRAME-4, side note) | Draw the board cuts first |
| 4 (26 Apr) | `M05` Z screw | **300 is too short [F].** It gives about 197 of the 220 travel, and the tool changer needs 200.4. (MOTION-1) | About 326 minimum; order **350** |
| 4 | `M01`, `M02` rails | **650 rails do not fit [F].** Room between the risers is 633 (Y) and 627 (upper X). (MOTION-4) | Order **625** with 12.5 to the first hole at each end. Amends D-414, which says to order 650, so it needs the owner's OK. The live measurements of 14 Dec (`v6-night-check-2026-12-14.md`) give the same rail positions |
| 4 | `M05` X screw | 725 does not reach the bearings in LiMo's real motor mount [F]. (MOTION-2) | **742.5**; the priced 750 covers it |
| 4 | `M05` Y screws | About 5.7 short of the real bearing position [F]. (MOTION-6) | 730.7 long, or keep 725 and move the bearing holes in the riser |
| 4 | `M08` X coupling | Grips only 7.75 of each shaft. (MOTION-3) | A 40 to 42 long coupling, if LiMo sells one |
| 4 | `M12` belt plate | The slot has no clearance round the turning lock nut. (MOTION-5) | 28 x 33 slot, after LiMo's BK12 drawing arrives |
| 4 | `M12` tram plate | The 12 mm aluminium plate the spindle clamp bolts to was left out of the error sums. It adds an estimated 14 to 40 µm in Y at 200 N, nearly as much as the steel Z plate saved. (CALC-STIFF-3) | Measure the real clamp (question 7), then price the plate in 12 mm steel: 5 to 14 µm, +0.9 kg |
| 5 (28 Jun) | Not in the BOM | Z axis, lower X blocks and far-end bearings have no screws. (ORDERS-1) | At least 12 M4x16, 16 M4x12, 13 M6x12, plus spares |
| 5 | `X03` (£31.33) | Left over: the wrong thread for the Z rails (they take M4), and no current joint uses it. (ORDERS-2) | Drop it; use the money for the line above |
| 5 | Phase 1 air | The spindle needs 6 to 7 bar to release a tool and a constant low-pressure bearing seal, but every air part is Phase 2. (SPINDLE-2) | Regulators, one valve, tube and fittings, once question 8 is answered |
| 5 | Rail seats | Epoxy (about £56 plus delivery) or grinding is in no BOM line or budget. (FRAME-5) | Add a line |
| 6 (6 Sep) | `S07` | One 6 mm collet for five 6 mm tools. (SPINDLE-4) | Add 2 to 4 |

**Money.** After Waves 4 to 6 the amount left for `M17` and `M18` is **£254.76**, not about £298 (ORDERS-6). Several lines above are not priced, so expect less.

**Before the 12 April pour: change the mould drawing**
- Move shear studs 1 and 4 to Y 120. They overlap two of the fixture plate screws by 1 mm in height. (FRAME-1)
- Delete the two small corner blocks at the front of the rack plinths, where they hit tools. The four end pockets still take at most Ø14 for long tools. The existing clash check never tests the casting. (ATC-4)
- Add the two rack rail strips at X ±210. They are bought in `G16` but not in the model. (ATC-1)
- Add eight M5 fixings for the rack cylinder mounts, which are listed nowhere. (ATC-2)

## 4. Safety: before power goes on

| Item | Fault | Fix |
|---|---|---|
| First homing | Home All would drive **Z down** and not stop: the config expects the opposite type of sensor. The early bench test cannot catch it, because the sensors arrive in Wave 5. (LINUXCNC-2) | Invert the four home inputs; check all four read false before every first homing |
| Z scale | Set to 320 steps/mm; the 4 mm lead screw needs **400**. Z would move 20 % short, and the written bench test would pass the wrong value. (LINUXCNC-1) | `SCALE = 400`; correct the test to 4 mm per turn |
| E-stop feedback | **The hardwired stop itself is sound.** The software signal reads "power OK" with only one contactor in, for example when one has welded. Two agents found this separately. (ELECTRICS-2, LINUXCNC-3) | Question 3 |
| "PC alive" | The e-stop circuit needs this signal, but it has no pin and no logic, so the machine could never start. (ELECTRICS-3, LINUXCNC-4) | Use OUT3; do not make it depend on the drives or it deadlocks |
| 13 A plug | At full spindle power the machine draws an estimated 13.5 to 18 A. The plug can overheat without its fuse blowing. Breaker, wire and contactors are fine. (SPINDLE-5) | Set the VFD to 6.0 A, measure the current, and fit a 16 A circuit if it stays above about 10 A |
| VFD motor current | `electrical.md` still says about 10 A; the spindle is rated 6.0 A. Already known, not yet corrected. (SPINDLE-6) | Correct before first power-on |
| Drawbar | Nothing stops the spindle starting unclamped, or the drawbar opening while it turns. (PNEUMATICS-2) | Question 9, and wire the clamp sensors in Phase 1 |
| Isolator | Its terminals are always live and now sit in an unsealed bay with no cover specified. (ELECTRICS-9) | Insulating box; unplug before opening it |
| X limit | The blocks hit the motor riser at X +224.1 [F]. The home sensor trips only 0 to 6 before that, or not at all. (LINUXCNC-6, -9) | Move the target 6 to 8 inwards; do not set +225 as the limit |
| Cabinet heat | Closed up, the cabinet would run an estimated 26 K above the room, or 46 K at full spindle power; the VFD is rated to 40 °C. The missing vent is already known. (CALC-POWER-2) | An inlet and an outlet at opposite ends |

## 5. Phase 2 and smaller points

**Phase 2 parts, nothing ordered yet**
- The rack cylinders are limited to 5.5 bar when stopped by an outside stop; the plan gives them 6. Taper cleaning also gets 6 where the maker asks for 4 to 5. One extra regulator at about 4.5 bar serves both. (ATC-5, PNEUMATICS-4)
- `A12`: throttles for one cylinder, not two, and switches that do not fit these cylinders. (ATC-3, ATC-6)
- `P03` is the NPN version; the Mesa needs PNP. `P05` needs about 18 m of tube, not 10. `P06` has its two fitting sizes crossed over. The manifold and silencers are in no line. (PNEUMATICS-5 to -8)
- Feed the bearing seal straight from the regulator, not through a valve that shuts on a fault. (PNEUMATICS-10)
- Nothing says what the rack does when power is lost. (ATC-7)
- `S10` still buys £12.79 of dropped nozzles, and its pump gives an estimated 3 L/min through the hose, not 50. Do the planned flow test first. (SPINDLE-7, CALC-POWER-1)
- `N02` needs 2 ACM sheets, not 1 (+£40.74). `N01` needs 18 bars, about £19 less than now. (BENCH-11, BENCH-12)

**Smaller points**
- Most structural screws are bought to the exact count: add 2 to 5 spares of each. (ORDERS-4)
- No line for grease, threadlocker, cutting fluid or the 8 mm reamer. (ORDERS-13)
- Measure the gantry tube's corner radius when it arrives: drawn at 10, may be 16 to 24. (FRAME-8)
- Seal the partition when `F18` arrives in March, or buy one tube early. (BENCH-5)
- RS orders in Waves 1 and 2 both miss free delivery, about £19 in total. One combined order qualifies only if `E32` is in it. (ORDERS-5)
- `M12` must be quoted again anyway, and `A12`'s delivery cost is hidden inside it. (ATC-8)
- Axes stay "homed" after an e-stop: set `VOLATILE_HOME = 1`. (LINUXCNC-8)
- After a Mesa watchdog trip, the on-screen reset cannot clear the fault, and a lost network link does not trip it at all. (LINUXCNC-10)
- HSS drills from the owner's set would run too fast at the spindle's lowest speed in steel. (SPINDLE-10)
- The bucket cools the spindle for roughly 1 to 2 hours of hard cutting. Accepted in D-135. (CALC-POWER-3)

**Pages that would mislead a builder**
- `docs/owner-todo.txt` line 67 still says to ring Dyfed with a dead steel list. (FRAME-6)
- `docs/phase1-schedule.md` and `docs/commissioning-timeline.md` keep old order dates; the gantry assembly week in April needs parts from later waves. (ORDERS-9, -15, MOTION-8)
- Task 19 tells the next session to enter the old machine's travel, and lists none of the LinuxCNC corrections above. (LINUXCNC-6)
- The bench BOM lines point to the V2 cut list. `T15` and `T17` are leftovers. (BENCH-9, -13)
- `docs/v6-cable-schedule.md` calls the drawbar return line "mist or air blast". (SPINDLE-3)

## 6. Checked and found right

- Resin, sand and stone quantities; `G16` tube lengths and price.
- Motors, drivers, screws, brake, power supplies and main cables, recalculated from scratch.
- Gantry beam, blocks and the 15 mm steel Z plate (D-457), recalculated from scratch.
  Two errors in the paperwork change no decision: `tools/v6_z_stiffness.py` has one sign backwards, so its Z figures are too low at the top of
  travel (steel plate: 9 to 16 µm, not 3 to 8), and the error budget's "improved" sum is for a design that was refused. (CALC-STIFF-1, -2)
- Every Phase 1 line that needs buying is in exactly one wave.
- Bench feet, joists and sump clearances.

**Thrown out:** FRAME-4 (a mould joint across the fixture plate seat): one board covers it. **Not provable:** SPINDLE-8 (no collet nut spanner): the listing could not be read.

## 7. Suggested order of work

1. The owner answers questions 1 to 5.
2. Correct the Wave 1 lines and the bench cut list, and regenerate the order sheet.
3. Correct Wave 2 before 25 January.
4. ~~With Fusion open, take the measurements marked [F]~~ (done 24 Dec, below); `M01`, `M02` and `M05` corrected in the BOM, D-485; Y screws 725 with longer risers (D-486). Section 2 (Wave 1) is done, D-487.
5. LinuxCNC corrections go into task 19; the mould changes go into the mould drawing.

## 8. [F] measurements, 24 Dec 2026
Read-only from `Type_0_v6` version 69 (bounding boxes and cylinder faces). All six points stand.

| Point | Measured in the model | Result |
|---|---|---|
| `M01` Y rails | Risers at Y 41.5 and 674.5: 633 apart; rail Y 49 to 674 | 650 does not fit, 625 does |
| `M02` upper X rail | Risers at X -321 and 306: 627 apart; rail X -320 to 305 | 650 does not fit, 625 does with 1 each end |
| `M05` Z screw | 300 overall, thread 236; nut 35 long | At most 201 of travel before end clearances, against 220 planned |
| `M05` X screw | Its 12 mm bearing journal ends at X 343.3; the real motor mount starts at X 341.2 | Does not reach the bearings |
| `M05` Y screws | Shoulder at Y 34.2, BF12 at Y 688.2 to 708.3 | Same as the audit's figures. The 5.7 also relies on the Engder BK12 STEP, not LiMo's own part |
| X limit | Block meets the motor riser at spindle X +224.1; the sensor's edge reaches the target at +223.6 | At most about 0.5 of warning, and none if the sensor needs more overlap |
