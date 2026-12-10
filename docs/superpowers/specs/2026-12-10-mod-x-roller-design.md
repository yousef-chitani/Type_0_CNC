# V6 Mod X-Roller: 5-plate 6061 box top roller (design)

Date: 10 Dec 2026 (76th session). Task 35. Status: **approved by the owner, 10 Dec 2026 (D-429).**

## Why
Sourcing RHS/SHS steel (K I Metals, Dyfed) is dearer and more tedious than ordering simple milled plates from JLCCNC (owner, 10 Dec 2026). The X roller's top half is PrintNC's `120 × 80 × 3` RHS `XRollers` tube plus a shim and two end plates; replace it with flat 6061-T6 plates, as D-425 did for the Y rollers.

## Goals
- **Guiding rule (owner, 10 Dec 2026):** minimise complexity: an assembly that is simple to put together and cheap to machine. When in doubt, fewer plates, fewer holes, simpler joints.
- The X roller top half made only of milled 6061-T6 plates from JLCCNC; no tube to source.
- Plates face-only (no edge holes), so each fits the JLCCNC \$2–\$7 Special Deal (D-424, D-426); the owner drills and taps the edge holes through PETG jigs on a pillar drill (D-426, D-428 method).
- Nothing around the roller moves: same envelope as the old tube, so X travel, the Z plate, the X sensor, the chain end, the Z motor and the ATC clearances are unchanged.

## Non-goals
- **The bottom half stays:** `M12_XRoller_Bottom_150x125x47_3mm_304SS` (bent 2/3 mm 304SS, JLCCNC, already in `M12`) is kept as is (owner, 10 Dec 2026).
- **The Z plate stays:** `2Z 350mm ZPlate` (X −297.5..−172.5, Y 536.5..548.5, Z 274..624) is not changed; the new front plate matches its existing top-roller holes.
- No change to the X rails, blocks, ballscrew, DFU1605 nut, BF12 or motor.

## Anti-goals (a failure even if it works)
- A plate that needs a JLCCNC edge hole (drops out of the Special Deal), unless the owner agrees.
- Any clash with the moving or fixed parts over the full X travel, or a lost mm of X travel.
- A stand-in for a real part: all mating geometry comes from the real bodies in `Type_0_v6_Mod_X_Roller`.

## Approaches considered
- **A. 5-plate closed box, same envelope (chosen by the owner).** Floor, front wall, back wall, −X end, +X end (nut). Stiffest; same method and jig style as the Y roller; nothing around it changes. About 30–40 edge holes drilled by hand.
- B. Three thick plates, open U (floor, front, +X nut end). Fewer parts and edge holes, less stiff; the sensor and chain end need new brackets. The owner first picked it, then switched to A.
- C. Box as A, but with JLCCNC drilling the edge holes. No jigs, but full CNC price; D-426 already chose against this for Y.

## Where it is built
Fusion document **`Type_0_v6_Mod_X_Roller`** (unsaved; the owner saves it), made by `tools/fusion/v6_mod_x_roller_import.py`. World coordinates = `Type_0_v6`, mm. Groups: `Reference (Type_0_v6)` / `Gantry & X drive (fixed)`, `Travel limits (fixed)`, `Carried by X roller`; hidden `Old PrintNC X roller (to replace)`. Build the new plates in a new top-level component `V6 Mod X-Roller (6061-T6)`, with a `Mod X-Roller Fasteners` component, as in the Y design. Port into `Type_0_v6` only after the owner approves the result (hide the replaced occurrences, never delete).

## What it replaces (hide, do not delete)
`XRollers` (tube, X −310..−160, Y 556.5..676.5, Z 460..540), `XRollerShim` (X −297.5..−172.5, Y 548.5..556.5, Z 460..540), `X 1610 Nut Plate` (X −167.5..−152.5), `X 1610 Fill Plate` (X −317.5..−302.5), the 6 M5 threaded tie rods + nuts through them, and the old `XRoller Fasteners` that go with the tube. `M12_XRoller_Shim` leaves the `M12` BOM line.

