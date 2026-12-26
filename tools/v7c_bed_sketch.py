"""Sketch of the v7C bed for the owner, from the model's own sizes (cad/v7c/bed_boxes.json) -> docs/v7c/bed_sketch.png.

    python -X utf8 tools/v7c_bed_sketch.py"""
import json, pathlib
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
ROOT = pathlib.Path(__file__).resolve().parents[1]
bed = {r[1]: r[3:9] for r in json.loads((ROOT / "cad/v7c/bed_boxes.json").read_text(encoding="utf-8"))}
get = lambda stem: [v for k, v in bed.items() if k.startswith(stem)]
STEEL, RISER, WHITE, PLATE = "#8fa1b3", "#4f6d8a", "#eceff1", "#c9a66b"
fig, (a, b) = plt.subplots(1, 2, figsize=(13, 6.6), gridspec_kw=dict(width_ratios=[1, 1.02]))


def rect(ax, l, i, j, c, z, **k): ax.add_patch(Rectangle((l[i], l[j]), l[i+1]-l[i], l[j+1]-l[j], fc=c, ec="#222", lw=.9, zorder=z, **k))


# from above (X across, Y up; front at the bottom)
for l in get("Cross tube"): rect(a, l, 0, 2, STEEL, 1)
for l in get("Floor"): rect(a, l, 0, 2, WHITE, 2, alpha=.8)
for l in get("Y tube"): rect(a, l, 0, 2, STEEL, 3)
for l in get("Plate riser") + get("Rack riser"): rect(a, l, 0, 2, RISER, 4)
a.add_patch(Rectangle((-225, 45), 450, 280, fc="none", ec=PLATE, lw=2, ls="--", zorder=5))
a.add_patch(Circle((0, 660), 25, fc="white", ec="#222", zorder=5))
for s in ("Bolt M8x16", "Screw M8x20"):
    for l in get(s): a.add_patch(Circle(((l[0]+l[1])/2, (l[2]+l[3])/2), 5, fc="#c0392b", ec="none", zorder=6))
a.text(0, 185, "fixture plate on top", ha="center", va="center", color="#7a5a1e", zorder=7)
a.text(0, 607, "drain", ha="center", va="center", zorder=7)
a.text(-365, 740, "Y tube", ha="center"); a.text(365, 740, "Y tube", ha="center")
a.text(210, 500, "rack", ha="center", va="center", rotation=90, color="white", zorder=7); a.text(-210, 500, "rack", ha="center", va="center", rotation=90, color="white", zorder=7)
for n, l in enumerate(sorted(get("Cross tube"), key=lambda l: l[2]), 1): a.text(418, (l[2]+l[3])/2, f"tube {n}", va="center")
a.set_xlim(-440, 500); a.set_ylim(-60, 790); a.set_title("From above, front at the bottom")

# from the left (Y across, Z up)
for l in get("Cross tube"): rect(b, l, 2, 4, STEEL, 3)
for l in get("Floor"): rect(b, l, 2, 4, "white", 2)
b.add_patch(Rectangle((0, 80), 710, 120, fc="none", ec="#555", lw=1, ls=":", zorder=6))
rect(b, get("Rack riser left")[0], 2, 4, RISER, 4)
for l in get("Plate riser"): rect(b, l, 2, 4, RISER, 4)
rect(b, [0, 0, 45, 325, 140, 165], 2, 4, PLATE, 4)
rect(b, [0, 0, 326, 676, 140, 155], 2, 4, "#bbb", 4)
for s in ("front", "rear"): rect(b, get("Tub wall " + s)[0], 2, 4, "white", 4)
b.plot([-60, 770], [0, 0], color="#8a6d3b", lw=4, zorder=1)
b.text(185, 152, "fixture plate", ha="center", va="center", zorder=7, fontsize=9); b.text(505, 110, "rack riser", ha="center", va="center", color="white", zorder=7, fontsize=9)
b.text(355, 208, "Y tube (dotted)", ha="center", fontsize=9); b.text(690, -22, "bench top", ha="center", fontsize=9)
for z, t in ((80, "80"), (140, "140"), (165, "165")): b.plot([-28, -12], [z, z], color="#222", lw=.8); b.text(-34, z, t, ha="right", va="center", fontsize=9)
b.text(-34, 0, "0", ha="right", va="center", fontsize=9)
b.set_xlim(-90, 780); b.set_ylim(-150, 330); b.set_title("From the side, front at the left (heights in mm)")
for ax in (a, b): ax.set_aspect("equal"); ax.axis("off")
fig.tight_layout(); fig.savefig(ROOT / "docs/v7c/bed_sketch.png", dpi=110); print("docs/v7c/bed_sketch.png")
