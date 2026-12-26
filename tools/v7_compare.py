"""Price lines of v7C and v7G side by side, both against docs/bom.csv (v6.1). Changes nothing.

v7C: docs/v7c/budget.csv. v7G: docs/v7G-bom.csv in Gemini's worktree, D:/Repos/Type_0_CNC_v7G (read only).
Also: sideways racking of an open square roller tube (hand formula). Run: python -X utf8 tools/v7_compare.py
"""
import csv
import pathlib

import v7c_budget as b

V7G = pathlib.Path("D:/Repos/Type_0_CNC_v7G/docs/v7G-bom.csv")


def racking(h, t, length, e=205e3):
    """N/um of one open square tube h x h x t pushed sideways; soft (walls joined by the tube's own top and bottom) to stiff (walls clamped)."""
    c = h - t
    k = 24 * e * (length * t ** 3 / 12) / c ** 3 / 1000
    return k * 7 / 10, k


def lists():
    bom, rows = b.load()
    plan = {r["id"]: r for r in rows if r["use"] == "plan"}
    c = {i: b.money(plan[i]["v7c"]) if i in plan else p for i, p in bom.items()}
    c.update({i: b.money(r["v7c"]) for i, r in plan.items() if i not in bom})
    with open(V7G, encoding="utf-8-sig", newline="") as f:
        g = {r["id"]: r for r in csv.DictReader(f)}
    return bom, c, g


def main():
    bom, c, g = lists()
    gp = {i: b.money(r["price_gbp"]) for i, r in g.items()}
    print(f"v6.1 {sum(bom.values()):.2f}   v7C {sum(c.values()):.2f}   v7G {sum(gp.values()):.2f}")
    est = sum(p for i, p in gp.items() if "EST" in g[i]["status"])
    print(f"v7G lines marked EST: {est:.2f}")
    for i in sorted(set(c) | set(gp)):
        if abs(c.get(i, 0) - gp.get(i, 0)) > 0.01:
            print(f"{i:6} v6.1 {bom.get(i, 0):8.2f}  C {c.get(i, 0):8.2f}  G {gp.get(i, 0):8.2f}  {g[i]['status'] if i in g else 'not in v7G'}")
    print("open Y roller, N/um each: v7C 80x80x4, 165 long: %.0f to %.0f;  80x80x5, 180 long: %.0f to %.0f"
          % (*racking(80, 4, 165), *racking(80, 5, 180)))


if __name__ == "__main__":
    main()
