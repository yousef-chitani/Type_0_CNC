# Income plan: £1,000 in six months from Type 0 (written 9 Dec 2026)

Goal from the owner: **£1,000 of income over six months.** This plan reads it as **£1,000 of sales (gross)**, with
material costs paid from that. Profit is shown separately.

Each piece of evidence is marked: **[checked]** = page fetched and read this session; **[search]** = from a web-search
summary, page not opened; **[assumption]** = my judgement, not yet tested. No prices are estimated: anything not yet
priced says "to price".

## 1. When the six months can start

- The schedule ends on **22 July 2027** with "the machine moves under LinuxCNC" (`docs/phase1-schedule.md`). That
  is not the same as cutting parts to sell. Phase 1 has no enclosure and no flood coolant (both Phase 2), accuracy
  is not proven yet, and the mill's first job is its own aluminium parts (D-272).
- So the **six earning months are Sept 2027 to Feb 2028**, after one month (Aug 2027) of commissioning and test cuts.
- **Jan to Jul 2027 costs nothing and is not wasted:** it is for finding customers and proving demand before the
  machine runs (section 5, Phase 0).
- If you meant the six months starting now: the mill cannot earn before late July 2027. The only route would be
  P1S prints or outsourced parts, which is a different plan.

## 2. What the machine is good for (from `docs/requirements.md`)

Work area 400 × 250, Z travel 220, 2.2 kW 24,000 rpm ISO20 spindle, ±0.02 target, fixture plate with a dowel grid.
That makes it a **small, accurate, fast aluminium mill.** It suits parts that fit in a shoebox, one-offs and small
batches.

| Material | Verdict | Why |
|---|---|---|
| **Aluminium 6082 / 6061** | **Lead material** | Cuts fast at 24k rpm. The UK's common grade (6082) is easy to buy. Most one-off requests found are aluminium [checked: MyCNCUK list below; search: Parallel Precision, Denton] |
| **Brass (CZ121)** | **Second** | Machines very easily and looks premium. Suits weights, plaques, model-engineering fittings [assumption] |
| **Acetal / nylon / HDPE** | **Good filler** | Easy to cut; bushes, spacers, jigs, repro plastic parts [assumption] |
| Mild / alloy steel | Later only | Possible, but slow on a small high-rpm spindle, hard on cutters, and fab shops are cheaper for simple steel [assumption] |
| Wood / sheet goods | No | The real requests are for 8 × 4 routers (2 of the 20 MyCNCUK posts); the bed is far too small [checked] |

**Never take:** brake, steering, suspension, lifting or pressure parts. One failure is a liability claim that wipes
out the year.

## 3. The evidence

### Demand
1. **Machinist job boards are nearly empty.** [checked] The MyCNCUK "Projects, Jobs & Requests" board, fetched
   9 Dec 2026: the newest 20 threads run from **June 2020 to August 2025**, about one post a year since 2021, and
   almost none has a reply. The ones in our size range: a 49 × 49 × 11 brass or aluminium part, two 70 × 260 × 4
   6082 plates, an aluminium plate set, flanged aluminium spacers, a billet motorcycle headlamp, surface-planing
   cast tooling plate. **Lesson: the work exists, but buyers do not go to machinist forums. Go where the buyers are.**
2. **Buyers ask in their hobby's own forums.** [search] Singletrack (mountain bikes) has several "rough cost of a
   CNC machined part?" and "anyone got parts CNC'd?" threads. Retrobike has a thread asking who can copy 1990s CNC
   parts that are "virtually impossible to get hold of today". UKHillwalking and AVForums have one-off CNC requests.
3. **Obsolete classic parts are an established trade.** [search] Rimmer Bros remanufactures obsolete parts. Kingpin
   Components began making small batches of hard-to-find motorcycle parts. Other firms advertise one-offs for
   classic cars and bikes. People pay for parts they cannot buy.
4. **Keyboard cases, your own field.** [search] UK group-buy kits cost £175 to £360 (Prototypist, Thocc Exchange).
   A 60 % CNC aluminium case lists at £155 (£124 on sale; Mork Blade, an Australian shop). A UK hobbyist could not
   find UK anodising or laser cutting, which suggests few UK makers. **But** these are anodised products from known
   brands. Nothing yet shows that a bare case from a new maker sells. **Unproven: test before cutting metal.**

