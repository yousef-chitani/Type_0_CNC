"""Type_0_v6 enclosure (2020 extrusion + clear PC, French doors) & 1220x1220 bench + pull-out sump.

Run inside Fusion 360 via fusion_mcp_execute (not python). Never saves the document.
Creates two top-level occurrences in Type_0_v6:
  1. V6 Enclosure (2020 Extrusion + PC, D-401)
  2. V6 Bench & Under-Bench Sump (1220x1220, D-402)
"""
import adsk.core, adsk.fusion, math


def _pt(x, y, z):
    return adsk.core.Point3D.create(x / 10.0, y / 10.0, z / 10.0)


def _box(comp, x0, x1, y0, y1, z0, z1, name):
    """Create an axis-aligned box body in comp using Fusion cm units from mm args."""
    sk = comp.sketches.add(comp.xYConstructionPlane)
    sk.sketchCurves.sketchLines.addTwoPointRectangle(_pt(x0, y0, 0), _pt(x1, y1, 0))
    prof = sk.profiles.item(0)
    ext = comp.features.extrudeFeatures
    inp = ext.createInput(prof, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
    inp.startExtent = adsk.fusion.OffsetStartDefinition.create(
        adsk.core.ValueInput.createByReal(z0 / 10.0)
    )
    inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal((z1 - z0) / 10.0))
    feat = ext.add(inp)
    body = feat.bodies.item(0)
    body.name = name
    return body


def _cyl_z(comp, cx, cy, r, z0, z1, name):
    """Create a vertical cylinder in comp (mm)."""
    sk = comp.sketches.add(comp.xYConstructionPlane)
    sk.sketchCurves.sketchCircles.addByCenterRadius(_pt(cx, cy, 0), r / 10.0)
    prof = sk.profiles.item(0)
    ext = comp.features.extrudeFeatures
    inp = ext.createInput(prof, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
    inp.startExtent = adsk.fusion.OffsetStartDefinition.create(
        adsk.core.ValueInput.createByReal(z0 / 10.0)
    )
    inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal((z1 - z0) / 10.0))
    feat = ext.add(inp)
    body = feat.bodies.item(0)
    body.name = name
    return body


def _cut_cyl_z(comp, cx, cy, r, z0, z1, targets):
    """Cut a vertical circular hole through target bodies (mm)."""
    sk = comp.sketches.add(comp.xYConstructionPlane)
    sk.sketchCurves.sketchCircles.addByCenterRadius(_pt(cx, cy, 0), r / 10.0)
    prof = sk.profiles.item(0)
    ext = comp.features.extrudeFeatures
    inp = ext.createInput(prof, adsk.fusion.FeatureOperations.CutFeatureOperation)
    inp.startExtent = adsk.fusion.OffsetStartDefinition.create(
        adsk.core.ValueInput.createByReal(z0 / 10.0)
    )
    inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal((z1 - z0) / 10.0))
    inp.participantBodies = targets
    ext.add(inp)


def _get_appearance(design, lib_name_substr, app_name_substr):
    app = adsk.core.Application.get()
    # First check already in design
    for a in design.appearances:
        if app_name_substr.lower() in a.name.lower():
            return a
    for lib in app.materialLibraries:
        if lib_name_substr.lower() in lib.name.lower():
            for a in lib.appearances:
                if app_name_substr.lower() in a.name.lower():
                    return design.appearances.addByCopy(a, a.name)
    return None


def _paint(bodies, appearance):
    if not appearance:
        return
    for b in bodies:
        b.appearance = appearance


