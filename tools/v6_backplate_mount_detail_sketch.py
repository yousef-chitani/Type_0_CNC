"""True-Scale Cross-Section Sketch: Zero-Cutout Mounting of the 820x310 Steel Backplate.

Shows why both T-slots on Top Rail Right (X=325..345, Z=874..894) are already occupied:
  - +X slot (Z=884): ACP HMI Bay Roof (4mm, Z=882..886)
  - -Z slot (X=335): ACP Upper Side Right (4mm, X=333..337)

Clean Zero-Cutout Solution:
  - TOP:    Add one 2020x870 horizontal mounting bar (X=345..365, Z=854..874, 8 mm clear below roof)
            bolted at both ends into the open +X T-slots of the Front & Rear 2020 posts (Y=-90, +800).
            The 2 mm steel backplate (X=365..367) bolts straight onto its +X T-slot (Z=864) with 4x M5 T-nuts!
  - BOTTOM: Bolts with 20 mm spacers + 4x M5 T-nuts straight into the OPEN +X T-slot of
            Bellows Top Track Right (X=345, Z=530) — ZERO cutouts in roof, ZERO holes in ACP!

Run: $env:PYTHONUTF8=1; python tools/v6_backplate_mount_detail_sketch.py
Outputs: docs/sketches/v6_backplate_mount_detail.png and .svg
"""
import pathlib
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT = pathlib.Path(__file__).resolve().parent.parent / "docs" / "sketches"
OUT.mkdir(parents=True, exist_ok=True)


def rect(ax, x0, y0, x1, y1, fc="none", ec="#222", lw=1.1, ls="-", alpha=1.0, zorder=2):
    r = patches.Rectangle(
        (x0, y0), x1 - x0, y1 - y0,
        facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls, alpha=alpha, zorder=zorder
    )
    ax.add_patch(r)
    return r


def draw_2020(ax, x0, z0, label=None, fc="#bdc3c7", ec="#2c3e50"):
    rect(ax, x0, z0, x0 + 20, z0 + 20, fc=fc, ec=ec, lw=1.4, zorder=3)
    # 4 T-slot notches (6mm wide x 4mm deep)
    cx, cz = x0 + 10, z0 + 10
    rect(ax, cx - 3, z0, cx + 3, z0 + 4, fc="#ffffff", ec=ec, lw=0.7, zorder=4)
    rect(ax, cx - 3, z0 + 16, cx + 3, z0 + 20, fc="#ffffff", ec=ec, lw=0.7, zorder=4)
    rect(ax, x0, cz - 3, x0 + 4, cz + 3, fc="#ffffff", ec=ec, lw=0.7, zorder=4)
    rect(ax, x0 + 16, cz - 3, x0 + 20, cz + 3, fc="#ffffff", ec=ec, lw=0.7, zorder=4)
    ax.plot(cx, cz, "o", color="#566573", ms=4, zorder=4)
    if label:
        ax.text(cx, cz, label, ha="center", va="center", fontsize=6.2, fontweight="bold", zorder=5)