### Price
5. **One-off price, old data.** [search] A UK machinist on Singletrack (2014 thread, so old) priced a one-off at
   about £75 to £100 by hand or £140 by CNC: about an hour to program plus an hour to machine, plus material.
   Present-day check needed: see Phase 0, step 3.
6. **Your competition is instant-quote sites.** [search] Xometry, Protolabs, Hubs and JLCCNC quote online from a
   CAD file. JLCCNC is cheap but quotes are reviewed by hand, and parts ship from China.
   **Where you win:** customers with **no CAD file** (a broken part or a sketch), parts needed **this week**,
   **one-offs too small** for anyone to care about, and talking to a person nearby (Swansea area).

### Channels you could add later
7. **Xometry Partner Network** [search]: free to join, but you need a test part checked for machining and
   inspection, and job visibility depends on certification. Not for the first six months; maybe in year 2.
8. **Machining-4U** [search, site not readable by curl]: customers post jobs and machinists quote. Worth an account
   once the machine runs; demand on it is unchecked.
9. **eBay and Etsy sold data:** eBay blocked the fetch (a 1.7 KB challenge page) and the project rule bars eBay
   anyway; Etsy was not tried. **Gap:** no sold-volume data for products.

### Tax
10. **Trading allowance.** [search: GOV.UK policy paper] £1,000 of gross trading income a year needs no tax or
   Self Assessment. The government plans **£3,000 from 6 April 2027**, but that is announced, not yet law. Either
   way, **£1,000 gross over six months is covered.** It is one allowance shared across all your side income. Check
   GOV.UK before you file.

## 4. The money target, worked through

About **5 h a week**, the same budget the build uses: about 130 h over Sept 2027 to Feb 2028.

| Stream | Jobs | Price each | Sales | Hours (all in: CAD, CAM, set-up, cut, deburr, post) |
|---|---|---|---|---|
| A. One-off repairs and repro parts, aluminium, brass, plastic | 8 | about £75 (floor £50) | **£600** | 8 × 3 h = 24 h |
| B. One small product, sold again and again (section 6) | 10 | about £40 | **£400** | 15 h design + 10 × 1.5 h = 30 h |
| Marketing: forum posts, photos, replies | | | | 25 h |
| **Total** | 18 | | **£1,000** | **79 h of 130 h** |

- The plan has about 50 h spare: first jobs always take longer than planned.
- **Profit** = £1,000 minus stock, cutters, insurance and postage. Those costs are **to price** (project rule: no
  estimates). Material for small parts is usually a small share of a £75 job; check it per quote.
- **Spend before the first sale (to price):** a basic set of aluminium end mills and an engraving cutter, a
  6082 / CZ121 / acetal offcut stock, public and product liability insurance. The ISO20 holders, collets
  (S06, S07) and fixture plate (M11) are already in Wave 4.
- **Charge for your time, not only the cutting.** Floor £50 a job. Ask for payment in advance from strangers.

## 5. Plan by month

### Phase 0: Jan to Jul 2027, machine not running (no spend)
1. **Join 3 buyer communities** and read their "anyone CNC?" threads: Retrobike, Singletrack, and one classic-bike
   or car club or forum, plus local Swansea / South Wales Facebook groups for makers and motorists. Keep a list of
   every request you see: part, material, size, what they offered to pay. **Target: 20 requests logged by July.**
   This list is your real demand evidence.
2. **Product interest check.** Print the product idea (section 6) on the P1S, post photos with "would you buy this
   in aluminium or brass at £X?" Count yes replies. **Go only if 10 or more people say yes.**
3. **Live price benchmark.** Draw 2 typical parts from your list. Get instant quotes from Xometry UK, Protolabs and
   JLCCNC (with delivery). Set your price a bit under the UK quotes. Save them with the date.
4. Get a liability-insurance quote. Set up a simple sales record (a spreadsheet is enough).

### Aug 2027: commissioning (no sales)
5. Cut the mill's own aluminium parts first (D-272). Measure them: this proves the accuracy you will sell.
6. Make 3 **showcase pieces**: a repro part from the list, a brass piece, the product prototype. Good photos are
   your shop window.

### Sept 2027 to Feb 2028: the six earning months

