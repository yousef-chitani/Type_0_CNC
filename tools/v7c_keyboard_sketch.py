"""Sketch for the owner: how a 75 % keyboard is held on the v7 fixture plate, setup by setup -> docs/v7c/keyboard_sketch.png.

    python -X utf8 tools/v7c_keyboard_sketch.py

ASSUMED, no design exists: two-piece aluminium case 325 x 140, halves 18 high, key opening 305 x 120, M3 screws. Plate holes as in tools/v7c_pallets_sketch.py.
Each half: rough both sides, let it rest, finish both sides; the waste rim stays until the last load. Switch plate: laser cut, not milled.
Case centre on the plate: X 0, Y 160. Stops if a hole misses the plate or a gap is too small."""
import math, pathlib, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle
OUT = pathlib.Path(__file__).resolve().parents[1] / "docs/v7c/keyboard_sketch.png"
CY = 160; CX2, CY2, H = 325/2, 70, 18; SX2, SY2, SH = 345/2, 80, 22; OX2, OY2 = 305/2, 60; FX2, FY2, FT = 215, 110, 15; T = 25; CUT = 6; BX, BY, BT = 190, 90, 12; CT = 9; SCREW = 60   # scrap board, clamp thickness, clamp screw M8 x 60
M8 = [(x, y-CY) for x in range(-200, 201, 50) for y in range(60, 311, 50)]
HOLD = [(x, y-CY) for x in (-175, -75, 75, 175) for y in (85, 285)]
DOW = [(x, y-CY) for x in range(-175, 176, 50) for y in range(85, 286, 50) if (x, y-CY) not in HOLD]
CL = [(x, y) for x in (-100, 100) for y in (-100, 100)]; FB = [(x, y) for x in (-200, 0, 200) for y in (-100, 100)]; FD = [(-175, 25), (175, 25)]
TOPS = [(x, y) for x in (-157.5, -52.5, 52.5, 157.5) for y in (-65, 65)]; BOTS = [(x, y) for x in (-130, -45, 45, 130) for y in (-40, 40)]; PINS = [(-157.5, 0), (157.5, 0)]; CORE = [(x, y) for x in (-90, 90) for y in (-15, 15)]
NEXT = [(x, y) for x in (-142, -47, 47, 142) for y in (-50, 50)]   # example: screw holes of a later, smaller case in the same fixture
bad = []
def need(what, v, least):
    print(f"{what}: {v:.1f} (at least {least})")
    if v < least - 1e-6: bad.append(what)
if not all(p in M8 for p in CL+FB) or not all(p in DOW for p in FD): bad.append("a screw or dowel misses the plate's holes")
h = [(p, 14) for p in FB] + [(p, 8) for p in FD] + [(p, 6.5) for p in TOPS+BOTS+CORE+NEXT] + [(p, 4) for p in PINS]
need("fixture, metal between holes", min(math.dist(p, q)-(d+e)/2 for i, (p, d) in enumerate(h) for q, e in h[i+1:]), 3)
need("fixture, metal to the edge", min(min(FX2-abs(p[0]), FY2-abs(p[1]))-d/2 for p, d in h), 3)
need("cutter outside the case to a fixture screw head", min(100-CY2, 200-CX2)-CUT-7, 5)
need("clamps inside the plate at the front", CY-113-47, 0); need("clamp screw to the block", 100-SY2-4, 10); need("clamp screw to the scrap board", 100-BY-4, 3); need("clamp screw, thread in the plate", SCREW-CT-SH-BT, 12); need("clamp screw, short of the plate's underside", T-(SCREW-CT-SH-BT), 1)
need("rim left for the clamps", min(SX2-CX2, SY2-CY2), 10)
need("fixture inside the plate, front and back", min(CY-FY2-47, 322-CY-FY2), 0); need("outline cut inside the 400 x 250 work area", min(200-CX2-CUT, CY-CY2-CUT-55, 305-CY-CY2-CUT), 0)
if bad: sys.exit("FAIL: " + "; ".join(bad))

