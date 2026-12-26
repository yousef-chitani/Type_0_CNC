# Second check of the cost pass and the missing screws (26 Dec 2026)

Owner: "check everything from the cut the parts list to the lowest cost and these screws". Checked: the lines of `docs/bom-cost-cut.md` (D-540 to D-546), the other priced lines with a readable page, and the short screws. By live curl, and in the app's built-in browser where curl is blocked. **`docs/bom.csv` is not changed.**

**Result: the cost pass holds.** The 137 lines add up to £6,829.16. Every swap that could be read shows its listed price. Small moves on other lines: **+£1.77** in all. The screws add **£3.36**.

## Read by Antigravity only before, now confirmed
| Line | Page today |
|---|---|
| M11 | 1 inch 6082-T6, 450 x 280: £90.62 |
| E12 | £28.03 + £14.66 = £42.69; delivery £14.95 + VAT = £17.94 |
| N02 | foam 2 x £4.34 + £3.91 + £1.80 = £14.39; doors 2 x £26.74 = £53.48 |
| T03 | £4.79 + VAT = £5.75 |
| M14 | £28.75 + £5.47 (Germany) = £34.22 |
| M09 | £181.56 + £27.95 (Germany) = £209.51, in stock |
| T18 | Screwfix 493LH £4.99 for a pair: confirmed for the first time |
| X22 | £29.99 |

LiMo in dollars, at our lengths: $159.57, $71.39, $44.84, $32.43, all unchanged. T13 and X06 unchanged.

## Put right the same day (D-548): £6,829.16 to £6,851.05
- **In the list:** the moved prices below but `E14` (an offer until 28 Dec, the order is in June), the screws below, `E36` with £8.80 VAT, `S04` at £7.37 a metre (+£0.12).
- **`F03`:** Aquacadabra German quartz gravel 1/8 inch, 2 x £24.99 = £49.98 delivered. The page gives no range in mm and does not say "washed": sieve it, and cast the test pieces with it.
- **`F22`:** Toolstation 97723, £4.99, 30 micron aluminium. The page says 315 C, probably a slip for F; enough for 50 C either way.
- **`X27`:** stays: only delivery is out of stock. In stock to collect in Swansea (that part read by Antigravity only).
- **`E13`:** its link was a DIN rail. The listings of the crimper and the 18 AWG wire are not recorded: find them again before order 1.
- **Screw lengths, from the model export and LiMo's STEP:** BF12 holds 31, so M6 x 50 goes 19 into the 30 thick riser. BF12 risers: one screw with 24 under the head (M6 x 30, 6 into the tube wall), two with 12 (M6 x 20). Z motor mount, plate row: 25.5 under the head, M6 x 35, 9.5 into the 15 thick plate.
- **Bought a little over the table below:** M6 x 12 45 (£5.29), M6 x 20 15 (£3.25).
- **Rack end blocks are the cylinder mounts:** 8 M5 into the cast-in nuts `F36`, about 90 to 100 long (the blocks are 81 tall), not M5 x 140 through the base.
- **Still open:** those 8 M5, 2 M6 on the motor side of the Z mount (the plate is about 40 too short), the 12 studs `F37`, the size of the clamp `S03`, the delivery of `E36`, `G16` and `M09` (only the baskets show it).
- **Also read, as listed:** `E43`, `P06`, the profile of `N01`, the bucket of `S05`. `M16` is on offer until 28 Dec (£4.79 each), not counted.

