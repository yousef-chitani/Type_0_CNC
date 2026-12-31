"""Sketch for the owner: how a 75 % keyboard is held on the v7 fixture plate, setup by setup -> docs/v7c/keyboard_sketch.png.

    python -X utf8 tools/v7c_keyboard_sketch.py

ASSUMED, no design exists: two-piece aluminium case 325 x 140, halves 18 high, key opening 305 x 120, M3 screws. Plate holes as in tools/v7c_pallets_sketch.py.
Case centre on the plate: X 0, Y 160. Stops if a hole misses the plate or a gap is too small."""
import math, pathlib, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle
OUT = pathlib.Path(__file__).resolve().parents[1] / "docs/v7c/keyboard_sketch.png"
CY = 160; CX2, CY2, H = 325/2, 70, 18; SX2, SY2, SH = 345/2, 80, 22; OX2, OY2 = 305/2, 60; FX2, FY2, FT = 215, 110, 15; T = 25; CUT = 6
M8 = [(x, y-CY) for x in range(-200, 201, 50) for y in range(60, 311, 50)]
HOLD = [(x, y-CY) for x in (-175, -75, 75, 175) for y in (85, 285)]
DOW = [(x, y-CY) for x in range(-175, 176, 50) for y in range(85, 286, 50) if (x, y-CY) not in HOLD]
CL = [(x, y) for x in (-100, 100) for y in (-100, 100)]; FB = [(x, y) for x in (-200, 0, 200) for y in (-100, 100)]; FD = [(-175, 25), (175, 25)]
TOPS = [(x, y) for x in (-157.5, -52.5, 52.5, 157.5) for y in (-65, 65)]; BOTS = [(x, y) for x in (-130, -45, 45, 130) for y in (-40, 40)]; PINS = [(-157.5, 0), (157.5, 0)]; CORE = [(x, y) for x in (-90, 90) for y in (-15, 15)]
bad = []
def need(what, v, least):
    print(f"{what}: {v:.1f} (at least {least})")
    if v < least - 1e-6: bad.append(what)
if not all(p in M8 for p in CL+FB) or not all(p in DOW for p in FD): bad.append("a screw or dowel misses the plate's holes")
h = [(p, 14) for p in FB] + [(p, 8) for p in FD] + [(p, 6.5) for p in TOPS+BOTS+CORE] + [(p, 4) for p in PINS]
need("fixture, metal between holes", min(math.dist(p, q)-(d+e)/2 for i, (p, d) in enumerate(h) for q, e in h[i+1:]), 3)
need("fixture, metal to the edge", min(min(FX2-abs(p[0]), FY2-abs(p[1]))-d/2 for p, d in h), 3)
need("cutter outside the case to a fixture screw head", min(100-CY2, 200-CX2)-CUT-7, 5)
need("clamps inside the plate at the front", CY-113-47, 0); need("clamp screw to the block", 100-SY2-4, 10); need("rim left for the clamps", min(SX2-CX2, SY2-CY2), 10)
need("fixture inside the plate, front and back", min(CY-FY2-47, 322-CY-FY2), 0); need("outline cut inside the 400 x 250 work area", min(200-CX2-CUT, CY-CY2-CUT-55, 305-CY-CY2-CUT), 0)
if bad: sys.exit("FAIL: " + "; ".join(bad))

STEEL, ALU, POC, FIX, WOOD, BRASS, DK, RED, BLU = "#aeb8c2", "#e8edf1", "#c3d3e0", "#93b59b", "#e6d3ae", "#d9b566", "#1f2a33", "#b8322a", "#2563a8"
fig = plt.figure(figsize=(17, 19)); g = fig.add_gridspec(3, 2, width_ratios=[1.5, 1], height_ratios=[1, 1, 1], hspace=.2, wspace=.05)
ax = [[fig.add_subplot(g[r, c]) for c in (0, 1)] for r in range(3)]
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

# setup 1
a = ax[0][0]; plate(a); R(a, -SX2, SX2, -SY2, SY2, ALU, 4, lw=1.4); B(a, CX2, CY2, "none", 5, ls="--"); R(a, -OX2, OX2, -OY2, OY2, POC, 5)
for x, y in CL: s = 1 if y > 0 else -1; R(a, x-12, x+12, min(s*72, s*113), max(s*72, s*113), "#5b7288", 7); O(a, x, y, 13, "white", 8); O(a, x, y, 6.5, DK, 9)
for p in TOPS: O(a, *p, 4, RED, 7, ec=RED)
for p in PINS: O(a, *p, 5, BLU, 7, ec=BLU)
tx(a, 0, 14, "Inside face up", weight="bold", fontsize=13); tx(a, 0, -8, "mill the pocket, drill and tap the M3 holes (red),\nream two pin holes (blue), cut the USB notch"); tx(a, 0, 88, "4 clamps, on the waste rim only", weight="bold", fontsize=10.5, bbox=dict(fc=STEEL, ec="none", pad=1))
dim(a, (-SX2, -122), (SX2, -122), "block 345 x 160 x 22", (0, -8))
title(a, "Setup 1: block clamped to the bare plate", "Once for each half. All pallets and the vise come off first.")
b = ax[0][1]; R(b, -113, 162, -T, 0, STEEL); R(b, -SY2, SY2, 0, SH, ALU); R(b, -OY2, OY2, 6, SH, "white", 3, ec=DK)
for s in (-1, 1): R(b, min(s*72, s*113), max(s*72, s*113), SH, SH+9, "#5b7288", 4); R(b, s*100-4, s*100+4, -14, SH+13, "#777", 5); R(b, s*100-7, s*100+7, SH+9, SH+17, "#444", 6); R(b, s*109-4, s*109+4, 0, SH, "#8a949e", 3)
for s in (-1, 1): R(b, s*65-1.5, s*65+1.5, 9, SH, RED, 5, ec=RED)
note(b, (75, SH+4), (62, 62), "clamp on the rim"); note(b, (-65, 16), (-60, 62), "M3 thread", ha="right"); tx(b, 0, 13, "pocket", fontsize=10); note(b, (0, 3), (0, -40), "do not cut through: steel below", ha="center")
title(b, "", "Seen from the side")

