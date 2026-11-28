"""Type_0_v6 flood-coolant drip pan & 3-stage sump engineering sketch (D-397).

Generates a 3-view dimensioned diagram (Plan view, Side section at X=0, and
3-stage Euro-box sump detail) to docs/sketches/v6_drip_pan_sump.svg and .png.
All coordinates match the live Type_0_v6 Fusion model (28 Nov 2026).

Run: python tools/v6_sump_sketch.py
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = Path(__file__).resolve().parent.parent / "docs" / "sketches"
OUT.mkdir(parents=True, exist_ok=True)

# Palette
C_BG = "#ffffff"
C_PAN = "#d8eef8"
C_PAN_EDGE = "#1b6ca8"
C_EG = "#c9c4bc"
C_EG_EDGE = "#5a554c"
C_STEEL = "#6c7a89"
C_FIXTURE = "#95a5a6"
C_WATER = "#4fa3d1"
C_WATER_DARK = "#2471a3"
C_WOOD = "#d7b98e"
C_WOOD_EDGE = "#7d5a32"
C_CAB = "#e8d5d5"
C_CAB_EDGE = "#9e3b3b"
C_ACCENT = "#d35400"
C_MOTOR = "#b0bec5"


def dim_h(ax, x0, x1, y, label, color="#222", offset=0, fontsize=8):
    ax.annotate(
        "", xy=(x0, y), xytext=(x1, y),
        arrowprops=dict(arrowstyle="<->", color=color, lw=0.9, shrinkA=0, shrinkB=0),
    )
    ax.text((x0 + x1) / 2, y + offset, label, ha="center",
            va="bottom" if offset >= 0 else "top", fontsize=fontsize, color=color,
            bbox=dict(boxstyle="square,pad=0.1", fc="white", ec="none", alpha=0.85))


def dim_v(ax, x, y0, y1, label, color="#222", offset=0, fontsize=8, rot=90):
    ax.annotate(
        "", xy=(x, y0), xytext=(x, y1),
        arrowprops=dict(arrowstyle="<->", color=color, lw=0.9, shrinkA=0, shrinkB=0),
    )
    ax.text(x + offset, (y0 + y1) / 2, label, ha="left" if offset >= 0 else "right",
            va="center", fontsize=fontsize, color=color, rotation=rot,
            bbox=dict(boxstyle="square,pad=0.1", fc="white", ec="none", alpha=0.85))


def draw_plan(ax):
    ax.set_title("1. PLAN VIEW (Top-Down) — Full Watertight Drip Pan & Single Drain (X=0, Y=660)",
                 fontsize=10.5, fontweight="bold", pad=10, loc="left")
    ax.set_aspect("equal")

    # Full drip pan: X -445..+585 (1030), Y -100..+800 (900)
    ax.add_patch(patches.Rectangle((-445, -100), 1030, 900, fc=C_PAN, ec=C_PAN_EDGE, lw=2.2, zorder=1))
    ax.text(-430, 775, "Watertight Drip Pan (1030 x 900, 45 mm lip)",
            fontsize=7.6, color=C_PAN_EDGE, fontweight="bold", va="top", zorder=10)

    # Under-bench D-37 electrical cabinet (front-left, dashed)
    ax.add_patch(patches.Rectangle((-420, -70), 600, 200, fc=C_CAB, ec=C_CAB_EDGE,
                                   lw=1.2, ls="--", alpha=0.35, zorder=2))
    ax.text(-250, -64, "Under-bench: D-37 Cabinet (600x200)",
            fontsize=7.0, color=C_CAB_EDGE, ha="center", va="bottom", zorder=10)

    # Under-bench pull-out sump (rear-right, dashed)
    ax.add_patch(patches.Rectangle((-80, 380), 600, 400, fc="#d4efdf", ec="#1e8449",
                                   lw=1.4, ls="--", alpha=0.35, zorder=2))
    ax.text(572, 430, "Under-bench:\nPull-out Sump\n600x400x250\n(rear-right)",
            fontsize=7.0, color="#196f3d", ha="right", va="bottom", fontweight="bold",
            bbox=dict(boxstyle="square,pad=0.1", fc=C_PAN, ec="none", alpha=0.75), zorder=10)

    # 6mm steel bottom plate (810 x 708.8)
    ax.add_patch(patches.Rectangle((-405, 0), 810, 708.8, fc="none", ec="#444", lw=1.0, ls=":", zorder=3))

    # YFrame tubes (X +-325..+-405, Y 0..708.8)
    for x0 in (-405, 325):
        ax.add_patch(patches.Rectangle((x0, 0), 80, 708.8, fc=C_STEEL, ec="#2c3e50", lw=1.2, alpha=0.85, zorder=4))
    ax.text(-365, 355, "YFrame\n120x80", fontsize=7, color="white", ha="center", va="center",
            rotation=90, fontweight="bold", zorder=10)
    ax.text(365, 355, "YFrame\n120x80", fontsize=7, color="white", ha="center", va="center",
            rotation=90, fontweight="bold", zorder=10)

    # EG Base (650 x 708.8)
    ax.add_patch(patches.Rectangle((-325, 0), 650, 708.8, fc=C_EG, ec=C_EG_EDGE, lw=1.2, zorder=3))

    # Fixture plate (450 x 280, Y 45..325)
    ax.add_patch(patches.Rectangle((-225, 45), 450, 280, fc=C_FIXTURE, ec="#34495e", lw=1.2, zorder=5))
    ax.text(0, 185, "Fixture Plate\n450 x 280 x 25\n(Z = 140..165)", fontsize=8,
            ha="center", va="center", color="#1b2631", fontweight="bold", zorder=10)

    # ATC rail plinths (X +-160..+-225, Y 325..680)
    for x0 in (-225, 160):
        ax.add_patch(patches.Rectangle((x0, 325), 65, 355, fc="#b5afa6", ec=C_EG_EDGE, lw=0.9, zorder=4))
    # ATC parked rack footprint (X -212..+212, Y 497..633)
    ax.add_patch(patches.Rectangle((-212, 497), 424, 136, fc="none", ec="#7d3c98", lw=1.3, ls="-.", zorder=6))
    ax.text(0, 565, "ATC Rack (Parked Y=497..633)", fontsize=7.2, color="#6c3483",
            ha="center", va="center", fontweight="bold", zorder=10)

    # CY3B10-200 rodless cylinder (X 0, Y 335..616)
    ax.add_patch(patches.Rectangle((-8, 335), 16, 281, fc="#f39c12", ec="#9c640c", lw=1.0, zorder=6))
    ax.text(14, 420, "CY3B10-200\n(Z=126)", fontsize=6.8, color="#7e5109", ha="left", va="center", zorder=10)

    # Inline X motor + HM12-60 (X 341..556, Y 585..645)
    ax.add_patch(patches.Rectangle((341, 585), 90, 60, fc="#7f8c8d", ec="#2c3e50", lw=1.0, zorder=6))
    ax.add_patch(patches.Rectangle((431, 585), 125, 60, fc=C_MOTOR, ec="#2c3e50", lw=1.2, zorder=6))
    ax.text(493, 615, "X 24HS40\n(inline)", fontsize=6.8, ha="center", va="center", zorder=10)

    # Y cable chain support (X 405..505, Y 31..349)
    ax.add_patch(patches.Rectangle((405, 31), 100, 318, fc="#e5e7e9", ec="#7f8c8d", lw=0.9, ls="--", zorder=4))
    ax.text(455, 190, "Y Cable\nChain\n(X=505)", fontsize=7, ha="center", va="center", color="#555", zorder=10)

    # Y PETG Belt Covers (Y -39..0)
    for x0 in (-405, 325):
        ax.add_patch(patches.Rectangle((x0, -39), 80, 39, fc="#566573", ec="#1c2833", lw=1.0, zorder=5))
    ax.text(-365, -20, "Y1 Belt", fontsize=6.5, color="white", ha="center", va="center", zorder=10)
    ax.text(365, -20, "Y2 Belt", fontsize=6.5, color="white", ha="center", va="center", zorder=10)

    # Spindle reach at Y_min (-66)
    ax.add_patch(patches.Circle((0, -20), 40, fc="none", ec=C_ACCENT, lw=1.1, ls="--", zorder=6))
    ax.text(50, -18, "Spindle at Y_min\n(front Y=-66)", fontsize=6.8, color=C_ACCENT, va="center", zorder=10)

    # SINGLE REAR-CENTRE DRAIN (X=0, Y=660, Ø50 mm)
    ax.add_patch(patches.Circle((0, 660), 35, fc="white", ec=C_WATER_DARK, lw=1.6, zorder=8))
    ax.add_patch(patches.Circle((0, 660), 25, fc=C_WATER, ec=C_WATER_DARK, lw=1.6, zorder=9))
    ax.annotate("SINGLE DRAIN\nØ50 @ (0, 660)\nSS basket strainer",
                xy=(20, 672), xytext=(185, 722),
                fontsize=7.4, fontweight="bold", color=C_WATER_DARK,
                arrowprops=dict(arrowstyle="->", color=C_WATER_DARK, lw=1.4),
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=C_WATER_DARK, lw=0.9), zorder=11)

    # Coolant flow arrows on sloped EG floor (1.5% slope front -> back)
    arrow_kw = dict(arrowstyle="-|>", color=C_WATER_DARK, lw=1.5, mutation_scale=11)
    for x_tr in (-275, 275):
        ax.annotate("", xy=(x_tr, 685), xytext=(x_tr, 60), arrowprops=arrow_kw, zorder=7)
    ax.annotate("", xy=(-38, 668), xytext=(-270, 692), arrowprops=arrow_kw, zorder=7)
    ax.annotate("", xy=(38, 668), xytext=(270, 692), arrowprops=arrow_kw, zorder=7)
    ax.annotate("", xy=(-20, 625), xytext=(-95, 360), arrowprops=arrow_kw, zorder=7)
    ax.annotate("", xy=(20, 625), xytext=(95, 360), arrowprops=arrow_kw, zorder=7)
    ax.text(-275, 210, "1.5% slope\nfront -> rear", fontsize=7, color=C_WATER_DARK,
            ha="center", va="center", rotation=90, fontweight="bold",
            bbox=dict(boxstyle="square,pad=0.1", fc=C_EG, ec="none", alpha=0.8), zorder=8)

    # Dimensions
    dim_h(ax, -445, 585, 845, "Drip Pan X = 1030 mm (-445 to +585)", offset=8)
    dim_h(ax, -405, 405, -145, "Frame X = 810 mm (±405)", offset=-12)
    dim_v(ax, 625, -100, 800, "Drip Pan Y = 900 mm (-100 to +800)", offset=10)
    dim_v(ax, -485, 0, 708.8, "Base Y = 708.8 mm", offset=-12)

    ax.set_xlim(-535, 675)
    ax.set_ylim(-190, 900)
    ax.axis("off")


def draw_side_section(ax):
    ax.set_title("2. SIDE SECTION (X = 0, looking -X) — Sloped Bed, Pan & Vertical Drop",
                 fontsize=10.5, fontweight="bold", pad=10, loc="left")
    ax.set_aspect("equal")

    # Coordinate system: horizontal = Y (-120..+820), vertical = Z_bench (0 = floor, 785 = bench top)
    # Machine Z=60 (pan bottom) sits on bench top Z_bench = 785 -> offset = +725
    DZ = 725.0

    # Floor line
    ax.axhline(0, color="#444", lw=1.8, zorder=1)
    ax.text(-110, 12, "Workshop Floor (Z = 0)", fontsize=7.5, color="#444")

    # Bench top (2 x 18mm ply = 36 mm, Z_bench 749..785)
    ax.add_patch(patches.Rectangle((-120, 749), 940, 36, fc=C_WOOD, ec=C_WOOD_EDGE, lw=1.2, zorder=2))
    # Clear hole in bench top at Y=660 (Ø65 cutout for 40mm waste)
    ax.add_patch(patches.Rectangle((628, 749), 64, 36, fc="white", ec="none", zorder=3))
    ax.text(80, 767, "Bench Top: 2 x 18 mm Ply (36 mm)", fontsize=7.2, color="#4a3319", va="center", zorder=10)

    # Bench front & rear aprons (38 x 89 CLS, Z_bench 660..749)
    ax.add_patch(patches.Rectangle((-100, 660), 38, 89, fc="#c8a271", ec=C_WOOD_EDGE, lw=1.1, zorder=2))
    ax.add_patch(patches.Rectangle((762, 660), 38, 89, fc="#c8a271", ec=C_WOOD_EDGE, lw=1.1, zorder=2))
    ax.text(781, 650, "Rear\nApron\n(clear!)", fontsize=6.8, color="#5d4037", ha="center", va="top", zorder=10)

    # Lower shelf (Z_bench 102..120)
    ax.add_patch(patches.Rectangle((-100, 102), 900, 18, fc=C_WOOD, ec=C_WOOD_EDGE, lw=1.1, zorder=2))
    ax.text(-90, 126, "Lower Shelf (Z = 120)", fontsize=7.2, color="#5d4037", zorder=10)

    # D-37 Electrical cabinet (front-left, behind section plane, dashed)
    ax.add_patch(patches.Rectangle((-80, 209), 200, 400, fc=C_CAB, ec=C_CAB_EDGE, lw=1.2, ls="--", alpha=0.45, zorder=2))
    ax.text(20, 410, "D-37 Elec.\nCabinet\n(front-left,\nwatertight\npartition)", fontsize=7.2,
            color=C_CAB_EDGE, ha="center", va="center", zorder=10)

    # Watertight partition wall between cabinet and sump
    ax.add_patch(patches.Rectangle((220, 120), 18, 629, fc="#d5d8dc", ec="#566573", lw=1.2, zorder=3))
    ax.text(229, 435, "Watertight Partition", fontsize=7, color="#2c3e50",
            ha="center", va="center", rotation=90, fontweight="bold", zorder=10)

    # Drip pan (Z_mach 60..62 -> Z_bench 785..787, lips Z_mach 60..105 -> Z_bench 785..830)
    pan_pts = [(-100, 830), (-100, 785), (800, 785), (800, 830)]
    ax.plot([p[0] for p in pan_pts], [p[1] for p in pan_pts], color=C_PAN_EDGE, lw=3.0, zorder=6)
    ax.annotate("45 mm Pan Lip\n(enclosure wall\noverlaps inside)",
                xy=(-100, 830), xytext=(-145, 900),
                fontsize=6.8, color=C_PAN_EDGE, va="bottom",
                arrowprops=dict(arrowstyle="->", color=C_PAN_EDGE, lw=1.0), zorder=10)

    # 12 mm steel spacer pads under 6 mm bottom plate (Z_mach 62..74 -> Z_bench 787..799)
    for y_pad in (20, 340, 680):
        ax.add_patch(patches.Rectangle((y_pad, 787), 30, 12, fc="#34495e", ec="#1b2631", lw=0.8, zorder=5))
    ax.annotate("12 mm spacer pads\n(outer splash flows under plate)",
                xy=(35, 793), xytext=(-95, 705),
                fontsize=6.8, color="#2c3e50",
                arrowprops=dict(arrowstyle="->", color="#2c3e50", lw=1.0), zorder=10)

    # 6 mm steel bottom plate (Y 0..708.8, Z_mach 74..80 -> Z_bench 799..805)
    ax.add_patch(patches.Rectangle((0, 799), 635, 6, fc=C_STEEL, ec="#2c3e50", lw=0.9, zorder=5))
    ax.add_patch(patches.Rectangle((685, 799), 23.8, 6, fc=C_STEEL, ec="#2c3e50", lw=0.9, zorder=5))

    # EG Base (Y 0..708.8, Z_mach 80..110..120 sloped floor + plinth Z_mach 140)
    # Sloped floor polygon: (0, 805) -> (708.8, 805) -> (708.8, 835) -> (660, 835) -> (0, 845)
    eg_floor = patches.Polygon(
        [(0, 805), (635, 805), (635, 835), (0, 845)],
        fc=C_EG, ec=C_EG_EDGE, lw=1.1, zorder=4
    )
    ax.add_patch(eg_floor)
    ax.add_patch(patches.Polygon(
        [(685, 805), (708.8, 805), (708.8, 837), (685, 835)],
        fc=C_EG, ec=C_EG_EDGE, lw=1.1, zorder=4
    ))
    # Fixture plate plinth (Y 45..325, Z_mach 110..140 -> Z_bench 835..865)
    ax.add_patch(patches.Rectangle((45, 840), 280, 25, fc=C_EG, ec=C_EG_EDGE, lw=1.0, zorder=4))
    # Fixture plate (Y 45..325, Z_mach 140..165 -> Z_bench 865..890)
    ax.add_patch(patches.Rectangle((45, 865), 280, 25, fc=C_FIXTURE, ec="#34495e", lw=1.1, zorder=5))
    ax.text(185, 877.5, "Fixture Plate (Z=140..165)", fontsize=7.2, ha="center", va="center", fontweight="bold", zorder=10)

    # CY3B10-200 cylinder (Y 335..616, Z_mach 120..132 -> Z_bench 845..857)
    ax.add_patch(patches.Rectangle((335, 845), 281, 14, fc="#f39c12", ec="#9c640c", lw=0.9, zorder=5))
    ax.text(475, 865, "CY3B10-200", fontsize=7, color="#7e5109", ha="center", va="bottom", zorder=10)

    # ATC Rack parked (Y 497..633, Z_mach 164..258 -> Z_bench 889..983)
    ax.add_patch(patches.Rectangle((497, 889), 136, 94, fc="none", ec="#7d3c98", lw=1.2, ls="-.", zorder=5))
    ax.text(565, 936, "Parked ATC\n(extend fwd\nto clean\nstrainer)", fontsize=6.8, color="#6c3483",
            ha="center", va="center", zorder=10)

    # Sink basket strainer & straight vertical 40mm drop pipe at Y=660
    ax.add_patch(patches.Rectangle((635, 785), 50, 50, fc="#aed6f1", ec=C_WATER_DARK, lw=1.2, zorder=7))
    ax.add_patch(patches.Rectangle((640, 710), 40, 75, fc="#5dade2", ec=C_WATER_DARK, lw=1.2, zorder=7))
    ax.add_patch(patches.Rectangle((642, 340), 36, 370, fc=C_WATER, ec=C_WATER_DARK, lw=1.3, zorder=6))
    ax.text(632, 625, "Straight 40 mm\nvertical drop\n(slip-fit / union)", fontsize=7.0,
            color=C_WATER_DARK, ha="right", va="center", fontweight="bold", zorder=10)

    # Pull-out tray + Euro-box sump (Y 340..740 -> 400 mm deep in Y, Z_bench 145..395 -> 250 mm tall)
    ax.add_patch(patches.Rectangle((325, 120), 430, 25, fc="#95a5a6", ec="#2c3e50", lw=1.0, zorder=4))
    ax.text(540, 132.5, "Slide-out Tray / Heavy Drawer Slides", fontsize=6.8,
            color="white", ha="center", va="center", fontweight="bold", zorder=10)
    # Sump tank
    ax.add_patch(patches.Rectangle((340, 145), 400, 250, fc="#ebf5fb", ec="#1f618d", lw=2.0, zorder=5))
    # Coolant level (150 mm deep -> Z_bench 145..295)
    ax.add_patch(patches.Rectangle((343, 148), 394, 147, fc=C_WATER, alpha=0.45, ec="none", zorder=5))
    # Filter sock on inlet
    ax.add_patch(FancyBboxPatch((622, 210), 76, 145, boxstyle="round,pad=0.02,rounding_size=15",
                                fc="#fef9e7", ec="#b7950b", lw=1.3, ls="--", zorder=7))
    ax.text(660, 275, "150 um\nSock", fontsize=7, color="#7d6608", ha="center", va="center", fontweight="bold", zorder=10)
    ax.text(470, 220, "3-Stage Sump\n600 x 400 x 250\n(~45 L gross /\n30 L working)",
            fontsize=7.8, color="#154360", ha="center", va="center", fontweight="bold", zorder=10)

    # Return line from pump up to spindle
    ax.annotate("", xy=(380, 785), xytext=(380, 260),
                arrowprops=dict(arrowstyle="-|>", color="#1e8449", lw=1.6, ls="--"), zorder=7)
    ax.text(392, 485, "Pump return\n(quick-disconnect\nto Loc-Line)", fontsize=6.8, color="#1e8449",
            ha="left", va="center", zorder=10)

    # Dimensions
    dim_v(ax, 825, 120, 749, "Clear under joists = 629 mm", offset=10)
    dim_v(ax, 755, 145, 395, "Sump 250", offset=6, fontsize=7.2)
    dim_v(ax, -135, 0, 785, "Bench top 785", offset=-10)

    ax.set_xlim(-190, 900)
    ax.set_ylim(-40, 1020)
    ax.axis("off")


def draw_sump_detail(ax):
    ax.set_title("3. 3-STAGE UNDER-BENCH SUMP DETAIL (600 x 400 x 250 mm Euro Container — ~45 L Gross / ~30 L Working)",
                 fontsize=10.5, fontweight="bold", pad=10, loc="left")
    ax.set_aspect("equal")

    # Outer tank (X 0..600, Z 0..250)
    ax.add_patch(patches.Rectangle((0, 0), 600, 250, fc="#f4f9fc", ec="#1b4f72", lw=2.4, zorder=2))
    # Lid (Z 250..260) with inlet opening
    ax.add_patch(patches.Rectangle((-6, 250), 50, 10, fc="#85c1e9", ec="#1b4f72", lw=1.2, zorder=3))
    ax.add_patch(patches.Rectangle((126, 250), 480, 10, fc="#85c1e9", ec="#1b4f72", lw=1.2, zorder=3))
    ax.text(365, 270, "Removable Lid (cutout for 40 mm drop pipe + pump hose quick-disconnect)",
            fontsize=7.8, color="#1b4f72", ha="center", va="bottom", zorder=10)

    # Water fill (Z 0..150 working level = 36 L gross / ~30 L net)
    ax.add_patch(patches.Rectangle((3, 3), 594, 147, fc=C_WATER, alpha=0.38, ec="none", zorder=2))
    ax.plot([3, 597], [150, 150], color=C_WATER_DARK, lw=1.4, ls="--", zorder=4)
    ax.text(588, 156, "Working Level (150 mm, ~30 L)", fontsize=7.5, color=C_WATER_DARK, ha="right", va="bottom", zorder=10)
    ax.text(464, 240, "Surge Headroom:\n100 mm (~15 L)", fontsize=6.8,
            color="#566573", ha="right", va="top", zorder=10)

    # Tramp oil skim layer on Chamber 1 top
    ax.add_patch(patches.Rectangle((3, 146), 217, 6, fc="#d4ac0d", alpha=0.7, ec="none", zorder=4))
    ax.text(174, 166, "Tramp oil trapped\nbehind under-baffle", fontsize=6.8, color="#9a7d0a", ha="center", zorder=10)

    # Drop pipe + 150 um filter sock in Chamber 1 (X 0..220)
    ax.add_patch(patches.Rectangle((65, 200), 40, 100, fc=C_WATER, ec=C_WATER_DARK, lw=1.5, zorder=5))
    ax.text(85, 312, "40 mm Gravity Return\nfrom (0, 660) Drain", fontsize=7.8, color=C_WATER_DARK,
            ha="center", va="bottom", fontweight="bold", zorder=10)
    ax.add_patch(FancyBboxPatch((45, 55), 80, 155, boxstyle="round,pad=0.02,rounding_size=18",
                                fc="#fef9e7", ec="#b7950b", lw=1.6, ls="--", zorder=6))
    ax.text(85, 130, "100-200 um\nWashable\nNylon Filter\nSock", fontsize=7.5, color="#7d6608",
            ha="center", va="center", fontweight="bold", zorder=10)

    # Magnet bar + settling tray at bottom of Chamber 1
    ax.add_patch(patches.Rectangle((20, 8), 180, 16, fc="#7f8c8d", ec="#2c3e50", lw=1.1, zorder=5))
    ax.text(110, 16, "Removable Chip Tray + Magnet Bar", fontsize=6.8, color="white",
            ha="center", va="center", fontweight="bold", zorder=10)

    # Baffle 1: Under-flow baffle at X=220 (Z 40..220) — blocks floating tramp oil
    ax.add_patch(patches.Rectangle((220, 40), 8, 180, fc="#34495e", ec="#1b2631", lw=1.2, zorder=6))
    ax.text(224, 226, "Baffle 1\n(Under)", fontsize=7, color="#2c3e50", ha="center", va="bottom", fontweight="bold", zorder=10)

    # Baffle 2: Over-flow weir at X=350 (Z 0..135) — traps settled fines
    ax.add_patch(patches.Rectangle((350, 0), 8, 135, fc="#34495e", ec="#1b2631", lw=1.2, zorder=6))
    ax.text(335, 195, "Baffle 2\n(Over Weir\n135 mm)", fontsize=7, color="#2c3e50", ha="center", va="bottom", fontweight="bold", zorder=10)

    # Stage 2: Settling zone (X 228..350) + Air stone
    ax.add_patch(patches.Rectangle((270, 8), 40, 14, fc="#5dade2", ec="#1b4f72", lw=1.0, zorder=5))
    for bx, by in ((282, 62), (294, 86), (288, 112), (296, 134)):
        ax.add_patch(patches.Circle((bx, by), 3.2, fc="white", ec="#2980b9", lw=0.8, zorder=6))
    ax.text(290, 26, "Air stone\n(anti-stink)", fontsize=6.8, color="#1b4f72", ha="center", va="bottom", zorder=10)

    # Flow path arrows through baffles
    fkw = dict(arrowstyle="-|>", color="#1b4f72", lw=1.8, mutation_scale=12)
    ax.annotate("", xy=(255, 22), xytext=(190, 22), arrowprops=fkw, zorder=7)
    ax.annotate("", xy=(385, 142), xytext=(325, 142), arrowprops=fkw, zorder=7)

    # Stage 3: Clean pump chamber (X 358..600)
    ax.add_patch(FancyBboxPatch((425, 10), 95, 85, boxstyle="round,pad=0.02,rounding_size=8",
                                fc="#27ae60", ec="#145a32", lw=1.5, zorder=6))
    ax.text(472, 52, "Coolant Pump\n40-60 W\n(M8/M9 relay)", fontsize=7.5, color="white",
            ha="center", va="center", fontweight="bold", zorder=10)

    # Pump discharge + tee + bypass ball valve + delivery to Loc-Line
    ax.plot([472, 472], [95, 305], color="#1e8449", lw=2.5, zorder=5)
    ax.annotate("", xy=(472, 308), xytext=(472, 275),
                arrowprops=dict(arrowstyle="-|>", color="#1e8449", lw=2.0), zorder=7)
    ax.text(472, 315, "To 2 x 1/4\" Loc-Line Nozzles\n(with quick-disconnect)", fontsize=7.8,
            color="#1e8449", ha="center", va="bottom", fontweight="bold", zorder=10)

    # Bypass loop back into sump
    ax.plot([472, 555, 555], [195, 195, 125], color="#1e8449", lw=2.0, ls="-", zorder=5)
    ax.annotate("", xy=(555, 118), xytext=(555, 145),
                arrowprops=dict(arrowstyle="-|>", color="#1e8449", lw=1.8), zorder=7)
    ax.add_patch(patches.Rectangle((502, 185), 26, 20, fc="#f4d03f", ec="#7d6608", lw=1.2, zorder=7))
    ax.text(515, 212, "Bypass\nValve", fontsize=6.8, color="#7d6608", ha="center", va="bottom", fontweight="bold", zorder=10)

    # Chamber labels & dimensions
    dim_h(ax, 0, 220, -24, "Stage 1: Dirty / Sock (220)", offset=-12, fontsize=7.8)
    dim_h(ax, 220, 350, -24, "Stage 2: Clarifier (130)", offset=-12, fontsize=7.8)
    dim_h(ax, 350, 600, -24, "Stage 3: Clean Pump (250)", offset=-12, fontsize=7.8)
    dim_v(ax, -22, 0, 250, "250 mm", offset=-10, fontsize=8)

    ax.set_xlim(-65, 645)
    ax.set_ylim(-60, 355)
    ax.axis("off")


def main():
    fig = plt.figure(figsize=(15.5, 11.2), facecolor=C_BG)
    fig.suptitle("Type_0_v6 Flood-Coolant Drip Pan & 3-Stage Sump Layout (D-397)",
                 fontsize=13.5, fontweight="bold", y=0.985)

    gs = fig.add_gridspec(2, 2, height_ratios=[1.25, 0.95], hspace=0.14, wspace=0.06,
                          left=0.02, right=0.98, top=0.935, bottom=0.02)
    ax_plan = fig.add_subplot(gs[0, 0])
    ax_side = fig.add_subplot(gs[0, 1])
    ax_sump = fig.add_subplot(gs[1, :])

    draw_plan(ax_plan)
    draw_side_section(ax_side)
    draw_sump_detail(ax_sump)

    svg_path = OUT / "v6_drip_pan_sump.svg"
    png_path = OUT / "v6_drip_pan_sump.png"
    fig.savefig(svg_path, format="svg", facecolor=C_BG)
    fig.savefig(png_path, format="png", dpi=160, facecolor=C_BG)
    plt.close(fig)
    print(f"Wrote {svg_path}")
    print(f"Wrote {png_path}")


if __name__ == "__main__":
    main()
