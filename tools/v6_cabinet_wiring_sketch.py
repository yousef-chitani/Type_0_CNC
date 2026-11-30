"""True-scale 500x500 mm Electronics Cabinet Layout with STRICT 3-Zone Isolation:
  - Zone 1 (Top-Left):  3-Phase VFD & Shielded Spindle Output (isolated by grounded EMC divider)
  - Zone 2 (Top-Right): Single-Phase 230 V AC Mains (Isolator in, MCBs, EMI Filter, Contactor, Pump Relay)
  - Zone 3 (Bottom):    Pure DC Only (48 V Star Power, 24 V Safety/Control, 5 V Diff. Step/Dir & Mesa 7I76EU)

Zero AC/3-phase wires enter the DC zone; zero 5 V signal wires enter the AC/VFD zones.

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
    fig, ax = plt.subplots(figsize=(14.0, 11.4), dpi=160)
    fig.patch.set_facecolor("#ffffff")
    ax.set_aspect("equal")
    ax.set_xlim(-130, 645)
    ax.set_ylim(-85, 595)
    ax.set_xlabel("Cabinet Width — along Bench Y (mm)   [Left = Front HMI Side (-Y), Right = Rear Side (+Y)]", fontsize=9.5)
    ax.set_ylabel("Cabinet Height — along Z (mm)   [Bottom = Flush on Bench Top Z=74, Top = E02 Mini-PC]", fontsize=9.5)
    ax.set_title(
        "Type_0_v6 Electronics Cabinet (500 × 500 × 200 mm): Strict 3-Zone Isolation + Diagonal Push-Pull Cooling",
        fontsize=12.5, fontweight="bold", pad=12
    )
    ax.grid(True, linestyle=":", alpha=0.25)

    # Outer 500x500 steel box & 450x465 backplate
    add_rect(ax, 0, 0, 500, 500, fc="#f4f6f7", ec="#2c3e50", lw=2.2, zorder=1)
    add_rect(ax, 25, 18, 475, 482, fc="#ffffff", ec="#7f8c8d", lw=0.9, ls="--", zorder=1)

    # =========================================================================
    # 3 STRICT ISOLATION ZONES (shaded backgrounds)
    # =========================================================================
    # Zone 1: 3-Phase VFD (Top-Left)
    add_rect(ax, 12, 248, 168, 488, fc="#f5eef8", ec="#7d3c98", lw=1.4, ls="--", alpha=0.65, zorder=1)
    ax.text(90, 476, "ZONE 1: 3-PHASE VFD", ha="center", va="top", fontsize=7.8, color="#6c3483", fontweight="bold", zorder=3)

    # Grounded steel EMC divider fin between Zone 1 (3φ) and Zone 2/3
    add_rect(ax, 168, 248, 174, 482, fc="#566573", ec="#1c2833", lw=1.0, zorder=5)
    ax.text(171, 365, "EMC Divider (PE)", ha="center", va="center", fontsize=6.2, color="#fff", rotation=90, fontweight="bold", zorder=6)

    # Zone 2: Single-Phase 230V AC Mains (Top-Right)
    add_rect(ax, 176, 336, 488, 488, fc="#fdedec", ec="#c0392b", lw=1.4, ls="--", alpha=0.65, zorder=1)
    ax.text(332, 476, "ZONE 2: SINGLE-PHASE 230V AC MAINS ONLY", ha="center", va="top", fontsize=7.8, color="#922b21", fontweight="bold", zorder=3)

    # Zone 3: Pure DC Only (Bottom half, Y = 12..236)
    add_rect(ax, 12, 12, 488, 236, fc="#eafaf1", ec="#1e8449", lw=1.4, ls="--", alpha=0.55, zorder=1)
    ax.text(250, 22, "ZONE 3: PURE DC ONLY (48V Power Left  →  24V Safety Center  →  5V Mesa Logic Far Right)",
            ha="center", va="bottom", fontsize=7.5, color="#145a32", fontweight="bold", zorder=3)

    # Slotted 25x25 cable ducts (strictly per-zone — no shared AC/DC ducts!)
    add_rect(ax, 180, 444, 475, 464, fc="#f5b7b1", ec="#c0392b", lw=0.7, alpha=0.55, zorder=2)   # 230V AC top duct
    add_rect(ax, 180, 206, 425, 228, fc="#d5f5e3", ec="#1e8449", lw=0.7, alpha=0.7, zorder=2)    # DC mid duct
    add_rect(ax, 28, 206, 174, 228, fc="#fdebd0", ec="#ca6f1e", lw=0.7, alpha=0.7, zorder=2)     # 48V duct
    add_rect(ax, 388, 42, 412, 206, fc="#d5f5e3", ec="#1e8449", lw=0.7, alpha=0.7, zorder=2)     # 5V/24V right vertical duct

    # =========================================================================
    # ZONE 1: 3-PHASE VFD (Top-Left, X = 28..153, Y = 280..453)
    # =========================================================================
    add_rect(ax, 28, 280, 153, 453, fc="#5b2c6f", ec="#1c2833", lw=1.3, zorder=4)
    ax.text(90.5, 367, "HY VFD 2.2 kW\n(125 × 173)\n\n1φ In (top-right)\n3φ U/V/W Out\n(bottom-left)\n\nRS-485 (top)",
            ha="center", va="center", fontsize=7.8, color="#fff", fontweight="bold", zorder=5)

    # =========================================================================
    # ZONE 2: SINGLE-PHASE 230V AC RAIL (Top-Right, Y = 350..438)
    # =========================================================================
    add_rect(ax, 182, 378, 476, 408, fc="#bdc3c7", ec="#7f8c8d", lw=0.7, zorder=3)  # Top DIN rail
    # 1. 20A EMI Filter (right beside VFD EMC divider!)
    add_rect(ax, 184, 352, 236, 434, fc="#7f8c8d", ec="#111", lw=1.1, zorder=4)
    ax.text(210, 393, "20A\nEMI\nFilter", ha="center", va="center", fontsize=7.2, color="#fff", fontweight="bold", zorder=5)
    # 2. ABB AF09 Contactor
    add_rect(ax, 242, 352, 287, 434, fc="#c0392b", ec="#111", lw=1.1, zorder=4)
    ax.text(264.5, 393, "ABB\nAF09\nCont.", ha="center", va="center", fontsize=7.2, color="#fff", fontweight="bold", zorder=5)
    # 3. 3x MCBs (C16 VFD, C6 48V, C6 24V)
    for k, ml in enumerate(["C16\nVFD", "C6\n48V", "C6\n24V"]):
        mx = 294 + k * 19
        add_rect(ax, mx, 356, mx + 18, 430, fc="#e74c3c", ec="#111", lw=0.9, zorder=4)
        ax.text(mx + 9, 393, ml, ha="center", va="center", fontsize=6.2, color="#fff", fontweight="bold", zorder=5)
    # 4. E23 Pump Relay (bridges AC top / 24V coil bottom)
    add_rect(ax, 358, 356, 374, 430, fc="#16a085", ec="#111", lw=1.0, zorder=4)
    ax.text(366, 393, "E23 Pump", ha="center", va="center", fontsize=6.0, color="#fff", rotation=90, fontweight="bold", zorder=5)
    # 5. 230V AC Wago 221 + Star PE Earth Busbar
    add_rect(ax, 382, 356, 472, 430, fc="#d4ac0d", ec="#111", lw=1.0, zorder=4)
    ax.text(427, 393, "230V Wago DIN\n+ Star PE Bar\n(Mains In / Pump)", ha="center", va="center", fontsize=6.8, color="#111", fontweight="bold", zorder=5)

    # =========================================================================
    # AC / DC BOUNDARY: DC PSUs (X = 195..345, Y = 238..332)
    # AC inputs face UP into Zone 2; DC outputs face DOWN into Zone 3!
    # =========================================================================
    add_rect(ax, 190, 274, 355, 298, fc="#bdc3c7", ec="#7f8c8d", lw=0.7, zorder=3)  # PSU DIN rail
    add_rect(ax, 198, 240, 284, 330, fc="#34495e", ec="#111", lw=1.2, zorder=4)
    ax.text(241, 285, "48V PSU\nSDR-480-48\nAC↑ | DC↓", ha="center", va="center", fontsize=7.2, color="#fff", fontweight="bold", zorder=5)
    add_rect(ax, 296, 240, 342, 330, fc="#2e86c1", ec="#111", lw=1.2, zorder=4)
    ax.text(319, 285, "24V\nEDR\n120\nAC↑\nDC↓", ha="center", va="center", fontsize=6.8, color="#fff", fontweight="bold", zorder=5)

    # =========================================================================
    # ZONE 3: PURE DC ONLY (Bottom, Y = 42..200)
    # =========================================================================
    # Bottom-Left: 4 x CL57T-V41 Drives (48 mm pitch)
    for i, dl in enumerate(["X", "Y1", "Y2", "Z"]):
        dx0 = 34 + i * 48
        add_rect(ax, dx0, 62, dx0 + 26.5, 178, fc="#2c3e50", ec="#111", lw=1.1, zorder=4)
        ax.text(dx0 + 13.25, 120, f"CL57T\nV4.1\n\n{dl}\n\nS3=5V", ha="center", va="center",
                fontsize=6.5, color="#fff", fontweight="bold", zorder=5)

    # Bottom-Center: 24V Safety & Control Rail (XPSAC5121 + 24V/0V + Z-Brake TVS)
    add_rect(ax, 246, 108, 378, 132, fc="#bdc3c7", ec="#7f8c8d", lw=0.7, zorder=3)
    add_rect(ax, 252, 70, 280, 172, fc="#f4d03f", ec="#111", lw=1.1, zorder=4)
    ax.text(266, 121, "E06\nXPS\nAC\n5121", ha="center", va="center", fontsize=6.2, color="#111", fontweight="bold", zorder=5)
    add_rect(ax, 288, 76, 336, 166, fc="#5dade2", ec="#111", lw=1.0, zorder=4)
    ax.text(312, 121, "24V/0V\nWago\n+ 2A Fuse\n(VFIELD)", ha="center", va="center", fontsize=6.0, color="#111", fontweight="bold", zorder=5)
    add_rect(ax, 342, 76, 374, 166, fc="#85c1e9", ec="#111", lw=1.0, zorder=4)
    ax.text(358, 121, "Z-Brk\n+TVS\nE25", ha="center", va="center", fontsize=6.0, color="#111", fontweight="bold", zorder=5)

    # Bottom-Right: Mesa 7I76EU on right inner DIN3 rail (MAX distance from VFD!)
    add_rect(ax, 424, 42, 486, 200, fc="#27ae60", ec="#145a32", lw=1.3, zorder=4)
    ax.text(455, 121, "Mesa\n7I76EU\n(Side DIN)\n\nTB2 5V\nTB6 24V\nRJ45\n(>360 mm\nfrom VFD)", ha="center", va="center",
            fontsize=6.8, color="#fff", fontweight="bold", zorder=5)

    # Push-pull 120 mm filtered fans (cabinet sits flush on bench top — no bottom fans or battens!)
    # 1. Intake fan on lower-right (+Y rear wall, Y = 55..175)
    add_rect(ax, 500, 55, 518, 175, fc="#1f618d", ec="#111", lw=1.1, zorder=4)
    ax.text(526, 115, "120mm Intake Fan\n(filtered, cool air in)", ha="left", va="center", fontsize=7.2, color="#154360", fontweight="bold")
    # 2. Exhaust fan on top roof directly above HY VFD (X = 40..160)
    add_rect(ax, 40, 500, 160, 518, fc="#c0392b", ec="#111", lw=1.1, zorder=4)
    ax.text(100, 526, "120mm Exhaust Fan\n(hot VFD/PSU air out)", ha="center", va="bottom", fontsize=7.2, color="#922b21", fontweight="bold")

    # Subtle diagonal airflow arrows (bottom-right intake -> across drives/PSUs/VFD -> top-left exhaust)
    for (p0, p1) in [((498, 115), (390, 145)), ((340, 185), (230, 275)), ((185, 315), (100, 498))]:
        ax.annotate("", xy=p1, xytext=p0,
                    arrowprops=dict(arrowstyle="->", color="#3498db", lw=2.2, alpha=0.45), zorder=3)

    # Top-right: E02 Mini-PC sitting on solid roof directly above Mesa 7I76EU (clean arbitrary cutouts)
    add_rect(ax, 250, 500, 450, 550, fc="#212f3d", ec="#111", lw=1.2, zorder=4)
    ax.text(350, 525, "E02 Mini-PC (on top-right roof)\nEthernet ↓ 7I76EU | USB-RS485 → VFD",
            ha="center", va="center", fontsize=7.3, color="#fff", fontweight="bold", zorder=5)
    ax.text(250, -18, "Cabinet sits FLUSH on bench top (Z = +74..+574, no 30 mm battens needed)",
            ha="center", va="top", fontsize=7.5, color="#2c3e50", style="italic")

    # External Gland Ports (strictly separated by voltage class!)
    add_rect(ax, -122, 248, -18, 315, fc="#f5eef8", ec="#7d3c98", lw=1.2, zorder=4)
    ax.text(-70, 281, "3φ Gland\n(Dedicated)\nSpindle Cable\n(<60mm inside)", ha="center", va="center", fontsize=6.8, color="#6c3483", fontweight="bold", zorder=5)

    add_rect(ax, 518, 352, 632, 448, fc="#fdedec", ec="#c0392b", lw=1.2, zorder=4)
    ax.text(575, 400, "1φ 230V AC Glands\n• Mains In (63A Iso)\n• Pump 240V Out\n(Zero DC overlap)", ha="center", va="center", fontsize=6.8, color="#922b21", fontweight="bold", zorder=5)

    add_rect(ax, -122, 48, -18, 175, fc="#eafaf1", ec="#1e8449", lw=1.2, zorder=4)
    ax.text(-70, 111, "DC Glands\n(Lower -X/-Y)\n• 4× Motor+Enc\n• HMI E-Stop\n• Homing/Flow\n• Z-Brake 24V", ha="center", va="center", fontsize=6.8, color="#145a32", fontweight="bold", zorder=5)

    add_rect(ax, 518, 22, 632, 92, fc="#d1f2eb", ec="#117864", lw=1.2, zorder=4)
    ax.text(575, 57, "Pneumatic 24V Gland\n(→ Right Bench Panel)\n• 5× Solenoid Coils\n• ISE30A + 2× Reeds", ha="center", va="center", fontsize=6.5, color="#0e6251", fontweight="bold", zorder=5)

    # =========================================================================
    # COLOR-CODED ISOLATED WIRE ROUTING (ZERO AC/DC CROSSOVERS!)
    # =========================================================================
    # 1. PURPLE: 3-Phase VFD Output (straight out dedicated left gland, <60 mm!)
    wire(ax, [(48, 280), (48, 265), (-18, 265)], "#7d3c98", lw=3.0, label="3-Phase VFD → Spindle (Zone 1 ONLY, dedicated gland)")

    # 2. RED: Single-Phase 230V AC Mains (STRICTLY above Y = 330, never enters Zone 3!)
    wire(ax, [(518, 415), (472, 415)], "#e74c3c", lw=2.4, label="1-Phase 230V AC Mains (Zone 2 ONLY — stays above Y=330)")
    wire(ax, [(427, 430), (427, 456), (303, 456), (303, 430)], "#e74c3c", lw=2.1)   # Mains -> MCBs
    wire(ax, [(303, 456), (341, 456), (341, 430)], "#e74c3c", lw=2.1)               # Bus to C6s
    wire(ax, [(303, 356), (303, 344), (264, 344), (264, 352)], "#e74c3c", lw=2.0)   # C16 -> Contactor
    wire(ax, [(242, 393), (236, 393)], "#e74c3c", lw=2.2)                           # Contactor -> EMI Filter
    wire(ax, [(184, 410), (153, 410)], "#e74c3c", lw=2.2)                           # EMI Filter -> VFD 1φ In (short hop across divider)
    wire(ax, [(264, 352), (241, 352), (241, 330)], "#e74c3c", lw=1.9, ls="--")      # Contactor -> 48V PSU AC In
    wire(ax, [(341, 356), (341, 340), (319, 340), (319, 330)], "#c0392b", lw=1.9, ls=":")  # Always-on C6 -> 24V EDR-120 AC In
    wire(ax, [(366, 430), (366, 450), (518, 450)], "#c0392b", lw=1.8, ls="-.")      # E23 Pump 240V Out

    # 3. ORANGE: 48V DC Star-Wired Motor Power (Zone 3 left, straight down from SDR-480-48!)
    wire(ax, [(241, 240), (241, 222), (47, 222), (47, 178)], "#e67e22", lw=2.3, label="48V DC Star-Wired to 4× CL57T (Zone 3 Left)")
    for dx in (95, 143, 191):
        wire(ax, [(241, 222), (dx, 222), (dx, 178)], "#e67e22", lw=2.0)

    # 4. BLUE: 24V DC Always-On Control, Safety Chain & Field I/O (Zone 3 center/right)
    wire(ax, [(319, 240), (319, 214), (312, 214), (312, 166)], "#2980b9", lw=2.2, label="24V DC Always-On Safety & I/O (Zone 3 Center/Right)")
    wire(ax, [(312, 214), (266, 214), (266, 172)], "#2980b9", lw=2.0)               # 24V -> XPSAC5121
    wire(ax, [(312, 214), (455, 214), (455, 200)], "#2980b9", lw=2.0)               # Direct 2A-fused VFIELD -> Mesa 7I76EU
    wire(ax, [(266, 172), (266, 232), (366, 232), (366, 356)], "#2980b9", lw=1.6, ls="--")  # 24V coil to E23 / Contactor (pure 24V coil)
    wire(ax, [(266, 232), (266, 352)], "#2980b9", lw=1.6, ls="--")                  # XPSAC5121 13-14 -> Contactor coil
    wire(ax, [(-18, 155), (20, 155), (20, 48), (266, 48), (266, 70)], "#2980b9", lw=1.7, ls="-.")  # HMI E-stop & Reset
    wire(ax, [(486, 57), (518, 57)], "#117864", lw=2.1, ls="-")                    # Mesa TB6 24V -> Pneumatic Panel (Option 2)

    # 5. GREEN: 5V Differential Step/Dir, Encoders, Ethernet & USB-RS485 (pure low-voltage!)
    wire(ax, [(424, 121), (400, 121), (400, 209), (47, 209), (47, 178)], "#27ae60", lw=2.0, label="5V Diff. Step/Dir (TB2→CL57T) + Encoders + Eth/RS485")
    for dx in (95, 143, 191):
        wire(ax, [(400, 209), (dx, 209), (dx, 178)], "#27ae60", lw=1.8)
    # Motor + encoder cables out lower-left DC gland
    wire(ax, [(47, 62), (47, 38), (-18, 38)], "#1e8449", lw=2.0)
    for dx in (95, 143, 191):
        wire(ax, [(dx, 62), (dx, 38), (47, 38)], "#1e8449", lw=1.6)
    # Ethernet Mini-PC (top-right) -> Mesa 7I76EU (straight down!) & USB-RS485 -> VFD
    wire(ax, [(430, 500), (430, 490), (492, 490), (492, 200)], "#16a085", lw=1.9, ls="--")
    wire(ax, [(270, 500), (270, 488), (110, 488), (110, 453)], "#16a085", lw=1.9, ls=":")

    ax.legend(loc="lower center", bbox_to_anchor=(0.48, -0.15), ncol=2, frameon=True, fontsize=8)

    notes = (
        "3-ZONE ISOLATION & COOLING:\n"
        "1. 3-PHASE (Zone 1, Top-Left):\n"
        "   VFD + <60 mm shielded spindle exit.\n"
        "   Grounded steel EMC fin at X = 171.\n"
        "2. 1-PHASE 230V AC (Zone 2, Top-Right):\n"
        "   All MCBs, EMI filter, Contactor, Wagos\n"
        "   stay strictly above Y = 330 mm.\n"
        "3. PURE DC (Zone 3, Bottom Half):\n"
        "   Zero 230V AC or 3φ wires anywhere.\n"
        "   Mesa 7I76EU sits >360 mm from VFD.\n"
        "4. COOLING (Diagonal Push-Pull):\n"
        "   120mm intake (lower-right) → drives/\n"
        "   PSUs/VFD → 120mm exhaust (top-left)."
    )
    ax.text(516, 255, notes, ha="left", va="center", fontsize=7.4, color="#1c2833",
            bbox=dict(boxstyle="round,pad=0.5", fc="#fdfefe", ec="#2c3e50", lw=1.0), zorder=10)

    plt.tight_layout()
    png = OUT / "v6_cabinet_wiring.png"
    svg = OUT / "v6_cabinet_wiring.svg"
    fig.savefig(png, dpi=160, bbox_inches="tight")
    fig.savefig(svg, bbox_inches="tight")
    plt.close(fig)
    print(f"Wrote {png} and {svg}")


if __name__ == "__main__":
    build()
