# Run-up to the 4 January 2027 order (written 14 Dec 2026)

The owner's goal (14 Dec, by voice): CAD final, assembly dress rehearsal, last changes to the casting and then its mould, BOM complete and defined, cost savings once the CAD is finished, every basket filled and checked, then order from 4 January. This page is the order of work. Task detail stays in `.claude/NEXT_PROMPT.md`.

**Dated plan from now to first accurate cuts, with the January exams blocked out: `docs/commissioning-timeline.md` (16 Dec 2026).**

## What 4 January really needs
| Order | Date | Needs finished first |
|---|---|---|
| **Wave 1:** motors, spindle, electronics, **bench, frame steel and measuring tools** (£3,367.83 on 16 Dec, D-466, D-469) | **15 Jan** (moved from 4 Jan, D-465) | Sizes of everything bought: part A decisions, rehearsal of the moving parts, no open BOM lines in the wave, baskets checked |
| Wave 2: mould, screws, **LiMo motion parts** (£781.99, D-467) | 15 Feb | Rehearsal, fastener counts, mould drawing; LiMo's answers on `M13`, class H and shipping |
| Wave 3: epoxy, sand, tent (£345.35) | 1 Mar | Casting final |
| Wave 4: JLCCNC plates, fixture plate | 29 Mar | CAD final, all plates (`M12`, `M17`, `M18`) |

**So the casting and mould do not hold up Wave 1,** unless the owner wants everything ordered in January. But whatever changes a bought part must be settled before 15 January. LiMo is ordered after it reopens on 15 Feb (D-467), so `M13`, `M08` and the rail class are settled in February.

## Order of work
1. **Decide (owner, one sitting).** Part done 14 Dec (D-453 to D-456: steel Z plate, no taller roller). Left: plate thickness, then A1 to A14 in `docs/v6-improvements.md`. Biggest for the order: rail seats (A1), Z screw mount and coupling (A2), safety relay (A3), class C or H rails. Send the LiMo and VFD seller messages now: their answers take days.
2. **Finish the CAD.** Put the decisions into `Type_0_v6`: X roller, Z plate, motor and mount on Z, rail seats and risers.
3. **Dress rehearsal, mechanical parts** (plan Task 6, without cables). Log each failure, fix it, repeat that step. It must also give the fastener counts.
4. **BOM complete for Wave 1.** Every line: exact part, live price, link, date. Known gaps: `E32`, `E33`, `E14`, `S04`, `E10`, `M14`, German import VAT (£60.19), tube and its fittings (`M08` and `M13` are now Wave 2, D-467). `X20` (Wave 2) must change to 12.9.
5. **Cost pass,** after the CAD is fixed. Phase 1 stood at £4,927.35 on 12 Dec and Phase 1+2 was £189.52 over £5,500, before `M17`, `M18`, `E32` and the VAT.
6. **Baskets (28 Dec to 14 Jan; re-check 11 to 14 Jan).** Fill each seller's basket, then check line by line against the BOM: part number, quantity, shipping, VAT. The owner logs in and pays.
7. **15 Jan: the owner orders Wave 1** (D-465; was 4 Jan, moved after the 14 Jan exam).
8. **After that:** cable runs, casting changes (part B of `docs/v6-improvements.md`), mould drawing, then Waves 2 to 4.

**If time runs short:** hold back `S04` and `E14` (cable and chain lengths depend on the cable runs). They are small and can follow later.

## Cheaper water tube (owner, 14 Dec)
The owner thinks £66.79 for 25 m at RS is too dear, and suggests AliExpress or Screwfix. Not checked yet. About 11 m is needed, so half of that pack would be waste: look for cut lengths too.
Must have: 12 outside x 8 inside, polyether (not polyester) polyurethane, bend radius under 75, usable in a moving chain, water with 5 to 8 % soluble oil. A seller that does not state ether is not a match. Price the fittings with the tube, as `S05`'s barbs do not suit it. Ask Antigravity.
Also worth pricing: cheaper hose for the parts that do not move, with the good tube only in the chain.

## Who does what: Claude or Gemini (in Antigravity)
The owner has roughly five times more weekly quota on Gemini than on Claude, and rates it slightly worse (owner, 14 Dec). So Gemini does the long reading and searching; Claude decides, models and checks. Use `C:/Users/FQN/claude-antigravity/ask.mjs`.

