# Lowest cost pass over the whole parts list (started 26 Dec 2026)

Owner: "overhaul the BOM to get the price over everything down as low as humanly possible". Rules: the bom.csv changes only after the owner's yes; prices only from a live page; no eBay (D-85); worse accuracy, safety or life is listed apart. D-547 to D-549 are free.

**Start:** £7,229.68. With the air set (D-540): **£7,262.97**. Batch 1 (D-541, D-542): £7,073.49. Batch 2 (D-543 to D-545): £6,822.95. Delivery fixes (D-546): **£6,829.16**, £433.81 less than with the air set. After the second check (D-548): **£6,851.05**.

## Price checks sent to Antigravity, 26 Dec 2026, 00:54
They run one after another. Answers land in `C:/Users/FQN/claude-antigravity/outbox/<task id>.json` (field `reply`). To wait for one: `node C:/Users/FQN/claude-antigravity/ask.mjs --wait <task id>`. **Do not send them again.** Order they run in = order of this table.

| Prompt | Task id | Lines | £ now |
|---|---|---|---|
| 01 motors | 20261226005443-d1840f | M10 M09 M14 E05 E04 E45 E36 | 560.66 |
| 02 bench | 20261226005446-0f132b | T02 T03 T04 T05 T06 T07 T09 T10 T11 T12 T13 T18 T19 F10 F18 F22 | 389.23 |
| 04 measuring, PC, tools | 20261226005449-940785 | E39 E40 X01 X02 X05 X10 X06 X30 X22 X23 X28 S06 S07 S13 X24 | 660.59 |
| 03 AliExpress electric | 20261226005456-d9b0a7 | E07 E08 E10 E13 E17 E18 E21 E15 N03 E09 A05 | 224.64 |
| 05 UK cabinet | 20261226005459-a84e91 | E23 E06 E31 E32 E34 E37 E44 E28 E25 E12 E24 E01 | 493.00 |
| 06 cables | 20261226005502-231fd9 | S04 E43 E35 E41 E42 E46 E38 E14 | 228.71 |
| 07 spindle, air, box | 20261226005510-6a14f0 | S01 S02 S05 S10 P07 N01 N02 | 2,119.56 |
| 08 rails, screws | 20261226005513-cbd0ac | M05 M01 M02 M03 M13 M08 M15 M16 A12 | 791.97 |
| 09 metal plates | 20261226005516-d70a2c | M11 G16 G17 M12 M17 M18 M19 | 1,047.33 |
| 10 casting | 20261226005519-34a4e6 | F01 F03 F04 F06 F12 F17 F24 F35 F36 S03 X25 X26 X27 | 426.88 |

Not sent, for Claude by curl (Westfield): `X18`, `X20`, `X21` (£97.54). `P01` to `P06` were checked for D-540.

Prompts and two price readers (`amz.py` for Amazon items and searches, `page.sh` for other shops): `C:/Users/FQN/AppData/Local/Claude-Data/claude_pzs8sxrjxfjjc/side-session-notes/local_b454aca6-ed53-4863-9a1b-44fceb948a99/bom-cut/`. Screwfix, omc-stepperonline.com and Mesa gave no price to curl.

## Bridge limit, waits for the owner
`C:/Users/FQN/.gemini/config/sidecars/claude-bridge/bridge.mjs` starts a task only when none is running (line 133) and at most 10 an hour (line 16). The two tasks of 25 Dec were queued, not run together. Ten at once needs a change to line 133 and the owner turning "Claude bridge" off and on. Not known: whether Antigravity itself runs ten chats. Risks: its README says some users report suspended accounts, and there is one shared browser profile.

