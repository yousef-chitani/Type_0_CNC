"""Sketch for the owner: the 8-seat pallet for headset top caps -> docs/v7c/cap_pallet_sketch.png.

    python -X utf8 tools/v7c_cap_pallet_sketch.py

ASSUMED until a blank is measured: cap 32 across, 5 thick, spigot 26 x 3 below, M6 screw head sunk 4 into the top. Change CAP to redraw and check again.
Screws and dowels as tools/v7c_pallets_sketch.py. Stops if a gap is too small."""
import math, pathlib, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
OUT = pathlib.Path(__file__).resolve().parents[1] / "docs/v7c/cap_pallet_sketch.png"
CAP = dict(od=32, t=5, sp=26, sh=3, sink=4); HEAD, HD, SCREW = 3.3, 10.5, 12        # button head M6 x 12
PW, PD, PT = 200, 98, 15; FIT, DEEP = .1, 3.3                                        # seat: wider and deeper than the spigot
SEAT = [(x, y) for y in (24, -24) for x in (-51, -17, 17, 51)]; BOLT = [(a, b) for a in (-75, 75) for b in (-25, 25)]; PIN = [(-50, 0), (50, 0)]; DATUM = (0, 0)
bad = []
def need(what, v, least):
    print(f"{what}: {v:.1f} (at least {least})")
    if v < least - 1e-6: bad.append(what)
h = [(p, CAP["sp"]+FIT) for p in SEAT] + [(p, 14) for p in BOLT] + [(p, 8) for p in PIN] + [(DATUM, 10)]
need("metal between holes", min(math.dist(p, q)-(d+e)/2 for i, (p, d) in enumerate(h) for q, e in h[i+1:]), 3)
need("metal to the pallet's edge", min(min(PW/2-abs(p[0]), PD/2-abs(p[1]))-d/2 for p, d in h), 3)
need("cap to cap", min(math.dist(p, q) for i, p in enumerate(SEAT) for q in SEAT[i+1:])-CAP["od"], 1)
need("cap to a pallet screw's hole", min(math.dist(p, q) for p in SEAT for q in BOLT)-CAP["od"]/2-7, .9)
need("width of the ring the cap rests on", (CAP["od"]-CAP["sp"]-FIT)/2, 2)
under = PT+CAP["t"]-CAP["sink"]; tip = under-SCREW
need("screw head below the cap's face", CAP["sink"]-HEAD, .5); need("screw tip above the steel plate", tip, 1); need("thread in the pallet", PT-DEEP-tip, 6)
if bad: sys.exit("FAIL: " + "; ".join(bad))

STEEL, PAL, CAPC, FILL, WOOD, DK, RED, BLU = "#aeb8c2", "#dfe7ee", "#d9b566", "#2563a8", "#f4e3b5", "#1f2a33", "#b8322a", "#2563a8"
fig = plt.figure(figsize=(16, 15.5)); g = fig.add_gridspec(3, 2, height_ratios=[.34, 1.25, .95], width_ratios=[1.15, 1], hspace=.13, wspace=.06)
s0, a, b, c = fig.add_subplot(g[0, :]), fig.add_subplot(g[1, :]), fig.add_subplot(g[2, 0]), fig.add_subplot(g[2, 1])
def R(q, x0, x1, y0, y1, fc, k=2, **o): q.add_patch(Rectangle((x0, y0), x1-x0, y1-y0, fc=fc, ec=o.pop("ec", DK), lw=o.pop("lw", 1), zorder=k, **o))
def O(q, x, y, d, fc="white", k=3, **o): q.add_patch(Circle((x, y), d/2, fc=fc, ec=o.pop("ec", DK), lw=o.pop("lw", 1), zorder=k, **o))
def tx(q, x, y, s, **o): o.setdefault("ha", "center"); o.setdefault("va", "center"); o.setdefault("fontsize", 11); q.text(x, y, s, zorder=12, color=o.pop("color", DK), **o)
def note(q, p, t, s, **o): q.annotate(s, p, t, fontsize=o.get("fs", 11), color=DK, ha=o.get("ha", "left"), va="center", zorder=12, arrowprops=dict(arrowstyle="-", color=DK, lw=.9))
def dim(q, p, t, s, off, **o): q.annotate("", p, t, arrowprops=dict(arrowstyle="<->", color=DK, lw=.9), zorder=11); tx(q, (p[0]+t[0])/2+off[0], (p[1]+t[1])/2+off[1], s, **o)

for k, (h1, h2, col) in enumerate([("1  Load", "8 caps, one M6\nscrew each", PAL), ("2  Engrave", "names and logos,\n0.2 to 0.5 deep (test)", PAL), ("3  Lift off, fill", "coloured epoxy; cures\noff the machine", WOOD), ("4  Put back, face", "same dowels, so same\nplace; one light cut", PAL), ("5  Unload", "and start the\nnext eight", PAL)]):
    x = k*20; R(s0, x, x+17, 0, 9, col, 2, lw=1.3); tx(s0, x+8.5, 6.8, h1, weight="bold", fontsize=13); tx(s0, x+8.5, 3, h2, fontsize=11.5)
    if k < 4: s0.annotate("", (x+19.8, 4.5), (x+17.2, 4.5), arrowprops=dict(arrowstyle="-|>", color=DK, lw=1.8))
tx(s0, 48.5, 11.4, "The caps stay screwed down from step 1 to step 5", weight="bold", fontsize=14); s0.set_xlim(-1, 98); s0.set_ylim(-1, 12.6)

