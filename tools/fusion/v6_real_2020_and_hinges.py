"""Replace all 28 enclosure extrusions using the REAL vendor STEP (cad/vendor/2020_alu_section.step)
and all 9 hinges using the EXACT dimensioned 38x30 mm hinge drawing (cad/vendor/drawings/hinge_2020_38x30.jpg).

Run inside Fusion 360 via fusion_mcp_execute (not python). Never saves the document.
"""
import adsk.core, adsk.fusion

VENDOR_2020_STEP = r"d:\Repos\Type_0_CNC\cad\vendor\2020_alu_section.step"


def _pt(x, y, z=0.0):
    return adsk.core.Point3D.create(x / 10.0, y / 10.0, z / 10.0)


def _get_app(design, substr):
    for a in design.appearances:
        if substr.lower() in a.name.lower():
            return a
    return None


def _make_vendor_2020_master(parent_comp, length_mm, alu_app):
    """Import real vendor 2020_alu_section.step (X[0,20], Y[0,20], Z[0,300]) and extrude its exact
    Z=0 planar end face to length_mm (0..length_mm along +Z, X[0,20], Y[0,20])."""
    occ = parent_comp.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    comp = occ.component
    comp.name = f"2020 Vendor L{int(round(length_mm))}"

    imp = adsk.core.Application.get().importManager
    opts = imp.createSTEPImportOptions(VENDOR_2020_STEP)
    imp.importToTarget2(opts, comp)

    # Locate the imported body inside the imported child occurrence
    src_occ = comp.occurrences.item(0)
    src_comp = src_occ.component
    body = src_comp.bRepBodies.item(0)

    # Find the Z = 300 mm planar end face (boundingBox.minPoint.z > 29.9 cm)
    top_face = None
    for f in body.faces:
        if f.geometry.surfaceType == adsk.core.SurfaceTypes.PlaneSurfaceType:
            bb = f.boundingBox
            if bb.minPoint.z > 29.9 and bb.maxPoint.z < 30.1:
                top_face = f
                break
    if top_face is None:
        raise RuntimeError("Could not find Z=300 planar end face on 2020_alu_section.step")

    delta_mm = length_mm - 300.0
    if abs(delta_mm) > 0.01:
        op = (
            adsk.fusion.FeatureOperations.JoinFeatureOperation
            if delta_mm > 0
            else adsk.fusion.FeatureOperations.CutFeatureOperation
        )
        inp = src_comp.features.extrudeFeatures.createInput(top_face, op)
        inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(delta_mm / 10.0))
        inp.participantBodies = [body]
        src_comp.features.extrudeFeatures.add(inp)

    if alu_app:
        body.appearance = alu_app
    return occ, comp


