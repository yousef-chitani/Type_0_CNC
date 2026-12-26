"""Sketch of the v7C rollers for the owner, from the model's own sizes (cad/v7c/roller_boxes.json) -> docs/v7c/rollers_sketch.png.

    python -X utf8 tools/v7c_rollers_sketch.py              # from the saved sizes
    python -X utf8 tools/v7c_rollers_sketch.py BOXES.json   # first take the sizes from a new export (tools/fusion/v7c_boxes.py)"""
import json, pathlib, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
ROOT = pathlib.Path(__file__).resolve().parents[1]; SAVED = ROOT / "cad/v7c/roller_boxes.json"
ALSO = {"HGW20CC": "Y block rear", "HGW20CC (1)": "Y block front", "Y HGR20 Rail": "Y rail", "X HGR20 Rail": "X rail top", "X HGR20 Rail (1)": "X rail bottom", "HGW20CC (3)": "X block top", "Y 1610 Ballscrew": "Y screw", "X 1610 Ballscrew": "X screw",
        "Body6": "Y nut front", "Body4": "Y nut rear", "Body6 (1)": "X nut", "Beam 120x120x8, 810 long": "Beam", "Z plate, 130x15 bar, 390 long": "Z plate"}
if len(sys.argv) > 1:
    rows = [r for r in json.load(open(sys.argv[1], encoding="utf-8")) if r[2] and (r[0].startswith("Rollers") or r[1] in ALSO and r[0].startswith(("Machine", "Rails", "Plates")))]
    SAVED.write_text("[\n" + ",\n".join(json.dumps([ALSO.get(r[1], r[1])] + r[3:9]) for r in rows) + "\n]\n", encoding="utf-8")
box = {r[0]: r[1:] for r in json.loads(SAVED.read_text(encoding="utf-8"))}
STEEL, PART, RAIL, NEW, BRASS, RED = "#8fa1b3", "#4f6d8a", "#c9ced4", "#dde4ea", "#c9a66b", "#c0392b"
fig, (a, b) = plt.subplots(1, 2, figsize=(13, 7.2), gridspec_kw=dict(width_ratios=[1.12, 1]))


def rect(ax, y0, y1, z0, z1, c, k=3): ax.add_patch(Rectangle((y0, z0), y1-y0, z1-z0, fc=c, ec="#222", lw=.9, zorder=k))
def part(ax, name, c, k=3): l = box[name]; rect(ax, *l[2:6], c, k)
def say(ax, text, at, to, ha="center"): ax.annotate(text, to, at, ha=ha, va="center", fontsize=10, zorder=9, arrowprops=dict(arrowstyle="-", color="#444", lw=.8))


# left Y roller, cut open along its middle, seen from the left; front of the machine at the left
rect(a, 470, 700, 170, 200, STEEL); part(a, "Y rail", RAIL)
for n in ("Y block rear", "Y block front"): part(a, n, PART, 4)
y0, y1, z0, z1 = box["Y roller left, 80x80x4 tube, 165 long"][2:]
rect(a, y0, y1, z0, z1, NEW, 2); rect(a, y0, y1, z0, z0+4, STEEL, 5); rect(a, y0, y1, z1-4, z1, STEEL, 5)
part(a, "Ball nut housing DSG16H, Y left", BRASS, 5); l = box["Y nut front"]; rect(a, l[2], l[2]+10, l[4], l[5], "#e8d3a8", 6); l = box["Y nut rear"]; rect(a, box["Ball nut housing DSG16H, Y left"][3], l[3], 241, 269, "#e8d3a8", 5)
rect(a, 470, 700, 247, 263, "#f4f4f4", 7)
part(a, "Beam", STEEL); a.text(616, 372, "beam", ha="center", va="center", fontsize=11, color="white", zorder=8)
rect(a, 496.5, 556.5, 310, 316, PART, 5); rect(a, 550.5, 556.5, 310, 390, PART, 5)
for n, l in box.items():
    if n.startswith(("Screw M6x12, Y roller left", "Screw M6x20, beam to Y roller left", "Screw M6x20, brace to Y roller left")): rect(a, (l[2]+l[3])/2-3, (l[2]+l[3])/2+3, l[4], l[5], RED, 6)
    if n.startswith("Screw M6x12, brace to beam left"): rect(a, l[2], l[3], (l[4]+l[5])/2-3, (l[4]+l[5])/2+3, RED, 6)
say(a, "angle brace", (508, 352), (550.5, 350)); say(a, "nut housing (LiMo)\nfits between the\nblock screws", (560, 143), (588, 236)); say(a, "Y roller: 80 x 80 tube", (650, 143), (668, 232)); say(a, "ball screw", (482, 284), (490, 262)); say(a, "block, moved\n7 forward", (482, 143), (515, 208))
a.set_xlim(462, 708); a.set_ylim(120, 440); a.set_title("Y roller cut open, from the left (front at the left)")

# X roller: section across the beam, seen from the left; front at the left
part(b, "Z plate", PART); b.text(541, 600, "Z plate", rotation=90, ha="center", va="center", color="white", fontsize=10, zorder=8)
l = box["Beam"]; rect(b, *l[2:6], STEEL, 3); rect(b, l[2]+8, l[3]-8, l[4]+8, l[5]-8, "white", 4); b.text(616, 370, "beam", ha="center", va="center", fontsize=11, zorder=8)
for n in ("X rail top", "X rail bottom"): part(b, n, RAIL, 5)
for n in ("X block top", "X lower block left, HGW20CC"): part(b, n, PART, 4)
l = box["X roller, 120x80x5 tube, 171 long"]; rect(b, *l[2:6], STEEL, 3); rect(b, l[2]+5, l[3]-5, l[4]+5, l[5]-5, "white", 4)
part(b, "Ball nut housing DSG16H, X", BRASS, 5); b.add_patch(Circle((616.5, 485), 14, fc="#e8d3a8", ec="#222", lw=.9, zorder=6)); b.add_patch(Circle((616.5, 485), 8, fc="#f4f4f4", ec="#222", lw=.9, zorder=7))
rect(b, 548.5, 648.5, 274, 280, PART, 5); rect(b, 548.5, 554.5, 274, 324, PART, 5)
for n, l in box.items():
    if n.startswith(("Screw M6x12, X roller ", "Screw M6x12, X roller bottom")): rect(b, (l[2]+l[3])/2-3, (l[2]+l[3])/2+3, l[4], l[5], RED, 6)
    if "button, Z plate" in n: rect(b, l[2], l[3], (l[4]+l[5])/2-3, (l[4]+l[5])/2+3, RED, 6)
say(b, "X roller:\n120 x 80 tube", (722, 545), (668, 525)); say(b, "nut housing", (722, 480), (643, 485)); say(b, "steel angle\n100 x 50", (722, 270), (646, 277)); say(b, "block on\nthe rail", (724, 345), (648, 296))
b.set_xlim(500, 775); b.set_ylim(235, 675); b.set_title("X roller, section from the left (front at the left)")
for ax in (a, b): ax.set_aspect("equal"); ax.axis("off")
fig.tight_layout(); fig.savefig(ROOT / "docs/v7c/rollers_sketch.png", dpi=110); print("docs/v7c/rollers_sketch.png")
