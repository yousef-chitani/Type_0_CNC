"""Build V6 HMI Console (27-inch portrait monitor, 15 mm bezel + Isolator/E-Stop/VFD control panel
on extended 2020 extrusion bay) in Type_0_v6 (D-406).

Run inside Fusion 360 via fusion_mcp_execute (not python). Never saves the document.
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


def _cyl_y(comp, cx, cz, r, y0, y1, name):
    """Cylinder along Y axis (mm) using XZ plane + modelToSketchSpace."""
    sk = comp.sketches.add(comp.xZConstructionPlane)
    p_sk = sk.modelToSketchSpace(_pt(cx, 0, cz))
    sk.sketchCurves.sketchCircles.addByCenterRadius(p_sk, r / 10.0)
    inp = comp.features.extrudeFeatures.createInput(
        sk.profiles.item(0), adsk.fusion.FeatureOperations.NewBodyFeatureOperation
    )
    # Check XZ plane normal direction: extrude symmetrically or offset along Y
    # In Fusion XZ plane, normal is -Y! So start at -y1, distance (y1 - y0) goes toward -Y (i.e. y1 -> y0).
    # Verify: normal = (0, -1, 0) -> offset d places start at y = -d.
    inp.startExtent = adsk.fusion.OffsetStartDefinition.create(adsk.core.ValueInput.createByReal(-y1 / 10.0))
    inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal((y1 - y0) / 10.0))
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

    # Hide the old Switch Plate & 63A Isolator on top of V6 Electronics Enclosure (now on lower HMI panel)
    elec_occ = root.occurrences.itemByName("V6 Electronics Enclosure (500x500x200, D-403):1")
    if elec_occ:
        for sub in elec_occ.component.allOccurrences:
            sn = sub.name.lower()
            if "switch plate" in sn or "466-138" in sn or "isolation switch" in sn:
                sub.isLightBulbOn = False

    old = root.occurrences.itemByName("V6 HMI Console (27in Portrait + Controls, D-406):1")
    if old:
        old.deleteMe()

    occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    comp = occ.component
    comp.name = "V6 HMI Console (27in Portrait + Controls, D-406)"

    alu = _get_app(design, "Aluminum - Satin")
    dark = _get_app(design, "Plastic - Matte (Black)")
    steel = _get_app(design, "Steel - Satin")
    red = _get_app(design, "Plastic - Matte (Red)")
    yellow = _get_app(design, "Plastic - Matte (Yellow)")
    green = _get_app(design, "Plastic - Matte (Green)")
    blue = _get_app(design, "Plastic - Matte (Blue)")

    # 1. Extended 2020 extrusion bay (X = +345..+795, Y = -100..-80, Z = 74..894)
    y0, y1 = -100.0, -80.0
    frame = [
        _box(comp, 345.0, 775.0, y0, y1, 74.0, 94.0, "2020 HMI Bottom Rail"),
        _box(comp, 345.0, 775.0, y0, y1, 874.0, 894.0, "2020 HMI Top Rail"),
        _box(comp, 345.0, 775.0, y0, y1, 250.0, 270.0, "2020 HMI Mid Rail"),
        _box(comp, 775.0, 795.0, y0, y1, 74.0, 894.0, "2020 HMI Outer Right Post"),
        _box(comp, 588.0, 608.0, y0, y1, 270.0, 874.0, "2020 VESA Vertical Spine"),
        _box(comp, 548.0, 648.0, y0 - 4.0, y0, 534.0, 634.0, "VESA 100x100 Plate"),
    ]
    _paint(frame, alu)

    # 2. 27" Portrait Monitor (366 W x 628 H x 40 D, 15 mm bezel)
    # X = +415..+781 (70 mm clear of right door hinge +345), Y = -144..-104, Z = 270..898
    mx0, mx1 = 415.0, 781.0
    mz0, mz1 = 270.0, 898.0
    bz = 15.0
    mon_body = _box(comp, mx0, mx1, -138.0, -104.0, mz0, mz1, "27in Portrait Monitor Chassis (366x628)")
    # 15 mm front bezel strips around active area
    bezel = [
        _box(comp, mx0, mx1, -144.0, -138.0, mz0, mz0 + bz, "Bezel Bottom (15mm)"),
        _box(comp, mx0, mx1, -144.0, -138.0, mz1 - bz, mz1, "Bezel Top (15mm)"),
        _box(comp, mx0, mx0 + bz, -144.0, -138.0, mz0 + bz, mz1 - bz, "Bezel Left (15mm)"),
        _box(comp, mx1 - bz, mx1, -144.0, -138.0, mz0 + bz, mz1 - bz, "Bezel Right (15mm)"),
    ]
    _paint([mon_body] + bezel, dark)
    screen = _box(comp, mx0 + bz, mx1 - bz, -140.0, -138.0, mz0 + bz, mz1 - bz, "27in Active Display (336x598)")
    _paint([screen], blue)

    # 3. Lower Control Panel Box (X = +415..+775, Y = -104..-40, Z = 94..250 -> 360 W x 156 H)
    panel = _box(comp, 415.0, 775.0, -104.0, -40.0, 94.0, 250.0, "Lower Control Panel Box (360x156)")
    _paint([panel], steel)

    # Place REAL Switch Plate (HY VFD, E-Stop, Stop, Start) and REAL RS PRO 466-138 63A Isolator
    # from V6 Electronics Enclosure (never stand-ins, per CLAUDE.md!)
    if elec_occ:
        sp_occ = iso_occ = None
        for sub in elec_occ.component.allOccurrences:
            sn = sub.name.lower()
            if sn.startswith("switch plate:"):
                sp_occ = sub
            elif sn.startswith("rs pro 466-138"):
                iso_occ = sub

        def full_world(sub):
            res = adsk.core.Matrix3D.create()
            cur = sub
            while cur is not None:
                res.transformBy(cur.transform2)
                cur = cur.assemblyContext
            res.transformBy(elec_occ.transform2)
            return res

        def make_delta(tx_mm, ty_mm, tz_mm):
            m = adsk.core.Matrix3D.create()
            m.setWithCoordinateSystem(
                adsk.core.Point3D.create(tx_mm / 10.0, ty_mm / 10.0, tz_mm / 10.0),
                adsk.core.Vector3D.create(0, 0, -1),
                adsk.core.Vector3D.create(1, 0, 0),
                adsk.core.Vector3D.create(0, -1, 0),
            )
            return m

        if sp_occ:
            m_sp = full_world(sp_occ)
            m_sp.transformBy(make_delta(185.0, 494.0, 862.0))
            comp.occurrences.addExistingComponent(sp_occ.component, m_sp)
        if iso_occ:
            m_iso = full_world(iso_occ)
            m_iso.transformBy(make_delta(-131.1, 501.0, 861.5))
            comp.occurrences.addExistingComponent(iso_occ.component, m_iso)

    tl_after = design.timeline.count
    unhealthy_after = sum(
        1 for i in range(tl_after)
        if design.timeline.item(i).healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState
    )
    print(f"Built V6 HMI Console (D-406). Timeline: {tl_before} -> {tl_after}, new errors: {unhealthy_after - unhealthy_before}")