def _build_enclosure(root, design, apps):
    occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    comp = occ.component
    comp.name = "V6 Enclosure (2020 Extrusion + PC, D-401)"

    # Coordinates (mm):
    # Internal clear: X[-450, 590] (1040 W), Y[-100, 810] (910 D), Z[74, 874] (800 H above bench)
    # External 2020 frame: X[-470, 610] (1080 W), Y[-120, 830] (950 D), Z[74, 894] (820 H)
    x0, x1 = -470.0, 610.0
    y0, y1 = -120.0, 830.0
    z0, z1 = 74.0, 894.0
    t = 20.0  # 2020 extrusion

    frame_bodies = []
    # 4 vertical corner posts (full height z0..z1)
    for nm, xa, ya in [
        ("Post FL", x0, y0),
        ("Post FR", x1 - t, y0),
        ("Post RL", x0, y1 - t),
        ("Post RR", x1 - t, y1 - t),
    ]:
        frame_bodies.append(_box(comp, xa, xa + t, ya, ya + t, z0, z1, nm))

    # Bottom & top rails along X (between corner posts: x0+t .. x1-t)
    for nm, ya, za in [
        ("Bottom Rail Front", y0, z0),
        ("Bottom Rail Rear", y1 - t, z0),
        ("Top Rail Front", y0, z1 - t),
        ("Top Rail Rear", y1 - t, z1 - t),
    ]:
        frame_bodies.append(_box(comp, x0 + t, x1 - t, ya, ya + t, za, za + t, nm))

    # Bottom & top rails along Y (between corner posts: y0+t .. y1-t)
    for nm, xa, za in [
        ("Bottom Rail Left", x0, z0),
        ("Bottom Rail Right", x1 - t, z0),
        ("Top Rail Left", x0, z1 - t),
        ("Top Rail Right", x1 - t, z1 - t),
    ]:
        frame_bodies.append(_box(comp, xa, xa + t, y0 + t, y1 - t, za, za + t, nm))

    # Roof centre cross-brace along Y (prevents PC roof sag, mounts LED bar)
    xm = (x0 + x1) / 2.0  # +70.0
    frame_bodies.append(_box(comp, xm - t / 2, xm + t / 2, y0 + t, y1 - t, z1 - t, z1, "Top Cross-Brace"))

    # Bottom front internal drip lip (angled/stepped return lip behind doors, Z=94..114)
    drip_lip = _box(comp, x0 + t, x1 - t, y0 + t - 4, y0 + t, z0 + t, z0 + t + 18, "Front Drip Lip")
    frame_bodies.append(drip_lip)

    _paint(frame_bodies, apps["alu"])

    # Clear PC fixed panels (4 mm thick, sides & rear only; roof is opaque 4 mm ACP/ply)
    pc_bodies = []
    pt = 4.0
    pc_bodies.append(_box(comp, x0 + 8, x0 + 8 + pt, y0 + t, y1 - t, z0 + t, z1 - t, "PC Side Panel Left (4mm)"))
    pc_bodies.append(_box(comp, x1 - 8 - pt, x1 - 8, y0 + t, y1 - t, z0 + t, z1 - t, "PC Side Panel Right (4mm)"))
    pc_bodies.append(_box(comp, x0 + t, x1 - t, y1 - 8 - pt, y1 - 8, z0 + t, z1 - t, "PC Rear Panel (4mm)"))

    # Opaque roof panel (4 mm ACP / sealed ply — not PC)
    roof = _box(comp, x0 + t, x1 - t, y0 + t, y1 - t, z1 - 8 - pt, z1 - 8, "Opaque Roof Panel (4mm ACP/Ply)")
    _paint([roof], apps["steel"])

    # Double French swing doors (6 mm clear PC, front face flush at Y = y0)
    dt = 6.0
    # Left door: x0+t .. xm-2 ; Right door: xm+2 .. x1-t ; Z: z0+t+2 .. z1-t-2
    pc_bodies.append(_box(comp, x0 + t, xm - 2.0, y0, y0 + dt, z0 + t + 2.0, z1 - t - 2.0, "PC French Door Left (6mm)"))
    pc_bodies.append(_box(comp, xm + 2.0, x1 - t, y0, y0 + dt, z0 + t + 2.0, z1 - t - 2.0, "PC French Door Right (6mm)"))
    _paint(pc_bodies, apps["pc"])

    # Door hardware (6 hinges, 2 handles, E15 door interlock switch, rear bulkhead plate, LED bar)
    hw_bodies = []
    for hz in (220.0, 484.0, 748.0):
        hw_bodies.append(_box(comp, x0 + 2, x0 + 38, y0 - 8, y0, hz - 20, hz + 20, f"Hinge L Z{int(hz)}"))
        hw_bodies.append(_box(comp, x1 - 38, x1 - 2, y0 - 8, y0, hz - 20, hz + 20, f"Hinge R Z{int(hz)}"))
    # Door handles
    hw_bodies.append(_box(comp, xm - 38, xm - 20, y0 - 28, y0, 430, 540, "Door Handle Left"))
    hw_bodies.append(_box(comp, xm + 20, xm + 38, y0 - 28, y0, 430, 540, "Door Handle Right"))
    # E15 door interlock switch at top centre
    hw_bodies.append(_box(comp, xm - 20, xm + 20, y0 + t, y0 + t + 32, z1 - t - 36, z1 - t, "E15 Door Interlock"))
    # Rear cable/pneumatic/coolant bulkhead plate (lower rear-right)
    hw_bodies.append(_box(comp, 360, 560, y1 - 14, y1 - 2, 104, 224, "Rear Bulkhead Plate (Cable/Air/Coolant)"))
    # N03 LED light bar under top cross-brace
    hw_bodies.append(_box(comp, xm - 15, xm + 15, 100, 600, z1 - t - 12, z1 - t, "N03 24V LED Light Bar"))
    _paint(hw_bodies, apps["dark"])

    return occ


