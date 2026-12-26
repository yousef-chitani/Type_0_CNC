# Stock metal sourcing breakdown (Type_0_v6, 11 Dec 2026)

Every BOM line that is bought as stock metal (bar, tube, sheet, plate) and where it is cheapest. Machined parts (JLCCNC `M12`, `M17`, `M18`, `A12`), extrusion (`N01`) and ACM/plastic panels (`N02`) are not stock metal and are left out.

All prices inc VAT. Sources:
- **K I Metals** (Birmingham, not Swansea: corrected 26 Dec 2026; delivery is free from £150 before VAT): live Store API by curl, 11 Dec 2026. Per metre ex VAT, cut to any length from 50 mm, 2 cuts free then £1 per cut. Delivery to a home address not shown.
- **Express Metals** (Winch Wen, SA1 7ER, collect only, no home delivery): quote 0000748600, 11 Dec 2026, valid 24 h. Hollow sections and flat bar only as full bars (7.5 m / 12 m / 6 m) with offcuts; plate cut to size.
- **metals4U** / **Aluminium Warehouse**: BOM prices (8 Dec / 2 Dec 2026).

## Per part

| BOM | Part | Cut list | K I Metals | Express Metals | Other | Cheapest |
|---|---|---|---|---|---|---|
| G16 | RHS 120×80×6 (YFrame) | 2 × 710 | 1.42 m × £45.28 = **£77.16** | £210.00 (full 7.5 m bar) | — | **K I Metals** |
| G16 | SHS 120×120×8 (XGantry) | 1 × 810 | 0.81 m × £67.05 = **£65.17** | £607.20 (full 12 m bar) | — | **K I Metals** |
| G16 | Flat 20×6 (ATC strips) | 2 × 360 | 0.72 m × £2.31 = **£2.00** | £17.76 (full 6 m bar) | — | **K I Metals** |
| G16 | Plate 6 mm (base bottom) | 1 × 810 × 710 | not listed | **£115.20** (at 810 × 709; re-quote at 710 asked) | metals4U £235.45 | **Express Metals** |
| E12 | Galv sheet 2 mm (backplate + EMC divider) | 820 × 330 + 150 × 300 | not listed | asked (draft to Phil) | metals4U £68.80 (+£14.40 delivery once the plate leaves metals4U = £83.20) | metals4U until Express replies |
| E33 | Alu sheet 3 mm (bulkhead sub-plate) | 820 × 170 | not listed | asked (draft to Phil) | none: £18.00 estimate only | **unpriced** |
| M11 | Alu plate 6082-T6 25 mm (fixture plate) | 450 × 280 | not listed | asked (draft to Phil) | Aluminium Warehouse £183.71; Click Metal £90.62, 25.4 thick, in one order with E12 | **Click Metal** (D-543) |

K I Metals cuts: 5 pieces = 5 cuts, 2 free, so +£3.00 ex (£3.60 inc). **K I Metals order: £144.33 inc before cuts → £147.93 inc.**

Not needed (in Express quote 0000748600 only): SHS 80×80×3 2 × 150 (dropped, D-425) and flat 80×8 2 × 709 (old cast-base Y-tube pads; YFrame now sits on the 6 mm plate). Do not buy.

## Totals

| Plan | G16 | E12 | E33 | M11 | Total |
|---|---|---|---|---|---|
| BOM today (K I Metals £192.41 + metals4U plate) | £427.86 | £68.80 | £18.00 est | £183.71 | **£698.37** |
| Split: K I Metals tubes/flat + Express plate | £263.13 | £83.20 | £18.00 est | £183.71 | **£548.04** |

Saving about **£150**, before any Express prices for E12 / E33 / M11. **Applied to `bom.csv` on 11 Dec 2026** (G16 £263.13, E12 £83.20): Phase 1 £5,011.89 → £4,861.56; Phase 1+2 £5,622.89.

The live K I Metals price (£147.93) is about £44 under the £192.41 held in `G16`. That figure still contained the dropped 80×80×3 SHS and earlier extra cuts; re-check it on the K I Metals cart before ordering.

## Open

1. Email sent to Phil (Express) on 12 Dec 2026, reply awaited: asks for the plate at 810 × 710, the E12 galv pieces, the E33 alu sheet and the M11 6082 plate.
2. K I Metals: read the cut charge and the delivery to SA2 on the cart.
3. When Express replies: update `G16` (plate at 710), `E12`, `E33`, `M11` in `bom.csv` and regenerate the BOM outputs.
