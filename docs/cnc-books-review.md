# Two CNC books: what they add to the Type 0 V6 (16 Dec 2026)

Antigravity (Gemini) read two books for the owner; Claude checked each finding against `docs/` and the key sentences against the books themselves. Agreed by both: **no design or BOM change.** Three short notes for commissioning and Phase 2 follow.

Sources (owner's copies, not in the repo):
- **Kief** = H. B. Kief, H. A. Roschiwal, K. Schwarz, *The CNC Handbook*, Industrial Press, 2022.
- **Overby** = A. Overby, *CNC Machining Handbook*, McGraw-Hill, 2011. Mostly old hobby-router material.

## Already covered (nothing to add)
| Book point | Where the repo has it |
|---|---|
| VFD brake resistor (Kief ch. 9) | `v6-part-a-checks.md` (seller question drafted), `v6-improvements.md` A11, `knowledge/02-wiki-electrical.md` |
| Door interlock (Kief ch. 6, 8) | `E15`, cable `C32`, `linuxcnc.md` section 7 Phase 2, `knowledge/03-course.md` F9 (guard lock or delay: the spindle coasts 10 s or more) |
| Screw whip, buckling, inertia ratio (Overby app. C; Kief ch. 10, 12) | `v4-sizes.md`, `z-axis-assessment.md`, `knowledge/03-course.md` F8 and the inertia table (0.1 to 0.43). Y belt is 1:1, so half the teeth are in mesh |
| Warm-up, temperature (Kief ch. 8) | `cnc-course-review.md` items 7 and 8 |
| Limit and safety switches normally closed (Overby ch. 1) | D-448: five M8 PNP-NC sensors |

## New notes

**1. Enclosure windows (Phase 2, `N02`).** Kief ch. 8, "Machine Enclosures": only silicate glass stays clear under hot chips; plastic survives impact from large parts better; so composite windows are common; windows must be firmly held in their frames so they cannot be pushed out with little force. No thickness or replacement interval is given. *V6 option (ours, not the book's):* a thin replaceable PC or PETG sheet inside the PC front doors. **Open: door thickness.** D-401, D-404 and `requirements.md` say 6 mm PC; `bom.csv` `N02` prices 4 mm (£49.58 for two), with no decision found for the change. Owner to choose, and a frame that clamps the pane all round.

**2. ISO20 taper at high speed (operating rule).** Kief ch. 13, "Milling": steep-taper holders (DIN 69871) are used up to 10,000 rpm; above that the spindle bore widens from centrifugal force, the taper is pulled in too deep and may stick. The JGL-80 runs to 24,000 rpm on ISO20. *Our corollaries (not in the book):* keep tapers clean (the taper-clean blast is already planned), check the release stroke at commissioning, and do not leave a holder sitting in a hot spindle after high-speed cuts. If a holder sticks, this is the first suspect.

**3. Commissioning on the finished machine** (after `linuxcnc.md` section 6, which stops at bench tests):
- **Circle test.** Kief ch. 4, "Compensations" (figs. 4.35 to 4.39): one circular test shows backlash, quadrant (friction) spikes and squareness together. Software compensation only fixes repeatable errors, after the mechanics are set. A dial-indicator circle is enough; no ballbar is bought.
- **Speed limits at 80 %.** Overby ch. 4, "Stepper Motors": find where the motors start to lose steps, then set velocity and acceleration to 80 % of that. For the closed-loop CL57T, take 80 % of where the drives alarm. Applies to `MAX_VELOCITY`/`MAX_ACCELERATION` in `type0.ini`.
- **Probe before the finish pass** (needs a probe; none in the BOM). Kief ch. 21, "Potential for Improvement for Process Control", fig. 21.14: on a ±0.02 mm part, setup only gave 12.1 % rejects (Cpk 0.39); semi-finish, probe, correct the tool by 75 % of the measured error, then finish gave 0.0005 % (Cpk 1.47). Same chapter: calibrate the probe's stylus ball and centre offset before first use and after changing the stylus or probing speed.
