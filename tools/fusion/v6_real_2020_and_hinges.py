"""Replace all 28 plain-box 2020 rails/posts and 9 plain-box hinges in Type_0_v6
with real EU/KJN 2020 slot-6 T-slot aluminium extrusions and real 40x40 die-cast butt hinges (D-408).

Uses 6 master extrusion components + 1 master hinge component instanced via addExistingComponent
so the entire rebuild runs in seconds with minimal timeline overhead.

Run inside Fusion 360 via fusion_mcp_execute (not python). Never saves the document.
"""
import adsk.core, adsk.fusion, math


def _pt(x, y, z=0.0):
    return adsk.core.Point3D.create(x / 10.0, y / 10.0, z / 10.0)


def _get_app(design, substr):
    for a in design.appearances:
        if substr.lower() in a.name.lower():
            return a
    return None


def _make_2020_master(parent_comp, length_mm, alu_app):
    """Create a master 2020 slot-6 T-slot extrusion component extruded along +Z from 0..length_mm,
    centred at X=0, Y=0 (spanning X[-10,+10], Y[-10,+10])."""
    occ = parent_comp.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    comp = occ.component
    comp.name = f"2020 Extrusion L{int(round(length_mm))}"

    sk = comp.sketches.add(comp.xYConstructionPlane)
    sk.isComputeDeferred = True

    # Exact 20x20 slot-6 T-slot profile on +X side, rotated 0/90/180/270 deg
    side_pts = [
        (10.0, -8.5), (10.0, -3.1), (8.2, -3.1), (8.2, -5.5),
        (4.5, -5.5), (4.5, 5.5), (8.2, 5.5), (8.2, 3.1),
        (10.0, 3.1), (10.0, 8.5), (8.5, 10.0),
    ]
    pts = []
    for k in range(4):
        ang = k * math.pi / 2.0
        ca, sa = math.cos(ang), math.sin(ang)
        for x, y in side_pts:
            pts.append((x * ca - y * sa, x * sa + y * ca))

    lines = sk.sketchCurves.sketchLines
    for i in range(len(pts)):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % len(pts)]
        lines.addByTwoPoints(_pt(x0, y0), _pt(x1, y1))

    # Centre Ø5.0 mm bore (r = 2.5 mm)
    sk.sketchCurves.sketchCircles.addByCenterRadius(_pt(0.0, 0.0), 0.25)
    sk.isComputeDeferred = False

    # Select the outer annular profile (the one with larger area, not the inner Ø5 circle)
    best_prof = None
    best_area = -1.0
    for i in range(sk.profiles.count):
        p = sk.profiles.item(i)
        area = p.areaProperties().area
        if area > best_area:
            best_area = area
            best_prof = p

    inp = comp.features.extrudeFeatures.createInput(
        best_prof, adsk.fusion.FeatureOperations.NewBodyFeatureOperation
    )
    inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(length_mm / 10.0))
    feat = comp.features.extrudeFeatures.add(inp)
    b = feat.bodies.item(0)
    b.name = f"2020_L{int(round(length_mm))}"
    if alu_app:
        b.appearance = alu_app
    return occ, comp


