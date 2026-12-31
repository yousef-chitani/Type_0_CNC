"""Sketch for the owner: steel fixture plate, four pallet places, the Xindian H54L-8-88 vise on its own pallet -> docs/v7c/pallets_sketch.png.

    python -X utf8 tools/v7c_pallets_sketch.py

Plate holes: cad/drawings/fixture-plate-450x275x25.pdf (model coordinates, front edge Y 47). Vise: the maker's drawing. Pallets: a proposal.
Checks the gaps between holes first and stops if one is under 3."""
import math, pathlib, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon
OUT = pathlib.Path(__file__).resolve().parents[1] / "docs/v7c/pallets_sketch.png"
PL = (-225, 225, 47, 322); T = 25; PW, PD, PT = 200, 98, 15; VL, VW, VH = 110, 54, 44; RAIL = 272 - 165
M8 = [(x, y) for x in range(-200, 201, 50) for y in range(60, 311, 50)]
HOLD = [(x, y) for x in (-175, -75, 75, 175) for y in (85, 285)]
DOW = [(x, y) for x in range(-175, 176, 50) for y in range(85, 286, 50) if (x, y) not in HOLD]
PLACE = {"A": (-125, 135), "B": (125, 135), "C": (-125, 235), "D": (125, 235)}
BOLT = [(a, b) for a in (-75, 75) for b in (-25, 25)]; PIN = [(-50, 0), (50, 0)]
VS = [(a, b) for a in (-40, 40) for b in (-20.5, 20.5)]; VP = [(-36, 0), (36, 0)]
CAP = [(x, y) for x in (-51, -17, 17, 51) for y in (-24, 24)]; CD = 30

bad = []
for n, (x, y) in PLACE.items():
    if not all((x+a, y+b) in M8 for a, b in BOLT) or not all((x+a, y+b) in DOW for a, b in PIN): bad.append(f"pallet {n} misses the plate's holes")
def walls(what, *groups):
    h = [(p, d) for g, d in groups for p in g]
    w = min(math.dist(p, q) - (d+e)/2 for i, (p, d) in enumerate(h) for q, e in h[i+1:])
    edge = min(min(PW/2-abs(p[0]), PD/2-abs(p[1])) - d/2 for p, d in h)
    print(f"{what}: least metal between holes {w:.1f}, to the edge {edge:.1f}")
    if min(w, edge) < 3: bad.append(what)
walls("vise pallet", (BOLT, 14), (PIN, 8), (VS, 10), (VP, 10)); walls("cap pallet", (BOLT, 14), (PIN, 8), (CAP, 6))
room = min([math.dist(p, q) - CD for i, p in enumerate(CAP) for q in CAP[i+1:]] + [math.dist(p, q) - CD/2 - 7 for p in CAP for q in BOLT])
print(f"room round each {CD} cap, to the next cap or a pallet screw: {room:.1f}")
if room < 1: bad.append("caps overlap")
print(f"pallet screw heads (13) to the vise {75-6.5-VL/2:.1f}; jaw top above the plate {PT+VH}; under the lower Z rail ends {RAIL-PT-VH}")
print(f"pallet to pallet: {100-PD} front to back, {250-PW} side to side; plate {45*27.5*2.5*7.85/1000:.1f} kg before holes")
if bad: sys.exit("FAIL: " + "; ".join(bad))

STEEL, PAL, VISE, JAW, WOOD, BRASS, DK, RED = "#aeb8c2", "#dfe7ee", "#5b7288", "#8ea5b9", "#e6d3ae", "#d9b566", "#1f2a33", "#b8322a"
fig = plt.figure(figsize=(16, 13)); g = fig.add_gridspec(2, 2, height_ratios=[1.55, 1], width_ratios=[1.25, 1], hspace=.1, wspace=.06)
a, b, c = fig.add_subplot(g[0, :]), fig.add_subplot(g[1, 0]), fig.add_subplot(g[1, 1])
def R(ax, x0, x1, y0, y1, fc, k=2, **o): ax.add_patch(Rectangle((x0, y0), x1-x0, y1-y0, fc=fc, ec=o.pop("ec", DK), lw=o.pop("lw", 1), zorder=k, **o))
def O(ax, x, y, d, fc="white", k=3, **o): ax.add_patch(Circle((x, y), d/2, fc=fc, ec=o.pop("ec", DK), lw=o.pop("lw", .9), zorder=k, **o))
def tx(ax, x, y, s, **o): o.setdefault("ha", "center"); o.setdefault("va", "center"); o.setdefault("fontsize", 10.5); ax.text(x, y, s, zorder=9, color=o.pop("color", DK), **o)
def dim(ax, p, q, s, off=(0, 0), **o):
    ax.annotate("", p, q, arrowprops=dict(arrowstyle="<->", color=DK, lw=.9), zorder=8); tx(ax, (p[0]+q[0])/2+off[0], (p[1]+q[1])/2+off[1], s, **o)
