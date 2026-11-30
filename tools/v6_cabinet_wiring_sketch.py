"""True-scale 500x500 mm Electronics Cabinet Layout & Color-Coded Wire Routing Sketch
for Type_0_v6 (Electronics Stack v3 + 4x CL57T-V41 + Mesa 7I76EU + XPSAC5121 + MCBs + E23).

Run: $env:PYTHONUTF8=1; python tools/v6_cabinet_wiring_sketch.py
Outputs: docs/sketches/v6_cabinet_wiring.png and .svg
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


def wire(ax, pts, color, lw=2.0, ls="-", label=None, zorder=8):
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    ax.plot(xs, ys, color=color, linewidth=lw, linestyle=ls, solid_capstyle="round",
            solid_joinstyle="round", label=label, zorder=zorder)


def build():
    fig, ax = plt.subplots(figsize=(13.5, 11.2), dpi=160)
    fig.patch.set_facecolor("#ffffff")
    ax.set_aspect("equal")
    ax.set_xlim(-125, 635)
    ax.set_ylim(-85, 595)
    ax.set_xlabel("Cabinet Width — along Bench Y (mm)   [Left = Front HMI Side (-Y), Right = Rear Side (+Y)]", fontsize=9.5)
    ax.set_ylabel("Cabinet Height — along Z (mm)   [Bottom = Bench Top +30 mm, Top = E02 Mini-PC]", fontsize=9.5)
    ax.set_title(
        "Type_0_v6 Electronics Cabinet (500 × 500 × 200 mm): Component Layout & EMI-Separated Wire Routing",
        fontsize=12.5, fontweight="bold", pad=12
    )
    ax.grid(True, linestyle=":", alpha=0.3)

    # Outer 500x500 steel box (0..500, 0..500) & 450x465 backplate (25..475, 17.5..482.5)
    add_rect(ax, 0, 0, 500, 500, fc="#eef1f4", ec="#2c3e50", lw=2.2, zorder=1)
    add_rect(ax, 25, 18, 475, 482, fc="#f8f9fa", ec="#7f8c8d", lw=1.0, ls="--", zorder=1)

    # 25x25 mm slotted cable ducts (grey shaded channels)
    ducts = [
        (25, 442, 475, 467, "Top 25×25 Duct (230V Mains / VFD)"),
        (25, 208, 475, 233, "Mid 25×25 Duct (48V / 24V / 5V)"),
        (48, 28, 73, 208, ""),     # Left vertical duct
        (412, 28, 437, 208, ""),   # Right vertical duct (next to 7I76EU)
    ]
    for x0, y0, x1, y1, lbl in ducts:
        add_rect(ax, x0, y0, x1, y1, fc="#d5dbdb", ec="#7f8c8d", lw=0.8, alpha=0.85, zorder=2)
        if lbl:
            ax.text((x0 + x1) / 2, (y0 + y1) / 2, lbl, ha="center", va="center",
                    fontsize=7, color="#2c3e50", style="italic", zorder=3)

    # =========================================================================
    # UPPER ZONE (Y = 240..438): VFD, DC PSUs, Mains Filter & Contactor
    # =========================================================================
    # HY VFD (top-left: 125 x 173)
    add_rect(ax, 30, 255, 155, 428, fc="#5d6d7e", ec="#1c2833", lw=1.3, zorder=4)
    ax.text(92.5, 342, "HY VFD\n2.2 kW\n(125×173)\n\n230V → 3φ\nSpindle\n+ RS-485", ha="center", va="center",
            fontsize=8, color="#fff", fontweight="bold", zorder=5)

    # DC PSU DIN Rail (middle: SDR-480-48 + EDR-120-24)
    add_rect(ax, 175, 340, 345, 375, fc="#bdc3c7", ec="#7f8c8d", lw=0.7, zorder=3)  # DIN rail
    add_rect(ax, 180, 290, 266, 415, fc="#34495e", ec="#111", lw=1.2, zorder=4)
    ax.text(223, 352, "48V PSU\nSDR-480-48\n(85.5×125)\n[Contactor]", ha="center", va="center",
            fontsize=7.3, color="#fff", fontweight="bold", zorder=5)
    add_rect(ax, 274, 290, 314, 415, fc="#2e86c1", ec="#111", lw=1.2, zorder=4)
    ax.text(294, 352, "24V\nEDR\n120\n(5A)\n[ON]", ha="center", va="center",
            fontsize=6.8, color="#fff", fontweight="bold", zorder=5)

    # Top-Right Safety+Distro DIN Rail (EMI Filter + ABB AF09 Contactor + Wagos)
    add_rect(ax, 360, 250, 470, 428, fc="#ebedef", ec="#95a5a6", lw=0.8, ls=":", zorder=3)
    add_rect(ax, 370, 368, 459, 420, fc="#7f8c8d", ec="#111", lw=1.1, zorder=4)
    ax.text(414.5, 394, "20A EMI Filter", ha="center", va="center", fontsize=7.5, color="#fff", fontweight="bold", zorder=5)
    add_rect(ax, 370, 305, 456, 355, fc="#c0392b", ec="#111", lw=1.1, zorder=4)
    ax.text(413, 330, "ABB AF09\nContactor", ha="center", va="center", fontsize=7.5, color="#fff", fontweight="bold", zorder=5)
    add_rect(ax, 370, 258, 456, 294, fc="#d4ac0d", ec="#111", lw=1.0, zorder=4)
    ax.text(413, 276, "Wago 221 DIN", ha="center", va="center", fontsize=7, color="#111", fontweight="bold", zorder=5)

    # =========================================================================
    # LOWER ZONE (Y = 45..200): 4x CL57T-V41 + NEW Safety/MCB Rail + Mesa 7I76EU
    # =========================================================================
    # 4 x CL57T-V41 Drives (26.5 W x 116 H @ 48 mm pitch)
    drive_labels = ["X", "Y1", "Y2", "Z"]
    for i, dl in enumerate(drive_labels):
        dx0 = 88 + i * 48
        add_rect(ax, dx0, 62, dx0 + 26.5, 178, fc="#2c3e50", ec="#111", lw=1.1, zorder=4)
        ax.text(dx0 + 13.25, 120, f"CL57T\nV4.1\n\n{dl}\n\nS3=5V", ha="center", va="center",
                fontsize=6.6, color="#fff", fontweight="bold", zorder=5)

    # NEW 120 mm DIN Rail in the 132 mm freed space (X = 278..402, Y = 62..178)
    add_rect(ax, 276, 56, 404, 184, fc="#fef9e7", ec="#d4ac0d", lw=1.3, ls="--", zorder=3)
    ax.text(340, 192, "NEW Safety & MCB DIN Rail (120 mm)", ha="center", va="bottom",
            fontsize=7.3, color="#9a7d0a", fontweight="bold", zorder=5)
    # 3 x MCBs (C16, C6, C6 = 54 mm)
    for k, ml in enumerate(["C16\nVFD", "C6\n48V", "C6\n24V"]):
        mx = 282 + k * 18
        add_rect(ax, mx, 78, mx + 17, 162, fc="#e74c3c", ec="#111", lw=0.9, zorder=4)
        ax.text(mx + 8.5, 120, ml, ha="center", va="center", fontsize=6, color="#fff", fontweight="bold", zorder=5)
    # XPSAC5121 safety relay (22.5 mm)
    add_rect(ax, 340, 72, 362.5, 168, fc="#f4d03f", ec="#111", lw=1.0, zorder=4)
    ax.text(351.25, 120, "E06\nXPS\nAC\n5121", ha="center", va="center", fontsize=5.8, color="#111", fontweight="bold", zorder=5)
    # E23 Pump relay (8 mm) + TVS/24V terms
    add_rect(ax, 366, 78, 376, 162, fc="#16a085", ec="#111", lw=0.9, zorder=4)
    ax.text(371, 120, "E23", ha="center", va="center", fontsize=5.5, color="#fff", rotation=90, fontweight="bold", zorder=5)
    add_rect(ax, 380, 78, 399, 162, fc="#5dade2", ec="#111", lw=0.9, zorder=4)
    ax.text(389.5, 120, "24V\n+TVS", ha="center", va="center", fontsize=5.5, color="#111", fontweight="bold", zorder=5)

    # Mesa 7I76EU on right inner wall (side DIN3 rail, X = 445..495, Y = 35..200)
    add_rect(ax, 448, 35, 492, 200, fc="#27ae60", ec="#145a32", lw=1.3, zorder=4)
    ax.text(470, 118, "Mesa\n7I76EU\n(Side DIN)\n\nTB2 5V\nTB6 24V\nRJ45", ha="center", va="center",
            fontsize=7, color="#fff", fontweight="bold", zorder=5)

    # Bottom 2 x 120 mm intake fans (on bottom wall Y = 0)
    add_rect(ax, 95, -16, 215, 0, fc="#34495e", ec="#111", lw=1.0, zorder=4)
    add_rect(ax, 275, -16, 395, 0, fc="#34495e", ec="#111", lw=1.0, zorder=4)
    ax.text(155, -24, "120mm Intake Fan 1 (filtered)", ha="center", va="top", fontsize=7, color="#2c3e50")
    ax.text(335, -24, "120mm Intake Fan 2 (filtered)", ha="center", va="top", fontsize=7, color="#2c3e50")

    # Top: Blanked old cutouts + E02 Mini-PC sitting on top of cabinet!
    add_rect(ax, 40, 500, 240, 550, fc="#212f3d", ec="#111", lw=1.2, zorder=4)
    ax.text(140, 525, "E02 Mini-PC (on top of cabinet)\nEthernet → 7I76EU | USB-RS485 → VFD",
            ha="center", va="center", fontsize=7.5, color="#fff", fontweight="bold", zorder=5)
    add_rect(ax, 270, 500, 460, 508, fc="#95a5a6", ec="#2c3e50", lw=1.0, zorder=4)
    ax.text(365, 514, "Blanking plate over old Switch/Isolator cutouts", ha="center", va="bottom", fontsize=7, color="#555")

    # External side callouts: Left (-Y HMI Panel) & Right (+Y / Machine -X Glands)
    add_rect(ax, -115, 360, -18, 465, fc="#fdedec", ec="#c0392b", lw=1.1, zorder=4)
    ax.text(-66.5, 412, "Front HMI\nControl Panel\n(-Y side)\n63A Isolator\nE-Stop / Reset\nVFD Keypad",
            ha="center", va="center", fontsize=7, color="#78281f", fontweight="bold", zorder=5)

    add_rect(ax, -115, 55, -18, 195, fc="#ebf5fb", ec="#1f618d", lw=1.1, zorder=4)
    ax.text(-66.5, 125, "Machine Glands\n(-X back wall)\n4× Motor + Enc\nSpindle 3φ\nHoming Sensors\nPump 240V",
            ha="center", va="center", fontsize=7, color="#154360", fontweight="bold", zorder=5)

    # =========================================================================
    # COLOR-CODED WIRE ROUTING THROUGH THE 25x25 DUCTS
    # =========================================================================
    # 1. RED: 230V AC Mains & VFD 3-phase (strictly upper/left ducts!)
    wire(ax, [(-18, 440), (35, 440), (35, 458), (291, 458), (291, 162)], "#e74c3c", lw=2.3, label="230V AC Mains / VFD 3φ (Upper/Left — isolated from 5V)")
    wire(ax, [(291, 458), (414, 458), (414, 420)], "#e74c3c", lw=2.1)               # C16 -> EMI Filter
    wire(ax, [(414, 368), (414, 355)], "#e74c3c", lw=2.1)                           # EMI -> Contactor
    wire(ax, [(370, 330), (355, 330), (355, 452), (92, 452), (92, 428)], "#e74c3c", lw=2.1)  # Contactor -> VFD
    wire(ax, [(355, 330), (223, 330), (223, 290)], "#e74c3c", lw=1.8, ls="--")      # Contactor -> 48V PSU
    wire(ax, [(327, 162), (327, 224), (294, 224), (294, 290)], "#c0392b", lw=1.8, ls=":")    # Always-on C6 -> 24V EDR-120
    wire(ax, [(60, 255), (60, 145), (-18, 145)], "#922b21", lw=2.6)                 # VFD 3φ shielded spindle cable out

    # 2. ORANGE: 48V DC Star-wired Motor Power (SDR-480-48 -> 4x CL57T, separate pairs!)
    wire(ax, [(223, 290), (223, 226), (101, 226), (101, 178)], "#e67e22", lw=2.2, label="48V DC Star-Wired to 4× CL57T (no daisy-chain)")
    for dx in (149, 197, 245):
        wire(ax, [(223, 226), (dx, 226), (dx, 178)], "#e67e22", lw=2.0)

    # 3. BLUE: 24V DC Always-On Control, Safety Chain (XPSAC5121) & Field I/O
    wire(ax, [(294, 290), (294, 218), (351, 218), (351, 168)], "#2980b9", lw=2.1, label="24V DC Always-On (XPSAC5121, VFIELD, Z-Brake, E23)")
    wire(ax, [(351, 218), (470, 218), (470, 200)], "#2980b9", lw=2.0)               # 24V VFIELD direct to Mesa 7I76EU
    wire(ax, [(351, 218), (351, 330), (370, 330)], "#2980b9", lw=1.7, ls="--")      # XPSAC5121 -> Contactor coil
    wire(ax, [(-18, 395), (12, 395), (12, 218), (351, 218)], "#2980b9", lw=1.7, ls="-.")  # E-Stop/Reset from HMI

    # 4. GREEN: 5V Differential Step/Dir (TB2 -> CL57T), Encoders, Ethernet & USB-RS485
    wire(ax, [(448, 118), (424, 118), (424, 212), (101, 212), (101, 178)], "#27ae60", lw=2.0, label="5V Diff. Step/Dir (TB2→CL57T) + Encoders + Eth/RS485")
    for dx in (149, 197, 245):
        wire(ax, [(424, 212), (dx, 212), (dx, 178)], "#27ae60", lw=1.8)
    # Motor + encoder cables out to machine (-X)
    wire(ax, [(101, 62), (101, 42), (-18, 42)], "#1e8449", lw=2.0)
    for dx in (149, 197, 245):
        wire(ax, [(dx, 62), (dx, 42), (101, 42)], "#1e8449", lw=1.6)
    # Ethernet Mini-PC -> Mesa 7I76EU & USB-RS485 Mini-PC -> VFD
    wire(ax, [(210, 500), (210, 474), (485, 474), (485, 200)], "#16a085", lw=1.9, ls="--")
    wire(ax, [(92, 500), (92, 428)], "#16a085", lw=1.9, ls=":")

    # Legend & EMI rules box on right side
    ax.legend(loc="lower right", bbox_to_anchor=(1.0, -0.14), ncol=2, frameon=True, fontsize=8)
    notes = (
        "KEY WIRING RULES (docs/electrical.md):\n"
        "• 230V AC & VFD 3φ stay top/left; 5V Step/Dir stays bottom/right\n"
        "• CL57T-V41: flip S3 → 5V, S1 → A–F (5A RMS), SW8 = OFF (all 4)\n"
        "• 48V PSU: star-wire 4 separate pairs to CL57T (no daisy-chain)\n"
        "• 24V EDR-120: ALWAYS ON (upstream of contactor); 2A fuse to VFIELD\n"
        "• Z-Brake: Mesa OUT1 → XPSAC5121 (23–24) → Brake + P6KE33CA TVS\n"
        "• Cable screens grounded at cabinet end ONLY (star earth)"
    )
    ax.text(512, 310, notes, ha="left", va="center", fontsize=7.6, color="#1c2833",
            bbox=dict(boxstyle="round,pad=0.5", fc="#fdfefe", ec="#5d6d7e", lw=1.0), zorder=10)

    plt.tight_layout()
    png = OUT / "v6_cabinet_wiring.png"
    svg = OUT / "v6_cabinet_wiring.svg"
    fig.savefig(png, dpi=160, bbox_inches="tight")
    fig.savefig(svg, bbox_inches="tight")
    plt.close(fig)
    print(f"Wrote {png} and {svg}")


if __name__ == "__main__":
    build()
