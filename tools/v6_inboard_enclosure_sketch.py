"""True-scale 3-view sketch comparing the compact inboard gantry-slot enclosure
(~690 W x 910 D x 820 H) against the full-over-machine D-401 enclosure (1080 W x 950 D x 820 H)
on Type_0_v6.

Run: $env:PYTHONUTF8=1; python tools/v6_inboard_enclosure_sketch.py
Outputs: docs/sketches/v6_inboard_enclosure.png and .svg
"""
import pathlib
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT = pathlib.Path(__file__).resolve().parent.parent / "docs" / "sketches"
OUT.mkdir(parents=True, exist_ok=True)


def add_rect(ax, x0, y0, x1, y1, fc="none", ec="#222", lw=1.0, ls="-", alpha=1.0, hatch=None, zorder=2):
    r = patches.Rectangle(
        (x0, y0), x1 - x0, y1 - y0,
        facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls,
        alpha=alpha, hatch=hatch, zorder=zorder
    )
    ax.add_patch(r)
    return r


def dim_h(ax, x0, x1, y, label, color="#1f4e79", off=14, fs=8):
    ax.annotate("", xy=(x0, y), xytext=(x1, y),
                arrowprops=dict(arrowstyle="<->", color=color, lw=1.0), zorder=10)
    ax.text((x0 + x1) / 2, y + off, label, ha="center", va="bottom" if off >= 0 else "top",
            fontsize=fs, color=color, fontweight="bold", zorder=10)


def dim_v(ax, x, y0, y1, label, color="#1f4e79", off=14, fs=8):
    ax.annotate("", xy=(x, y0), xytext=(x, y1),
                arrowprops=dict(arrowstyle="<->", color=color, lw=1.0), zorder=10)
    ax.text(x + off, (y0 + y1) / 2, label, ha="left" if off >= 0 else "right", va="center",
            fontsize=fs, color=color, fontweight="bold", rotation=90, zorder=10)