## Prices that moved
| Line | Listed | Today | Change |
|---|---|---|---|
| E14 chain, 2 m | 59.18 | 2 x 26.69 = 53.38 (offer to 28 Dec) | -5.80 |
| F18 silicone | 10.98 | 2 x 5.99 = 11.98 | +1.00 |
| N03 | 11.59 | 12.59 | +1.00 |
| E07 | 54.38 | 2 x 27.59 = 55.18 | +0.80 |
| S06 | 82.32 | 8 x 10.39 = 83.12 | +0.80 |
| E15 | 8.49 | 9.29 | +0.80 |
| T09 | 6.99 | 7.59 | +0.60 |
| X02 | 35.94 | 18.39 + 18.14 = 36.53 | +0.59 |
| E24 | 16.31 | 16.79 | +0.48 |
| E08 | 11.80 | 12.19 | +0.39 |
| A05, E18, X01 | 55.55 | 16.79 + 18.27 + 21.39 = 56.45 | +0.90 |
| M15, X23, E09, E10, E21 | 120.90 | 17.36 + 67.79 + 10.29 + 21.55 + 4.59 = 121.58 | +0.68 |
| S02, A12's cylinders, X18 | | 171.08; 2 x 41.09; M3 x 10 at 2.35 | -0.47 |

**AliExpress opens in the app's built-in browser** (no sign-in, no robot check on 26 Dec), so its lines can be re-read there.

## Faults and gaps
1. **`F03` is sold out** on Amazon (no price shown).
2. **`E36` pays UK import VAT too:** it comes from Germany, and `E45` covers only `M09` and `M14`. About £8.80 (20 % of £44.00) plus its own delivery is in no line.
3. **`F22`:** the page of the foil tape now says "NOT heat resistant". The tent runs at 50 C.
4. **`E28`:** its title gives the clamp range, 6 to 12 mm, so it holds the 9.5 mm spindle cable. The `bom.csv` text says the range is not on the page.
5. **`X27`:** the page marks it out of stock; Antigravity read "collect only" on 25 Dec. Look again before March.
6. **`G16`:** "collection only" on the K I Metals page is the notice for orders over 6 m long, not a rule for all orders. Delivery is free from £150 before VAT; the charge below that is still not seen.
7. Few left: `E28` 2, `P05`'s 8 x 5 tube 2, `X28` 3, `F35` nuts 5, pumps of `S05` and `S10` 8.
8. LiMo at today's rate ($1 = £0.783, 24 Dec) is dearer than listed, as `bom-cost-cut.md` says.

## Screws (Westfield, all in stock, inc VAT)
All 23 screw sizes priced at Westfield's cap and countersunk pages were read again: the same, but for M3 x 10. Changes to buy:

| Screw | Buy | £ | Change |
|---|---|---|---|
| M8 x 45 12.9, spindle clamp (size of the clamp not known) | 3 | 1.54 | +1.54 |
| M8 x 8 grub A2, flat point (4 needed; 4 and 5 are refused) | 10 | 2.29 | +2.29 |
| M6 x 50 12.9, Y BF12 blocks, if like X | 6, was 4 | 3.14 | +0.96 |
| M6 x 12 12.9 (1 short + 6 for the X chain and home sensor) | 42, was 35 | 5.08 | +0.52 |
| M6 x 20 12.9 | 6, was 5 | 1.40 | +0.22 |
| M4 x 20 A2, rack rails | 12, was 10 | 2.50 | +0.42 |
| M4 x 8 A2, for the 16 M4 x 12 A2 | 16 | 2.36 | -0.65 |
| M5 x 16 A2, for the 14 M5 x 12 A2 too | 24, was 10 | 3.79 | -1.94 |

**Length not decided, no price:** 6 M6 (Y BF12 risers), 2 M6 (Z motor mount), 12 M8 studs (`F37`). **Rack end blocks:** 8 M5 through 123 mm; M5 x 140 A2 is £43.72 for 8 without nuts, not in the sum: look for threaded rod.

## Not checked
JLCCNC (`M12`, `M17`, `M18`, `M19`, `A12`'s plates: owner's account); shipping of `M09`; `M10`, `E05`, `S01`, `E01`; igus (`S04`, `E43`); `M08`, `HM12-60` of `M13`; the crimper and wire of `E13`; `M16`'s shipping for two; the small tools of `X24`; the eBay and small AliExpress parts of `S05`, `N01`, `A12`; the sum of the fittings in `P06`; `CAT190` in `P01`; the 6 x 4 tube of `P05`; three of the four screw boxes of `T11`; nuts, washers, low-head and 12.9 black screws of `X18` and `X21`; whether Click Metal counts Swansea as "Dyfed" (£59.94).
