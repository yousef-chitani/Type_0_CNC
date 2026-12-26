#!/usr/bin/env python3
"""Regenerate docs/phase1-cost.md from docs/bom.csv: cost by order (all lines, D-533).
Run: python tools/gen_phase1_cost.py"""
from bom_orders import ORDERS, ROOT, TARGET, load, price

rows = load()
groups = [(n, f"Order {n}: {what} ({week})") for n, (week, what) in ORDERS.items()]
groups += [("bought", "Bought already"), ("", "Nothing to buy (printed, made, owned, or inside another line)")]
unpriced = [r["id"] for r in rows if not r["price_gbp"].strip()]
total = sum(map(price, rows))
L = ["# Cost by order (generated from bom.csv)", "",
     f"**Priced total: £{total:,.2f}** (target £{TARGET:,}, D-468). "
     + ("Every line priced." if not unpriced else f"Not priced yet: {', '.join(unpriced)}.") + " eBay allowed for new items only (no second-hand).", "",
     "Regenerate with `python tools/gen_phase1_cost.py`. The file keeps its old name so that links to it still work.", "",
     "| Order | £ |", "|---|---|"]
for n, name in groups[:-1]:
    L.append(f"| {name} | £{sum(price(r) for r in rows if r['order'] == n):,.2f} |")
L += [f"| **Total** | **£{total:,.2f}** |", ""]
for n, name in groups:
    L += [f"## {name}", "", "| ID | Stage | Item | Qty | £ |", "|---|---|---|---|---|"]
    for r in rows:
        if r["order"] == n:
            p = f"£{price(r):,.2f}" if r["price_gbp"].strip() else "to price"
            L.append(f"| {r['id']} | {r['stage']} | {r['item']} | {r['qty']} {r['unit']} | {p} |")
    L.append("")
(ROOT / "docs/phase1-cost.md").write_text("\n".join(L), encoding="utf-8")
print(f"All orders £{total:,.2f}, unpriced {unpriced}")