## Envelope and fixed interfaces (measured in the reference design)
- **Envelope:** X −317.5..−152.5 (old fill plate outer face to nut plate outer face), Y 548.5..676.5 (Z plate back face to gantry back face), Z 460..540.
- **Floor seat:** the 2 top `X HGW20CC` blocks, tops at Z 460, Y 585..648, X −316.9..−238.1 and −231.9..−153.1. Block screws today: **8× M6** at X −297.5, −257.5, −212.5, −172.5 and Y 590, 643, from above.
- **Ballscrew:** axis Y 616.5, Z 485 (Ø16: Z 477..493). Passes through the −X end plate (clearance bore, as the Y `Back_Plate` Ø24).
- **DFU1605 nut (`X DFU1605 Nut`, real vendor body):** body Ø28 (Z 471..499) from X −242.5 to the +X plate; the **flange (40 mm flats, Y 592.5..640.5, Z 465..505) is outside the box**, X −152.5..−142.5 (73rd session measured the flange face on the old nut plate; the body bbox X −187.5..−142.5 is loose). Inside the box only the Ø28 body needs clearing (Z 471), so the trough stays shallow and clear of the block-screw counterbores at Y 590/643. The flange bolts to the outer face of the +X end (now the nut plate, face X −152.5) with the 6-hole M5 pattern already used on the Y `Front_Plate` (Ø29 bore, 6× Ø4.2 tap-drill on PCD 38 at 0/45/135/180/225/315°). Measure the nut bodies in the design before cutting: the floor needs a trough (as the Y `Bottom_Plate`) to clear Z 465 / 471 with ≥ 1 mm.
- **Z plate to roller (D-430):** 6× M6 at X −267 and −203, Z 477 / 501 / 525 (existing Ø7 Z plate holes; PrintNC's `M6x20 Top Roller` is a 2×3 pattern), going +Y from the Z plate front into the roller. The new front wall is tap-drilled there (face holes, Y direction).
- **Tram bar dropped (D-430):** `2Z ZPlate Tram Bar` (X −285..−185, Y 547..572, Z 495..507) and its 2 `M6x20` are hidden; they sat inside the roller space and clashed with the old shim and tube.
- **Back face covers:** the sensor mount covers X −207.5..−177.5, Z 450.5..500.5; the chain end covers X −300..−270, Z 470..510. No joint screw heads there.
- **DFU1605 flange holes (measured):** 6× Ø5.5 on PCD 38 about (Y 616.5, Z 485), at 0°/45°/135°/180°/225°/315° from +Y (none at ±Z).
- **Back face (Y 676.5) carries:** `XRoller Sensor Mount` (2× M6 at X −185, Z 477.5 and 492.5) and `XAxis Chain Travel End Support` (2× M6 at X −285, Z 477.5 and 492.5). The new back wall is tapped there, same positions, so both printed parts stay.
- **Limits:** bottom roller and its screws below Z 460 are unchanged; Z motor is above Y 547 at Z 653+; X travel ends at `X BF12` (X −354.8) and the `X HM12-60 Riser` (X +306); both Mod Y-Rollers rise to Z 420 at X ±325.
- **Stray screw (D-430):** `M6x12 (2)` at X −230, Z 453 runs through solid Z plate and holds nothing: removed with the replaced parts.

## The 5 plates (proposal; sizes are the builder's to settle within the envelope)
> **Superseded** by "Builder decisions (77th session, modelled)" at the end (6× M6 front wall per D-430, plain block holes, front wall Z 465..540 on the floor lip).
- **Floor:** on the 2 top blocks, about 15 mm (Z 460..475). 8 counterbored M6 block holes. A filleted trough along X under the nut and screw (as the Y `Bottom_Plate` `32 × 5 R4` trough), clearing the Ø28 nut body (Z 471) and the Ø16 screw with ≥ 1 mm. Face-only.
- **Front wall:** Y 548.5.., about 10 mm (takes the shim's place), Z 460..540. 2× M6 tapped for the Z plate screws.
- **Back wall:** ..Y 676.5, about 10 mm, Z 460..540. 4× M6 tapped for the sensor mount and chain end.
- **−X end plate:** at X −317.5.., about 8–10 mm. Clearance bore for the ballscrew.
- **+X end (nut) plate:** ..X −152.5, about 10–15 mm. Ø29 bore + 6× M5 flange pattern.
- **Joints:** as the Y roller: the end plates screw into the edges of the floor, front and back (edge holes, drilled through a jig); front/back to floor by the builder's choice (edge screws or a shear key / dado like the Y `Bottom_Plate`). The box is open at the top (Z 540), as the Y box is open to the gantry.

## Scope of this task (builder's call, 76th session)
Design the plates and fasteners in `Type_0_v6_Mod_X_Roller` and run the checks below; the owner reviews the model. STEP exports, BOM edits, edge jigs and the port into `Type_0_v6` are the next steps, after that review. The JLCCNC monthly promo split (more candidates than the 10 pcs allowance) is settled in P3, not here: the design does not change for it.

## Left to the builder (decide and record)
Plate thicknesses, which plate laps which, joint screw sizes and counts, trough size, fillet radii (no unmillable internal corners), and joint details. **Open top: keep 5 plates, no lid** (owner: either is fine; the guiding rule favours fewer parts). Report the box's torsional stiffness against the old 120 × 80 × 3 RHS for the record, but add a 6th plate only if the owner asks after seeing it. Then: DFM (no sharp internal corners), DFA (every screw reachable; blind taps ≥ 2.7 mm clear), clash check over the full X travel, Special Deal fit (face-only, size), BOM (`M12` loses the shim; new line for the X plates; fasteners in `X21`), and the edge jigs (one per plate type, as D-428).

## Builder decisions (77th session, modelled)
Full table: `cad/v6/mod_x_roller.py` and the plan. In short:
- **Floor** X −307.5..−162.5, Y 548.5..666.5, Z 460..475: front rebate (Y 548.5..558.5, Z 465..475) carries the front wall on a 5 mm lip; 8× plain Ø6.5 block holes (M6×25 from above, as D-425); trough Y 600.5..632.5, Z 470..475 from X −247.5 (R4) to the +X end.
- **Front_Wall** Y 548.5..558.5, Z 465..540: 6× M6 (Z plate, M6×16). It bears on the floor lip and the step (1450 + 1448 mm² in the model); held to the end plates by 4× M4.
- **Pull-off (for the owner's review):** the front wall bears on the floor downward and in +Y; in −Y (pulled away from the box) only the 4× M4 into its ends tie it to the box. The section stiffness figures do not cover that joint.
- **Back_Wall** Y 666.5..676.5, Z 460..540: 4× M6 (sensor mount, chain end; the old M6×12 reused), 2× M4×16 CB into the floor (outside the printed parts' footprints).
- **End plates** 10 mm: −X Ø24 bore, +X Ø29 + 6× M5 (DFU1605 flange outside); each 2× M5×18 into the floor and 4× M4×16 into the walls, counterbored on the outer face.
- **Edge holes (owner, jigs):** floor 4× M5 + 2× M4, front wall 4× M4, back wall 4× M4 = 14. Plus the face holes JLCCNC cuts.
- **Stiffness (section only):** torsion GJ 0.023 × old RHS, vertical bending 0.47 ×, horizontal 1.03 ×. The box is short, closed by the end plates and bolted to both blocks, so the open-section figure overstates the loss; a lid closes it (owner's call).
- **Checks:** offline `--check` pass; Fusion: 0 disallowed overlaps (the DFU1605 grease nipple touches the +X plate 0.20 mm³, exactly as the old nut plate), inside the old envelope, X travel −4.1..+459.1 mm 0 clashes. DFA: the Z plate screws go in before the spindle clamp, `2Z Tram Plate` and coolant ring (as PrintNC).
