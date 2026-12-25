"""Sketch: two brass plates for the Type 0 with no shared information (25 Dec 2026, proposal): an oval works plate
(maker, number, year, place) and a data plate (model and figures). Writes docs/sketches/v6-nameplates.png.
Also checks cutter reach in the milled background and how thin the raised brass gets."""
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, PathPatch
from matplotlib.textpath import TextPath
from matplotlib.transforms import Affine2D
from scipy import ndimage as ndi

MAKER, PLACE = "TRIPLE DIP SYSTEMS", "SWANSEA"
ROWS = [("TRAVEL mm", "X 450  Y 450  Z 220"), ("SPINDLE", "2.2 kW  24 000 rpm"), ("TAPER", "ISO 20"),
        ("CONTROL", "LinuxCNC"), ("SUPPLY", "230 V  50 Hz")]
BRASS, DARK = "#c9a24b", "#1d1d1b"
BOLD = FontProperties(fname="C:/Windows/Fonts/framd.ttf")      # Franklin Gothic Medium
SERIF = FontProperties(fname="C:/Windows/Fonts/timesbd.ttf")


def glyphs(s, cap, fp):
    """Path of s with capital height cap (mm), origin at the left of the baseline, and its width."""
    ref = TextPath((0, 0), "H", size=100, prop=fp).get_extents().height
    tp = TextPath((0, 0), s, size=100 * cap / ref, prop=fp)
    return tp, tp.get_extents()


def line(ax, s, x, y, cap, fp, col, ha="center"):
    tp, e = glyphs(s, cap, fp)
    dx = {"center": x - (e.x0 + e.x1) / 2, "left": x - e.x0, "right": x - e.x1}[ha]
    ax.add_patch(PathPatch(tp.transformed(Affine2D().translate(dx, y - cap / 2)), fc=col, ec="none"))


def arc(ax, s, a, b, cap, fp, col, gap, top=True):
    """Letters set along the ellipse a x b (mid-height of the letters), centred at the top or bottom."""
    t = np.linspace(0, math.pi, 4000)
    px, py = -a * np.cos(t), b * np.sin(t) * (1 if top else -1)
    d = np.concatenate([[0], np.cumsum(np.hypot(np.diff(px), np.diff(py)))])
    w = [cap * 0.45 if c == " " else glyphs(c, cap, fp)[1].width for c in s]
    pos = d[-1] / 2 - (sum(w) + gap * (len(s) - 1)) / 2
    for c, wi in zip(s, w):
        m = pos + wi / 2
        pos += wi + gap
        if c == " ":
            continue
        x, y = np.interp(m, d, px), np.interp(m, d, py)
        x2, y2 = np.interp(m + 0.1, d, px), np.interp(m + 0.1, d, py)
        tp, e = glyphs(c, cap, fp)
        tr = Affine2D().translate(-(e.x0 + e.x1) / 2, -cap / 2).rotate(math.atan2(y2 - y, x2 - x)).translate(x, y)
        ax.add_patch(PathPatch(tp.transformed(tr), fc=col, ec="none"))


def boss(ax, x, y, r, hole):
    ax.add_patch(Circle((x, y), r, fc=BRASS, ec="none"))
    ax.add_patch(Circle((x, y), hole / 2, fc="white", ec="none"))


def works(ax):
    for w, h, c in ((150, 75, BRASS), (144, 69, DARK)):
        ax.add_patch(Ellipse((0, 0), w, h, fc=c, ec="none"))
    arc(ax, MAKER, 61, 26, 6.6, SERIF, BRASS, 1.1)
    arc(ax, PLACE, 61, 26, 7, SERIF, BRASS, 1.9, top=False)
    line(ax, "No. 001", 0, 5.5, 13, SERIF, BRASS)
    line(ax, "2027", 0, -10, 8.5, SERIF, BRASS)
    for x in (-62, 62):
        boss(ax, x, 0, 5, 4.2)


def data(ax):
    for w, h, r, c in ((130, 75, 4, BRASS), (126, 71, 2.5, DARK)):
        ax.add_patch(FancyBboxPatch((-w / 2 + r, -h / 2 + r), w - 2 * r, h - 2 * r, boxstyle=f"round,pad={r}", fc=c, ec="none"))
    line(ax, "TYPE 0", 0, 25.5, 11, BOLD, BRASS)
    for i, (lab, val) in enumerate(ROWS):                   # raised label, raised box, engraved value
        y = 13 - 9.6 * i
        line(ax, lab, -50, y, 3.8, BOLD, BRASS, "left")
        ax.add_patch(plt.Rectangle((-13, y - 3.6), 63, 7.2, fc=BRASS, ec="none"))
        line(ax, val, -10.5, y, 3.8, BOLD, DARK, "left")
    for x in (-58, 58):
        for y in (-30.5, 30.5):
            boss(ax, x, y, 4, 3.4)


def fields(draw):
    fig = plt.figure(figsize=(180 / 25.4, 90 / 25.4), dpi=508)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(-90, 90); ax.set_ylim(-45, 45); ax.axis("off")
    draw(ax); fig.canvas.draw()
    im = np.asarray(fig.canvas.buffer_rgba())[:, :, :3].astype(int)
    plt.close(fig)
    return im.sum(2) < 200, abs(im - [201, 162, 75]).sum(2) < 120


def opened(m, d):
    """Part of m that a disc of diameter d mm covers from inside (0.05 mm pixels)."""
    core = ndi.distance_transform_edt(m) >= d / 2 / 0.05
    return m & (ndi.distance_transform_edt(~core) <= d / 2 / 0.05)


if __name__ == "__main__":
    fig, axs = plt.subplots(1, 2, figsize=(17, 4.8), facecolor="white", width_ratios=(156, 136))
    for ax, draw, name, half in ((axs[0], works, "works plate 150 x 75", 78), (axs[1], data, "data plate 130 x 75", 68)):
        dark, brass = fields(draw)
        lab, n = ndi.label(dark)
        field = lab == 1 + np.argmax(ndi.sum(dark, lab, range(1, n + 1)))
        print(name)
        for d in (1.0, 0.5):
            print(f"  {d} mm cutter reaches {100 * opened(field, d).sum() / field.sum():.1f}% of the open background, "
                  f"{100 * opened(dark, d).sum() / dark.sum():.1f}% of all dark areas")
        print(f"  raised brass thinner than 0.5 mm: {100 * (brass & ~opened(brass, 0.5)).sum() / brass.sum():.1f}%")
        ax.set_xlim(-half, half); ax.set_ylim(-40, 40); ax.set_aspect("equal"); ax.axis("off")
        draw(ax)
    fig.tight_layout()
    fig.savefig("docs/sketches/v6-nameplates.png", dpi=110)
