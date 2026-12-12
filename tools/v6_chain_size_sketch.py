"""Why the 25 x 38, R55 cable chain does not work for the X axis (sizes: docs/v6-cable-schedule.md)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Circle, Rectangle

HOSE, SPINDLE, AIR, OTHER, BAD = "#55bff0", "#d62728", "#ffffff", "#8b3fc7", "#c0392b"


def chain(ax, x, w_in, w_out, y=0):
    ax.add_patch(Rectangle((x - (w_out - w_in) / 2, y - 5), w_out, 35, fc="#555d66", ec="none"))
    ax.add_patch(Rectangle((x, y), w_in, 25, fc="#f5f7f9", ec="none"))


def ring(ax, x, y, d, colour, ec="#333333", ls="-"):
    ax.add_patch(Circle((x, y), d / 2, fc=colour, ec=ec, lw=1.4, ls=ls, zorder=5))


def dim(ax, x0, x1, y, text, colour="#333333"):
    ax.annotate("", (x0, y), (x1, y), arrowprops=dict(arrowstyle="<->", color=colour, lw=1.4))
    ax.text((x0 + x1) / 2, y - 1.5, text, ha="center", va="top", fontsize=10.5, color=colour)


def small(ax, x, y):
    for i in range(10):
        ring(ax, x + 3 + 6.2 * (i % 3), y + 3.2 + 6.2 * (i // 3), 6, AIR if i < 4 else OTHER)


def main(out="docs/sketches/v6-chain-too-small.png"):
    fig, (a, b) = plt.subplots(1, 2, figsize=(16, 8.6), gridspec_kw=dict(width_ratios=(1.25, 1)))
    # 1: cross-sections, same scale
    a.set_title("1. It is too narrow (cut through the X chain)", fontsize=13, weight="bold")
    chain(a, 0, 38, 54, 55)
    for i in range(3):
        ring(a, 7 + 14 * i, 62, 14, HOSE, BAD if i == 2 else "#333333")
    dim(a, 0, 38, 48, "38 inside")
    dim(a, 0, 42, 90, "", BAD)
    a.text(21, 92, "three hoses alone: 42", ha="center", fontsize=10.5, color=BAD)
    ring(a, 62, 64, 11, SPINDLE)
    small(a, 73, 57)
    a.text(78, 49, "no room left for the spindle\ncable and 10 small runs", ha="center", va="top", fontsize=10.5, color=BAD)
    a.text(-10, 67, "Planned\nchain", ha="right", va="center", fontsize=11.5, weight="bold")
    chain(a, 0, 77, 93, 0)
    for i in range(3):
        ring(a, 7.3 + 15 * i, 7.3, 14, HOSE)
    ring(a, 51, 5.8, 11, SPINDLE)
    a.add_patch(Rectangle((57, 0), 1, 25, fc="#555d66"))
    small(a, 58.2, 0)
    dim(a, 0, 77, -7, "77 inside, 93 outside: a tight fit in the 94 of space")
    a.text(-10, 12, "Bigger\nchain", ha="right", va="center", fontsize=11.5, weight="bold")
    for i, (c, t) in enumerate([(HOSE, "water or coolant hose, 14"), (SPINDLE, "spindle cable, 11"),
                                (AIR, "air tube, 6"), (OTHER, "motor and sensor cables, drawn at 6: real sizes not known yet")]):
        ring(a, -22 + 2, -21 - 6 * i, 4, c)
        a.text(-16, -21 - 6 * i, t, va="center", fontsize=10)
    a.set_xlim(-30, 102), a.set_ylim(-44, 98)
    # 2: bend radius
    b.set_title("2. It bends too tightly (chain seen from behind)", fontsize=13, weight="bold")
    for cy, r, col, name, note in ((245, 55, BAD, "Planned chain: bend radius 55", "tighter than the 65 that the spindle cable\nand the stiffer make of hose need"),
                                   (0, 75, "#2a9d3f", "Bigger chain: bend radius 75", "gentler than 65: good, but the moving\nend must sit about 42 higher")):
        b.add_patch(Arc((0, cy), 2 * r, 2 * r, theta1=90, theta2=270, lw=20, color="#9aa3ad"))
        b.plot([0, 190], [cy + r] * 2, lw=20, color="#9aa3ad", solid_capstyle="butt")
        b.plot([0, 190], [cy - r] * 2, lw=20, color="#9aa3ad", solid_capstyle="butt")
        b.add_patch(Arc((0, cy), 130, 130, theta1=90, theta2=270, lw=2, ls="--", color="#333333", zorder=6))
        b.annotate("", (-r, cy), (0, cy), arrowprops=dict(arrowstyle="->", color=col, lw=2), zorder=8)
        b.text(8, cy + 22, name, fontsize=11.5, weight="bold", va="center", color=col)
        b.text(8, cy - 12, note, fontsize=10.5, va="center")
    b.text(50, -118, "Dashed: the tightest bend they should make, 65", ha="center", fontsize=10.5)
    b.set_xlim(-100, 200), b.set_ylim(-135, 325)
    for ax in (a, b):
        ax.set_aspect("equal"), ax.axis("off")
    fig.text(0.5, 0.015, "Sizes in mm. Hose and spindle cable sizes are from makers' data sheets for the same type, not from the exact items in the parts list.",
             ha="center", fontsize=10, color="#5c6675")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(out, dpi=90)


if __name__ == "__main__":
    main()
