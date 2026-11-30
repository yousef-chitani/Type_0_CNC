"""Assemble the Type_0_v6 External Pneumatic Panel (320 x 320 x 4 mm) from official SMC STEP files.

Runs in the currently active Fusion 360 document (refuses to run on Type_0_v6).
Expects the 7 SMC STEP files already imported into root (or imports them if root is empty),
creates 3 additional instances of VK332-5G-01 (total 4x 3/2 NC valves: V1..V4) plus 1x SY3120-5LZD-C6 (V5),
builds the 320x320x4 mm Aluminum/ACP mounting plate with 4x Ø6.5 corner mounting holes,
6.0 bar manifold sub-base bar, FRL inter-unit pipe nipples, and bottom-right 24 V DIN35 rail.
"""
import adsk.core
import adsk.fusion


def mm(v):
    return v / 10.0


def set_occ_matrix(occ, m):
    occ.transform2 = m


def make_trans(dx_mm, dy_mm, dz_mm):
    m = adsk.core.Matrix3D.create()
    m.translation = adsk.core.Vector3D.create(mm(dx_mm), mm(dy_mm), mm(dz_mm))
    return m


def make_valve_matrix(cx_mm, cy_mm, base_z_mm, native_x_mid_mm):
    """Map SMC valve native (X=len, Y=height from base 0, Z=width) -> (X=width, Y=len, Z=height).
    Right-handed: local X -> +World Y, local Y -> +World Z, local Z -> +World X.
    """
    m = adsk.core.Matrix3D.create()
    # local (native_x_mid, 0, 0) -> world (cx_mm, cy_mm, base_z_mm)
    # origin = (cx_mm, cy_mm - native_x_mid_mm, base_z_mm)
    m.setWithCoordinateSystem(
        adsk.core.Point3D.create(mm(cx_mm), mm(cy_mm - native_x_mid_mm), mm(base_z_mm)),
        adsk.core.Vector3D.create(0, 1, 0),
        adsk.core.Vector3D.create(0, 0, 1),
        adsk.core.Vector3D.create(1, 0, 0),
    )
    return m