## First finds by Claude (Amazon UK, live curl 26 Dec 2026, free delivery shown; the full figures on each page are NOT checked yet)
| Line | Now | Candidate | £ | Saves | Worse / to check |
|---|---|---|---|---|---|
| F24 thermostat | 28.89 listed, 33.99 today | [plug-in thermostat](https://www.amazon.co.uk/dp/B0CMD9LQ8G) | 10.99 | 17.90 | range to 50 C and 10 A not checked |
| E40 disk | 37.95 | [Ediloca 128 GB NVMe](https://www.amazon.co.uk/dp/B0GLGJZMPW) | 21.67 | 16.28 | half the size |
| E39 memory | 49.95 | [Crucial 4 GB 2400](https://www.amazon.co.uk/dp/B019FRDKWI) | 31.55 | 18.40 | half the memory: check LinuxCNC's need |
| T12 glue | 11.99 | [DUO D3 1 L](https://www.amazon.co.uk/dp/B0CDWP4PDH) | 7.97 | 4.02 | D3, the line allows D3 or D4 |
| E34 | 22.98 | leave out the red push button | 14.99 | 7.99 | it is in no circuit (118th session); owner's yes needed |
| E12 backplate | 83.20 | a cut piece instead of a 1000 x 1000 sheet | - | - | Amazon has 300 x 600 x 2 at 22.56 (B0DHHCS778): too small for 820 x 330 |
| M12 + M19 | 108.10 + 87.32 delivery | one JLCCNC basket for M12, M17, M18 and the rack of A12 | - | - | only the owner's basket shows it |

**Prices that rose since they were listed (bom.csv not changed):** F24 +5.10, E13's 1.5 mm2 wire +2.02 (12.82, was 10.80), F06 +1.50 (34.25), T09 +0.60 (7.59), E24 +0.48 (16.79). S02 fell by 0.21 (171.08). `F03` shows no price: probably out of stock.
**Two faults to look at:** the wire in `E13` (B0CKLL45P3) is titled green-yellow earth cable, but the line uses it as mains wire. The barrel nuts in `T07` (B09W9YJ3RL) are titled 8 mm x 18 mm, the line says 12 mm diameter.
**Unchanged today:** X05, X10, E39, E40, E23, E34, E37, E41, E42, E44, F12, F17, S03, F36, X30, S05's bucket, S07, X22, X24's vise, T03, T05, T06, T18's pulls.

## Batch 1: orders 1 and 2, approved and in the list (D-541, D-542, 26 Dec 2026)
Six answers read (01 to 06). Prices inc VAT, read by Claude with curl on 26 Dec unless marked (A) = read by Antigravity only. £189.48 saved.

**A. Same job (£119.11)**
| Line | Now | Proposed | £ | Saves | Note |
|---|---|---|---|---|---|
| M09 M14 E04 E45 | 361.12 | [kit 3-CLTS40-V41](https://www.stepperonline.co.uk/ts-series-3-axis-4-0nm-566-56oz-in-nema-24-closed-loop-stepper-kit-w-power-supply-3-clts40-v41.html) 209.51 + CL57T-V41 34.22 (A), Germany | 338.34 | 22.78 | same 3 motors, 3 drives, S-500-48 and cables; shipping kept at the old 38.22, VAT 20 % of all; 12 in stock |
| E13 + E35 | 76.85 | [1 m DIN rail, TLC](https://www.tlc-direct.co.uk/Products/CGDIN1.html) 2.46 for 11.10; no 1.5 mm2 wire (15.29); 3 m more [flex](https://www.tlc-direct.co.uk/Products/CAHO7RNF1dot5slash3.html) to strip (5.83) | 58.75 | 18.10 | the old wire is green-yellow, wrong for live and neutral; runs need 3.8 m brown, 1.9 blue, 2.8 green-yellow; the rail must be cut in two |
| E41 + E38 | 33.82 | [Chorley](https://www.chorleyelectrical.com/product/tri-rated-cable-single-core-150mm2-red-pvc-cut-length-sold-by-the-metre): 3 m red, 3 m black, 5 m 4 mm2 earth | 16.01 | 17.81 | delivery 9.00 on its delivery page, 11.94 in its terms (A); buy E38 in order 2; the wire list needs 2 m of each 48 V colour |
| T18 | 23.96 | print the 3 pulls (D-100) | 14.97 | 8.99 | hinge price still not confirmed; reserve [3 pairs 16.50](https://www.amazon.co.uk/dp/B07WPB31S3) |
| E34 | 22.98 | no red stop button | 14.99 | 7.99 | in no circuit, `docs/electrical.md` line 53 |
| E17 | 16.26 | [FuseBox C16](https://www.tlc-direct.co.uk/Products/FBMT06C161.html) + 3 x C6 | 9.12 | 7.14 | EN 60898-1 (A); with the TLC order of order 2 |
| E42 | 15.99 | [Cat7 S/FTP lead 10 m](https://www.amazon.co.uk/dp/B08HDGGG76) | 10.07 | 5.92 | copper, each pair screened; wire size not stated |
| T07 | 32.02 | [20 bolts, nuts, washers](https://www.amazon.co.uk/dp/B0F7QXZ2JY) 14.19 + the same barrel nuts | 26.17 | 5.85 | stainless, no grade stated: grease them. Barrel nuts are 12 mm outside (A): no fault |
| E31 | 14.40 | [3 packs of 5](https://www.tlc-direct.co.uk/Products/WA415C.html) | 9.72 | 4.68 | 15, 12 needed |
| T12 | 11.99 | [DUO D3 1 L](https://www.amazon.co.uk/dp/B0CDWP4PDH) | 7.97 | 4.02 | D3, not D4 |
| T02 | 12.19 | [Uni-Fine M10 x 50](https://www.amazon.co.uk/dp/B0B5D9ZVSN) | 8.29 | 3.90 | 450 kg, 40 mm base |
| E44 | 8.39 | [one gland 8.5 to 14 mm](https://www.amazon.co.uk/dp/B0HX1CWVLH) | 4.56 | 3.83 | no reviews |
| T19 | 3.60 | print the stops | 0.00 | 3.60 | |
| T10 | 7.48 | [Toolstation 88945](https://www.toolstation.com/light-duty-corner-bracket/p88945) 2.49 + 2 x [Wickes 152724](https://www.wickes.co.uk/Angle-Bracket-90-x-90-x-60-mm/p/152724) 1.00 | 4.49 | 2.99 | Wickes price is a sale |
| T11 | 25.87 | [Toolstation, 4 boxes](https://www.toolstation.com/ff-single-thread-double-countersunk-wood-screws/p12001) | 24.36 | 1.51 | |

**B. Something changes (£70.40)**
| Line | Now | Proposed | £ | Saves | What changes |
|---|---|---|---|---|---|
| E12 | 83.20 | [Click Metal, 2 cut pieces](https://www.clickmetal.co.uk/products/galvanised-steel-sheet-cut-to-size) (A) | 60.63 | 22.57 | curl blocked; check no "Dyfed" surcharge for SA2. Express Metals may be cheaper: owner asks |
| E39 | 49.95 | [Crucial 4 GB](https://www.amazon.co.uk/dp/B019FRDKWI) | 31.55 | 18.40 | half the memory; LinuxCNC's page asks "4 GB with GUI" |
| E40 | 37.95 | [Ediloca 128 GB](https://www.amazon.co.uk/dp/B0GLGJZMPW) | 21.67 | 16.28 | half the disk; LinuxCNC asks 8 GB or more |
| E23 | 22.24 | keep Phoenix for K3, [generic relay](https://www.amazon.co.uk/dp/B0HD7SX4SN) for the pump | 15.39 | 6.85 | no-name, wider, no reviews |
| T03 | 46.55 | Travis Perkins 7 x 5.75 (A) | 40.25 | 6.30 | one more shop; 2.8/5 reviews |

**C. Needs a StepperOnline basket (shipping shows only there)**
- Everything from China in one parcel (kit, CL57T, M10, E05, E36): goods 334.89 + shipping, + about 24.7 % tax. Beats today's £560.66 if shipping is under about £114.
- UK stock kit [3-CLYS40-V20](https://www.stepperonline.co.uk/ys-series-3-axis-4-00nm-566-45oz-in-nema-24-closed-loop-stepper-kit-v2-0-w-power-supply-3-clys40-v20.html) £199.06, 3 left, no customs: same motors, CL57Y drives (7 A peak) and three 250 W supplies instead of one 500 W. Changes D-461, the wiring and the backplate layout.

**Kept, nothing cheaper found:** E06 E08 (the cheaper one has 1 star) E10 E15 E18 E21 E32 E37 E46 T04 T05 T06 T13 X05 X10 N03 A05. E07: no cheaper one. E01: Mesa's own shop asks $219 before shipping (A). E25 and E28: cheaper elsewhere only because RS adds delivery under £60 (not in the list). E09: 0.19. T09: 4.99, 2 left, softer zinc.
**Not readable (AliExpress asks for a robot check):** E07 E08 E10 E13 E17 E18 E21 E15 N03 E09 A05 X01 X02 X23 S06 E14, dowels and cutters of X24; their prices stay those of 8 to 18 Dec, read logged in.

**Order 3 and later, first finds:** F24 [DoRight -40 to 120 C](https://www.amazon.co.uk/dp/B0CMCM4HG5) 15.99 (saves 12.90); F10 [Wickes 18 x 500 x 2790](https://www.wickes.co.uk/MFC-White-Furniture-Panel---18-x-500-x-2790mm/p/236235) 26.00 + MDF 16.50 = 42.50 (saves 23.88, and is under half the price per m2, which helps F38); F35 [10 nuts M8 x 30](https://www.amazon.co.uk/dp/B07QDRMFPB) 3.79 for 9.37 (30 long, not 25: check the mould); X30 [14 mm bit](https://www.amazon.co.uk/dp/B0D4Z78NMQ) 4.68 (saves 3.30); E24 [CH340](https://www.amazon.co.uk/dp/B0DKDJ7X2F) 5.99 (saves 10.32, less proven against noise); X28 sourcing map 9.39 (A) for 27.50.
**Westfield:** free delivery over £40 before VAT, else from £3.50. X20 + X21 are over it; X18 alone (order 7) and X25 + F35 (order 3) are not: move X18 to order 5. No cheaper packs found on Amazon in a short search.

**Left:** see batch 2 below.

## Batch 2: orders 3 to 8, all approved and in the list (owner: "all", 26 Dec 2026; D-543, D-544, D-545)
All ten answers read (07 and 08 were finished in a second round: 20261226063424-fcf24b, 20261226063426-f5d003). Prices inc VAT, read by Claude with curl on 26 Dec unless marked (A) = read by Antigravity only. "Now" is the old price.

**A. Same job (£187.73)**
| Line | Now | Proposed | £ | Saves | Note |
|---|---|---|---|---|---|
| M11 | 183.71 | [Click Metal 6082-T6, 25.4 thick, 450 x 280](https://www.clickmetal.co.uk/products/aluminium-plate) (A), in one order with E12 | 90.62 | 93.09 | moves from order 7 to order 2, so E12 pays the delivery; 0.4 thicker; bought alone it saves 75.15. The size 450 x 280 must be final by 25 Jan |
| N02 | 188.78 | foam PVC also from [Simply Plastics](https://www.simplyplastics.com/catalog/sheet/pvc-foam-board-(foamex)/white-pvc-foam-board/c-24/c-88/p-299), with the doors: 14.40 (A), one delivery | 159.30 | 29.48 | rectangles only: the owner cuts the 12 mm slope of the two sides with a knife |
| X26 | 51.48 | 2 x [V-Tech threadlocker 6 ml](https://www.amazon.co.uk/dp/B0045UQ8GQ) 7.98 + [EP2 grease 400 g](https://www.toolstation.com/lithium-grease/p89691) 5.49 + 2 x [CarPlan Blue Star 2 L](https://www.amazon.co.uk/dp/B001CIXAWO) 19.98 | 33.45 | 18.03 | 4 L of glycol, not 5: enough for 16 L at 25 % |
| F06 | 32.75 | [the same whiting, 10 kg](https://www.amazon.co.uk/dp/B00LW5H2HQ) | 16.99 | 15.76 | about 4.8 kg is needed (10 % of the stone in 54 kg of mix) |
| F24 | 28.89 | [DoRight plug thermostat](https://www.amazon.co.uk/dp/B0CMCM4HG5) | 15.99 | 12.90 | -40 to 120 C, 13 A; one socket |
| S05 S10 | 115.61 | [Discoball 60 W, 3000 L/h, UK plug](https://www.amazon.co.uk/dp/B07DMF48WN) 8.99 each for 12.60 | 108.39 | 7.22 | Amazon, not eBay; 3.8 of 5; outlet 21 or 24 mm, needs an adapter to the 8 mm hose |
| F35 | 12.89 | [10 nuts M8 x 30](https://www.amazon.co.uk/dp/B07QDRMFPB) 3.79 + [10 plugs M8 x 10](https://www.amazon.co.uk/dp/B00SN3B4HE) 3.65 | 7.44 | 5.45 | 30 long, not 25: for the CAD session |
| X30 | 7.98 | [14 mm bit](https://www.amazon.co.uk/dp/B0D4Z78NMQ) | 4.68 | 3.30 | no reviews, four holes |
| F36 | 7.29 | [Toolstation M5 x 15](https://www.toolstation.com/stainless-steel-connector-nut/p28559) | 4.79 | 2.50 | |

**Mould board, F10 and F38 together:** F10 (66.38) buys 1.28 m2 of about 2.98 needed, F38 has no price. Two [Wickes boards 18 x 600 x 2790](https://www.wickes.co.uk/MFC-White-Furniture-Panel---18-x-600-x-2790mm/p/110521) (31.00 each) + the same MDF 16.50 = **78.50 for all of it** (3.35 m2). The list goes up by 12.12 and the hole closes. The boards are 2.79 m long: carry or delivery.

**B. Something changes (£74.93)**
| Line | Now | Proposed | £ | Saves | What changes |
|---|---|---|---|---|---|
| P07 | 304.90 | [Scheppach HC51Si](https://www.toolden.co.uk/scheppach-new/scheppach-hc51si-silent-air-compressor-1500w-with-accessory-kit-13-pieces/), 50 L | 248.08 | 56.82 | 104 L/min at 7 bar (Einhell 98), but 8 bar at most (A), not 10. The pressure where it starts again is not stated: under 6 bar the tool may not release. Ask Scheppach before August |
| X28 | 27.50 | [plain HSS reamer 8 H7](https://www.amazon.co.uk/dp/B0B7D1BNQG) | 9.39 | 18.11 | straight flutes, no-name; 32 holes in aluminium |

**Not advised:** S02 MOLLOM drive (saves 57.30: vector control not stated, and LinuxCNC has no ready driver for it); E24 CH340 adapter (10.32: it carries the spindle signal); X24 findmall vise (27.84: no accuracy stated, 3.1 of 5); F01 IN2 epoxy (cures hotter, shrinkage not stated); 50 L compressors at 129.99 to 139.99 (8 bar, 3.4 of 5, no air flow curve).

## Costs that are missing from the list
1. **G16: K I Metals is in Birmingham, not Swansea** ("collection only" on its page is for orders over 6 m long). Delivery is not in the line. It is free from £150 before VAT; the order is £120.93, so £29.07 short. Below that only the basket shows it.
2. **M12, M17, M18 (JLCCNC): UK import VAT is not in the list,** about £103 if none is in the quotes (20 % of 121.21 + 283.86 + one delivery). One parcel by UPS instead of two by DHL: £109.48 for £195.42 (A, public calculator, 15.65 kg), saves £85.94. Its "monthly prototyping" offer, $2 to $7 a part, 10 parts a month, could bring the 15 plates of M17 and M18 from £283.86 to about £82 at the most. Only the owner's JLCONE account shows all three.
3. **Done (D-546).** **TLC order: £58.98, free delivery from £60, else £4.79.** One more metre of flex (£1.94) is cheaper.
4. **Done (D-546).** **RS order: only E25 and E28 are left (£13.98); RS charges delivery under £60, amount not seen.** From Amazon: [TVS](https://www.amazon.co.uk/dp/B0BL3VTGHT) 5.90 + [3 EMC glands](https://www.amazon.co.uk/dp/B0F21T2ZSC) 12.35 = 18.25, 4.27 more and no delivery (2 packs of glands left).
5. **Done (D-546).** **Westfield:** X18 alone (order 7) pays from £3.50: buy it with X20 and X21 in order 5. The screw list may still change (D-518), so no other shop was searched for it.
6. **E32, E06 (TLA):** delivery not shown, shop closed until 4 January.
7. **F03** is sold out on Amazon. The [same maker's own shop](https://www.industrialwaterequipment.co.uk/shop/filter-gravel/1-x-25kg-filter-gravel/) asks £16.18 a bag; delivery shows only in the basket.
8. **The pound fell:** the LiMo lines and the spindle were worked out at $1 = £0.756 and £0.770; it is £0.782 today. At today's rate LiMo (M01 to M08, M13, A12's rails, with $129 shipping) is £20.56 dearer and the spindle £18.49. The list is not changed; read the rate in the order week.

## Rails, screws, belts, rack (answer 08): nothing cheaper
- **LiMo stays the cheapest for M01, M02, M03, M05, M08, M13.** Dollar prices of the screws are unchanged (live curl 26 Dec: $159.57 and $71.39; it answers curl only with the browser name `Mozilla/5.0`). Other screws found are bare, not ground, or dearer. The discount is 10 % from $500, 15 % from $1,000; all LiMo lines together are $752.27.
- **Ask LiMo in the order remark** to leave out the BK12 of the X set and the BK10 of the Z set: M13 replaces both, and its page says BK and BF can be sold apart. Price of one alone not shown (a BK10 + BF10 pair is $12.60).
- **LiMo shipping:** $129 is an old figure. Its table for the USA (Europe "similar") gives $99 for 10 to 22 kg and $139 for 22 to 30 kg by sea, duty paid. Only the checkout shows ours. Write "DDP" in the remark.
- **M16:** [two belts from Amazon](https://www.amazon.co.uk/dp/B0D97WCMFM) £10.78 for £11.13: saves 0.35, 4 left. **M15:** UK pulleys from £7.74, need boring. **A12:** the CY3B10-200 is £52 to £66 each on Amazon, £41.19 now.

## Result for every line that costs money
| Result | Lines |
|---|---|
| done, D-541 | M09 M14 E45 E13 E35 E41 E38 T18 E34 E17 E42 T07 E31 T12 T02 E44 T10 T11 |
| done, D-542 | E12 E39 E40 E23 T03 |
| done, D-540 | P01 P02 P03 P05 P06 |
| done, D-543 | M11 N02 X26 F06 F24 S05 S10 F35 X30 F36 |
| done, D-544 | P07 X28 |
| done, D-545 | F10 F38 |
| already the cheapest found | E05 M10 E36 E06 E10 E18 E21 E37 E46 E43 T04 T05 T06 T09 T13 X01 X05 X10 X23 S07 S13 F04 F12 F17 F18 F22 S03 X25 X27 S01 S02 N01 G17 F01 X22 |
| AliExpress price of 8 to 18 Dec, robot check stops a re-read; UK shops are dearer | E07 E08 X02 S06 A05 E15 N03 E14 E09 |
| cheaper only with a real loss, not advised | E24 X24 |
| one delivery to settle, see below | G16 M12 M17 M18 M19 E32 |
| done, D-546 | E25 E28 X18 X20 X21 |
| already the cheapest found (LiMo, AliExpress); dearer in pounds today, see 8 below | M05 M01 M02 M03 M13 M08 M15 M16 A12 |
| no price yet | F37 F39 |
| was sold out on Amazon; from Aquacadabra since D-548 | F03 |
| £0, inside F01 or already owned | F02 F23 |
| cheaper from Mesa only before shipping, not seen | E01 |
| Hilka stays; a £3.49 set states no range | X06 |
| igus is dear (£7.35 a metre before VAT), but no other cable that names moving chains was found | S04 |
