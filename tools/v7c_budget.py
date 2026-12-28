"""v7C budget: docs/bom.csv (v6.1, not changed) plus the changes in docs/v7c/budget.csv.

Prints the total by basis of price, and fails if the plan is over the cap by more than the owner accepted.
Run: python -X utf8 tools/v7c_budget.py [--reserve]   (--reserve lists the savings held back)
"""
import collections
import csv
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CAP, TARGET = 5500.00, 5000.00
ACCEPTED = 90.00  # over the cap: the owner set it to 5,590 for the one-box enclosure and paint (28 Dec 2026, D-567); anything more still fails
BASES = {"live", "list", "quote", "estimate", "budget", "none"}


def money(text):
    return float(text) if text.strip() else 0.0


def load():
    with open(ROOT / "docs/bom.csv", encoding="utf-8-sig", newline="") as f:
        bom = {r["id"]: money(r["price_gbp"]) for r in csv.DictReader(f)}
    with open(ROOT / "docs/v7c/budget.csv", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    return bom, rows


def check(bom, rows):
    seen = set()
    for r in rows:
        key = (r["id"], r["use"])
        assert key not in seen, f"twice: {key}"
        seen.add(key)
        assert r["use"] in ("plan", "reserve"), r
        assert r["basis"] in BASES, r
        if r["use"] == "plan":
            old = bom.get(r["id"])
            assert (old is None) == (r["v61"] == ""), f"{r['id']}: new or existing line?"
            assert old is None or abs(old - money(r["v61"])) < 0.005, f"{r['id']}: list says {old}"


def main():
    bom, rows = load()
    check(bom, rows)
    plan = {r["id"]: r for r in rows if r["use"] == "plan"}
    new = {i: money(plan[i]["v7c"]) if i in plan else p for i, p in bom.items()}
    new.update({i: money(r["v7c"]) for i, r in plan.items() if i not in bom})
    total = sum(new.values())
    basis = collections.Counter()
    for i, p in new.items():
        basis[plan[i]["basis"] if i in plan else "list"] += p
    print(f"v6.1 list      {sum(bom.values()):9.2f}")
    print(f"v7C plan       {total:9.2f}   ({len(new)} lines, {len(plan)} changed)")
    print("  by basis:    " + ", ".join(f"{k} {v:.2f}" for k, v in basis.most_common() if v))
    print(f"to the target  {TARGET - total:9.2f}")
    print(f"under the cap  {CAP - total:9.2f}")
    held = [r for r in rows if r["use"] == "reserve"]
    print(f"held back      {sum(new[r['id']] - money(r['v7c']) for r in held):9.2f}   ({len(held)} more savings)")
    if "--reserve" in sys.argv:
        for r in held:
            print(f"  {r['id']:8} {new[r['id']] - money(r['v7c']):8.2f}  {r['what'][:110]}")
    if total > CAP + ACCEPTED + 0.005:
        sys.exit(f"FAIL: over the cap by {total - CAP:.2f}, {ACCEPTED:.2f} accepted")
    print("PASS: under the cap" if total <= CAP else f"PASS: over the cap by {total - CAP:.2f}, {ACCEPTED:.2f} accepted (D-567)")


if __name__ == "__main__":
    main()
