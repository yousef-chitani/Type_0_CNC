# Final v7: the orders

Written by `tools/v7c_orders.py`: do not edit by hand. **Order from this list, not from `docs/phase1-schedule.md` or `docs/wave1-order-sheet.md`: those are still v6.1.**
Prices: `docs/bom.csv` and `docs/v7c/budget.csv`, which also says what each line is. Weeks and money: D-506, D-533, D-472. Check every price again in the order week.

| Order | Week | What | Lines | Sum | Money left after it |
|---|---|---|---:|---:|---:|
| 1 | 18 to 24 Jan 2027 | Bench, steel, Z motor, mini PC, first electronics | 33 | £1,363.01 | £1,136.99 |
| 2 | 25 to 31 Jan 2027 | Electronics and motors | 17 | £437.32 | £699.67 |
| 3 | 1 to 7 Mar 2027 | Bolt the bed and gantry frame | 4 | £117.40 | £582.27 |
| 4 | 26 Apr to 2 May 2027 | Rails, screws, mounts, fixture plate | 12 | £760.28 | £2,922.11 |
| 5 | 28 Jun to 4 Jul 2027 | Mechanics: screws, chains, rail seats | 6 | £187.33 | £2,734.78 |
| 6 | 16 to 22 Aug 2027 | Pneumatics and spindle | 12 | £1,799.43 | £935.35 |
| 7 | 6 to 12 Sep 2027 | System test: tool rack, holders, tooling | 9 | £538.45 | £396.90 |
| 8 | 27 Sep to 3 Oct 2027 | Enclosure and coolant | 7 | £341.37 | £55.53 |

**Orders £5,544.59 and £40.00 already bought: £5,584.59.** No loan or job is needed if the prices hold.

Moved against v6.1: `B03` to 8 (the bench gets varnish first; paint goes on once the box is built); `B04` to 8 (fills the joints before the paint); `E50` to 2 (with the first mains wiring); `S03` to 1 (measure its holes before the tram plate is drilled); `E36` to 1 (same German parcel as M10: that is how both were priced); `C01` to 1 (same delivery as G16); `X27` to 1 (to drill the steel); `B01` to 3 (bolts the bed together); `D01` to 2 (deliveries of E32 and E06; the part for E36 falls in order 1); `M11` to 4 (no longer shares a delivery with E12, so it can wait: eases January); `B02` to 4 (clamps the roller caps); `X01FX` to 4 (exchange rate of the LiMo lines); `X20` to 4 (rails go on as soon as they arrive); `X21` to 3 (the rollers, beam and risers are bolted before the rails come).

**`docs/must-verify.md` was written for v6.1.** For v7 these fall away with the casting and the machined plates: 3.1 to 3.9, 4.9. Of 1.6 the holes are drawn and checked; the height of the rail seats (4.1) is still open. Line 4.7 and the joints: `tools/twin/v7_joints.py`. The boxes below are what still has to be settled; the other lines stay open as written there.

## Order 1: 18 to 24 Jan 2027, £1,363.01
- [ ] Read in the basket: `E21` is the 2 NO contact option; `X02` states its sensitivity (if not, do not buy); `E39` is new, not used.
- [ ] `M10` with `E36`: 1 left in Germany on 26 Dec. Holes are on 50, the mount is drilled 49.5: open them up.
- [ ] `G16` and `C01`: lengths and allowances are in section 5 of `docs/superpowers/specs/2026-12-26-v7c-design.md`, **with these newer sizes:** Y roller tubes 150, X roller tube 163, rack risers 363, tram plate 130 x 15, three far-end risers 35.5 from the 60 x 30 bar, **X bearing riser 147, X motor plate 80 x 6 x 165 (D-564).**
- [ ] Run the LinuxCNC simulation once more: `machine.hal` changed after the last run (D-519).

