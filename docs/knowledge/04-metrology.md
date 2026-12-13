# 04 Metrology: rails, levelling, squaring, UK parts list

Read-only pass. V6 facts come from docs/bom.csv, decisions.md, v5-rail-seats.md, epoxy-options.md, assembly-steps.md, printnc-community-review.md. The Fusion model was NOT read, so V6 rail spacings are inferred (see F2).

## Part 1. What really works for two 625 mm rails (measured numbers)

Ranked by evidence quality. "Thread" = the 17-page MyCNCUK laser/webcam thread (thread/pN.txt). Every figure is the poster's own claim; none is independently verified.

| Method | Measured result | Failure or limit | Where |
|---|---|---|---|
| Epoxy-levelled seat, then shim or wire | Bert: both long axes "within 10 um over 1800 mm of travel" after epoxy ("Thank you epoxy"). Joe poured epoxy after giving up on milling, called it "worked well", gave no number | Same build: gantry axis (shorter) read about 50 um high in the middle, cause unknown. Wiki gives no flatness number at all. Wiki: 3-5 mm thick, 5 days cure, PVC form tore off, acid-cure silicone rusts steel, meniscus climbs the form | thread p12, p13; wiki/txt/mods__epoxy-leveling.txt |
| Taut wire + USB microscope on a HIWIN carriage (1D straightness) | Master rail straight to +/-5 um over 1300 mm on 80x80x3 box (Joe, after the epoxy). Another user: 0.26 mm black line, straight to about 5 % of line thickness (about 13 um), manual adjustment only | Twisting the carriage hard: a few um. Pressing the frame: a few um. Finger pressure deflects a bolted rail +/-3 um between bolts. Joe: +/-5 um is the practical limit on that frame. Line must stop creeping first (about 30 s under load) | thread p13, p14, p15 |
| Laser line + webcam, straightness along the beam | Repeatability 0.5 to 2 um (wiki/Results.md); 8 um between passes on granite | Laser LINE is not straight: parabolic error larger than the table's own straightness; island looked 100 um parabolic with the plane laser, true shape only with the beam along the line. Gantry+laser +/-40 um. Walking in the room: 10 to 20 um at 3 m. Joe's own conclusion: "no laser line generator paints a straight line"; plane work needs a pentaprism or a scanning laser (Hamar L-741 quoted 0.5 arcsec = 2.5 um/m, price unknown) | thread p8, p9, p10, p15, p16 |
| Milling the frame flat with a trim router jig (John, Joe) | Joe cut steel cleanly at 0.5 to 1 mm depth | "Highly error prone"; jig wears; abandoned for epoxy and then for a plate-on-gasket idea. John's pecking machine is a CAD design only on p16 | thread p10, p12, p16 |
| Metal filler | none | Joe: polyester metal filler too brittle and too soft | thread p10 |
| Level (0.05 mm/m, 315 mm, about 75 euro) | Wiki: without a precision level "you really can't judge whether or not your epoxy pouring helped or hindered" | The check: flip it 180 degrees on the same spot; it must still read the same | wiki epoxy page |
| Scraping | No source in my area measured scraping a steel tube. Joe mentions having scraped before, no figures | n/a | thread p4 |
| Sacrificial rail | Not in any source I read. Treat as untested | Do not rely on it | n/a |
| Straightedge reversal; support points | Wiki (ll/wiki/Methods.md): support a straightedge at Bessel or Airy points; one person found a long level less straight than a steel tube. Arithmetic (my inference, standard constants): 0.2203 x 500 = 110 mm from each end of X05 | | ll/wiki/Methods.md |

Other facts worth keeping:
- HIWIN rails are not straight out of the box; they follow the seat when bolted (thread p13 reply, Slocum book quoted). So seat shape goes straight into the rail.
- Gantry squaring by laser was never done in the thread; Joe says squaring is "usually easy": drill 4 corners and check diagonals.
- Joe on the V6-relevant 2D problem (p13, p15, p16): epoxy gives the plane, the wire gives the straight line. Epoxy first, then wire.
- A pendulum self-levelling laser drifts slowly; a drift of about 0.3 mm/m to earth, and the wiki says lock the pendulum.

## Part 2. Best rail-and-squaring procedure for V6 with the BOM tools

