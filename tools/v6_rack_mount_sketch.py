"""True-Scale Concept Sketch: 19" Rack-Mount Slide-Out Electronics (3U DC + 4U AC/VFD)
inside the Type_0_v6 Sealed Upper Bay (886 Y x 430 X x 350 Z).

Architecture:
  - Standard EIA-310 19" rack rails (482.6 mm wide, 7U = 311 mm tall) inside the sealed +ΔP upper bay
  - Two short-depth (350 mm) slide-out steel rack chassis with front handles & front-face connectors:
      * TOP 3U (430 W x 350 D x 133 H): Pure DC / Control (Mesa 7I76EU, 4x CL57T, XPSAC5121, E02 Mini-PC)
      * BOT 4U (430 W x 350 D x 178 H): 230V AC / PSUs / HY VFD (with internal grounded steel EMC divider)
  - 65 mm clear zone between rack faceplates (X=710) and gasketed +X service door (X=795) for front plugs/handles
  - 340 mm wide front cable-riser bay (Y=-88..250) behind the 27" monitor for clean drops through Z=528 bulkhead

Run: $env:PYTHONUTF8=1; python tools/v6_rack_mount_sketch.py
Outputs: docs/sketches/v6_rack_mount_3u4u.png and .svg
"""
import pathlib
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.gridspec import GridSpec

OUT = pathlib.Path(__file__).resolve().parent.parent / "docs" / "sketches"
OUT.mkdir(parents=True, exist_ok=True)


def rect(ax, x0, y0, x1, y1, fc="none", ec="#222", lw=1.0, ls="-", alpha=1.0, zorder=2):
    r = patches.Rectangle(
        (x0, y0), x1 - x0, y1 - y0,
        facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls, alpha=alpha, zorder=zorder
    )
    ax.add_patch(r)
    return r