# setup 2
a = ax[1][0]; plate(a); fixture(a); B(a, CX2, CY2, ALU, 6, lw=1.8); R(a, -OX2, OX2, -OY2, OY2, "none", 7, ls="--", ec=DK)
for p in TOPS: O(a, *p, 5, "none", 8, ec=RED, lw=1.5)
for p in CORE: O(a, *p, 5, "none", 8, ec=RED, lw=1.5)
for p in PINS: O(a, *p, 5, "none", 8, ec=BLU, lw=1.6)
for p in FD: O(a, *p, 8, DK, 7)
tx(a, 0, 36, "Outside face up", weight="bold", fontsize=13); tx(a, 0, -38, "nothing on top: the outline, the edges and\nthe key opening are all cut in one go")
tx(a, 100, 88, "fixture 430 x 220 x 15", weight="bold", fontsize=10.5)
tx(a, 0, 0, "4 screws hold the middle piece,\nso it cannot fly out", fontsize=10.5); dim(a, (-CX2, -122), (CX2, -122), "case 325 x 140 (assumed)", (0, -8))
title(a, "Setup 2: turned over, on its own fixture", "Top half shown; the bottom half uses the same fixture, with its own screw holes.\nScrew it on at the bench, then drop both on 2 dowels and tighten 6 M8.")
b = ax[1][1]; R(b, -113, 162, -T, 0, STEEL); R(b, -FY2, FY2, 0, FT, FIX, 3); z = FT
R(b, -CY2, CY2, z, z+H, ALU, 4); R(b, -OY2, OY2, z, z+H-4, "white", 5); R(b, -22, 22, z, z+H-4, ALU, 6, lw=.8)
for s in (-1, 1):
    R(b, s*100-7, s*100+7, 6, 14, "#444", 5); R(b, s*100-4, s*100+4, -14, 6, "#777", 5); R(b, s*65-1.5, s*65+1.5, 4, z+10, RED, 7, ec=RED); R(b, s*65-3, s*65+3, 0, 4, RED, 7, ec=RED); R(b, s*15-1.5, s*15+1.5, 4, z+10, RED, 7, ec=RED); R(b, s*15-3, s*15+3, 0, 4, RED, 7, ec=RED)
R(b, 71, 77, z+1, z+44, BRASS, 6); tx(b, 84, z+38, "6 mm cutter goes\nall the way round", ha="left", fontsize=10.5)
note(b, (-65, 3), (-60, -40), "M3 from below, into the case's own threads", ha="center"); note(b, (100, 10), (128, 34), "M8"); note(b, (0, z+8), (-40, 62), "pads left in setup 1\nunder the middle piece", ha="center")
title(b, "", "Seen from the side")

# plate and weight
a = ax[2][0]; plate(a); fixture(a, WOOD); R(a, -152, 152, -59, 59, ALU, 6)
P = 19.05
for r in range(6):
    n = 16 if r < 5 else 10
    for k in range(n): x = (k-7.5)*P if r < 5 else (k-4.5)*P*1.55; R(a, x-7, x+7, (2.5-r)*P-7, (2.5-r)*P+7, WOOD, 7, lw=.6)
tx(a, 0, 84, "scrap board on the same 6 screws, sheet held by double-sided tape", weight="bold", fontsize=10.5); dim(a, (-152, -122), (152, -122), "switch plate about 304 x 118 x 1.5 (assumed; key layout only roughly drawn)", (0, -8))
title(a, "Switch plate: taped flat", "Cut the switch holes first and the outline last.")
b = ax[2][1]; R(b, -100, 100, -49, 49, "#dfe7ee", 3); R(b, -98, 98, -47, 47, WOOD, 4); R(b, -75, 75, -30, 30, BRASS, 5); tx(b, 0, 0, "brass weight\nabout 150 x 60", weight="bold"); tx(b, 0, -40, "taped to the flat-work pallet (place C)", fontsize=10.5)
dim(b, (-100, -58), (100, -58), "pallet 200 x 98", (0, -7)); b.set_xlim(-125, 170); b.set_ylim(-95, 95)
title(b, "Brass weight: on a pallet", "The only part small enough for one.")
for r in range(3):
    ax[r][0].set_xlim(-232, 232); ax[r][0].set_ylim(-136, 168)
    for q in ax[r]: q.set_aspect("equal"); q.axis("off")
for r in (0, 1): ax[r][1].set_xlim(-125, 170); ax[r][1].set_ylim(-60, 90)
fig.suptitle("Holding a 75 % keyboard on the Type 0 v7 (sketch, mm; case sizes assumed)", fontsize=18, weight="bold", y=.945)
fig.savefig(OUT, dpi=100, bbox_inches="tight", facecolor="white"); print(OUT)