R(a, -100, 100, -49, 49, PAL, 1, lw=1.8)
for p in BOLT: O(a, *p, 14); O(a, *p, 9, "#8a949e")
for p in PIN: O(a, *p, 8, "none", ls="--", lw=1.4)
O(a, *DATUM, 10, "white", lw=1.6, ec=BLU)
for i, (x, y) in enumerate(SEAT):
    if i % 4 < 2:
        O(a, x, y, CAP["od"], CAPC, 4); O(a, x, y, HD+1, "white", 5); O(a, x, y, HD, "#777", 6); O(a, x, y, 4, DK, 7)
        if i == 0: tx(a, x, y+10.6, "ALEX", fontsize=9.5, weight="bold", color=FILL)
        if i == 1: tx(a, x, y+10.6, "TYPE 0", fontsize=9.5, weight="bold", color=RED)
    else: O(a, x, y, CAP["od"], "none", 4, ls=":"); O(a, x, y, CAP["sp"], "#c3d3e0", 4); O(a, x, y, 6, "white", 5)
    tx(a, x, (44 if y > 0 else -44), str(i+1), fontsize=11, weight="bold", color="#55616d")
tx(a, -86, -44, "FRONT", fontsize=11, weight="bold")
dim(a, (-100, 61), (100, 61), "200", (0, 4)); dim(a, (-107, -49), (-107, 49), "98", (-4, 0), rotation=90)
dim(a, (-75, -56), (75, -56), "4 x M8 screws: 150 x 50 apart", (0, -4)); dim(a, (17, 52), (51, 52), "34", (0, 3.5)); dim(a, (107, -24), (107, 24), "48", (4, 0), rotation=90)
note(a, (4, 3), (118, 34), "blue: Ø10 reamed hole in the middle,\nthe touch probe finds zero here"); note(a, (54, 0), (118, 12), "dashed: 2 x Ø8 dowels underneath, 100 apart")
note(a, (63.5, -24), (118, -10), f"8 seats, Ø{CAP['sp']+FIT} x {DEEP} deep, M6 thread")
tx(a, 118, -34, "Seats numbered, front marked: the pallet also\nfits turned round, and then the names\nwould land on the wrong caps.", ha="left")
a.set_xlim(-116, 205); a.set_ylim(-65, 70); a.set_title("From above", loc="left", weight="bold", fontsize=14)

# one seat, close up
r, sr, t = CAP["od"]/2, CAP["sp"]/2, CAP["t"]; top = PT+t
R(b, -30, 30, -9, 0, STEEL, 1); R(b, -30, 30, 0, PT, PAL, 1); R(b, -sr-FIT/2, sr+FIT/2, PT-DEEP, PT, "white", 2)
R(b, -r, r, PT, top, CAPC, 3); R(b, -sr, sr, PT-CAP["sh"], PT, CAPC, 3, lw=0); b.plot([-sr, -sr, sr, sr], [PT, PT-CAP["sh"], PT-CAP["sh"], PT], color=DK, lw=1, zorder=4)
R(b, -HD/2-.5, HD/2+.5, under, top, "white", 5); R(b, -3.3, 3.3, PT-DEEP, under, "white", 5, lw=.6); R(b, -3.9, 3.9, 0, PT-DEEP, "#7f8c98", 5, hatch="////", lw=.8); R(b, -3, 3, 0, PT-DEEP, "white", 5, lw=.5)
R(b, -HD/2, HD/2, under, under+HEAD, "#555", 7); R(b, -3, 3, tip, under, "#777", 7)
for x in (-13, -10, 9, 12): R(b, x, x+1.6, top-.45, top, FILL, 6, lw=0)
note(b, (-12, top), (-29, 26.5), "engraving, filled with colour"); note(b, (3, under+HEAD), (8, 26.5), f"screw head {CAP['sink']-HEAD:.1f} below the face,\nso the facing cut misses it")
note(b, (14.6, PT), (32, 17.5), "cap rests on this ring"); note(b, (sr, PT-1.7), (32, 11.8), "spigot centres the cap"); note(b, (3.6, 6), (32, 6), "steel thread insert, M6:\nused on every job"); tx(b, -21, 6, "pallet,\naluminium 15"); tx(b, -19, -4.5, "steel plate")
b.set_xlim(-31, 58); b.set_ylim(-10, 30); b.set_title("One seat, cut through", loc="left", weight="bold", fontsize=14)

c.text(0, 1, "Making the pallet", fontsize=14, weight="bold", va="top", color=DK)
c.text(0, .90, "1.  Drill the 4 screw holes and 2 dowel holes; press the dowels in.\n2.  Bolt it to the steel plate and leave it there.\n3.  Skim the top (0.3), then cut and drill all 8 seats.\n     Done in place, all 8 caps sit level with the machine.\n4.  Tap by hand and fit the 8 steel inserts.", fontsize=12, va="top", linespacing=1.55, color=DK)
c.text(0, .43, "Measure one blank first (all assumed here)", fontsize=14, weight="bold", va="top", color=RED)
c.text(0, .33, f"•  across the top: {CAP['od']}  (bigger caps: 6 seats, not 8)\n•  thickness: {t}\n•  spigot underneath: Ø{CAP['sp']} x {CAP['sh']}\n•  how deep the screw head sits: {CAP['sink']}\nWax the pallet and screws, or the epoxy will glue them.", fontsize=12, va="top", linespacing=1.55, color=DK)
c.set_xlim(0, 1); c.set_ylim(0, 1)
for q in (s0, a, b, c): q.axis("off")
for q in (a, b): q.set_aspect("equal")
fig.suptitle("Pallet for 8 headset top caps (sketch, mm; cap sizes assumed)", fontsize=18, weight="bold", y=.935)
fig.savefig(OUT, dpi=100, bbox_inches="tight", facecolor="white"); print(OUT)