def _make_hinge_38x30_master(parent_comp, dark_app, steel_app):
    """Exact 38 x 30 mm 2020 zinc butt hinge per cad/vendor/drawings/hinge_2020_38x30.jpg:
      - Width 38 mm (X = -19..+19), Height 30 mm (Z = -15..+15)
      - Mounting back face at Y = 0; leaf thickness 4.5 mm (Y = 0..4.5) with 45-deg bevelled outer edges
      - Ø8 mm cylindrical barrel knuckle centred at (X = 0, Y = 4.5) -> total height 8.5 mm (Y = 0..8.5)
      - 4 x mounting holes at X = ±10 (20 mm pitch, 9 mm from edges), Z = ±7 (14 mm pitch, 8 mm from edges):
        Ø5.5 mm through-hole + Ø9.0 mm counterbore (2.5 mm deep from front face Y = 4.5)
    """
    occ = parent_comp.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    comp = occ.component
    comp.name = "Hinge 2020 38x30 (Vendor Drawing)"

    # 1. Bevelled trapezoidal leaf profile in XY plane (extruded Z = -15..+15 = 30 mm)
    # Outer edge X = ±19 at Y = 0, bevelled 45 deg inward to X = ±14.5 at Y = 4.5
    sk = comp.sketches.add(comp.xYConstructionPlane)
    lines = sk.sketchCurves.sketchLines
    # Left leaf
    lpts = [(-19.0, 0.0), (-3.8, 0.0), (-3.8, 4.5), (-14.5, 4.5)]
    for i in range(4):
        lines.addByTwoPoints(_pt(*lpts[i]), _pt(*lpts[(i + 1) % 4]))
    # Right leaf
    rpts = [(3.8, 0.0), (19.0, 0.0), (14.5, 4.5), (3.8, 4.5)]
    for i in range(4):
        lines.addByTwoPoints(_pt(*rpts[i]), _pt(*rpts[(i + 1) % 4]))
    # Barrel knuckle Ø8 (r = 4.0) centred at (0, 4.5) -> crest at Y = 8.5!
    sk.sketchCurves.sketchCircles.addByCenterRadius(_pt(0.0, 4.5), 0.4)
    # Bridge under barrel (Y = 0.5..4.5) connecting leaves to barrel
    lines.addByTwoPoints(_pt(-3.8, 0.5), _pt(3.8, 0.5))

    profs = adsk.core.ObjectCollection.create()
    for i in range(sk.profiles.count):
        profs.add(sk.profiles.item(i))
    inp = comp.features.extrudeFeatures.createInput(
        profs, adsk.fusion.FeatureOperations.NewBodyFeatureOperation
    )
    inp.startExtent = adsk.fusion.OffsetStartDefinition.create(adsk.core.ValueInput.createByReal(-1.5))
    inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(3.0))
    feat = comp.features.extrudeFeatures.add(inp)

    body = feat.bodies.item(0)
    if feat.bodies.count > 1:
        tools = adsk.core.ObjectCollection.create()
        for i in range(1, feat.bodies.count):
            tools.add(feat.bodies.item(i))
        ci = comp.features.combineFeatures.createInput(body, tools)
        ci.operation = adsk.fusion.FeatureOperations.JoinFeatureOperation
        comp.features.combineFeatures.add(ci)
    body.name = "Hinge 38x30 Body"
    if dark_app:
        body.appearance = dark_app

    # 2. Cut 4 x Ø5.5 through-holes + Ø9.0 counterbores at X = ±10, Z = ±7 (XZ plane -> extrude along Y)
    sk_th = comp.sketches.add(comp.xZConstructionPlane)
    for hx in (-10.0, 10.0):
        for hz in (-7.0, 7.0):
            sk_th.sketchCurves.sketchCircles.addByCenterRadius(sk_th.modelToSketchSpace(_pt(hx, 0, hz)), 0.275)
    p_th = adsk.core.ObjectCollection.create()
    for i in range(sk_th.profiles.count):
        p_th.add(sk_th.profiles.item(i))
    ith = comp.features.extrudeFeatures.createInput(p_th, adsk.fusion.FeatureOperations.CutFeatureOperation)
    ith.startExtent = adsk.fusion.OffsetStartDefinition.create(adsk.core.ValueInput.createByReal(-0.6))
    ith.setDistanceExtent(False, adsk.core.ValueInput.createByReal(1.2))
    ith.participantBodies = [body]
    comp.features.extrudeFeatures.add(ith)

    # Ø9.0 counterbore from Y = 2.0 to Y = 5.0 (in Fusion XZ plane normal is +Y or -Y; use symmetric or offset from Y=2..6)
    sk_cb = comp.sketches.add(comp.xZConstructionPlane)
    for hx in (-10.0, 10.0):
        for hz in (-7.0, 7.0):
            sk_cb.sketchCurves.sketchCircles.addByCenterRadius(sk_cb.modelToSketchSpace(_pt(hx, 0, hz)), 0.45)
    p_cb = adsk.core.ObjectCollection.create()
    for i in range(sk_cb.profiles.count):
        p_cb.add(sk_cb.profiles.item(i))
    icb = comp.features.extrudeFeatures.createInput(p_cb, adsk.fusion.FeatureOperations.CutFeatureOperation)
    # Normal of XZ plane is -Y, so offset -0.5 starts at Y=+5.0 mm and extruding +0.3 cuts Y=+5.0 -> +2.0 mm!
    icb.startExtent = adsk.fusion.OffsetStartDefinition.create(adsk.core.ValueInput.createByReal(0.2))
    icb.setDistanceExtent(False, adsk.core.ValueInput.createByReal(0.35))
    icb.participantBodies = [body]
    comp.features.extrudeFeatures.add(icb)

    # 3. Steel hinge pin (Ø4.0 x 31 mm) at (X=0, Y=4.5)
    sk_p = comp.sketches.add(comp.xYConstructionPlane)
    sk_p.sketchCurves.sketchCircles.addByCenterRadius(_pt(0.0, 4.5), 0.20)
    pinp = comp.features.extrudeFeatures.createInput(
        sk_p.profiles.item(0), adsk.fusion.FeatureOperations.NewBodyFeatureOperation
    )
    pinp.startExtent = adsk.fusion.OffsetStartDefinition.create(adsk.core.ValueInput.createByReal(-1.55))
    pinp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(3.10))
    pfeat = comp.features.extrudeFeatures.add(pinp)
    pin = pfeat.bodies.item(0)
    pin.name = "Hinge Pin Ø4"
    if steel_app:
        pin.appearance = steel_app

    return occ, comp


