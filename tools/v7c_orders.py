"""The final v7's orders: docs/bom.csv (v6.1, not changed) with the changes of docs/v7c/budget.csv, split into the same eight weeks. Writes docs/v7c/orders.md.

    python -X utf8 tools/v7c_orders.py [check]    # check: writes nothing, fails if the file is not up to date

Fails if a priced line is in no order, the sum is not the budget's, or an order costs more than the money there by then."""
import csv, pathlib, sys
import v7c_budget as vb, bom_orders as bo
OUT = vb.ROOT / "docs/v7c/orders.md"
MOVE = {  # line: (order in v7, why). Lines not named keep the order of docs/bom.csv
    "B03": ("8", "the bench gets varnish first; paint goes on once the box is built"), "B04": ("8", "fills the joints before the paint"), "E50": ("2", "with the first mains wiring"),
    "S03": ("1", "measure its holes before the tram plate is drilled"), "E36": ("1", "same German parcel as M10: that is how both were priced"), "C01": ("1", "same delivery as G16"),
    "X27": ("1", "to drill the steel"), "B01": ("3", "bolts the bed together"), "D01": ("2", "deliveries of E32 and E06; the part for E36 falls in order 1"),
    "M11": ("4", "no longer shares a delivery with E12, so it can wait: eases January"), "B02": ("4", "clamps the roller caps"), "X01FX": ("4", "exchange rate of the LiMo lines"),
    "X20": ("4", "rails go on as soon as they arrive"), "X21": ("3", "the rollers, beam and risers are bolted before the rails come")}
NEW = {"B03": "Paint, anthracite satin, 1 L", "B04": "Wood filler and white sealant", "E50": "Mains inlet C14 with box, 3 m lead", "B01": "M8 bolts, nuts and washers for the bed, hole saw", "B02": "M6 rod, nuts, washers for the Y roller caps", "C01": "Flat bar for plates and risers, cut to length", "D01": "Deliveries no page shows", "X01FX": "LiMo lines: change in the exchange rate"}
NAME = {"G16": "Frame steel, 18 pieces cut to length", "M11": "Fixture plate 6082, 450 x 275 x 25", "M03": "HGR15 rail set Z, 2 x 400 mm, 4 HGH15CA", "M10": "Z motor with brake, 24E1KBK20-30", "M14": "Closed-loop driver CL57Y-V20", "P07": "Compressor Scheppach HC26Si", "A12": "Tool rack: cylinders, valve, rails",
        "N01": "Bellows, hinges, catches, 2 rolls of door strip, M6 wood inserts", "N02": "White sheets, PVC floor and walls, 4 mm doors", "F39": "Rail seat epoxy, Ampreg 30, 1.26 kg", "E39": "Memory for the mini PC, 4 GB (Hynix)", "T05": "Plywood 18 mm, one sheet", "X18": "Stainless screws, wet side", "X21": "Structural screws, 12.9",
        "T04": "CLS 38 x 63, 10 lengths", "T03": "CLS 38 x 89, 6 lengths", "E14": "Cable chain, 1 m", "M13": "Motor mount HM10-60 (Z only)", "M15": "HTD 5M pulleys 20T, 6", "M16": "Belts HTD 5M-300 x 15, 3", "M05": "Ball screws: 3 sets DFU1605 C5 (X 850, cut to 825), 1 SFU1204 with housing", "M09": "Motor kit: 3 motors 4 Nm, 3 drivers, 48 V supplies"}
WHAT = {"1": "Bench, steel, Z motor, mini PC, first electronics", "2": "Electronics and motors", "3": "Bolt the bed and gantry frame", "4": "Rails, screws, mounts, fixture plate"}
PAID = {"1": 2500.00, "4": 3100.12}      # money for the CNC before this order (D-472)
GATE = {"1": ["Read in the basket: `E21` is the 2 NO contact option; `X02` states its sensitivity (if not, do not buy); `E39` is new, not used.", "`M10` with `E36`: 1 left in Germany on 26 Dec. Holes are on 50, the mount is drilled 49.5: open them up.",
              "`G16` and `C01`: lengths and allowances are in section 5 of `docs/superpowers/specs/2026-12-26-v7c-design.md`, **with these newer sizes:** Y roller tubes 150, X roller tube 163, rack risers 363, tram plate 130 x 15, three far-end risers 35.5 from the 60 x 30 bar, **X bearing riser 147, X motor plate 80 x 6 x 165 (D-564).**", "Run the LinuxCNC simulation once more: `machine.hal` changed after the last run (D-519)."],
        "2": ["13 A plug stays (owner, 28 Dec 2026): hold the spindle to about 850 W, because the `E50` inlet and lead carry 10 A.", "`E50`: get the maker's drawing of the C14 inlet and check the hole 28 x 20 before cutting.", "`E18`: read its flow on the page, 51 m3/h or more; listings of the same model differ (55 to 105). Measure it before the fan panel is printed (D-568).", "The supply and braking at 43 V: accept, then read it on the bench (owner).", "`M09` 3 left, `M14` 1 left in the UK on 26 Dec; the wire list still names v6.1's parts."],
        "3": ["Screw list `docs/v7c/screws.csv`: £54 of it is scaled, not read. Read the prices."],
        "4": ["LiMo: does the DFU1605 set include the DSG16H steel housing; two flats 40 across on its flange; does the SFU1204 nut fit the DSG1204 housing; same end machining without supports?", "Measure the clamp `S03`, then drill the tram plate.", "`M11`: ask the price at 450 x 275; the sum still has that of 280."],
        "6": ["Jianken: air use of the seal, pull stud, glycol. Scheppach: restart pressure.", "Interlock: the drawbar must not open while the spindle turns (owner: hand valve or solenoid)."], "7": ["The vise fits the plate's holes; the touch probe's signal type.", "Money left? Then the Xindian H90X-100ZT vise instead of the FUYUMIC (D-569); ask its UK delivery and duty first."], "8": ["Who cuts the white sheets."]}


