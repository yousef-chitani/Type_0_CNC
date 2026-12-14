# Night check of part A (14 Dec 2026, 02:15 run)

Follows `docs/v6-improvements.md`. **Only item 1 (Fusion) was finished.** The session was past the owner's 130k token stop line, so items 2 to 5 were not started, except the LiMo draft below. Nothing was ordered, sent, decided or changed in the BOM, CAD or LinuxCNC.

Measured in `Type_0_v6` with read-only scripts. All sizes in mm, machine coordinates.

## A1. Rail seats: confirmed, there are none
| Axis | Tube face | Rail underside | Gap |
|---|---|---|---|
| Y1, Y2 | `YFrame Tubing`, top Z 200.00 | Z 200.00 | **0** |
| X upper | `XGantry Tubing`, top Z 430.00 | Z 430.00 | **0** |
| X lower | `XGantry Tubing`, underside Z 310.00 | Z 310.00 | **0** |

- The Y rails run Y 49 to 674 at X ±365; the X rails run X -320 to 305.
- The drive-side Y risers also sit on Z 200 (30 high), and the X HM12-60 riser on Z 430 (30 high). So do the BF12 risers at the far ends. A 3 mm seat under the rails only would put **every one of these risers 3 too low**, not just the ones in `M12`.

## A2. Z screw: the model does not match the BOM or the proposed fix
| Part | In the model | BOM |
|---|---|---|
| Screw | 1204, Z 347 to 647 (300 long), thread to Z 593 | `M05`: 1204 with BK10/BF10 ends |
| Bearing end | 9.88 diameter, Z 593.0 to 631.6 | - |
| Drive end | **8.0 diameter**, Z 632.0 to 646.6 (14.6 long) | - |
| Mount | **HM10-57**, bearing sleeve bore 10 (a hidden BK10 is there too) | `M13`: HM12-60-V, for a 12 mm shaft: does not fit |
| Coupling | **D25L30, 8 x 8** | `M08`: 10 x 10 |
| Motor | **NEMA 23**, 56.4 square, body up to Z 778.5 | `M10`: NEMA 24 with brake |

- The screw end in the model agrees with the proposal: a 10 mm mount, and a coupling with an 8 mm bore on the screw side.
- **New:** the model has the NEMA 23 motor and HM10-57, not the NEMA 24 brake motor and an HM10-60. Their fit on the Z plate and above the machine is not checked. The Z plate's mount holes are M6 at X ±23 from the centre, Z 605 and 618. Check the HM10-60's foot holes against these before `M12`.
- **Not checked:** the brake motor's shaft size. Report 06 says 10; nobody has opened the maker's drawing.

## A5. Real Z plate sizes, for the stiffness sum (sum not done)
X below is measured from the plate centre, which is X -235 in the model.

- **Plate:** 125 x 350 x 12, Z 274 to 624. Front face Y 536.5, back face Y 548.5.
- **Z rails:** two HGR15, 350 long, at X ±52. M4 holes at 60 pitch, from Z 299.
- **Blocks:** HGH15CA, 64 pitch. At the modelled position the centres are Z 527.3 and 591.3.
- **Spindle axis:** Y 441.47, so 95.0 in front of the plate. ER nut face at Z 381.8.
- **Upper support:** X roller front wall, 145 wide x 10 thick, Z 465 to 540. Six M6 at X ±32, Z 477, 501 and 525.
- **Lower support:** 3 mm bent steel bracket, upright leg Z 277 to 324. Five M6: X -32, 0 and 32 at Z 286.5, and X ±32 at Z 310.5.
- The plate also has holes at Z 429 and 453 that line up with no hole in the front wall. They are likely left over from the old roller.

**Why this matters:** the plate stands free for **84 mm** above the wall (Z 540 to 624). At the modelled position the upper blocks sit 51 above the wall. `tools/z_plate_stiffness.py` has a 90 block pitch, HGR20 rails, a 150 wide plate and lower block centres 115 above the nose. **The 12 to 35 µm in A5 is therefore not a V6 figure.** Do not choose a thickness from it.

The upper support is itself a 10 mm wall with an open top, and the lower one is 3 mm sheet. The sum should include both, not treat them as rigid.

## LiMo message (draft, not sent)
> Hi Amy,
>
> Four quick questions before we order in early January:
> 1. For the SFU1204 Z screw with BK10 ends, is the HM10-60 the right motor mount, and is the drive end 8 mm diameter?
> 2. How much axial play does the single SFU1204 nut have?
> 3. Is the motor hole spacing on the HM12-60 and HM10-60 49.5 or 50 mm?
> 4. If we order on 4 January, can everything ship before 27 January, ahead of your holiday?
>
> Thanks

## Not done
- A5 stiffness sum, and A6 / part E error budget.
- The two Antigravity answers: not opened.
- A10 (trim pot), A11 (VFD listing), A12 (import VAT).

## For the owner to decide
1. **A1:** rail seats or not, and how thick. All risers wait for this.
2. **A2:** approve the HM10-60 and an 8 mm screw-side coupling bore, once LiMo answers.
3. **LiMo message:** send it, or change it.
