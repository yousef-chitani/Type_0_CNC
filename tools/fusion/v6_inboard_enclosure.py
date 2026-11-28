"""Remodel V6 Enclosure as compact Datron-style 690 x 910 x 820 mm inboard wet-zone box
with Z = 305..520 mm accordion-bellows gantry-travel windows (D-404).

Run inside Fusion 360 via fusion_mcp_execute (not python). Never saves the document.
Replaces V6 Enclosure (2020 Extrusion + PC, D-401):1 without touching the bench, electronics, or drives.
"""
import adsk.core, adsk.fusion


def _pt(x, y, z):
    return adsk.core.Point3D.create(x / 10.0, y / 10.0, z / 10.0)


def _box(comp, x0, x1, y0, y1, z0, z1, name):
    sk = comp.sketches.add(comp.xYConstructionPlane)
    sk.sketchCurves.sketchLines.addTwoPointRectangle(_pt(x0, y0, 0), _pt(x1, y1, 0))
    inp = comp.features.extrudeFeatures.createInput(
        sk.profiles.item(0), adsk.fusion.FeatureOperations.NewBodyFeatureOperation
    )
    inp.startExtent = adsk.fusion.OffsetStartDefinition.create(adsk.core.ValueInput.createByReal(z0 / 10.0))
    inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal((z1 - z0) / 10.0))
    feat = comp.features.extrudeFeatures.add(inp)
    b = feat.bodies.item(0)
    b.name = name
    return b


def _bellows(comp, x_outer, sign_in, y0, y1, z0, z1, n_pleats, depth_mm, name):
    """Create a pleated accordion-bellows body along Y (extruded Z=z0..z1)."""
    sk = comp.sketches.add(comp.xYConstructionPlane)
    lines = sk.sketchCurves.sketchLines
    dy = (y1 - y0) / (2.0 * n_pleats)
    t_wall = 2.0  # 2 mm bellows wall thickness
    pts_outer = []
    pts_inner = []
    for i in range(2 * n_pleats + 1):
        y = y0 + i * dy
        xo = x_outer + (sign_in * depth_mm if (i % 2 == 1) else 0.0)
        xi = xo + sign_in * t_wall
        pts_outer.append(_pt(xo, y, 0))
        pts_inner.append(_pt(xi, y, 0))
    # Closed zig-zag ribbon loop
    for i in range(len(pts_outer) - 1):
        lines.addByTwoPoints(pts_outer[i], pts_outer[i + 1])
    lines.addByTwoPoints(pts_outer[-1], pts_inner[-1])
    for i in range(len(pts_inner) - 1, 0, -1):
        lines.addByTwoPoints(pts_inner[i], pts_inner[i - 1])
    lines.addByTwoPoints(pts_inner[0], pts_outer[0])

    inp = comp.features.extrudeFeatures.createInput(
        sk.profiles.item(0), adsk.fusion.FeatureOperations.NewBodyFeatureOperation
    )
    inp.startExtent = adsk.fusion.OffsetStartDefinition.create(adsk.core.ValueInput.createByReal(z0 / 10.0))
    inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal((z1 - z0) / 10.0))
    feat = comp.features.extrudeFeatures.add(inp)
    b = feat.bodies.item(0)
    b.name = name
    return b


def _get_app(design, substr):
    for a in design.appearances:
        if substr.lower() in a.name.lower():
            return a
    app = adsk.core.Application.get()
    for lib in app.materialLibraries:
        if "appearance" in lib.name.lower():
            for a in lib.appearances:
                if substr.lower() in a.name.lower():
                    return design.appearances.addByCopy(a, a.name)
    return None


def _paint(bodies, app):
    if app:
        for b in bodies:
            b.appearance = app


