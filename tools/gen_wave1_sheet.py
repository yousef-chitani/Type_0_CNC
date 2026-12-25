"""Write docs/wave1-order-sheet.md from docs/bom.csv (task 15).

Wave 1 IDs come from the wave table in docs/phase1-schedule.md. Lines are
grouped by the vendor of their main link. Re-run after editing bom.csv.
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOM = ROOT / "docs" / "bom.csv"
SCHED = ROOT / "docs" / "phase1-schedule.md"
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
    "E28": "RS Wave 1 total (£46.87) is under £60 free-delivery threshold after E04 moved to StepperOnline",
    "E32": "Unconfirmed estimate — confirm live UK price and link",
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
    "G16": "Collect SA2. Measure the tubes on arrival (A1). The plate is G17, Wave 3",
    "T03": "Price of 8 Nov: check at the desk",
    "T05": "Take the cutting plan (docs/v6-bench-cutlist.md); ask about the 195 wide waste strip",
    "T07": "Nuts, T11 6x150 screws and T18 pulls in one Amazon basket (£36.37) for free delivery",
    "T13": "Price of 8 Nov; only 1 tin per Swansea store then",
    "T18": "Hinge price £4.99 a pair NOT confirmed (Screwfix blocks checks): look at the page first",
    "X02": "Read its sensitivity per metre before paying",
}


def wave1_ids():
    text = SCHED.read_text(encoding="utf8")
    row = next(l for l in text.splitlines() if l.startswith("| 1 | 1 |"))
    cells = row.split("|")
    ids = re.findall(r"\b[A-Z]\d{2}\b", cells[4])
    total = float(re.search(r"£([\d,]+\.\d\d)", cells[5]).group(1).replace(",", ""))
    return ids, total


def vendor(link):
    for frag, name in VENDORS:
        if frag in link:
            return name
    return "Other"


def cell(s):
    return s.replace("|", "/").replace("\n", " ").strip()


def main():
    ids, sched_total = wave1_ids()
    rows = {r["id"]: r for r in csv.DictReader(BOM.open(encoding="utf8"))}
    missing = [i for i in ids if i not in rows]
    if missing:
        raise SystemExit(f"Not in bom.csv: {missing}")
    groups = {}
    for i in ids:
        groups.setdefault(vendor(rows[i]["link"]), []).append(rows[i])

    out = [
        "# Wave 1 order sheet (order during 18 to 24 Jan 2027, D-506)",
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
    out += [f"**Wave 1 total: £{total:,.2f}** ({len(ids)} lines, {unpriced} not priced; "
            f"phase1-schedule.md says £{sched_total:,.2f})", ""]
    OUT.write_text("\n".join(out), encoding="utf8")
    print(f"{OUT.name}: {len(ids)} lines, £{total:.2f} (schedule £{sched_total:.2f})")
    if abs(total - sched_total) > 0.005:
        raise SystemExit("Totals differ")


if __name__ == "__main__":
    main()