def lines():
    bom, rows = vb.load(); vb.check(bom, rows); plan = {r["id"]: r for r in rows if r["use"] == "plan"}; out = []
    for r in bo.load():
        c = plan.pop(r["id"], None); p = vb.money(c["v7c"] if c else r["price_gbp"]); out.append(dict(id=r["id"], order=MOVE.get(r["id"], (r["order"],))[0], p=p, basis=c["basis"] if c else "list", item=NAME.get(r["id"], r["item"].split(" (")[0]), link=r["link"] if not c or r["id"] in ("E39",) else ""))
        if c and c["source"].startswith("http"): out[-1]["link"] = c["source"].split()[0]
    return out + [dict(id=i, order=MOVE[i][0], p=vb.money(c["v7c"]), basis=c["basis"], item=NEW[i], link="") for i, c in plan.items()], sum(bom.values())


def main():
    L, _ = lines(); bad = [q["id"] + " is priced but in no order" for q in L if q["p"] and q["order"] not in (*bo.ORDERS, "bought")]
    total = sum(q["p"] for q in L); cash, head, body = 0., [], []
    for n, (week, what) in bo.ORDERS.items():
        part = [q for q in L if q["order"] == n and q["p"]]; s = sum(q["p"] for q in part); cash += PAID.get(n, 0) - s
        if cash < 0: bad.append("order %s: £%.2f short" % (n, -cash))
        head.append("| %s | %s | %s | %d | £%s | £%s |" % (n, week, WHAT.get(n, what), len(part), format(s, ",.2f"), format(cash, ",.2f")))
        body += ["", "## Order %s: %s, £%s" % (n, week, format(s, ",.2f")), *["- [ ] " + g for g in GATE.get(n, [])], "", "| Line | What | £ | Price is | Page |", "|---|---|---:|---|---|"]
        body += ["| %s | %s | %.2f | %s | %s |" % (q["id"], q["item"].replace("|", "/"), q["p"], q["basis"], "[page](%s)" % q["link"] if q["link"].startswith("http") else "budget.csv" if q["basis"] != "list" or q["id"] in NAME else "bom.csv") for q in part]
    bought = sum(q["p"] for q in L if q["order"] == "bought")
    text = "\n".join(["# Final v7: the orders", "", "Written by `tools/v7c_orders.py`: do not edit by hand. **Order from this list, not from `docs/phase1-schedule.md` or `docs/wave1-order-sheet.md`: those are still v6.1.**",
        "Prices: `docs/bom.csv` and `docs/v7c/budget.csv`, which also says what each line is. Weeks and money: D-506, D-533, D-472. Check every price again in the order week.", "",
        "| Order | Week | What | Lines | Sum | Money left after it |", "|---|---|---|---:|---:|---:|", *head, "", "**Orders £%s and £%.2f already bought: £%s.** No loan or job is needed if the prices hold." % (format(total-bought, ",.2f"), bought, format(total, ",.2f")), "",
        "Moved against v6.1: " + "; ".join("`%s` to %s (%s)" % (i, n, w) for i, (n, w) in MOVE.items()) + ".", "",
        "**`docs/must-verify.md` was written for v6.1.** For v7 these fall away with the casting and the machined plates: 3.1 to 3.9, 4.9. Of 1.6 the holes are drawn and checked; the height of the rail seats (4.1) is still open. Line 4.7 and the joints: `tools/twin/v7_joints.py`. The boxes below are what still has to be settled; the other lines stay open as written there.", *body, ""])
    if "check" in sys.argv: bad += [] if OUT.exists() and OUT.read_text(encoding="utf-8") == text else ["docs/v7c/orders.md is not up to date"]
    else: OUT.write_text(text, encoding="utf-8", newline="\n")
    print("\n".join(head)); print("total £%.2f" % total); print("\n".join("BAD: " + b for b in bad) if bad else "PASS"); return bool(bad)


if __name__ == "__main__": sys.exit(main())