def note(ax, p, q, s, **o): ax.annotate(s, p, q, fontsize=10.5, color=DK, ha=o.get("ha", "left"), va="center", zorder=9, arrowprops=dict(arrowstyle="-", color=DK, lw=.8))

# 1. from above
R(a, *PL, STEEL, 1, lw=1.6)
for x, y in M8: O(a, x, y, 8)
for x, y in DOW: O(a, x, y, 8, DK)
for x, y in HOLD: O(a, x, y, 14); O(a, x, y, 9, "#8a949e")
for n in "ABC":
    x, y = PLACE[n]; R(a, x-PW/2, x+PW/2, y-PD/2, y+PD/2, PAL, 4, lw=1.4)
    if n == "C": R(a, x-PW/2+2, x+PW/2-2, y-PD/2+2, y+PD/2-2, WOOD, 5); R(a, x-75, x+75, y-37.5, y+37.5, BRASS, 6); tx(a, x, y+8, "C  Flat work", weight="bold"); tx(a, x, y-9, "150 x 75 brass plate taped to a\nscrap top, over the pallet's screws", fontsize=9.5)
    else:
        for p, q in BOLT: O(a, x+p, y+q, 14, "white", 5); O(a, x+p, y+q, 6.5, DK, 6)
    if n == "A":
        R(a, x-VL/2, x+VL/2, y-VW/2, y+VW/2, VISE, 6)
        for s in (-1, 1): R(a, x+s*44-(0 if s > 0 else -0)-(0 if s > 0 else 11), x+s*44+(11 if s > 0 else 0), y-VW/2, y+VW/2, JAW, 7)
        R(a, x-VL/2-5, x-VL/2, y-5, y+5, DK, 6); tx(a, x, y+7, "A  Vise", color="white", weight="bold"); tx(a, x, y-9, "opens 8 to 88", color="white", fontsize=9.5); tx(a, x, y+38, "stays screwed to its own pallet", fontsize=9.5)
    if n == "B":
        for p, q in CAP: O(a, x+p, y+q, CD, BRASS, 6); O(a, x+p, y+q, 6, "white", 7)
        tx(a, x, y, "B  8 small parts, one M6 screw each", weight="bold", fontsize=9.5)
x, y = PLACE["D"]; R(a, x-PW/2, x+PW/2, y-PD/2, y+PD/2, "none", 4, ls="--", lw=1.3, ec=RED)
for p, q in BOLT: O(a, x+p, y+q, 17, "none", 5, ec=RED, lw=1.8)
for p, q in PIN: O(a, x+p, y+q, 17, "none", 5, ec=RED, lw=1.8)
tx(a, x, y+40, "D  Empty place", color=RED, weight="bold", bbox=dict(fc=STEEL, ec="none", pad=1)); tx(a, x, y-40, "red: the 4 screws and 2 dowels a pallet uses", color=RED, fontsize=9.5, bbox=dict(fc=STEEL, ec="none", pad=1))
dim(a, (-225, 334), (225, 334), "450", (0, 6)); dim(a, (-238, 47), (-238, 322), "275", (-9, 0), rotation=90)
dim(a, (25, 40), (225, 40), "pallet 200", (0, -7)); dim(a, (234, 86), (234, 184), "98", (9, 0), rotation=90)
tx(a, -100, 34, "FRONT (doors)", fontsize=10)
for i, (h, s) in enumerate([(lambda X, Y: O(a, X, Y, 8), "54 x M8, 50 apart (as now)"), (lambda X, Y: O(a, X, Y, 8, DK), "32 x Ø8 H7 dowel holes (as now)"), (lambda X, Y: (O(a, X, Y, 14), O(a, X, Y, 9, "#8a949e")), "8 hold-down screws (as now)")]): h(262, 300-i*18); tx(a, 274, 300-i*18, s, ha="left", fontsize=10)
tx(a, 256, 225, "Left alone, the plate still takes a\nkeyboard case: lift the pallets off.", ha="left", fontsize=10)
a.set_xlim(-255, 400); a.set_ylim(22, 346); a.set_title("1. From above", loc="left", weight="bold", fontsize=13)

