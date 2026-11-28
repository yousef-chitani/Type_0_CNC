# Price check task 19: Type_0_v6 ATC pneumatics, flood-coolant loop, mould & enclosure (28 Nov 2026)

**Project:** Type 0 CNC (`Type_0_v6`). Buyer in **Swansea, SA2**. No eBay. Only prices seen on a live page (or given by the owner), with the date, VAT basis, pack size and delivery. Don't buy.

## A. AliExpress — Sliding ATC pneumatics (D-391, D-392; `CY3B10-200` already priced at £39.39 in `A12`)
All items for the 14-tool back-to-back sliding ATC rack (`168 mm` stroke, parked `Y = 513 / 578 mm`, SMC-spec `CY3B10-200` rodless cylinder).

| # | Item | Exact spec to select | Qty | Price seen / notes |
|---|---|---|---|---|
| 1 | **Magnetic reed/Hall sensors for `CY3B10`** | `D-A93` / `D-M9B` or `CS1-F` (24 V DC, 2-wire reed or 3-wire PNP for Mesa 7I76EU) + **`CY3B10` mounting rail/clips** | 2 | End-position feedback (`rack-extended` & `rack-retracted`); replaces `CD85N20` band clamps (D-391) |
| 2 | **`M5` speed-control exhaust throttle fittings** | **`M5 × 0.8`** male to **6 mm** push-in tube, meter-out flow control (elbow) | 2 | `CY3B10-200` has `M5` ports (D-391); prevents rack slamming into front hard stops |
| 3 | **5/2-way 24 V DC solenoid valve** | **`4V210-08`** (24 V DC coil, G1/4 or G1/8 ports) + 2 × silencers + 6 mm push-in fittings | 1 | Fired from Mesa 7I76EU output (`M6` remap) |

## B. Linear slide hardware (LiMo or AliExpress, owner's browser)
| # | Item | Exact spec | Qty | Notes |
|---|---|---|---|---|
| 4 | **ATC linear rails + blocks** | **`HGR15` × `350 mm`** (exact length confirmed for D-392 `513/578` park Y + `168 mm` stroke) + **`4 × HGH15CA`** blocks | 1 set (2 rails + 4 blocks) | Check LiMo alongside Wave 1 rail order (or AliExpress) |

## C. Flood coolant loop & KSS 80mm Coolant Ring fittings (D-397, D-400 — B&Q / Screwfix / AliExpress)
| # | Item | Exact spec | Qty | Notes |
|---|---|---|---|---|
| 5 | **Stainless sink basket strainer (`Ø50 mm`)** | **1× `Ø50 mm`** (1.5"/2" UK waste) stainless basket strainer with removable perforated basket + straight `Ø50 mm` vertical drop pipe | 1 | Single rear-centre drain at `(0, 660)` (`Ø72 × 3` recess in EG base, `Ø65` bench cutout) dropping straight vertically into Stage 1 (D-397, D-402) |
| 6 | **Euro-box sump tank (`600 × 400 × 250 mm`)** | Solid-wall heavy-duty Euro container `600 × 400 × 250 mm` (~45 L gross / ~30 L working) | 1 | Stationary 3-stage baffled sump on lower shelf in rear wet bay, accessed directly from `+X` right side (no slides needed, D-397, D-402) |
| 7 | **`100–200 µm` nylon filter sock + ceramic magnet** | Washable aquarium / biodiesel filter sock (`~Ø100 × 200 mm`) + bar magnet | 2 socks + 1 magnet | Stage 1 settling chamber under `Ø50` drop pipe |
| 8 | **Coolant pump** | 40–60 W submersible (15–25 L/min, 2.5–3 m head) or 1/8 HP CNC coolant pump (`240 V`) | 1 | Stage 3 clean chamber; switched by LinuxCNC `M8/M9` relay (`E23`) |
| 9 | **KSS 80mm Coolant Ring fittings (`G1/8"` + `3 × 1/4"`)** | **`1 × G1/8"`** male to `8 mm` push-in/barb inlet + **`3 × 1/4"`** swivel / Loc-Line nozzles (`~100 mm` flexible segments + `3 mm`/`4 mm` round tips) + `8 mm` bypass throttle ball valve | 1 set | Feeds P1S-printed PETG `KSS 80mm Coolant Ring` (`240°` C-gallery, D-400) + sump aeration bypass |

## D. Splash tub, EG mould stock & 2020 + PC enclosure (D-397, D-398, D-401 — B&Q / plasticsheets.com / KJN)
| # | Item | Exact spec | Qty | Notes |
|---|---|---|---|---|
| 10 | **`6 mm` solid clear PC (French doors only) + `6 mm` opaque PVC/ACP (splash tub)** | `6 mm` clear PC: **`2 × 323×776` (`0.50 m²` total, D-404)** + `6 mm` opaque white PVC/ACP splash tub (`2 × 709×195`, `1 × 638×160`, `1 × 638×68`, ~`0.42 m²`, D-398/D-404) + solvent cement | 1 lot | Clear PC only on the front French doors; opaque glued 4-sided splash tub bolted to `YFrame` |
| 11 | **`4 mm` white ACP (Dibond) panels (upper sides, rear, roof)** | Cut-to-size `4 mm` white ACP: upper sides (`2 × 870×334`), rear (`1 × 650×780`), roof (`1 × 650×870`, ~`1.8 m²`, D-404) | 1 lot | Opaque waterproof panels fitting `2020` T-slot seal |
| 12 | **`2020` aluminium extrusion + 4× accordion bellows + hardware** | `2020` slot-6 extrusion (~`10.5 m`: `4×820`, `4×650`, `5×870 mm`) + **4× flat pleated PVC/nylon accordion bellows** (`215 mm` tall × ~`550 mm` extended, `~10–15 mm` pleat depth, `Z=305..520`) + corner brackets, M5 T-nuts, `6× 2020` hinges, catches, glazing seal | 1 lot | Compact `690 W × 910 D × 820 H` Datron-style inboard wet-zone enclosure (D-404) |
| 13 | **EG pouring mould stock (`18 mm` melamine + `12 mm` MDF)** | `18 mm` white melamine-faced chipboard (1 sheet `2440×1220` or B&Q shelves) + `12 mm` MDF (1 half-sheet) | 1 lot | 22 straight-cut table-saw boards for the sloped single-drain EG base mould (D-397) |

## How to record
Fill in live price (ex/inc VAT), delivery to SA2, date, and URL — then pass back to record in `docs/bom.csv` and run the BOM generators.
