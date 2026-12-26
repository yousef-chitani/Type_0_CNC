# MUST VERIFY before ordering (25 Dec 2026)

**Rule (owner, 25 Dec 2026, D-511): an order is not paid for until every line in its table is ticked.** Everything that can be simulated is simulated first.

**The numbers do not change when a line moves:** the first digit is the wave the line was in before the orders of 26 Dec 2026 (D-533). Moved: 1.5 to order 4, 5.1 to 5.5 to order 6. New: 5.7, 8.1.

**How each line is settled**
- **SIM**: simulated or calculated on this PC, no parts needed.
- **ASK**: only the seller or the maker's drawing can answer.
- **MEASURE**: a cheap part already here is measured before a dearer one is ordered.
- **TEST**: a small physical test. No simulation can replace it.
- **OWNER**: a decision.

**Where this comes from.** The repo's own audits and notes, named in the last column. Nothing was measured again for this list. "Reported" means Gemini found it in `Type_0_v6` on 18 Dec; nobody has checked it, or looked at whether `Type_0_v6.1` still has it.

## The seven most expensive ones
| # | What could go wrong | Money at risk |
|---|---|---|
| 1 | The safety circuit cannot start the machine as drawn (1.1) | Contactors, e-stop and reset button are in order 1 |
| 2 | The casting is poured without its studs, inserts or tapped strips (3.1) | The whole pour, £553.14 of order 3, and weeks |
| 3 | There is no V6 mould drawing, and less than half of the assumed board is bought (3.2) | As above |
| 4 | Rail seats lift the rails by about 3, and every riser is then too low (4.1) | JLCCNC plates and risers, £229.31 |
| 5 | Plates are made with holes in the wrong place (4.2, 4.3) | £229.31 + £195.75 + £88.11 |
| 6 | The machine is finished but does not hold ±0.02 (4.7) | Everything |
| 7 | The spindle arrives and cannot be used: air, pull stud, drive settings (5.1 to 5.4) | £1,154.36 + £171.29 |

## Order 1: 18 to 24 Jan 2027, £1,159.40 (benchtop, steel to drill, mini PC, first electronics)
| # | Verify | How | State today | Source |
|---|---|---|---|---|
| 1.1 | [x] E-stop, reset, both contactors, Z brake and "PC alive" work together, also with one contactor welded, a broken wire, or the PC dead | SIM, OWNER | **Passes since D-515 (26 Dec), simulated with the real LinuxCNC files,** 1,059 runs; four known limits in `electrical.md` §2. Bench steps 3 to 9 prove it before mains. **To buy:** one more relay like `E23` | `electrical.md` §2; `tools/twin/` |
| 1.2 | [ ] The Mesa output can hold K1's coil (0.1 to 0.25 A); `E21` has 2 NO contacts; 8 wires fit a console plug that has 6 pins | ASK, SIM | Coil passes: 0.225 A of 0.5 A (Schneider sheet). Plug: gone since D-507. **Left:** the owner reads in the basket that `E21` is the 2 NO option | `electrical.md` §2; `tools/twin/` |
| 1.3 | [ ] The LinuxCNC setup runs, with the second Y motor and the inverted home switches | SIM | **Passes in the simulator:** 33 of 33 checks, three runs, LinuxCNC 2.9.10 (report on branch `claude/admiring-pasteur-e2ncuv`, not merged). Home inputs inverted, on the right pins. **Two risks found, for the owner:** a stuck Y home sensor lets one Y motor drive on for 500 mm and rack the gantry; after an e-stop the axes still count as homed. Both have a tested fix. **Left:** travel limits are still the old machine's (570 x 250 x 150); the real board is untested | `linuxcnc.md` §4, task 19; `tools/twin/` |
| 1.4 | [ ] Z motor: in stock, or `24E1KBK20-30` instead. Enough torque at Z speed, and it bolts to the real mount (holes on 50 against 49.5) | SIM, ASK | **Torque and brake pass for both Z motors** on the maker's curves. **Left:** stock in the order week, and bolting holes on 50 to a mount drilled 49.5 | `v6-part-a-checks.md`; `tools/twin/` |
| 1.6 | [ ] The frame tubes are still right with rail seats, and all their holes are in the model | SIM | Reported: about 30 M6 holes missing. Order lengths checked | Gemini, 18 Dec; audit §6 |
| 1.7 | [ ] The level `X02` states its sensitivity | ASK | Open | `owner-todo.txt` |