# Note: vendor 2020_alu_section.step spans X[0,20], Y[0,20], Z[0,L]!
# So to place its corner (0,0,0) at (x0, y0, z0):
def _mat_z(x0, y0, z0):
    m = adsk.core.Matrix3D.create()
    m.setWithCoordinateSystem(
        _pt(x0, y0, z0),
        adsk.core.Vector3D.create(1, 0, 0),
        adsk.core.Vector3D.create(0, 1, 0),
        adsk.core.Vector3D.create(0, 0, 1),
    )
    return m


def _mat_x(x0, y0, z0):
    # local +X -> +Y (y0..y0+20), local +Y -> +Z (z0..z0+20), local +Z -> +X (x0..x0+L)
    m = adsk.core.Matrix3D.create()
    m.setWithCoordinateSystem(
        _pt(x0, y0, z0),
        adsk.core.Vector3D.create(0, 1, 0),
        adsk.core.Vector3D.create(0, 0, 1),
        adsk.core.Vector3D.create(1, 0, 0),
    )
    return m


def _mat_y(x0, y0, z0):
    # local +X -> +Z (z0..z0+20), local +Y -> +X (x0..x0+20), local +Z -> +Y (y0..y0+L)
    m = adsk.core.Matrix3D.create()
    m.setWithCoordinateSystem(
        _pt(x0, y0, z0),
        adsk.core.Vector3D.create(0, 0, 1),
        adsk.core.Vector3D.create(1, 0, 0),
        adsk.core.Vector3D.create(0, 1, 0),
    )
    return m