| Line | What | £ | Price is | Page |
|---|---|---:|---|---|
| M10 | Z motor with brake, 24E1KBK20-30 | 119.24 | live | budget.csv |
| S03 | 80 mm spindle clamp standalone | 21.99 | list | [page](https://www.amazon.co.uk/dp/B09S5WDSCK) |
| E01 | Mesa 7i76EU | 257.74 | list | [page](https://store.mesanet.com/index.php?route=product/product&product_id=399) |
| E05 | 24 V DC PSU, DIN rail | 27.62 | list | [page](https://www.omc-stepperonline.com/hdr-150-24-mean-well-24vdc-5-31a-127-4w-115vac-6-25a-150w-230vac-ultra-slim-step-shape-din-rail-power-supply-hdr-150-24) |
| E25 | TVS diode for the Z brake coil | 5.90 | list | [page](https://www.amazon.co.uk/dp/B0BL3VTGHT) |
| E28 | EMC gland M20 for the spindle cable screen | 12.35 | list | [page](https://www.amazon.co.uk/dp/B0F21T2ZSC) |
| E07 | Contactors with 24 V coil, two in series | 55.18 | list | [page](https://www.aliexpress.com/item/1005005356561757.html) |
| E08 | E-stop buttons 2 NC | 12.19 | list | [page](https://www.aliexpress.com/item/1005008293871583.html) |
| E10 | Inductive proximity switches M8, PNP normally closed, 24 V | 21.55 | list | [page](https://www.aliexpress.com/item/32697192127.html) |
| E13 | Terminals, end stops, ferrules + crimper, 24 V wire | 25.12 | list | [page](https://www.amazon.co.uk/dp/B0C3VP161M) |
| E18 | Cabinet filter fan 120 mm | 18.27 | list | [page](https://www.aliexpress.com/item/1005003027013500.html) |
| E21 | Reset button 22 mm green | 4.59 | list | [page](https://www.aliexpress.com/item/1005006872683640.html) |
| T02 | Anti-vibration feet | 8.29 | list | [page](https://www.amazon.co.uk/dp/B0B5D9ZVSN) |
| T03 | CLS 38 x 89, 6 lengths | 34.50 | list | budget.csv |
| T04 | CLS 38 x 63, 10 lengths | 37.50 | list | budget.csv |
| T05 | Plywood 18 mm, one sheet | 35.80 | list | budget.csv |
| T06 | Hardwood plywood 12 mm 2440 x 1220 | 27.65 | live | budget.csv |
| T07 | M8 x 120 bolts + nuts, washers, M8 barrel nuts | 26.17 | list | [page](https://www.amazon.co.uk/dp/B0F7QXZ2JY) |
| T09 | M10 × 25 hex-drive threaded wood inserts, zinc-plated carbon steel | 7.59 | list | [page](https://www.amazon.co.uk/dp/B0CZJM4J53) |
| T10 | Steel corner braces + angle brackets | 4.49 | list | [page](https://www.toolstation.com/light-duty-corner-bracket/p88945) |
| T11 | Wood screws 5 x 70, 4 x 30, 4 x 40, 6 x 150 | 29.05 | list | bom.csv |
| T12 | PVA wood glue D3, 1 L | 7.97 | list | [page](https://www.amazon.co.uk/dp/B0CDWP4PDH) |
| T13 | Yacht varnish 750 ml | 11.99 | list | bom.csv |
| X01 | Dial test indicator + magnetic base | 21.39 | list | [page](https://www.aliexpress.com/item/32873269605.html) |
| X02 | Precision level 200 mm | 36.53 | list | [page](https://www.aliexpress.com/item/32814850915.html) |
| X10 | Engineer's square 300 mm | 9.58 | list | [page](https://www.amazon.co.uk/dp/B000LFTX1G) |
| X06 | Feeler gauge set | 5.19 | list | [page](https://www.screwfix.com/p/hilka-pro-craft-12700132-32-blade-feeler-gauge/4406r) |
| G16 | Frame steel, 18 pieces cut to length | 311.33 | live | budget.csv |
| E36 | X and Z motor extension cables, 4.7 m | 52.80 | list | [page](https://www.stepperonline.co.uk/4-7m-185-awg20-motor-and-encoder-extension-cable-kit-for-nema-23-and-24-closed-loop-stepper-motors-ce5-m5-20.html) |
| X27 | Cutting oil for drilling and tapping, 400 ml | 8.30 | list | [page](https://www.toolstation.com/wd-40-specialist-cutting-oil-smart-straw/p56345) |
| E39 | Memory for the mini PC, 4 GB (Hynix) | 25.00 | live | [page](https://www.amazon.co.uk/dp/B09B2L1KTV) |
| E40 | Disk for the mini PC, 128 GB M.2 2280 NVMe | 21.67 | list | [page](https://www.amazon.co.uk/dp/B0GLGJZMPW) |
| C01 | Flat bar for plates and risers, cut to length | 58.48 | live | budget.csv |

## Order 2: 25 to 31 Jan 2027, £437.32
- [ ] 13 A plug stays (owner, 28 Dec 2026): hold the spindle to about 850 W, because the `E50` inlet and lead carry 10 A.
- [ ] `E50`: get the maker's drawing of the C14 inlet and check the hole 28 x 20 before cutting.
- [ ] `E18`: read its flow on the page, 51 m3/h or more; listings of the same model differ (55 to 105). Measure it before the fan panel is printed (D-568).
- [ ] The supply and braking at 43 V: accept, then read it on the bench (owner).
- [ ] `M09` 3 left, `M14` 1 left in the UK on 26 Dec; the wire list still names v6.1's parts.

| Line | What | £ | Price is | Page |
|---|---|---:|---|---|
| M09 | Motor kit: 3 motors 4 Nm, 3 drivers, 48 V supplies | 199.06 | live | budget.csv |
| M14 | Closed-loop driver CL57Y-V20 | 32.33 | live | budget.csv |
| E23 | Small relays: coolant pump, and K3 in the safety circuit | 15.39 | list | [page](https://www.amazon.co.uk/dp/B0180W5GRG) |
| E06 | E-stop contact blocks | 18.90 | list | [page](https://tlauk.net/motor-control-components/contactors/schneider-electric/tesys-d-contactors/tesys-d-auxiliary-contact-blocks/ladn20?code=LADN20) |
| E17 | MCBs | 9.12 | list | [page](https://www.tlc-direct.co.uk/Products/FBMT06C161.html) |
| E31 | Wago 221-415 5-way lever connectors | 9.72 | list | [page](https://www.tlc-direct.co.uk/Products/WA415C.html) |
| E32 | Slotted PVC trunking with lid, 4 pieces of 2 m | 22.68 | list | [page](https://tlauk.net/cables-cable-management/panel-trunking/gfdina75-50x25) |
| E34 | Main isolator: 63 A panel-mount rotary | 14.99 | list | [page](https://www.amazon.co.uk/dp/B0HPPMHKGQ) |
| E35 | Mains plug and flex, earth wire, network cable, DIN rail | 35.60 | list | [page](https://www.tlc-direct.co.uk/Products/CAHO7RNF1dot5slash3.html) |
| E37 | 24 V fuse terminals and 2 A fuses | 12.18 | list | [page](https://www.amazon.co.uk/dp/B0H55LC5KC) |
| E38 | Flexible earth wire for the gantry, 4 mm2, 5 m | 4.55 | list | [page](https://www.chorleyelectrical.com/product/tri-rated-cable-single-core-400mm2-green-amp-yellow-pvc-cut-length-sold-by-the-metre) |
| E41 | 48 V wire, 1.5 mm2 tri-rated, 3 m red and 3 m black | 11.46 | list | [page](https://www.chorleyelectrical.com/product/tri-rated-cable-single-core-150mm2-red-pvc-cut-length-sold-by-the-metre) |
| E42 | Screened signal cable, 2 twisted pairs, 10 m | 10.07 | list | [page](https://www.amazon.co.uk/dp/B08HDGGG76) |
| E44 | M20 gland for the mains flex, 8.5 to 14 mm | 4.56 | list | [page](https://www.amazon.co.uk/dp/B0HX1CWVLH) |
| E46 | Thicker wire for the spindle circuit, 2 m of 3 x 2.5 mm2 rubber flex to strip | 6.48 | list | [page](https://www.tlc-direct.co.uk/Products/CAHO7RNF2dot5slash3.html) |
| E50 | Mains inlet C14 with box, 3 m lead | 10.23 | estimate | budget.csv |
| D01 | Deliveries no page shows | 20.00 | estimate | budget.csv |

## Order 3: 1 to 7 Mar 2027, £117.40
- [ ] Screw list `docs/v7c/screws.csv`: £54 of it is scaled, not read. Read the prices.

| Line | What | £ | Price is | Page |
|---|---|---:|---|---|
| F04 | Medium + fine: kiln-dried sand 0-1 mm | 12.76 | list | [page](https://hancockandbrown.com/kiln-dried-block-paving-sand-20kg-bag) |
| F18 | Silicone | 11.98 | list | [page](https://www.screwfix.com/p/no-nonsense-291-builders-silicone-clear-310ml/83710) |
| X21 | Structural screws, 12.9 | 62.66 | estimate | budget.csv |
| B01 | M8 bolts, nuts and washers for the bed, hole saw | 30.00 | estimate | budget.csv |

## Order 4: 26 Apr to 2 May 2027, £760.28
- [ ] LiMo: does the DFU1605 set include the DSG16H steel housing; two flats 40 across on its flange; does the SFU1204 nut fit the DSG1204 housing; same end machining without supports?
- [ ] Measure the clamp `S03`, then drill the tram plate.
- [ ] `M11`: ask the price at 450 x 275; the sum still has that of 280.

| Line | What | £ | Price is | Page |
|---|---|---:|---|---|
| M01 | HGR20 rail set Y: 2 × 625 mm cut to length + 4 HGW20CC blocks | 30.53 | list | [page](https://limobearing.com/linear-guide-set-hgw15-20-25-30) |
| M02 | HGR20 rail set X: 2 × 625 mm cut to length + 4 HGW20CC blocks | 30.53 | list | [page](https://limobearing.com/linear-guide-set-hgw15-20-25-30) |
| M03 | HGR15 rail set Z, 2 x 400 mm, 4 HGH15CA | 23.04 | list | budget.csv |
| M05 | Ball screws: 3 sets DFU1605 C5 (X 850, cut to 825), 1 SFU1204 with housing | 471.21 | list | budget.csv |
| M08 | Flexible couplings D25L35: X 10 x 10, Z 8 x 10, one spare 10 x 10 | 6.56 | list | [page](https://limobearing.com/) |
| M15 | HTD 5M pulleys 20T, 6 | 26.04 | list | budget.csv |
| M16 | Belts HTD 5M-300 x 15, 3 | 17.27 | list | budget.csv |
| M11 | Fixture plate 6082, 450 x 275 x 25 | 108.56 | list | budget.csv |
| M13 | Motor mount HM10-60 (Z only) | 12.84 | list | budget.csv |
| X20 | Rail screws M5 x 20 socket cap | 5.38 | list | [page](https://www.westfieldfasteners.co.uk/BZP-12.9-ScrewBolt-SHCap-M.html) |
| X01FX | LiMo lines: change in the exchange rate | 20.56 | estimate | budget.csv |
| B02 | M6 rod, nuts, washers for the Y roller caps | 7.76 | live | budget.csv |

## Order 5: 28 Jun to 4 Jul 2027, £187.33

| Line | What | £ | Price is | Page |
|---|---|---:|---|---|
| E14 | Cable chain, 1 m | 29.59 | list | budget.csv |
| X18 | Stainless screws, wet side | 36.42 | estimate | budget.csv |
| X26 | Threadlocker, rail and screw grease, spindle water antifreeze | 33.45 | list | [page](https://www.amazon.co.uk/dp/B0045UQ8GQ) |
| E43 | Cables for the moving chains and the console, igus | 43.80 | list | [page](https://www.igus.co.uk/product/CF130_UL?artnr=CF130.05.02.UL) |
| F39 | Rail seat epoxy, Ampreg 30, 1.26 kg | 41.78 | list | budget.csv |
| X29 | 4 M8 x 8 grub screws; and two sets of screws with no length yet | 2.29 | list | [page](https://www.westfieldfasteners.co.uk/A2-ScrewBolt-GrubFlat-M.html) |

## Order 6: 16 to 22 Aug 2027, £1,799.43
- [ ] Jianken: air use of the seal, pull stud, glycol. Scheppach: restart pressure.
- [ ] Interlock: the drawbar must not open while the spindle turns (owner: hand valve or solenoid).

| Line | What | £ | Price is | Page |
|---|---|---:|---|---|
| S01 | Jianken JGL-80/2.2R24-20 ATC spindle | 1172.85 | quote | budget.csv |
| S02 | VFD 2.2 kW Sensorless Vector | 171.08 | list | [page](https://www.amazon.co.uk/dp/B077KS9LRY) |
| S04 | Screened 4-core chain cable 1.5 mm², igus CF140.15.04.UL, 5 m | 44.22 | list | [page](https://www.igus.co.uk/product/CF140_UL?artnr=CF140.15.04.UL) |
| S05 | Spindle cooling loop | 52.34 | list | [page](https://www.amazon.co.uk/gp/product/B07NY2GQ1P) |
| P01 | Air panel: lockable shutoff, filter regulator, fine filter, seal air regulator | 95.52 | list | [page](https://www.solenoid-valve.world/shv) |
| P02 | 24 V solenoid valves: 4x 3/2 normally closed | 39.96 | list | [page](https://www.amazon.co.uk/dp/B072ZX8QNF) |
| P03 | Air pressure switch, normally open, 1 to 10 bar | 6.92 | list | [page](https://www.amazon.co.uk/dp/B0HX56HSHX) |
| P05 | Air tube: 25 m of 6 x 4, 5 m of 8 x 5 | 16.61 | list | [page](https://www.solenoid-valve.world/pu-pneumatic-tubing-4-12mm) |
| P06 | Push-in fittings and silencers | 23.85 | list | [page](https://www.solenoid-valve.world/gpc) |
| P07 | Compressor Scheppach HC26Si | 149.00 | live | budget.csv |
| E24 | USB-RS485 adapter for the VFD link | 16.79 | list | [page](https://www.amazon.co.uk/dp/B082D5PXJ4) |
| E09 | EMC filter for VFD | 10.29 | list | [page](https://www.aliexpress.com/item/1005010519550019.html) |

## Order 7: 6 to 12 Sep 2027, £538.45
- [ ] The vise fits the plate's holes; the touch probe's signal type.
- [ ] Money left? Then the Xindian H90X-100ZT vise instead of the FUYUMIC (D-569); ask its UK delivery and duty first.

| Line | What | £ | Price is | Page |
|---|---|---:|---|---|
| S06 | ISO20 ER16 holders with pull studs | 83.12 | list | [page](https://www.aliexpress.com/item/4000141590118.html) |
| S07 | ER16 collet set | 16.06 | list | [page](https://www.amazon.co.uk/dp/B0HT2JQJGW) |
| S13 | Extra ER16 collets, 6 mm | 21.36 | list | [page](https://www.shop-apt.co.uk/er-collets-high-precision-0008mm-runout/er16-collet-6mm-5mm-clamping-range-high-precision-series.html) |
| A05 | Tool length setter | 16.79 | list | [page](https://www.aliexpress.com/item/1005012101891449.html) |
| A12 | Tool rack: cylinders, valve, rails | 131.56 | list | budget.csv |
| X22 | Digital outside micrometer 0-25 mm, 0.001 mm | 29.99 | list | [page](https://www.amazon.co.uk/dp/B00BKXUUQK) |
| X24 | Workholding and cutting tools: FUYUMIC QH80 bolt-down milling vise, parallels, M8 clamp kit, 8 mm dowels, carbide end mills, chamfer mill, spot drill, deburring tool | 162.39 | list | bom.csv |
| X28 | 8 mm H7 machine reamer | 9.39 | list | [page](https://www.amazon.co.uk/dp/B0B7D1BNQG) |
| X23 | 3D touch probe, 6 mm shank, NPN normally closed | 67.79 | list | [page](https://www.aliexpress.com/item/1005012453880147.html) |

## Order 8: 27 Sep to 3 Oct 2027, £341.37
- [ ] Who cuts the white sheets.

| Line | What | £ | Price is | Page |
|---|---|---:|---|---|
| E15 | Enclosure door switch | 9.29 | list | [page](https://www.aliexpress.com/item/1005006072968001.html) |
| N01 | Bellows, hinges, catches, 2 rolls of door strip, M6 wood inserts | 64.63 | live | budget.csv |
| N02 | White sheets, PVC floor and walls, 4 mm doors | 166.81 | estimate | budget.csv |
| N03 | LED light | 12.59 | list | [page](https://www.aliexpress.com/item/1005013221981188.html) |
| S10 | Flood-coolant loop: 20 L bucket, pump, filter socks, drain pipe, coolant oil budget | 56.05 | list | [page](https://www.amazon.co.uk/gp/product/B07NY2GQ1P) |
| B04 | Wood filler and white sealant | 5.00 | estimate | budget.csv |
| B03 | Paint, anthracite satin, 1 L | 27.00 | live | budget.csv |
