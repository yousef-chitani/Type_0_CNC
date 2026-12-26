# What to lift from the TRAK 2OP and similar mills (25 Dec 2026)

**Nothing here is decided.** No BOM, CAD, LinuxCNC or safety change was made.
Every feature below was read in the source named in brackets (list at the end). "Not checked" means just that.

## The 2OP is the same class of machine as Type_0

| | TRAK 2OP [1] | Type_0 (`requirements.md`, D-476) |
|---|---|---|
| Floor area | 762 x 1219, **0.93 m²** | 1035 x 910, **0.94 m²** |
| X, Y, Z travel | 356 x 305 x 432 | work area 400 x 250, Z 220 |
| Table | 457 x 381 | 450 x 280 |
| Spindle | BT30, 3 hp, 6,000 rpm (5,000 in the older manual [2]) | ISO20, 2.2 kW, 24,000 rpm |
| Tools | 8, hidden behind the table | 14, hidden behind the work |
| Mass | 1,281 kg | not added up for V6 |

Same floor space and nearly the same work area. The 2OP is far heavier and has twice the Z. Its good ideas are about setup and daily use, and most cost Type_0 little.

## A. Take now: software and habits, no new parts

| # | Idea | How they do it | Type_0 today | Proposal |
|---|---|---|---|---|
| A1 | **The table has a known zero** | 4 locating holes in the table; a program can store the distance from the front-left one to its X and Y zero [2, 3.4.7]. The operator still drives to that hole by hand and applies the numbers, so ours can go one better | The plate has 32 x Ø8 H7 dowel holes (`M11`), but nothing in the control knows where they are. Zero-point system deferred (D-385) | Name one dowel hole "plate zero". Probe it once at commissioning and give it its own fixed work offset. Set the vise against 3 dowels (they are in `X24`): it comes off and goes back without probing again. How well this repeats depends on the home sensors: measure it |
| A2 | **Turn a knob to run the program** ("TRAKing") | The handwheel drives the program: turn to advance, stop turning and it stops. Three speed limits. You can switch to normal running part-way [2, 10.2] | No handwheel, but the keyboard has a **feed knob** (D-479) | A "prove" mode where the feed knob drives the program. LinuxCNC has the input for it: `motion.adaptive-feed` with `M52 P1`; negative values run the path backwards [3]. Not checked: how the knob's pulses reach HAL. Try it in the simulator first |
| A3 | **Wrong-tool check before start** | On loading a program it compares the tool table with the program. Same number, diameter and description: keep the length. Different: wipe the length and warn [4, v2.00] | `tool.tbl` only, no check | A small script that compares the tools written in the CAM file with `tool.tbl` and refuses to start on a mismatch. Matters more with 14 tools |
| A4 | **Tools enter only through the spindle** | "Never manually load tools directly into the ATC" [2, 4.9] | No rule written | Adopt it. The control always knows what sits where, every pull stud is tested in the spindle first, and the rack needs no access from behind |
| A5 | **The rack moves only with the door shut** | Same [2, tool loading] | Door and rack are separate inputs (`io-list.md`) | One condition in the Phase 2 tool-change logic |
| A6 | **Warm-up on request** | Haas: spindle idle over 4 days, run the 20-minute warm-up [5, 4.2] | Run-in is planned; nothing remembers idle time | Store the last spindle run; ask for the warm-up when it is too old. Take times and speeds from the Jianken manual, not Haas |
| A7 | **Parking position for moving** | X centre, Y to the front, Z down, one plug, one air hose; check the tram after every move [2, 4.3] | "Shed for now" (D-90), no move procedure | A `PARK FOR MOVE` macro and a one-page checklist |

## B. Small parts: decide before the enclosure is built (Phase 2)

