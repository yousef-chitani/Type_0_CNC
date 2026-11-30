"""Mount the Zero-Stand-In SMC Pneumatic Panel onto Type_0_v6 (Option 2: Right Bench Exterior, D-410).

Location:
  - Bolted flush to outer +X face of Side Apron R & Leg R Rear (X = 785.0 mm)
  - Backplate: 320 x 320 x 4 mm Alu/ACP at X=[785, 789], Y=[460, 780], Z=[-290, +30]
  - Machine stays 100% flush against a back wall (Y_max = 780 < 820 rear leg)
  - Below the hinged right ACP service door (Z_max = +30 vs door Z_min = +96)
  - ZERO stand-ins: only the custom 320x320x4 mm backplate + 10 genuine official SMC STEP instances:
      VHS20-02A, AW20-02BG-D, AFM20-02-D, ISE30A-01-N, AR20-02BG-D, 4x VK332-5G-01, 1x SY3120-5LZD-C6
"""
import adsk.core
import adsk.fusion


def mm(v):
    return v / 10.0


# Panel local frame -> Type_0_v6 World frame:
#   Panel origin (0, 0, 0) = World (789.0, 460.0, -290.0) mm (front mounting face of backplate!)
#   Panel +X (0..320 width, L->R) -> World +Y (460..780)
#   Panel +Y (0..320 height, B->T) -> World +Z (-290..+30)
#   Panel +Z (outward) -> World +X (+789 -> +876.5)
OX, OY, OZ = 789.0, 460.0, -290.0


def panel_to_world(lx, ly, lz):
    """Map panel-local (lx, ly, lz) mm -> world (wx, wy, wz) mm."""
    return (OX + lz, OY + lx, OZ + ly)


def matrix_panel_aligned(lx, ly, lz):
    """World matrix for an SMC component whose native axes are already (X=W, Y=H, Z=D_out)."""
    wx, wy, wz = panel_to_world(lx, ly, lz)
    m = adsk.core.Matrix3D.create()
    m.setWithCoordinateSystem(
        adsk.core.Point3D.create(mm(wx), mm(wy), mm(wz)),
        adsk.core.Vector3D.create(0, 1, 0),  # local X -> World +Y
        adsk.core.Vector3D.create(0, 0, 1),  # local Y -> World +Z
        adsk.core.Vector3D.create(1, 0, 0),  # local Z -> World +X
    )
    return m


def matrix_valve_on_panel(cx_l, cy_l, base_z_l, native_x_mid):
    """World matrix for SMC body-ported valve (native X=len, Y=height from base 0, Z=width).
    Maps: local X (len) -> Panel +Y (World +Z)
          local Y (height) -> Panel +Z (World +X)
          local Z (width) -> Panel +X (World +Y)
    """
    wx, wy, wz = panel_to_world(cx_l, cy_l - native_x_mid, base_z_l)
    m = adsk.core.Matrix3D.create()
    m.setWithCoordinateSystem(
        adsk.core.Point3D.create(mm(wx), mm(wy), mm(wz)),
        adsk.core.Vector3D.create(0, 0, 1),  # local X -> World +Z (vertical)
        adsk.core.Vector3D.create(1, 0, 0),  # local Y -> World +X (outward from plate)
        adsk.core.Vector3D.create(0, 1, 0),  # local Z -> World +Y (stacked along panel width)
    )
    return m


