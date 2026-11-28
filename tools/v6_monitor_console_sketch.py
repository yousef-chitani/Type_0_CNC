"""True-scale 3-view sketch of the 27-inch vertical (portrait) monitor (15 mm bezel)
and lower Isolator / E-stop control panel mounted on an extended 2020 extrusion bay
in front of the bench-top electronics cabinet (Type_0_v6).

Run: $env:PYTHONUTF8=1; python tools/v6_monitor_console_sketch.py
Outputs: docs/sketches/v6_monitor_console.png and .svg
"""
import pathlib
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT = pathlib.Path(__file__).resolve().parent.parent / "docs" / "sketches"
OUT.mkdir(parents=True, exist_ok=True)


def add_rect(ax, x0, y0, x1, y1, fc="none", ec="#222", lw=1.0, ls="-", alpha=1.0, zorder=2):
    r = patches.Rectangle(
        (x0, y0), x1 - x0, y1 - y0,
        facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls, alpha=alpha, zorder=zorder
    )
    ax.add_patch(r)
    return r


def dim_h(ax, x0, x1, y, label, color="#1f4e79", off=12, fs=8):
    ax.annotate("", xy=(x0, y), xytext=(x1, y),
                arrowprops=dict(arrowstyle="<->", color=color, lw=1.0), zorder=12)
    ax.text((x0 + x1) / 2, y + off, label, ha="center", va="bottom" if off >= 0 else "top",
            fontsize=fs, color=color, fontweight="bold", zorder=12)


def dim_v(ax, x, y0, y1, label, color="#1f4e79", off=12, fs=8):
    ax.annotate("", xy=(x, y0), xytext=(x, y1),
                arrowprops=dict(arrowstyle="<->", color=color, lw=1.0), zorder=12)
    ax.text(x + off, (y0 + y1) / 2, label, ha="left" if off >= 0 else "right", va="center",
            fontsize=fs, color=color, fontweight="bold", rotation=90, zorder=12)