### F1. V6 has no seats and the BOM screws assume none  [finding, first]
- **What:** X20 (M5 x 20, 44 pcs) is sized so the screw passes the whole 6 mm (Y RHS) and 8 mm (X SHS) wall with the rail directly on the tube top (bom.csv X20 note). With no seat, the rail copies the tube top.
- **Evidence:** bom.csv:102 (X20); printnc-community-review.md:9 (EN 10219 bow up to 0.15 % of length: 0.15 % x 625 = 0.94 mm per rail; hollow or crowned face 0.8 %). HIWIN gives no mounting-surface straightness figure (v5-rail-seats.md:23-26).
- **V6 today:** no seat decision, part or script (already reported as a gap; I confirm it and add numbers below). NEXT_PROMPT.md:10 item 0a0 asks the owner.
- **Do:** make it a measure-first decision, not a blanket pour (see F3). If seats are chosen, a 3 mm seat plus the 6 mm wall is 9 mm, and X20 says the screw reaches 10.5 mm below the rail base, so only 1.5 mm of screw is left inside the tube. Still passes, but riser height changes by 3 mm in M12 (JLCCNC pack): decide before ordering M12.
- **Cost:** £0 to measure; Ampreg already in F01.
- **Before 4 Jan:** yes (M12 risers).
- **Confidence:** arithmetic verified; margin figure is my inference from the X20 note.

### F2. HIWIN arithmetic for V6 spacings (spacings are inferred)  [finding]
- Formula (v5-rail-seats.md:14-16, HIWIN table 3.17, ZA): S1 = a x K, K = 1.7e-4. Parallelism P = 20 um (table 3.16, ZA). Running parallelism class C for rails 500-700 mm: 20 um (table 3.14).
- **Y rails:** D-393 says EG base 650 wide between the Y tubes; YFrame is 120 wide (D-388). If each rail is centred on its tube, a = 650 + 120 = 770 mm (my inference, not found in text). S1 = 770 x 1.7e-4 = 0.131 mm. V5 value was 0.128 at a = 755.
- D-371's across-Y pass mark is 0.05 mm: 0.05 / 0.131 = 38 % of the HIWIN allowance. It is a conservative choice, not a HIWIN limit. A mark of 0.08 mm (61 %) would still be inside the table. This is an opinion; the owner chose 0.05.
- **X rails:** spacing not found in text docs. XGantry is 120 x 120 x 8. With D-355's corner radius of 24 for an 8 mm wall: flat = 120 - 48 = 72; rail 20 wide, so centre spacing at most 72 - 20 = 52 mm on a flat. S1 = 52 x 1.7e-4 = 0.009 mm. If rails sit 100 apart on the face (needs the corners): 0.017 mm. Whatever the Fusion value is, redo S1 = a x 1.7e-4.
- **Level sensitivity needed for Y:** 0.05 mm over 770 mm = 0.065 mm/m; 0.131 mm = 0.17 mm/m.
- **X02 (bom.csv:95)** is "0.02 mm", "per-metre not stated", sensitivity unit not confirmed. If 0.02 mm/m: one division over 200 mm = 4 um, ample. If 0.02 mm per 200 mm (= 0.1 mm/m): one division over 770 mm = 77 um, so it can see the 0.131 allowance but not 0.05. The Mods page used 0.05 mm/m, 315 mm, about 75 euro.
- **Straightedge X05:** 0.033 mm/m x 0.5 m = 0.017 mm if linear (my arithmetic; DIN 874 deviations are not strictly linear). That is nearly the D-371 along-seat mark (0.02), so end-for-end reversal (v5-rail-seats.md:93-94) is mandatory, not optional.
- **DTI X01** reads 0.01 mm. Rail parallelism P = 20 um: the instrument resolution is half the tolerance, and the thread's +/-5 um work used a microscope reading about 3 um per pixel.
- **Do:** (a) confirm X02's unit (flip test, then a 0.02 mm shim under one end of a 200 mm bar; if the bubble does not move a full division per 0.02 mm/m x 200 mm = 4 um, it is the coarse kind); (b) decide whether to keep 0.05 across.
- **Cost:** £0.  **Before 4 Jan:** only if X02 gets replaced.  **Confidence:** formulas verified from repo; spacing inferred.

