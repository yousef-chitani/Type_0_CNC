"""Rearrange Type_0_v6 Electronics Cabinet into Strict 3-Zone Isolation (D-409).

Matches docs/sketches/v6_cabinet_wiring.png:
  - Cabinet sits FLUSH on bench top (Z = 74..574 mm; hides 30 mm bench battens)
  - Zone 1 (Top-Left):  HY VFD + 2 mm grounded steel EMC divider fin (Y = 348..350)
  - Zone 2 (Top-Right): Horizontal 230 V AC DIN rail (EMI filter, ABB AF09 contactor,
                        58 mm clear slot for 3x 18 mm MCBs, Phoenix E23 relay, Wago 221s)
  - AC/DC Boundary:     SDR-480-48 (48 V) & EDR-120-24 (24 V) PSUs (AC up, DC down)
  - Zone 3 (Bottom):    4x CL57T-V41 drives (48 mm pitch), 24 V Safety DIN rail with
                        Schneider Preventa XPSAC5121 (E06), Mesa 7I76EU on right inner DIN
  - Cooling:            Diagonal push-pull 120 mm fans (lower-right +Y intake -> top-left roof exhaust)
  - E02 Mini-PC:        Top-right cabinet roof (Y = 430..630, Z = 574..624), 100 mm clear of exhaust fan

Run inside Fusion 360 (Type_0_v6 active) via fusion_mcp_execute.
"""
import math
import adsk.core
import adsk.fusion


def mm(v):
    return v / 10.0


def set_world_transform(occ, target_world: adsk.core.Matrix3D):
    """Set an occurrence proxy's world transform directly."""
    was_grounded = occ.isGrounded
    if was_grounded:
        occ.isGrounded = False
    occ.transform2 = target_world
    if was_grounded:
        occ.isGrounded = True


def translate_world(occ, dx_mm, dy_mm, dz_mm):
    t = adsk.core.Matrix3D.create()
    t.translation = adsk.core.Vector3D.create(mm(dx_mm), mm(dy_mm), mm(dz_mm))
    w = occ.transform2.copy()
    w.transformBy(t)
    set_world_transform(occ, w)


def align_bbox_world(occ, target_min_x=None, target_min_y=None, target_min_z=None,
                     target_cx=None, target_cy=None, target_cz=None):
    bb = occ.boundingBox
    mn, mx = bb.minPoint, bb.maxPoint
    dx = dy = dz = 0.0
    if target_min_x is not None:
        dx = target_min_x - mn.x * 10.0
    elif target_cx is not None:
        dx = target_cx - (mn.x + mx.x) * 5.0
    if target_min_y is not None:
        dy = target_min_y - mn.y * 10.0
    elif target_cy is not None:
        dy = target_cy - (mn.y + mx.y) * 5.0
    if target_min_z is not None:
        dz = target_min_z - mn.z * 10.0
    elif target_cz is not None:
        dz = target_cz - (mn.z + mx.z) * 5.0
    if abs(dx) > 1e-4 or abs(dy) > 1e-4 or abs(dz) > 1e-4:
        translate_world(occ, dx, dy, dz)


def rotate_world_around_center(occ, axis_vec, angle_rad):
    bb = occ.boundingBox
    c = adsk.core.Point3D.create(
        (bb.minPoint.x + bb.maxPoint.x) * 0.5,
        (bb.minPoint.y + bb.maxPoint.y) * 0.5,
        (bb.minPoint.z + bb.maxPoint.z) * 0.5,
    )
    rot = adsk.core.Matrix3D.create()
    rot.setToRotation(angle_rad, axis_vec, c)
    w = occ.transform2.copy()
    w.transformBy(rot)
    set_world_transform(occ, w)


def make_box(comp, name, x0, y0, z0, x1, y1, z1):
    """Create a box body in comp using XY sketch + Z extrude (all args in mm)."""
    sk = comp.sketches.add(comp.xYConstructionPlane)
    sk.name = f"Sk_{name}"
    sk.sketchCurves.sketchLines.addTwoPointRectangle(
        adsk.core.Point3D.create(mm(x0), mm(y0), 0),
        adsk.core.Point3D.create(mm(x1), mm(y1), 0),
    )
    prof = sk.profiles.item(0)
    ext_in = comp.features.extrudeFeatures.createInput(
        prof, adsk.fusion.FeatureOperations.NewBodyFeatureOperation
    )
    ext_in.startExtent = adsk.fusion.OffsetStartDefinition.create(
        adsk.core.ValueInput.createByReal(mm(z0))
    )
    ext_in.setDistanceExtent(False, adsk.core.ValueInput.createByReal(mm(z1 - z0)))
    feat = comp.features.extrudeFeatures.add(ext_in)
    feat.name = name
    body = feat.bodies.item(0)
    body.name = name
    return body


