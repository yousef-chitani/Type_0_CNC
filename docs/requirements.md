# Requirements (updated 2 Dec 2026, V6: D-383 to D-414)

The V4 version (fixed gantry) is in git history, commit `a003892`. "Measured" means read from the live `Type_0_v6` model. Lengths in mm.

| Item | Requirement | Notes |
|---|---|---|
| Work area | **400 × 250** in X and Y (`D-79`, `D-344`) | Fixture plate 450 × 280 × 25 takes keyboard cases from 40 % to 1800 layout (`D-385`). **v7: plate 450 × 275, work area at Y 55 to 305 in the model** (`D-562`) |
| Axis travel | **X 450, Y 450 nominal; Z 220** (`D-388`) | X and Y are the model's `XCuttingArea` and `YCuttingArea`; real travel between stops is not checked yet. Y includes reaching the tool rack |
| Nose above plate | **29 to 249** (`D-393`); **v7: 35 to 255, behind Y 290 from 38** (`D-562`) | With the Jianken JGL-80 ATC spindle (`D-414`). v7: drawn, 46 to 266 (`D-559`) did not fit |
| Materials | Aluminium, brass, mild and alloy steel | Small, high-precision parts |
| Part accuracy | **±0.02 target** | C5 ground LiMo ballscrews (`D-136`, `D-343`), HGR20 ZA rails, LinuxCNC screw compensation |
| Layout | **Moving gantry, fixed bed** (`D-341`) | PrintNC V4 Metalcutter, re-sized |
| Base | Monolithic epoxy-granite casting, 650 × 708.8, on a 6 mm steel plate (`D-383`, `D-393`, `D-397`) | 19.66 L, about 44 kg (BOM `F01`). 60 mm plinths under the fixture plate and rack rails |
| Frame | YFrame 120 × 80 × 6.3 RHS, YRoller 80 × 80 × 3 SHS, XGantry 120 × 120 × 8 SHS (`D-388`) | Y tubes sit on the base plate (`D-393`). X rails on the beam's top and bottom faces (measured) |
| Rails | Y 2 × HGR20 × 625 + 4 × HGW20CC, X 2 × HGR20 × 625 + 4 × HGW20CC (`D-414`); Z 2 × HGR15 × 350 + 4 × HGH15CA (`D-388`) | X and Y cut to 625, not 650 (BOM `M01`, `M02`, D-485) |
| Ballscrews | Y1 725, Y2 725, X 725 (`1605`, `D-414`), Z 300 (`1204`) (as drawn) | Order X 742.5, Z 350, Y about 730.7 to settle (BOM `M05`, D-485) |
| Drives | 3 × 4 Nm NEMA 24 closed-loop (X, Y1, Y2) + 3 Nm brake motor on Z, CL57T V4.1 drives (`M09`, `M10`, `M14`) | X and Z inline (`D-390`, `D-396`); Y by 1:1 HTD 5M belt at the front (`D-389`) |
| Spindle | **Jianken JGL-80/2.2R24-20 ISO20 ATC** (`S01`, `D-39`, `D-414`; G-Penny `S08` dropped) | 2.2 kW, 24,000 rpm, standalone 2.2 kW VFD (`S02`), 80 mm clamp (`S03`), 20 L bucket cooling (`S05`, `D-135`) |
| Tool changer | **14 tools (2 × 7), sliding rear rack**, 168 stroke, CY3B10-200 rodless cylinder (`D-386`, `D-391`, `D-392`) | Parked behind the work, comes forward only for tool changes |
| Control | LinuxCNC on Mesa 7I76EU (`E01`, `D-31`) | Safety relay XPSAC5121 (`E06`); VFD by USB-RS485 and `hy_vfd` (`D-92`) |
| Electronics | Sealed upper bay (`D-413`): 820 × 330 × 2 mm open backplate on 8 square standoffs, three zones (VFD / 230 V AC / DC), hybrid bulkhead connector sub-plate | In the enclosure's upper-right bay with Mini-PC (`E02`), 27" portrait monitor (`D-406`), split right doors |
| Pneumatics | One air set, bought with the spindle (order 6): shutoff, 6 to 7 bar regulator and filter, fine filter, 1 bar seal regulator, pressure switch, 3/2 valves (`D-540`, amends `D-410`) | Five solenoids on the 7I76EU |
| Coolant | **Flood** (`D-397` to `D-400`, `D-434`, `D-509`) | `S10`: sloped base, one Ø50 rear drain, 20 L bucket with a filter sock under the bench, printed 6-jet collar on the spindle |
| Enclosure | 1220 W × 910 D × 820 H, 2020 extrusion and 4 mm white ACP, clear 6 mm PC front doors, bellows at the gantry openings (`D-404`, `D-407`) | `N01`, `N02`. Rails, screws and Y motors stay outside the wet box |
| Bench | Timber, 1220 × 1000, top 785 above the floor (`D-408`) | `docs/v6-bench-cutlist.md`. With the enclosure: about 1605 tall |
| Site and mass | Shed for now (`D-90`) | Total mass not re-added for V6 |
| Budget | **£5,500 for the whole machine** (`D-468`; replaces Phase 1 ≤ £4,200, `D-127`) | Now £6,851.05 and a few lines without a price: `docs/phase1-schedule.md` |
| Order of building | Stages, with one order each (`D-531`, `D-533`) | `docs/phase1-schedule.md`; dates in `docs/commissioning-timeline.md` |

## Not settled for V6

1. **Rail seats:** poured epoxy first (`D-342`, pass marks `D-371`), but the V6 model has the Y rails straight on the tubes, with no 3 mm seat (`D-363`).
2. **Travel between stops** on X and Y.
3. **LinuxCNC config:** four joints since D-496; the travel limits are still the old machine's (570 x 250 x 150).