# 2. from the front, cut through place A
R(b, -225, 25, -T, 0, STEEL); R(b, -225, -25, 0, PT, PAL); v0, v1 = -180, -70
R(b, v0, v1, PT, PT+VH-13, VISE); R(b, v0, v0+22, PT+VH-13, PT+VH-3, JAW); R(b, v1-22, v1, PT+VH-13, PT+VH-3, JAW); R(b, v0, v0+11, PT+VH-3, PT+VH, JAW); R(b, v1-11, v1, PT+VH-3, PT+VH, JAW)
R(b, v0-6, v0, PT+13, PT+23, DK)
for p, _ in PIN: R(b, -125+p-4, -125+p+4, -14, 10, DK, 5)
for p in (-75, 75): R(b, -125+p-6.5, -125+p+6.5, 6.5, 14.5, "#444", 5); R(b, -125+p-4, -125+p+4, -13.5, 6.5, "#777", 5)
for p in (-40, 40): R(b, -125+p-4.3, -125+p+4.3, 0, 5, RED, 6, lw=.6); R(b, -125+p-2.5, -125+p+2.5, 5, 22, RED, 6, lw=.6)
b.plot([-225, 25], [RAIL, RAIL], color=RED, lw=1.5, ls="--"); tx(b, -100, RAIL+6, "lowest the Z rail ends come", color=RED)
dim(b, (-50, PT+VH), (-50, RAIL), f"{RAIL-PT-VH} free", (20, 0)); dim(b, (34, 0), (34, PT+VH), f"{PT+VH}", (9, 0)); b.plot([-70, 36], [PT+VH]*2, color=DK, lw=.5)
dim(b, (-236, 0), (-236, PT), f"{PT}", (-9, 0)); dim(b, (-236, -T), (-236, 0), f"{T}", (-9, 0))
note(b, (-50, 9), (52, 26), "M8 x 20, pallet to plate"); note(b, (-75, -12), (52, 6), "Ø8 dowel, 25 long"); note(b, (-85, 3), (52, -14), "M5 from below (red),\npallet to vise")
b.set_xlim(-258, 150); b.set_ylim(-42, 124); b.set_title("2. From the front, cut through the vise's place", loc="left", weight="bold", fontsize=13)

# 3. the vise's pallet from below
R(c, -100, 100, -49, 49, PAL, 1, lw=1.4); R(c, -55, 55, -27, 27, "none", 2, ls="--")
for p, q in BOLT: O(c, p, q, 9)
for p, q in PIN: O(c, p, q, 8, DK)
for p, q in VS: O(c, p, q, 10, "#f2c9c6"); O(c, p, q, 5.5, RED)
for p, q in VP: O(c, p, q, 10, "white", 3, ls=":")
dim(c, (-75, 58), (75, 58), "150", (0, 5)); dim(c, (-40, 34), (40, 34), "80", (0, 5)); dim(c, (-36, -34), (36, -34), "72", (0, -5)); dim(c, (-50, -58), (50, -58), "100", (0, -5))
dim(c, (86, -25), (86, 25), "50", (7, 0), rotation=90); dim(c, (20, -20.5), (20, 20.5), "41", (6, 0), rotation=90)
for i, (f, s) in enumerate([("white", "4 x Ø9, pallet to plate"), (DK, "2 x Ø8 dowels, pressed in"), (RED, "4 x M5 into the vise"), ("none", "2 x Ø10 pins to line up the vise, if its holes allow")]): O(c, -96, -74-i*11, 7, f, ls=":" if f == "none" else "-"); tx(c, -89, -74-i*11, s, ha="left", fontsize=10)
c.set_xlim(-112, 112); c.set_ylim(-114, 72); c.set_title("3. The vise's pallet, from below", loc="left", weight="bold", fontsize=13)
for ax in (a, b, c): ax.set_aspect("equal"); ax.axis("off")
fig.suptitle("Type 0 v7: steel fixture plate with pallets (sketch, mm, nothing decided or ordered)", fontsize=16, weight="bold", y=.965)
fig.savefig(OUT, dpi=110, bbox_inches="tight", facecolor="white"); print(OUT)