| # | Idea | How they do it | Type_0 today | Proposal |
|---|---|---|---|---|
| B1 | **One pump also washes the tool changer's mouth** | The cutting pump feeds flexible lines at the enclosure's base that keep chips away from where the ATC comes out [2, 3.4.10] | All coolant leaves the spindle collar. The rack's flexible curtain (D-423) is the only barrier | A tee and two low jets: one along the curtain, one from the front towards the rear drain. The floor already slopes that way (D-397). **Needs the pump's real flow first** (measure `S05`, D-509): the collar must not starve |
| B2 | **Chips lift out in a tray** | 2OP: lift the pan and pull it forward [2, 3.4.14]. Datron M8Cube: roll-out tray [6]. Datron neo: container under the table [7] | Chips stay on the tub floor until scooped out; only the strainer catches them | Loose thin trays in the gutter round the plinth, open or perforated towards the drain, lifted out through the front doors. No mould change. Check the height under the rack's path in the model |
| B3 | **The machine's light says what it needs** | 2OP, one green lamp: steady = running, **1 flash a second = waiting for you**, 3 a second = fault (M11 model [9, 2.4.13]). Haas adds flashing red = fault [5, 2.3.2]. Datron puts the colours in LED strips under the gantry cover [6] | One white work light (`N03`), no status light | Copy the 2OP: one green lamp or LED strip, one output, three flash patterns. Colours (white, green, red) would take about 3 outputs; 8 to 9 of 16 are used |
| B4 | **Compressed air inside the cabin** | Datron M8Cube: quick-disconnect fittings inside, regulator on the front [6] | Air stops at the panel under the bench | One bulkhead push-fit in the wet box, hole drawn before the panels are cut. Later uses: air gun, vacuum plate, air vise |
| B5 | **Lights and coolant switch themselves off** | Brother: automatic coolant off and work light off [8] | The spindle's cooling pump runs whenever the machine is on (`machine.hal`) | An idle timer: light off, then flood off. Leave the spindle's cooling loop alone |

## C. Worth a trial later

- **C1. A probe that never uses a tool pocket.** Datron fixes the touch probe to the Z axis, with a magnetic coupling that lets go in a crash [6]. Our probe `X23` is **wired** and made for a collet, which does not suit an automatic tool changer. A magnetic mount beside the spindle clamp, fitted by hand, would leave the cable alone. Check its reach against the coolant collar, the rack and the X and Y travel it costs. Re-measure its offset on the plate zero (A1).
- **C2. Heat growth measured, not modelled.** Brother corrects X, Y and Z for heat [8]. The simple version for us: touch the same tool on the setter (`A05`) cold and again after warm-up, and correct Z by the difference. `A05` still has no place in the design; this is one more reason to give it one.
- **C3. Stop, jog away, look, carry on.** Haas stores the position, lets you jog clear and returns by itself [5, 4.17]. Not checked whether LinuxCNC can do it safely.
- **C4. Ball locks on the plate.** Two or four quick clamps hold and locate in one action: 2,250 lb each at 35 in-lb of torque [1]. A1 gives most of the benefit free. Type_0 may be able to bore the receivers itself once it runs. Not checked: depth needed against the 25 mm plate on its plinth.
- **C5. Service reminders by running hours.** Brother has a maintenance notice [8]. Useful because the linear blocks have no grease fittings (D-440).

## D. Type_0 already does it, and the 2OP agrees
- Tools slide in from behind on linear rails, pushed by an air cylinder, hidden while cutting [2, 3.4.5]. Ours has 14 tools instead of 8.
- Air through the cone during a tool change [2, 3.4.1]: "cone clean" is in our cable and air schedule.
- Hold-to-release tool button at the spindle [2, 3.4.3]: ours is in Phase 1 (D-414).
- Bellows on two axes, steel covers where the heavy chips fall [2, 3.4.19].

## E. Not worth taking
- **Lift-up front door:** already looked at and dropped (D-476).
- **Automatic oiling:** goes against D-440.
- **A cut-out in the table for tall parts** (Datron M8Cube [6]): needs a new mould.
- **Alcohol as coolant** (Datron neo [7]): fire risk in a closed box in a shed.
- **A tool store outside the cabin** (Datron [6]): far too large here.

## F. Added from the wider search (Antigravity, 25 Dec; these checked at the source by Claude)

