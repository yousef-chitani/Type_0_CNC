# Review of the waves and phases (task 41, 25 Dec 2026)

Every one of the 122 lines of `docs/bom.csv`, checked against the dates in `docs/commissioning-timeline.md`. Nothing is changed yet: the owner chooses the structure first. Numbers such as 4.12 are lines of `docs/must-verify.md`. Lead times are only those stated in the repo; a seller's name stands where none is stated. No price was looked up again.

## What is wrong

**1. Needed for Phase 1 but in no wave.** The first four stop the build.
| What | Needed | Belongs in | Price |
|---|---|---|---|
| Memory (8 GB) and disk (256 GB) for the mini PC: it was bought without | 25 Jan, LinuxCNC | Wave 1 | not priced |
| Cast-in parts: 12 M8 studs, 8 M8 inserts, 10 M4 rack fixings, 8 M5 cylinder mount fixings | 12 Apr, the pour | Wave 3 | sizes not decided |
| Air to the spindle: one drawbar valve, a 1 bar seal regulator, hose, fittings | late July, first spindle test | Wave 5 | `P05` + `P06` £34.06; valve and regulator have only placeholder prices |
| More mould board (`F10`: 1.28 m² of an assumed 2.98 m²) | 1 Mar, the mould | Wave 3 | after the mould drawing |
| Rail seat epoxy, or grinding | 5 Jul | Wave 4 or 5, once the tubes are measured | audit: about £56 plus delivery, not a live price |
| Wire for the 48 V and step/direction runs, Z brake cable | 8 Feb, cabinet | Wave 2 | not priced |
| Screws for the two Y BF12 supports, the Z motor mount and the X BF12 riser; 4 grub screws | 19 Jul | Wave 5 | not counted |

**2. In the wrong wave.**
- `E10` home sensors (£21.45) and `E25` brake diode (£2.57): the bench tests of 8 Feb to 7 Mar use both (`linuxcnc.md` steps 5, 9, 14). `E10` is ordered on 28 Jun, `E25` in the week the tests end.
- `S03` spindle clamp (£21.99): measured before the Wave 4 plates, but ordered two months after them.
- `M15`, `M16` belts and pulleys (£28.29): bought in January, used in July. Harmless; Wave 4 would do.
- `M11`, `S07`: ordered 6 to 12 Sep, needed from 13 Sep to square the spindle. Too tight.

**3. In the wrong phase.**
- `X18` (£27.81) is in Phase 1, but every screw in it holds the tool rack, splash tub or coolant ring (`tools/fusion/v6_fasteners.py`). Phase 2.
- `P05`, `P06`, one valve of `P02` and one regulator of `P01` are Phase 2, but the spindle cannot release a tool or feed its seal without them.
- The first cuts (27 Sep) have no guard and no door switch: the doors (`N02`) and the switch (`E15`) are Phase 2.
- `E22` was dropped long ago (D-91) and is still a Phase 2 line at £0.

**4. The seven points this task started from.**
| Point | Result |
|---|---|
| E-stop parts in Wave 1, circuit not settled | True, but small. Every fix proposed so far is wiring and software, and still uses these parts. Only the reset button's 2 NO contacts must be confirmed. `E06` a week later is fine: the cabinet starts on 8 Feb |
| Air for tool changes | True. See 1 and 3. The compressor is in the right wave; the valve and the rest are missing |
| Splash tub, rack, ring and the gantry | Not known yet (4.12, the simulations session). If they cannot go in later, the tub (part of `N02`) and the rack (`A12`) are needed by 19 Jul, before the money for Phase 2 |
| No guard for the first cuts | True |
| `M11` in Wave 6, inserts cast in April | The order is right: the plate's holes are drilled to match the inserts as cast. The inserts themselves are what is missing |
| `S03` after the plates | True. Wave 3 |
| LiMo date contradicts itself | True. 26 April to 2 May is right (D-472); "ordered 15 Feb" under "Critical path" is left over from D-467 |

**5. Money.**
| | £ |
|---|---|
| January money for the CNC | 2,500.00 |
| Waves 1 to 3 | 2,319.23 |
| Left over | **180.77** |
| April payment plus the left over | 3,280.89 |
| Waves 4 to 6 | 3,783.06 |
| Short | **502.17** |
| JLCCNC delivery, in no total | 87.32 |
| Import VAT on the German motor order, in no total | about 54 |
| Short with both | **about 643**, before the missing parts in 1 |

Wave 6 is £626.65. Waves 4 and 5 alone, with the JLCCNC delivery, fit the money by £37.16, before the German VAT and the missing parts. The owner has said Wave 6 stays on 6 Sep and shifts cover the gap (D-505).

## Proposal: stages instead of phases (owner's idea, 25 Dec 2026; **structure 2 chosen, D-533**)