## Order 2: 25 to 31 Jan 2027, £665.29 (electronics and motors)
| # | Verify | How | State today | Source |
|---|---|---|---|---|
| 2.1 | [x] X and Y motors have the torque at cutting and rapid speed, with the real moving weight | SIM, ASK | **Passes on the maker's curves:** 2.6 times the torque needed for a 300 N cut at 3.5 m/min, moving 71 kg in Y | `v6-improvements.md` C7; `tools/twin/` |
| 2.2 | [ ] The 48 V supply carries 4 drives, and braking does not push it past the drives' 48 V limit | SIM | **Size passes:** 286 W of 452 W. Braking passes if the motors keep 1.1 to 1.8 A while stopping, which is not published. Set 43 V; the peak can only be read on the bench. **Owner: accept that?** | audit §6, D-461; `tools/twin/` |
| 2.3 | [ ] The 13 A plug and flex: 13.5 to 18 A estimated at full spindle power | SIM, OWNER | **Fails (simulated):** 13.9 to 19.2 A at the drive's 6.0 A limit. Up to 600 W at the spindle it stays under 8 A. **Owner:** 16 A circuit, or keep the plug and hold the spindle to about 900 W | audit §4; `tools/twin/` |
| 2.4 | [ ] The electronics bay stays under 40 °C | SIM | **Fails closed:** 18 to 39 K over the shed. Passes with an inlet and an outlet, about 141 cm² free each, and 51 m³/h through the fan's filter. **To draw, and the flow of `E18` to read on its listing** | `electrical.md` §7; `tools/twin/` |
| 2.5 | [ ] Every wire has two ends, a pin, a size and a length | SIM | **List made:** `docs/v6-wire-list.csv`, 191 wires and cores. Pins agree with LinuxCNC, and the safety wiring is the circuit that passed in 1.1. **Left:** 8 cables in no parts line, 10 m more 18 AWG, 2.5 mm² for the spindle circuit, no job for the red stop, no way in for both pump leads, the second contactor is not in the model | `tools/twin/wires.py` |
| 2.6 | [ ] `LADN20` blocks fit the contactors that arrived from order 1 | MEASURE | Wait for the parts if they come in time | D-494 |

## Order 3: 1 to 7 Mar 2027, £553.14 (structure: base plate, mould, casting)
| # | Verify | How | State today | Source |
|---|---|---|---|---|
| 3.1 | [ ] Everything that touches the casting is final: 12 studs, 8 M8 inserts, 10 M4 rack fixings, 2 rack strips, 8 cylinder mount fixings, the drain, rack stop (a) or (b) | SIM, OWNER | **Not in the model.** Studs 1 and 4 clash with plate screws: move to Y 120. Two front corner blocks must go | audit §3; Gemini, 18 Dec |
| 3.2 | [ ] The mould is drawn board by board and fits the boards bought | SIM | **No V6 mould drawing.** 3.35 m² bought (D-545), 2.98 m² assumed | audit §3, `F10` |
| 3.3 | [ ] The boards go together, the slope can be made from straight cuts, and the casting comes out | SIM | The drain former has no way out yet; the pockets have no taper | `knowledge/07` §7 |
| 3.4 | [ ] The walls do not bulge or leak, and the formers do not float or move while tamping | SIM | Not calculated | - |
| 3.5 | [ ] Air can get out from under the steel plate | SIM, TEST | No vent holes drawn | `knowledge/07` §4 |
| 3.6 | [ ] The steel plate stays flat enough once bonded | SIM for the range, **TEST** for the answer | Estimate 0.04 to 0.75 mm | `knowledge/07` §4 |
| 3.7 | [ ] The tent holds 20 °C, then 50 °C for 16 h, in a 5 °C shed; the thick parts do not overheat | SIM, then **TEST** it empty | The 500 W heater is short: about 540 W is lost | `v6-improvements.md` B |
| 3.8 | [ ] It can be lifted: about 44 kg of casting plus about 27 kg of steel plate | SIM, OWNER | No hoist or lifting point in the parts list | `knowledge/07` §7 |
| 3.9 | [ ] Coolant runs to the drain, and the one silicone seam holds | SIM, then **TEST** on a brick | Slope never checked | `knowledge/07` |