def build():
    fig, axes = plt.subplots(1, 3, figsize=(17.5, 6.4), dpi=160)
    fig.patch.set_facecolor("#ffffff")
    fig.suptitle(
        "Type_0_v6: Compact Inboard Tall-Splash + Gantry-Slot Enclosure (~690 W × 910 D × 820 H) vs Full D-401 (1080 W × 950 D)",
        fontsize=12.5, fontweight="bold", y=0.98
    )

    # =========================================================================
    # 1. FRONT VIEW (X - Z)
    # =========================================================================
    ax = axes[0]
    ax.set_title("1. Front View (X–Z)", fontsize=10.5, fontweight="bold", pad=8)
    ax.set_aspect("equal")
    ax.set_xlim(-560, 760)
    ax.set_ylim(-20, 990)
    ax.set_xlabel("X (mm)")
    ax.set_ylabel("Z (mm)")
    ax.grid(True, linestyle=":", alpha=0.35)

    # Bench top (Z = 38..74, X = -470..+750)
    add_rect(ax, -470, 38, 750, 74, fc="#d9c3a3", ec="#5c4628", lw=1.0)
    # Steel bottom plate (Z = 74..80, X = -405..+405)
    add_rect(ax, -405, 74, 405, 80, fc="#555", ec="#222", lw=0.8)
    # EG Base (X = -325..+325, Z = 80..122, plinths to 140)
    add_rect(ax, -325, 80, 325, 122, fc="#b5b5b0", ec="#444", lw=0.9)
    add_rect(ax, -225, 122, 225, 140, fc="#a0a09a", ec="#444", lw=0.8)
    # Fixture plate (X = -225..+225, Z = 140..165)
    add_rect(ax, -225, 140, 225, 165, fc="#8ea8c3", ec="#2c4a6b", lw=0.9)

    # YFrame tubes OUTSIDE in the dry (X = ±325..±405, Z = 80..200)
    add_rect(ax, -405, 80, -325, 200, fc="#7a7a7a", ec="#222", lw=1.0)
    add_rect(ax, 325, 80, 405, 200, fc="#7a7a7a", ec="#222", lw=1.0)
    # YRollers (Z = 230..310) & Braces (310..385) OUTSIDE
    add_rect(ax, -405, 230, -325, 310, fc="#9e4b3c", ec="#222", lw=0.9)
    add_rect(ax, 325, 230, 405, 310, fc="#9e4b3c", ec="#222", lw=0.9)

    # XGantry 120x120 beam crossing X = ±325 (Z = 310..430, X = -405..+405)
    add_rect(ax, -405, 310, 405, 430, fc="#606870", ec="#111", lw=1.0, alpha=0.85)
    # X HM12-60 + Inline 24HS40 motor OUTSIDE (+X = +319..+556, Z = 351..515)
    add_rect(ax, 319, 351, 556, 515, fc="#3b3b3b", ec="#111", lw=1.0)
    ax.text(465, 535, "X motor\n(DRY)", ha="center", va="bottom", fontsize=7.5, color="#222", fontweight="bold")

    # XRoller + Z axis + JGL-80 spindle INSIDE (X = ±310 max)
    add_rect(ax, -160, 274, -10, 540, fc="#4b6b8a", ec="#1c354d", lw=0.9, alpha=0.75)
    add_rect(ax, -125, 463, -45, 750, fc="#707880", ec="#222", lw=0.9)
    add_rect(ax, -145, 463, -25, 488, fc="#2e75b6", ec="#111", lw=0.8)  # KSS ring
    add_rect(ax, -110, 750, -60, 825, fc="#333", ec="#111", lw=0.8)     # Z 24HS34 motor

    # OLD D-401 full enclosure outline (dashed red: X = -470..+610, Z = 74..894)
    add_rect(ax, -470, 74, 610, 894, fc="none", ec="#c0392b", lw=1.4, ls="--", zorder=5)
    ax.text(605, 898, "Old D-401 (1080 W)", ha="right", va="bottom", fontsize=7.5, color="#c0392b")

    # NEW Inboard enclosure (X = -345..+345 = 690 W, Z = 74..894)
    # Lower solid 6mm PC splash walls (Z = 110..305, X = ±319..±325) + upper 2020/PC walls (Z = 515..894)
    add_rect(ax, -325, 110, -319, 305, fc="#5dade2", ec="#1b4f72", lw=1.2, zorder=6)
    add_rect(ax, 319, 110, 325, 305, fc="#5dade2", ec="#1b4f72", lw=1.2, zorder=6)
    add_rect(ax, -345, 515, -319, 894, fc="#aed6f1", ec="#1b4f72", lw=1.2, alpha=0.7, zorder=6)
    add_rect(ax, 319, 515, 345, 894, fc="#aed6f1", ec="#1b4f72", lw=1.2, alpha=0.7, zorder=6)
    # Opaque roof (Z = 874..894)
    add_rect(ax, -345, 874, 345, 894, fc="#5d6d7e", ec="#1b4f72", lw=1.2, zorder=6)

    # Gantry pass-through slots with strip-brush / EPDM curtain (Z = 305..515 at X = ±325)
    add_rect(ax, -335, 305, -315, 515, fc="#f9e79f", ec="#b7950b", lw=1.2, hatch="////", alpha=0.85, zorder=7)
    add_rect(ax, 315, 305, 335, 515, fc="#f9e79f", ec="#b7950b", lw=1.2, hatch="////", alpha=0.85, zorder=7)

    dim_h(ax, -345, 345, 930, "NEW 690 W (-390 mm)", color="#1b4f72", off=8, fs=8.5)
    dim_v(ax, -445, 305, 515, "Slot 210", color="#9a7d0a", off=-26, fs=7.5)
    ax.text(-365, 140, "Y\nDRY", ha="center", va="center", fontsize=7, color="#fff", fontweight="bold")
    ax.text(365, 140, "Y\nDRY", ha="center", va="center", fontsize=7, color="#fff", fontweight="bold")

    # =========================================================================
    # 2. SIDE VIEW (Y - Z, looking from +X, front on left)
    # =========================================================================
    ax = axes[1]
    ax.set_title("2. Side View (Y–Z, Front on Left)", fontsize=10.5, fontweight="bold", pad=8)
    ax.set_aspect("equal")
    ax.set_xlim(-430, 880)
    ax.set_ylim(-20, 990)
    ax.set_xlabel("Y (mm)")
    ax.set_ylabel("Z (mm)")
    ax.grid(True, linestyle=":", alpha=0.35)

    # Bench top (Y = -390..+830, Z = 38..74)
    add_rect(ax, -390, 38, 830, 74, fc="#d9c3a3", ec="#5c4628", lw=1.0)
    # EG Base (Y = 0..708.8, Z = 80..122 -> 110)
    add_rect(ax, 0, 80, 709, 122, fc="#b5b5b0", ec="#444", lw=0.9)
    # Fixture plate (Y = 45..325, Z = 140..165)
    add_rect(ax, 45, 140, 325, 165, fc="#8ea8c3", ec="#2c4a6b", lw=0.9)
    # ATC parked (Y = 497..633, Z = 164..258)
    add_rect(ax, 497, 164, 633, 258, fc="#888", ec="#333", lw=0.8)

    # New Inboard Enclosure side wall (Y = -100..+810 = 910 D, Z = 74..894)
    # Solid lower tall splash wall (Z = 74..305)
    add_rect(ax, -100, 74, 810, 305, fc="#aed6f1", ec="#1b4f72", lw=1.2, alpha=0.45)
    # Solid upper side panel (Z = 515..874)
    add_rect(ax, -100, 515, 810, 874, fc="#aed6f1", ec="#1b4f72", lw=1.2, alpha=0.45)
    # Front & rear 2020 corner posts (solid full height, front Y=-100..-80, rear Y=790..810)
    add_rect(ax, -100, 74, -80, 894, fc="#5d6d7e", ec="#1b4f72", lw=1.0)
    add_rect(ax, 790, 74, 810, 894, fc="#5d6d7e", ec="#1b4f72", lw=1.0)
    # Opaque roof (Z = 874..894)
    add_rect(ax, -100, 874, 810, 894, fc="#5d6d7e", ec="#1b4f72", lw=1.2)

    # Gantry-travel window along Y (Y = -20..+720, Z = 305..515) with strip-brush / EPDM curtain
    add_rect(ax, -20, 305, 720, 515, fc="#f9e79f", ec="#b7950b", lw=1.4, hatch="////", alpha=0.75, zorder=4)
    ax.text(350, 410, "Gantry-Travel Window (Z = 305..515)\nStrip Brush or Slitted EPDM Curtain\n(140 mm above fixture plate)",
            ha="center", va="center", fontsize=8, color="#7d6608", fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.3", fc="#fffdf0", ec="#b7950b", alpha=0.92), zorder=8)

    # Gantry beam section passing through window (at parked rear Y = 555..675, Z = 310..430)
    add_rect(ax, 555, 310, 675, 430, fc="#606870", ec="#111", lw=1.1, zorder=6)
    ax.text(615, 370, "XGantry\n120×120", ha="center", va="center", fontsize=7, color="#fff", fontweight="bold", zorder=7)

    # Spindle top envelope
    add_rect(ax, 420, 463, 500, 825, fc="#707880", ec="#222", lw=0.8, alpha=0.65, zorder=3)

    dim_h(ax, -100, 810, 930, "910 D (rear chain enclosed)", color="#1b4f72", off=8, fs=8.5)
    dim_v(ax, -145, 74, 305, "Splash 231", color="#1b4f72", off=-24, fs=7.5)
    dim_v(ax, -145, 305, 515, "Window 210", color="#9a7d0a", off=-24, fs=7.5)
    dim_v(ax, -145, 515, 894, "Upper 379", color="#1b4f72", off=-24, fs=7.5)
    ax.text(-245, 95, "Front\nworkbench\nledge", ha="center", va="bottom", fontsize=7.5, color="#5c4628")

    # =========================================================================
    # 3. TOP PLAN VIEW (X - Y on 1220 x 1220 bench)
    # =========================================================================
    ax = axes[2]
    ax.set_title("3. Top Plan View (X–Y on 1220×1220 Bench)", fontsize=10.5, fontweight="bold", pad=8)
    ax.set_aspect("equal")
    ax.set_xlim(-530, 810)
    ax.set_ylim(-450, 910)
    ax.set_xlabel("X (mm)")
    ax.set_ylabel("Y (mm)")
    ax.grid(True, linestyle=":", alpha=0.35)

    # 1220 x 1220 Bench top (X = -470..+750, Y = -390..+830)
    add_rect(ax, -470, -390, 750, 830, fc="#efe3cf", ec="#5c4628", lw=1.2)
    # Steel bottom plate & YFrames
    add_rect(ax, -405, 0, -325, 709, fc="#7a7a7a", ec="#222", lw=0.9)
    add_rect(ax, 325, 0, 405, 709, fc="#7a7a7a", ec="#222", lw=0.9)
    # EG base & fixture plate
    add_rect(ax, -325, 0, 325, 709, fc="#d0d0cb", ec="#555", lw=0.8)
    add_rect(ax, -225, 45, 225, 325, fc="#8ea8c3", ec="#2c4a6b", lw=0.9)
    ax.text(0, 185, "Fixture\n450×280", ha="center", va="center", fontsize=7.5, color="#152b42", fontweight="bold")
    # Drain (0, 660)
    ax.add_patch(patches.Circle((0, 660), 25, fc="#2c3e50", ec="#111", lw=0.9, zorder=5))
    ax.text(0, 615, "Ø50 drain", ha="center", va="top", fontsize=7, color="#2c3e50")
    # XGantry + X motor (sticking out +X)
    add_rect(ax, -405, 555, 405, 675, fc="#606870", ec="#111", lw=0.9, alpha=0.85, zorder=4)
    add_rect(ax, 319, 585, 556, 646, fc="#3b3b3b", ec="#111", lw=0.9, zorder=5)
    # +X Y cable chain
    add_rect(ax, 410, 40, 505, 680, fc="#c0392b", ec="#78281f", lw=0.7, alpha=0.45, zorder=3)
    ax.text(458, 300, "+X Y chain\n(DRY)", ha="center", va="center", fontsize=6.8, color="#78281f", rotation=90)

    # OLD D-401 full enclosure (dashed red)
    add_rect(ax, -470, -120, 610, 830, fc="none", ec="#c0392b", lw=1.4, ls="--", zorder=6)
    ax.text(605, -130, "Old D-401 (1080×950)", ha="right", va="top", fontsize=7.5, color="#c0392b")

    # NEW Inboard enclosure (X = -345..+345, Y = -100..+810)
    add_rect(ax, -345, -100, 345, 810, fc="#5dade2", ec="#1b4f72", lw=1.8, alpha=0.22, zorder=7)
    add_rect(ax, -345, -100, 345, 810, fc="none", ec="#1b4f72", lw=1.8, zorder=7)
    ax.text(0, 450, "WET ENCLOSURE\n690 × 910", ha="center", va="center", fontsize=8.5, color="#154360", fontweight="bold", zorder=8)

    # Highlight freed bench space on the right!
    add_rect(ax, 560, -370, 740, 810, fc="#d4efdf", ec="#1e8449", lw=1.0, ls=":", alpha=0.65, zorder=2)
    ax.text(650, 220, "Free dry\nbench space\n(monitor /\ntools)", ha="center", va="center", fontsize=7.5, color="#145a32", fontweight="bold", zorder=3)

    dim_h(ax, -345, 345, 855, "690 W", color="#1b4f72", off=8, fs=8.5)
    dim_h(ax, 345, 750, -350, "405 mm open right", color="#1e8449", off=-14, fs=7.5)

    plt.tight_layout(rect=[0, 0, 1, 0.94])
    png = OUT / "v6_inboard_enclosure.png"
    svg = OUT / "v6_inboard_enclosure.svg"
    fig.savefig(png, dpi=160)
    fig.savefig(svg)
    plt.close(fig)
    print(f"Wrote {png} and {svg}")


if __name__ == "__main__":
    build()
