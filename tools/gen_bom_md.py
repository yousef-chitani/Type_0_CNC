"""Regenerate docs/bom.md from docs/bom.csv. Run from the repo root: python tools/gen_bom_md.py"""
import collections
from bom_orders import ORDERS, TARGET, in_order, load, price
rows=load()
tot=collections.defaultdict(float); cnt=collections.Counter(); pc=collections.Counter()
for r in rows:
    cnt[r['subsystem']]+=1
    if r['price_gbp'] not in ('',None): tot[r['subsystem']]+=float(r['price_gbp']); pc[r['subsystem']]+=1
grand=sum(tot.values())
unpriced=[r for r in rows if r['price_gbp']=='']
def esc(s): return s.replace('|','/').replace('\n',' ')
big=sorted([r for r in rows if r['price_gbp']],key=lambda r:-float(r['price_gbp']))[:10]
md=f"""# Bill of materials (summary)

Full list: [bom.csv](bom.csv). **{len(rows)} line items, {sum(pc.values())} priced.** The date of each price is in its row (`date_checked`).

**Pricing rule:** `price_listed` is exactly what the page showed. `price_gbp` is the GBP line total (all units + listed shipping), inc VAT where known. Lines marked *VAT?* may get VAT added, and import VAT may apply to non-UK orders. EUR/USD prices are not converted.

| Subsystem | Line items | Priced | GBP total |
|---|---|---|---|
""" + "\n".join(f"| {k} | {cnt[k]} | {pc[k]} | £{tot[k]:,.2f} |" for k in cnt) + f"""
| **All** | **{len(rows)}** | **{sum(pc.values())}** | **£{grand:,.2f}** |

**Target for the whole machine: £{TARGET:,} (D-468).** Priced total: **£{grand:,.2f}**. Not priced yet: {', '.join(r['id'] for r in unpriced) or 'none'}.

## Totals by order (D-533)
| Order | Week | What | Lines | £ |
|---|---|---|---|---|
""" + "\n".join(f"| {n} | {w} | {what} | {len(in_order(rows,n))} | £{sum(map(price,in_order(rows,n))):,.2f} |" for n,(w,what) in ORDERS.items()) + f"""
| - | bought | | {len(in_order(rows,'bought'))} | £{sum(map(price,in_order(rows,'bought'))):,.2f} |

## Ten biggest lines
| ID | Item | £ |
|---|---|---|
""" + "\n".join(f"| {r['id']} | {esc(r['item'])} | {float(r['price_gbp']):,.2f} |" for r in big) + """

## Warnings
- **S01 spindle:** UK import VAT (20%) is likely on top unless Alibaba collects it at checkout. Torque on the page says 0.7 Nm vs 0.87 Nm elsewhere: confirm.
- **S06 holders:** the price may be a new-shopper price. Pull stud must match the spindle.

## Full list with links

| ID | Order | Stage | Item | Qty | Spec | Link | Listed price | Line £ | Notes |
|---|---|---|---|---|---|---|---|---|---|
"""
for r in rows:
    kind='search' if 'google.com/search' in r['link'] else 'product'
    md+=f"| {r['id']} | {r['order'] or '-'} | {r['stage']} | {esc(r['item'])} | {r['qty']} {r['unit']} | {esc(r['specification'])} | [{kind}]({r['link']}) | {esc(r['price_listed'])} | {r['price_gbp']} | {esc(r['notes'])} |\n"
open('docs/bom.md','w',encoding='utf-8').write(md)
print(f"priced {sum(pc.values())}/{len(rows)} total £{grand:,.2f}")
for k in cnt: print(k, f"£{tot[k]:,.2f}")
print("unpriced:", [r['id'] for r in unpriced])
