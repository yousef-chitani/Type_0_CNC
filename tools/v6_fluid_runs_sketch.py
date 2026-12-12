"""Plan-view sketch of the proposed coolant and air runs (D-451), from positions measured in Type_0_v6 v65."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

WATER, AIR = "#55bff0", "#ffffff"


def box(ax, x0, x1, y0, y1, label="", fc="#e6eaef", ls="-", fs=8.5, ty=None):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=fc, ec="#5c6675", ls=ls, lw=1))
    if label:
        ax.text((x0 + x1) / 2, ty if ty is not None else (y0 + y1) / 2, label, ha="center", va="center", fontsize=fs)


def run(ax, pts, colour, ls="-"):
    x, y = zip(*pts)
    ax.plot(x, y, color="#333333", lw=5.5, ls=ls, zorder=5, solid_capstyle="round")
    ax.plot(x, y, color=colour, lw=3.5, ls=ls, zorder=6, solid_capstyle="round")


def num(ax, x, y, n):
    ax.text(x, y, n, ha="center", va="center", fontsize=10, weight="bold", color="white", zorder=9,
            bbox=dict(boxstyle="circle", fc="#c0392b", ec="none"))


def main(out="docs/sketches/v6-fluid-runs.png"):
    fig, (a, b) = plt.subplots(1, 2, figsize=(17, 8.2))
    # on the bench
    box(a, -345, 345, -100, 810, fc="#f5f7f9")
    box(a, 345, 795, -100, 810, fc="#eef1f5")
    a.text(690, -70, "right-hand bay", ha="center", fontsize=9, color="#5c6675")
    a.text(-100, -70, "enclosure, seen from above", ha="center", fontsize=9, color="#5c6675")
    box(a, -400, 400, 516, 676, "gantry at home", "#dfe4ea", ty=655)
    box(a, -325, 325, 705, 712, fc="#9aa3ad")
    box(a, -222, -198, 344, 607, fc="#c7cdd4")
    box(a, 198, 222, 344, 607, fc="#c7cdd4")
    a.text(0, 372, "rack air cylinders", ha="center", fontsize=8.5)
    box(a, 405, 505, 32, 656, fc="#d5dbe2")
    a.text(455, 200, "Y cable chain", rotation=90, ha="center", va="center", fontsize=8.5)
    box(a, -300, 329, 677, 777, fc="none", ls="--")
    a.text(-60, 752, "X cable chain (above)", ha="center", fontsize=8.5)
    box(a, 430, 750, 741, 798, fc="#d5dbe2")
    a.text(670, 782, "air panel", ha="center", fontsize=8.5)
    a.add_patch(plt.Circle((-235, 441), 40, fc="#b9c2cc", ec="#5c6675", zorder=7))
    a.text(-235, 441, "spindle", ha="center", va="center", fontsize=8.5, zorder=8)
    run(a, [(545, 690), (480, 690), (480, 550), (395, 550), (395, 715), (300, 715), (-280, 715), (-280, 470)], WATER)
    run(a, [(590, 741), (590, 640), (440, 640), (440, 590), (370, 590), (370, 738), (-315, 738), (-315, 410), (-262, 410)], AIR)
    run(a, [(700, 770), (700, 690), (620, 690), (620, 728), (322, 728), (322, 722), (210, 722), (210, 602)], AIR, "--")
    run(a, [(210, 722), (-210, 722), (-210, 602)], AIR, "--")
    run(a, [(390, 850), (390, 770), (450, 770)], AIR)
    num(a, 545, 690, "1"), num(a, 390, 818, "2"), num(a, 322, 725, "3")
    a.set_title("On the bench", fontsize=12, weight="bold")
    # under the bench
    box(b, -425, 795, -170, 830, fc="#f3eee6")
    box(b, -339, 709, 148, 160, fc="#b08d57")
    b.text(170, 40, "dry half: PC and drawers", ha="center", fontsize=9)
    box(b, -100, 300, 160, 760, fc="#dfe4ea")
    b.text(100, 500, "coolant sump", ha="center", fontsize=9)
    box(b, 40, 170, 200, 320, "coolant\npump", "#b9c2cc")
    b.add_patch(plt.Circle((520, 560), 155, fc="#cfe6f3", ec="#5c6675"))
    b.text(520, 520, "spindle water\nbucket", ha="center", va="center", fontsize=9)
    run(b, [(105, 320), (105, 420), (340, 420), (340, 722), (545, 722), (545, 690)], WATER)
    run(b, [(500, 590), (500, 660), (545, 690)], WATER)
    run(b, [(570, 590), (570, 660), (545, 690)], WATER)
    num(b, 545, 690, "1")
    b.set_title("Under the bench", fontsize=12, weight="bold")
    for ax in (a, b):
        ax.set_xlim(-450, 820), ax.set_ylim(-190, 880), ax.set_aspect("equal"), ax.axis("off")
    fig.text(0.5, 0.045, "1  New hole in the bench top for the three hoses          "
             "2  Shop air comes in beside its shut-off valve          "
             "3  Rack cylinder air (dashed) through the side and rear wall, sealed",
             ha="center", fontsize=11)
    fig.text(0.5, 0.012, "Light blue: water and coolant.  White: air.  Routes are only indicative; nothing is in the model yet.",
             ha="center", fontsize=10, color="#5c6675")
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    fig.savefig(out, dpi=85)


if __name__ == "__main__":
    main()