def build():
    fig, axes = plt.subplots(1, 3, figsize=(17.8, 6.5), dpi=160)
    fig.patch.set_facecolor("#ffffff")
    fig.suptitle(
        "Type_0_v6 HMI Console: 27\" Portrait Monitor (366×628, 15 mm Bezel) + Isolator & E-Stop Panel on Extended 2020 Frame",
        fontsize=12.5, fontweight="bold", y=0.98
    )

    # Monitor outer dims (27" 16:9 portrait = 336.2 x 597.7 active + 15 mm bezel all around):
    mw, mh, bz = 366.0, 628.0, 15.0
    mx0, mx1 = 415.0, 415.0 + mw   # +415 .. +781 (70 mm clear of enclosure right post +345, 14 mm inside bench +795)
    mz0, mz1 = 270.0, 270.0 + mh   # +270 .. +898 (top aligned with 2020 top rail Z=894)

    # =========================================================================
    # 1. FRONT VIEW (X - Z)
    # =========================================================================
    ax = axes[0]
    ax.set_title("1. Front View (X–Z)", fontsize=10.5, fontweight="bold", pad=8)
    ax.set_aspect("equal")
    ax.set_xlim(-480, 900)
    ax.set_ylim(-20, 1020)
    ax.set_xlabel("X (mm)")
    ax.set_ylabel("Z (mm)")
    ax.grid(True, linestyle=":", alpha=0.35)

    # Bench top (X = -425..+795, Z = 38..74)
    add_rect(ax, -425, 38, 795, 74, fc="#d9c3a3", ec="#5c4628", lw=1.1)
    # Inboard D-404 enclosure (X = -345..+345, Z = 74..894)
    add_rect(ax, -345, 74, 345, 894, fc="#eef2f5", ec="#2c3e50", lw=1.4, zorder=3)
    add_rect(ax, -325, 96, -2, 872, fc="#d6eaf8", ec="#5d6d7e", lw=0.9, alpha=0.65, zorder=4)
    add_rect(ax, 2, 96, 325, 872, fc="#d6eaf8", ec="#5d6d7e", lw=0.9, alpha=0.65, zorder=4)
    ax.text(0, 490, "Inboard Wet\nEnclosure\n690 × 820", ha="center", va="center", fontsize=8.5, color="#1b4f72", fontweight="bold", zorder=5)

    # Electronics cabinet behind monitor (dashed, X = +585..+785, Z = 104..604)
    add_rect(ax, 585, 104, 785, 604, fc="#bdc3c7", ec="#7f8c8d", lw=1.0, ls="--", alpha=0.45, zorder=2)

    # Extended 2020 extrusion frame (X = +345..+795)
    add_rect(ax, 345, 74, 795, 94, fc="#95a5a6", ec="#2c3e50", lw=1.0, zorder=5)     # Bottom rail ext
    add_rect(ax, 345, 874, 795, 894, fc="#95a5a6", ec="#2c3e50", lw=1.0, zorder=5)   # Top rail ext
    add_rect(ax, 345, 250, 775, 270, fc="#95a5a6", ec="#2c3e50", lw=1.0, zorder=5)   # Mid rail below monitor
    add_rect(ax, 775, 74, 795, 894, fc="#95a5a6", ec="#2c3e50", lw=1.0, zorder=5)    # Right outer post
    add_rect(ax, 588, 270, 608, 874, fc="#aab7b8", ec="#566573", lw=0.8, ls=":", zorder=4)  # VESA vertical spine behind monitor

    # 27" Portrait Monitor (366 x 628, 15 mm bezel)
    add_rect(ax, mx0, mz0, mx1, mz1, fc="#212f3d", ec="#111", lw=1.4, zorder=7)
    add_rect(ax, mx0 + bz, mz0 + bz, mx1 - bz, mz1 - bz, fc="#1f618d", ec="#154360", lw=0.9, alpha=0.88, zorder=8)
    ax.text((mx0 + mx1) / 2, (mz0 + mz1) / 2,
            "27\" Portrait\nMonitor\n\n366 × 628 mm\n(15 mm bezel)\n\nLinuxCNC\nQtDragon / Axis",
            ha="center", va="center", fontsize=8.5, color="#ffffff", fontweight="bold", zorder=9)

    # Lower Control Panel (X = +415..+775, Z = 94..250 -> 360 W x 156 H)
    add_rect(ax, 415, 94, 775, 250, fc="#34495e", ec="#111", lw=1.2, zorder=7)
    # 63A Isolator (left)
    add_rect(ax, 440, 138, 505, 203, fc="#f4d03f", ec="#111", lw=1.0, zorder=8)
    ax.add_patch(patches.Circle((472.5, 170.5), 18, fc="#c0392b", ec="#111", lw=0.9, zorder=9))
    ax.text(472.5, 114, "63A\nIsolator", ha="center", va="center", fontsize=6.8, color="#fff", fontweight="bold", zorder=9)
    # Red Mushroom E-Stop (centre-left)
    add_rect(ax, 535, 145, 585, 195, fc="#f7dc6f", ec="#111", lw=0.9, zorder=8)
    ax.add_patch(patches.Circle((560, 170), 20, fc="#e74c3c", ec="#111", lw=1.0, zorder=9))
    ax.text(560, 114, "E-Stop", ha="center", va="center", fontsize=7, color="#fff", fontweight="bold", zorder=9)
    # Green Reset + Red Stop
    ax.add_patch(patches.Circle((625, 185), 11, fc="#27ae60", ec="#111", lw=0.9, zorder=9))
    ax.add_patch(patches.Circle((625, 148), 11, fc="#e74c3c", ec="#111", lw=0.9, zorder=9))
    ax.text(625, 114, "Reset/\nStop", ha="center", va="center", fontsize=6.5, color="#fff", zorder=9)
    # HY VFD remote panel (right)
    add_rect(ax, 675, 130, 735, 210, fc="#1c2833", ec="#aab7b8", lw=0.9, zorder=8)
    add_rect(ax, 685, 182, 725, 200, fc="#922b21", ec="#555", lw=0.6, zorder=9)
    ax.text(705, 114, "VFD", ha="center", va="center", fontsize=6.8, color="#fff", zorder=9)

    dim_h(ax, 345, 795, 945, "2020 ext. +450", color="#1b4f72", off=8, fs=8)
    dim_h(ax, mx0, mx1, 912, "366 W", color="#154360", off=4, fs=7.5)
    dim_v(ax, 825, mz0, mz1, "628 H", color="#154360", off=12, fs=8)
    dim_v(ax, 825, 94, 250, "156", color="#78281f", off=12, fs=7.5)

    # =========================================================================
    # 2. SIDE VIEW (Y - Z, looking from +X, front on left)
    # =========================================================================
    ax = axes[1]
    ax.set_title("2. Right-Side View (Y–Z, Front on Left)", fontsize=10.5, fontweight="bold", pad=8)
    ax.set_aspect("equal")
    ax.set_xlim(-430, 880)
    ax.set_ylim(-20, 1020)
    ax.set_xlabel("Y (mm)")
    ax.set_ylabel("Z (mm)")
    ax.grid(True, linestyle=":", alpha=0.35)

    # Bench top (Y = -390..+830, Z = 38..74)
    add_rect(ax, -390, 38, 830, 74, fc="#d9c3a3", ec="#5c4628", lw=1.1)
    # Enclosure silhouette behind (dashed)
    add_rect(ax, -100, 74, 810, 894, fc="none", ec="#95a5a6", lw=1.0, ls="--", zorder=2)

    # Right outer 2020 post (Y = -100..-80, Z = 74..894)
    add_rect(ax, -100, 74, -80, 894, fc="#95a5a6", ec="#2c3e50", lw=1.1, zorder=5)
    # 27" Portrait monitor on front of 2020 frame (Y = -145..-100, Z = 270..898)
    add_rect(ax, -145, mz0, -100, mz1, fc="#212f3d", ec="#111", lw=1.2, zorder=7)
    # Lower control panel + rear enclosure box (Y = -110..-40, Z = 94..250)
    add_rect(ax, -105, 94, -35, 250, fc="#34495e", ec="#111", lw=1.1, zorder=7)
    add_rect(ax, -135, 152, -105, 188, fc="#e74c3c", ec="#111", lw=0.9, zorder=8)  # E-stop mushroom
    ax.text(-250, 560, "27\" Portrait\nMonitor\n(Y = -145..-100)", ha="center", va="center", fontsize=7.5, color="#154360", fontweight="bold")
    ax.text(-250, 170, "Isolator +\nE-Stop Panel", ha="center", va="center", fontsize=7.5, color="#78281f", fontweight="bold")
    ax.text(-265, 88, "Keyboard /\nMouse ledge\n(245 mm)", ha="center", va="bottom", fontsize=7, color="#5c4628")

    # Inline X motor sweep at Y_min (Y = +135..+196, Z = 351..515) — dashed orange!
    add_rect(ax, 135, 351, 196, 515, fc="#f5cba7", ec="#d35400", lw=1.1, ls="--", alpha=0.8, zorder=4)
    ax.text(165, 525, "X motor\n@ Y_min", ha="center", va="bottom", fontsize=7, color="#a04000", fontweight="bold")

    # Electronics Stack v3 cabinet on 30 mm battens (Y = +180..+680, Z = 104..604)
    add_rect(ax, 180, 74, 218, 104, fc="#c8a878", ec="#5c4628", lw=0.9, zorder=4)
    add_rect(ax, 642, 74, 680, 104, fc="#c8a878", ec="#5c4628", lw=0.9, zorder=4)
    add_rect(ax, 180, 104, 680, 604, fc="#7f8c8d", ec="#2c3e50", lw=1.3, alpha=0.85, zorder=5)
    ax.text(430, 354, "Electronics Stack v3\n500 W × 500 H × 200 D\n(door opens toward viewer +X)",
            ha="center", va="center", fontsize=8, color="#fff", fontweight="bold", zorder=6)

    dim_h(ax, -80, 180, 660, "260 mm clear to cabinet", color="#1e8449", off=8, fs=7.5)
    dim_h(ax, -80, 135, 310, "215 mm to X motor", color="#a04000", off=-14, fs=7.5)

    # =========================================================================
    # 3. TOP PLAN VIEW (X - Y on 1220 x 1220 bench)
    # =========================================================================
    ax = axes[2]
    ax.set_title("3. Top Plan View (X–Y on 1220×1220 Bench)", fontsize=10.5, fontweight="bold", pad=8)
    ax.set_aspect("equal")
    ax.set_xlim(-480, 860)
    ax.set_ylim(-450, 900)
    ax.set_xlabel("X (mm)")
    ax.set_ylabel("Y (mm)")
    ax.grid(True, linestyle=":", alpha=0.35)

    # Bench top (X = -425..+795, Y = -390..+830)
    add_rect(ax, -425, -390, 795, 830, fc="#efe3cf", ec="#5c4628", lw=1.2)
    # Inboard D-404 wet enclosure (X = -345..+345, Y = -100..+810)
    add_rect(ax, -345, -100, 345, 810, fc="#d6eaf8", ec="#1b4f72", lw=1.5, alpha=0.65, zorder=3)
    ax.text(0, 380, "Wet Enclosure\n690 × 910", ha="center", va="center", fontsize=8.5, color="#154360", fontweight="bold", zorder=4)

    # YFrame right + X motor sweep envelope (X = 325..556, Y = 135..646)
    add_rect(ax, 325, 0, 405, 709, fc="#7a7a7a", ec="#222", lw=0.8, zorder=3)
    add_rect(ax, 325, 135, 556, 646, fc="#f5cba7", ec="#d35400", lw=0.9, ls="--", alpha=0.55, zorder=3)
    ax.text(465, 390, "X motor\nsweep", ha="center", va="center", fontsize=7, color="#a04000", fontweight="bold", zorder=4)

    # Electronics Stack v3 cabinet (X = +585..+785, Y = +180..+680)
    add_rect(ax, 585, 180, 785, 680, fc="#7f8c8d", ec="#2c3e50", lw=1.3, zorder=5)
    ax.text(685, 430, "Elec.\nCab.\n500×200\n(door +X)", ha="center", va="center", fontsize=7, color="#fff", fontweight="bold", zorder=6)

    # Extended 2020 rail (X = +345..+795, Y = -100..-80) + Portrait Monitor (X = +415..+781, Y = -145..-100)
    add_rect(ax, 345, -100, 795, -80, fc="#95a5a6", ec="#2c3e50", lw=1.0, zorder=6)
    add_rect(ax, mx0, -145, mx1, -100, fc="#212f3d", ec="#111", lw=1.3, zorder=7)
    ax.text((mx0 + mx1) / 2, -165, "27\" Portrait Monitor (366 W)\n+ Isolator/E-Stop below",
            ha="center", va="top", fontsize=7.5, color="#154360", fontweight="bold", zorder=8)

    # Right French door 90-deg open swing arc (hinge at X=345, Y=-100, radius 323)
    arc = patches.Arc((345, -100), 646, 646, angle=0, theta1=180, theta2=270, color="#2980b9", lw=1.1, ls="--", zorder=6)
    ax.add_patch(arc)
    ax.plot([345, 345], [-100, -423], color="#2980b9", lw=1.3, ls="--", zorder=6)
    ax.text(210, -290, "Right door\n90° open\n(70 mm clear)", ha="center", va="center", fontsize=7, color="#1f618d")

    # Keyboard/mouse zone
    add_rect(ax, 430, -365, 760, -235, fc="#d4efdf", ec="#1e8449", lw=0.9, ls=":", alpha=0.8, zorder=4)
    ax.text(595, -300, "Keyboard & Mouse", ha="center", va="center", fontsize=7.5, color="#145a32", fontweight="bold", zorder=5)

    plt.tight_layout(rect=[0, 0, 1, 0.94])
    png = OUT / "v6_monitor_console.png"
    svg = OUT / "v6_monitor_console.svg"
    fig.savefig(png, dpi=160)
    fig.savefig(svg)
    plt.close(fig)
    print(f"Wrote {png} and {svg}")


if __name__ == "__main__":
    build()