| Step | Give to Gemini | Keep in Claude |
|---|---|---|
| 1. Decisions | Finding datasheets, drawings and part options: rail seat epoxy, safety relay, M8 sensors, chain-rated spindle cable | Questions to the owner, recommendations, D-numbers |
| 2. CAD | Finding STEP files and drawings (links only); **first drafts of simple parts in a separate Fusion document** | Checking each draft with `docs/cad-check-list.md`, all changes to `Type_0_v6`, stiffness sums |
| 3. Rehearsal | First draft of the assembly order from the repo; second reader who looks for missing steps, tools and screws | Checks in Fusion, the final steps |
| 4. BOM | **Live price, stock, delivery and link for every Wave 1 line,** one seller per question; a read of `bom.csv` for lines that contradict each other | Checking the answers, editing `bom.csv` |
| 5. Cost | Two or three cheaper matches for each of the dearest lines | Whether the part really fits |
| 6. Baskets | Comparing basket contents the owner pastes in against the BOM | Final line-by-line check; the owner logs in and pays |
| 7. Casting, mould | Long reading on epoxy granite, release agents, melamine moulds | Mould drawing, quantities |

**To really save Claude's quota**
- One seller or one subject per question, with exact sizes and what counts as a match. Ask for a table of at most 15 lines: part, price, stock, link, what it could not see. Long answers cost Claude as much to read as they save.
- Put several questions in the queue at once and do other work meanwhile. One runs at a time, at most 10 an hour.
- Check by sample: open the page for anything dear, safety related or surprising, and every price before it goes into the BOM.

**Browser (owner, 14 Dec):** Gemini now has a skill, `playwright-flash`, that drives Microsoft Edge in the background with the owner's logins. Ask for it by name in every price question. It may read baskets but must not change them or check out. **Not yet tested through the Claude bridge:** the bridge's permission list names websites only, so the first run may need the owner's approval in Antigravity.

**Limits:** through the bridge, Gemini may read this repo but not change files, message people or buy. The bridge's own rules do not mention Fusion, so Fusion drafts are started by the owner in Antigravity for now, with a brief written by Claude.

## Purchase order review (16 Dec 2026)
Owner's choices: D-466 to D-470. Waves now: 1 on 15 Jan £3,367.83 (52 lines), 2 on 15 Feb £781.99 (13), 3 on 1 Mar £345.35 (10), 4 on 29 Mar £608.98 (7, with the micrometer `X22` and probe `X23`). Phase 1 £5,104.15; Phase 1+2 £5,880.16, £380.16 over £5,500.

**Next (owner, 16 Dec): just-in-time ordering.** The owner has about £400 now, must keep at least £500 for living, and gets the money in lumps on set dates (dates and amounts not given yet). The spindle set moves to late June. Draft order points, by first use: 15 Jan bench, steel, tools, Mesa £965.05; late Jan cabinet electrics £517.27; motors and drivers £403.10 (late Jan or June); 1 Mar mould and casting £428.70; 26 Apr LiMo and JLCCNC £813.53 + `M17`/`M18`; late June spindle, VFD, cooling, fasteners £1,515.19; July sensors, chain, cable £81.64; September fixture plate, holders, micrometer, probe £379.67. **The wave table above still has the four waves; it changes when the lump dates are in.**

**Not to be ordered as they stand, and what each needs:**
| Line | Wave | Needs |
|---|---|---|
| `E32` DIN duct | 1 | A live RS price (RS blocks curl; owner's basket or Antigravity), by 14 Jan |
| `E33` 3 mm alu sub-plate | 1 | Phil's Express Metals quote (asked; it replaces the £18 estimate), by 14 Jan |
| `E10` M8 sensors | 1 | Priced and chosen (D-463); its 1.2 m leads must be lengthened: add the joint or longer lead to the cable plan |
| `S04` spindle cable | 1 | Buy only with the cable chain (D-462); the chain (25 × 77) waits for the owner's choice and the hose |
| `E14` chain | 1 | The 25 × 38 chain priced is too small; replace with the 25 × 77 once chosen, with its length |
| `E04`, `M09`, `M14` | 1 | The £10 DE shipping on `E04` is an estimate; check in the basket |
| `M13` motor mounts, `M08` couplings | 2 | How the NEMA 24 bolts to the 49.5 holes (LiMo at 50, M4 with nuts, or open the motor holes to 6: `v6-part-a-checks.md`); then the HM10-60 for Z |
| `M01` to `M03` rails | 2 | Class H price from LiMo (D-459; priced as class C) |
| `M05` screws | 2 | LiMo's DDP sea shipping for the four V6 screws (the $129 is an old figure) |