def run(_context: str):
    app = adsk.core.Application.get()

    # Activate Type_0_v6
    v6_doc = None
    for i in range(app.documents.count):
        d = app.documents.item(i)
        if d.name == "Type_0_v6":
            v6_doc = d
            break
    assert v6_doc is not None, "Type_0_v6 is not open!"
    v6_doc.activate()

    des = adsk.fusion.Design.cast(app.activeProduct)
    root = des.rootComponent
    im = app.importManager

    # Create or find top-level V6 Pneumatic Panel component
    panel_occ = None
    for i in range(root.occurrences.count):
        if "V6 Pneumatic Panel" in root.occurrences.item(i).name:
            panel_occ = root.occurrences.item(i)
            break
    if panel_occ is None:
        panel_occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
        panel_occ.component.name = "V6 Pneumatic Panel (Right Bench Exterior, D-410)"
    pcomp = panel_occ.component

    # 1. Import the 7 genuine official SMC STEP files into V6 Pneumatic Panel
    parts = [
        ("VHS20-02A Shutoff",       r"d:\Repos\Type_0_CNC\cad\vendor\smc_vhs20_02a.step"),
        ("AW20-02BG-D FRL",         r"d:\Repos\Type_0_CNC\cad\vendor\smc_aw20_02bg_d.step"),
        ("AFM20-02-D Coalescer",    r"d:\Repos\Type_0_CNC\cad\vendor\smc_afm20_02_d.step"),
        ("ISE30A-01-N PressureSw",  r"d:\Repos\Type_0_CNC\cad\vendor\smc_ise30a_01_n.step"),
        ("AR20-02BG-D AirSealReg",  r"d:\Repos\Type_0_CNC\cad\vendor\smc_ar20_02bg_d.step"),
        ("VK332-5G-01 Valve3-2",    r"d:\Repos\Type_0_CNC\cad\vendor\smc_vk332_5g_01.step"),
        ("SY3120-5LZD-C6 Valve5-2", r"d:\Repos\Type_0_CNC\cad\vendor\smc_sy3120_5lzd_c6.step"),
    ]
    existing_names = [panel_occ.childOccurrences.item(i).name for i in range(panel_occ.childOccurrences.count)]
    for label, path in parts:
        if any(label in n for n in existing_names):
            continue
        before = pcomp.occurrences.count
        opts = im.createSTEPImportOptions(path)
        im.importToTarget(opts, pcomp)
        for idx in range(before, pcomp.occurrences.count):
            pcomp.occurrences.item(idx).component.name = label

    # Map proxy occurrences inside panel_occ
    by_key = {}
    vk_list = []
    for i in range(panel_occ.childOccurrences.count):
        c = panel_occ.childOccurrences.item(i)
        if "VK332" in c.name:
            vk_list.append(c)
        for key in ["VHS20", "AW20", "AFM20", "ISE30A", "AR20", "VK332", "SY3120"]:
            if key in c.name and key not in by_key:
                by_key[key] = c

    # 2. Add 3 more instances of VK332-5G-01 (total 4x: V1 Drawbar, V2 Taper, V3 Air-Seal, V4 Chip-Clear)
    vk_xs = [155.0, 182.0, 209.0, 236.0]
    vk_comp = by_key["VK332"].component
    while len(vk_list) < 4:
        idx = len(vk_list)
        pcomp.occurrences.addExistingComponent(vk_comp, matrix_valve_on_panel(vk_xs[idx], 108.0, 0.0, 9.4))
        vk_list = [panel_occ.childOccurrences.item(i) for i in range(panel_occ.childOccurrences.count) if "VK332" in panel_occ.childOccurrences.item(i).name]

    # 3. Position multi-body assembly occurrences via transform2 + snapshot
    by_key["AW20"].transform2   = matrix_panel_aligned(105.0, 245.0, 30.0)
    by_key["AFM20"].transform2  = matrix_panel_aligned(168.0, 245.0, 30.0)
    by_key["ISE30A"].transform2 = matrix_panel_aligned(235.0, 245.0, 30.0)
    by_key["AR20"].transform2   = matrix_panel_aligned(58.0,  95.0,  30.0)
    for idx in range(4):
        vk_list[idx].transform2 = matrix_valve_on_panel(vk_xs[idx], 108.0, 0.0, 9.4)
    by_key["SY3120"].transform2 = matrix_valve_on_panel(272.0, 108.0, 0.0, -18.4)

    if des.snapshots.hasPendingSnapshot:
        des.snapshots.add()

    # 4. Position single-body VHS20-02A via parametric moveFeatures (immune to snapshot revert)
    vhs_comp = by_key["VHS20"].component
    if vhs_comp.features.moveFeatures.count == 0:
        coll = adsk.core.ObjectCollection.create()
        for b in vhs_comp.bRepBodies:
            coll.add(b)
        mf_in = vhs_comp.features.moveFeatures.createInput2(coll)
        mf_in.defineAsFreeMove(matrix_panel_aligned(42.0, 245.0, 30.0))
        vhs_comp.features.moveFeatures.add(mf_in)

    # 5. Create ONLY the custom 320 x 320 x 4 mm Alu/ACP backplate (X=785..789, Y=460..780, Z=-290..+30)
    if pcomp.bRepBodies.count == 0:
        sk = pcomp.sketches.add(pcomp.yZConstructionPlane)
        sk.name = "Sk_PneumaticBackplate"
        p0 = sk.modelToSketchSpace(adsk.core.Point3D.create(0, mm(460.0), mm(-290.0)))
        p1 = sk.modelToSketchSpace(adsk.core.Point3D.create(0, mm(780.0), mm(30.0)))
        sk.sketchCurves.sketchLines.addTwoPointRectangle(p0, p1)
        for hy, hz in [(475.0, -275.0), (765.0, -275.0), (475.0, 15.0), (765.0, 15.0)]:
            hc = sk.modelToSketchSpace(adsk.core.Point3D.create(0, mm(hy), mm(hz)))
            sk.sketchCurves.sketchCircles.addByCenterRadius(hc, mm(3.25))
        best_prof = max(
            [sk.profiles.item(i) for i in range(sk.profiles.count)],
            key=lambda p: p.areaProperties().area,
        )
        ext = pcomp.features.extrudeFeatures.createInput(
            best_prof, adsk.fusion.FeatureOperations.NewBodyFeatureOperation
        )
        ext.startExtent = adsk.fusion.OffsetStartDefinition.create(
            adsk.core.ValueInput.createByReal(mm(785.0))
        )
        ext.setDistanceExtent(False, adsk.core.ValueInput.createByReal(mm(4.0)))
        feat = pcomp.features.extrudeFeatures.add(ext)
        feat.bodies.item(0).name = "Pneumatic Backplate (320x320x4mm Alu)"

    panel_occ.isGrounded = True

    print("=== V6 Pneumatic Panel Mounted in Type_0_v6 (Zero Stand-Ins) ===")
    for b in pcomp.bRepBodies:
        bb = b.boundingBox
        print(f"  [Body] {b.name:36s} | X=[{bb.minPoint.x*10:5.1f},{bb.maxPoint.x*10:5.1f}] Y=[{bb.minPoint.y*10:5.1f},{bb.maxPoint.y*10:5.1f}] Z=[{bb.minPoint.z*10:6.1f},{bb.maxPoint.z*10:5.1f}]")
    for i in range(panel_occ.childOccurrences.count):
        c = panel_occ.childOccurrences.item(i)
        bb = c.boundingBox if c.component.bRepBodies.count == 0 else c.component.bRepBodies.item(0).boundingBox
        print(f"  [SMC ] {c.name:36s} | X=[{bb.minPoint.x*10:5.1f},{bb.maxPoint.x*10:5.1f}] Y=[{bb.minPoint.y*10:5.1f},{bb.maxPoint.y*10:5.1f}] Z=[{bb.minPoint.z*10:6.1f},{bb.maxPoint.z*10:5.1f}]")
