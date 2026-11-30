"""Pneumatic Schematic & Physical Layout for Type_0_v6 (Jianken JGL-80/2.2R24 ATC + Flood Coolant).

Left panel:  ISO-style pneumatic & 24 V control schematic (Supply -> FRL -> QPM11 -> 5 branches)
Right panel: Physical mounting layout (external pneumatic plate outside the 500x500 electronics cabinet)

Run: $env:PYTHONUTF8=1; python tools/v6_pneumatics_sketch.py
Outputs: docs/sketches/v6_pneumatics.png and .svg
"""
import pathlib
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT = pathlib.Path(__file__).resolve().parent.parent / "docs" / "sketches"
OUT.mkdir(parents=True, exist_ok=True)


def box(ax, x0, y0, x1, y1, fc="#fff", ec="#222", lw=1.2, ls="-", alpha=1.0, zorder=3):
    r = patches.FancyBboxPatch(
        (x0, y0), x1 - x0, y1 - y0,
        boxstyle="round,pad=0.02,rounding_size=2.0",
        facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls, alpha=alpha, zorder=zorder
    )
    ax.add_patch(r)
    return r


def line(ax, pts, color, lw=2.0, ls="-", zorder=5, label=None):
    ax.plot([p[0] for p in pts], [p[1] for p in pts],
            color=color, linewidth=lw, linestyle=ls, solid_capstyle="round",
            solid_joinstyle="round", zorder=zorder, label=label)


def arrow(ax, p0, p1, color, lw=2.0, zorder=6):
    ax.annotate("", xy=p1, xytext=p0,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, mutation_scale=11), zorder=zorder)


