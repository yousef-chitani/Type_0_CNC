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
4 x "245 mm" bellows, £34.76 inc VAT (AliExpress item 1005004387045582, 9 Dec 2026, only 3 left then). `N01` says about 550 stretched, which is **less than the 627 the front pair needs**: check this item's real length as well, and price it again for comparison.

## Report back (fill in here)
| Seller, link | Height | Stretched | Squashed | Fold depth | Qty | Price inc VAT | Delivery to SA2 | Date | Stock |
|---|---|---|---|---|---|---|---|---|---|

Don't change `docs/bom.csv`: the next session does that once the owner has decided. Commit only this file.