def run(_context: str):
    app = adsk.core.Application.get()
    des = adsk.fusion.Design.cast(app.activeProduct)
    root = des.rootComponent

    # 1. Locate top-level assemblies
    elec_asm = bench_asm = enc_hmi_asm = None
    for i in range(root.occurrences.count):
        o = root.occurrences.item(i)
        if "V6 Electronics Assembly" in o.name:
            elec_asm = o
        elif "V6 Bench" in o.name:
            bench_asm = o
        elif "V6 Enclosure & HMI" in o.name:
            enc_hmi_asm = o

    # Hide 30 mm bench battens (cabinet now sits flush on bench top Z=74)
    for b in bench_asm.component.bRepBodies:
        if "Cabinet Top Batten" in b.name:
            b.isLightBulbOn = False
            print("Hidden batten:", b.name)

    # Locate sub-occurrences inside V6 Electronics Assembly
    enc_occ = cl57t_occ = mesa_occ = zone_occ = None
    for i in range(elec_asm.childOccurrences.count):
        c = elec_asm.childOccurrences.item(i)
        if "V6 Electronics Enclosure" in c.name:
            enc_occ = c
        elif "CL57T" in c.name:
            cl57t_occ = c
        elif "Mesa 7I76EU" in c.name:
            mesa_occ = c
        elif "V6 3-Zone DIN & EMC" in c.name:
            zone_occ = c

    stack_occ = enc_occ.childOccurrences.item(0)  # Electronics Stack v3:1

    # 2. Drop cabinet flush onto bench top (Enclosure Z: 104..604 -> 74..574)
    enc_bb = stack_occ.childOccurrences.item(6).boundingBox  # Enclosure:1
    dz_drop = 74.0 - enc_bb.minPoint.z * 10.0
    if abs(dz_drop) > 0.1:
        translate_world(enc_occ, 0.0, 0.0, dz_drop)
        print(f"Dropped V6 Electronics Enclosure by {dz_drop:.1f} mm to flush Z=74")

    # Shift Mesa 7I76EU & DIN Plate to match (-30 mm Z -> Z_min = 100.7)
    align_bbox_world(mesa_occ, target_min_z=100.7)

    # 3. Zone 1: HY VFD (Top-Left, Y=[208,333], Z=[354,527])
    vfd_occ = stack_occ.childOccurrences.item(1)  # HY VFD:1
    align_bbox_world(vfd_occ, target_min_x=594.0, target_min_y=208.0, target_min_z=354.0)

    # 4. Zone 2: Horizontal 230V AC DIN Rail (Z_center = 485.0, Y=[362,656])
    sdr_occ = stack_occ.childOccurrences.item(2)  # Safety+Distro Rail:1
    # Check if Safety+Distro Rail is still vertical (Z span > Y span)
    sdr_bb = sdr_occ.boundingBox
    if (sdr_bb.maxPoint.z - sdr_bb.minPoint.z) > (sdr_bb.maxPoint.y - sdr_bb.minPoint.y):
        rotate_world_around_center(sdr_occ, adsk.core.Vector3D.create(1, 0, 0), math.pi / 2.0)
        print("Rotated Safety+Distro Rail 90 deg to horizontal")

    # Hide old short DIN rail & old 26.7mm 1A breaker; position real EMI, Contactor, Wagos
    emi_occ = emi_mnt_occ = abb_occ = wago1_occ = wago2_occ = None
    for i in range(sdr_occ.childOccurrences.count):
        c = sdr_occ.childOccurrences.item(i)
        if "DIN3 Rail" in c.name or "1A Circuit Breaker" in c.name:
            c.isLightBulbOn = False
        elif "20A EMI Filter" in c.name:
            emi_occ = c
        elif "Emi Filter Din Rail Mount" in c.name:
            emi_mnt_occ = c
        elif "ABB AF09" in c.name:
            abb_occ = c
        elif "Mirror" in c.name:
            wago2_occ = c
        elif "Wago" in c.name:
            wago1_occ = c

    # Align EMI filter + mount together at Y=[364,416], Z_center=485
    if emi_occ and emi_mnt_occ:
        eb = emi_occ.boundingBox
        dy_emi = 364.0 - eb.minPoint.y * 10.0
        dz_emi = 485.0 - (eb.minPoint.z + eb.maxPoint.z) * 5.0
        dx_emi = 606.0 - eb.minPoint.x * 10.0
        translate_world(emi_occ, dx_emi, dy_emi, dz_emi)
        translate_world(emi_mnt_occ, dx_emi, dy_emi, dz_emi)
    if abb_occ:
        align_bbox_world(abb_occ, target_min_x=588.5, target_min_y=422.0, target_cz=485.0)
    # (Y = 473..531 left open = 58 mm clear for 3x 18 mm CHINT NXB-63 MCBs)
    if wago1_occ:
        align_bbox_world(wago1_occ, target_min_x=589.4, target_min_y=562.0, target_cz=485.0)
    if wago2_occ:
        align_bbox_world(wago2_occ, target_min_x=589.4, target_min_y=575.0, target_cz=485.0)

    # 5. AC/DC Boundary: DC PSUs (Z_center = 352.0 -> Z=[287.5, 416.5])
    psu_parent = stack_occ.childOccurrences.item(3)  # DC PSU DIN RAIL:1
    psu_rail = psu_parent.childOccurrences.item(0)   # DIN3 Rail (1) (1):1
    align_bbox_world(psu_parent, target_min_y=360.0, target_cz=352.0)
    for i in range(psu_rail.childOccurrences.count):
        c = psu_rail.childOccurrences.item(i)
        if "HDR-30" in c.name:
            c.isLightBulbOn = False
        elif "SDR-480" in c.name:
            align_bbox_world(c, target_min_x=592.0, target_min_y=378.0, target_cz=352.0)
        elif "EDR-120" in c.name:
            align_bbox_world(c, target_min_x=592.0, target_min_y=475.0, target_cz=352.0)

    # 6. Zone 3: 4x CL57T-V41 Drives (Y=[214,384.5], Z=[136,252])
    align_bbox_world(cl57t_occ, target_min_x=586.5, target_min_y=214.0, target_min_z=136.0)

    # 7. Orient & place imported Schneider XPSAC5121 (E06) and Phoenix PLC-RSC-24DC/21 (E23)
    xps_occ = phx_occ = None
    for i in range(zone_occ.childOccurrences.count):
        c = zone_occ.childOccurrences.item(i)
        if "PRODUCT_NAME_7" in c.name or "XPSAC5121" in c.name:
            xps_occ = c
        elif c.name.startswith("1:") or "PLC-RSC" in c.name:
            phx_occ = c

    if xps_occ:
        xps_occ.component.name = "Schneider XPSAC5121 (E06)"
        # Native XPSAC5121: X=22.6(W), Y=114.1(D, -107..+7.1, DIN clip near Y=0), Z=99.0(H)
        # Map: local X -> +World Y, local -Y (front) -> +World X, local Z -> +World Z
        # That is a +90 deg rotation around Z: X'=(0,1,0), Y'=(-1,0,0), Z'=(0,0,1)
        m = adsk.core.Matrix3D.create()
        m.setWithCoordinateSystem(
            adsk.core.Point3D.create(0, 0, 0),
            adsk.core.Vector3D.create(0, 1, 0),
            adsk.core.Vector3D.create(-1, 0, 0),
            adsk.core.Vector3D.create(0, 0, 1),
        )
        set_world_transform(xps_occ, m)
        align_bbox_world(xps_occ, target_min_x=594.0, target_min_y=422.0, target_cz=194.0)

    if phx_occ:
        phx_occ.component.name = "Phoenix PLC-RSC-24DC-21 (E23)"
        # Native Phoenix 2966171: X=6.1(W), Y=80.0(H), Z=92.6(D)
        # Map: local X -> +World Y, local Y -> +World Z, local Z -> +World X
        m = adsk.core.Matrix3D.create()
        m.setWithCoordinateSystem(
            adsk.core.Point3D.create(0, 0, 0),
            adsk.core.Vector3D.create(0, 1, 0),
            adsk.core.Vector3D.create(0, 0, 1),
            adsk.core.Vector3D.create(1, 0, 0),
        )
        set_world_transform(phx_occ, m)
        align_bbox_world(phx_occ, target_min_x=594.0, target_min_y=538.0, target_cz=485.0)

    # 8. Diagonal Push-Pull 120 mm Fans
    fan1_occ = stack_occ.childOccurrences.item(15)  # Intake -> lower-right rear wall (+Y=680..710)
    fan2_occ = stack_occ.childOccurrences.item(16)  # Exhaust -> top-left roof (Z=574..604)
    # Fan1: rotate 90 deg around X so thickness (30mm) is along Y
    f1_bb = fan1_occ.boundingBox
    if (f1_bb.maxPoint.z - f1_bb.minPoint.z) < 5.0:  # currently flat in Z
        rotate_world_around_center(fan1_occ, adsk.core.Vector3D.create(1, 0, 0), math.pi / 2.0)
    align_bbox_world(fan1_occ, target_cx=685.0, target_min_y=680.0, target_cz=185.0)
    # Fan2: already flat in Z (30mm tall), place on top-left roof above VFD
    align_bbox_world(fan2_occ, target_cx=685.0, target_cy=270.0, target_min_z=574.0)

    # 9. Hide old mixed-zone cable ducts in Electronics Stack v3
    for idx in [7, 8, 9, 10, 11]:
        stack_occ.childOccurrences.item(idx).isLightBulbOn = False

    # Capture all occurrence transforms into the timeline BEFORE creating features
    if des.snapshots.hasPendingSnapshot:
        des.snapshots.add()
        print("Captured position snapshot in timeline.")

    # 10. Create EMC Divider, Zone 2 & Zone 3 DIN rails, and Per-Zone Cable Ducts in V6 3-Zone DIN & EMC
    zcomp = zone_occ.component
    existing = {b.name for b in zcomp.bRepBodies}
    boxes = [
        ("EMC Divider Fin (2mm Steel, PE)",      586.5, 348.0, 322.0, 746.5, 350.0, 556.0),
        ("DIN35 Rail - Zone 2 (230V AC, 294mm)", 586.5, 362.0, 467.5, 594.0, 656.0, 502.5),
        ("DIN35 Rail - Zone 3 (24V Safety)",     586.5, 415.0, 176.5, 594.0, 565.0, 211.5),
        ("Cable Duct - Zone 2 (230V AC Top)",    586.5, 362.0, 536.0, 611.5, 655.0, 561.0),
        ("Cable Duct - Zone 3 (DC Mid Horiz)",   586.5, 205.0, 258.0, 611.5, 615.0, 283.0),
        ("Cable Duct - Zone 3 (5V-24V Vert)",    586.5, 590.0, 100.0, 611.5, 615.0, 258.0),
    ]
    for name, x0, y0, z0, x1, y1, z1 in boxes:
        if name not in existing:
            make_box(zcomp, name, x0, y0, z0, x1, y1, z1)

    # 11. Move E02 Mini-PC body in V6 HMI Console to top-right roof (Y=[430,630], Z=[574,624])
    for i in range(enc_hmi_asm.childOccurrences.count):
        c = enc_hmi_asm.childOccurrences.item(i)
        if "V6 HMI Console" in c.name:
            hcomp = c.component
            for b in hcomp.bRepBodies:
                if "E02 Mini-PC" in b.name:
                    bb = b.boundingBox
                    dy = 430.0 - bb.minPoint.y * 10.0
                    dz = 574.0 - bb.minPoint.z * 10.0
                    if abs(dy) > 0.1 or abs(dz) > 0.1:
                        coll = adsk.core.ObjectCollection.create()
                        coll.add(b)
                        tr = adsk.core.Matrix3D.create()
                        tr.translation = adsk.core.Vector3D.create(0, mm(dy), mm(dz))
                        mf_in = hcomp.features.moveFeatures.createInput2(coll)
                        mf_in.defineAsFreeMove(tr)
                        hcomp.features.moveFeatures.add(mf_in)
                        print(f"Moved E02 Mini-PC by dY={dy:.1f}, dZ={dz:.1f} mm")
            break

    print("3-Zone Electronics Cabinet layout complete.")