STEEL, ALU, POC, FIX, WOOD, BRASS, DK, RED, BLU = "#aeb8c2", "#e8edf1", "#c3d3e0", "#93b59b", "#e6d3ae", "#d9b566", "#1f2a33", "#b8322a", "#2563a8"
fig = plt.figure(figsize=(17, 21)); g = fig.add_gridspec(4, 2, width_ratios=[1.5, 1], height_ratios=[.36, 1, 1, .5], hspace=.2, wspace=.05)
top = fig.add_subplot(g[0, :]); ax = [[fig.add_subplot(g[r, c]) for c in (0, 1)] for r in (1, 2, 3)]
def R(a, x0, x1, y0, y1, fc, k=2, **o): a.add_patch(Rectangle((x0, y0), x1-x0, y1-y0, fc=fc, ec=o.pop("ec", DK), lw=o.pop("lw", 1), zorder=k, **o))
def B(a, w, d, fc, k, **o): a.add_patch(FancyBboxPatch((-w+8, -d+8), 2*w-16, 2*d-16, boxstyle="round,pad=8", fc=fc, ec=o.pop("ec", DK), lw=o.pop("lw", 1.3), zorder=k, **o))
def O(a, x, y, d, fc="white", k=3, **o): a.add_patch(Circle((x, y), d/2, fc=fc, ec=o.pop("ec", DK), lw=o.pop("lw", .8), zorder=k, **o))
def tx(a, x, y, s, **o): o.setdefault("ha", "center"); o.setdefault("va", "center"); o.setdefault("fontsize", 11); a.text(x, y, s, zorder=12, color=o.pop("color", DK), **o)
def note(a, p, q, s, **o): a.annotate(s, p, q, fontsize=10.5, color=DK, ha=o.get("ha", "left"), va="center", zorder=12, arrowprops=dict(arrowstyle="-", color=DK, lw=.8))
def dim(a, p, q, s, off, **o): a.annotate("", p, q, arrowprops=dict(arrowstyle="<->", color=DK, lw=.9), zorder=11); tx(a, (p[0]+q[0])/2+off[0], (p[1]+q[1])/2+off[1], s, fontsize=10.5, **o)
def plate(a):
    R(a, -225, 225, 47-CY, 322-CY, STEEL, 1, lw=1.5)
    for p in M8: O(a, *p, 8)
    for p in DOW: O(a, *p, 8, DK)
    for p in HOLD: O(a, *p, 14); O(a, *p, 9, "#8a949e")
def fixture(a, c=FIX):
    R(a, -FX2, FX2, -FY2, FY2, c, 4, lw=1.4)
    for p in FB: O(a, *p, 14, "white", 5); O(a, *p, 6.5, DK, 6)
def title(a, s, sub): a.text(0, 1.075 + .045*sub.count("\n"), s, transform=a.transAxes, fontsize=14, weight="bold", color=DK); a.text(0, 1.02, sub, transform=a.transAxes, fontsize=11, color=DK)

# the order
STEP = [("1  Rough the inside", "clamps, scrap board\nleave 0.5 everywhere", ALU), ("2  Rough the outside", "turn over, same clamps\nleave 0.5 and the rim", ALU), ("Unclamp, rest", "overnight: the metal\nbends now, not later", "#f4e3b5"), ("3  Finish the inside", "clamp lightly; pocket,\nthreads, pins, USB notch", ALU), ("4  Finish the outside", "on the fixture; face,\nedges, key opening", FIX)]
for k, (h1, h2, c) in enumerate(STEP):
    x = k*20; R(top, x, x+17, 0, 9, c, 2, lw=1.3); tx(top, x+8.5, 6.8, h1, weight="bold", fontsize=12.5); tx(top, x+8.5, 3, h2, fontsize=11)
    if k < 4: top.annotate("", (x+19.8, 4.5), (x+17.2, 4.5), arrowprops=dict(arrowstyle="-|>", color=DK, lw=1.8))