def build():
    fig = plt.figure(figsize=(18.5, 10.6), dpi=160)
    fig.patch.set_facecolor("#ffffff")
    fig.suptitle(
        "Type_0_v6 Concept: 19\" Slide-Out Rack Enclosure (3U Pure DC + 4U AC/PSU/VFD Short-Depth 350 mm Chassis)",
        fontsize=13.2, fontweight="bold", y=0.978
    )

    gs = GridSpec(2, 2, figure=fig, width_ratios=[1.22, 1.0], height_ratios=[1.05, 1.0],
                  wspace=0.18, hspace=0.30, left=0.05, right=0.975, top=0.922, bottom=0.06)

    ax_elev = fig.add_subplot(gs[0, 0])  # Top-left: Elevation looking -X (Y vs Z)
    ax_sec  = fig.add_subplot(gs[0, 1])  # Top-right: Cross-section showing slide-out +350 mm (X vs Z)
    ax_3u   = fig.add_subplot(gs[1, 0])  # Bottom-left: 3U Pure DC internal floorplan (430x350)
    ax_4u   = fig.add_subplot(gs[1, 1])  # Bottom-right: 4U AC/PSU/VFD internal floorplan (430x350)

    # =========================================================================
    # PANEL A: ELEVATION LOOKING -X THROUGH OPEN +X SERVICE DOOR (Y vs Z)
    # =========================================================================
    ax_elev.set_xlim(-115, 825)
    ax_elev.set_ylim(505, 912)
    ax_elev.set_aspect("equal")
    ax_elev.grid(True, linestyle=":", alpha=0.25)
    ax_elev.set_xlabel("Bench Y (mm)   [Front HMI / 27\" Monitor (-Y)  →  Rear ACP Wall (+Y)]", fontsize=8.8)
    ax_elev.set_ylabel("World Z (mm)", fontsize=8.8)
    ax_elev.set_title("A. Front Faceplate Elevation (Inside Sealed +X Service Door — 7U Rack Stack + Front Cable Chase)",
                      fontsize=10.2, fontweight="bold", pad=7)

    # Outer 2020 frame + sealed Z=528 floor
    rect(ax_elev, -100, 520, 810, 894, fc="#f8f9f9", ec="#2c3e50", lw=1.6, zorder=1)
    rect(ax_elev, -80, 540, 790, 874, fc="#ffffff", ec="#95a5a6", lw=0.9, ls=":", zorder=1)
    rect(ax_elev, -80, 528, 790, 534, fc="#2e86c1", ec="#1b4f72", lw=1.2, zorder=2)

    # Front spare/cable-riser bay (Y=-80..255, 335 mm wide!)
    rect(ax_elev, -75, 542, 248, 868, fc="#fef9e7", ec="#d4ac0d", lw=1.1, ls="--", alpha=0.65, zorder=2)
    ax_elev.text(86, 790, "335 mm WIDE\nFRONT CABLE CHASE\n& SERVICE ZONE\n\n• Clean drops from front\n  rack plugs down through\n  Z=528 sealed floor\n• Extra room for spare\n  modules / Mini-PC",
                 ha="center", va="center", fontsize=6.6, color="#7d6608", fontweight="bold", zorder=3)
    # Cable chase drop arrow into Z=528 bulkhead
    ax_elev.annotate("", xy=(86, 515), xytext=(86, 615),
                     arrowprops=dict(arrowstyle="->", color="#b7950b", lw=2.2), zorder=4)
    ax_elev.text(86, 622, "Sealed Floor Pass-Through", ha="center", va="bottom", fontsize=6.0, color="#7d6608", fontweight="bold")

    # 19" Rack Vertical Posts (482.6 mm wide -> Y = 270..752.6, 7U = 311 mm -> Z = 545..856)
    rect(ax_elev, 270, 540, 290, 868, fc="#566573", ec="#111", lw=1.0, zorder=3)
    rect(ax_elev, 732.6, 540, 752.6, 868, fc="#566573", ec="#111", lw=1.0, zorder=3)

    # TOP 3U CHASSIS (Pure DC / Control: Z = 723..856, Y = 270..752.6)
    rect(ax_elev, 270, 723, 752.6, 856, fc="#eafaf1", ec="#1e8449", lw=1.8, zorder=4)
    # Rack handles on left/right ears
    rect(ax_elev, 276, 750, 286, 830, fc="#2c3e50", ec="#111", lw=0.9, zorder=5)
    rect(ax_elev, 736.6, 750, 746.6, 830, fc="#2c3e50", ec="#111", lw=0.9, zorder=5)
    ax_elev.text(511, 848, "3U PURE DC / CONTROL DRAWER (133 mm H) — Grounded Steel Faraday Box",
                 ha="center", va="top", fontsize=6.8, color="#145a32", fontweight="bold", zorder=5)

    # Front-face connectors on 3U drawer
    # 8x Motor/Enc DT plugs along top row
    for i, lbl in enumerate(["X-M", "X-E", "Y1-M", "Y1-E", "Y2-M", "Y2-E", "Z-M", "Z-E"]):
        cx = 312 + i * 44
        rect(ax_elev, cx - 16, 785, cx + 16, 822, fc="#1e8449" if i % 2 == 0 else "#117864", ec="#111", lw=0.8, zorder=5)
        ax_elev.text(cx, 803.5, lbl, ha="center", va="center", fontsize=5.2, color="#fff", fontweight="bold", zorder=6)
    # Lower row: HMI, Limits, Solenoids, HDMI, 48V/24V Umbilical IN
    row2_3u = [(330, "HMI\nDT-6P", "#27ae60"), (400, "Limits\nDT-12P", "#27ae60"),
               (470, "Sol/Brk\nDT-8P", "#2980b9"), (540, "NAHDMI", "#2c3e50"),
               (645, "48V/24V\nDC IN\n(Umbilical)", "#e67e22")]
    for cx, lbl, col in row2_3u:
        w = 34 if "Umbilical" in lbl else 26
        rect(ax_elev, cx - w, 735, cx + w, 774, fc=col, ec="#111", lw=0.8, zorder=5)
        ax_elev.text(cx, 754.5, lbl, ha="center", va="center", fontsize=5.1, color="#fff", fontweight="bold", zorder=6)

    # BOTTOM 4U CHASSIS (AC / PSUs / VFD: Z = 545..723, Y = 270..752.6)
    rect(ax_elev, 270, 545, 752.6, 723, fc="#fdedec", ec="#c0392b", lw=1.8, zorder=4)
    rect(ax_elev, 276, 585, 286, 685, fc="#2c3e50", ec="#111", lw=0.9, zorder=5)
    rect(ax_elev, 736.6, 585, 746.6, 685, fc="#2c3e50", ec="#111", lw=0.9, zorder=5)
    ax_elev.text(511, 714, "4U 230V AC / PSUs / 2.2 kW VFD DRAWER (178 mm H) — Separate Grounded Steel Box",
                 ha="center", va="top", fontsize=6.8, color="#922b21", fontweight="bold", zorder=5)

    # Front-face connectors on 4U drawer
    row_4u = [(345, "PowerCON\n230V IN", "#c0392b"), (425, "PowerCON\nPump OUT", "#e67e22"),
              (530, "M20 EMC\n3φ Spindle", "#7d3c98"), (645, "48V/24V\nDC OUT", "#d4ac0d")]
    for cx, lbl, col in row_4u:
        rect(ax_elev, cx - 32, 625, cx + 32, 675, fc=col, ec="#111", lw=0.9, zorder=5)
        ax_elev.text(cx, 650, lbl, ha="center", va="center", fontsize=5.6, color="#fff", fontweight="bold", zorder=6)
    # Front vent grille on 4U
    rect(ax_elev, 320, 562, 680, 608, fc="#f5eef8", ec="#566573", lw=0.9, ls=":", zorder=5)
    ax_elev.text(500, 585, "Perforated Front Cooling Louvres / Vent Slots", ha="center", va="center", fontsize=6.0, color="#566573", fontweight="bold", zorder=6)

    # Short inter-drawer DC jumper arrow between 4U DC OUT and 3U DC IN
    ax_elev.annotate("", xy=(645, 735), xytext=(645, 676),
                     arrowprops=dict(arrowstyle="<->", color="#d35400", lw=2.2), zorder=7)
    ax_elev.text(685, 705, "Short DC\nJumper", ha="left", va="center", fontsize=5.6, color="#a04000", fontweight="bold", zorder=7)

    # =========================================================================
    # PANEL B: CROSS-SECTION SHOWING 350 mm RACK DEPTH + SLIDE-OUT (+350 mm)
    # =========================================================================
    ax_sec.set_xlim(310, 1130)
    ax_sec.set_ylim(505, 912)
    ax_sec.set_aspect("equal")
    ax_sec.grid(True, linestyle=":", alpha=0.25)
    ax_sec.set_xlabel("World X (mm)   [Inside Sealed Cab 345..795  →  3U Drawer Slid Out +350 mm]", fontsize=8.6)
    ax_sec.set_ylabel("World Z (mm)", fontsize=8.8)
    ax_sec.set_title("B. Cross-Section: 350 mm Short-Depth Chassis + 65 mm Front Plug Clearance",
                     fontsize=10.2, fontweight="bold", pad=7)

    # Sealed upper bay shell
    rect(ax_sec, 325, 854, 345, 894, fc="#abebc6", ec="#145a32", lw=1.1, zorder=3)
    rect(ax_sec, 325, 520, 345, 560, fc="#abebc6", ec="#145a32", lw=1.1, zorder=3)
    rect(ax_sec, 775, 874, 795, 894, fc="#bdc3c7", ec="#2c3e50", lw=1.1, zorder=3)
    rect(ax_sec, 775, 520, 795, 540, fc="#bdc3c7", ec="#2c3e50", lw=1.1, zorder=3)
    rect(ax_sec, 345, 882, 775, 886, fc="#aed6f1", ec="#1b4f72", lw=1.1, zorder=3)
    rect(ax_sec, 345, 528, 775, 532, fc="#2e86c1", ec="#1b4f72", lw=1.3, zorder=3)
    # Gasketed door plane (dashed when open)
    rect(ax_sec, 795, 522, 801, 892, fc="#d6eaf8", ec="#1b4f72", lw=1.0, ls="--", alpha=0.5, zorder=2)
    ax_sec.text(808, 896, "Door Plane\n(X = 795)", ha="center", va="bottom", fontsize=6.0, color="#1b4f72", fontweight="bold")

    # 3U & 4U Chassis SEATED (X = 360..710, 350 mm deep!)
    rect(ax_sec, 360, 723, 710, 856, fc="#eafaf1", ec="#1e8449", lw=1.6, zorder=4)
    ax_sec.text(535, 789.5, "3U Pure DC Chassis\n(350 mm D × 133 mm H)\nSeated", ha="center", va="center",
                fontsize=6.8, color="#145a32", fontweight="bold", zorder=5)

    rect(ax_sec, 360, 545, 710, 723, fc="#fdedec", ec="#c0392b", lw=1.6, zorder=4)
    ax_sec.text(535, 634, "4U AC / PSU / VFD Chassis\n(350 mm D × 178 mm H)\nSeated", ha="center", va="center",
                fontsize=6.8, color="#922b21", fontweight="bold", zorder=5)

    # Front plugs & handles occupying X = 710..775 (65 mm clear before door at X = 795!)
    rect(ax_sec, 710, 745, 765, 835, fc="#27ae60", ec="#145a32", lw=0.9, alpha=0.75, zorder=5)
    rect(ax_sec, 710, 595, 775, 685, fc="#c0392b", ec="#78281f", lw=0.9, alpha=0.75, zorder=5)
    ax_sec.annotate("", xy=(795, 868), xytext=(710, 868),
                    arrowprops=dict(arrowstyle="<->", color="#1b4f72", lw=1.4), zorder=6)
    ax_sec.text(752.5, 872, "85 mm plug\n& handle zone", ha="center", va="bottom", fontsize=5.8, color="#1b4f72", fontweight="bold")

    # 3U Chassis SLID OUT (+350 mm -> X = 710..1060)
    rect(ax_sec, 745, 723, 1095, 856, fc="#d4efdf", ec="#1e8449", lw=1.4, ls="--", alpha=0.65, zorder=3)
    ax_sec.text(920, 789.5, "3U SLID OUT (+350 mm)\n• Open top lid on rails OR\n• Unclip & carry to bench!",
                ha="center", va="center", fontsize=6.6, color="#145a32", fontweight="bold", zorder=4)
    ax_sec.annotate("", xy=(900, 705), xytext=(720, 705),
                    arrowprops=dict(arrowstyle="->", color="#1e8449", lw=2.2), zorder=6)
    ax_sec.text(810, 696, "Rack Slides (+350 mm)", ha="center", va="top", fontsize=6.4, color="#145a32", fontweight="bold")

    # =========================================================================
    # PANEL C1 (Bottom-Left): 3U PURE DC CHASSIS INTERNAL FLOORPLAN (430×350 mm)
    # =========================================================================
    ax_3u.set_xlim(-20, 455)
    ax_3u.set_ylim(-20, 385)
    ax_3u.set_aspect("equal")
    ax_3u.grid(True, linestyle=":", alpha=0.25)
    ax_3u.set_xlabel("Chassis Width (mm)   [430 mm inside 19\" ears]", fontsize=8.6)
    ax_3u.set_ylabel("Chassis Depth (mm)\n[Front Faceplate = 0  |  Rear = 350]", fontsize=8.4)
    ax_3u.set_title("C1. Top 3U Pure DC Chassis Floorplan (430 × 350 × 133 mm) — Zero AC Inside!",
                    fontsize=10.1, fontweight="bold", pad=7, color="#145a32")

    # Chassis box + 19" front ears
    rect(ax_3u, 0, 0, 430, 350, fc="#eafaf1", ec="#1e8449", lw=1.8, zorder=1)
    rect(ax_3u, -20, -4, 450, 4, fc="#2c3e50", ec="#111", lw=1.1, zorder=3)
    ax_3u.text(215, -13, "FRONT FACEPLATE (Deutsch DT, NAHDMI, 48V/24V IN & Handles)", ha="center", va="top",
               fontsize=6.3, color="#2c3e50", fontweight="bold")

    # Components inside 3U (flat layout)
    # Mesa 7I76EU (165 x 102)
    rect(ax_3u, 18, 42, 183, 144, fc="#27ae60", ec="#145a32", lw=1.2, zorder=3)
    ax_3u.text(100.5, 93, "Mesa 7I76EU\n(165 × 102)", ha="center", va="center", fontsize=6.8, color="#fff", fontweight="bold", zorder=4)

    # E02 Mini-PC (180 x 180 x 50 or 180 x 120)
    rect(ax_3u, 18, 175, 198, 315, fc="#212f3d", ec="#111", lw=1.2, zorder=3)
    ax_3u.text(108, 245, "E02 Mini-PC\n(Inside 3U!\nWireless Dongle)", ha="center", va="center", fontsize=6.6, color="#fff", fontweight="bold", zorder=4)

    # 4x CL57T-V41 Drives (4 x 36 mm pitch along right side, 116 mm long)
    for k, al in enumerate(["X", "Y1", "Y2", "Z"]):
        dx = 225 + k * 48
        rect(ax_3u, dx, 185, dx + 36, 305, fc="#2c3e50", ec="#111", lw=1.1, zorder=3)
        ax_3u.text(dx + 18, 245, f"CL57T\n{al}", ha="center", va="center", fontsize=6.2, color="#fff", fontweight="bold", zorder=4)

    # Safety Relay XPSAC5121 + 24V Wago DIN rail
    rect(ax_3u, 225, 42, 395, 145, fc="#f4d03f", ec="#7d6608", lw=1.1, zorder=3)
    ax_3u.text(310, 93.5, "24V Safety DIN Rail\n(XPSAC5121 + Wagos + Z-Brake TVS)", ha="center", va="center",
               fontsize=6.4, color="#111", fontweight="bold", zorder=4)

    # 2x 80 mm rear fans
    for fx in (110, 320):
        rect(ax_3u, fx - 40, 342, fx + 40, 358, fc="#2980b9", ec="#1b4f72", lw=1.0, zorder=4)
        ax_3u.text(fx, 366, "80mm Fan", ha="center", va="bottom", fontsize=5.8, color="#1b4f72", fontweight="bold")

    # =========================================================================
    # PANEL C2 (Bottom-Right): 4U AC/PSU/VFD INTERNAL FLOORPLAN (430×350 mm)
    # =========================================================================
    ax_4u.set_xlim(-20, 455)
    ax_4u.set_ylim(-20, 385)
    ax_4u.set_aspect("equal")
    ax_4u.grid(True, linestyle=":", alpha=0.25)
    ax_4u.set_xlabel("Chassis Width (mm)   [430 mm inside 19\" ears]", fontsize=8.6)
    ax_4u.set_ylabel("Chassis Depth (mm)\n[Front Faceplate = 0  |  Rear = 350]", fontsize=8.4)
    ax_4u.set_title("C2. Bottom 4U AC / PSU / VFD Floorplan (430 × 350 × 178 mm) — Steel EMC Divider!",
                    fontsize=10.1, fontweight="bold", pad=7, color="#922b21")

    # Chassis box + 19" front ears
    rect(ax_4u, 0, 0, 430, 350, fc="#fdedec", ec="#c0392b", lw=1.8, zorder=1)
    rect(ax_4u, -20, -4, 450, 4, fc="#2c3e50", ec="#111", lw=1.1, zorder=3)
    ax_4u.text(215, -13, "FRONT FACEPLATE (2× PowerCON True1, M20 EMC Gland, 48V/24V OUT)", ha="center", va="top",
               fontsize=6.3, color="#2c3e50", fontweight="bold")

    # Grounded Steel EMC Divider Wall inside 4U (X = 245..250)
    rect(ax_4u, 245, 6, 251, 344, fc="#566573", ec="#111", lw=1.1, zorder=4)
    ax_4u.text(248, 175, "Steel EMC Divider (PE)", ha="center", va="center", fontsize=6.0, color="#fff", rotation=90, fontweight="bold", zorder=5)

    # Left half: 1φ 230V AC DIN Rail + PSUs
    rect(ax_4u, 18, 42, 225, 145, fc="#e74c3c", ec="#922b21", lw=1.2, zorder=3)
    ax_4u.text(121.5, 93.5, "230V AC DIN Rail\n(20A EMI Filter, ABB AF09,\n3× MCBs, Pump Relay E23)", ha="center", va="center",
               fontsize=6.4, color="#fff", fontweight="bold", zorder=4)

    rect(ax_4u, 18, 185, 138, 315, fc="#2980b9", ec="#1b4f72", lw=1.2, zorder=3)
    ax_4u.text(78, 250, "SDR-480-48\n48V PSU", ha="center", va="center", fontsize=6.6, color="#fff", fontweight="bold", zorder=4)

    rect(ax_4u, 152, 185, 228, 315, fc="#3498db", ec="#1b4f72", lw=1.2, zorder=3)
    ax_4u.text(190, 250, "EDR-120\n24V\nPSU", ha="center", va="center", fontsize=6.3, color="#fff", fontweight="bold", zorder=4)

    # Right half: HY VFD 2.2 kW (125 W x 173 H x 140 D, lying flat -> 125 x 173 footprint, 140 mm tall inside 165 mm!)
    rect(ax_4u, 278, 95, 403, 268, fc="#7d3c98", ec="#4a235a", lw=1.3, zorder=3)
    ax_4u.text(340.5, 181.5, "HY VFD 2.2 kW\n(125 × 173 × 140 H)\nFits inside 4U (165 mm\ninternal height!)", ha="center", va="center",
               fontsize=6.5, color="#fff", fontweight="bold", zorder=4)

    # Rear 120 mm fan behind VFD + 80 mm behind PSUs
    rect(ax_4u, 280, 342, 400, 358, fc="#2980b9", ec="#1b4f72", lw=1.0, zorder=4)
    ax_4u.text(340, 366, "120mm VFD Fan", ha="center", va="bottom", fontsize=5.8, color="#1b4f72", fontweight="bold")
    rect(ax_4u, 85, 342, 165, 358, fc="#2980b9", ec="#1b4f72", lw=1.0, zorder=4)
    ax_4u.text(125, 366, "80mm PSU Fan", ha="center", va="bottom", fontsize=5.8, color="#1b4f72", fontweight="bold")

    out_png = OUT / "v6_rack_mount_3u4u.png"
    out_svg = OUT / "v6_rack_mount_3u4u.svg"
    fig.savefig(out_png, dpi=160)
    fig.savefig(out_svg)
    plt.close(fig)
    print(f"Wrote {out_png} and {out_svg}")


if __name__ == "__main__":
    build()
