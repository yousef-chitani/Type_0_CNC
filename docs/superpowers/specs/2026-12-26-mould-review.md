# Review of the three pour calculations (must-verify 3.4, 3.6, 3.7), 26 Dec 2026

Recalculated with separate code; theirs was run only to compare and to test its time step. Nothing here is measured. The three notes were not edited.

| Note | Verdict |
|---|---|
| Mould pressure | **Holds with a correction:** the wall-to-floor screws fail by a little |
| Plate bow | **Holds across the base. Does not hold for "tubes on before the pour: rail bow 1.0 to 0.12"** |
| Curing tent | **Holds with a correction:** the worst self-heating figure is wrong, the verdicts are not |

## The two claims that change the build
**1. "The casting fills the gap between the Y tubes." Right in the model.** `v61_boxes_2026-12-25.json`: `EG Monolithic Base` X -325 to 325, `YFrame Tubing` X -405 to -325 and 325 to 405, all Y 0 to 710. D-393 set it ("narrowed to 650"). The gap is exactly zero, and countersunk screws (`X25`) centre themselves, so the tubes cannot shift. "Any bulge" is a little strong: 0.39 is the bulge during a push, and part of it springs back. Rule 6 (648 inside) is right: 324 + 0.5 is still under 325.

**2. "Screw the Y tubes on before the pour." Not needed, and it cannot be built with the mould of the first note.**
- **No room.** The tubes run Z 80 to 200, the casting Z 80 to 140. An 18 mm wall takes X 325 to 343 and its uprights go to 443: inside the tube. Upside down, the tubes also hang 60 below the top of the mould floor. Before the pour they fit only if they *are* the side walls: waxed, with a floor 650 wide or less, raised so the tubes clear the bench.
- **No gain.** The 1.0 is the bow of the *base* without tubes. The rail sits on the tube, and a straight tube screwed on later bends only a little: 0.14 if fixed before the pour, **0.21 if after** (mid case; low 0.03 / 0.09, high 0.45 / 0.52), as the tubes are 6 times as stiff as the base. Their own script gives 0.137 with the tube screws carrying no lengthwise pull.
- `knowledge/07` §4 is only half right too: screwing on afterwards also locks stress in, unless the gap under the tube is filled first.
- "Before the pour" comes from the `X25` note in `bom.csv` (an audit line), not from a decision (none in D-393, D-399, D-497).

**Do:** pour with the tubes off, inside 648; post-cure; set the tubes on the plate with the gaps filled (shims or epoxy); screw; then pour the rail seats. This agrees with all three notes once they are corrected.

**New find:** the 20 screws sit only at the tube ends (Y 19 to 101 and 609 to 691); 508 mm between has none. If the tubes are pulled down onto a bowed plate, the inner screws carry about 10 kN each (mid, before) or 16 kN (after), against the 12 kN the note assumes, and up to about 0.7 mm can stay open under the middle of each tube. Another reason to fill the gap, not to pull it shut.

## Mould pressure
- Same answers: bulge 0.10 / 1.92 / 0.39 mm (weight; push, no uprights; push, uprights at 200), 0.48 at 230. Mix 1,366 Pa, plate 572 Pa, leak gap 0.030 mm.
- **Correction, "Wall slides on the floor":** 281 N is for the top layer. Tamping the *bottom* layer puts more on the floor edge: 675 x 35/60 = **394 N** (50 mm layer) or 405 x 45/60 = 304 N (30 mm layer), against 291 N a screw. Change "pass, just" to "fail", and rule 3 to **one 4 x 40 every 50 mm, or 5 x 70 every 100**.
- 675 N is 69 kg: someone leaning on the tamper with full weight can pass it. The source gives it for *horizontal* pushing by a braced person; say so.
- Add: walls and uprights under the plate's 80 mm overhang must not stand above the mix, or the plate rests on wood.

## Plate bow
- Same answers: bow across 0.44 / 1.10 / 2.21 without tubes (script mid 1.10); with tubes, by hand, 1.10 x (1 + 0.29 x 0.865) = 1.37 (script 1.38); test strip 0.33. Direction is right (middle low). Seats and skim after the cure do remove it.
- **Corrections:** (1) replace "Screwed on afterwards: about 1.0" with "about 0.2; the base alone 1.0"; delete "rail bow 1.0 to 0.12". (2) 55 MPa is the high case only; mid is 12, low 2: say "in the worst case". (3) Its hottest lock is 50 °C; the tent note's worst case is far above. If it locks at 75, cooling gives about 0.6 (mid) to 0.8 (high) across, not 0.20 to 0.45.
- Sources checked: Ampreg 1.64 %; 403 to 547 and 1,246 to 1,497 e-6 (the paper); 0.3 mm/m (Schneeberger); RAMPF 35 to 45 MPa. The paper's expansion goes to 27.4 e-6; the range used stops at 22.

## Curing tent
- Same answers: 432 / 800 W in card, 81 / 111 W in 50 mm PIR; middle case 36.5 °C (theirs 36 to 38). `F22` is card, against D-124's PIR: the FAIL stands.
- **Correction, "worst case 84 °C":** its 60 s time step is too long. The same script gives 88 at 10 s and 91 to 96 at 2 s; mine settles at about 100 with finer steps. Write **"about 90 to 100"**.
- That case also speeds up too fast with heat: 113 kJ/mol comes from comparing "at least 48 h recommended at 18 °C" with "earliest demould 16 h at 25 °C", two different kinds of figure. With 55 kJ/mol both codes give **74 to 75**. Still over 60, so the probe in the test brick is still needed.
- Sources checked and right: PIR, card, air films, reaction heat (310 to 380 and 509 J/g), demould and ramp, fire advice.

## Do they agree?
Yes on 650 x 710 x 60, 19.66 to 19.67 L, 44 to 46 kg, plate 6 mm and 26.9 to 27.1 kg (with or without holes), 12 studs, Ampreg 30 slow. They clash on when the tubes go on, and on the hottest lock temperature.

**Not checked:** screw strength in the tube wall; the real tube's flatness and width; the range of card thickness and air leaks; whether tamped mix pushes sideways as a liquid.
