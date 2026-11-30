"""Build the 820 x 310 mm Open-Backplate 3-Zone Electronics Assembly in the active Untitled design.

Zero stand-ins:
  - Custom fabricated 820 x 310 x 2 mm Grounded Galvanized Steel Backplate with 8x 20 mm standoff
    mounting ears (bolted to 2020 Top Rail Right & Bellows Top Track Right via M5 T-nuts)
  - Custom fabricated 2 mm Grounded Steel EMC Divider Fin (150 mm D x 302 mm H)
  - 3x EN 60715 DIN35 top-hat rails (Zone 2 280mm, PSU 170mm, Zone 3 160mm)
  - 18 genuine real component instances (HY VFD, 20A EMI, ABB AF09, 3x 18mm MCB, Phoenix E23,
    4x Wago 221 DIN, SDR-480-48, EDR-120-24, 4x CL57T-V41, Schneider XPSAC5121, Mesa 7I76EU & DIN Plate)
  - Internal 120 mm Rear-Panel Exhaust Fan (X = 818..848, Y = 150..270, Z = 25..145) mounted
    flush inside ACP HMI Bay Rear Panel (X = 848) for an external louvered grille!
"""
import adsk.core
import adsk.fusion


def mm(v):
    return v / 10.0


def rot_matrix(x_vec, y_vec, z_vec):
    m = adsk.core.Matrix3D.create()
    m.setWithCoordinateSystem(
        adsk.core.Point3D.create(0, 0, 0),
        adsk.core.Vector3D.create(*x_vec),
        adsk.core.Vector3D.create(*y_vec),
        adsk.core.Vector3D.create(*z_vec),
    )
    return m


def place_by_bbox(root, comp, rot_vecs, min_x=None, min_y=None, min_z=None, cx=None, cy=None, cz=None):
    """Create an occurrence of comp with exact rotation & world bbox alignment (never reverts!)."""
    m0 = rot_matrix(*rot_vecs)
    tmp = root.occurrences.addExistingComponent(comp, m0)
    bb = tmp.boundingBox
    mn, mx = bb.minPoint, bb.maxPoint
    dx = (min_x - mn.x * 10.0) if min_x is not None else ((cx - (mn.x + mx.x) * 5.0) if cx is not None else 0.0)
    dy = (min_y - mn.y * 10.0) if min_y is not None else ((cy - (mn.y + mx.y) * 5.0) if cy is not None else 0.0)
    dz = (min_z - mn.z * 10.0) if min_z is not None else ((cz - (mn.z + mx.z) * 5.0) if cz is not None else 0.0)
    m_final = m0.copy()
    t = adsk.core.Matrix3D.create()
    t.translation = adsk.core.Vector3D.create(mm(dx), mm(dy), mm(dz))
    m_final.transformBy(t)
    tmp.deleteMe()
    occ = root.occurrences.addExistingComponent(comp, m_final)
    occ.isLightBulbOn = True
    return occ


def make_din35_rail(comp, name, x0, x1, yc):
    """Extrude true EN 60715 DIN35 top-hat C-channel profile (35mm tall, 7.5mm deep, 1mm thick) from x0..x1."""
    sk = comp.sketches.add(comp.yZConstructionPlane)
    sk.name = f"Sk_{name}"
    # Profile points in (world Y, world Z) mm around yc, Z = 0..7.5
    pts_yz = [
        (yc - 17.5, 7.5), (yc - 12.5, 7.5), (yc - 12.5, 0.0), (yc + 12.5, 0.0),
        (yc + 12.5, 7.5), (yc + 17.5, 7.5), (yc + 17.5, 6.5), (yc + 13.5, 6.5),
        (yc + 13.5, 1.0), (yc - 13.5, 1.0), (yc - 13.5, 6.5), (yc - 17.5, 6.5),
    ]
    lines = sk.sketchCurves.sketchLines
    sp = [sk.modelToSketchSpace(adsk.core.Point3D.create(0, mm(y), mm(z))) for (y, z) in pts_yz]
    for i in range(len(sp)):
        lines.addByTwoPoints(sp[i], sp[(i + 1) % len(sp)])
    ext = comp.features.extrudeFeatures.createInput(
        sk.profiles.item(0), adsk.fusion.FeatureOperations.NewBodyFeatureOperation
    )
    ext.startExtent = adsk.fusion.OffsetStartDefinition.create(adsk.core.ValueInput.createByReal(mm(x0)))
    ext.setDistanceExtent(False, adsk.core.ValueInput.createByReal(mm(x1 - x0)))
    f = comp.features.extrudeFeatures.add(ext)
    f.bodies.item(0).name = name


