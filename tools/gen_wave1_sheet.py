"""Write docs/wave1-order-sheet.md from docs/bom.csv (task 15).

The lines are those with `order` 1. The total is checked against the order table in
docs/phase1-schedule.md. Grouped by the vendor of the main link. Re-run after editing bom.csv.
"""
from bom_orders import ORDERS, ROOT, SCHED, in_order, load

OUT = ROOT / "docs" / "wave1-order-sheet.md"

VENDORS = [  # (domain fragment, vendor name), in the order to place the orders
    ("mesanet", "Mesa (USA, import VAT on delivery)"),
    ("rs-online", "RS Components (free delivery over £60)"),
    ("stepperonline", "StepperOnline"),
    ("aliexpress", "AliExpress (log in, UK delivery)"),
    ("limobearing", "LiMo (DDP sea, code 10OFF)"),
]

# Open checks (open-questions.md "Before wave 1" and the bom.csv notes)
CHECKS = {
    "E04": "Confirm exact StepperOnline DE DHL shipping delta (currently £10 est.) and product URL; DE->UK ex import VAT",
    "E05": "Pre-order from China (about 17 days): same basket as M10, shipping and tax are shared",
    "E07": "Genuine part not verified",
    "E12": "Free metals4U delivery only if ordered with G16 (>£150 ex VAT); else +£14.40 inc VAT",
    "E13": "DIN rail low stock (3 left); verify ferrule/crimper/wire basket quantities",
    "E14": "Chain length to fix (1 m priced)",
    "E24": "Photos must show A+/B-/GND screw terminals (open question 1)",
    "E33": "Unconfirmed estimate — include in Express Metals Swansea / local metal quote",
    "E34": "Unconfirmed estimate — confirm live price/link (sole main isolator)",
    "S05": "Flow switch contact rating not stated; multi-vendor (Amazon + eBay UK new + AliExpress, see bom.csv notes)",
    "M09": "DE warehouse price ex UK import VAT/duty on delivery (or switch to CN DDP)",
    "M10": "OUT OF STOCK on 25 Dec (stock 0, backorder). Look again in the order week; if not back, 24E1KBK20-30 fits (docs/v6-part-a-checks.md). Same basket as E05: this line carries the shipping and tax for both",
    "M14": "DE warehouse price ex UK import VAT/duty on delivery (or switch to CN DDP)",
    "M05": "Re-check LiMo 4-screw V6 DDP sea shipping (currently old $129 V4 Checkout7 figure); LiMo 6a answers; steel housing size; code 10OFF",
    "M08": "3 pcs (X + Z + 1 spare; Y1/Y2 are belt-driven, D-389)",
    "M13": "Basket had HM10-60: must be HM12-60. Holes 49.5 mm: LiMo to drill to 50 (6a)",
    "M01": "Rail accuracy class (6a)",
    "G16": "Collect SA2. Measure the tubes on arrival (A1). The plate is G17, order 3",
    "T03": "Price of 8 Nov: check at the desk",
    "T05": "Take the cutting plan (docs/v6-bench-cutlist.md); ask about the 195 wide waste strip",
    "T07": "Nuts, T11 6x150 screws and T18 pulls in one Amazon basket (£36.37) for free delivery",
    "T13": "Price of 8 Nov; only 1 tin per Swansea store then",
    "T18": "Hinge price £4.99 a pair NOT confirmed (Screwfix blocks checks): look at the page first",
    "E10": "Pick the option AY PNP NC",
    "E25": "One RS order with T02 and E28: one delivery",
    "E39": "Pick the NEW offer; the page also shows a used one",
    "X02": "Read its sensitivity per metre before paying",
}


def sched_total():
    """The sum the schedule's order table gives for order 1."""
    row = next(l for l in SCHED.read_text(encoding="utf8").splitlines() if l.startswith("| 1 | ") and "£" in l)
    return float(row.split("|")[-2].split()[0].lstrip("£").replace(",", ""))


def vendor(link):
    for frag, name in VENDORS:
        if frag in link:
            return name
    return "Other"


def cell(s):
    return s.replace("|", "/").replace("\n", " ").strip()


def main():
    want = sched_total()
    part = in_order(load(), "1")
    groups = {}
    for r in part:
        groups.setdefault(vendor(r["link"]), []).append(r)

    out = [
        f"# Order 1 sheet (order during {ORDERS['1'][0]}, D-506, D-533)",
        "",
        "Generated from `docs/bom.csv` by `tools/gen_wave1_sheet.py`: edit the BOM, not this file. "
        "Tick each line when ordered. Prices are the last ones seen (date per line): check them on the day. "
        "Resolve the **Check** column before paying.",
        "",
    ]
    total = 0.0
    unpriced = 0
    order = [n for _, n in VENDORS] + ["Other"]
    for name in order:
        if name not in groups:
            continue
        sub = sum(float(r["price_gbp"] or 0) for r in groups[name])
        unpriced += sum(1 for r in groups[name] if not r["price_gbp"].strip())
        total += sub
        out += [f"## {name}: £{sub:,.2f}", "",
                "| ✓ | ID | Item | Qty | Price as listed (option) | £ | Seen | Link | Check |",
                "|---|---|---|---|---|---|---|---|---|"]
        for r in groups[name]:
            qty = f'{r["qty"]} {r["unit"]}'.strip()
            link_cell = f'[page]({r["link"]})' if r["link"].strip() else "—"
            out.append("| ☐ | {} | {} | {} | {} | {} | {} | {} | {} |".format(
                r["id"], cell(r["item"]), qty, cell(r["price_listed"]), r["price_gbp"] or "to price",
                r["date_checked"], link_cell, CHECKS.get(r["id"], "")))
        out.append("")
    out += [f"**Order 1 total: £{total:,.2f}** ({len(part)} lines, {unpriced} not priced; "
            f"phase1-schedule.md says £{want:,.2f})", ""]
    OUT.write_text("\n".join(out), encoding="utf8")
    print(f"{OUT.name}: {len(part)} lines, £{total:.2f} (schedule £{want:.2f})")
    if abs(total - want) > 0.005:
        raise SystemExit("Totals differ")


if __name__ == "__main__":
    main()