| Month | Do | Running sales target |
|---|---|---|
| Sept | Contact the people on your July list: "I can make this now." First 2 one-offs | £100 |
| Oct | 2 more one-offs. Launch the product to the people who said yes | £300 |
| Nov | Christmas push for the product (gifts). 2 one-offs | £550 |
| Dec | Product orders, 1 one-off | £700 |
| Jan | 1 to 2 one-offs from referrals. Sign up to Machining-4U | £850 |
| Feb | Finish the last jobs. Review: what paid best per hour? | **£1,000** |

**Check every month:** if sales are more than £100 behind target, drop the weaker stream and put its hours into the
better one.

## 6. Product ideas: pick one, after the interest check

Ranked by evidence and fit; **none is proven.**
0. **Personalised headset top caps, aluminium then titanium (section 6a).** Now first: live UK prices, a simple
   part, and room to beat big brands on personalisation.
1. **A repro part a community keeps asking for**, such as an obsolete retro-bike or classic-bike part. Demand is
   shown in their forums (evidence 2 and 3). Best fit if the July list shows one part asked for several times.
2. **Keyboard brass weights or bare aluminium 60 % cases.** You know the field, and the fixture plate is sized for
   cases (D-385). The case price band is £124 to £155 (evidence 4), but buyers expect anodising, so a bare or
   bead-blasted case sells for less. **Do not machine a case until the interest check passes.**
3. **Engraved brass or aluminium nameplates and house numbers.** Simple, a good Christmas product, one request on
   MyCNCUK (copper house number). Weak evidence, low skill bar.

## 6a. Cycling accessories and titanium (owner's idea, checked 9 Dec 2026)

### Live prices [checked: Shopify `/products.json`, 9 Dec 2026]
| Part | Superstar Components (UK, GBP) | Others |
|---|---|---|
| Jockey wheels, aluminium + ceramic bearings | **£29.99 to £49.99** | Kogel (USD) from $127.49 |
| Jockey wheels, **grade 5 titanium** + ceramic | **£139.99 to £169.99** | Kogel $191 to $276; CeramicSpeed far higher |
| Headset top cap, titanium | **£16.99 and £24.99** | Wolf Tooth top / stem caps $24.95 |
| Headset spacers | (none) | Wolf Tooth $5.95 to $19.95 |
| Garmin steerer mount, 3D-printed titanium | **£49.99** | Garmin plastic insert sold as a £9.99 spare |
| Titanium stem bolts, 6 pack | £15.99 to £19.99 | |

### Can this machine cut titanium? Yes, but only small parts, slowly
- Spindle S01: **0.87 Nm**, with the VFD floor set at **6,000 rpm** (S02, `docs/bom.csv`). At 6,000 rpm that is
  about **550 W** of cutting power.
- Grade 5 is milled at about **41 to 76 m/min** [search: Kennametal quote and vendor pages]. At 6,000 rpm that means
  **cutters of about 2 to 4 mm only.** Larger cutters would run too fast and burn.
- So titanium works for **small parts with 3 to 4 mm cutters, light adaptive (trochoidal) cuts and long cycle
  times.** Top caps and pulleys fit; bigger pockets do not.
- **Coolant is needed, and flood is Phase 2.** Use a water-based mist or spray, never neat oil: most titanium fires
  start in the oil. Clear the chips after every job, and keep a **Class D extinguisher** or dry sand. Never use
  water on burning titanium [search: MMS Online, MSC].
- "I can machine Ti" stays **[assumption]** until a test top cap is cut and measured in August 2027.

### Verdict by part
| Part | Verdict | Why |
|---|---|---|
| **Headset top caps** (aluminium, then titanium) | **Best first product** | Simple, quick, not safety-critical. Titanium ones sell at £16.99 to £24.99. **Personalised engraving** (name, logo, club crest) is something big brands do not offer. This is stream B in section 4 |
| **Out-front computer mount** (aluminium) | **Good second** | A failure loses a computer, not a rider. Buy the Garmin-type insert in, do not machine it. Market crowded; compete on custom and club versions |
| **Headset spacers** | Add-on only | Low price ($5.95 up); sell them with top caps as a set |
| **Titanium jockey wheels** | **Later, high value** | £140 to £170 retail, but tooth profile, 6 mm width and bearing fit must be exact, or shifting suffers. Bearings to price. Try after the machine proves ±0.02 |
| Aluminium jockey wheels | Skip | £29.99 to £49.99 retail **with ceramic bearings**; no margin for a one-person shop |
| **Titanium bolts** | **No** | Made on lathes with rolled threads, sold at £15.99 for 6, and stem bolts are safety-critical |