def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    root = design.rootComponent

    tl_before = design.timeline.count
    unhealthy_before = sum(
        1 for i in range(tl_before)
        if design.timeline.item(i).healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState
    )

    # Remove old enclosure (D-401 or previous D-404 run)
    for nm in (
        "V6 Enclosure (2020 Extrusion + PC, D-401):1",
        "V6 Enclosure (690x910 Inboard Bellows, D-404):1",
    ):
        old = root.occurrences.itemByName(nm)
        if old:
            old.deleteMe()

    occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    comp = occ.component
    comp.name = "V6 Enclosure (690x910 Inboard Bellows, D-404)"

    # Compact inboard wet-zone coordinates (mm):
    # Inner wet zone: X[-325, +325] (650 W, flush with YFrame inner faces & EG base)
    # Outer 2020 frame: X[-345, +345] (690 W), Y[-100, +810] (910 D), Z[74, 894] (820 H)
    # Gantry-travel window on X = ±325 walls: Z = 305..520 (215 mm tall, clears X motor Z_max=515.5)
    x0, x1 = -345.0, 345.0
    y0, y1 = -100.0, 810.0
    z0, z1 = 74.0, 894.0
    t = 20.0
    z_slot0, z_slot1 = 305.0, 520.0

    alu = _get_app(design, "Aluminum - Satin")
    pc = _get_app(design, "Polycarbonate (Clear)")
    white = _get_app(design, "Plastic - Matte (White)")
    if not white:
        white = _get_app(design, "Paint - Enamel Glossy (White)")
    dark = _get_app(design, "Plastic - Matte (Black)")

    frame = []
    # 4 full-height vertical 2020 corner posts (front Y=-100..-80 clears belt covers; rear Y=790..810 clears YFrame)
    for nm, xa, ya in [
        ("Post FL", x0, y0),
        ("Post FR", x1 - t, y0),
        ("Post RL", x0, y1 - t),
        ("Post RR", x1 - t, y1 - t),
    ]:
        frame.append(_box(comp, xa, xa + t, ya, ya + t, z0, z1, nm))

    # Front & rear X rails (bottom & top)
    for nm, ya, za in [
        ("Bottom Rail Front", y0, z0),
        ("Bottom Rail Rear", y1 - t, z0),
        ("Top Rail Front", y0, z1 - t),
        ("Top Rail Rear", y1 - t, z1 - t),
    ]:
        frame.append(_box(comp, x0 + t, x1 - t, ya, ya + t, za, za + t, nm))

    # Side Y rails: top perimeter (Z=874..894) + upper bellows-track mullion (Z=520..540)
    for nm, xa, za in [
        ("Top Rail Left", x0, z1 - t),
        ("Top Rail Right", x1 - t, z1 - t),
        ("Bellows Top Track Left", x0, z_slot1),
        ("Bellows Top Track Right", x1 - t, z_slot1),
    ]:
        frame.append(_box(comp, xa, xa + t, y0 + t, y1 - t, za, za + t, nm))

    # Central roof cross-brace (X = -10..+10) + front internal drip lip
    frame.append(_box(comp, -10.0, 10.0, y0 + t, y1 - t, z1 - t, z1, "Top Cross-Brace"))
    frame.append(_box(comp, x0 + t, x1 - t, y0 + t - 4, y0 + t, z0 + t, z0 + t + 18, "Front Drip Lip"))
    _paint(frame, alu)

    # Opaque white 4 mm ACP (Dibond) panels: upper sides (Z=540..874), rear (Z=94..874), roof (Z=882..886),
    # plus lower side splash walls (X=±319..±325, Z=270..305 extending D-398 splash tub up to bellows bottom track,
    # and front/rear cheeks Y=-80..0 & Y=708.8..790 closing the lower wet zone cleanly)
    acp = []
    pt = 4.0
    acp.append(_box(comp, x0 + 8, x0 + 8 + pt, y0 + t, y1 - t, z_slot1 + t, z1 - t, "ACP Upper Side Left (4mm)"))
    acp.append(_box(comp, x1 - 8 - pt, x1 - 8, y0 + t, y1 - t, z_slot1 + t, z1 - t, "ACP Upper Side Right (4mm)"))
    acp.append(_box(comp, x0 + t, x1 - t, y1 - 8 - pt, y1 - 8, z0 + t, z1 - t, "ACP Rear Panel (4mm)"))
    acp.append(_box(comp, x0 + t, x1 - t, y0 + t, y1 - t, z1 - 8 - pt, z1 - 8, "ACP Opaque Roof (4mm)"))
    # Lower side splash extensions (Z = 270..305 above D-398 splash tub + front/rear lower cheeks Z = 74..305)
    acp.append(_box(comp, -325.0, -319.0, 0.0, 708.8, 270.0, z_slot0, "Splash Extension Left (Z270..305)"))
    acp.append(_box(comp, 319.0, 325.0, 0.0, 708.8, 270.0, z_slot0, "Splash Extension Right (Z270..305)"))
    acp.append(_box(comp, -325.0, -319.0, y0 + t, 0.0, z0, z_slot0, "Lower Front Cheek Left"))
    acp.append(_box(comp, 319.0, 325.0, y0 + t, 0.0, z0, z_slot0, "Lower Front Cheek Right"))
    acp.append(_box(comp, -325.0, -319.0, 708.8, y1 - t, z0, z_slot0, "Lower Rear Cheek Left"))
    acp.append(_box(comp, 319.0, 325.0, 708.8, y1 - t, z0, z_slot0, "Lower Rear Cheek Right"))
    _paint(acp, white)

    # 4 x Black Pleated Accordion Bellows (Z = 305..520, 10 mm pleat depth inboard from X = ±325)
    # Front bellows: Y = -80 .. +547 (16 pleats); Rear bellows: Y = +676 .. +790 (5 compressed pleats)
    bellows = [
        _bellows(comp, -325.0, +1.0, y0 + t, 547.0, z_slot0, z_slot1, 16, 10.0, "Accordion Bellows Left Front"),
        _bellows(comp, -325.0, +1.0, 676.0, y1 - t, z_slot0, z_slot1, 5, 10.0, "Accordion Bellows Left Rear"),
        _bellows(comp, +325.0, -1.0, y0 + t, 547.0, z_slot0, z_slot1, 16, 10.0, "Accordion Bellows Right Front"),
        _bellows(comp, +325.0, -1.0, 676.0, y1 - t, z_slot0, z_slot1, 5, 10.0, "Accordion Bellows Right Rear"),
    ]
    _paint(bellows, dark)

    # Front Double French Swing Doors (6 mm clear PC, 2 x 323 x 776 mm)
    doors = [
        _box(comp, x0 + t, -2.0, y0, y0 + 6.0, z0 + t + 2.0, z1 - t - 2.0, "PC French Door Left (6mm)"),
        _box(comp, 2.0, x1 - t, y0, y0 + 6.0, z0 + t + 2.0, z1 - t - 2.0, "PC French Door Right (6mm)"),
    ]
    _paint(doors, pc)

    # Hardware: 6 hinges, 2 handles, E15 door interlock, N03 LED bar, rear bulkhead
    hw = []
    for hz in (220.0, 484.0, 748.0):
        hw.append(_box(comp, x0 + 2, x0 + 38, y0 - 8, y0, hz - 20, hz + 20, f"Hinge L Z{int(hz)}"))
        hw.append(_box(comp, x1 - 38, x1 - 2, y0 - 8, y0, hz - 20, hz + 20, f"Hinge R Z{int(hz)}"))
    hw.append(_box(comp, -34, -16, y0 - 28, y0, 430, 540, "Door Handle Left"))
    hw.append(_box(comp, 16, 34, y0 - 28, y0, 430, 540, "Door Handle Right"))
    hw.append(_box(comp, -20, 20, y0 + t, y0 + t + 32, z1 - t - 36, z1 - t, "E15 Door Interlock"))
    hw.append(_box(comp, -15, 15, 100, 600, z1 - t - 12, z1 - t, "N03 24V LED Light Bar"))
    hw.append(_box(comp, 120, 300, y1 - 14, y1 - 2, 104, 224, "Rear Bulkhead Plate (Air/Coolant)"))
    _paint(hw, dark)

    tl_after = design.timeline.count
    unhealthy_after = sum(
        1 for i in range(tl_after)
        if design.timeline.item(i).healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState
    )
    print(f"Built D-404 690x910x820 Inboard Bellows Enclosure. Timeline: {tl_before} -> {tl_after}, new errors: {unhealthy_after - unhealthy_before}")
