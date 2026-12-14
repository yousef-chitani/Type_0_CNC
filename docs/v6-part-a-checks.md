# Part A checks, second part (14 Dec 2026, 96th session)

Follows `docs/v6-night-check-2026-12-14.md`. Nothing ordered, sent, decided or changed in the BOM, CAD or LinuxCNC. Sizes in mm.

## A5. Z plate: 12 mm aluminium is far too soft
`python tools/v6_z_stiffness.py` (about 35 s with mesh 14). Solid model of the plate, its rails, the 5-plate X roller and the 3 mm bracket, with V6 sizes. Tool movement in **µm at 200 N, in Y** (the worst direction). Low figure = every touching face glued; high figure = held only round the screws. The real machine is between them.

| Plate | Top of travel | Middle | Bottom |
|---|---|---|---|
| 6061 x 12 (now) | **31 to 65** | 20 to 39 | 7 to 23 |
| 6061 x 15 | 25 to 50 | 16 to 30 | 6 to 18 |
| 6061 x 20 | 18 to 33 | 12 to 20 | 5 to 14 |
| 6061 x 25 | 14 to 24 | 9 to 14 | 4 to 11 |
| steel x 12 | 24 to 45 | 14 to 26 | 5 to 15 |
| steel x 15 | 18 to 33 | 11 to 19 | 4 to 12 |
| steel x 20 | 12 to 21 | 8 to 12 | 3 to 9 |
| plate made rigid | 0.2 to 1.2 | 0.3 to 1.0 | 0.6 to 3.8 |

- **The plate is the weak part, not the roller box,** in Y. In X, 12 mm gives 8 to 26, of which the roller, bracket and joints are 1 to 8.
- A closed lid on the roller (sixth plate, 10 thick) with the 12 mm plate: 24 to 57 at the top. It helps less than a 20 mm plate.
- **Why:** the plate stands 84 free above the roller wall, and at the top of travel the Z blocks sit on that free part.
- **No plain plate tried is clearly inside 20 µm at the top of travel** at 200 N. Movement falls in proportion to the cutting force.
- **Not tried:** holding the plate higher up, for example a taller roller front wall or ribs behind the plate. It attacks the cause, so try it before choosing a thickness. Clearance behind the plate must be checked in Fusion first.
- **Checks:** brick element against beam theory -0.4 %. Meshes 14, 9 and 7 for the 12 mm plate: 65, 71 and 68 (screws only) and 31, 33 and 32 (glued). Hand sum for the bare plate above the wall: 68.
- **Left out:** X and Z blocks, tram plate, clamp, spindle, beam, Y rollers. Holes are ignored. So the real total is higher. Stick-out 50 below the nut is assumed; 20 and 25 mm plates push the spindle forward by the added thickness (clearance to doors and rack not checked).

The top of travel is the model's drawn position: from there the blocks can go down 220 and stay on the rails.

## A6 / part E. V6 error budget: not done
Use the table above for the Z plate and X roller. Still needed with sources: block stiffness, beam, Y rollers, bolted joints, rail running error.