**Fit with the £1,000 target:** about **20 personalised top caps at about £20** (the titanium band above) gives
stream B's £400. Titanium stock price is **to price**. The one live UK listing seen (Bottom Line Marine, £24.49, size
not shown) was out of stock. Phase 0 interest check: post P1S-printed top-cap mock-ups in Singletrack and local club
groups.

## 6b. Buy blank top caps, add the value: engraving plus a colour ("enamel") inlay (owner's idea, 9 Dec 2026)

### Blanks are a cheap mass product [checked: AliExpress search, curl, 9 Dec 2026]
- Search "headset top cap blank": about 45 listings. Several aluminium caps show **1K+ to 3K+ sold** (EVOSID,
  KRSEC, Ride or Die), and a MUQZI **titanium** cap shows **585 sold**.
- The prices shown, **£0.30 to £4.30**, are mostly **new-shopper welcome prices** (see the S06 note in
  `docs/bom.csv`). **Real unit and bulk prices are to price**: the owner reads the product pages while logged in.
- **Lesson:** a plain cap is worth pennies. **All the value is the customising**, so buying blanks rather than
  making them is the right call.

### Competition: UK custom caps already sell [search]
- **Kapz (UK):** custom laser-etched, engraved or full-colour caps, **£24.95** (articles are a few years old).
- **Oakdene Designs** (Not On The High Street): personalised aluminium cap, **£12.50**.
- **Slicy:** UV-printed custom caps. A maker on buycycle: engraved 7075 cap, **€15**.
- These are **laser or UV print**. A **CNC-engraved recess with a colour fill** looks deeper and more premium.
  That is your difference.

### What "enamel" can mean here
- **Real (kiln) enamel: no.** Vitreous enamel is fired at about 750 to 850 °C; aluminium melts at 660 °C
  [assumption: standard material data].
- **Soft enamel = coloured two-part epoxy: yes.** Engrave a shallow recess, overfill with tinted epoxy, cure, then
  face flush [search: Inventables, Signs101 and Sawmill Creek forums]. Known troubles: bubbles (use a slow epoxy)
  and sanding back flush. **Facing flush on the mill** (one light pass) beats sanding. Recess depth and UV life
  are not in any source found: **test them.**

### Why this suits Type 0 well
- Engraving uses **tiny cutters at high rpm**, which is what a 24,000 rpm spindle does best.
- **Titanium blanks become easy:** a 0.5 mm cutter at 24,000 rpm cuts at about 38 m/min, inside titanium's range
  (section 6a). No big titanium cuts needed.
- One fixture: an aluminium plate with **8 or more M6 tapped seats**, each cap bolted down by its own centre hole.
  Load 8, engrave 8, fill, cure overnight, face 8.
- Facing an **anodised** blank leaves a bright silver face around the coloured inlay: two-tone for free.

### Steps
1. **Phase 0 (now):** order **10 aluminium and 2 titanium blanks** (flat top, no logo) and a slow tinted epoxy.
   Owner's purchase; prices to record when bought. Post P1S mock-ups or renders for an interest check at about £20.
2. **Aug 2027:** make the fixture, then test recess depths (about 0.2 / 0.3 / 0.5 mm) and two epoxies. Time one
   batch of 8 from start to finish. Leave one cap outside for a month (UV, washing).
3. **Sept 2027 onward:** sell **personalised colour-filled caps at about £15 to £25** (the UK band above), with a
   titanium version higher [assumption: price to test]. **20 caps = stream B's £400.**

**Rules:** no brand logos (trademarks). Club crests only with the club's written OK. Posting costs (Royal Mail
large letter) are to price.

## 6c. Product list across hobbies (9 Dec 2026)

**Screen every item must pass:** fits the 400 × 250 bed; one or two set-ups on the mill (no lathe needed); aluminium,
brass, acetal or small titanium; and **if it fails, nobody gets hurt**: at worst a part or a gadget is lost.

