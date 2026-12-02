"""True-Scale Comparison Sketch: Slide-Out Backplate Options for Type_0_v6 Sealed Upper Cabinet.

Option A: 400 mm Full-Extension Ball-Bearing Drawer Slides (45 x 12.7 mm)
  - Mounted on inner front wall (Y=-88) & inner rear wall (Y=+798) at Z=560..605
  - Clears centered 120 mm rear fan (Z=647..767) by 42 mm and connector sub-plate (Y=-50..770) completely
  - Pulls 400 mm straight out +X through the open service door for live probing / DIP switches / swaps
  - Internal ~450 mm service loop to Z=532 hybrid bulkhead stays plugged in during live pull-out

Option B: Keyhole Lift-and-Pull on the 8 Square Standoffs (16x16x20 mm)
  - Zero extra hardware: 8x keyhole slots (Ø10.5 lower / 5.8x10 upper) on the 820x330 steel backplate
  - Loosen 8x M5 bolts 2 turns, lift +8 mm, pull straight out +X through the open service door

Run: $env:PYTHONUTF8=1; python tools/v6_slideout_options_sketch.py
Outputs: docs/sketches/v6_slideout_options.png and .svg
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
    fig = plt.figure(figsize=(18.5, 10.4), dpi=160)
    fig.patch.set_facecolor("#ffffff")
    fig.suptitle(
        "Type_0_v6 Sealed Upper Cabinet — Slide-Out Backplate Comparison: Option A (400 mm Drawer Slides) vs. Option B (Keyhole Standoffs)",
        fontsize=13.0, fontweight="bold", y=0.978
    )

    gs = GridSpec(2, 2, figure=fig, width_ratios=[1.55, 1.0], height_ratios=[1.12, 1.0],
                  wspace=0.18, hspace=0.30, left=0.05, right=0.975, top=0.922, bottom=0.06)

    ax_a_plan = fig.add_subplot(gs[0, 0])  # Option A: Plan view (Y vs X, showing closed + extended +400mm!)
    ax_a_sec  = fig.add_subplot(gs[0, 1])  # Option A: Rear-wall elevation / Z-clearance (X vs Z)
    ax_b_sec  = fig.add_subplot(gs[1, 0])  # Option B: Cross-section showing lift & pull (X vs Z)
    ax_b_det  = fig.add_subplot(gs[1, 1])  # Option B: Zoomed Keyhole Slot + Square Standoff detail

    # =========================================================================
    # PANEL A1 (Top-Left): OPTION A — PLAN VIEW (Y = -120..830, X = 315..1120)
    # =========================================================================
    ax_a_plan.set_xlim(-130, 845)
    ax_a_plan.set_ylim(310, 1040)
    ax_a_plan.set_aspect("equal")
    ax_a_plan.grid(True, linestyle=":", alpha=0.25)
    ax_a_plan.set_xlabel("Bench Y (mm)   [Front Wall Y = -90  |  Rear Wall Y = +800]", fontsize=8.8)
    ax_a_plan.set_ylabel("World X (mm)\n[Inside Cab 345..775  →  Pulled Out +X]", fontsize=8.5)
    ax_a_plan.set_title("Option A (Plan): 400 mm Full-Extension Slides — Live Pull-Out +400 mm Past Door!",
                        fontsize=10.3, fontweight="bold", pad=7, color="#1b4f72")

    # Cabinet perimeter (X=325..795, Y=-100..810)
    rect(ax_a_plan, -100, 325, 810, 795, fc="#f8f9f9", ec="#2c3e50", lw=1.6, zorder=1)
    rect(ax_a_plan, -88, 345, 798, 775, fc="#ffffff", ec="#95a5a6", lw=0.9, ls=":", zorder=1)

    # Connector sub-plate on floor (X=575..745, Y=-50..770)
    rect(ax_a_plan, -50, 575, 770, 745, fc="#eafaf1", ec="#1e8449", lw=1.1, ls="--", alpha=0.8, zorder=2)
    ax_a_plan.text(360, 660, "Z=532 Removable Hybrid Connector Sub-Plate\n(X=575..745, Y=-50..770 — 100% clear of slides!)",
                   ha="center", va="center", fontsize=6.7, color="#145a32", fontweight="bold", zorder=3)

    # Rear 120mm fan silhouette (X=500..620, Y=768..798)
    rect(ax_a_plan, 768, 500, 798, 620, fc="#d6eaf8", ec="#2980b9", lw=1.1, ls="--", zorder=2)
    ax_a_plan.text(783, 560, "Fan\n(Z=647..767)", ha="center", va="center", fontsize=5.3, color="#1b4f72", rotation=90, fontweight="bold", zorder=3)

    # 2x 400 mm Drawer Slides mounted on inner front (Y=-88..-75.3) & inner rear (Y=785.3..798) walls, X=365..765
    for sy0, sy1, lbl in ((-88, -75.3, "Front 400mm Slide\n(12.7 mm thick)\n38 mm gap avail."),
                          (785.3, 798, "Rear 400mm Slide\n(12.7 mm thick)\n28 mm gap avail.")):
        # Fixed outer member (X=365..765)
        rect(ax_a_plan, sy0, 365, sy1, 765, fc="#566573", ec="#111", lw=1.1, zorder=4)
        # Extended inner member (dashed, X=765..965)
        rect(ax_a_plan, sy0 + 2, 765, sy1 - 2, 965, fc="#aed6f1", ec="#2980b9", lw=1.0, ls="--", zorder=4)

    ax_a_plan.text(-82, 470, "Front Slide\n(Y=-88..-75)", ha="center", va="center", fontsize=5.8, color="#1b4f72", rotation=90, fontweight="bold",
                   bbox=dict(boxstyle="round,pad=0.15", fc="#fff", ec="#2980b9", lw=0.7), zorder=6)
    ax_a_plan.text(792, 470, "Rear Slide\n(Y=785..798)", ha="center", va="center", fontsize=5.8, color="#1b4f72", rotation=90, fontweight="bold",
                   bbox=dict(boxstyle="round,pad=0.15", fc="#fff", ec="#2980b9", lw=0.7), zorder=6)

    # Backplate CLOSED position (X=365..368, Y=-50..770) + L-brackets to slides
    rect(ax_a_plan, -50, 365, 770, 372, fc="#2c3e50", ec="#111", lw=1.3, zorder=5)
    # L-brackets spanning Y=-75..-50 and Y=770..785 at X=365..420
    rect(ax_a_plan, -75, 365, -50, 415, fc="#f4d03f", ec="#7d6608", lw=1.0, zorder=5)
    rect(ax_a_plan, 770, 365, 785, 415, fc="#f4d03f", ec="#7d6608", lw=1.0, zorder=5)
    # HY VFD closed footprint (X=372..512, Y=620..745)
    rect(ax_a_plan, 620, 372, 745, 512, fc="#7d3c98", ec="#4a235a", lw=1.0, alpha=0.85, zorder=4)
    ax_a_plan.text(682, 442, "VFD\n(Closed)", ha="center", va="center", fontsize=6.2, color="#fff", fontweight="bold", zorder=5)
    ax_a_plan.text(300, 385, "820×330 Backplate — CLOSED (X = 365)", ha="center", va="bottom", fontsize=6.6, color="#2c3e50", fontweight="bold", zorder=6)

    # Backplate EXTENDED (+400 mm -> X=765..772) + VFD extended (X=772..912)
    rect(ax_a_plan, -50, 815, 770, 822, fc="#2980b9", ec="#1b4f72", lw=1.4, ls="--", alpha=0.85, zorder=5)
    rect(ax_a_plan, -75, 815, -50, 865, fc="#f9e79f", ec="#b7950b", lw=1.0, ls="--", zorder=5)
    rect(ax_a_plan, 770, 815, 785, 865, fc="#f9e79f", ec="#b7950b", lw=1.0, ls="--", zorder=5)
    rect(ax_a_plan, 620, 822, 745, 962, fc="#af7ac5", ec="#6c3483", lw=1.0, ls="--", alpha=0.75, zorder=4)
    ax_a_plan.text(682, 892, "VFD\n(Pulled\nOut!)", ha="center", va="center", fontsize=6.2, color="#fff", fontweight="bold", zorder=5)
    ax_a_plan.text(280, 845, "820×330 Backplate — PULLED OUT (+400 mm) FOR LIVE SERVICING\n• Full access to Mesa, CL57T DIPs, MCBs, VFD & rear wiring!\n• Disconnect levers release tray to carry to workbench",
                   ha="center", va="bottom", fontsize=6.7, color="#1b4f72", fontweight="bold",
                   bbox=dict(boxstyle="round,pad=0.3", fc="#ebf5fb", ec="#2980b9", lw=0.9), zorder=6)

    # Pull-out arrow
    ax_a_plan.annotate("", xy=(140, 812), xytext=(140, 375),
                       arrowprops=dict(arrowstyle="->", color="#2980b9", lw=2.4), zorder=6)
    ax_a_plan.text(148, 520, "400 mm\nSlide\nTravel", ha="left", va="center", fontsize=6.8, color="#1b4f72", fontweight="bold", zorder=6)

    # Internal service loop curve from extended backplate back to floor sub-plate
    ax_a_plan.plot([360, 360, 400, 400], [815, 740, 740, 680], color="#e67e22", lw=2.0, ls="-", zorder=6)
    ax_a_plan.text(406, 755, "~450 mm internal\nservice loop", ha="left", va="center", fontsize=6.0, color="#a04000", fontweight="bold", zorder=6)

    # =========================================================================
    # PANEL A2 (Top-Right): OPTION A — Z-CLEARANCE SECTION (X vs Z at Rear Wall)
    # =========================================================================
    ax_a_sec.set_xlim(305, 830)
    ax_a_sec.set_ylim(505, 915)
    ax_a_sec.set_aspect("equal")
    ax_a_sec.grid(True, linestyle=":", alpha=0.25)
    ax_a_sec.set_xlabel("World X (mm)", fontsize=8.8)
    ax_a_sec.set_ylabel("World Z (mm)", fontsize=8.8)
    ax_a_sec.set_title("Option A (Section): Slide Height Z = 560..605 Clears Fan & Bulkhead",
                       fontsize=10.3, fontweight="bold", pad=7, color="#1b4f72")

    # Frame + Roof + Sealed Bulkhead Floor
    rect(ax_a_sec, 325, 854, 345, 894, fc="#abebc6", ec="#145a32", lw=1.1, zorder=3)
    rect(ax_a_sec, 325, 520, 345, 560, fc="#abebc6", ec="#145a32", lw=1.1, zorder=3)
    rect(ax_a_sec, 775, 874, 795, 894, fc="#bdc3c7", ec="#2c3e50", lw=1.1, zorder=3)
    rect(ax_a_sec, 775, 520, 795, 540, fc="#bdc3c7", ec="#2c3e50", lw=1.1, zorder=3)
    rect(ax_a_sec, 345, 882, 775, 886, fc="#aed6f1", ec="#1b4f72", lw=1.1, zorder=3)
    rect(ax_a_sec, 345, 528, 775, 532, fc="#2e86c1", ec="#1b4f72", lw=1.3, zorder=3)

    # Centered 120 mm Rear Fan (X=500..620, Z=647..767)
    rect(ax_a_sec, 500, 647, 620, 767, fc="#d6eaf8", ec="#2980b9", lw=1.4, zorder=3)
    ax_a_sec.text(560, 707, "Centered 120 mm\nIntake Fan\n(X=500..620,\nZ=647..767)", ha="center", va="center",
                  fontsize=6.5, color="#1b4f72", fontweight="bold", zorder=4)

    # 400 mm Drawer Slide mounted on Rear ACP Wall at Z=560..605, X=365..765!
    rect(ax_a_sec, 365, 560, 765, 605, fc="#566573", ec="#111", lw=1.3, zorder=5)
    ax_a_sec.text(565, 582.5, "400 mm Ball-Bearing Slide (45 H × 12.7 T, Z = 560..605)",
                  ha="center", va="center", fontsize=6.5, color="#fff", fontweight="bold", zorder=6)

    # Clearance dimension between Fan bottom (647) and Slide top (605) = 42 mm!
    ax_a_sec.annotate("", xy=(650, 647), xytext=(650, 605),
                      arrowprops=dict(arrowstyle="<->", color="#1e8449", lw=1.6), zorder=6)
    ax_a_sec.text(658, 626, "42 mm clear\nbelow fan!", ha="left", va="center", fontsize=6.8, color="#145a32", fontweight="bold", zorder=6)

    # Clearance dimension between Slide bottom (560) and Bulkhead floor (532) = 28 mm!
    ax_a_sec.annotate("", xy=(420, 560), xytext=(420, 532),
                      arrowprops=dict(arrowstyle="<->", color="#1e8449", lw=1.5), zorder=6)
    ax_a_sec.text(428, 546, "28 mm clear\nabove floor", ha="left", va="center", fontsize=6.4, color="#145a32", fontweight="bold", zorder=6)

    # Backplate profile (X=365..368, Z=542..872) + L-bracket + thumbscrew lock
    rect(ax_a_sec, 365, 542, 368.5, 872, fc="#2c3e50", ec="#111", lw=1.2, zorder=6)
    ax_a_sec.text(392, 835, "2× Knurled Thumbscrews\nlock tray when closed\n(zero machining rattle)",
                  ha="left", va="center", fontsize=6.4, color="#7d6608", fontweight="bold",
                  bbox=dict(boxstyle="round,pad=0.25", fc="#fef9e7", ec="#d4ac0d", lw=0.9), zorder=6)

    # =========================================================================
    # PANEL B1 (Bottom-Left): OPTION B — KEYHOLE LIFT & PULL (X vs Z)
    # =========================================================================
    ax_b_sec.set_xlim(300, 880)
    ax_b_sec.set_ylim(505, 915)
    ax_b_sec.set_aspect("equal")
    ax_b_sec.grid(True, linestyle=":", alpha=0.25)
    ax_b_sec.set_xlabel("World X (mm)", fontsize=8.8)
    ax_b_sec.set_ylabel("World Z (mm)", fontsize=8.8)
    ax_b_sec.set_title("Option B (Section): Keyhole Lift-and-Pull on the 8 Existing Square Standoffs (Zero Extra Hardware)",
                       fontsize=10.3, fontweight="bold", pad=7, color="#145a32")

    # Frame + Roof + Sealed Bulkhead Floor
    rect(ax_b_sec, 325, 854, 345, 894, fc="#abebc6", ec="#145a32", lw=1.1, zorder=3)
    rect(ax_b_sec, 325, 520, 345, 560, fc="#abebc6", ec="#145a32", lw=1.1, zorder=3)
    rect(ax_b_sec, 775, 874, 795, 894, fc="#bdc3c7", ec="#2c3e50", lw=1.1, zorder=3)
    rect(ax_b_sec, 775, 520, 795, 540, fc="#bdc3c7", ec="#2c3e50", lw=1.1, zorder=3)
    rect(ax_b_sec, 345, 882, 775, 886, fc="#aed6f1", ec="#1b4f72", lw=1.1, zorder=3)
    rect(ax_b_sec, 345, 528, 775, 532, fc="#2e86c1", ec="#1b4f72", lw=1.3, zorder=3)

    # 8x Square Standoffs (16x16x20 mm, X=345..365, centered Z=550 & Z=864) + M5 bolts loosened 2 turns
    for sz in (550.0, 864.0):
        rect(ax_b_sec, 345, sz - 8, 365, sz + 8, fc="#f9e79f", ec="#7d6608", lw=1.1, zorder=4)
        rect(ax_b_sec, 340, sz - 2.5, 376, sz + 2.5, fc="#e74c3c", ec="#922b21", lw=0.9, zorder=5)
        rect(ax_b_sec, 374, sz - 4.5, 379, sz + 4.5, fc="#c0392b", ec="#78281f", lw=0.9, zorder=5)

    # Backplate seated (X=365..368, Z=542..872) + VFD
    rect(ax_b_sec, 365, 542, 368.5, 872, fc="#2c3e50", ec="#111", lw=1.3, zorder=5)
    rect(ax_b_sec, 368.5, 600, 508.5, 773, fc="#7d3c98", ec="#4a235a", lw=1.1, alpha=0.85, zorder=4)
    ax_b_sec.text(438.5, 686, "HY VFD\n(140 mm D)", ha="center", va="center", fontsize=6.6, color="#fff", fontweight="bold", zorder=5)

    # Connectors on floor (X=575..745, Z=532..565)
    rect(ax_b_sec, 575, 532, 745, 535, fc="#1e8449", ec="#145a32", lw=1.1, zorder=4)
    rect(ax_b_sec, 610, 535, 710, 565, fc="#27ae60", ec="#145a32", lw=0.9, alpha=0.75, zorder=4)
    ax_b_sec.text(660, 550, "Bulkhead Plugs", ha="center", va="center", fontsize=5.8, color="#fff", fontweight="bold", zorder=5)

    # Step 1, 2, 3 callout path: Lift +8 mm -> Pull +X straight out
    ax_b_sec.annotate("", xy=(555, 700), xytext=(555, 665),
                      arrowprops=dict(arrowstyle="->", color="#1e8449", lw=2.2), zorder=6)
    ax_b_sec.annotate("", xy=(850, 700), xytext=(555, 700),
                      arrowprops=dict(arrowstyle="->", color="#1e8449", lw=2.2), zorder=6)
    ax_b_sec.text(705, 725, "1. Loosen 8× M5 bolts 2 turns\n2. Lift plate +8 mm (10 mm clear below roof!)\n3. Pull straight out +X over bulkhead plugs",
                  ha="center", va="bottom", fontsize=6.8, color="#145a32", fontweight="bold",
                  bbox=dict(boxstyle="round,pad=0.35", fc="#eafaf1", ec="#1e8449", lw=1.0), zorder=7)

    ax_b_sec.text(705, 625, "PROS: £0 extra cost, zero rattle, lightest\nCONS: Must support plate by hand;\nno cantilevered live-service position",
                  ha="center", va="center", fontsize=6.5, color="#2c3e50",
                  bbox=dict(boxstyle="round,pad=0.3", fc="#ffffff", ec="#95a5a6", lw=0.9), zorder=6)

    # =========================================================================
    # PANEL B2 (Bottom-Right): OPTION B — ZOOMED KEYHOLE SLOT DETAIL (mm)
    # =========================================================================
    ax_b_det.set_xlim(-22, 22)
    ax_b_det.set_ylim(-24, 24)
    ax_b_det.set_aspect("equal")
    ax_b_det.grid(True, linestyle=":", alpha=0.3)
    ax_b_det.set_xlabel("Local Y along Backplate (mm)", fontsize=8.8)
    ax_b_det.set_ylabel("Local Z (mm)   [0 = Standoff M5 Bolt Center]", fontsize=8.8)
    ax_b_det.set_title("Option B (Detail): Keyhole Slot in 2 mm Steel Backplate",
                       fontsize=10.3, fontweight="bold", pad=7, color="#145a32")

    # 16x16 square standoff behind plate (dashed)
    rect(ax_b_det, -8, -8, 8, 8, fc="#fef9e7", ec="#b7950b", lw=1.5, ls="--", zorder=2)
    ax_b_det.text(0, 12.5, "16 × 16 × 20 mm Square Standoff (behind plate)", ha="center", va="bottom",
                  fontsize=6.8, color="#7d6608", fontweight="bold")

    # Keyhole cutout: upper slot (5.8 mm wide, Z = -2..+3) + lower clearance circle (Ø10.5 mm at Z = -8)
    # Draw lower circle (Ø10.5 -> r=5.25) centered at (0, -8)
    c_bot = patches.Circle((0, -8.0), radius=5.25, fc="#ffffff", ec="#2c3e50", lw=1.8, zorder=4)
    ax_b_det.add_patch(c_bot)
    # Upper shank slot (5.8 mm wide -> x = -2.9..+2.9, Z = -8..+3)
    rect(ax_b_det, -2.9, -8.0, 2.9, 0.0, fc="#ffffff", ec="#2c3e50", lw=1.8, zorder=4)
    c_top = patches.Circle((0, 0.0), radius=2.9, fc="#ffffff", ec="#2c3e50", lw=1.8, zorder=4)
    ax_b_det.add_patch(c_top)
    # Clean interior white fill so keyhole reads as one continuous slot
    rect(ax_b_det, -2.6, -8.0, 2.6, 0.0, fc="#ffffff", ec="none", zorder=5)
    c_bot2 = patches.Circle((0, -8.0), radius=4.9, fc="#ffffff", ec="none", zorder=5)
    ax_b_det.add_patch(c_bot2)
    c_top2 = patches.Circle((0, 0.0), radius=2.6, fc="#ffffff", ec="none", zorder=5)
    ax_b_det.add_patch(c_top2)

    # M5 socket head cap screw head (Ø8.5 mm -> r=4.25) seated at Z=0
    c_bolt = patches.Circle((0, 0.0), radius=4.25, fc="#e74c3c", ec="#922b21", lw=1.2, alpha=0.55, zorder=6)
    ax_b_det.add_patch(c_bolt)
    ax_b_det.plot(0, 0, "k+", ms=6, zorder=7)

    # Annotations
    ax_b_det.annotate("Seated M5 Bolt\n(Ø5.8 slot, Ø8.5 head)", xy=(2.9, 0.0), xytext=(9.5, 4.5),
                      fontsize=6.5, color="#922b21", fontweight="bold",
                      arrowprops=dict(arrowstyle="->", color="#c0392b", lw=1.3), zorder=8)
    ax_b_det.annotate("Ø10.5 mm Release Hole\n(Bolt head passes\nwhen lifted +8 mm)", xy=(5.0, -8.0), xytext=(8.5, -15.5),
                      fontsize=6.5, color="#145a32", fontweight="bold",
                      arrowprops=dict(arrowstyle="->", color="#1e8449", lw=1.3), zorder=8)
    ax_b_det.annotate("", xy=(-13, 0), xytext=(-13, -8),
                      arrowprops=dict(arrowstyle="<->", color="#1b4f72", lw=1.5), zorder=7)
    ax_b_det.text(-14.2, -4, "8 mm\nlift", ha="right", va="center", fontsize=6.6, color="#1b4f72", fontweight="bold")

    out_png = OUT / "v6_slideout_options.png"
    out_svg = OUT / "v6_slideout_options.svg"
    fig.savefig(out_png, dpi=160)
    fig.savefig(out_svg)
    plt.close(fig)
    print(f"Wrote {out_png} and {out_svg}")


if __name__ == "__main__":
    build()