## Order 4: 26 Apr to 2 May 2027, £1,216.41 (mechanics: rails, screws, plates)
| # | Verify | How | State today | Source |
|---|---|---|---|---|
| 1.5 | [ ] Belt pulleys `M15`: the option in the basket is bore 10, to suit the shafts | ASK | The parts list says 10. The model is reported to show 6 | `M15`; Gemini, 18 Dec |
| 4.1 | [ ] The rail seat method and height, then every riser, screw length and home sensor at that height | **MEASURE** the tubes, then SIM | The model has no seats | `v6-improvements.md` A1 |
| 4.2 | [ ] The Z plate fits the real `HM10-60` mount | SIM | **Fails:** the plate is about 40 too short | `M13` |
| 4.3 | [ ] The reported clashes: Z plate rail holes 5 low, BF12 riser holes 0.75 off, three M6 x 30 misplaced, BK12 insides 3.5 low, spindle clamp screws, rack bolts | SIM | Reported, not checked | Gemini, 18 Dec |
| 4.4 | [ ] The real spindle clamp's holes and height | **MEASURE:** buy `S03` (£21.99) early | It sits 5 closer than the model | audit §1, 7 |
| 4.5 | [ ] The whole machine can be put together: each part has a way in, each screw a straight path and room for a key | SIM | A 69-step draft exists. It leaves out the bench, enclosure, electronics, tool access and servicing | `handover-archive.md`, 107th |
| 4.6 | [ ] Nothing touches over the full X, Y and Z travel with chains, hoses, bellows and doors; all 14 tools change; home switches trip before the hard stops | SIM | Checked in parts. **X fails:** at most 0.5 of warning before the block hits the riser. The tool change has not been checked with the coolant fitting and hose | audit §4, §8 |
| 4.7 | [ ] How far the tool moves under load, with the tram plate, clamp and joints included, and at what speeds it may ring | SIM | At 200 N it is over 20 µm in X and Y. **±0.02 is not shown.** Only the beam's ringing is estimated | `v6-part-a-checks.md` A6 |
| 4.8 | [ ] LiMo: hole spacing of the motor mounts, end machining, class H, delivery | ASK | Look on the site and in the basket first | `owner-todo.txt` |
| 4.9 | [ ] The parts files sent to JLCCNC are the same as the final model | SIM | Do last, on the day | - |
| 4.10 | [ ] Every fastener and hole has a group and number; each screw has all its holes, lined up, the right size and length; counts match the parts list | SIM | 872 of 1,540 bodies are only called "Body"; no numbers exist | D-513 |
| 4.11 | [ ] A real tool fits and turns on every screw, and a hand can get to it, at its own step and for servicing | SIM, then **TEST** the doubtful ones | About 10 tight places reported by Gemini, not checked | D-513 |
| 4.12 | [ ] Covers can go on last, and the tool rack, splash tub and coolant ring can be added to the moving machine without taking the gantry off | SIM | Not checked. The December draft order fits the rack and the splash shields before the gantry | D-514 |

## Order 5: 28 Jun to 4 Jul 2027, £277.97 (mechanics: screws, chains, rail seats)
| # | Verify | How | State today | Source |
|---|---|---|---|---|
| 5.6 | [ ] Screw counts from the assembly steps match the parts list | SIM | Needs 4.5 | plan Task 6 |
| 5.7 | [ ] The Y cables and hoses hang in a loop without kinking or rubbing; if so, `E14` drops from 2 m to 1 m | **TEST** with real hoses | Calculated 26 Dec: about 20 clear, tightest bend 75 to 90. The spindle hose comes in order 6, so test with a similar one | D-546, `v6-cable-schedule.md` |

## Order 6: 16 to 22 Aug 2027, £1,879.53 (pneumatics and spindle)
| # | Verify | How | State today | Source |
|---|---|---|---|---|
| 5.1 | [ ] How much air the seal uses, then the compressor `P07` (£248.08 budget, D-544) | ASK Jianken | Not asked yet | `owner-todo.txt` |
| 5.2 | [ ] The spindle cannot start unclamped, and the drawbar cannot open while it turns | SIM, OWNER | No interlock drawn: hand valve or solenoid valve | audit §4 |
| 5.3 | [ ] LinuxCNC drives this spindle drive, and the spindle stops when the link is lost | SIM the logic, **TEST** the drive | The setup still loads the driver for a different model | `electrical.md` §6 |
| 5.4 | [ ] The pull stud type; antifreeze allowed in the spindle | ASK Jianken | Pull stud asked 12 Dec, no answer | `owner-todo.txt` |
| 5.5 | [ ] The water loop keeps the spindle cool for a normal job | SIM | Accepted: about 1 to 2 hours of hard cutting | D-135 |
| 5.7 | [ ] The air parts that are bought fit the panel, and their threads fit the fittings | SIM, ASK | The panel is drawn with SMC parts (Rc 1/8 and 1/4). The parts are chosen (D-540, fittings R 1/4); the panel is not redrawn for them yet | D-410, `P01` |

## Order 7: 6 to 12 Sep 2027, £617.37 (system test: tool rack, holders, tooling)
| # | Verify | How | State today | Source |
|---|---|---|---|---|
| 6.1 | [ ] The vise bolts to the plate's hole grid | SIM, ASK | Vise hole spacing not known | `tooling-list.md` |
| 6.2 | [ ] The touch probe's signal can be read by the Mesa | SIM | It is the opposite type (NPN) and needs a resistor; no input chosen | `X23` |
| 6.3 | [ ] The holder and pull stud fit the spindle that arrived | **MEASURE** | Needs the spindle | `owner-todo.txt` |

## Order 8: 27 Sep to 3 Oct 2027, £420.05 (enclosure and coolant)
| # | Verify | How | State today | Source |
|---|---|---|---|---|
| 8.1 | [ ] Who cuts the white sheets into panels (`N02`), and the door switch stops the spindle | OWNER, SIM | Open: no jigsaw or circular saw here | `owner-todo.txt` |

## What a simulation cannot prove
A pass on screen does not settle these. They need the part or a test:
1. How straight and flat the real tubes are (measure them in February).
2. Whether this epoxy and stone mix fills and bonds (bricks, 22 March).
3. How much the plate bows. The answer depends on shrinkage nobody has measured, so the simulation only gives a range.
4. Whether sellers send what they drew: hole spacing, sensor type, contacts.
5. Whether the finished machine holds ±0.02. The simulation can show that it cannot; only cutting and measuring shows that it can.