Price key: **live** = read today from the maker's own Shopify feed (`/products.json`, curl, 9 Dec 2026; USD shops
marked $); **to price** = no live price yet.

| Hobby | Item | Material | Work | Price seen (who) | Notes |
|---|---|---|---|---|---|
| Cycling | Headset top cap, personalised, colour inlay | Alu, Ti blanks | Engrave + fill | £16.99–24.99 Ti (Superstar), £12.50–24.95 custom (6b) | **Lead product** (6a, 6b) |
| Cycling | Headset spacers, set with cap | Alu | 2D | $5.95–19.95 (Wolf Tooth) | Add-on |
| Cycling | Out-front computer mount | Alu | 3D, 2 sides | £49.99 Ti printed (Superstar) | Bought-in Garmin-type insert |
| Cycling | Bottle opener | Ti, Alu | 2D + engrave | £29.99–34.99 Ti (Superstar) | Gift item |
| Keyboards | Rotary encoder knob | Alu, brass | 3D small | £37.50 (Prototypist, artisan) | Your field; fits the cap fixture idea |
| Keyboards | Case weight / badge | Brass, steel | 2D + engrave | $18.80 steel weight bar (KBDfans) | Brass looks premium; to fit a known case |
| Coffee | WDT tool / distributor parts | Alu, brass | 2D / 3D | $49.99 WDT tool (Normcore) | Big espresso hobby; food contact = food-safe finish only |
| Coffee | Dosing ring / funnel | Alu | Circle pocket | Normcore parts $12.99–19.99 | Tampers need a lathe: skip those |
| Tabletop games | Metal dice, D20 / D6 | Alu, brass | Engrave each face, 6 set-ups | $17.50 Alu D20 (Norse Foundry, clearance) | Fixture-heavy; label 14+ (small parts) |
| Tabletop games | Game coins / tokens | Brass, Alu | Engrave | $15 for 10 (Norse Foundry) | Easy batch job |
| EDC | Lanyard bead | Ti, brass | Small 3D | $25 Ti (Bigi Design) | Tiny, high value per gram |
| EDC | Mini pry bar | Ti | 2D | $25 mini, $80 full (Bigi Design) | **UK law:** sell as a tool, no blade, no sharp tip |
| Woodworking | Bench dog (brass top) | Brass, Alu | Circle + engrave | $25 (Benchcrafted) | Workshop people like brass |
| Woodworking | Knobs, marking gauge parts | Brass, Alu | 3D small | $16 vise knob (Benchcrafted) | |
| Music | Guitar pedal enclosure drilling + engraving | Bought Alu box | Drill + engrave | to price | Buy-blank-add-value again; pedal builders need it |
| Music | Amp / pedal / guitar knobs, truss-rod cover | Alu, brass | Small 3D, engrave | to price | |
| Photography | Arca-Swiss plate, cold-shoe mount | Alu | 2D + dovetail cutter | to price | A failure drops a camera, not a person; test the clamp fit |
| 3D printing | Printer upgrade parts (brackets, plates) | Alu | 2D / 3D | to price | You know this field (P1S, PETG parts in this repo) |
| Model railway / heritage | Loco nameplates, number plates | Brass | Engrave + fill | to price | Colour-fill method as 6b |
| Golf | Ball markers | Brass, Alu | Engrave | to price | Personalised gift, batch of 20 on one plate |
| Pets | Engraved ID tags | Brass, Alu | Engrave | to price | Dogs in public must wear owner's name and address (Control of Dogs Order 1992) [assumption: check]; laser shops compete |
| Home | House numbers, plaques, coasters | Brass, Alu | Engrave + fill | to price | Christmas gifts |

**Ranking for the first six months** (most evidence, least set-up first): top caps → keyboard knobs → bottle openers
and lanyard beads → game coins and golf markers → pedal enclosures. Dice, mounts and Arca plates need more fixture
work: later.

**Never make (safety-critical or legal risk):** brakes, steering, stems, bars, seat clamps or bolts on bikes;
climbing, lifting, rigging or diving parts; anything holding pressure; vehicle suspension and brakes; firearm or
airgun parts; knife blades; medical items; children's toys under 14.

## 7. Risks

- **The build runs late.** Each month late takes a month from the earning window. Phase 0 still leaves you with a
  customer list.
