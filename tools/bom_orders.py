"""The eight orders and the stages of the build (D-531, D-533), shared by the BOM generators.

docs/bom.csv: `stage` is where a part is first used; `order` is 1 to 8, "bought" (paid already),
or empty (nothing to buy: printed, made, owned, or inside another line).
Check only: python tools/bom_orders.py
"""
import csv
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOM = ROOT / "docs" / "bom.csv"
SCHED = ROOT / "docs" / "phase1-schedule.md"
STAGES = ["benchtop", "drilled", "structural", "mechanical", "electronic", "pneumatic", "system test", "enclosure and commissioning"]
ORDERS = {  # number: (week, what)
    "1": ("18 to 24 Jan 2027", "Benchtop, steel to drill, mini PC, first electronics"),
    "2": ("25 to 31 Jan 2027", "Electronics and motors"),
    "3": ("1 to 7 Mar 2027", "Structure: base plate, mould, casting"),
    "4": ("26 Apr to 2 May 2027", "Mechanics: rails, screws, plates"),
    "5": ("28 Jun to 4 Jul 2027", "Mechanics: screws, chains, rail seats"),
    "6": ("16 to 22 Aug 2027", "Pneumatics and spindle"),
    "7": ("6 to 12 Sep 2027", "System test: tool rack, holders, tooling"),
    "8": ("27 Sep to 3 Oct 2027", "Enclosure and coolant"),
}
TARGET = 5500  # GBP, the whole machine (D-468)


def load():
    return list(csv.DictReader(BOM.open(encoding="utf-8", newline="")))


def price(r):
    return float(r["price_gbp"] or 0)


def in_order(rows, n):
    return [r for r in rows if r["order"] == n]


def problems(rows):
    out = []
    ids = [r["id"] for r in rows]
    out += [f"{i}: listed twice" for i in sorted(set(ids)) if ids.count(i) > 1]
    for r in rows:
        if r["stage"] not in STAGES:
            out.append(f"{r['id']}: unknown stage {r['stage']!r}")
        if r["order"] not in ORDERS and r["order"] not in ("", "bought"):
            out.append(f"{r['id']}: unknown order {r['order']!r}")
        if r["order"] == "" and (price(r) or not r["price_gbp"].strip()):
            out.append(f"{r['id']}: has to be bought but is in no order")
    return out


def main():
    rows = load()
    total = 0.0
    for n, (week, what) in ORDERS.items():
        part = in_order(rows, n)
        s = sum(map(price, part))
        total += s
        open_ = [r["id"] for r in part if not r["price_gbp"].strip()]
        print(f"{n}  {week:22s} {len(part):3d} lines  £{s:9,.2f}  to price: {', '.join(open_) or '-'}")
    bought = sum(price(r) for r in rows if r["order"] == "bought")
    print(f"orders £{total:,.2f} + bought £{bought:,.2f} = £{total + bought:,.2f}; whole list £{sum(map(price, rows)):,.2f}")
    bad = problems(rows)
    # The schedule's table must carry the same sums: "| 1 | week | ... | £1,234.56 |"
    for line in SCHED.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.split("|")]
        if len(cells) > 5 and cells[1] in ORDERS and cells[-2].startswith("£"):
            want = sum(map(price, in_order(rows, cells[1])))
            got = float(cells[-2].split()[0].lstrip("£").replace(",", ""))
            if abs(want - got) > 0.005:
                bad.append(f"schedule order {cells[1]}: £{got:,.2f}, parts list £{want:,.2f}")
    print("\n".join(bad) if bad else "every line to buy is in exactly one order; the schedule agrees")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