def _make_hinge_master(parent_comp, dark_app, steel_app):
    """Create a realistic 40x40 die-cast 2020 butt hinge component.
    Local coords (mm):
      - Hinge pin axis along Z: Z = -20..+20 (40 mm tall)
      - Cylindrical barrel knuckle centred at (X=0, Y=0), Ø9 mm (r=4.5) + Ø5 mm steel pin
      - Left leaf:  X = -20..0, Y = 0..4.5, Z = -20..+20 (2 x Ø5.5 M5 holes at X=-10, Z=±10)
      - Right leaf: X = 0..+20, Y = 0..4.5, Z = -20..+20 (2 x Ø5.5 M5 holes at X=+10, Z=±10)
      - Mounting back face is Y = +4.5; front face is Y = 0 (knuckle protrudes to Y = -4.5).
    """
    occ = parent_comp.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    comp = occ.component
    comp.name = "2020 Die-Cast Butt Hinge 40x40"

    # Two leaves with 2 mm centre knuckle gap + cylindrical barrel
    sk = comp.sketches.add(comp.xYConstructionPlane)
    sk.sketchCurves.sketchLines.addTwoPointRectangle(_pt(-20.0, 0.0), _pt(-3.5, 4.5))
    sk.sketchCurves.sketchLines.addTwoPointRectangle(_pt(3.5, 0.0), _pt(20.0, 4.5))
    sk.sketchCurves.sketchCircles.addByCenterRadius(_pt(0.0, 0.0), 0.45)  # Ø9 barrel

    profs = adsk.core.ObjectCollection.create()
    for i in range(sk.profiles.count):
        profs.add(sk.profiles.item(i))
    inp = comp.features.extrudeFeatures.createInput(
        profs, adsk.fusion.FeatureOperations.NewBodyFeatureOperation
    )
    inp.startExtent = adsk.fusion.OffsetStartDefinition.create(adsk.core.ValueInput.createByReal(-2.0))
    inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(4.0))
    feat = comp.features.extrudeFeatures.add(inp)

    # Combine leaves + barrel into one hinge body
    body = feat.bodies.item(0)
    if feat.bodies.count > 1:
        tools = adsk.core.ObjectCollection.create()
        for i in range(1, feat.bodies.count):
            tools.add(feat.bodies.item(i))
        ci = comp.features.combineFeatures.createInput(body, tools)
        ci.operation = adsk.fusion.FeatureOperations.JoinFeatureOperation
        comp.features.combineFeatures.add(ci)
    body.name = "Hinge Body 40x40"
    if dark_app:
        body.appearance = dark_app

    # Cut 4 x Ø5.5 mm M5 mounting holes through the two leaves (XZ plane -> extrude along Y)
    sk_h = comp.sketches.add(comp.xZConstructionPlane)
    for hx in (-11.5, 11.5):
        for hz in (-10.0, 10.0):
            p_sk = sk_h.modelToSketchSpace(_pt(hx, 0.0, hz))
            sk_h.sketchCurves.sketchCircles.addByCenterRadius(p_sk, 0.275)
    h_profs = adsk.core.ObjectCollection.create()
    for i in range(sk_h.profiles.count):
        h_profs.add(sk_h.profiles.item(i))
    hinp = comp.features.extrudeFeatures.createInput(
        h_profs, adsk.fusion.FeatureOperations.CutFeatureOperation
    )
    hinp.startExtent = adsk.fusion.OffsetStartDefinition.create(adsk.core.ValueInput.createByReal(-0.6))
    hinp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(1.2))
    hinp.participantBodies = [body]
    comp.features.extrudeFeatures.add(hinp)

    # Steel hinge pin (Ø5 x 42 mm)
    sk_p = comp.sketches.add(comp.xYConstructionPlane)
    sk_p.sketchCurves.sketchCircles.addByCenterRadius(_pt(0.0, 0.0), 0.25)
    pinp = comp.features.extrudeFeatures.createInput(
        sk_p.profiles.item(0), adsk.fusion.FeatureOperations.NewBodyFeatureOperation
    )
    pinp.startExtent = adsk.fusion.OffsetStartDefinition.create(adsk.core.ValueInput.createByReal(-2.1))
    pinp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(4.2))
    pfeat = comp.features.extrudeFeatures.add(pinp)
    pin = pfeat.bodies.item(0)
    pin.name = "Hinge Pin Ø5"
    if steel_app:
        pin.appearance = steel_app

    return occ, comp


def _mat_z(cx, cy, z0):
    """Place +Z master extrusion at centre (cx, cy) starting at z0 (mm)."""
    m = adsk.core.Matrix3D.create()
    m.setWithCoordinateSystem(
        _pt(cx, cy, z0),
        adsk.core.Vector3D.create(1, 0, 0),
        adsk.core.Vector3D.create(0, 1, 0),
        adsk.core.Vector3D.create(0, 0, 1),
    )
    return m


def _mat_x(x0, cy, cz):
    """Place +Z master extrusion along +X starting at x0, centred at (cy, cz) (mm)."""
    m = adsk.core.Matrix3D.create()
    m.setWithCoordinateSystem(
        _pt(x0, cy, cz),
        adsk.core.Vector3D.create(0, 1, 0),
        adsk.core.Vector3D.create(0, 0, 1),
        adsk.core.Vector3D.create(1, 0, 0),
    )
    return m