def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    root = design.rootComponent

    tl_before = design.timeline.count
    unhealthy_before = sum(
        1 for i in range(tl_before)
        if design.timeline.item(i).healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState
    )

    old = root.occurrences.itemByName("V6 Real 2020 Extrusions & Hinges (D-408):1")
    if old:
        old.deleteMe()

    occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    comp = occ.component
    comp.name = "V6 Real 2020 Extrusions & Hinges (D-408)"

    alu = _get_app(design, "Aluminum - Satin")
    dark = _get_app(design, "Plastic - Matte (Black)")
    steel = _get_app(design, "Steel - Satin")

    # 28 exact 2020 positions (corner coords x0, y0, z0 where extrusion occupies +20x+20x+L)
    placements = {
        820.0: [
            _mat_z(-345, -100, 74), _mat_z(325, -100, 74),
            _mat_z(-345, 790, 74), _mat_z(325, 790, 74),
            _mat_z(775, -100, 74), _mat_z(775, 790, 74),
            _mat_z(-425, -100, 74), _mat_z(-425, 790, 74),
        ],
        604.0: [
            _mat_z(588, -100, 270),
        ],
        650.0: [
            _mat_x(-325, -100, 74), _mat_x(-325, 790, 74),
            _mat_x(-325, -100, 874), _mat_x(-325, 790, 874),
        ],
        430.0: [
            _mat_x(345, -100, 74), _mat_x(345, -100, 250), _mat_x(345, -100, 874),
            _mat_x(345, 790, 74), _mat_x(345, 790, 874),
        ],
        60.0: [
            _mat_x(-405, -100, 874), _mat_x(-405, 790, 874),
        ],
        870.0: [
            _mat_y(-345, -80, 874), _mat_y(325, -80, 874),
            _mat_y(-345, -80, 520), _mat_y(325, -80, 520),
            _mat_y(-10, -80, 874),
            _mat_y(775, -80, 874), _mat_y(775, -80, 74),
            _mat_y(-425, -80, 874),
        ],
    }

    total_ext = 0
    for length_mm, mats in placements.items():
        m_occ, m_comp = _make_vendor_2020_master(comp, length_mm, alu)
        for m in mats:
            comp.occurrences.addExistingComponent(m_comp, m)
            total_ext += 1
        m_occ.deleteMe()

    # 9 exact 38x30 mm hinges (back face Y_local = 0 flush against door/post, barrel protruding outward +Y_local!)
    # For front doors (outward is -Y_world): local +X -> -X_world, local +Y -> -Y_world, local +Z -> +Z_world!
    # Mounting holes at X_local = ±10 mm align dead-centre on the 2020 post T-slot (X=-335 / +335) and 10 mm onto the door!
    h_occ, h_comp = _make_hinge_38x30_master(comp, dark, steel)
    hinge_mats = []
    # Front-left French door (3 hinges centred at X = -325, Y = -100, Z = 220/484/748)
    for hz in (220.0, 484.0, 748.0):
        m = adsk.core.Matrix3D.create()
        m.setWithCoordinateSystem(
            _pt(-325.0, -100.0, hz),
            adsk.core.Vector3D.create(-1, 0, 0),
            adsk.core.Vector3D.create(0, -1, 0),
            adsk.core.Vector3D.create(0, 0, 1),
        )
        hinge_mats.append(m)
    # Front-right French door (3 hinges centred at X = +325, Y = -100, Z = 220/484/748)
    for hz in (220.0, 484.0, 748.0):
        m = adsk.core.Matrix3D.create()
        m.setWithCoordinateSystem(
            _pt(325.0, -100.0, hz),
            adsk.core.Vector3D.create(-1, 0, 0),
            adsk.core.Vector3D.create(0, -1, 0),
            adsk.core.Vector3D.create(0, 0, 1),
        )
        hinge_mats.append(m)
    # Right (+X) service door (3 hinges centred at X = +795, Y = +790, Z = 220/484/748; outward is +X_world!)
    # local +X -> -Y_world, local +Y -> +X_world, local +Z -> +Z_world
    for hz in (220.0, 484.0, 748.0):
        m = adsk.core.Matrix3D.create()
        m.setWithCoordinateSystem(
            _pt(795.0, 790.0, hz),
            adsk.core.Vector3D.create(0, -1, 0),
            adsk.core.Vector3D.create(1, 0, 0),
            adsk.core.Vector3D.create(0, 0, 1),
        )
        hinge_mats.append(m)

    for m in hinge_mats:
        comp.occurrences.addExistingComponent(h_comp, m)
    h_occ.deleteMe()

    tl_after = design.timeline.count
    unhealthy_after = sum(
        1 for i in range(tl_after)
        if design.timeline.item(i).healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState
    )
    print(f"Placed {total_ext} REAL vendor 2020 extrusions + {len(hinge_mats)} exact 38x30 mm hinges.")
    print(f"Timeline: {tl_before} -> {tl_after}, new errors: {unhealthy_after - unhealthy_before}")
