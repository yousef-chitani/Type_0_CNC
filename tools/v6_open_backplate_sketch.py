"""True-Scale Sketch: Open-Backplate 3-Zone Electronics Standing Off ACP Upper Side Right (4mm).

Mounting concept:
  - 820 x 310 x 2 mm Grounded Galvanized Steel Backplate
  - Mounted via 20 mm steel/Alu standoffs bolted to the 2020 Top Rail Right (Z=874..894)
    and Bellows Top Track Right (Z=520..540) — standing 20 mm proud of ACP Upper Side Right (X=333..337)
    so ZERO load hangs on the 4 mm ACP skin!
  - Eliminates the 500x500 steel enclosure box; uses the dry lockable HMI bay (behind the hinged +X ACP door)
    as the outer enclosure, with >550 mm separation between HY VFD (rear) and Mesa 7I76EU (front)!

Run: $env:PYTHONUTF8=1; python tools/v6_open_backplate_sketch.py
Outputs: docs/sketches/v6_open_backplate_electronics.png and .svg
"""
import pathlib
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT = pathlib.Path(__file__).resolve().parent.parent / "docs" / "sketches"
OUT.mkdir(parents=True, exist_ok=True)


def rect(ax, x0, y0, x1, y1, fc="none", ec="#222", lw=1.0, ls="-", alpha=1.0, zorder=2):
    r = patches.Rectangle(
        (x0, y0), x1 - x0, y1 - y0,
        facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls, alpha=alpha, zorder=zorder
    )
    ax.add_patch(r)
    return r


def wire(ax, pts, color, lw=1.9, ls="-", label=None, zorder=8):
    ax.plot([p[0] for p in pts], [p[1] for p in pts],
            color=color, linewidth=lw, linestyle=ls, solid_capstyle="round",
            solid_joinstyle="round", label=label, zorder=zorder)