The owner's stages: benchtop, drilled, structural assembly, mechanical assembly, electronic assembly, first moves, pneumatic assembly, full system test, enclosure and commissioning ("a rough guide"). Read here as: "drilled" = the steel and plates cut and drilled. The cabinet is still built on the bench in February and March, as now, and goes on the machine in August.

**The air panel (owner: "we might have enough on the panel").** As designed, yes. The D-410 panel has the shutoff, the 6 bar regulator and filter, the fine filter, the 1.0 bar seal regulator, the pressure switch and four 3/2 valves. The spindle needs release, return and dust-removal air through valves, plus the seal (`v6-part-a-checks.md`, reported by Antigravity; nobody has opened Jianken's manual). That is three valves and one spare. **As priced, no:** `P01` (£10.09) is one generic filter regulator, so the shutoff, fine filter and 1.0 bar regulator are not in the money; `P02` and `P03` are also stand-in prices; `P06`'s threads are swapped against the SMC ports; about 10.4 m of 6 x 4 tube is needed before the panel leg, 10 m is bought. `P07` already holds a filter regulator and a fine filter (£56.97) that do the same jobs as two parts of the panel: buy one set, not both. All of `P01`, `P02`, `P03`, `P05`, `P06` therefore goes with the compressor.

**Orders by stage** (structure 2; prices from `docs/bom.csv`, none looked up again)
| Order | Week | Stage | Lines | £ | Money left |
|---|---|---|---|---|---|
| 1 | 18 to 24 Jan | Benchtop; steel to drill | Wave 1 without `M15`, `M16`; plus `E10`, memory and disk (**not priced**) | 1,170.19 | 1,329.81 |
| 2 | 25 to 31 Jan | Electronics | Wave 2 plus `E25`, wire (**not priced**), about £54 import VAT | 628.61 | 701.20 |
| 3 | 1 to 7 Mar | Structure | Wave 3 without `E25`; plus `S03`, cast-in parts and mould board (**not priced**) | 589.58 | 111.62 |
| 4 | 26 Apr to 2 May | Mechanics | Wave 4 plus `M15`, `M16`, JLCCNC delivery £87.32 | 1,216.41 | 1,995.33 |
| 5 | 28 Jun to 4 Jul | Mechanics, first moves | `X20`, `X21`, `E14`, `X26`, `E38`; rail seat epoxy (**not priced**) | 196.79 | 1,798.54 |
| 6 | 16 to 22 Aug | Pneumatics and spindle | `S01`, `S02`, `S04`, `S05`, `P07`, `P01`, `P02`, `P03`, `P05`, `P06` | 1,880.17 | -81.63 |
| 7 | Sep or Oct | System test, commissioning | `M11`, `S06`, `S07`, `S13`, `X22`, `X23`, `X24`, `X28`, `A05`, `A12`, `X18` | 847.00 | -928.63 |
| 8 | Oct | Enclosure and coolant | `N01`, `N02`, `N03`, `E15`, `S10` | 453.14 | -1,381.77 |

Not in the table: the £40 mini PC (bought) and the £0 lines. The sum, £6,981.89, is the parts list without the mini PC, plus the delivery and the VAT. "Money left" counts £2,500 from January and £3,100.12 from April.

**Three structures**
| | 1. New names, same dates | 2. An order per stage (recommended) | 3. Stop at first moves |
|---|---|---|---|
| Spindle and air ordered | 28 Jun | 16 to 22 Aug, once the frame and axes are together | when the October loan comes |
| First moves | about 12 Sep | about 12 Sep | about 12 Sep |
| Everything finished (estimate, 5 h a week) | about late Nov | about late Nov | about Jan or Feb 2028 |
| Extra money needed | £82 by 4 Jul, £708 by 12 Sep, £1,382 in all | £82 by 22 Aug, £1,382 in all by Oct | none before October, then £1,382 |
| Main risk | £1,880 is spent on the spindle and air before the machine is known to go together; the spindle waits for weeks untested | the spindle arrives about 14 Sep, so a delay moves the system test | longest wait; a spindle ordered in early October meets the Chinese holiday (1 to 7 Oct) |

All sums are before the unpriced parts. January has only £111.62 for the memory, disk, cast-in parts, wire and mould board.

**Finishing in October does not fit the present hours.** Commissioning is four weeks in the timeline and came straight after first moves; air, the system test, the rack and the enclosure now come in between (two weeks each, estimated).

**Open:** can the splash tub (`N02`) and rack (`A12`) go in with the gantry on (4.12)? If not, they move to order 4 or 5, about £365 at most. `A12`'s sheet metal is priced with its delivery shared with `M12` (order 4); ordered later it pays its own.

## Air set for order 6: best value, chosen 26 Dec 2026 (D-540)
The owner asked for the most value for money. This replaces the £318.42 set proposed earlier the same night. Prices including VAT, read live on the shops' pages by curl on 26 Dec. **In `docs/bom.csv` since D-540:** order 6 £1,939.96, all orders £7,222.97.

| Part | Model | GBP |
|---|---|---|
| Lockable shutoff that vents, 1/4 BSP | [Shako SHV-02](https://www.solenoid-valve.world/shv) | 16.21 |
| Filter regulator, 5 um, 0.4 to 8.6 bar | [Clarke CAT190](https://www.sitebox.ltd.uk/clarke-cat190-14-miniature-airline-filterregulator-with-gauge-code-3120507-oclarke_3120507) | 23.99 |
| Fine filter, 0.01 um | [Clarke CAT181](https://www.sitebox.ltd.uk/clarke-cat-181-compact-coalescing-filter-code-3120198-oclarke_3120198) | 32.98 |
| Sitebox delivery (VAT not stated) | - | 5.95 |
| Seal air regulator, 0.05 to 2 bar, with gauge | [Shako NR200, 2 bar version](https://www.solenoid-valve.world/nr200bg) | 16.39 |
| Pressure switch, normally open, 1 to 10 bar | [GLFLOW QPM11-NO](https://www.amazon.co.uk/dp/B0HX56HSHX) | 6.92 |
| 4 valves 3/2 normally closed, 24 V, 4.8 W, 200 mA, 1.5 to 8 bar, 16 mm2 (4 x 9.99) | [Heschen 3V210-08](https://www.amazon.co.uk/dp/B072ZX8QNF) | 39.96 |
| Fittings: 15 of 6 mm to R 1/4, 5 of 8 mm to R 1/4 (counts are an allowance until the panel is drawn) | [Connexion GPC602, GPC802](https://www.solenoid-valve.world/gpc) | 20.05 |
| 5 silencers | [Shako EN-01](https://www.solenoid-valve.world/en-ev-es-ep-ec) | 3.80 |
| Tube 6 x 4, 25 m | [Shako PU-0640](https://www.solenoid-valve.world/pu-pneumatic-tubing-4-12mm) | 10.51 |
| Tube 8 x 5, 5 m, compressor to panel (2 left) | [TEN-HIGH](https://www.amazon.co.uk/dp/B081DHJWQZ) | 6.10 |
| **Total** | | **182.86** |

It replaces `P01`, `P02`, `P03`, `P05`, `P06` and the two filters inside `P07`: £149.57 today, so order 6 rises by £33.29 to £1,939.96. `P07` then holds only the compressor, £304.90.

**What the prices in the list today are for:** real products, read on AliExpress (8 Dec, logged in) and Amazon (2 Dec), but not the SMC parts the lines name. `P01` £10.09 is one AW2000-02 filter regulator, and the line needs four parts. `P02` £39.16 is four 3V1-06 valves (opening 1.2 mm from a reseller's listing). `P03` £9.29 is a QPM11 switch. `P05` is tube. `P06` has the threads the wrong way round.

- **Valves:** the same figures as the Shako `BM320` (£25.69 each): 1.5 to 8 bar, 1/4 port of 16 mm2, plug included. 200 mA is under the 300 mA of a Mesa output. A valve for the seal air goes before the 1 bar regulator, never after it.
- **Pressure switch:** IN10 must switch on when the air is good, so it must be the normally open type (`QPM11-NO`), and the 0.1 to 1 MPa version: there is also one for 0.02 to 0.1 MPa. **Correction:** the first version of this section said the QPM11 was too low; that is only the other version. No reviews on this listing; 1/8 or 1/4 thread is unclear in its title. Check it against the gauge when it arrives.
- **Not saved on:** the fine filter and the seal regulator, which protect the bearings of a £1,154.36 spindle.
- **Genuine SMC, as drawn (D-410):** £595.08 plus delivery (not seen; read by Antigravity only). The exact codes are not stocked in the shops that could be read; valves only with M5 ports, to order.
- **Not checked:** air flow the spindle seal uses (ask Jianken), speed of the tool release, thread type of the Clarke parts, fit on the 320 x 320 panel. **The panel in the model must be redrawn from the makers' files** if this set is chosen.
- Most Shako prices are shown as sale prices: read them all again in August.

## Ready for the change to stages (119th session, 25 Dec 2026)

**26 Dec: carried on in the same session. The cast-in parts below are decided (D-534, D-535); the final list is `docs/phase1-schedule.md`.**

**The eight orders, checked by script against `docs/bom.csv`:** 104 lines, each in one order; the sums equal the table above before its extras (order 2 without the VAT, order 4 without the delivery). The other 18 lines cost nothing or are bought (`E02`).
```
1: T02 T03 T04 T05 T06 T07 T09 T10 T11 T12 T13 T18 T19 G16 X01 X02 X05 X06 X10 E01 E05 E07 E08 E09 E13 E17 E18 E21 M10 E10   = 1,170.19
2: E04 E06 E12 E23 E24 E31 E32 E34 M09 M14 E35 E36 E37 E25   = 574.61
3: G17 F10 F17 F18 F01 F02 F12 F03 F04 F06 F22 F23 F24 X09 X25 X27 E28 S03   = 589.58
4: M01 M02 M03 M05 M08 M13 M12 M17 M18 M15 M16   = 1,129.09
5: X20 X21 E14 X26 E38   = 196.79
6: S01 S02 S04 S05 P07 P01 P02 P03 P05 P06   = 1,880.17
7: M11 S06 S07 S13 X22 X23 X24 X28 A05 A12 X18   = 847.00
8: N01 N02 N03 E15 S10   = 453.14
```

**New lines to propose with the final orders** (the last IDs used are `E38`, `F34`, `X28`): memory and disk, order 1; 48 V wire and screened signal wire (runs C11, C54, C71), order 2; M20 gland for the mains flex and a 14 mm HSS bit (`owner-todo.txt`), order 2 or 3; cast-in parts and more mould board, order 3; Z brake cable (C21, about 3.5 m, moving), rail seat epoxy and the missing screws, order 5. Lines whose size is not decided go in without a price, so they show as "to price". Also to propose: `X09` (glasses, masks) moves to order 1, because sawing starts on 18 Jan; `E22` is deleted (D-91); the JLCCNC delivery (£87.32) and the import VAT become lines, so the totals are true.

**The import VAT is £60.19,** 20 % of `E04` + `M09` + `M14` as listed (£300.93), the same figure as in the old run-up page. The "about £54" above is out of date.

**Cast-in parts: what the repo already holds, to put to the owner**
| Part | Found | Suggestion (not decided) |
|---|---|---|
| 8 M8 inserts, fixture plate | D-237, D-239: M8 x 24 hex connector nuts, A2 (£7.52 for 10, Nov) with M8 x 8 screws as back plugs (£10.45 for 10, Nov) | The same parts |
| Their screws, in `X21` | **M8 x 45 is too long for that insert.** `v6_fasteners.py` line 171 puts the head at Z 156; the plinth top is at Z 140 (`v61_boxes_2026-12-25.json`), so the screw reaches 29 into an insert that is 24 long and plugged | M8 x 30, which reaches 14 in, as D-238 had it |
| 12 M8 studs, base plate | Only "M8 upward studs" (D-383). Studs 1 and 4 must move to Y 120 | Countersunk screws from below with a nut each, flush like `X25`. The length waits for the mould drawing: the floor is only 30 thick beside the plinths |
| 10 M4, rack rails | The two 20 x 6 strips are in `G16`; ten M4 x 20 screws are in `X18` | Tap the strips M4; no other part |
| 8 M5, cylinder mounts | Nothing bought or modelled | M5 hex connector nuts, the same kind as the M8 |

**Weeks for orders 7 and 8, to propose:** order 7 on 6 to 12 Sep (the old Wave 6 week), order 8 on 27 Sep to 3 Oct. Both depend on the job or the loan (D-532).

**Generators: what must change.** Keep `stage` as the stage's name and add a column `order` (1 to 8, empty for what is not bought).
- `gen_bom_md.py`: sums by `stage` 1 and 2; its budget and warning text is old. It opens files without an encoding, so on Windows it needs `PYTHONUTF8=1`.
- `gen_phase1_xlsx.py`, `gen_phase1_cost.py`: keep only `stage` 1. Both must take all lines, grouped by order.
- `build_open_links.py` and `open_links_template.py`: `phase` and `--phase` become the order.
- `gen_wave1_sheet.py`: finds the schedule row starting `| 1 | 1 |` and the title says Wave 1. It could read `order` from the CSV instead and still compare its total with the schedule.
- `bom_hook.py` runs all five after an edit of `docs/bom.csv` with the Edit tool only, not after a script.

**Prices asked of Antigravity on 25 Dec, 23:33** (check the answers by curl before use; do not ask again):
- `20261225233252-6380b0`: memory, disk, 48 V wire, signal wire, Z brake cable.
- `20261225233303-bbb87d`: air panel, SMC against cheaper parts, fittings and tube; `P07`'s two Clarke filters.
- Answers: `C:/Users/FQN/claude-antigravity/outbox/<id>.json`. If one is missing: `node C:/Users/FQN/claude-antigravity/ask.mjs --wait <id>`.
- Before these, no live price for the real SMC parts was in the repo or found in the old chats searched. eBay blocked the memory search of 23 Dec.

## Every line

### Wave 1: 31 lines, £1,177.03

| ID | Part | £ | Needed first | Settle or measure before | Lead time | Verdict |
|---|---|---|---|---|---|---|
| T02 | Anti-vibration feet | 12.19 | 18 Jan: bench | legs are cut to the real foot height | RS | ok; £12.19 alone is under free RS delivery |
| T03 | CLS timber 38 x 89 x 2.4 m | 46.55 | 18 Jan: bench | - | local or Amazon | ok |
| T04 | CLS timber 38 x 63 x 2.4 m | 7.50 | 18 Jan: bench | - | local or Amazon | ok |
| T05 | Hardwood plywood 18 mm 2440 x 1220 | 77.10 | 18 Jan: bench | ask B&Q about the narrow waste strip | cut in store | ok |
| T06 | Hardwood plywood 12 mm 2440 x 1220 | 27.65 | 18 Jan: bench | ask B&Q about the narrow waste strip | cut in store | ok |
| T07 | M8 x 120 bolts + nuts, washers, M8 barrel nuts | 32.02 | 18 Jan: bench | - | local or Amazon | ok |
| T09 | M10 × 25 hex-drive threaded wood inserts, zinc-plated carb | 6.99 | 18 Jan: bench | - | local or Amazon | ok |
| T10 | Steel corner braces + angle brackets | 7.48 | 18 Jan: bench | - | local or Amazon | ok |
| T11 | Wood screws 5 x 70, 4 x 30, 4 x 40, 6 x 150 | 25.87 | 18 Jan: bench | - | local or Amazon | ok |
| T12 | PVA wood glue D3/D4, 1 L | 11.99 | 18 Jan: bench | - | local or Amazon | ok |
| T13 | Yacht varnish 750 ml | 23.98 | 18 Jan: bench | - | local or Amazon | ok |
| T18 | Bench door hardware | 23.96 | 18 Jan: bench | hinge price not confirmed | local | ok |
| T19 | Door stops | 3.60 | 18 Jan: bench | - | local or Amazon | ok |
| G16 | Type_0_v6 frame hollow sections & 20×6 flat bar | 147.93 | 25 Jan: measured | 1.6 holes and lengths | collect, Swansea | ok |
| X01 | Dial test indicator + magnetic base | 21.09 | 25 Jan: measure the tubes | - | X01 AliExpress, rest UK | ok |
| X02 | Precision level 200 mm | 35.94 | 25 Jan: measure the tubes | 1.7 sensitivity | AliExpress | ok |
| X05 | Steel straightedge 500 mm | 49.97 | 25 Jan: measure the tubes | - | X01 AliExpress, rest UK | ok |
| X06 | Feeler gauge set | 5.19 | 25 Jan: measure the tubes | - | X01 AliExpress, rest UK | ok |
| X10 | Engineer's square 300 mm | 9.58 | 25 Jan: measure the tubes | - | X01 AliExpress, rest UK | ok |
| E01 | Mesa 7i76EU | 257.74 | 25 Jan: LinuxCNC | 1.2 output current | USA | ok |
| E05 | 24 V DC PSU, DIN rail | 27.62 | 8 Feb: cabinet | - | about 17 days, China | ok |
| E07 | Contactors with 24 V coil, two in series | 54.38 | 8 Feb: cabinet | 1.1, 1.2 coil current | AliExpress | ok: every fix on the table still uses two contactors |
| E08 | E-stop buttons 2 NC | 11.80 | 8 Feb: cabinet | 1.1 | AliExpress | ok, same reason |
| E09 | EMC filter for VFD | 10.19 | Late Jul: spindle test | - | AliExpress | early, harmless (£10.19) |
| E13 | DIN rail, terminals, end stops, ferrules + crimper, wire | 47.86 | 8 Feb: cabinet | E18: 2.4 heat | AliExpress | ok |
| E17 | MCBs | 12.17 | 8 Feb: cabinet | E18: 2.4 heat | AliExpress | ok |
| E18 | Cabinet filter fan 120 mm | 17.97 | 8 Feb: cabinet | E18: 2.4 heat | AliExpress | ok |
| E21 | Reset button 22 mm green | 4.51 | 8 Feb: cabinet | 1.1, 1.2 has 2 NO contacts | AliExpress | ok if the page still says 2 NO |
| M10 | NEMA 24 closed-loop stepper with 24 V brake | 127.92 | 8 Feb: cabinet | 1.4 out of stock 25 Dec | China | ok |
| M15 | HTD-5M timing pulleys 20T, 15 mm belt, 10 mm bore | 17.16 | 19 Jul: Y axis | 1.5 bore 10 | AliExpress | **early:** 6 months before use. Could be Wave 4 |
| M16 | HTD 300-5M-15 timing belts, 15 mm wide, 60T | 11.13 | 19 Jul: Y axis | - | AliExpress | **early:** as M15 |

### Wave 2: 13 lines, £572.04

| ID | Part | £ | Needed first | Settle or measure before | Lead time | Verdict |
|---|---|---|---|---|---|---|
| E04 | 48 V PSU StepperOnline S-500-48 | 54.04 | 8 Feb: cabinet | 2.2 braking | Germany | ok |
| E06 | E-stop contact blocks | 18.90 | 8 Feb: cabinet | 2.6 fits the real contactors | TLA, open from 4 Jan | ok: comes before the cabinet is built |
| E12 | Open electronics backplate 820 × 330 × 2 mm galv steel + 2 | 83.20 | 8 Feb: cabinet | 2.4 vents | metals4U | ok |
| E23 | Coolant pump relay | 11.12 | 8 Feb: cabinet | - | Amazon | ok |
| E24 | USB-RS485 adapter for the VFD link | 16.31 | Late Jul: spindle test | 5.3 drive link | Amazon | early, harmless (£16.31) |
| E31 | Wago 221-415 5-way lever connectors | 14.40 | 8 Feb: cabinet | - | UK | ok |
| E32 | Slotted PVC trunking with lid, 4 pieces of 2 m | 22.68 | 8 Feb: cabinet | price per metre or per piece | TLA | ok |
| E34 | HMI console controls | 22.98 | 8 Feb: cabinet | - | UK | ok |
| M09 | NEMA 24 closed-loop stepper + driver about 4 Nm | 212.68 | 8 Feb: cabinet | 2.1 torque | Germany; import VAT about £54 in no total | ok |
| M14 | CL57T V4.1 closed-loop driver | 34.21 | 8 Feb: cabinet | 2.1 torque | Germany; import VAT about £54 in no total | ok |
| E35 | Mains plug and flex, earth wire, network cable | 25.34 | 8 Feb: cabinet | 2.3 plug; measure to the socket | TLC | ok |
| E36 | X and Z motor extension cables, 4.7 m | 44.00 | 16 Aug: machine wiring | length | Germany | early, but shares the motor delivery |
| E37 | 24 V fuse terminals and 2 A fuses | 12.18 | 8 Feb: cabinet | - | UK | ok |

### Wave 3: 18 lines, £570.16

| ID | Part | £ | Needed first | Settle or measure before | Lead time | Verdict |
|---|---|---|---|---|---|---|
| E28 | EMC gland M20 for the spindle cable screen | 11.41 | 16 Aug: machine wiring | 9.5 mm cable fits | RS | early, harmless (£11.41) |
| E25 | TVS diode for the Z brake coil | 2.57 | 8 Feb: brake test on the bench | - | RS | **late:** ordered as the bench tests end. Wave 2 |
| G17 | 6 mm steel base plate 810 × 710 | 115.20 | 1 Mar: frame bolted to it | 3.1, 3.6 | local, Swansea | ok |
| F10 | EG pouring mould stock | 66.38 | 1 Mar: mould | 3.2, 3.3 | B&Q | **too little:** 1.28 m² bought, 2.98 m² assumed; no V6 drawing |
| F17 | Mixing paddle for corded drill | 5.99 | 22 Mar: test bricks | 3.4, 3.5; F18: 3.9 | UK | ok |
| F18 | Silicone | 10.98 | 22 Mar: test bricks | 3.4, 3.5; F18: 3.9 | UK | ok |
| F01 | Main EG epoxy | 177.02 | 22 Mar: test bricks | mix sums, 5.62 to 6.78 kg of 7.18 | 2 to 3 days | ok |
| F02 | Epoxy for the Type_0_v6 monolithic EG base and test bricks | 0.00 | 22 Mar: test bricks | mix sums, 5.62 to 6.78 kg of 7.18 | 2 to 3 days | ok |
| F12 | Release agents | 13.54 | 22 Mar: test bricks | 3.4, 3.5; F18: 3.9 | UK | ok |
| F03 | Coarse aggregate | 50.00 | 22 Mar: test bricks | 3.4, 3.5; F18: 3.9 | UK | ok |
| F04 | Medium + fine | 12.76 | 22 Mar: test bricks | 3.4, 3.5; F18: 3.9 | UK | ok |
| F06 | Filler | 32.75 | 22 Mar: test bricks | 3.4, 3.5; F18: 3.9 | UK | ok |
| F22 | Curing tent | 4.99 | 22 Mar: test bricks | 3.7 heater is short by about 40 W | UK | ok |
| F23 | Tent heater | 0.00 | 22 Mar: test bricks | 3.7 heater is short by about 40 W | UK | ok |
| F24 | Thermostat controller with remote probe | 28.89 | 22 Mar: test bricks | 3.7 heater is short by about 40 W | UK | ok |
| X09 | PPE | 25.40 | 18 Jan: sawing and drilling | - | UK | late for the bench unless glasses and masks are already here |
| X25 | Countersunk screws, Y frame to steel base plate | 3.98 | 1 Mar: frame bolted to plate | - | Westfield | ok |
| X27 | Cutting oil for drilling and tapping, 400 ml | 8.30 | 1 Mar: drilling steel | - | UK | ok |

### Wave 4: 9 lines, £1,100.80

| ID | Part | £ | Needed first | Settle or measure before | Lead time | Verdict |
|---|---|---|---|---|---|---|
| M01 | HGR20 rail set Y | 30.53 | 19 Jul: Y axis | 4.1, class H | 30 to 45 working days by sea | ok |
| M02 | HGR20 rail set X | 30.53 | 19 Jul: Y axis | 4.1, class H | 30 to 45 working days by sea | ok |
| M03 | HGR15 rail set Z | 22.08 | 19 Jul: Y axis | 4.1, class H | 30 to 45 working days by sea | ok |
| M05 | Ballscrew sets Type_0_v6 | 472.06 | 19 Jul: Y axis | 4.1, 4.8 end machining | 30 to 45 working days by sea | ok |
| M08 | Flexible couplings D25L35 | 6.56 | 19 Jul: Y axis | 4.2, 4.8 | 30 to 45 working days by sea | ok |
| M13 | Motor mounts with fixed bearing | 25.87 | 19 Jul: Y axis | 4.2, 4.8 | 30 to 45 working days by sea | ok |
| M12 | Type_0_v6 JLCCNC CNC & sheet-metal pack | 229.31 | 19 Jul: Y axis | 4.1 to 4.11 | JLCCNC, about 6 to 11 days plus DHL | ok |
| M17 | V6 Mod Y-Roller plates, 6061-T6 | 195.75 | 19 Jul: Y axis | 4.1 to 4.11 | JLCCNC, about 6 to 11 days plus DHL | ok |
| M18 | V6 Mod X-Roller plates, 6061-T6 | 88.11 | 19 Jul: Y axis | 4.1 to 4.11 | JLCCNC, about 6 to 11 days plus DHL | ok |

### Wave 5: 13 lines, £2,055.61

| ID | Part | £ | Needed first | Settle or measure before | Lead time | Verdict |
|---|---|---|---|---|---|---|
| S01 | Jianken JGL-80/2.2R24-20 ATC spindle | 1154.36 | Late Jul: spindle test | 5.1, 5.4 pull stud, glycol | about 21 working days | ok |
| S02 | VFD 2.2 kW Sensorless Vector | 171.29 | Late Jul: spindle test | 5.3 | Amazon UK | ok |
| S03 | 80 mm spindle clamp standalone | 21.99 | Before M12 is ordered (26 Apr) | 4.4 is the measuring itself | Amazon UK | **late:** Wave 3 |
| S05 | Spindle cooling loop | 55.95 | Late Jul: spindle test | 5.5; measure the pump on arrival | Amazon, eBay | ok |
| X18 | Type_0_v6 wet-zone A2 stainless fasteners | 27.81 | Phase 2: rack, splash tub, coolant ring | 5.6 | Westfield | **wrong phase:** all its screws hold Phase 2 parts |
| X20 | Rail screws M5 x 20 socket cap | 5.38 | 19 Jul: Y axis | 5.6 counts | Westfield | ok |
| X21 | Type_0_v6 structural 12.9 fasteners | 65.21 | 19 Jul: Y axis | 4.10, 5.6 counts; some screws still missing | Westfield | ok |
| E10 | Inductive proximity switches M8, PNP normally closed, 24 V | 21.45 | 8 Feb: bench tests 5 and 14 | 4.6 trip point | AliExpress | **late:** ordered 28 Jun. Wave 1 or 2 |
| E14 | Cable chains X and Y | 59.18 | 16 Aug: machine wiring | cable routes | China / igus | ok |
| S04 | Screened 4-core chain cable 1.5 mm², igus CF140.15.04.UL,  | 44.10 | 16 Aug: machine wiring | cable routes | China / igus | ok |
| X26 | Threadlocker, rail and screw grease, spindle water antifre | 51.48 | 19 Jul: Y axis | 5.4 glycol allowed | UK | ok |
| E38 | Flexible earth wire for the gantry, 4 mm2, 5 m | 15.54 | 16 Aug: machine wiring | - | UK | ok |
| P07 | Air compressor, regulator and fine filter | 361.87 | Late Jul: spindle test | 5.1 seal air flow | Einhell back in stock 22 Jan | right wave, but **does not work alone:** no valve, no hose, no seal regulator |

### Wave 6: 8 lines, £626.65

| ID | Part | £ | Needed first | Settle or measure before | Lead time | Verdict |
|---|---|---|---|---|---|---|
| M11 | Table fixture plate 6082 450 × 280 × 25 | 183.71 | 13 Sep: squaring the spindle to it | 6.1; drilled to match the cast inserts | cut to size, UK | right after the pour, but **tight:** ordered the week before it is needed |
| S06 | ISO20 ER16 holders with pull studs | 82.32 | 27 Sep: first cuts | 5.4, 6.3 pull stud | AliExpress | tight: 3 weeks |
| S07 | ER16 collet set | 16.06 | 13 Sep: holds the dial for squaring | - | Amazon UK | tight, as M11 |
| X22 | Digital outside micrometer 0-25 mm, 0.001 mm | 29.99 | 4 Oct: accuracy check | - | Amazon UK | ok |
| X23 | 3D touch probe, 6 mm shank, NPN normally closed | 67.59 | 4 Oct: accuracy check | 6.2 signal type | AliExpress | ok |
| X24 | Workholding and cutting tools | 198.12 | 27 Sep: first cuts | 6.1 vise holes | UK and AliExpress | ok |
| S13 | Extra ER16 collets, 6 mm | 21.36 | 27 Sep: first cuts | 6.1 vise holes | UK and AliExpress | ok |
| X28 | 8 mm H7 machine reamer | 27.50 | 27 Sep: first cuts | 6.1 vise holes | UK and AliExpress | ok |

### Phase 1, in no wave: 14 lines, £40.00

| ID | Part | £ | Needed first | Settle or measure before | Lead time | Verdict |
|---|---|---|---|---|---|---|
| F14 | Vibration table | 0.00 | in its build step | - | own or home made | ok |
| F16 | Temperature logging | 0.00 | in its build step | - | own or home made | ok |
| F19 | Mould helpers | 0.00 | in its build step | - | own or home made | ok |
| M04 | HGW20CC | 0.00 | with their set | - | in M01 to M05 | ok |
| M06 | BK12 + BF12 end supports, C5 | 0.00 | with their set | - | in M01 to M05 | ok |
| M07 | Steel nut housings | 0.00 | with their set | - | in M01 to M05 | ok |
| E02 | Mini-PC | 40.00 | 25 Jan: LinuxCNC | - | bought | bought, but **no memory or disk**, and neither has a line |
| E03 | Monitor + keyboard + mouse | 0.00 | in its build step | - | own or home made | ok |
| E27 | Homing sensor brackets + trigger flags | 0.00 | 19 Jul: Y axis | 4.6 | printed | ok |
| T01 | Bench | 0.00 | in its build step | - | own or home made | ok |
| T15 | Cable grommet for the bench top | 0.00 | in its build step | - | own or home made | ok |
| T16 | Bench fit-out parts | 0.00 | in its build step | - | own or home made | ok |
| T17 | Base support pads | 0.00 | in its build step | - | own or home made | ok |
| F34 | Y1/Y2 PETG belt covers | 0.00 | 19 Jul: Y axis | - | printed | ok |

### Phase 2, in no wave: 16 lines, £738.28

| ID | Part | £ | Needed first | Settle or measure before | Lead time | Verdict |
|---|---|---|---|---|---|---|
| A01 | ISO20 tool forks | 0.00 | Phase 2 | 4.6 | printed | ok; count says 8 for 14 tools |
| A05 | Tool length setter | 16.49 | Phase 2; useful from the first tool change | - | AliExpress | owner could want it in Phase 1 |
| P01 | SMC FRL + shutoff + coalescer + 1.0 bar air-seal reg | 10.09 | Late Jul: spindle test | 5.1 | SMC, not priced | **split:** the 1 bar seal regulator is needed for Phase 1; price is a placeholder |
| P02 | 24 V solenoid valves | 39.16 | Late Jul: spindle test | 5.2 interlock | SMC, not priced | **split:** one valve is needed for Phase 1; price is a placeholder |
| P03 | SMC ISE30A-01-N digital air pressure switch | 9.29 | Phase 2 | - | SMC | price is a placeholder |
| P05 | Push-fit tubing and fittings 6/8 mm | 17.08 | Late Jul: spindle test | 5.1 | UK | **wrong phase:** the spindle needs hose and fittings |
| P06 | Push-in fittings | 16.98 | Late Jul: spindle test | 5.1 | UK | **wrong phase:** the spindle needs hose and fittings |
| E22 | 5 V DC PSU | 0.00 | never | - | - | dropped in D-91: delete the line |
| E15 | Enclosure door switch | 8.49 | 27 Sep: first cuts | - | - | see guard: belongs with whatever guards the first cuts |
| N01 | Enclosure frame & bellows | 184.62 | Phase 2 | - | UK / printed | ok |
| N02 | Enclosure & splash tub panels | 188.78 | Phase 2 | 4.12 tub under the gantry; who cuts it | MDP, PlasticSheets | **open:** the tub may need to go in before the gantry; the doors are the only guard |
| N03 | LED light | 11.59 | Phase 2 | - | UK / printed | ok |
| N04 | Enclosure fit-out parts | 0.00 | Phase 2 | - | UK / printed | ok |
| A12 | Type_0_v6 14-tool sliding ATC kit | 176.05 | Phase 2, but its fixings are cast in April | 3.1, 4.12 | JLCCNC, 11 days | ok if the fixings are settled before the pour |
| S10 | Flood-coolant loop | 59.66 | Phase 2 | 5.5 | UK | ok |
| S11 | KSS 80mm Coolant Ring | 0.00 | Phase 2 | 4.6 | printed | ok |