def _build_bench_and_sump(root, design, apps):
    occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    comp = occ.component
    comp.name = "V6 Bench & Under-Bench Sump (1220x1220, D-402)"

    # Bench coordinates in Type_0_v6 world (mm):
    # CNC + enclosure aligned flush back (Y = +830) and flush left (X = -470) on 1220 x 1220 top
    # -> 270 mm front workbench ledge (Y = -390..-120) and 140 mm right side ledge (X = +610..+750)
    # Top surface Z = 74.0 (matches 6mm steel bottom plate bottom, D-399)
    # Workshop floor Z = 74.0 - 785.0 = -711.0 (D-75)
    bx0, bx1 = -470.0, 750.0   # 1220 W, flush left with enclosure (X = -470)
    by0, by1 = -390.0, 830.0   # 1220 D, flush back with enclosure (Y = +830)
    z_top = 74.0
    z_floor = z_top - 785.0    # -711.0
    z_frame = z_top - 36.0     # +38.0 (below 2 x 18mm ply)
    z_apron0 = z_frame - 89.0  # -51.0
    z_shelf1 = z_floor + 120.0 # -591.0
    z_shelf0 = z_shelf1 - 18.0 # -609.0
    z_rail0 = z_shelf0 - 63.0  # -672.0
    z_foot1 = z_floor + 30.0   # -681.0

    inset = 10.0  # 10 mm inset from 1220 edge -> 1048 mm clear between 76mm legs
    lw, ld = 76.0, 89.0
    aw = 38.0

    ply_bodies = []
    # Top 2 x 18 mm plywood layers
    top1 = _box(comp, bx0, bx1, by0, by1, z_frame, z_frame + 18.0, "Bench Top Layer 1 (18mm Ply)")
    top2 = _box(comp, bx0, bx1, by0, by1, z_frame + 18.0, z_top, "Bench Top Layer 2 (18mm Ply)")
    # Cut Ø65 mm drain hole at (X=0, Y=660) through both top layers (89.5 mm clear of rear apron Y=782)
    _cut_cyl_z(comp, 0.0, 660.0, 32.5, z_frame - 2.0, z_top + 2.0, [top1, top2])
    ply_bodies.extend([top1, top2])

    # Lower shelf (between legs)
    xin0, xin1 = bx0 + inset + lw, bx1 - inset - lw  # -384 .. +664 (1048 mm)
    yin0, yin1 = by0 + inset, by1 - inset            # -380 .. +820
    ply_bodies.append(_box(comp, xin0, xin1, yin0, yin1, z_shelf0, z_shelf1, "Lower Shelf (18mm Ply)"))

    # Sealed 12 mm plywood L-shaped watertight partition isolating Front-Left Dry Bay
    # (X = -384..+232, Y = -342..-100) from Unified Wet Section (rear + front-right) — zero pipe penetrations!
    part_side = _box(comp, 232.0, 244.0, yin0 + aw, -88.0, z_shelf1, z_frame, "Watertight Partition Side (12mm Sealed Ply)")
    part_back = _box(comp, xin0, 232.0, -100.0, -88.0, z_shelf1, z_frame, "Watertight Partition Rear (12mm Sealed Ply)")
    ply_bodies.extend([part_side, part_back])

    # Back panel & left/right outer panels (12 mm ply)
    ply_bodies.append(_box(comp, bx0 + inset, bx1 - inset, yin1, yin1 + 12.0, z_foot1, z_frame, "Bench Back Panel (12mm Ply)"))
    ply_bodies.append(_box(comp, bx0 + inset - 12.0, bx0 + inset, yin0, yin1, z_foot1, z_frame, "Bench Side Panel L (12mm Ply)"))
    ply_bodies.append(_box(comp, bx1 - inset, bx1 - inset + 12.0, yin0, yin1, z_foot1, z_frame, "Bench Side Panel R (12mm Ply)"))
    _paint(ply_bodies, apps["ply"])

    # CLS timber frame (legs, aprons, joists, lower rails, cabinet stands)
    cls_bodies = []
    for side, xa in [("L", bx0 + inset), ("R", bx1 - inset - lw)]:
        for fb, ya in [("Front", by0 + inset), ("Rear", by1 - inset - ld)]:
            cls_bodies.append(_box(comp, xa, xa + lw, ya, ya + ld, z_foot1, z_frame, f"Leg {side} {fb} (76x89)"))
        xa_a = bx0 + inset if side == "L" else bx1 - inset - aw
        cls_bodies.append(_box(comp, xa_a, xa_a + aw, by0 + inset + ld, by1 - inset - ld, z_apron0, z_frame, f"Side Apron {side}"))
        cls_bodies.append(_box(comp, xa_a, xa_a + aw, by0 + inset + ld, by1 - inset - ld, z_rail0, z_shelf0, f"Side Rail {side}"))

    # Front & rear aprons + lower rails
    for fb, ya in [("Front", by0 + inset), ("Rear", by1 - inset - aw)]:
        cls_bodies.append(_box(comp, xin0, xin1, ya, ya + aw, z_apron0, z_frame, f"{fb} Apron (38x89)"))
        cls_bodies.append(_box(comp, xin0, xin1, ya, ya + aw, z_rail0, z_shelf0, f"{fb} Rail (38x63)"))

    # Two doubled 76 x 89 joists under YFrame tubes (Left: X=-384..-308 clear of left leg; Right: X=+327..+403)
    cls_bodies.append(_box(comp, -384.0, -308.0, by0 + inset + aw, by1 - inset - aw, z_apron0, z_frame, "Joist Left (under Y1)"))
    cls_bodies.append(_box(comp, 327.0, 403.0, by0 + inset + aw, by1 - inset - aw, z_apron0, z_frame, "Joist Right (under Y2)"))

    # Cabinet stands (2 x 38x89 on shelf under E12 cabinet in Front-Left Dry Bay)
    cx0, cy0 = -380.0, -340.0
    cw, cd, ch = 600.0, 200.0, 400.0
    cab_z0 = z_shelf1 + 89.0  # -502.0
    cls_bodies.append(_box(comp, cx0, cx0 + aw, cy0, cy0 + cd, z_shelf1, cab_z0, "Cabinet Stand L"))
    cls_bodies.append(_box(comp, cx0 + cw - aw, cx0 + cw, cy0, cy0 + cd, z_shelf1, cab_z0, "Cabinet Stand R"))
    _paint(cls_bodies, apps["cls"])

    # 4 x T02 levelling feet
    feet = []
    for sx, fx in [("L", bx0 + inset + lw / 2), ("R", bx1 - inset - lw / 2)]:
        for fb, fy in [("F", by0 + inset + ld / 2), ("R", by1 - inset - ld / 2)]:
            feet.append(_cyl_z(comp, fx, fy, 25.0, z_floor, z_foot1, f"T02 Foot {sx}{fb}"))
    _paint(feet, apps["dark"])

    # --- Front-Left Dry Bay: Electrical Cabinet + Mini-PC ---
    cab = _box(comp, cx0, cx0 + cw, cy0, cy0 + cd, cab_z0, cab_z0 + ch, "E12 Electrical Cabinet (600x200x400, D-37)")
    _paint([cab], apps["steel"])

    # Mini-PC right at the front on the shelf underneath the cabinet (39 mm air gap below cabinet)
    mini_pc = _box(comp, -320.0, -140.0, -330.0, -130.0, z_shelf1, z_shelf1 + 50.0, "E02 Mini-PC (Front Dry Bay)")
    _paint([mini_pc], apps["dark"])

    # --- Unified Wet Section: Pull-Out 400x600x250 Coolant Sump + 20L Spindle Bucket ---
    # Wet bay front-right pull-out lane: X = +244..+664 (420 W).
    # Sump box: X = +254..+654 (400 W), Y = +140..+740 (600 D), Z = -581..-331 (250 H)
    sx0, sx1 = 254.0, 654.0
    sy0, sy1 = 140.0, 740.0
    sz0, sz1 = z_shelf1 + 10.0, z_shelf1 + 260.0  # -581 .. -331 (10mm HDPE slide strips)

    # Spindle cooling bucket (S05, 20 L, Ø310 x 370) in the same wet section behind the dry partition
    bucket = _cyl_z(comp, -160.0, 300.0, 155.0, z_shelf1, z_shelf1 + 370.0, "S05 Spindle Cooling Bucket (20L, Wet Section)")
    _paint([bucket], apps["blue"])

    # HDPE slide strips running to front apron so Euro box slides straight out the front-right
    strips = [
        _box(comp, sx0 + 20, sx0 + 60, by0 + inset + aw, sy1 + 20, z_shelf1, sz0, "Sump Slide Strip L (HDPE)"),
        _box(comp, sx1 - 60, sx1 - 20, by0 + inset + aw, sy1 + 20, z_shelf1, sz0, "Sump Slide Strip R (HDPE)"),
    ]
    _paint(strips, apps["pc"])

    # Hollow Euro box (6 mm walls/floor)
    wt = 6.0
    sump_outer = _box(comp, sx0, sx1, sy0, sy1, sz0, sz1, "Euro-Box Sump 400x600x250 (D-397)")
    sk = comp.sketches.add(comp.xYConstructionPlane)
    sk.sketchCurves.sketchLines.addTwoPointRectangle(_pt(sx0 + wt, sy0 + wt, 0), _pt(sx1 - wt, sy1 - wt, 0))
    inp = comp.features.extrudeFeatures.createInput(sk.profiles.item(0), adsk.fusion.FeatureOperations.CutFeatureOperation)
    inp.startExtent = adsk.fusion.OffsetStartDefinition.create(adsk.core.ValueInput.createByReal((sz0 + wt) / 10.0))
    inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal((sz1 - sz0) / 10.0))
    inp.participantBodies = [sump_outer]
    comp.features.extrudeFeatures.add(inp)

    # 3-stage baffles inside sump
    baffle1 = _box(comp, sx0 + wt, sx1 - wt, 534.0, 540.0, sz0 + 45.0, sz1 - 15.0, "Sump Baffle 1 (Under-Weir)")
    baffle2 = _box(comp, sx0 + wt, sx1 - wt, 334.0, 340.0, sz0 + wt, sz0 + 175.0, "Sump Baffle 2 (Over-Weir)")
    _paint([sump_outer, baffle1, baffle2], apps["blue"])

    # Stage 1 filter sock (Ø100 x 200) & Stage 3 submersible pump
    sock = _cyl_z(comp, 340.0, 660.0, 50.0, sz0 + 50.0, sz1 - 10.0, "Stage 1 Filter Sock (100-200um)")
    pump = _box(comp, 390.0, 520.0, 180.0, 300.0, sz0 + wt, sz0 + 130.0, "Stage 3 Coolant Pump (M8/M9)")
    _paint([sock], apps["pc"])
    _paint([pump], apps["dark"])

    # Ø50 mm Drain Pipe from (0, 660, Z=74) straight down through bench top then 45° chute to Stage 1 (310, 660, Z=-300)
    # Entirely inside the wet section (no penetration through watertight dry-bay partition!)
    pipe_vert = _cyl_z(comp, 0.0, 660.0, 25.0, -10.0, 74.0, "Drain Stub Ø50 (Vertical)")
    sk3 = comp.sketches.add(comp.xYConstructionPlane)
    sk3.is3D = True
    l1 = sk3.sketchCurves.sketchLines.addByTwoPoints(_pt(0.0, 660.0, +10.0), _pt(310.0, 660.0, -300.0))
    path = comp.features.createPath(l1)
    pi = comp.constructionPlanes.createInput()
    pi.setByDistanceOnPath(l1, adsk.core.ValueInput.createByReal(0.0))
    pln = comp.constructionPlanes.add(pi)
    sk_c = comp.sketches.add(pln)
    sk_c.sketchCurves.sketchCircles.addByCenterRadius(adsk.core.Point3D.create(0, 0, 0), 2.5)  # 25 mm radius = Ø50
    sw_inp = comp.features.sweepFeatures.createInput(
        sk_c.profiles.item(0), path, adsk.fusion.FeatureOperations.NewBodyFeatureOperation
    )
    sw_feat = comp.features.sweepFeatures.add(sw_inp)
    pipe_chute = sw_feat.bodies.item(0)
    pipe_chute.name = "Drain Chute Ø50 (45 deg to Stage 1)"
    _paint([pipe_vert, pipe_chute], apps["steel"])

    return occ