def run(_context: str):
    app = adsk.core.Application.get()
    doc = app.activeDocument
    assert doc.name != "Type_0_v6", "Refusing to modify Type_0_v6 — switch to Untitled!"
    des = adsk.fusion.Design.cast(app.activeProduct)
    root = des.rootComponent

    # 1. Map all imported source components, then remove original unplaced occurrences
    src_comps = {}
    orig_occs = []
    for i in range(root.occurrences.count):
        o = root.occurrences.item(i)
        if "Backplate Hardware" in o.name:
            continue
        src_comps[o.component.name] = o.component
        orig_occs.append(o)

    # 2. Place all 18 genuine component instances with exact creation matrices!
    # Zone 1: HY VFD 2.2kW (Far Rear, X=[680, 805], Y=[58, 231], Z=[0, 140])
    place_by_bbox(root, src_comps["HY VFD 2.2kW"], ((1,0,0), (0,0,1), (0,-1,0)), min_x=680.0, cy=145.0, min_z=0.0)

    # Zone 2 Top DIN Rail (Y_center = 228.0 mm):
    #   2x Wago 221 DIN: X=382, 396
    for wx in [382.0, 396.0]:
        place_by_bbox(root, src_comps["Wago 221 DIN"], ((0,1,0), (0,0,1), (1,0,0)), min_x=wx, cy=228.0, min_z=3.0)
    #   Phoenix PLC-RSC (E23): X=418
    place_by_bbox(root, src_comps["Phoenix PLC-RSC (E23)"], ((1,0,0), (0,1,0), (0,0,1)), min_x=418.0, cy=228.0, min_z=7.5)
    #   3x MCB 1P 18mm (C6 24V, C6 48V, C16 VFD): X=434, 452.5, 471
    for mx in [434.0, 452.5, 471.0]:
        place_by_bbox(root, src_comps["MCB 1P 18mm (E17)"], ((1,0,0), (0,1,0), (0,0,1)), min_x=mx, cy=228.0, min_z=7.5)
    #   ABB AF09 Contactor: X=498
    place_by_bbox(root, src_comps["ABB AF09 Contactor"], ((1,0,0), (0,1,0), (0,0,1)), min_x=498.0, cy=228.0, min_z=2.0)
    #   20A EMI Filter: X=555 (right beside EMC divider!)
    place_by_bbox(root, src_comps["20A EMI Filter"], ((0,1,0), (-1,0,0), (0,0,1)), min_x=555.0, cy=228.0, min_z=12.0)

    # Zone 2 Bottom PSU Rail (Y_center = 86.0 mm):
    #   SDR-480-48 (48V PSU): X=390
    place_by_bbox(root, src_comps["SDR-480-48 PSU"], ((0,0,1), (1,0,0), (0,1,0)), min_x=390.0, cy=86.0, min_z=5.0)
    #   EDR-120-24 (24V PSU): X=490
    place_by_bbox(root, src_comps["EDR-120-24 PSU"], ((0,0,1), (1,0,0), (0,1,0)), min_x=490.0, cy=86.0, min_z=5.0)

    # Zone 3 Pure DC (Front, X=14..350):
    #   Mesa 7I76EU & DIN Plate (Far Front, >560 mm from VFD!): X=[14, 119], Y=[22, 191.1]
    place_by_bbox(root, src_comps["Mesa 7I76EU & DIN Plate"], ((0,0,1), (1,0,0), (0,1,0)), min_x=14.0, min_y=22.0, min_z=0.0)
    #   Schneider XPSAC5121 (E06) on Zone 3 24V Safety Rail (Y_center = 86.0 mm): X=132
    place_by_bbox(root, src_comps["Schneider XPSAC5121 (E06)"], ((1,0,0), (0,0,-1), (0,1,0)), min_x=132.0, cy=86.0, min_z=7.5)
    #   2x Wago 221 DIN on Zone 3 (24V/0V at X=164, 14mm gap for 2A fuse, Z-Brake/TVS at X=192)
    for wx in [164.0, 192.0]:
        place_by_bbox(root, src_comps["Wago 221 DIN"], ((0,1,0), (0,0,1), (1,0,0)), min_x=wx, cy=86.0, min_z=3.0)
    #   4x CL57T-V41 Drives (41 mm pitch, Y=[166, 282], X=196, 237, 278, 319)
    for dx in [196.0, 237.0, 278.0, 319.0]:
        place_by_bbox(root, src_comps["CL57T-V41 Drive"], ((0,1,0), (-1,0,0), (0,0,1)), min_x=dx, min_y=166.0, min_z=0.0)

    # INTERNAL Rear-Panel 120 mm Exhaust Fan (flush inside rear ACP panel at X=848, blowing +X out louvered grille!)
    place_by_bbox(root, src_comps["120mm Rear Exhaust Fan"], ((0,0,-1), (0,1,0), (1,0,0)), min_x=818.0, min_y=150.0, min_z=25.0)

    # Remove the original unplaced origin occurrences
    for o in orig_occs:
        o.deleteMe()

    # 3. Create Custom Fabricated Backplate + 8x 20 mm Standoff Ears + EMC Divider Fin + 3x DIN35 Rails
    hw_occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    hw_occ.component.name = "Backplate Hardware (820x310 Steel + EMC + DIN35)"
    hw = hw_occ.component

    # 3a. 820 x 310 x 2 mm Galvanized Steel Backplate (Z = -2..0)
    sk_bp = hw.sketches.add(hw.xYConstructionPlane)
    sk_bp.name = "Sk_SteelBackplate"
    sk_bp.sketchCurves.sketchLines.addTwoPointRectangle(
        adsk.core.Point3D.create(0, 0, 0), adsk.core.Point3D.create(mm(820), mm(310), 0)
    )
    ext_bp = hw.features.extrudeFeatures.createInput(
        sk_bp.profiles.item(0), adsk.fusion.FeatureOperations.NewBodyFeatureOperation
    )
    ext_bp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(mm(-2.0)))
    hw.features.extrudeFeatures.add(ext_bp).bodies.item(0).name = "Steel Backplate (820x310x2mm Galv)"

    # 3b. 8x 20 mm Standoff Mounting Brackets reaching 2020 Top Rail (Y=332) & Bellows Track (Y=-22), Z=-22..-2
    sk_st = hw.sketches.add(hw.xYConstructionPlane)
    sk_st.name = "Sk_Standoffs"
    for sx in [20.0, 270.0, 540.0, 800.0]:
        # Bottom bracket tab (Y = -30..+10) + Ø5.5 M5 hole at Y = -22
        sk_st.sketchCurves.sketchLines.addTwoPointRectangle(
            adsk.core.Point3D.create(mm(sx - 10), mm(-30), 0),
            adsk.core.Point3D.create(mm(sx + 10), mm(10), 0),
        )
        sk_st.sketchCurves.sketchCircles.addByCenterRadius(
            adsk.core.Point3D.create(mm(sx), mm(-22), 0), mm(2.75)
        )
        # Top bracket tab (Y = 300..340) + Ø5.5 M5 hole at Y = 332
        sk_st.sketchCurves.sketchLines.addTwoPointRectangle(
            adsk.core.Point3D.create(mm(sx - 10), mm(300), 0),
            adsk.core.Point3D.create(mm(sx + 10), mm(340), 0),
        )
        sk_st.sketchCurves.sketchCircles.addByCenterRadius(
            adsk.core.Point3D.create(mm(sx), mm(332), 0), mm(2.75)
        )
    # Extrude the 8 outer bracket profiles (area > 2 cm^2, excluding the Ø5.5 holes)
    st_profs = adsk.core.ObjectCollection.create()
    for i in range(sk_st.profiles.count):
        p = sk_st.profiles.item(i)
        if p.areaProperties().area > 1.0:
            st_profs.add(p)
    ext_st = hw.features.extrudeFeatures.createInput(
        st_profs, adsk.fusion.FeatureOperations.NewBodyFeatureOperation
    )
    ext_st.startExtent = adsk.fusion.OffsetStartDefinition.create(adsk.core.ValueInput.createByReal(mm(-2.0)))
    ext_st.setDistanceExtent(False, adsk.core.ValueInput.createByReal(mm(-20.0)))
    f_st = hw.features.extrudeFeatures.add(ext_st)
    for i in range(f_st.bodies.count):
        f_st.bodies.item(i).name = f"20mm Standoff Bracket {i+1}"

    # 3c. 2 mm Grounded Steel EMC Divider Fin (X=662..664, Y=4..306, Z=0..150)
    sk_emc = hw.sketches.add(hw.xYConstructionPlane)
    sk_emc.name = "Sk_EMCDivider"
    sk_emc.sketchCurves.sketchLines.addTwoPointRectangle(
        adsk.core.Point3D.create(mm(662), mm(4), 0), adsk.core.Point3D.create(mm(664), mm(306), 0)
    )
    ext_emc = hw.features.extrudeFeatures.createInput(
        sk_emc.profiles.item(0), adsk.fusion.FeatureOperations.NewBodyFeatureOperation
    )
    ext_emc.setDistanceExtent(False, adsk.core.ValueInput.createByReal(mm(150.0)))
    hw.features.extrudeFeatures.add(ext_emc).bodies.item(0).name = "EMC Divider Fin (2mm Steel, PE)"

    # 3d. 3x Real EN 60715 DIN35 Top-Hat Rails
    make_din35_rail(hw, "DIN35 Rail - Zone 2 (230V AC, 270mm)", 375.0, 645.0, 228.0)
    make_din35_rail(hw, "DIN35 Rail - Zone 2 PSUs (160mm)",     382.0, 542.0,  86.0)
    make_din35_rail(hw, "DIN35 Rail - Zone 3 (24V Safety)",     126.0, 260.0,  86.0)

    app.activeViewport.fit()

    # Print verified world bounding boxes & check timeline health
    bad = sum(
        1 for i in range(des.timeline.count)
        if des.timeline.item(i).healthState not in (0, 4, 5)
    )
    print(f"=== 820x310 Open-Backplate Built in '{doc.name}' (timeline={des.timeline.count}, errors={bad}) ===")
    for i in range(root.occurrences.count):
        o = root.occurrences.item(i)
        bb = o.boundingBox
        mn, mx = bb.minPoint, bb.maxPoint
        print(f"  {o.name:46s} | X=[{mn.x*10:5.1f},{mx.x*10:5.1f}] Y=[{mn.y*10:5.1f},{mx.y*10:5.1f}] Z=[{mn.z*10:5.1f},{mx.z*10:5.1f}]")