def build():
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(17.0, 8.6), dpi=160,
        gridspec_kw={"width_ratios": [1.85, 1.0]}
    )
    fig.patch.set_facecolor("#ffffff")
    fig.suptitle(
        "Type_0_v6 Concept: 820 × 310 mm Grounded Steel Backplate Standing 20 mm off ACP Upper Side Right (4 mm)",
        fontsize=13, fontweight="bold", y=0.98
    )

    # =========================================================================
    # LEFT PANEL: ELEVATION VIEW (Looking -X through open +X Service Door)
    # Horizontal axis = Bench Y (-100..+810 mm), Vertical axis = World Z (490..930 mm)
    # =========================================================================
    ax1.set_xlim(-110, 825)
    ax1.set_ylim(480, 935)
    ax1.set_aspect("equal")
    ax1.grid(True, linestyle=":", alpha=0.25)
    ax1.set_xlabel("Bench Y (mm)   [Left = Front HMI / 27\" Monitor (-Y)   |   Right = Rear ACP Wall / Pneumatics (+Y)]", fontsize=9)
    ax1.set_ylabel("World Z (mm)   [Above Bellows Track Z=520..540]", fontsize=9)
    ax1.set_title("A. Backplate Elevation (820 × 310 mm, Strict 3-Zone Horizontal Isolation — >550 mm VFD-to-Mesa!)", fontsize=10.5, fontweight="bold", pad=8)

    # 2020 Frame Rails (Top Rail Right Z=874..894, Bellows Top Track Right Z=520..540)
    rect(ax1, -80, 874, 790, 894, fc="#bdc3c7", ec="#2c3e50", lw=1.1, zorder=1)
    ax1.text(355, 884, "2020 Top Rail Right (Z=874..894) — M5 T-Nut Standoff Anchor", ha="center", va="center", fontsize=7.0, fontweight="bold", color="#1c2833", zorder=2)
    rect(ax1, -80, 520, 790, 540, fc="#bdc3c7", ec="#2c3e50", lw=1.1, zorder=1)
    ax1.text(355, 530, "2020 Bellows Top Track Right (Z=520..540) — M5 T-Nut Standoff Anchor (Wet/Bellows Below)", ha="center", va="center", fontsize=7.0, fontweight="bold", color="#1c2833", zorder=2)

    # ACP Upper Side Right (4 mm) background
    rect(ax1, -80, 540, 790, 874, fc="#f8f9f9", ec="#95a5a6", lw=1.0, ls=":", zorder=1)

    # 820 x 310 mm Grounded Galvanized Steel Backplate (Y = -50..+770, Z = 552..862)
    rect(ax1, -50, 552, 770, 862, fc="#ffffff", ec="#2c3e50", lw=2.0, zorder=2)

    # 6x Standoff mounting ears / brackets down to Z=530 and up to Z=884
    for sy in (-30, 220, 490, 750):
        rect(ax1, sy - 8, 862, sy + 8, 888, fc="#7f8c8d", ec="#2c3e50", lw=0.8, zorder=3)
        rect(ax1, sy - 8, 526, sy + 8, 552, fc="#7f8c8d", ec="#2c3e50", lw=0.8, zorder=3)
        ax1.plot(sy, 884, "ko", ms=3.2, zorder=4)
        ax1.plot(sy, 530, "ko", ms=3.2, zorder=4)

    # =========================================================================
    # 3 STRICT HORIZONTAL ISOLATION ZONES (Front=DC | Mid=1φ AC | Rear=3φ VFD)
    # =========================================================================
    # ZONE 3: Pure DC Only (Front, Y = -44..+316)
    rect(ax1, -44, 558, 316, 856, fc="#eafaf1", ec="#1e8449", lw=1.3, ls="--", alpha=0.65, zorder=2)
    ax1.text(136, 851, "ZONE 3: PURE DC ONLY (5V Mesa + 24V Safety + 48V Drives)", ha="center", va="top", fontsize=7.2, color="#145a32", fontweight="bold", zorder=3)

    # ZONE 2: Single-Phase 230V AC Mains (Center-Rear, Y = 322..608)
    rect(ax1, 322, 558, 608, 856, fc="#fdedec", ec="#c0392b", lw=1.3, ls="--", alpha=0.65, zorder=2)
    ax1.text(465, 851, "ZONE 2: 1-PHASE 230V AC + PSU BOUNDARY", ha="center", va="top", fontsize=7.2, color="#922b21", fontweight="bold", zorder=3)

    # Grounded Steel EMC Divider Fin between Zone 2 and Zone 1 (Y = 612..616)
    rect(ax1, 612, 556, 617, 858, fc="#566573", ec="#1c2833", lw=1.0, zorder=5)
    ax1.text(614.5, 707, "EMC Divider (PE)", ha="center", va="center", fontsize=6.0, color="#fff", rotation=90, fontweight="bold", zorder=6)

    # ZONE 1: 3-Phase VFD (Far Rear, Y = 620..764)
    rect(ax1, 620, 558, 764, 856, fc="#f5eef8", ec="#7d3c98", lw=1.3, ls="--", alpha=0.65, zorder=2)
    ax1.text(692, 851, "ZONE 1: 3φ VFD", ha="center", va="top", fontsize=7.2, color="#6c3483", fontweight="bold", zorder=3)

    # --- ZONE 3 COMPONENTS (Pure DC, Y = -44..+316) ---
    # Mesa 7I76EU (far front, >570 mm from HY VFD!)
    rect(ax1, -36, 578, 66, 743, fc="#27ae60", ec="#145a32", lw=1.2, zorder=4)
    ax1.text(15, 660, "Mesa\n7I76EU\n(102×165)\n\n>570 mm\nfrom VFD!", ha="center", va="center", fontsize=6.7, color="#fff", fontweight="bold", zorder=5)

    # E02 Mini-PC (top-front right above Mesa, <120 mm from 27" monitor HDMI/USB!)
    rect(ax1, -36, 756, 144, 836, fc="#212f3d", ec="#111", lw=1.1, zorder=4)
    ax1.text(54, 796, "E02 Mini-PC (180×80)\nShort HDMI → 27\" Monitor", ha="center", va="center", fontsize=6.4, color="#fff", fontweight="bold", zorder=5)

    # 24V Safety DIN Rail (Y = 78..210, Z = 590..690)
    rect(ax1, 76, 622, 206, 657, fc="#bdc3c7", ec="#7f8c8d", lw=0.6, zorder=3)
    rect(ax1, 80, 590, 103, 689, fc="#f4d03f", ec="#111", lw=1.0, zorder=4)
    ax1.text(91.5, 639, "E06\nXPS\nAC", ha="center", va="center", fontsize=5.8, fontweight="bold", zorder=5)
    rect(ax1, 108, 595, 134, 684, fc="#5dade2", ec="#111", lw=0.9, zorder=4)
    ax1.text(121, 639, "24V\nWago\n+2A", ha="center", va="center", fontsize=5.6, fontweight="bold", zorder=5)
    rect(ax1, 140, 595, 166, 684, fc="#85c1e9", ec="#111", lw=0.9, zorder=4)
    ax1.text(153, 639, "Z-Brk\n+TVS", ha="center", va="center", fontsize=5.6, fontweight="bold", zorder=5)

    # 4 x CL57T-V41 Drives (Y = 175..312, Z = 708..824, 38-42 mm pitch or 2x2 / 4x row)
    # Place 4x CL57T-V41 along Y = 152..312 (42 mm pitch, 116 mm tall -> Z = 708..824)
    for k, ax_lbl in enumerate(["X", "Y1", "Y2", "Z"]):
        dx0 = 154 + k * 41
        rect(ax1, dx0, 708, dx0 + 26.5, 824, fc="#2c3e50", ec="#111", lw=1.0, zorder=4)
        ax1.text(dx0 + 13.25, 766, f"CL57T\n{ax_lbl}\n5V", ha="center", va="center", fontsize=5.8, color="#fff", fontweight="bold", zorder=5)

    # --- ZONE 2 COMPONENTS (1φ 230V AC Top + PSUs Bottom, Y = 322..608) ---
    # Top DIN35 rail (Z = 735..825): Wagos -> E23 -> 3x MCB -> ABB AF09 -> 20A EMI Filter (beside EMC fin!)
    rect(ax1, 330, 762, 602, 797, fc="#bdc3c7", ec="#7f8c8d", lw=0.6, zorder=3)
    rect(ax1, 334, 736, 368, 824, fc="#d4ac0d", ec="#111", lw=0.9, zorder=4)
    ax1.text(351, 780, "230V\nWago\n+PE", ha="center", va="center", fontsize=5.8, fontweight="bold", zorder=5)
    rect(ax1, 374, 740, 384, 820, fc="#16a085", ec="#111", lw=0.9, zorder=4)
    ax1.text(379, 780, "E23", ha="center", va="center", fontsize=5.5, color="#fff", rotation=90, fontweight="bold", zorder=5)
    for k, ml in enumerate(["C6\n24", "C6\n48", "C16\nVFD"]):
        mx = 392 + k * 19
        rect(ax1, mx, 740, mx + 18, 820, fc="#e74c3c", ec="#111", lw=0.8, zorder=4)
        ax1.text(mx + 9, 780, ml, ha="center", va="center", fontsize=5.4, color="#fff", fontweight="bold", zorder=5)
    rect(ax1, 456, 738, 501, 822, fc="#c0392b", ec="#111", lw=1.0, zorder=4)
    ax1.text(478.5, 780, "ABB\nAF09\nCont.", ha="center", va="center", fontsize=6.2, color="#fff", fontweight="bold", zorder=5)
    rect(ax1, 510, 736, 562, 824, fc="#7f8c8d", ec="#111", lw=1.0, zorder=4)
    ax1.text(536, 780, "20A\nEMI\nFilter", ha="center", va="center", fontsize=6.4, color="#fff", fontweight="bold", zorder=5)

    # Bottom of Zone 2: PSUs (AC facing UP into Zone 2, DC facing LEFT into Zone 3!)
    rect(ax1, 338, 608, 495, 643, fc="#bdc3c7", ec="#7f8c8d", lw=0.6, zorder=3)
    rect(ax1, 344, 574, 429.5, 703, fc="#34495e", ec="#111", lw=1.1, zorder=4)
    ax1.text(387, 638, "SDR-480-48\n48V PSU\nAC↑ | DC←", ha="center", va="center", fontsize=6.4, color="#fff", fontweight="bold", zorder=5)
    rect(ax1, 442, 574, 482, 703, fc="#2e86c1", ec="#111", lw=1.1, zorder=4)
    ax1.text(462, 638, "EDR\n120\n24V\nAC↑\nDC←", ha="center", va="center", fontsize=5.9, color="#fff", fontweight="bold", zorder=5)

    # --- ZONE 1 COMPONENT (3-Phase VFD, Far Rear, Y = 630..755, Z = 610..783) ---
    rect(ax1, 630, 610, 755, 783, fc="#5b2c6f", ec="#1c2833", lw=1.2, zorder=4)
    ax1.text(692.5, 696, "HY VFD 2.2 kW\n(125 × 173)\n\n1φ In (left)\n3φ U/V/W Out\n(top/rear)", ha="center", va="center", fontsize=7.0, color="#fff", fontweight="bold", zorder=5)

    # Roof 120 mm Exhaust Fan above HY VFD
    rect(ax1, 632, 894, 752, 914, fc="#c0392b", ec="#111", lw=1.0, zorder=4)
    ax1.text(692, 918, "120mm Roof Exhaust Fan (above VFD)", ha="center", va="bottom", fontsize=7.0, color="#922b21", fontweight="bold")

    # Color-coded wire routing (ZERO AC/DC crossovers!)
    wire(ax1, [(562, 780), (630, 780)], "#e74c3c", lw=2.0, label="1φ 230V AC (Zone 2 only)")
    wire(ax1, [(510, 780), (501, 780)], "#e74c3c", lw=2.0)
    wire(ax1, [(456, 780), (448, 780)], "#e74c3c", lw=1.8)
    wire(ax1, [(478, 738), (478, 718), (387, 718), (387, 703)], "#e74c3c", lw=1.7, ls="--")
    wire(ax1, [(462, 718), (462, 703)], "#c0392b", lw=1.6, ls=":")
    wire(ax1, [(692, 783), (692, 835), (785, 835)], "#7d3c98", lw=2.6, label="3φ Shielded Spindle Cable (Zone 1 only)")
    wire(ax1, [(344, 675), (305, 675), (305, 708)], "#e67e22", lw=2.0, label="48V DC Star Power (SDR-480 → 4× CL57T)")
    for dx in (167, 208, 249, 290):
        wire(ax1, [(305, 696), (dx, 696), (dx, 708)], "#e67e22", lw=1.7)
    wire(ax1, [(442, 588), (121, 588), (121, 595)], "#2980b9", lw=1.9, label="24V Always-On Safety & Pneumatics")
    wire(ax1, [(66, 700), (154, 700)], "#27ae60", lw=1.8, label="5V Diff. Step/Dir (Mesa → 4× CL57T)")

    ax1.legend(loc="lower center", bbox_to_anchor=(0.5, -0.17), ncol=3, frameon=True, fontsize=7.6)

    # =========================================================================
    # RIGHT PANEL: SIDE CROSS-SECTION (Looking +Y from Front, X = 290..830, Z = 74..920)
    # =========================================================================
    ax2.set_xlim(285, 835)
    ax2.set_ylim(60, 925)
    ax2.set_aspect("equal")
    ax2.grid(True, linestyle=":", alpha=0.25)
    ax2.set_xlabel("World X (mm)   [Left = Wet Bay / Bellows   |   Right = Hinged +X ACP Service Door]", fontsize=8.8)
    ax2.set_ylabel("World Z (mm)", fontsize=9)
    ax2.set_title("B. Cross-Section (20 mm Standoff & 292 mm Door Clearance)", fontsize=10.5, fontweight="bold", pad=8)

    # Bench top
    rect(ax2, 290, 60, 795, 74, fc="#d5dbdb", ec="#2c3e50", lw=1.2, zorder=1)
    ax2.text(545, 67, "Bench Top (Z = 74)", ha="center", va="center", fontsize=6.8, fontweight="bold")

    # 2020 Frame (inner right X=325..345, outer right X=775..795)
    for (fx, fz) in [(325, 874), (325, 520), (775, 874), (775, 74)]:
        rect(ax2, fx, fz, fx + 20, fz + 20, fc="#95a5a6", ec="#1c2833", lw=1.1, zorder=3)

    # ACP Upper Side Right (4mm) at X=333..337, Z=540..874
    rect(ax2, 333, 540, 337, 874, fc="#d6eaf8", ec="#1f618d", lw=1.2, zorder=2)
    ax2.text(318, 707, "ACP Upper Side Right\n(4mm, X=333..337)", ha="center", va="center", fontsize=6.6, color="#1b4f72", rotation=90, fontweight="bold")

    # Wet bay bellows below Z=520
    rect(ax2, 313, 305, 325, 520, fc="#ebdef0", ec="#6c3483", lw=1.0, ls="--", zorder=2)
    ax2.text(302, 412, "Bellows (Wet Bay)", ha="center", va="center", fontsize=6.3, color="#6c3483", rotation=90)

    # HMI Bay Roof & Hinged Right ACP Service Door
    rect(ax2, 345, 882, 775, 886, fc="#d6eaf8", ec="#1f618d", lw=1.0, zorder=2)
    rect(ax2, 791, 96, 795, 872, fc="#d6eaf8", ec="#1f618d", lw=1.3, zorder=2)
    ax2.text(812, 484, "Hinged +X ACP Service Door (X=791..795, Key-Lockable)", ha="center", va="center", fontsize=6.8, color="#1b4f72", rotation=90, fontweight="bold")

    # 20 mm Standoffs (X=337..357) anchored to Top & Mid 2020 rails + 2 mm Steel Backplate (X=357..359)
    rect(ax2, 345, 876, 357, 890, fc="#7f8c8d", ec="#111", lw=0.9, zorder=4)
    rect(ax2, 345, 524, 357, 538, fc="#7f8c8d", ec="#111", lw=0.9, zorder=4)
    rect(ax2, 357, 524, 360, 890, fc="#2c3e50", ec="#111", lw=1.2, zorder=4)
    ax2.text(350, 707, "20mm Standoff Gap", ha="center", va="center", fontsize=6.0, color="#2c3e50", rotation=90)

    # Deepest component: HY VFD (140 mm deep -> X = 360..500, Z = 610..783)
    rect(ax2, 360, 610, 500, 783, fc="#5b2c6f", ec="#111", lw=1.2, zorder=5)
    ax2.text(430, 696, "HY VFD\n(140 mm D)\nDeepest part\nX=360..500", ha="center", va="center", fontsize=6.8, color="#fff", fontweight="bold", zorder=6)

    # Clearance callout: X=500 -> X=791 (291 mm clear!)
    ax2.annotate("", xy=(791, 696), xytext=(500, 696),
                 arrowprops=dict(arrowstyle="<->", color="#1e8449", lw=1.8), zorder=6)
    ax2.text(645, 712, "291 mm WIDE-OPEN\nClearance to Service Door!", ha="center", va="bottom", fontsize=7.2, color="#145a32", fontweight="bold")

    # Lower-right bay freed up! (Shows Pneumatic Panel on rear wall Z=200..520)
    rect(ax2, 430, 200, 750, 520, fc="#fef9e7", ec="#b7950b", lw=1.2, ls="--", zorder=2)
    ax2.text(590, 360, "FREED LOWER-RIGHT BAY!\n• Pneumatic Panel on Rear ACP (Z=200..520)\n• X-Motor / Drag-Chain Clearance\n• Easy Service Access (No 500×500 Box!)",
             ha="center", va="center", fontsize=7.0, color="#7d6608", fontweight="bold", zorder=3)

    # Chimney airflow arrows
    for (p0, p1) in [((650, 140), (650, 560)), ((600, 580), (500, 880))]:
        ax2.annotate("", xy=p1, xytext=p0,
                     arrowprops=dict(arrowstyle="->", color="#3498db", lw=2.2, alpha=0.5), zorder=3)
    ax2.text(662, 160, "Natural Chimney\nAirflow ↑", ha="left", va="center", fontsize=6.6, color="#1f618d", fontweight="bold")

    plt.tight_layout(rect=[0, 0.05, 1, 0.94])
    png = OUT / "v6_open_backplate_electronics.png"
    svg = OUT / "v6_open_backplate_electronics.svg"
    fig.savefig(png, dpi=160, bbox_inches="tight")
    fig.savefig(svg, bbox_inches="tight")
    plt.close(fig)
    print(f"Wrote {png} and {svg}")


if __name__ == "__main__":
    build()