def build():
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(16.5, 9.2), dpi=160,
        gridspec_kw={"width_ratios": [1.55, 1.0]}
    )
    fig.patch.set_facecolor("#ffffff")
    fig.suptitle(
        "Type_0_v6 Pneumatics: Jianken JGL-80/2.2R24 ISO20 ATC + Flood-Coolant Air-Seal + External Manifold",
        fontsize=13, fontweight="bold", y=0.98
    )

    # =========================================================================
    # LEFT PANEL: PNEUMATIC & 24 V CONTROL SCHEMATIC
    # =========================================================================
    ax1.set_xlim(0, 260)
    ax1.set_ylim(0, 175)
    ax1.set_aspect("equal")
    ax1.axis("off")
    ax1.set_title("A. Pneumatic & 24 V DC Interlock Schematic", fontsize=11, fontweight="bold", pad=6)

    # Zone shading: External Pneumatic Panel vs Spindle Head vs Electronics Cabinet
    box(ax1, 4, 48, 168, 168, fc="#f4f8fb", ec="#2e86c1", lw=1.2, ls="--", alpha=0.65, zorder=1)
    ax1.text(8, 165, "EXTERNAL PNEUMATIC PANEL (Outside 500×500 Electronics Cabinet — Dry Air + Easy Drain)",
             ha="left", va="top", fontsize=7.6, color="#1b4f72", fontweight="bold", zorder=2)

    box(ax1, 176, 48, 256, 168, fc="#f9f5fc", ec="#7d3c98", lw=1.2, ls="--", alpha=0.55, zorder=1)
    ax1.text(180, 165, "MACHINE ENCLOSURE / SPINDLE", ha="left", va="top",
             fontsize=7.6, color="#5b2c6f", fontweight="bold", zorder=2)

    box(ax1, 4, 4, 256, 38, fc="#eafaf1", ec="#1e8449", lw=1.2, ls="--", alpha=0.65, zorder=1)
    ax1.text(8, 35, "ELECTRONICS CABINET — ZONE 3 PURE DC ONLY (Single 24 V Multi-Core Cable via DC Gland)",
             ha="left", va="top", fontsize=7.6, color="#145a32", fontweight="bold", zorder=2)

    # --- Air Supply -> Shutoff -> FRL -> Coalescer -> Pressure Switch ---
    box(ax1, 8, 134, 34, 154, fc="#d6eaf8", ec="#1b4f72", lw=1.2)
    ax1.text(21, 144, "Shop Air In\n8–10 bar\n(Ø8 mm PU)", ha="center", va="center", fontsize=6.8, fontweight="bold")

    box(ax1, 40, 136, 62, 152, fc="#f9e79f", ec="#7d6608", lw=1.1)
    ax1.text(51, 144, "Manual\nLockable\nShutoff", ha="center", va="center", fontsize=6.5, fontweight="bold")

    box(ax1, 68, 132, 102, 156, fc="#2e86c1", ec="#1b4f72", lw=1.3)
    ax1.text(85, 144, "P01: AW2000-02\n5 µm Filter +\nRegulator (6.0 bar)\n+ Drain Bowl",
             ha="center", va="center", fontsize=6.4, color="#fff", fontweight="bold")

    box(ax1, 108, 134, 136, 154, fc="#5dade2", ec="#1b4f72", lw=1.1, ls="--")
    ax1.text(122, 144, "0.01 µm\nCoalescer*\n(Recommended)", ha="center", va="center", fontsize=6.3, color="#111", fontweight="bold")

    box(ax1, 142, 134, 164, 154, fc="#f4d03f", ec="#7d6608", lw=1.1)
    ax1.text(153, 144, "P03\nQPM11\n≥5.0 bar\n(NO)", ha="center", va="center", fontsize=6.2, fontweight="bold")

    arrow(ax1, (34, 144), (40, 144), "#1f618d", lw=2.4)
    arrow(ax1, (62, 144), (68, 144), "#1f618d", lw=2.4)
    arrow(ax1, (102, 144), (108, 144), "#1f618d", lw=2.4)
    arrow(ax1, (136, 144), (142, 144), "#1f618d", lw=2.4)

    # Main 6.0 bar Distribution Bus (vertical manifold spine at X=50)
    line(ax1, [(139, 144), (139, 124), (24, 124), (24, 58)], "#1f618d", lw=2.6, label="6.0 bar Regulated Dry Air (Ø8/Ø6 PU)")

    # 5 Solenoid Branches (stacked cleanly Y = 112, 98, 84, 70, 56)
    branches = [
        (114, "V1: P02 3V1-06\n3/2 NC (24 V)", "#2980b9",
         "Jianken Drawbar Release\n6.0 bar (Ø6 mm PU)\n[Interlock: VFD=0 RPM]", "#5b2c6f", False),
        (99, "V2: P02 3V1-06\n3/2 NC (24 V)", "#2980b9",
         "ISO20 Taper Air-Blast\n6.0 bar pulse (Ø6 mm PU)\n[Clears cone during ATC]", "#5b2c6f", False),
        (84, "V3: P02 3V1-06\n3/2 NC (24 V)", "#16a085",
         "Spindle Bearing Air-Seal\n1.0 bar continuous (Ø6 PU)\n[CRITICAL for flood coolant!]", "#117864", True),
        (69, "V4: P02 3V1-06\n3/2 NC (24 V)", "#2980b9",
         "Chip-Clear Air-Blast Nozzle\n6.0 bar (Ø6 mm PU)\n[Repurposed from P04 mist]", "#2e4053", False),
        (54, "V5: A12 5/2\nSolenoid (24 V)", "#7f8c8d",
         "CY3B10-200 ATC Slider*\n+ 2× M5 Throttles + Reeds\n[Placement ON HOLD]", "#7f8c8d", False),
    ]

    for y, v_lbl, v_col, t_lbl, t_col, has_low_reg in branches:
        # Tap from 6.0 bar manifold
        arrow(ax1, (24, y), (36, y), "#1f618d", lw=1.9)
        box(ax1, 36, y - 5.5, 76, y + 5.5, fc=v_col, ec="#111", lw=1.0)
        ax1.text(56, y, v_lbl, ha="center", va="center", fontsize=6.1, color="#fff", fontweight="bold")

        if has_low_reg:
            # Secondary mini-regulator (6 bar -> 1.0 bar) for spindle air-seal!
            arrow(ax1, (76, y), (92, y), "#1f618d", lw=1.8)
            box(ax1, 92, y - 5.5, 134, y + 5.5, fc="#d1f2eb", ec="#117864", lw=1.1)
            ax1.text(113, y, "Mini-Regulator*\n6.0 → 1.0 bar", ha="center", va="center", fontsize=6.0, color="#0e6251", fontweight="bold")
            arrow(ax1, (134, y), (182, y), "#16a085", lw=2.0)
        else:
            arrow(ax1, (76, y), (182, y), "#1f618d" if "5/2" not in v_lbl else "#7f8c8d", lw=1.8)

        # Target actuator box inside machine enclosure
        box(ax1, 182, y - 5.8, 252, y + 5.8, fc=t_col, ec="#111", lw=1.0, alpha=0.92)
        ax1.text(217, y, t_lbl, ha="center", va="center", fontsize=6.0, color="#fff", fontweight="bold")

        # 24 V DC control wire down to Mesa 7I76EU
        line(ax1, [(56, y - 5.5), (56, 30)], "#27ae60", lw=1.1, ls="--", zorder=4)

    # QPM11 pressure switch 24 V input wire down to Mesa 7I76EU
    line(ax1, [(153, 134), (153, 30)], "#e67e22", lw=1.5, ls="-.", zorder=4, label="24 V Pressure-OK & Reed Inputs → TB6")
    # Reed switches wire from CY3B10-200 back to Mesa (routed cleanly in the Y=43 gap)
    line(ax1, [(217, 48.2), (217, 43), (160, 43), (160, 30)], "#e67e22", lw=1.3, ls="-.", zorder=4)

    # --- Electronics Cabinet Zone 3 Block (Bottom) ---
    box(ax1, 14, 10, 168, 30, fc="#27ae60", ec="#145a32", lw=1.2)
    ax1.text(91, 20,
             "Mesa 7I76EU (Zone 3, TB6 24 V Field I/O — Fed via 2 A Fuse from EDR-120-24)\n"
             "• 5× 24 V Sourcing Outputs (300 mA max; each 3V1-06 coil ≈ 125 mA + 1N4007 flyback diode)\n"
             "• 3× 24 V Inputs: QPM11 Air-OK (NO) + 2× CY3B10 Reed Switches + Spindle Clamped/Unclamped",
             ha="center", va="center", fontsize=6.3, color="#fff", fontweight="bold")

    box(ax1, 178, 10, 250, 30, fc="#fdfefe", ec="#1e8449", lw=1.0)
    ax1.text(214, 20,
             "24 V Power Budget:\n"
             "Max 2–3 coils ON at once\n"
             "= 0.38 A (9 W) out of 5.0 A\n"
             "EDR-120-24 capacity.",
             ha="center", va="center", fontsize=6.4, color="#145a32", fontweight="bold")

    # =========================================================================
    # RIGHT PANEL: PHYSICAL MOUNTING LAYOUT (EXTERNAL PNEUMATIC PLATE)
    # =========================================================================
    ax2.set_xlim(0, 150)
    ax2.set_ylim(0, 175)
    ax2.set_aspect("equal")
    ax2.axis("off")
    ax2.set_title("B. Physical Panel Layout (260 × 300 mm External Plate)", fontsize=11, fontweight="bold", pad=6)

    # Suggested mounting location banner
    box(ax2, 6, 148, 144, 168, fc="#fef9e7", ec="#b7950b", lw=1.1)
    ax2.text(75, 158,
             "RECOMMENDED LOCATION: Right-Rear Exterior (+Y = 810)\n"
             "or Dry Right Service Bay behind +X ACP Door (Outside 500×500 Box)\n"
             "→ Gauge visible, drain bowl accessible, zero moisture near 230 V/48 V",
             ha="center", va="center", fontsize=6.5, color="#7d6608", fontweight="bold")

    # 260 x 300 mm Aluminum/ACP Pneumatic Backplate (scaled 1:2.5 -> 104 x 120 units)
    px0, py0, px1, py1 = 22, 22, 126, 142
    box(ax2, px0, py0, px1, py1, fc="#ebedef", ec="#2c3e50", lw=2.0, zorder=2)
    ax2.text(74, 144, "260 mm W × 300 mm H Pneumatic Plate", ha="center", va="bottom",
             fontsize=7.3, fontweight="bold", color="#2c3e50")

    # Top row on plate: Shutoff + AW2000-02 FRL + Coalescer + QPM11
    box(ax2, 27, 108, 43, 132, fc="#f9e79f", ec="#7d6608", lw=1.0)
    ax2.text(35, 120, "Shutoff\nValve\n(Ø8 In)", ha="center", va="center", fontsize=6.0, fontweight="bold")

    box(ax2, 47, 94, 73, 134, fc="#2e86c1", ec="#1b4f72", lw=1.2)
    ax2.text(60, 114, "P01\nAW2000\nFRL\n(Gauge +\nDrain↓)", ha="center", va="center", fontsize=6.1, color="#fff", fontweight="bold")

    box(ax2, 77, 98, 97, 134, fc="#5dade2", ec="#1b4f72", lw=1.0, ls="--")
    ax2.text(87, 116, "0.01 µm\nOil\nFilter*", ha="center", va="center", fontsize=5.9, fontweight="bold")

    box(ax2, 101, 108, 121, 132, fc="#f4d03f", ec="#7d6608", lw=1.0)
    ax2.text(111, 120, "P03\nQPM11\nSwitch", ha="center", va="center", fontsize=6.0, fontweight="bold")

    # Middle row: 5-station solenoid manifold (4x 3V1-06 + 1x 5/2)
    box(ax2, 28, 60, 120, 86, fc="#d6eaf8", ec="#1f618d", lw=1.2)
    ax2.text(74, 83, "Manifold Block (6.0 bar) + 5× 24 V Solenoids + Silencers",
             ha="center", va="top", fontsize=6.1, color="#1b4f72", fontweight="bold")
    v_labels = ["V1\nDrawbar", "V2\nTaper", "V3\nSeal", "V4\nBlast", "V5\nATC 5/2"]
    for idx, vl in enumerate(v_labels):
        vx0 = 31 + idx * 17.5
        col = "#16a085" if idx == 2 else ("#7f8c8d" if idx == 4 else "#2980b9")
        box(ax2, vx0, 62, vx0 + 15.5, 78, fc=col, ec="#111", lw=0.9)
        ax2.text(vx0 + 7.75, 70, vl, ha="center", va="center", fontsize=5.5, color="#fff", fontweight="bold")

    # Lower row: 1.0 bar Air-Seal Mini-Regulator + Bulkhead Push-Fit Strip + 24 V Terminal Strip
    box(ax2, 28, 30, 62, 52, fc="#d1f2eb", ec="#117864", lw=1.1)
    ax2.text(45, 41, "Air-Seal Mini-Reg*\n(1.0 bar + Gauge)", ha="center", va="center", fontsize=5.9, color="#0e6251", fontweight="bold")

    box(ax2, 68, 30, 120, 52, fc="#eafaf1", ec="#1e8449", lw=1.1)
    ax2.text(94, 41, "24 V DIN Terminal Strip\n+ 5× Flyback Diodes (1N4007)\n→ Single 24 V Cable to Zone 3",
             ha="center", va="center", fontsize=5.8, color="#145a32", fontweight="bold")

    # External arrows showing connections
    arrow(ax2, (6, 120), (27, 120), "#1f618d", lw=2.2)
    ax2.text(13, 125, "Shop Air", ha="center", va="bottom", fontsize=6.2, color="#1b4f72", fontweight="bold")

    arrow(ax2, (120, 70), (144, 70), "#1f618d", lw=2.2)
    ax2.text(135, 74, "4× Ø6 PU\nto Drag Chain", ha="center", va="bottom", fontsize=6.0, color="#1b4f72", fontweight="bold")

    arrow(ax2, (94, 30), (94, 8), "#27ae60", lw=2.0)
    ax2.text(94, 5, "Single 24 V Multi-Core Cable → Electronics Cabinet Zone 3 DC Gland",
             ha="center", va="top", fontsize=6.3, color="#145a32", fontweight="bold")

    # Footnote for items not yet in BOM
    fig.text(
        0.5, 0.015,
        "* Items marked with an asterisk (0.01 µm coalescing oil filter, 1.0 bar air-seal mini-regulator, lockable shutoff) are recommended add-ons not yet in docs/bom.csv (not priced).",
        ha="center", va="bottom", fontsize=7.6, style="italic", color="#566573"
    )

    plt.tight_layout(rect=[0, 0.035, 1, 0.95])
    png = OUT / "v6_pneumatics.png"
    svg = OUT / "v6_pneumatics.svg"
    fig.savefig(png, dpi=160, bbox_inches="tight")
    fig.savefig(svg, bbox_inches="tight")
    plt.close(fig)
    print(f"Wrote {png} and {svg}")


if __name__ == "__main__":
    build()