- **Chips and coolant in the shed** without the Phase 2 enclosure: run air blast or mist, keep cuts light, keep it
  tidy.
- **Unproven accuracy:** quote ±0.05 on paper until test parts measure better.
- **Cheap online competition:** do not compete on price for CAD-ready parts. Compete on no-CAD, speed, and talk.
- **Liability:** no safety-critical parts; insurance before the first stranger's job.

## Sources
- MyCNCUK Projects, Jobs & Requests, fetched 9 Dec 2026: https://www.mycncuk.com/forums/194-Projects-Jobs-amp-Requests
- Singletrack, one-off cost: https://singletrackworld.com/forum/topic/rough-cost-of-a-cnc-machined-part-any-ideas/
- Singletrack, "anyone got parts CNC'd": https://singletrackworld.com/forum/bike-forum/anyone-got-parts-cnced/
- Retrobike, repro CNC parts: https://www.retrobike.co.uk/threads/repro-cnc-parts.389418
- UKHillwalking, one-off CNC: https://www.ukhillwalking.com/forums/off_belay/one-off_cnc_machining-748828
- Rimmer Bros remanufacturing: https://rimmerbros.com/c/Remanufacturing-Efforts
- Classic & Sports Car, Heritage Engineering: https://www.classicandsportscar.com/features/specialist-heritage-engineering-ltd
- Prototypist group buys: https://prototypist.net/products/group-buy-sonoma-65-keyboard-kit
- Thocc Exchange AKB Caerdroia: https://thoccexchange.com/products/akb-caerdroia-tkl-group-buy
- Mork Blade MK60 case: https://dangerfield.com.au/en-gb/products/mk60-case-p-pink-case
- Deskthority, UK anodising: https://deskthority.net/viewtopic.php?p=113857
- Xometry partner FAQ: https://community.xometry.com/kb/articles/840-partner-network-faqs
- Xometry test part: https://community.xometry.com/kb/articles/838-test-part-program
- Machining-4U overview: https://www.electronicspecifier.com/news/analysis/uk-maker-community-gains-access-to-professionally-machined-parts
- JLCCNC ordering guidelines: https://jlccnc.com/help/article/cnc-machining-ordering-guidelines
- Superstar Components feed (GBP), fetched 9 Dec 2026: https://www.superstarcomponents.com/products.json
- Kogel feed (USD), fetched 9 Dec 2026: https://www.kogel.cc/products.json
- Wolf Tooth feed (USD), fetched 9 Dec 2026: https://www.wolftoothcomponents.com/products.json
- Titanium fire safety: https://mmsonline.com/articles/the-case-for-supplementary-fire-suppression and https://www.mscdirect.com/betterMRO/node/1006
- Titanium speeds: https://climbtheladder.com/how-to-machine-titanium-speeds-feeds-and-coolant/
- Bottom Line Marine Ti bar: https://bottomlinemarine.com/prod_cat/P_titanium-round-bar-8mm--100mm--rod--model-engineer--ti-6al-4v--grade-5_7980.shtml
- AliExpress search "headset top cap blank", fetched 9 Dec 2026: https://www.aliexpress.com/w/wholesale-headset-top-cap-blank.html
- Kapz custom caps: https://www.bikeradar.com/news/kapz-customised-headset-caps-first-look
- Oakdene Designs cap: https://Notonthehighstreet.com/oakdenedesigns/product/bike-headset-cap-for-cyclists
- buycycle custom 7075 cap: https://buycycle.com/en-ie/product/headset-top-cap-custom-7075-anodized-aluminum-road-bike
- Colour fill on engraved aluminium: https://discuss.inventables.com/t/color-fill-for-engraved-aluminum/12491 and https://www.signs101.com/threads/epoxy-fill-for-aluminum.116137
- Shopify feeds fetched 9 Dec 2026 (`/products.json`): https://prototypist.net, https://kbdfans.com, https://normcorewares.com, https://www.norsefoundry.com, https://www.bigidesign.com, https://www.benchcrafted.com
- GOV.UK, trading allowance to £3,000: https://www.gov.uk/government/publications/income-tax-increasing-the-trading-allowance/increasing-the-trading-allowance
- LITRG, trading allowance: https://www.litrg.org.uk/tax-guides/self-employment/what-trading-allowance