### F3. Recommended V6 procedure, in order
1. **Measure the bare tube tops first** (zero buy). X05 on two equal spacers 105-110 mm from its ends, feelers X06 (starts at 0.04) or DTI X01 sled; two overlapping spans (0-500, 125-625); then X05 reversed end for end. Result tells if the tube is within about 0.1 mm per 625.
2. **If the tube top is within about 0.1 mm and has no twist** (my threshold, not a source's): fit rails directly. Thread evidence says the rail will follow the face and finger-pressure deflection is only +/-3 um once bolted.
3. **If worse: V5 epoxy seat plan stays valid** (D-371 to D-377, v5-rail-seats.md), with these V6 edits: measure Y-to-Y with a rigid bar (see F5); Y span 770 not 755; confirm 5 day cure (wiki) vs 48 h + post-cure (curing-heat.md); the thread's failures (form tearing, acid silicone, meniscus) are already covered by D-376 and wax.
4. **Straighten each rail to a side datum.** Clamp X05 beside the reference rail, push the rail onto it, tighten from the middle out (assembly-steps.md step 2). X05 is shorter than 625: work in two overlapping spans and reverse it.
5. **Second rail parallel:** DTI on a block of rail 1 reading the second rail's side (assembly-steps.md step 2). Target P <= 0.02.
6. **Check by feel:** push the carriage; light and even everywhere (assembly-steps.md step 3).
7. **Square X to Y:** see F4.

### F4. Squaring: the BOM has no probe, and linuxcnc.md is still 3-joint  [finding]
- **What:** four-point squaring needs a probe that centre-finds a dowel; D-133's square (X10) and DTI need none. bom.csv has no XY probe (A05 is a tool length switch). The old config is a 3-joint machine (linuxcnc.md:6), so the offset has no home yet.
- **Evidence:** four-point-method-for-gantry-squaring.pdf formula Y offset = 0.5 x (screw distance) x (a^2 + b^2 - c^2 - d^2) / (ab + cd); tan(error) = probe accuracy x (1/wx + 1/wy) / sqrt 2.
- **Arithmetic for V6:** 450 x 450 work area, probe 0.01: tan = 0.01 x (2/450) / 1.414 = 3.1e-5, so 0.014 mm over 450 and 0.024 mm over a 770 mm screw spacing (assumes Y screw spacing about the rail spacing, inferred). Worst-case error x sqrt 8 (PDF footnote): 0.07 mm over 770.
- **Do:** pick the instrument before the order: either add an XY edge-finder probe (price not checked) or keep D-133 and note the square X10 reads roughly 0.01 mm over 300 mm (DTI resolution) = 3.3e-5, the same order as the four-point result with a probe. Neither is clearly better at this size; the four-point gain is mostly speed after each move. Keep D-133 unless a probe is bought for other reasons (my opinion).
- **Cost:** £0 to keep D-133. **Before 4 Jan:** no. **Confidence:** arithmetic verified; instrument claim my inference.

### F5. Smallest extra buys (candidates, no prices checked)
- **Shim stock** is "new line X11" in D-133, but bom.csv has no X11 row. Put it on the list (cost not checked). Needed for any shimming, and for the feeler X06's 0.04 floor.
- **A rigid bar longer than 800 mm** for the across-Y check (v5-rail-seats.md:123-125 open item). Reversal cancels the bar's own error, so it needs to be stiff, not straight (my reading of the end-for-end method). G16 already buys 20 x 6 flat bar from K I Metals: an offcut on edge may do; ask the owner, unproven.
- **Taut wire kit** if a straightness better than the straightedge is wanted: fishing line or steel leader, a USB microscope or bare webcam, the free Java wire app (thread p13: github betzuka/laserlevel builds/wire.zip). Demonstrated +/-5 um over 1300 mm. NOT needed to reach 0.02 on 625 mm unless X05+DTI fails. Price not checked; the wiki's own newer tool (ll/c/README.md, v2) says it cannot read a wire yet, so use the old Java app.
- **Do not buy:** a laser level or a 2D plane laser (see Part 1).

## Part 3. The UK parts list (March 2025) against docs/bom.csv: candidates only

No price here is valid without a new check. The list has "£0.00" on all HLTNC items; its real cost is a single custom quote.

| UK list line | V6 line (bom.csv) | Candidate | Risk or conflict |
|---|---|---|---|
| HLTNC custom quote £285.39 + HMRC charges £73.48 (25.7 % of the quote) for 4 screws, 8 rails, 8 carriages, bearings, couplings, chain | M01-M08 (rails £30.53 + £30.53 + £22.08; screws £468.65 incl. $129 DDP sea) | Check whether LiMo rail prices M01-M03 include shipping, UK VAT and duty. M05 has a DDP line; M01-M03 show only $ x rate. If they ship in one parcel, fine | Possible under-count of up to about 25 % of £83 = about £21 (73.48 / 285.39 = 25.7 %; my ratio, a different supplier) |
| SFU1610 rolled screws | M05 DFU1605 C5 ground | None to take: rolled screw is cheaper but D-343 chose ground for the +/-0.02 target | Contradicts D-343 |
| 2.2 kW water-cooled spindle £190.18 + £81.24 shipping = £271.42 | S01 Jianken ATC £1,154.36 | Largest candidate (about £880): a non-ATC 2.2 kW spindle and ATC in Phase 2 | Contradicts D-414 (ATC from start); owner decision |
| NEMA23 2.4 Nm £21.12 + DM542T £20.71 = £41.83 per axis, open loop | M09 24HS40 + CL57T £61.49 per set (+ £28.22 shared shipping) | None: V6 is closed loop and stronger | Lower torque, no feedback |
| Mean Well LRS-350-48 £20.87; LRS-200-24 £16.03 | E04 S-500-48 £54.04; E05 HDR-150-24 £27.62 | LRS-350-48 as the 48 V supply (about £33 less on the list's price); LRS-200-24 as the 24 V supply | 350 W vs 3 closed-loop NEMA24 + brake; V6 already flags HDR-150 inrush on C6. Check load first |
| FlexiHAL £100 + Jog2K £39 + two breakouts £12 = £151 | E01 Mesa 7I76EU £257.74 | About £107 less | Contradicts LinuxCNC; ATC and RS-485 logic live in LinuxCNC. Unlikely to be accepted |
| 24 V 120 mm fans £3.54 x 2 + filters £1.00 x 2 | E18 9803-230 fan £7.69 + £10.28 shipping = £17.97 | Cheap fan (about £7.08 for two) | Needs a 24 V supply to the fan; V6 chose 230 V |
| ABB contactor, used, £18.50 | E07 LC1D09BDC £27.19 | About £8.69 | Coil voltage not stated; used part |
| Ferrules + crimper £15.48 | E13 crimper £7.83 | None: V6 already cheaper | |
| DIN rail 250 mm x2 £17.50 | E13 2 x £5.55 | None | |
| Wago 221-415 pack of 25 £13.45 | E31: 12 Wago + holders (TLC-Direct) | Compare the pack price per connector | Unchecked |
| Orbital Fasteners M4 x 12 x 33 £1.11 (March 2025) | X18 Westfield M4 x 12 x 16 £3.01 (A2); X21 12.9 set £50.32 | Re-price X21 (12.9/10.9 non-stainless sizes) at orbitalfasteners.co.uk | A2 vs high-tensile; X18 is wet-zone, so A2 stays |
| Steel 75 x 50 and 100 x 50 mild, whole frame £153.06 (Metals4U) | G16 £263.13 incl. 6 mm base plate and flat bar | Lighter sections: V6 is 120 x 80 x 6.3 and 120 x 120 x 8 | Contradicts D-388 (matched to stock) and the +/-0.02 stiffness; unknown saving, needs a quote |
| Cabinet £88.68 | D-403/D-412 reuse owner's stack + E12 backplate £83.20 | None | |
| Cable chain 20 x 57 R55 x 4 | E14 25 x 38 R55 1 m £16.09 | None (the 25 x 38 problem is already found) | |

Items with no V6 counterpart: IDC cable, 2P toggle switch, M20 glands (E28 covers glands).

## Wrong or risky claims in the sources
- grblHAL probe PDF: Step 4 gives the ball-screw distance as 1248 mm and Step 5 uses 1428 mm. 1428 x tan(0.115 degrees) = 1428 x 0.0020071 = 2.866 mm matches the PDF's answer; 1248 would give 2.505 mm. A copy error; use 1428.
- Four-point PDF: expected accuracy of 0.02 mm "over 900 mm" assumes uncorrelated probe errors; worst-case is sqrt 8 times larger (its own footnote).
- Thread p1-p2: the "0.01 mm resolution" claims are from a webcam vs a 0.01 mm dial indicator; the indicator is the limit (John's own caveat p5). Bert's "10 um over 1800 mm" had no stated instrument calibration (he says his units were still the defaults, p13), and he used a Bosch cross-line laser which he admits was not up to the task (p13). Treat the 10 um figure as indicative.
- Thread p10 Dean: "you don't need better than 0.06 for a router" and Belzona 1111 as better than epoxy: an opinion; V6's target is +/-0.02.
- Wiki epoxy page: cure "5 days"; Ampreg datasheet in epoxy-options.md says demould 16 h at 25 C, 48 h at 18 C. Different resin; do not mix them.
- Two sources disagree on whether epoxy seat thickness 3-5 mm (wiki) or 3 mm (D-363): fine, but the neat-resin shrinkage 1.64 % x 3 mm = 0.049 mm is larger than the 0.02 mm pass mark unless even.

## What I read / did not read
- Read: thread p1-p17 (p1-p9 in full or near full, p10-p17 as 400-900 character excerpts per post plus targeted full posts on p8, p9, p13), ll/wiki Results, Methods, FAQ, Lasers (first part); wiki epoxy page in full; both PDFs; uk-parts.csv in full; docs v5-rail-seats, epoxy-options, assembly-steps in full; decisions D-133, D-363, D-371 to D-379 and D-388, D-393; bom.csv key rows.
- Did NOT read: the full Cameras, Sensors, Mounts and other wiki pages, ll/c/README.md beyond headings; thread p10-p16 long posts mostly truncated; the Fusion model (rail spacings inferred); docs/tasks/18; D-137 and the V6 Y1/Y2 squaring design; LiMo's actual quote terms; HIWIN tables (taken from the repo's copy).