tx(top, 48.5, 11.6, "The order, for each half of the case (try the program and the fixture in MDF or plastic first)", weight="bold", fontsize=14); top.set_xlim(-1, 98); top.set_ylim(-1, 13)

# loads 1 to 3
a = ax[0][0]; plate(a); R(a, -BX, BX, -BY, BY, WOOD, 3, lw=1.2); R(a, -SX2, SX2, -SY2, SY2, ALU, 4, lw=1.4); B(a, CX2, CY2, "none", 5, ls="--"); R(a, -OX2, OX2, -OY2, OY2, POC, 5)
for x, y in CL: s = 1 if y > 0 else -1; R(a, x-12, x+12, min(s*72, s*113), max(s*72, s*113), "#5b7288", 7); O(a, x, y, 13, "white", 8); O(a, x, y, 6.5, DK, 9)
for p in TOPS: O(a, *p, 4, RED, 7, ec=RED)
for p in PINS: O(a, *p, 5, BLU, 7, ec=BLU)
tx(a, 0, 14, "Load 3 shown: inside face up", weight="bold", fontsize=13); tx(a, 0, -10, "M3 threads (red) and two reamed pin holes (blue)\nare made here, after the metal has rested")
note(a, (-184, -50), (-222, -124), "scrap board 380 x 180 x 12"); dim(a, (20, -122), (SX2, -122), "", (0, 0)); a.texts[-1].set_visible(False); a.texts[-2].set_visible(False); tx(a, 95, -125, "block 345 x 160 x 22", fontsize=10.5)
title(a, "Loads 1, 2 and 3: clamped by the waste rim", "All pallets and the vise come off first. The clamps never touch the case itself.")
b = ax[0][1]; R(b, -113, 162, -T, 0, STEEL); R(b, -BY, BY, 0, BT, WOOD, 2); z = BT; R(b, -SY2, SY2, z, z+SH, ALU); R(b, -OY2, OY2, z+6, z+SH, "white", 3, ec=DK)
for s in (-1, 1): R(b, min(s*72, s*113), max(s*72, s*113), z+SH, z+SH+CT, "#5b7288", 4); R(b, s*100-4, s*100+4, z+SH+CT-SCREW, z+SH+CT, "#777", 5); R(b, s*100-6.5, s*100+6.5, z+SH+CT, z+SH+CT+8, "#444", 6); R(b, s*109-4, s*109+4, 0, z+SH, "#8a949e", 3); R(b, s*65-1.5, s*65+1.5, z+9, z+SH, RED, 5, ec=RED)
note(b, (75, z+SH+4), (62, 74), "clamp on the rim"); note(b, (-65, z+18), (-60, 74), "M3 thread", ha="right"); tx(b, 0, z+13, "pocket", fontsize=10); note(b, (0, 6), (0, -40), "scrap board: a cut too deep hits this, not the steel", ha="center"); note(b, (104, 30), (122, 48), "M8 x 60")
title(b, "", "Seen from the side")