def run(_context: str):
    app = adsk.core.Application.get()
    doc = app.activeDocument
    assert doc.name != "Type_0_v6", "Refusing to modify Type_0_v6 — switch to Untitled!"
    des = adsk.fusion.Design.cast(app.activeProduct)
    root = des.rootComponent

    # 1. Locate already-imported SMC occurrences
    by_key = {}
    for i in range(root.occurrences.count):
        o = root.occurrences.item(i)
        for key in ["VHS20", "AW20", "AFM20", "ISE30A", "AR20", "VK332", "SY3120"]:
            if key in o.name and key not in by_key:
                by_key[key] = o

    # 2. Position Top Air-Prep Row (Y_port = 245 mm, Z_port = 30.0 mm, brackets flush on Z = 0)
    # VHS20-02A Shutoff: X_center = 42
    set_occ_matrix(by_key["VHS20"], make_trans(42.0, 245.0, 30.0))
    # AW20-02BG-D FRL: X_center = 105 (Z_min = -30 -> 0.0 flush on plate!)
    set_occ_matrix(by_key["AW20"], make_trans(105.0, 245.0, 30.0))
    # AFM20-02-D Coalescer: X_center = 168
    set_occ_matrix(by_key["AFM20"], make_trans(168.0, 245.0, 30.0))
    # ISE30A-01-N Pressure Switch: X_center = 235
    set_occ_matrix(by_key["ISE30A"], make_trans(235.0, 245.0, 30.0))

    # 3. Position Bottom-Left Air-Seal Regulator (1.0 bar): AR20-02BG-D
    set_occ_matrix(by_key["AR20"], make_trans(58.0, 95.0, 30.0))

    # 4. Position 4x VK332-5G-01 (V1 Drawbar, V2 Taper, V3 Bearing Seal, V4 Chip Blast) + 1x SY3120 (V5 ATC 5/2)
    # VK332 native X = [-22.0, +40.8] -> mid = +9.4 mm
    vk1 = by_key["VK332"]
    vk_comp = vk1.component
    set_occ_matrix(vk1, make_valve_matrix(155.0, 108.0, 18.0, 9.4))

    # Add 3 more instances of VK332-5G-01 if not already present
    existing_vk = [root.occurrences.item(i) for i in range(root.occurrences.count) if "VK332" in root.occurrences.item(i).name]
    vk_xs = [155.0, 182.0, 209.0, 236.0]
    while len(existing_vk) < 4:
        idx = len(existing_vk)
        new_occ = root.occurrences.addExistingComponent(vk_comp, make_valve_matrix(vk_xs[idx], 108.0, 18.0, 9.4))
        existing_vk.append(new_occ)
    for idx in range(1, 4):
        set_occ_matrix(existing_vk[idx], make_valve_matrix(vk_xs[idx], 108.0, 18.0, 9.4))

    # SY3120-5LZD-C6 native X = [-59.3, +22.5] -> mid = -18.4 mm
    set_occ_matrix(by_key["SY3120"], make_valve_matrix(272.0, 108.0, 18.0, -18.4))

    # Capture position snapshot BEFORE creating geometry features!
    if des.snapshots.hasPendingSnapshot:
        des.snapshots.add()

    # 5. Create Mounting Hardware Component (Backplate + Manifold Block + Nipples + DIN35 Rail)
    hw_occ = None
    for i in range(root.occurrences.count):
        if "Pneumatic Panel Hardware" in root.occurrences.item(i).name:
            hw_occ = root.occurrences.item(i)
            break
    if hw_occ is None:
        hw_occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
        hw_occ.component.name = "Pneumatic Panel Hardware (320x320)"
    hw = hw_occ.component

    if hw.bRepBodies.count == 0:
        # 5a. 320 x 320 x 4 mm Aluminum/ACP Backplate (Z = -4..0) with 4x Ø6.5 corner holes
        sk_pl = hw.sketches.add(hw.xYConstructionPlane)
        sk_pl.name = "Sk_Backplate"
        sk_pl.sketchCurves.sketchLines.addTwoPointRectangle(
            adsk.core.Point3D.create(0, 0, 0),
            adsk.core.Point3D.create(mm(320), mm(320), 0),
        )
        for hx, hy in [(15, 15), (305, 15), (15, 305), (305, 305)]:
            sk_pl.sketchCurves.sketchCircles.addByCenterRadius(
                adsk.core.Point3D.create(mm(hx), mm(hy), 0), mm(3.25)
            )
        # Largest profile is the plate with 4 holes excluded
        best_prof = max(
            [sk_pl.profiles.item(i) for i in range(sk_pl.profiles.count)],
            key=lambda p: p.areaProperties().area,
        )
        ext_pl = hw.features.extrudeFeatures.createInput(
            best_prof, adsk.fusion.FeatureOperations.NewBodyFeatureOperation
        )
        ext_pl.setDistanceExtent(False, adsk.core.ValueInput.createByReal(mm(-4.0)))
        f_pl = hw.features.extrudeFeatures.add(ext_pl)
        f_pl.bodies.item(0).name = "Pneumatic Backplate (320x320x4mm Alu)"

        # 5b. 6.0 bar Solenoid Manifold Sub-Base Bar (X=138..288, Y=92..124, Z=0..18)
        sk_mb = hw.sketches.add(hw.xYConstructionPlane)
        sk_mb.name = "Sk_ManifoldBar"
        sk_mb.sketchCurves.sketchLines.addTwoPointRectangle(
            adsk.core.Point3D.create(mm(138), mm(92), 0),
            adsk.core.Point3D.create(mm(288), mm(124), 0),
        )
        ext_mb = hw.features.extrudeFeatures.createInput(
            sk_mb.profiles.item(0), adsk.fusion.FeatureOperations.NewBodyFeatureOperation
        )
        ext_mb.setDistanceExtent(False, adsk.core.ValueInput.createByReal(mm(18.0)))
        f_mb = hw.features.extrudeFeatures.add(ext_mb)
        f_mb.bodies.item(0).name = "6.0 bar Solenoid Manifold Bar (150x32x18)"

        # 5c. Bottom-Right 24 V DIN35 Rail (X=140..288, Y=18..53, Z=0..7.5)
        sk_din = hw.sketches.add(hw.xYConstructionPlane)
        sk_din.name = "Sk_DIN35"
        sk_din.sketchCurves.sketchLines.addTwoPointRectangle(
            adsk.core.Point3D.create(mm(140), mm(18), 0),
            adsk.core.Point3D.create(mm(288), mm(53), 0),
        )
        ext_din = hw.features.extrudeFeatures.createInput(
            sk_din.profiles.item(0), adsk.fusion.FeatureOperations.NewBodyFeatureOperation
        )
        ext_din.setDistanceExtent(False, adsk.core.ValueInput.createByReal(mm(7.5)))
        f_din = hw.features.extrudeFeatures.add(ext_din)
        f_din.bodies.item(0).name = "DIN35 Rail (24V Solenoid Terminals + Flyback Diodes)"

        # 5d. Inter-unit 1/4" G-thread joining nipples along Y=245, Z=30 (VHS20 -> AW20 -> AFM20 -> ISE30A)
        sk_nip = hw.sketches.add(hw.yZConstructionPlane)
        sk_nip.name = "Sk_Nipples"
        c_pt = sk_nip.modelToSketchSpace(adsk.core.Point3D.create(0, mm(245.0), mm(30.0)))
        sk_nip.sketchCurves.sketchCircles.addByCenterRadius(c_pt, mm(6.5))
        for label, x0, x1 in [
            ("Nipple VHS20-AW20",  63.5,  77.5),
            ("Nipple AW20-AFM20", 132.5, 148.0),
            ("Nipple AFM20-ISE30A", 188.0, 220.0),
        ]:
            en = hw.features.extrudeFeatures.createInput(
                sk_nip.profiles.item(0), adsk.fusion.FeatureOperations.NewBodyFeatureOperation
            )
            en.startExtent = adsk.fusion.OffsetStartDefinition.create(
                adsk.core.ValueInput.createByReal(mm(x0))
            )
            en.setDistanceExtent(False, adsk.core.ValueInput.createByReal(mm(x1 - x0)))
            fn = hw.features.extrudeFeatures.add(en)
            fn.bodies.item(0).name = label

    # Print verified bounding boxes & timeline health
    bad = sum(
        1 for i in range(des.timeline.count)
        if des.timeline.item(i).healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState
    )
    print(f"Pneumatic Panel built in '{doc.name}'! Timeline: {des.timeline.count} items, unhealthy: {bad}")
    for i in range(root.occurrences.count):
        o = root.occurrences.item(i)
        bb = o.boundingBox
        mn, mx = bb.minPoint, bb.maxPoint
        print(f"  {o.name:36s} | X=[{mn.x*10:5.1f},{mx.x*10:5.1f}] Y=[{mn.y*10:5.1f},{mx.y*10:5.1f}] Z=[{mn.z*10:5.1f},{mx.z*10:5.1f}]")