def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    root = design.rootComponent

    tl_before = design.timeline.count
    unhealthy_before = sum(
        1 for i in range(tl_before)
        if design.timeline.item(i).healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState
    )

    # Remove previous runs of these two components if present
    for nm in (
        "V6 Enclosure (2020 Extrusion + PC, D-401):1",
        "V6 Bench & Under-Bench Sump (1220x1220, D-402):1",
    ):
        old = root.occurrences.itemByName(nm)
        if old:
            old.deleteMe()

    apps = {
        "alu": _get_appearance(design, "Appearance", "Aluminum - Satin"),
        "pc": _get_appearance(design, "Appearance", "Polycarbonate (Clear)"),
        "ply": _get_appearance(design, "Appearance", "Birch"),
        "cls": _get_appearance(design, "Appearance", "Pine"),
        "steel": _get_appearance(design, "Appearance", "Steel - Satin"),
        "blue": _get_appearance(design, "Appearance", "Plastic - Matte (Blue)"),
        "dark": _get_appearance(design, "Appearance", "Plastic - Matte (Black)"),
    }

    enc_occ = _build_enclosure(root, design, apps)
    bench_occ = _build_bench_and_sump(root, design, apps)

    tl_after = design.timeline.count
    unhealthy_after = sum(
        1 for i in range(tl_after)
        if design.timeline.item(i).healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState
    )

    ebb = enc_occ.boundingBox
    bbb = bench_occ.boundingBox
    print(f"Timeline: {tl_before} -> {tl_after} (+{tl_after - tl_before} items)")
    print(f"Unhealthy: {unhealthy_before} -> {unhealthy_after} (new errors: {unhealthy_after - unhealthy_before})")
    print(f"Enclosure bbox: X[{ebb.minPoint.x*10:.1f}, {ebb.maxPoint.x*10:.1f}] Y[{ebb.minPoint.y*10:.1f}, {ebb.maxPoint.y*10:.1f}] Z[{ebb.minPoint.z*10:.1f}, {ebb.maxPoint.z*10:.1f}]")
    print(f"Bench+Sump bbox: X[{bbb.minPoint.x*10:.1f}, {bbb.maxPoint.x*10:.1f}] Y[{bbb.minPoint.y*10:.1f}, {bbb.maxPoint.y*10:.1f}] Z[{bbb.minPoint.z*10:.1f}, {bbb.maxPoint.z*10:.1f}]")
