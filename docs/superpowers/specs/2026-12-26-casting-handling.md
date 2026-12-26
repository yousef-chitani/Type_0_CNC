# Casting: air under the plate, lifting, coolant to the drain (must-verify 3.5, 3.8, 3.9), 26 Dec 2026
Sums: `python -X utf8 tools/twin/casting_handling.py`. Calculated, nothing measured.

| Line | Result |
|---|---|
| 3.5 | **Fails as drawn; 20 vent holes fix it on paper** |
| 3.8 | **Fails for two people** (72.6 kg against 42.5). Four men, or tilting it with levers, pass. With the Y tubes on: hoist |
| 3.9 | **Part fails.** The side troughs fall 1.82 %, but the floor is level behind the rack plinths, so 8 to 12 mm of water stands in the back corners. The seam passes only as a 6 mm joint |

**3.5 Air.** The base is cast upside down (D-383) and the plate goes on last, on top of the mix, so air is shut in under it. Only the eight 5.5 mm cylinder mount holes (Y 335 and 655) open over the mix; the drain is filled by its former and the other 24 plate holes lie outside the casting. The front 47 % has none, and the farthest point is 383 mm from a hole.
- **Drill 20 holes of 8 mm:** X ±81 and ±244; Y 71, 213, 355, 497, 639. Farthest point 107 mm. They clear the studs (1 and 4 moved to Y 120) and mount holes by 20 or more, centre to centre. Size as D-118 and `knowledge/07` §4.
- Lay one edge down first and lower slowly, over a resin-rich layer. Resin showing in every hole is the check; then tape the hole, as resin can overflow.
- A bubble 100 across costs 1.7 % of the bond area, an empty vent cell 5 %, the holes 0.2 %.
- Cast the other way up (mix onto the plate), no vents are needed, but the plinth tops and the slope would be trowelled, not moulded.

**3.8 Weight**

| Stage | kg | Centre of gravity Y / Z |
|---|---|---|
| Casting alone (never handled so: the plate is bonded on) | 45.6 | 325 / 104 |
| **Out of the mould, with plate** | **72.6** | 336 / 94 |
| In the mould | 86 to 98 | - |
| With both Y tubes | 98.5 | 341 / 106 |

HSE filter, load close to the body: men 25 kg at knuckle height, 20 below it, 10 near the floor; women 16, 13, 7 ([INDG143](https://www.hse.gov.uk/pubns/indg143.pdf), fig. 1). A team: 85 % of the sum ([L23](https://www.hse.gov.uk/pubns/priced/l23.pdf), para 148). So two men 42.5, four men 85, four women 54. HSE asks for a fuller assessment of any team lift.
- **Way 1, two people, tilt (tubes off).** Two 38 x 63 battens across the plate, screwed through its 6.6 holes at (±365, 60) and (±365, 650), 400 past the edge. Tip it over the other long edge: 24.3 kg between two at the start (36.3 without levers). Start it on trestles or blocks: from the floor two men may lift only 17. Screw 187 N: steel factor 62, wood under a 25 mm washer 5.4.
- **Way 2, four men, carry.** Battens front to back under the plate's 80 mm overhang, same holes, 18.1 kg each. Upside down the plate rests on them; once turned over, the screws carry. If only two do: 356 N, steel 33, wood 2.8. Batten 4.9.
- **A 12 mm washer crushes the wood in both ways (0.5 to 0.9): use 25 mm.** Neither that washer nor an M6 x 60 screw is in the BOM.
- **With the tubes on: hoist and straps, as D-159 decided;** none is in the BOM. The plate hangs on the 20 M6 x 12 (`X25`): 36 N each, factor 39 if only four carry.

**3.9 Coolant,** at 4 L/min (calculated in D-509, not measured)
- Side trough floor Z 122 to 110 over 660, then level: the rim of the drain recess is a full circle at Z 110, Y 624 to 696. So the middle bay is level too, at least round the drain. Side troughs 2.3 to 3.5 mm deep; back corners 8.1 (flow split) to 12.0 (all down one side). Over the drain 3.2 mm; the strainer needs 2.9 of head, 12 with half its holes blocked.
- The level runs are behind the rack plinths (189 each side) and across the front of the fixture plinth (225). **Give both about 2 mm of fall in the mould.**
- Slope cancels when the back is 12.9 mm higher than the front (18 mm/m). The worst bow takes 0.29 %.
- **No rear splash wall was found in the 26 Dec Fusion export;** it is in BOM `N02`.
- Seam: over 10 K the PVC slides 0.11 to 0.68 mm; the bow opens it 0.04. A 25 % silicone needs 2.7 mm of width; the shields are drawn touching the casting (0). **Leave a joint or fillet of 6 mm,** the least [Sika](https://gbr.sika.com/dms/getdocument.get/18344390-caee-4a19-9b73-2b92fc04b898/sikaseal-constructionsiliconeultra.pdf) (25 %, ISO 11600 25 LM) and [Dow 791](https://specialisttradesupply.co.uk/wp-content/uploads/2025/03/DOWSIL-791-Technical-Data-Sheet.pdf) allow. **Seal after the 50 °C cure:** the worst lean (17 mrad) moves the shield foot 0.85 mm, and 6 mm is then just short.

**Hand check.** Trough 91.8 wide, 4 L/min: q = 6.67e-5 / 0.0918 = 7.26e-4 m²/s. Film (3 x 1e-6 x 7.26e-4 / (9.81 x 0.0182))^(1/3) = 2.3 mm; Manning (7.26e-4 x 0.015 / 0.135)^0.6 = 3.5 mm. The script takes the larger.

**Sources.** Volumes, holes, studs, floor heights (from the cut edges of the rack holes): `cad/v6/v61_round_faces_2026-12-26.json.gz`. Plinths: `tools/v6_sump_sketch.py:94-100`, an older sketch; my blocks come out 3.2 % larger than Fusion's casting, so **check where the rack plinths really end** before fixing the 3.9 depths. Mix 2,320 kg/m³: `eg-mix-test-plan.md:35`. Resin 0.25 Pa s, liquid 4 h 20: `epoxy-options.md:13-14`. Bow: `2026-12-26-plate-bow.md`. PVC 54 to 110e-6: [Engineering ToolBox](https://www.engineeringtoolbox.com/linear-expansion-coefficients-d_95.html), solid PVC, not foam.

**Assumed, no source.** Filled resin 100 times thicker than neat, in a 0.5 mm layer: this sets the 200 min against 260 and so the spacing. Manning 0.015; weir 1.7, orifice 0.6; rear wall 5 mm inside Y 710. M6 at 580 MPa, C16 wood at 2.2 and 16 MPa: usual standard values, pages not opened. Shed swing 10 K.

**Not verified.** The movement class of the silicone in the BOM (No Nonsense 291: shop page blocked). Whether silicone sticks to a wax-cast face. Whether chips wash down 1.8 %. **Tests:** lay the plate offcut with one hole on a brick and break it off to see the voids; seal a PVC strip to a cleaned brick and stand 12 mm of water on it for a week.
