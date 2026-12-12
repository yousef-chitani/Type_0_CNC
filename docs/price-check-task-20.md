# Price check task 20: taller accordion bellows (12 Dec 2026) - HIGH PRIORITY, for Antigravity

**The owner is giving this to Antigravity, not Claude.** Project: Type 0 CNC (`Type_0_v6`). Buyer in **Swansea, SA2**. New items only. Only prices seen on a live page, with the date, VAT basis, pack size and delivery. Never estimate. Don't buy, don't message sellers.

**Why:** the splash strips at Z 270 to 305 hit the X rail (`docs/sketches/v6-splash-strip-clash.png`). The proposal is to drop them and start the bellows at Z 270 instead of Z 305. The owner has not confirmed this yet; the price helps decide.

## What to find
Flat pleated PVC or nylon accordion bellows (way covers), black, **4 pieces**: 2 for the front, 2 for the rear.

| Dimension (mm) | Front pair | Rear pair |
|---|---|---|
| Height, Z 270 to 520 (sellers usually call this the **width**) | **250** (was 215) | **250** (was 215) |
| Length stretched, at least | **627** | **514** |
| Length squashed, at most | **227** | **114** |
| Depth of the folds in the model | 12 | 12 |

Lengths come from the model (front Y -80 to 547, rear Y 676 to 790, gantry at the back) with 400 of gantry travel. Report these as found:
- the nearest sizes from 250 upwards if 250 is not sold, and whether the pleats can be cut to height;
- the real fold depth and squashed length: more than 12 deep, or longer squashed, must go back to the model before ordering;
- whether two bellows can be joined if none stretches to 627.

## Today's BOM line (`N01`)
4 x "245 mm" bellows, £34.76 inc VAT (AliExpress item 1005004387045582, 9 Dec 2026, only 3 left then). **Corrected 12 Dec 2026:** it is **1500 long**, not about 550, so it covers the 627 the front pair needs.

## Report back (fill in here)
| Seller, link | Height | Stretched | Squashed | Fold depth | Qty | Price inc VAT | Delivery to SA2 | Date | Stock |
|---|---|---|---|---|---|---|---|---|---|
| AliExpress [1005004387045582](https://www.aliexpress.com/item/1005004387045582.html) | 245 (its photo says 240) | 1500 | not stated | 15 | 1 | £8.62 | free | 12 Dec 2026 | 5 left |
| same | 265 | 1500 | not stated | 15 | 1 | £8.90 | free | 12 Dec 2026 | 3 left |
| same | 300 | 1500 | not stated | 15 | 1 | £10.39 | free | 12 Dec 2026 | no count shown (max 20 each) |
| Amazon UK B0HN4G2QHG | 245 | not recorded | not recorded | not recorded | 4 | £39.40 | included | 12 Dec 2026 | not recorded |
| eBay UK 366677041043 (Gloucester, 3 days) | 245 | not recorded | not recorded | not recorded | 4 | £46.00 | included | 12 Dec 2026 | not recorded |

Read by Antigravity on the live pages on 12 Dec 2026, not checked by Claude. No seller had 250.

## Does it fit the model? (Claude, 12 Dec 2026, read-only, `tools/fusion/v6_bellows_check.py`)
- **15 deep folds fit if they grow inwards** (X 325 to 310). Outwards there is no room: the gantry sideplates start at X 325. Checked with the gantry at home, 200 and 400 forward.
- **245 and 265 hit the same things; height makes no difference to clashes.** 265 must stand on the tub edge at Z 270 and go up to Z 535, lapping the top rail's face by 15. Downwards it would hit the tub, cheeks and rear cover. 300 (Z 270 to 570) also fits.
- **245 leaves 5 open at the top (10 if it is really 240)**; it would need a strip.
- **Left X limit:** with the spindle at X -235 (the modelled pose) its clamp is 1.0 from 15 deep folds (4.0 from 12 deep), and nothing mechanical stops it there. A soft limit at X -225 gives 11. The work (±200) and the rack (±168) don't need more.
- **Right rear bellows: the X chain's fixed-end support and its zip-tie plate pass through it**, with 12 deep folds too. 15 deep makes it 5.0 into the support instead of 2.0, and two M5x20 heads 2.3. The support must move at least 15 inwards, or the bellows needs a cut-out: settle it with the cable chains (plan Task 5).
- Belt cover lids: 0.2 in X, as before, no worse.
- **One 1500 piece may make a front and a rear:** 627 + 514 = 1141 stretched, so 2 pieces might do instead of 4. This needs two facts nobody states: that it may be cut, and the squashed length (the cut pieces must squash to 227 and 113.5).

- **Answer, 12 Dec 2026: keep 4 pieces.** The listing, its manual (read by Claude), all 35 reviews and the questions give no squashed length, no number of folds and nothing on cutting. The ends are resin plates, so a cut end would have none. Only the seller could settle it; nothing is assumed.

Don't change `docs/bom.csv`: the next session does that once the owner has decided. Commit only this file.