# load 4
a = ax[1][0]; plate(a); fixture(a); B(a, CX2, CY2, ALU, 6, lw=1.8); R(a, -OX2, OX2, -OY2, OY2, "none", 7, ls="--", ec=DK)
for p in TOPS+CORE: O(a, *p, 5, "none", 8, ec=RED, lw=1.5)
for p in NEXT: O(a, *p, 5, "none", 8, ec="#7b8794", lw=1.5)
for p in PINS: O(a, *p, 5, "none", 8, ec=BLU, lw=1.6)
for p in FD: O(a, *p, 8, DK, 7)
tx(a, 0, 33, "Outside face up, nothing on top", weight="bold", fontsize=13); tx(a, 0, 0, "4 screws hold the middle piece,\nso it cannot fly out", fontsize=10.5); tx(a, 0, -33, "grey: holes for the next design, drilled later in the same fixture", fontsize=10.5, color="#55616d")
tx(a, 0, 86, "one fixture for every case, aluminium 430 x 220 x 15", weight="bold", fontsize=10.5); dim(a, (-CX2, -122), (CX2, -122), "case 325 x 140 (assumed)", (0, -8))
title(a, "Load 4: on the fixture, held from below", "Top half shown; the bottom half has its own screw holes in the same fixture.\nScrew it on at the bench, then drop both on 2 dowels and tighten 6 M8.")
b = ax[1][1]; R(b, -113, 162, -T, 0, STEEL); R(b, -FY2, FY2, 0, FT, FIX, 3); z = FT
R(b, -CY2, CY2, z, z+H, ALU, 4); R(b, -OY2, OY2, z, z+H-4, "white", 5); R(b, -22, 22, z, z+H-4, ALU, 6, lw=.8)
for s in (-1, 1):
    R(b, s*100-6.5, s*100+6.5, 6, 14, "#444", 5); R(b, s*100-4, s*100+4, -14, 6, "#777", 5)
    for q in (65, 15): R(b, s*q-1.5, s*q+1.5, 4, z+10, RED, 7, ec=RED); R(b, s*q-3, s*q+3, 0, 4, RED, 7, ec=RED)
R(b, 71, 77, z+1, z+44, BRASS, 6); tx(b, 84, z+38, "6 mm cutter goes\nall the way round", ha="left", fontsize=10.5)
note(b, (-65, 3), (-40, -40), "M3 from below, into the case's own threads", ha="center"); note(b, (100, 10), (128, 34), "M8"); note(b, (0, z+8), (-40, 62), "pads left standing\nunder the middle piece", ha="center")
title(b, "", "Seen from the side")

# the other two parts
a = ax[2][0]; R(a, -100, 100, -49, 49, "#dfe7ee", 3); R(a, -98, 98, -47, 47, WOOD, 4); R(a, -75, 75, -30, 30, BRASS, 5); tx(a, 0, 0, "brass weight\nabout 150 x 60", weight="bold"); tx(a, 0, -39, "taped to the flat-work pallet", fontsize=10.5)
dim(a, (-100, -57), (100, -57), "pallet 200 x 98", (0, -8)); a.text(-232, 78, "Brass weight: on a pallet", fontsize=14, weight="bold", color=DK); a.text(-232, 64, "The only part small enough for one.", fontsize=11, color=DK)
b = ax[2][1]; R(b, -113, 162, -34, 34, ALU, 3)
P = 275/16.3
for r in range(4):
    for k in range(16): R(b, -109.5+k*P+1.5, -109.5+k*P+13.8, (1.5-r)*P-6.1, (1.5-r)*P+6.1, "white", 4, lw=.6)
b.text(-113, 60, "Switch plate: laser cut, not milled", fontsize=14, weight="bold", color=DK); b.text(-113, 46, "Bought in, so it needs no workholding (part of it drawn).", fontsize=11, color=DK)
top.axis("off")
for r in range(3):
    ax[r][0].set_xlim(-232, 232); ax[r][0].set_ylim(*((-136, 168) if r < 2 else (-72, 92)))
    for q in ax[r]: q.set_aspect("equal"); q.axis("off")
ax[0][1].set_xlim(-125, 170); ax[0][1].set_ylim(-60, 90); ax[1][1].set_xlim(-125, 170); ax[1][1].set_ylim(-60, 90); ax[2][1].set_xlim(-125, 170); ax[2][1].set_ylim(-50, 72)
fig.suptitle("Holding a 75 % keyboard on the Type 0 v7 (sketch, mm; case sizes assumed)", fontsize=18, weight="bold", y=.925)
fig.savefig(OUT, dpi=100, bbox_inches="tight", facecolor="white"); print(OUT)
