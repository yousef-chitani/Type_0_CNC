# Run-up to the 4 January 2027 order (written 14 Dec 2026)

The owner's goal (14 Dec, by voice): CAD final, assembly dress rehearsal, last changes to the casting and then its mould, BOM complete and defined, cost savings once the CAD is finished, every basket filled and checked, then order from 4 January. This page is the order of work. Task detail stays in `.claude/NEXT_PROMPT.md`.

**Dated plan from now to first accurate cuts, with the January exams blocked out: `docs/commissioning-timeline.md` (16 Dec 2026).**

## What each order needs (one per stage, D-533; list in `phase1-schedule.md`)
| Order | Week | Needs finished first |
|---|---|---|
| **1:** benchtop, steel to drill, mini PC, first electronics (£1,159.40) | 18 to 24 Jan 2027 | Bench cut list; steel sizes (`G16`) |
| **2:** electronics and motors (£665.29) | 25 to 31 Jan 2027 | Cabinet parts final; size of the fixture plate `M11`, 450 × 280 (D-543) |
| **3:** structure: base plate, mould, casting (£553.14) | 1 to 7 Mar 2027 | Mould drawing, casting final |
| **4:** mechanics: rails, screws, plates (£1,216.41) | 26 Apr to 2 May 2027 | Rail-seat method (riser height), `S03` measured, `M13` bolt-up, LiMo answers, CAD final for the plates |
| **5:** mechanics: screws, chains, rail seats (£277.97) | 28 Jun to 4 Jul 2027 | Rehearsal (fastener counts), chain and hose choice, cable lengths |
| **6:** pneumatics and spindle (£1,879.53) | 16 to 22 Aug 2027 | Seal air flow and pull stud from Jianken; frame and axes together; money (D-532) |
| **7:** system test: tool rack, holders, tooling (£617.37) | 6 to 12 Sep 2027 | Prices re-checked on the day; money (D-532) |
| **8:** enclosure and coolant (£420.05) | 27 Sep to 3 Oct 2027 | Who cuts the white sheets (`N02`); money (D-532) |

**So only orders 1 and 2 need settling before mid-January;** the rest have weeks to months.

## Order of work
1. **Decide (owner, one sitting).** Part done 14 Dec (D-453 to D-456: steel Z plate, no taller roller). Left: plate thickness, then A1 to A14 in `docs/v6-improvements.md`. Biggest for the order: rail seats (A1), Z screw mount and coupling (A2), safety relay (A3), class C or H rails. Send the LiMo and VFD seller messages now: their answers take days.
2. **Finish the CAD.** Put the decisions into `Type_0_v6`: X roller, Z plate, motor and mount on Z, rail seats and risers.
3. **Dress rehearsal, mechanical parts** (plan Task 6, without cables). Log each failure, fix it, repeat that step. It must also give the fastener counts.
4. **BOM complete for order 1.** Every line: exact part, live price, link, date.
5. **Cost pass,** after the CAD is fixed. The parts list stands at £6,829.16 against the £5,500 target (D-468).
6. **Baskets (28 Dec to 17 Jan; re-check 11 to 17 Jan).** Fill each seller's basket, then check line by line against the BOM: part number, quantity, shipping, VAT. The owner logs in and pays.
7. **18 to 24 Jan: the owner places order 1 during the week** (D-506).
8. **After that:** cable runs, casting changes (part B of `docs/v6-improvements.md`), mould drawing, then orders 2 to 4.

**If time runs short:** hold back `S04` and `E14` (cable and chain lengths depend on the cable runs). They are small and can follow later.

## Cheaper water tube (owner, 14 Dec)
**Closed 25 Dec (D-495, D-501):** braided PVC 8 x 12 by the metre, treated as a part to inspect and replace. The polyurethane requirement below is dropped.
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
| 4. BOM | **Live price, stock, delivery and link for every line of order 1,** one seller per question; a read of `bom.csv` for lines that contradict each other | Checking the answers, editing `bom.csv` |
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
Owner's choices: D-466 to D-470, then one order per stage (D-533). The list, the sums and the money are in `phase1-schedule.md`.

**Not to be ordered as they stand, and what each needs:**
| Line | Order | Needs |
|---|---|---|
| `E32` trunking | 2 | Priced at TLA (D-510): £22.68 if per metre, £11.34 if per 2 m piece. Read it in the basket, with the delivery, from 4 Jan |
| `E10` M8 sensors | 1 | Priced and chosen (D-463). The cable that lengthens its leads is in `E43`, order 5; the joints are not chosen |
| `S04` spindle cable | 6 | Buy only with the cable chain (D-462); the chain (25 × 77) waits for the owner's choice and the hose |
| `E14` chain | 5 | The 25 × 38 chain priced is too small; replace with the 25 × 77 once chosen, with its length |
| `M09`, `M14` | 2 | The £38.22 shipping is the old figure (£28.22 + £10.00), not read for the kit (D-541): check in the basket |
| `M13` motor mounts, `M08` couplings | 4 | How the NEMA 24 bolts to the 49.5 holes (LiMo at 50, M4 with nuts, or open the motor holes to 6: `v6-part-a-checks.md`); then the HM10-60 for Z |
| `M01` to `M03` rails | 4 | Class H price from LiMo (D-459; priced as class C) |
| `M05` screws | 4 | LiMo's DDP sea shipping for the four V6 screws (the $129 is an old figure) |
| `F37` base plate studs: 12 M8 countersunk screws from below, with a nut each | 3 | the mould drawing |
| `F10` mould board | 3 | the mould drawing: 3.35 m² bought for an assumed 2.98 (D-545); boards 600 wide, so a wider floor needs a sealed joint; who cuts them |
| `P07` compressor | 6 | Scheppach's answer: at what pressure does the HC51Si start again (must stay above 6 bar), D-544 |
| `F39` rail seats: levelling epoxy, or grinding | 5 | the measured tubes (mid-February) |
| `X29` screws not counted yet: 2 Y BF12 supports, Z motor mount, X BF12 riser, 4 M8 x 8 grub screws | 5 | a count from the model |
