"""True-Scale Concept Sketch: Sealed Upper Electronics Compartment (Part 1 Option 1)
+ Hybrid Bulkhead Connector/Gland Floor (Part 2 Option B) for Type_0_v6.

Design summary:
  - Part 1 (Option 1): Horizontal sealed bulkhead floor at Z = 520..524 mm
    (4 mm ACP or 2 mm Alu sheet on Bellows Top Track Right + new outer 2020 rail,
    EPDM foam gasketed on all 4 edges + EPDM compression seal on right service door).
    Separates the 820x310 electronics bay (Z=520..882) completely from the bellows
    (Z=305..520), X-motor/gantry arm, Y2 rail, and SMC pneumatic panel below.
  - Airflow upgrade: Flip rear 120 mm fan (Z=742..862) to FILTERED POSITIVE-PRESSURE
    INTAKE (+ΔP) with a passive baffled exhaust vent at front-top so mist/chips are
    pushed OUT of seams instead of sucked IN.
  - Part 2 (Option B): Hybrid removable bulkhead strip in the Z=520 floor aligned
    under the 3 electrical zones (zero AC/DC/VFD crossovers):
      * Zone 3 (DC/Signals): IP68 Deutsch DT/DTM (or Weipu SP) panel-mount plugs
        for 4x motors, 4x encoders, sensors, solenoids/brake, and HMI E-stop/controls.
      * Zone 2 (1φ 230V AC): Neutrik PowerCON True1 (mains in from isolator) +
        IP68 M20 gland (or PowerCON Out) for 230V coolant pump.
      * Zone 1 (3φ VFD): 360° EMC brass cable gland (grounded) for shielded spindle
        cable + M12 gland for RS-485 — NO unshielded aviation plugs on VFD output.

Run: $env:PYTHONUTF8=1; python tools/v6_sealed_upper_bay_sketch.py
Outputs: docs/sketches/v6_sealed_upper_bay_hybrid.png and .svg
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


def draw_2020(ax, x0, z0, fc="#bdc3c7", ec="#2c3e50", zorder=4):
    rect(ax, x0, z0, x0 + 20, z0 + 20, fc=fc, ec=ec, lw=1.1, zorder=zorder)
    ax.plot(x0 + 10, z0 + 10, "o", color="#566573", ms=2.2, zorder=zorder + 1)


def build():
    fig = plt.figure(figsize=(18.5, 10.6), dpi=160)
    fig.patch.set_facecolor("#ffffff")
    fig.suptitle(
        "Type_0_v6 Concept: Sealed Upper Electronics Bay (Part 1 Opt. 1) + Hybrid Connector/Gland Bulkhead (Part 2 Opt. B)",
        fontsize=13.5, fontweight="bold", y=0.978
    )

    gs = GridSpec(2, 2, figure=fig, width_ratios=[1.05, 1.85], height_ratios=[1.05, 1.0],
                  wspace=0.18, hspace=0.28, left=0.05, right=0.975, top=0.925, bottom=0.06)

    ax_sec = fig.add_subplot(gs[:, 0])   # Full left column: Cross-section (X vs Z)
    ax_plan = fig.add_subplot(gs[0, 1])  # Top-right: Plan view of Z=520 Bulkhead Floor (Y vs X)
    ax_elev = fig.add_subplot(gs[1, 1])  # Bottom-right: Side elevation (Y vs Z)

    # =========================================================================
    # PANEL A: CROSS-SECTION (Looking +Y, X = 280..865, Z = 50..925)
    # =========================================================================
    ax_sec.set_xlim(280, 868)
    ax_sec.set_ylim(50, 925)
    ax_sec.set_aspect("equal")
    ax_sec.grid(True, linestyle=":", alpha=0.25)
    ax_sec.set_xlabel("World X (mm)   [Wet Bay < 325  |  Right HMI/Electronics Bay 345..795]", fontsize=9)
    ax_sec.set_ylabel("World Z (mm)", fontsize=9)
    ax_sec.set_title("A. Cross-Section: Sealed Upper Bay (+ΔP) vs. Lower Mechanical Bay", fontsize=10.5, fontweight="bold", pad=8)

    # Shaded zones
    # Upper sealed electronics zone (Z=524..882, X=345..788)
    rect(ax_sec, 345, 524, 788, 882, fc="#eafaf1", ec="none", alpha=0.55, zorder=0)
    # Lower unsealed mechanical/pneumatics bay (Z=74..520, X=345..788)
    rect(ax_sec, 345, 74, 788, 520, fc="#fef9e7", ec="none", alpha=0.55, zorder=0)
    # Wet bay left of X=325
    rect(ax_sec, 280, 74, 325, 882, fc="#ebf5fb", ec="none", alpha=0.65, zorder=0)
    ax_sec.text(302, 720, "WET ZONE\n(Coolant /\nChips)", ha="center", va="center",
                fontsize=7.2, color="#1b4f72", fontweight="bold", rotation=90)

    # Bench top (Z=54..74)
    rect(ax_sec, 280, 54, 800, 74, fc="#7f8c8d", ec="#2c3e50", lw=1.2, zorder=3)
    ax_sec.text(560, 64, "Bench Top (Z = 74)", ha="center", va="center", fontsize=7.0, color="#fff", fontweight="bold", zorder=4)

    # 2040 Top Rail Right (X=325..345, Z=854..894)
    draw_2020(ax_sec, 325, 874, fc="#abebc6", ec="#145a32")
    draw_2020(ax_sec, 325, 854, fc="#abebc6", ec="#145a32")
    # Outer Top Right 2020 (X=775..795, Z=874..894)
    draw_2020(ax_sec, 775, 874)
    # Bellows Top Track Right (X=325..345, Z=520..540)
    draw_2020(ax_sec, 325, 520)
    # NEW Outer Bulkhead Support Rail 2020 (X=775..795, Z=520..540)
    draw_2020(ax_sec, 775, 520, fc="#f9e79f", ec="#b7950b")
    # Outer Bottom Right 2020 (X=775..795, Z=74..94)
    draw_2020(ax_sec, 775, 74)

    # ACP HMI Bay Roof (4mm, Z=882..886)
    rect(ax_sec, 345, 882, 775, 886, fc="#aed6f1", ec="#1b4f72", lw=1.1, zorder=4)
    # ACP Upper Side Right (4mm, X=333..337, Z=540..854)
    rect(ax_sec, 333, 540, 337, 854, fc="#aed6f1", ec="#1b4f72", lw=1.1, zorder=4)
    # Right Bellows (X=313..325, Z=305..520)
    rect(ax_sec, 313, 305, 325, 520, fc="#d7bde2", ec="#6c3483", lw=1.1, ls="--", zorder=3)
    ax_sec.text(302, 412, "Bellows\n(Z=305..520)", ha="center", va="center", fontsize=6.8, color="#6c3483", rotation=90, fontweight="bold")
    # Lower Wet Splash Wall (X=325..331, Z=74..305)
    rect(ax_sec, 325, 74, 331, 305, fc="#d5dbdb", ec="#566573", lw=1.0, zorder=3)

    # Hinged +X Service Door (X=795..801) with EPDM perimeter gasket around upper zone
    rect(ax_sec, 795, 524, 801, 890, fc="#d6eaf8", ec="#1b4f72", lw=1.4, zorder=4)
    rect(ax_sec, 795, 78, 801, 520, fc="#ebedef", ec="#566573", lw=1.1, ls="--", zorder=4)
    # EPDM D-seal gasket pads (red/orange dots on outer frame at Z=884, Z=530)
    for gz in (882, 530):
        rect(ax_sec, 790, gz - 4, 795, gz + 4, fc="#e74c3c", ec="#922b21", lw=0.8, zorder=6)
    ax_sec.text(830, 705, "Gasketed +X Service Door\n(EPDM D-Seal on Upper Bay;\nSingle or Split Door)",
                ha="center", va="center", fontsize=6.8, color="#1b4f72", rotation=90, fontweight="bold")
    ax_sec.text(826, 295, "Lower Door / Access\n(Pneumatics & X-Motor)",
                ha="center", va="center", fontsize=6.6, color="#566573", rotation=90)

    # NEW SEALED HORIZONTAL BULKHEAD FLOOR (Z=518..524, X=345..775)
    rect(ax_sec, 345, 518, 775, 524, fc="#2e86c1", ec="#1b4f72", lw=1.5, zorder=5)
    # EPDM foam gasket along left & right edges of bulkhead
    rect(ax_sec, 345, 524, 353, 528, fc="#e74c3c", ec="#922b21", lw=0.7, zorder=6)
    rect(ax_sec, 767, 524, 775, 528, fc="#e74c3c", ec="#922b21", lw=0.7, zorder=6)

    # 820x310 Steel Backplate (X=365..368, Z=535..872) + 20 mm spacers
    rect(ax_sec, 345, 858, 365, 870, fc="#f9e79f", ec="#7d6608", lw=0.9, zorder=5)
    rect(ax_sec, 345, 526, 365, 538, fc="#f9e79f", ec="#7d6608", lw=0.9, zorder=5)
    rect(ax_sec, 365, 532, 368.5, 872, fc="#2c3e50", ec="#111", lw=1.2, zorder=6)

    # HY VFD silhouette (deepest component on backplate, X=368.5..508.5, Z=600..773)
    rect(ax_sec, 368.5, 600, 508.5, 773, fc="#7d3c98", ec="#4a235a", lw=1.2, alpha=0.88, zorder=5)
    ax_sec.text(438.5, 686, "HY VFD\n(140 mm D)\nDeepest part", ha="center", va="center",
                fontsize=7.0, color="#fff", fontweight="bold", zorder=6)

    # E02 Mini-PC moved UP into sealed upper bay (mounted on inner front/door-side bracket or above Mesa)
    rect(ax_sec, 575, 655, 628, 795, fc="#212f3d", ec="#111", lw=1.1, zorder=5)
    ax_sec.text(601.5, 725, "E02\nMini-PC\n(Moved\nUP!)", ha="center", va="center",
                fontsize=6.4, color="#fff", fontweight="bold", zorder=6)

    # Bulkhead connectors & EMC gland penetrating Z=518..524 floor (X=405..520)
    rect(ax_sec, 405, 495, 440, 532, fc="#1e8449", ec="#145a32", lw=1.0, zorder=6)
    rect(ax_sec, 452, 495, 480, 532, fc="#c0392b", ec="#78281f", lw=1.0, zorder=6)
    rect(ax_sec, 492, 492, 514, 532, fc="#b7950b", ec="#7d6608", lw=1.0, zorder=6)
    # Pigtails from backplate down to connectors
    ax_sec.plot([368.5, 422, 422], [580, 580, 532], color="#1e8449", lw=1.8, zorder=5)
    ax_sec.plot([438, 503, 503], [600, 560, 532], color="#7d3c98", lw=1.8, zorder=5)

    # Callout for Z=520 Sealed Bulkhead
    ax_sec.annotate("NEW Sealed Horizontal Bulkhead\n(Z = 520, 4 mm ACP or 2 mm Alu)\n+ EPDM perimeter gasket\n+ Hybrid Connectors & EMC Gland",
                    xy=(514, 520), xytext=(555, 575),
                    fontsize=6.8, color="#1b4f72", fontweight="bold",
                    bbox=dict(boxstyle="round,pad=0.35", fc="#ebf5fb", ec="#2e86c1", lw=1.0),
                    arrowprops=dict(arrowstyle="->", color="#2e86c1", lw=1.5), zorder=8)

    # Positive pressure intake fan callout (at rear Z=742..862)
    rect(ax_sec, 665, 765, 760, 862, fc="#d6eaf8", ec="#2e86c1", lw=1.2, ls="--", zorder=4)
    ax_sec.text(712.5, 813, "Rear 120 mm\nFILTERED\nINTAKE FAN\n(IP54 Filter)", ha="center", va="center",
                fontsize=6.6, color="#1b4f72", fontweight="bold", zorder=5)
    # Positive pressure arrows (+ΔP pushing air in & out)
    ax_sec.annotate("", xy=(540, 825), xytext=(660, 825),
                    arrowprops=dict(arrowstyle="->", color="#2980b9", lw=2.2), zorder=7)
    ax_sec.text(598, 845, "+ΔP Clean Air", ha="center", va="bottom", fontsize=7.0, color="#1b4f72", fontweight="bold")
    # Small outward leakage arrows at seams
    ax_sec.annotate("", xy=(330, 530), xytext=(362, 530),
                    arrowprops=dict(arrowstyle="->", color="#2980b9", lw=1.3), zorder=7)
    ax_sec.annotate("", xy=(510, 480), xytext=(510, 500),
                    arrowprops=dict(arrowstyle="->", color="#2980b9", lw=1.1), zorder=7)

    # Lower bay contents (X-motor/gantry arm, drag chain, pneumatics)
    rect(ax_sec, 345, 340, 556, 485, fc="#f5b7b1", ec="#922b21", lw=1.0, ls="--", alpha=0.65, zorder=3)
    ax_sec.text(450, 412, "Inline X-Motor &\nGantry Arm Sweep\n(X up to +556, Z≤515)\n+ Drag Chain",
                ha="center", va="center", fontsize=6.8, color="#78281f", fontweight="bold", zorder=4)

    rect(ax_sec, 580, 200, 755, 480, fc="#fdebd0", ec="#b9770e", lw=1.0, ls="--", alpha=0.75, zorder=3)
    ax_sec.text(667, 340, "SMC Pneumatic\nPanel (Rear Wall)\nZ = 200..520\n(Condensate &\nAir Exhausts)",
                ha="center", va="center", fontsize=6.8, color="#7e5109", fontweight="bold", zorder=4)

    ax_sec.text(560, 125, "ISOLATED LOWER MECHANICAL BAY\n(No fan suction — bellows mist cannot be pulled upward)",
                ha="center", va="center", fontsize=7.0, color="#7d6608", fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.3", fc="#fef9e7", ec="#d4ac0d", lw=0.9), zorder=5)

    # =========================================================================
    # PANEL B: TOP-DOWN PLAN VIEW OF Z = 520 HYBRID BULKHEAD FLOOR (Y vs X)
    # Horizontal = Bench Y (-90..800), Vertical = World X (325..800)
    # =========================================================================
    ax_plan.set_xlim(-105, 815)
    ax_plan.set_ylim(315, 810)
    ax_plan.set_aspect("equal")
    ax_plan.grid(True, linestyle=":", alpha=0.25)
    ax_plan.set_xlabel("Bench Y (mm)   [Front HMI / Monitor (-Y)  →  Rear ACP Wall (+Y)]", fontsize=9)
    ax_plan.set_ylabel("World X (mm)\n[Backplate=365 | Door=795]", fontsize=8.5)
    ax_plan.set_title("B. Plan View of Z = 520 Sealed Bulkhead Floor — Removable Hybrid Connector & Gland Strip (Part 2 Opt. B)",
                      fontsize=10.5, fontweight="bold", pad=8)

    # Frame rails around bulkhead floor
    rect(ax_plan, -80, 325, 790, 345, fc="#bdc3c7", ec="#2c3e50", lw=1.0, zorder=2)  # Bellows top track
    ax_plan.text(355, 335, "2020 Bellows Top Track Right (X=325..345)", ha="center", va="center", fontsize=6.5, fontweight="bold")
    rect(ax_plan, -80, 775, 790, 795, fc="#f9e79f", ec="#b7950b", lw=1.0, zorder=2)  # New outer 2020 rail
    ax_plan.text(355, 785, "NEW 2020 Outer Bulkhead Rail (X=775..795) + EPDM Door Seal", ha="center", va="center", fontsize=6.5, fontweight="bold", color="#7d6608")

    # Main sealed bulkhead floor plate (4mm ACP or 2mm Alu, X=345..775, Y=-80..790)
    rect(ax_plan, -80, 345, 790, 775, fc="#f8f9f9", ec="#2e86c1", lw=1.6, zorder=1)
    # Backplate footprint projection (X=365..368, Y=-50..770)
    rect(ax_plan, -50, 364, 770, 370, fc="#2c3e50", ec="#111", lw=1.0, zorder=3)
    ax_plan.text(355, 376, "820×310 Steel Backplate Plane (X = 365..367)", ha="center", va="bottom", fontsize=6.4, color="#2c3e50", fontweight="bold")

    # Removable Bolted Connector/Gland Sub-Plate (Y=-45..765, X=405..545)
    rect(ax_plan, -45, 405, 765, 555, fc="#ffffff", ec="#1b4f72", lw=1.8, ls="-", zorder=2)
    # Corner/edge M4 thumbscrew/bolt dots on removable plate
    for by in (-35, 160, 355, 550, 755):
        ax_plan.plot(by, 413, "ko", ms=2.6, zorder=5)
        ax_plan.plot(by, 547, "ko", ms=2.6, zorder=5)
    ax_plan.text(360, 566, "Removable Bolted Alu Sub-Plate (810 × 150 × 3 mm, gasketed) — Drill & Assemble Connectors on Bench!",
                 ha="center", va="bottom", fontsize=7.0, color="#1b4f72", fontweight="bold")

    # Zone shading on the bulkhead strip
    rect(ax_plan, -40, 418, 315, 542, fc="#eafaf1", ec="#1e8449", lw=1.1, ls="--", alpha=0.8, zorder=3)
    rect(ax_plan, 325, 418, 605, 542, fc="#fdedec", ec="#c0392b", lw=1.1, ls="--", alpha=0.8, zorder=3)
    rect(ax_plan, 618, 418, 760, 542, fc="#f5eef8", ec="#7d3c98", lw=1.1, ls="--", alpha=0.8, zorder=3)

    ax_plan.text(137, 539, "ZONE 3: PURE DC BULKHEAD (Deutsch DT / Weipu SP)", ha="center", va="top", fontsize=6.4, color="#145a32", fontweight="bold", zorder=4)
    ax_plan.text(465, 539, "ZONE 2: 1φ 230V AC", ha="center", va="top", fontsize=6.4, color="#922b21", fontweight="bold", zorder=4)
    ax_plan.text(689, 539, "ZONE 1: 3φ VFD", ha="center", va="top", fontsize=6.4, color="#6c3483", fontweight="bold", zorder=4)

    # --- Zone 3 Connectors (Row 1: X=480..522, Row 2: X=426..468) ---
    # HMI / Monitor / E-Stop
    z3_top = [
        (-32, 30, "DT04-6P\nHMI E-Stop\n& Buttons", "#27ae60"),
        (36, 106, "DT04-12P\nLimits/Probe\n& Interlock", "#27ae60"),
        (112, 182, "DT04-8P\n5× Solenoids\n& Z-Brake", "#2980b9"),
        (188, 252, "HDMI+USB\nBulkhead\n(Monitor)", "#2c3e50"),
        (258, 308, "Spare\nDT04-6P", "#7f8c8d"),
    ]
    for y0, y1, lbl, col in z3_top:
        rect(ax_plan, y0, 480, y1, 522, fc=col, ec="#111", lw=0.9, zorder=4)
        ax_plan.text((y0 + y1) / 2, 501, lbl, ha="center", va="center", fontsize=5.2, color="#fff", fontweight="bold", zorder=5)

    # 4x Stepper Motors (DT04-4P) + 4x Encoders (DTM04-6P)
    axes_lbl = ["X", "Y1", "Y2", "Z"]
    for i, al in enumerate(axes_lbl):
        y0 = -28 + i * 84
        rect(ax_plan, y0, 426, y0 + 38, 468, fc="#1e8449", ec="#111", lw=0.9, zorder=4)
        ax_plan.text(y0 + 19, 447, f"{al} Mot\nDT-4P", ha="center", va="center", fontsize=5.5, color="#fff", fontweight="bold", zorder=5)
        rect(ax_plan, y0 + 42, 426, y0 + 78, 468, fc="#117864", ec="#111", lw=0.9, zorder=4)
        ax_plan.text(y0 + 60, 447, f"{al} Enc\nDTM-6P", ha="center", va="center", fontsize=5.3, color="#fff", fontweight="bold", zorder=5)

    # --- Zone 2 Connectors (230V AC) ---
    rect(ax_plan, 345, 445, 455, 510, fc="#c0392b", ec="#111", lw=1.0, zorder=4)
    ax_plan.text(400, 477.5, "PowerCON True1\n230V Mains IN\n(from Isolator E17)\nIP65 Locking", ha="center", va="center", fontsize=5.8, color="#fff", fontweight="bold", zorder=5)

    rect(ax_plan, 478, 445, 588, 510, fc="#e67e22", ec="#111", lw=1.0, zorder=4)
    ax_plan.text(533, 477.5, "M20 IP68 Gland\n(or PowerCON Out)\n230V Coolant Pump\nS08", ha="center", va="center", fontsize=5.7, color="#fff", fontweight="bold", zorder=5)

    # --- Zone 1 Glands (3φ VFD Spindle — Grounded EMC!) ---
    # EMC brass gland circle
    c1 = patches.Circle((672, 478), radius=24, fc="#d4ac0d", ec="#7d6608", lw=1.4, zorder=4)
    ax_plan.add_patch(c1)
    ax_plan.text(672, 478, "M25 EMC\nBrass\nGland", ha="center", va="center", fontsize=5.8, color="#111", fontweight="bold", zorder=5)
    ax_plan.text(672, 434, "3φ Shielded Spindle\n(360° PE Bond)", ha="center", va="center", fontsize=5.5, color="#6c3483", fontweight="bold", zorder=5)

    c2 = patches.Circle((732, 478), radius=15, fc="#8e44ad", ec="#4a235a", lw=1.2, zorder=4)
    ax_plan.add_patch(c2)
    ax_plan.text(732, 478, "M12\nRS485", ha="center", va="center", fontsize=5.2, color="#fff", fontweight="bold", zorder=5)

    # Note in open area X=590..750
    ax_plan.text(355, 670,
                 "SOLID SEALED BULKHEAD AREA (X = 555..775, Y = -80..790)\n"
                 "• Zero cutouts here — completely blocks rising coolant mist & bouncing chips from lower bay\n"
                 "• 291 mm clear service aisle in front of backplate stays 100% unobstructed\n"
                 "• All Zone 3/2/1 penetrations stay directly below their own electrical zone (zero wire crossovers)",
                 ha="center", va="center", fontsize=7.0, color="#2c3e50",
                 bbox=dict(boxstyle="round,pad=0.45", fc="#fefefe", ec="#95a5a6", lw=1.0), zorder=4)

    # =========================================================================
    # PANEL C: SIDE ELEVATION (Looking -X, Y = -105..815, Z = 425..920)
    # =========================================================================
    ax_elev.set_xlim(-105, 825)
    ax_elev.set_ylim(425, 915)
    ax_elev.set_aspect("equal")
    ax_elev.grid(True, linestyle=":", alpha=0.25)
    ax_elev.set_xlabel("Bench Y (mm)   [Front HMI (-Y)  →  Rear ACP Wall (+Y)]", fontsize=9)
    ax_elev.set_ylabel("World Z (mm)", fontsize=9)
    ax_elev.set_title("C. Side Elevation: Vertical Drop from 3-Zone Backplate into Z = 520 Bulkhead + Positive-Pressure Airflow",
                      fontsize=10.5, fontweight="bold", pad=8)

    # Top 2040 Rail (Z=854..894) & Bellows Top Track (Z=520..540)
    rect(ax_elev, -80, 854, 790, 894, fc="#abebc6", ec="#145a32", lw=1.0, zorder=1)
    ax_elev.text(355, 874, "Vertical 2040 Top Rail Right (Z=854..894) — Upper Slot: Roof | Lower Slot: Backplate",
                 ha="center", va="center", fontsize=6.4, color="#145a32", fontweight="bold", zorder=2)

    # Sealed Horizontal Bulkhead Floor (Z=516..524)
    rect(ax_elev, -80, 516, 790, 524, fc="#2e86c1", ec="#1b4f72", lw=1.5, zorder=4)
    ax_elev.text(355, 502, "Z = 520 SEALED HORIZONTAL BULKHEAD FLOOR (Zero-Crossover Vertical Drops)",
                 ha="center", va="top", fontsize=6.7, color="#1b4f72", fontweight="bold", zorder=5)

    # 820x310 Steel Backplate (Y=-50..770, Z=548..858)
    rect(ax_elev, -50, 548, 770, 858, fc="#ffffff", ec="#2c3e50", lw=1.8, zorder=2)

    # 3 Zones on Backplate
    rect(ax_elev, -44, 554, 315, 852, fc="#eafaf1", ec="#1e8449", lw=1.2, ls="--", alpha=0.7, zorder=2)
    rect(ax_elev, 325, 554, 605, 852, fc="#fdedec", ec="#c0392b", lw=1.2, ls="--", alpha=0.7, zorder=2)
    rect(ax_elev, 612, 552, 617, 854, fc="#566573", ec="#1c2833", lw=1.0, zorder=5)  # EMC divider
    rect(ax_elev, 620, 554, 764, 852, fc="#f5eef8", ec="#7d3c98", lw=1.2, ls="--", alpha=0.7, zorder=2)

    # Simplified component blocks
    rect(ax_elev, -36, 570, 62, 725, fc="#27ae60", ec="#145a32", lw=1.0, zorder=3)
    ax_elev.text(13, 647, "Mesa\n7I76EU", ha="center", va="center", fontsize=6.2, color="#fff", fontweight="bold", zorder=4)

    rect(ax_elev, -36, 740, 125, 832, fc="#212f3d", ec="#111", lw=1.0, zorder=3)
    ax_elev.text(44.5, 786, "E02 Mini-PC\n(Inside Sealed Bay!)", ha="center", va="center", fontsize=6.0, color="#fff", fontweight="bold", zorder=4)

    rect(ax_elev, 75, 575, 145, 680, fc="#f4d03f", ec="#7d6608", lw=0.9, zorder=3)
    ax_elev.text(110, 627, "Safety\nE06 +\n24V", ha="center", va="center", fontsize=5.8, fontweight="bold", zorder=4)

    for k, al in enumerate(["X", "Y1", "Y2", "Z"]):
        dx = 158 + k * 38
        rect(ax_elev, dx, 700, dx + 26, 822, fc="#2c3e50", ec="#111", lw=0.9, zorder=3)
        ax_elev.text(dx + 13, 761, al, ha="center", va="center", fontsize=6.2, color="#fff", fontweight="bold", zorder=4)

    # Zone 2 DIN + PSUs
    rect(ax_elev, 340, 715, 590, 810, fc="#e74c3c", ec="#922b21", lw=0.9, alpha=0.85, zorder=3)
    ax_elev.text(465, 762, "230V AC DIN Rail\n(MCBs, Contactor, EMI Filter)", ha="center", va="center", fontsize=6.0, color="#fff", fontweight="bold", zorder=4)
    rect(ax_elev, 365, 575, 560, 690, fc="#2980b9", ec="#1b4f72", lw=0.9, alpha=0.85, zorder=3)
    ax_elev.text(462, 632, "SDR-480-48 & EDR-120-24\nPSUs", ha="center", va="center", fontsize=6.0, color="#fff", fontweight="bold", zorder=4)

    # Zone 1 HY VFD
    rect(ax_elev, 635, 610, 755, 785, fc="#7d3c98", ec="#4a235a", lw=1.1, zorder=3)
    ax_elev.text(695, 697, "HY VFD\n2.2 kW", ha="center", va="center", fontsize=6.8, color="#fff", fontweight="bold", zorder=4)

    # Rear Filtered Positive-Pressure Intake Fan (Y=786..812, Z=735..855)
    rect(ax_elev, 784, 735, 814, 855, fc="#2e86c1", ec="#1b4f72", lw=1.2, zorder=5)
    ax_elev.text(799, 795, "120mm\nIntake\n+Filter", ha="center", va="center", fontsize=5.4, color="#fff", rotation=90, fontweight="bold", zorder=6)
    # Airflow arrows sweeping right-to-left across VFD -> PSUs -> Drives -> Passive Louver at front-top
    ax_elev.annotate("", xy=(610, 830), xytext=(780, 830),
                     arrowprops=dict(arrowstyle="->", color="#2980b9", lw=2.2), zorder=6)
    ax_elev.annotate("", xy=(310, 830), xytext=(590, 830),
                     arrowprops=dict(arrowstyle="->", color="#2980b9", lw=1.8, ls="--"), zorder=6)
    ax_elev.annotate("", xy=(-85, 830), xytext=(150, 830),
                     arrowprops=dict(arrowstyle="->", color="#2980b9", lw=1.6, ls="--"), zorder=6)
    ax_elev.text(430, 836, "+ΔP Positive-Pressure Clean Airflow (Rear Filtered Intake → Front/Top Baffled Vent)",
                 ha="center", va="bottom", fontsize=6.1, color="#1b4f72", fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.18", fc="#ffffff", ec="none", alpha=0.85), zorder=7)

    # Passive baffled vent on front-top (-Y = -96..-80, Z=795..855)
    rect(ax_elev, -96, 795, -80, 855, fc="#aed6f1", ec="#1b4f72", lw=1.1, zorder=5)
    ax_elev.text(-88, 825, "Vent", ha="center", va="center", fontsize=5.5, color="#1b4f72", rotation=90, fontweight="bold", zorder=6)

    # Vertical wire drops into Z=520 Bulkhead connectors/glands
    drops = [
        (13, 570, 516, "#27ae60", "HMI/Limits\nDT Plugs"),
        (110, 575, 516, "#2980b9", "Solenoids\nDT-8P"),
        (225, 700, 516, "#1e8449", "4× Mot/Enc\nDT/DTM"),
        (400, 575, 516, "#c0392b", "PowerCON\n230V In"),
        (533, 575, 516, "#e67e22", "Pump\nM20"),
        (672, 610, 516, "#7d3c98", "3φ Spindle\nEMC Gland"),
        (732, 610, 516, "#8e44ad", "RS485\nM12"),
    ]
    for yx, z_top, z_bot, col, lbl in drops:
        ax_elev.plot([yx, yx], [z_top, z_bot], color=col, lw=2.0, zorder=4)
        rect(ax_elev, yx - 12, 508, yx + 12, 526, fc=col, ec="#111", lw=0.8, zorder=5)
        ax_elev.annotate("", xy=(yx, 474), xytext=(yx, 506),
                         arrowprops=dict(arrowstyle="->", color=col, lw=1.5), zorder=5)
        ax_elev.text(yx, 470, lbl, ha="center", va="top", fontsize=5.5, color=col, fontweight="bold", zorder=6)

    out_png = OUT / "v6_sealed_upper_bay_hybrid.png"
    out_svg = OUT / "v6_sealed_upper_bay_hybrid.svg"
    fig.savefig(out_png, dpi=160)
    fig.savefig(out_svg)
    plt.close(fig)
    print(f"Wrote {out_png} and {out_svg}")


if __name__ == "__main__":
    build()
