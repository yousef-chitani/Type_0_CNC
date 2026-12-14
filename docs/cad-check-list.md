# CAD check list: every new or changed part (owner, 14 Dec 2026)

The owner's list of what usually goes wrong in our CAD: **thin sections, too little material round bolt holes, clashes in motion, and parts that overlap.** Run this on every CAD change, whoever drew it, before it is shown to the owner, exported or quoted.

## How Gemini and Claude share Fusion work
1. Claude writes the brief: real sizes, what it must mount to, limits in X, Y and Z, and which vendor STEP files to use. No stand-ins.
2. **Gemini draws the first draft in a new, separate document. Never in `Type_0_v6`.**
3. Claude checks it against the list below and fixes it or sends it back.
4. Only Claude puts it into `Type_0_v6`. Saving is allowed if the model is not broken (D-453).
5. Only one of them works in Fusion at a time: both drive the same open program.

Best for Gemini: simple single parts such as brackets, covers, printed guides and mounts. Not: changes inside `Type_0_v6`, moving assemblies, castings.

## 1. Can it be made? (DFM)
- [ ] **Thin places:** measure the thinnest wall, web and rib, also between a pocket and the far face. Compare with the maker's published limit for that material and process (JLCCNC, or the printer's nozzle).
- [ ] **Round each hole:** material left from the hole's edge to the part's edge, to the next hole, to any pocket, and round counterbores.
  - Never less than 2.0 left, or 1.0 round a counterbore: our own rule in `cad/v6/mod_x_roller.py`. That is a bare minimum, not a target.
  - Aim for hole centre to edge of at least 1.5 times the screw size. Flag anything under that to the owner. (Rule of thumb, not yet agreed by the owner.)
- [ ] **Threads:** enough depth for the metal, and room below the screw's end in a blind hole.
- [ ] Inside corners have a radius a cutter can make; deep narrow pockets avoided; every face can be reached; few set-ups.
- [ ] Sheet metal: holes clear of the bends. Prints: layers not pulled apart by the load.

## 2. Can it be put together? (DFA)
- [ ] Every screw can go in along its line, and a real key or socket fits over it and can turn.
- [ ] Nuts can be held. Screw heads do not touch neighbours.
- [ ] The part itself has a clear way in, and can come out again for servicing.
- [ ] It cannot be fitted the wrong way round, or is marked. Common screw sizes are reused.

## 3. Does it clear everything?
- [ ] **Standing still:** overlap check of the new part against everything near it, hidden bodies noted.
- [ ] **Moving:** both ends and the middle of X, Y and Z, and the corners where two axes are at their ends. Include the tool change, the rack, doors, bellows, cables and chains.
- [ ] Give the smallest gap found and where, not just "passes".
- [ ] Scripts that already exist: `tools/fusion/v6_atc_change_check.py` (`check_gantry()`, `check_tool_change()`), `tools/fusion/v6_mod_x_roller_check.py`.

## 4. Report
Smallest wall, smallest material at a hole, smallest gap standing and moving, each with its place. List what was not checked.