def _mat_y(cx, y0, cz):
    """Place +Z master extrusion along +Y starting at y0, centred at (cx, cz) (mm)."""
    m = adsk.core.Matrix3D.create()
    m.setWithCoordinateSystem(
        _pt(cx, y0, cz),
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

    # 1. Hide all old plain-box 2020 bars & plain-box hinges across the 3 enclosure components
    hid_count = 0
    for occ_name in (
        "V6 Enclosure (690x910 Inboard Bellows, D-404):1",
        "V6 HMI Console (27in Portrait + Controls, D-406):1",
        "V6 Enclosure Finish & Drawers (D-407):1",
    ):
        o = root.occurrences.itemByName(occ_name)
        if not o:
            continue
        for b in o.component.bRepBodies:
            bn = b.name.lower()
            if any(k in bn for k in ("post ", "rail", "track", "cross-brace", "2020 ", "hinge ")):
                b.isLightBulbOn = False
                hid_count += 1

    # 2. Remove any previous run
    old = root.occurrences.itemByName("V6 Real 2020 Extrusions & Hinges (D-408):1")
    if old:
        old.deleteMe()

    occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    comp = occ.component
    comp.name = "V6 Real 2020 Extrusions & Hinges (D-408)"

    alu = _get_app(design, "Aluminum - Satin")
    dark = _get_app(design, "Plastic - Matte (Black)")
    steel = _get_app(design, "Steel - Satin")

    # 3. Build 6 master 2020 extrusion lengths and instance at all 28 positions
    placements = {
        820.0: [
            _mat_z(-335, -90, 74), _mat_z(335, -90, 74),
            _mat_z(-335, 800, 74), _mat_z(335, 800, 74),
            _mat_z(785, -90, 74), _mat_z(785, 800, 74),
            _mat_z(-415, -90, 74), _mat_z(-415, 800, 74),
        ],
        604.0: [
            _mat_z(598, -90, 270),
        ],
        650.0: [
            _mat_x(-325, -90, 84), _mat_x(-325, 800, 84),
            _mat_x(-325, -90, 884), _mat_x(-325, 800, 884),
        ],
        430.0: [
            _mat_x(345, -90, 84), _mat_x(345, -90, 260), _mat_x(345, -90, 884),
            _mat_x(345, 800, 84), _mat_x(345, 800, 884),
        ],
        60.0: [
            _mat_x(-405, -90, 884), _mat_x(-405, 800, 884),
        ],
        870.0: [
            _mat_y(-335, -80, 884), _mat_y(335, -80, 884),
            _mat_y(-335, -80, 530), _mat_y(335, -80, 530),
            _mat_y(0, -80, 884),
            _mat_y(785, -80, 884), _mat_y(785, -80, 84),
            _mat_y(-415, -80, 884),
        ],
    }

    total_ext = 0
    for length_mm, mats in placements.items():
        m_occ, m_comp = _make_2020_master(comp, length_mm, alu)
        for m in mats:
            comp.occurrences.addExistingComponent(m_comp, m)
            total_ext += 1
        m_occ.deleteMe()

    # 4. Build 1 master 40x40 die-cast hinge and instance at all 9 hinge positions
    h_occ, h_comp = _make_hinge_master(comp, dark, steel)
    hinge_mats = []
    # Front-left French door (3 hinges at X=-325, Y=-104.5, Z=220/484/748; back face at Y=-100)
    for hz in (220.0, 484.0, 748.0):
        m = adsk.core.Matrix3D.create()
        m.setWithCoordinateSystem(
            _pt(-325.0, -104.5, hz),
            adsk.core.Vector3D.create(1, 0, 0),
            adsk.core.Vector3D.create(0, 1, 0),
            adsk.core.Vector3D.create(0, 0, 1),
        )
        hinge_mats.append(m)
    # Front-right French door (3 hinges at X=+325, Y=-104.5, Z=220/484/748)
    for hz in (220.0, 484.0, 748.0):
        m = adsk.core.Matrix3D.create()
        m.setWithCoordinateSystem(
            _pt(325.0, -104.5, hz),
            adsk.core.Vector3D.create(1, 0, 0),
            adsk.core.Vector3D.create(0, 1, 0),
            adsk.core.Vector3D.create(0, 0, 1),
        )
        hinge_mats.append(m)
    # Right (+X) service door (3 hinges on rear-right post X=+799.5, Y=+790, Z=220/484/748; back face at X=+795)
    for hz in (220.0, 484.0, 748.0):
        m = adsk.core.Matrix3D.create()
        m.setWithCoordinateSystem(
            _pt(799.5, 790.0, hz),
            adsk.core.Vector3D.create(0, 1, 0),
            adsk.core.Vector3D.create(-1, 0, 0),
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
    print(f"Hid {hid_count} plain bars/hinges; placed {total_ext} real 2020 T-slot extrusions + {len(hinge_mats)} real 40x40 butt hinges.")
    print(f"Timeline: {tl_before} -> {tl_after}, new errors: {unhealthy_after - unhealthy_before}")