| # | Idea | How they do it | Type_0 today | Proposal |
|---|---|---|---|---|
| F1 | **The rack watches itself** | 2OP: a fault if the front and back switches are both on, if clamp and unclamp are both on, or if the tool carrier is not back within 2 seconds [9, errors 208, 218] | Not written yet (Phase 2) | The same three checks in the tool-change logic. No extra parts if the sensors are fitted anyway |
| F2 | **Teach one tool pocket, not 14** | Levil: set tool 1, enter the spacing along the row and to the second row, the rest is calculated [10] | 2 rows of 7, positions not set yet | Do this. It needs evenly spaced pockets, so check each pocket's error once |
| F3 | **What an open door does** | Tormach: axes stop and the spindle drops to 1,000 rpm at most; the owner can set that to 0. After closing, the axes wait for Cycle Start. The door unlocks on hold, stop or a manual tool change [11] | Door interlock (`E15`) still open; safety circuit under study | Input for that study only, not a proposal to change it. For us: 0 rpm with the door open |
| F4 | **Clear the fog before the door opens** | Röders: at the end a flap lets fresh air in while the extraction runs fast for a moment [12] | No mist extraction found in the decisions or requirements | At 24,000 rpm with flood coolant, expect mist. Leave room for one fan outlet and one flap in the enclosure panels |
| F5 | **Short, strong air blast for the taper** | Brother stores air and releases three times the usual amount only when needed [13] | Cone clean on a plain valve; compressor not chosen (`P07`) | A small air tank just before the valve. It may allow a smaller compressor, so settle it before choosing one |

Also reported, **not** checked by Claude: Haas can step a program line by line with the jog wheel (settings 103 and 104), a simpler form of A2. Brother washes tool holders with coolant thrown by compressed air. Tormach aims its coolant nozzle by tool length. Hermle covers each magazine pocket. Röders warns that evaporating coolant can cool the work area by more than 10 °C.

## Limits of this research
- Read directly: the 2OP brochure, its 2013 operating manual, its M11 software notes, and pages from Haas, Brother and Datron.
- The TRAK website could not be opened (expired certificate), so the newest 2OP model was only seen through its software notes, which show a 10,000 rpm version.
- The wider search covered Robodrill, Tormach, SYIL, Kira, Sugino, Kern, Hermle, Röders, Levil, Willemin and Penta. Little could be read on SYIL, Kira and Sugino. Full answer with links: `C:/Users/FQN/claude-antigravity/outbox/20261225231858-03a73f.json` (on the owner's PC, not in git).

## Sources
1. TRAK 2OP brochure F16879, 2017 (the owner's PDF), page 4.
2. TRAK 2OP Safety, Programming, Operating & Care Manual, P/N 28005, 2013: https://manualmachine.com/prototrak/m10/4713557-programming-manual/ (section numbers given)
3. LinuxCNC `motion(9)`: https://linuxcnc.org/docs/stable/html/man/man9/motion.9.html
4. 2OP TMX model M11 release notes: https://web.archive.org/web/20210506133836/https://www.southwesternindustries.com/documents/SWI/swi/Software/release-notes/2op_TMX_model_M11_Release_Notes.pdf
5. Haas Mill NGC Operator's Manual, 2020: https://www.haascnc.com/content/dam/haascnc/en/service/manual/operator/english---mill-ngc---operator's-manual---2020.pdf
6. Datron, M8Cube article: https://www.datron.com/resources/blog/5-things-you-didnt-know-about-the-datron-m8-cube/
7. Datron neo: https://www.datron.com/cnc-machines/datron-neo/
8. Brother Speedio feature pages: https://machinetool.global.brother/en-eu/sx1/feature/index.aspx and https://machinetool.global.brother/en-eu/mxd1/feature/index.aspx
9. TRAK 2OP M11 Installation, Maintenance, Service and Parts List Manual, P/N 28170: https://www.southwesternindustries.com/media/manuals/28170_manual.pdf
10. Levil WL-400 (distributor's copy): https://www.zacobria.com/levil-zacobria-desktop-cnc-milling-machine/pdf/levil-zacobria-desktop-cnc-milling-machine-wl-400-specifications.pdf
11. Tormach Door Lock Switch Kit, TD10573: https://tormach.com/media/asset/t/d/td10573_door_lock_switch_kit_1118a.pdf
12. Röders, high precision with emulsion: https://roeders.de/wp-content/uploads/ROE-High-precision-with-emulsion-EN-0926.pdf
13. Brother, energy page: https://machinetool.global.brother/en-us/contents/blue-technology/energy