def build():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.5, 7.6), dpi=160)
    fig.patch.set_facecolor("#ffffff")
    fig.suptitle(
        "Zero-Cutout Mounting Detail: 820 × 310 × 2 mm Steel Backplate (Zero Roof Cutouts, Zero ACP Holes)",
        fontsize=12.5, fontweight="bold", y=0.98
    )

    # =========================================================================
    # LEFT: TOP MOUNT DETAIL (Zoomed Cross-Section X=300..445, Z=800..915)
    # =========================================================================
    ax1.set_xlim(298, 455)
    ax1.set_ylim(795, 918)
    ax1.set_aspect("equal")
    ax1.grid(True, linestyle=":", alpha=0.3)
    ax1.set_xlabel("World X (mm)   [Left = Wet Bay | Right = Dry HMI Bay]", fontsize=9)
    ax1.set_ylabel("World Z (mm)", fontsize=9)
    ax1.set_title("A. Top Mount Detail (Z = 800..915 mm)", fontsize=10.5, fontweight="bold", pad=8)

    # Existing Top Rail Right upgraded to vertical 2040 (X=325..345, Z=854..894)
    draw_2020(ax1, 325, 874, fc="#abebc6", ec="#145a32")
    draw_2020(ax1, 325, 854, fc="#abebc6", ec="#145a32")
    ax1.text(335, 900, "2040 Top Rail Right\n(X=325..345, Z=854..894)\nReplaces 2020 — 2× stiffer!",
             ha="center", va="bottom", fontsize=7.0, fontweight="bold", color="#145a32")

    # Existing ACP HMI Bay Roof (4mm) occupying UPPER +X T-slot at Z=882..886!
    rect(ax1, 342, 882, 455, 886, fc="#aed6f1", ec="#1b4f72", lw=1.3, zorder=5)
    ax1.text(405, 891, "ACP HMI Bay Roof (4 mm, Z=882..886)\nSits in UPPER +X slot — UNTOUCHED!",
             ha="center", va="bottom", fontsize=7.0, color="#1b4f72", fontweight="bold")

    # Existing ACP Upper Side Right (4mm) occupying -Z T-slot at X=333..337, Z=540..854!
    rect(ax1, 333, 795, 337, 857, fc="#d6eaf8", ec="#1b4f72", lw=1.3, zorder=5)
    ax1.text(318, 825, "ACP Upper Side Right\n(4 mm, Z=540..854)\nSits in -Z slot",
             ha="center", va="center", fontsize=6.7, color="#1b4f72", rotation=90, fontweight="bold")

    # 20 mm Aluminum Spacer (X=345..365, Z=856..872) in LOWER +X T-slot (Z=864) — IDENTICAL to bottom!
    rect(ax1, 345, 856, 365, 872, fc="#f9e79f", ec="#7d6608", lw=1.2, zorder=5)
    ax1.annotate("4× 20 mm Alu Spacer\n(X=345..365, Z=864)\n• Uses OPEN LOWER +X slot of 2040!\n• Identical hardware to bottom mount\n• Zero roof cutouts, zero extra bar!",
                 xy=(355, 856), xytext=(380, 814),
                 fontsize=6.9, color="#7d6608", fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.35", fc="#fef9e7", ec="#b7950b", lw=1.0),
                 arrowprops=dict(arrowstyle="->", color="#b7950b", lw=1.6), zorder=8)

    # 2 mm Steel Backplate (X=365..367, Z=520..874) bolted straight onto lower +X T-slot via 20mm spacer!
    rect(ax1, 365, 795, 367.5, 874, fc="#2c3e50", ec="#111", lw=1.2, zorder=6)
    # M5 x 30 cap screw + T-nut at Z=864
    rect(ax1, 341, 861.5, 372, 866.5, fc="#e74c3c", ec="#922b21", lw=1.0, zorder=7)
    ax1.annotate("4× M5×30 + T-Nut\nin OPEN lower +X slot\n(Z = 864)", xy=(372, 864), xytext=(395, 864),
                 ha="left", va="center", fontsize=7.0, color="#922b21", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#c0392b", lw=1.5), zorder=8)

    # Show 10 mm clearance gap between top of backplate (Z=874) and roof bottom (Z=882)
    ax1.annotate("", xy=(355, 882), xytext=(355, 874),
                 arrowprops=dict(arrowstyle="<->", color="#1e8449", lw=1.4), zorder=7)
    ax1.text(358, 878, "8 mm clear", ha="left", va="center", fontsize=6.4, color="#145a32", fontweight="bold")

    # =========================================================================
    # RIGHT: BOTTOM MOUNT DETAIL (Zoomed Cross-Section X=300..445, Z=485..605)
    # =========================================================================
    ax2.set_xlim(298, 455)
    ax2.set_ylim(485, 608)
    ax2.set_aspect("equal")
    ax2.grid(True, linestyle=":", alpha=0.3)
    ax2.set_xlabel("World X (mm)   [Left = Wet Bay / Bellows | Right = Dry HMI Bay]", fontsize=9)
    ax2.set_ylabel("World Z (mm)", fontsize=9)
    ax2.set_title("B. Bottom Mount Detail (Z = 485..605 mm)", fontsize=10.5, fontweight="bold", pad=8)

    # Existing Bellows Top Track Right (X=325..345, Z=520..540)
    draw_2020(ax2, 325, 520)
    ax2.text(328, 514, "Existing 2020\nBellows Top Track Right\n(X=325..345, Z=520..540)\n+X slot is 100% OPEN!",
             ha="left", va="top", fontsize=6.9, fontweight="bold", color="#2c3e50")

    # Existing ACP Upper Side Right (4mm) in +Z top slot (X=333..337, Z=540..608)
    rect(ax2, 333, 537, 337, 608, fc="#d6eaf8", ec="#1b4f72", lw=1.3, zorder=5)
    ax2.text(318, 575, "ACP Upper Side Right\n(4 mm, X=333..337)",
             ha="center", va="center", fontsize=6.8, color="#1b4f72", rotation=90, fontweight="bold")

    # Wet bay bellows on -X side (X=313..325, Z=485..520)
    rect(ax2, 313, 485, 325, 520, fc="#ebdef0", ec="#6c3483", lw=1.1, ls="--", zorder=3)
    ax2.text(306, 502, "Bellows", ha="center", va="center", fontsize=6.5, color="#6c3483", rotation=90, fontweight="bold")

    # 20 mm Aluminum Spacer (X=345..365, Z=522..538) aligned with NEW top 2020 bar!
    rect(ax2, 345, 522, 365, 538, fc="#f9e79f", ec="#7d6608", lw=1.2, zorder=5)
    ax2.annotate("4× 20 mm Alu Spacer\n(or 20 mm bent steel tab)\nX = 345..365\nMatches top 2020 bar plane!",
                 xy=(355, 538), xytext=(382, 568),
                 fontsize=7.0, color="#7d6608", fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.35", fc="#fef9e7", ec="#b7950b", lw=1.0),
                 arrowprops=dict(arrowstyle="->", color="#b7950b", lw=1.6), zorder=8)

    # 2 mm Steel Backplate (X=365..367.5, Z=520..608)
    rect(ax2, 365, 520, 367.5, 608, fc="#2c3e50", ec="#111", lw=1.2, zorder=6)
    ax2.text(373, 594, "2 mm Galv. Steel Backplate\n(X = 365..367)", ha="left", va="center", fontsize=7.0, fontweight="bold", color="#2c3e50")

    # M5 x 30 mm cap screw through plate + 20 mm spacer into open +X T-slot of Bellows Top Track!
    rect(ax2, 341, 527.5, 372, 532.5, fc="#e74c3c", ec="#922b21", lw=1.0, zorder=7)
    ax2.annotate("4× M5×30 + T-Nut\ninto OPEN +X slot\n(Z = 530)", xy=(372, 530), xytext=(395, 514),
                 ha="left", va="center", fontsize=7.0, color="#922b21", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#c0392b", lw=1.5), zorder=8)

    # Standoff gap callout (28 mm clear behind plate to ACP!)
    ax2.annotate("", xy=(365, 556), xytext=(337, 556),
                 arrowprops=dict(arrowstyle="<->", color="#1e8449", lw=1.4), zorder=7)
    ax2.text(351, 559, "28 mm gap\nto ACP", ha="center", va="bottom", fontsize=6.4, color="#145a32", fontweight="bold")

    plt.tight_layout(rect=[0, 0.02, 1, 0.94])
    png = OUT / "v6_backplate_mount_detail.png"
    svg = OUT / "v6_backplate_mount_detail.svg"
    fig.savefig(png, dpi=160, bbox_inches="tight")
    fig.savefig(svg, bbox_inches="tight")
    plt.close(fig)
    print(f"Wrote {png} and {svg}")


if __name__ == "__main__":
    build()