## Brake motor
Shaft **10** x 21, flat 15; holes 50 ± 0.2; pilot 36; 146 long behind the flange (maker's drawing A4717, `cad/vendor/24hs34_brake_motor.pdf`). With the 8 mm screw end the coupling is **8 x 10**. HM10-60 foot holes: not found yet; LiMo's page is below.

## Hose suggestion: 12 outside, 8 inside, polyether polyurethane, all three lines
| Limit | 12 x 8 | 10 x 6.5 | 13 x 8 braided |
|---|---|---|---|
| Chain row with 15 to 20 % spare (77 available) | **73 to 74** | 66 to 67 | 76 to 78 |
| Spindle loop, 7 m, 1.5 L/min: pressure loss | 0.4 m of water | 1.2 m | 0.4 m |
| Spindle loop at 3 L/min | 1.5 m | 4.0 m | 1.5 m |
| Flood coolant, 4.2 m at 5 L/min | 2.2 m | 5.8 m | 2.2 m |
| Under the spindle clamp (15.8 at most) | fits | fits | fits |

- 10 x 6.5 loses too much for a small pump; 13 and 14 do not leave enough room in the chain. Losses are for water in smooth, straight tube: fittings, height and the spindle's own passages come on top.
- The 19 kept for the 10 small cables is still a guess. Get the motor and encoder cable sizes before buying the chain.
- **Ether, not ester:** ester polyurethane breaks down in water.
- **Best product found (Antigravity, 14 Dec): Festo PUN-H-12X2-RT-25,** ether-based, 25 m pack, £66.79 inc VAT at [RS 851-657](https://uk.rs-online.com/web/p/air-hoses/0851657), 23 in stock, £9.50 delivery for a private order under £60 ex VAT. One pack covers all three lines (about 11 m). Price not confirmed by Claude (RS blocks curl). [Maker's datasheet](https://docs.rs-online.com/c601/A700000015927987.pdf): smallest bend 33, or 62 without narrowing the flow, both under the chain's 75; stated suitable for energy chains; water up to 3 bar.
- **The 8 mm barbs in `S05` do not suit it.** It needs 12 mm push-in fittings (none priced). How it joins the spindle's water ports is open.
- **Not stated by Festo:** 5 to 8 % oil coolant. Parker Legris 1025U12R04 is reported good for cutting oil, but £124.08 and no chain rating. SMC TU1208: SMC says not for moving use or coolant.

## Prices seen by curl, 14 Dec 2026 (BOM not changed)
| Item | Price | Against the BOM |
|---|---|---|
| LiMo HGW20CC set, 650 mm | $44.84 | same |
| LiMo HGH15CA set, 350 mm | $32.43 | same |
| LiMo DFU1605 set, steel house, C5, 750 mm | $159.57 | same |
| LiMo HM12-60 C7 / C5 | $19.14 / $24.86 | C7 same |
| LiMo HM10-60 C7 / C5 | $18.86 / $24.86 | new, [page](https://limobearing.com/motor-integrated-mounts-bracket) |
| StepperOnline CL57T-S40-V41 kit | $64.99 ($62.91 and less in quantity); Germany +$12.84, **UK warehouse +$12.70** | Germany 56 in stock; **UK has only 2, we need 3** |
| StepperOnline CL57T-V41 driver (`M14`) | $36.39; Germany +$6.92 | **Germany now 0 in stock**, China 256: `M14`'s German price no longer works |
| StepperOnline brake motor (`M10`) | $74.96 | China only, **2 left** |
| StepperOnline S-500-48 (`E04`) | $46.29; Germany +$9.45 | Germany 7, China 47 |

- **Not seen:** the 10 % discount, LiMo shipping, the 1204 set with nut housing and supports, couplings, HDR-150-24, StepperOnline shipping and tax, and RS `E32` (403 to curl). These need a browser.
- **Antigravity could not open any site:** its browser works only when that chat is open in an Antigravity window ("conversation is not open in any Hub window"). Chat "LiMo, StepperOnline and RS prices", id `5ceffca4-0d90-487e-ad6c-9746a021b9d2`. Do not install the plug-in it suggests without the owner.

## The two older Antigravity answers
**Relay and plugs (`8c7d64`).** Checked by curl: Schneider LADN11 £11.37, 6 in stock (Medlocks); Wieland SNA4043K-A safety relay, 24 V, £133.04 plus £9.54 delivery, 24 in stock (iLECSYS). Reported, not confirmed: Eaton DILEM-10-G 24 V DC contactor £45.46; Neutrik TRUE1 pair £14.25 (FBT Audio). It found no M8 sensor or GX plug prices.

**Spindle air ports and wall seals (`5b8fd3`).** Reported; the Jianken manual itself was not opened by Claude:
- Four 6 mm push-in ports: air inlet 6 to 7 bar (release), air return 6 to 7 bar for 5 s and then **off**, dust removal 4 to 5 bar, air seal 1 to 1.5 bar.
- **The air seal must run whenever the spindle turns,** and repairs are chargeable without it. So Phase 1 needs dry air all the time the spindle runs: check the compressor.
- Wall seal, for four 6 mm tubes: **WISKA ESKV-L 12 LG gland**, £0.53 each + £7.50 delivery, locknut extra, 15 mm thread, suits 5 or 6 mm walls. Grommet £0.48 (5 mm wall at most, £20 minimum order). SMC KQ2E06-00A bulkhead £5.99, no panel seal, and SMC warns against coolant. Suggested: the gland.

## Not done
A6 budget, A10 (the `E04` datasheet link did not give a readable PDF), A11, A12, HM10-60 foot holes.
