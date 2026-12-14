# Run-up to the 4 January 2027 order (written 14 Dec 2026)

The owner's goal (14 Dec, by voice): CAD final, assembly dress rehearsal, last changes to the casting and then its mould, BOM complete and defined, cost savings once the CAD is finished, every basket filled and checked, then order from 4 January. This page is the order of work. Task detail stays in `.claude/NEXT_PROMPT.md`.

## What 4 January really needs
| Order | Date | Needs finished first |
|---|---|---|
| **Wave 1:** motion parts, motors, spindle, electronics (£3,164.80 on 12 Dec) | **4 Jan** | Sizes of everything bought: part A decisions, rehearsal of the moving parts, no open BOM lines in the wave, baskets checked |
| Wave 2: frame steel, bench, mould, screws | 15 Feb | Rehearsal, fastener counts, mould drawing |
| Wave 3: epoxy and sand | 1 Mar | Casting final |
| Wave 4: JLCCNC plates, fixture plate | 29 Mar | CAD final, all plates (`M12`, `M17`, `M18`) |

**So the casting and mould do not hold up Wave 1,** unless the owner wants everything ordered in January. But whatever changes a bought part must be settled before 4 January. LiMo is closed 28 Jan to 14 Feb, so its parts must leave before then.

## Order of work
1. **Decide (owner, one sitting).** Taller X roller and 20 mm Z plate first (`docs/sketches/v6-taller-x-roller.png`), then A1 to A14 in `docs/v6-improvements.md`. Biggest for the order: rail seats (A1), Z screw mount and coupling (A2), safety relay (A3), class C or H rails. Send the LiMo and VFD seller messages now: their answers take days.
2. **Finish the CAD.** Put the decisions into `Type_0_v6`: X roller, Z plate, motor and mount on Z, rail seats and risers. First ask the owner about the unsaved changes in Fusion.
3. **Dress rehearsal, mechanical parts** (plan Task 6, without cables). Log each failure, fix it, repeat that step. It must also give the fastener counts.
4. **BOM complete for Wave 1.** Every line: exact part, live price, link, date. Known gaps: `E32`, `E33`, `E14`, `S04`, `E10`, `M08`, `M13`, `M14`, German import VAT (£60.19), tube and its fittings. `X20` (Wave 2) must change to 12.9.
5. **Cost pass,** after the CAD is fixed. Phase 1 stood at £4,927.35 on 12 Dec and Phase 1+2 was £189.52 over £5,500, before `M17`, `M18`, `E32` and the VAT.
6. **Baskets (28 Dec to 3 Jan).** Fill each seller's basket, then check line by line against the BOM: part number, quantity, shipping, VAT. The owner logs in and pays.
7. **4 Jan: the owner orders Wave 1.**
8. **After that:** cable runs, casting changes (part B of `docs/v6-improvements.md`), mould drawing, then Waves 2 to 4.

**If time runs short:** hold back `S04` and `E14` (cable and chain lengths depend on the cable runs). They are small and can follow later.

## Cheaper water tube (owner, 14 Dec)
The owner thinks £66.79 for 25 m at RS is too dear, and suggests AliExpress or Screwfix. Not checked yet. About 11 m is needed, so half of that pack would be waste: look for cut lengths too.
Must have: 12 outside x 8 inside, polyether (not polyester) polyurethane, bend radius under 75, usable in a moving chain, water with 5 to 8 % soluble oil. A seller that does not state ether is not a match. Price the fittings with the tube, as `S05`'s barbs do not suit it. Ask Antigravity.
Also worth pricing: cheaper hose for the parts that do not move, with the good tube only in the chain.
