"""Add final enclosure & bench finishing touches in Type_0_v6 (D-407):
  1. 6 placeholder drawers (2 cols x 3 rows) in the under-bench front dry bay
  2. Hinged 4 mm white ACP service door on the right (+X) monitor/electronics bay
  3. Left (-X) Y1 rail shroud/enclosure (X = -425..-345, flush with 1220 bench left edge)
  4. White 4 mm ACP infill panels closing all gaps on the HMI front face (X = +345..+775)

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


def _get_app(design, substr):
    for a in design.appearances:
        if substr.lower() in a.name.lower():
            return a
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

    old = root.occurrences.itemByName("V6 Enclosure Finish & Drawers (D-407):1")
    if old:
        old.deleteMe()

    occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    comp = occ.component
    comp.name = "V6 Enclosure Finish & Drawers (D-407)"

    alu = _get_app(design, "Aluminum - Satin")
    white = _get_app(design, "Plastic - Matte (White)") or _get_app(design, "White")
    dark = _get_app(design, "Plastic - Matte (Black)")
    ply = _get_app(design, "Birch") or _get_app(design, "Pine")

    # 1. Under-bench front placeholder drawers (2 columns x 3 rows filling X=-339..+709, Z=-591..-51)
    drawer_fronts = []
    drawer_handles = []
    cols = [("L", -334.0, 180.0), ("R", 190.0, 704.0)]
    rows = [("Bot", -587.0, -415.0), ("Mid", -407.0, -235.0), ("Top", -227.0, -55.0)]
    for cn, xa, xb in cols:
        xm = (xa + xb) / 2.0
        for rn, za, zb in rows:
            zm = (za + zb) / 2.0
            drawer_fronts.append(_box(comp, xa, xb, -138.0, -120.0, za, zb, f"Drawer Front {cn}-{rn}"))
            drawer_handles.append(_box(comp, xm - 65.0, xm + 65.0, -156.0, -138.0, zm - 8.0, zm + 8.0, f"Drawer Pull {cn}-{rn}"))
    _paint(drawer_fronts, ply)
    _paint(drawer_handles, dark)

    # 2. Hinged 4 mm white ACP service door on right (+X = +795) side of HMI/electronics bay
    r_rail = _box(comp, 775.0, 795.0, -80.0, 790.0, 74.0, 94.0, "2020 HMI Right Bottom Rail")
    r_door = _box(comp, 791.0, 795.0, -78.0, 788.0, 96.0, 872.0, "ACP Right Service Door (4mm)")
    r_hw = [
        _box(comp, 795.0, 803.0, 772.0, 808.0, 200.0, 240.0, "Right Door Hinge Bot"),
        _box(comp, 795.0, 803.0, 772.0, 808.0, 464.0, 504.0, "Right Door Hinge Mid"),
        _box(comp, 795.0, 803.0, 772.0, 808.0, 728.0, 768.0, "Right Door Hinge Top"),
        _box(comp, 795.0, 823.0, -56.0, -38.0, 430.0, 540.0, "Right Door Handle"),
    ]
    _paint([r_rail], alu)
    _paint([r_door], white)
    _paint(r_hw, dark)

    # 3. Enclose left (-X) Y1 rail bay (X = -425..-345, flush with 1220 bench left edge X = -425)
    # 2020 extension frame (-425..-345)
    l_frame = [
        _box(comp, -425.0, -405.0, -100.0, -80.0, 74.0, 894.0, "2020 Left-Outer Front Post"),
        _box(comp, -425.0, -405.0, 790.0, 810.0, 74.0, 894.0, "2020 Left-Outer Rear Post"),
        _box(comp, -425.0, -405.0, -80.0, 790.0, 874.0, 894.0, "2020 Left-Outer Top Rail"),
        _box(comp, -405.0, -345.0, -100.0, -80.0, 874.0, 894.0, "2020 Left Front Top Cap"),
        _box(comp, -405.0, -345.0, 790.0, 810.0, 874.0, 894.0, "2020 Left Rear Top Cap"),
    ]
    _paint(l_frame, alu)

    # 4 mm white ACP panels enclosing left Y1 rail bay (side, roof, front, rear)
    l_acp = [
        _box(comp, -425.0, -421.0, -80.0, 790.0, 74.0, 874.0, "ACP Left Outer Wall (Y1 Rail Enclosure)"),
        _box(comp, -405.0, -345.0, -80.0, 790.0, 882.0, 886.0, "ACP Left Bay Roof (4mm)"),
        _box(comp, -405.0, -345.0, -100.0, -96.0, 74.0, 874.0, "ACP Left Bay Front Cheek (4mm)"),
        _box(comp, -405.0, -345.0, 798.0, 802.0, 74.0, 874.0, "ACP Left Bay Rear Cheek (4mm)"),
    ]
    _paint(l_acp, white)

    # 4. Fill all gaps on the HMI front face (X = +345..+775, Y = -100..-96)
    hmi_infill = [
        _box(comp, 345.0, 775.0, -100.0, -96.0, 270.0, 874.0, "ACP HMI Upper Front Backing (4mm)"),
        _box(comp, 345.0, 415.0, -100.0, -96.0, 94.0, 250.0, "ACP HMI Lower Left Infill (4mm)"),
    ]
    _paint(hmi_infill, white)

    tl_after = design.timeline.count
    unhealthy_after = sum(
        1 for i in range(tl_after)
        if design.timeline.item(i).healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState
    )
    print(f"Built V6 Enclosure Finish & Drawers (D-407). Timeline: {tl_before} -> {tl_after}, new errors: {unhealthy_after - unhealthy_before}")
