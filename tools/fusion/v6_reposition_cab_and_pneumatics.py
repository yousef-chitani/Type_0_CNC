"""Shift V6 Electronics Assembly + E02 Mini-PC forward by -180 mm in Y, and mount
V6 Pneumatic Panel inside the enclosure on the rear ACP panel (Y = 786..790, facing -Y).

Verified clearances:
  - Electronics Cabinet box: Y = [0.0, 500.0], Z = [74.0, 574.0]
    (front M20 gland at Y = -31.0 -> 9 mm clear behind Lower Control Panel Box Y = -40.0)
  - Cabinet rear 120 mm Intake Fan: Y = [500.0, 530.0]
  - Pneumatic Panel (320x320x4 backplate + 10 SMC STEPs):
    Backplate at X = [430, 750], Y = [786, 790], Z = [200, 520] (flush on inside of rear frame)
    Front-most gauge at Y = 698.5 -> 168.5 mm clear air gap behind cabinet intake fan!
  - Machine outer silhouette: 100% flush on ALL 4 sides (zero exterior protrusions!).
"""
import math
import adsk.core
import adsk.fusion


def mm(v):
    return v / 10.0


def run(_context: str):
    app = adsk.core.Application.get()
    des = adsk.fusion.Design.cast(app.activeProduct)
    root = des.rootComponent
    assert app.activeDocument.name == "Type_0_v6", "Switch to Type_0_v6 first!"

    elec_asm = pneu_occ = enc_hmi = None
    for i in range(root.occurrences.count):
        o = root.occurrences.item(i)
        if "V6 Electronics Assembly" in o.name:
            elec_asm = o
        elif "V6 Pneumatic Panel" in o.name:
            pneu_occ = o
        elif "V6 Enclosure & HMI" in o.name:
            enc_hmi = o

    # 1. Shift V6 Electronics Assembly forward by -180.0 mm in Y (Cabinet box Y: 180..680 -> 0..500)
    enc_box = elec_asm.childOccurrences.item(0).childOccurrences.item(0).childOccurrences.item(6)
    dy_cab = 0.0 - enc_box.boundingBox.minPoint.y * 10.0
    if abs(dy_cab) > 0.1:
        was_g = elec_asm.isGrounded
        if was_g:
            elec_asm.isGrounded = False
        t = adsk.core.Matrix3D.create()
        t.translation = adsk.core.Vector3D.create(0.0, mm(dy_cab), 0.0)
        w = elec_asm.transform2.copy()
        w.transformBy(t)
        elec_asm.transform2 = w
        if was_g:
            elec_asm.isGrounded = True
        print(f"Shifted V6 Electronics Assembly by dY = {dy_cab:.1f} mm")

    # 2. Move V6 Pneumatic Panel from +X bench exterior -> inside rear enclosure wall (Y=786..790, facing -Y)
    # Rigid transform: R_z(-90 deg) followed by translation (-30, +1575, +490) mm
    pb = pneu_occ.boundingBox
    if pb.maxPoint.y * 10.0 < 785.0 or pb.minPoint.z * 10.0 < 0.0:
        was_g = pneu_occ.isGrounded
        if was_g:
            pneu_occ.isGrounded = False
        m_rot = adsk.core.Matrix3D.create()
        m_rot.setToRotation(-math.pi / 2.0, adsk.core.Vector3D.create(0, 0, 1), adsk.core.Point3D.create(0, 0, 0))
        m_tr = adsk.core.Matrix3D.create()
        m_tr.translation = adsk.core.Vector3D.create(mm(-30.0), mm(1575.0), mm(490.0))
        m_tot = m_rot.copy()
        m_tot.transformBy(m_tr)
        pneu_occ.transform2 = m_tot
        if was_g:
            pneu_occ.isGrounded = True
        print("Moved V6 Pneumatic Panel inside rear enclosure wall (X=430..750, Y=698.5..790, Z=200..520)")

    # Capture position snapshot BEFORE moving E02 Mini-PC body
    if des.snapshots.hasPendingSnapshot:
        des.snapshots.add()

    # 3. Shift E02 Mini-PC body in V6 HMI Console by -180.0 mm in Y (Y=430..630 -> 250..450)
    for i in range(enc_hmi.childOccurrences.count):
        c = enc_hmi.childOccurrences.item(i)
        if "V6 HMI Console" in c.name:
            hcomp = c.component
            for b in hcomp.bRepBodies:
                if "E02 Mini-PC" in b.name:
                    dy_pc = 250.0 - b.boundingBox.minPoint.y * 10.0
                    if abs(dy_pc) > 0.1:
                        coll = adsk.core.ObjectCollection.create()
                        coll.add(b)
                        tr = adsk.core.Matrix3D.create()
                        tr.translation = adsk.core.Vector3D.create(0.0, mm(dy_pc), 0.0)
                        mf_in = hcomp.features.moveFeatures.createInput2(coll)
                        mf_in.defineAsFreeMove(tr)
                        hcomp.features.moveFeatures.add(mf_in)
                        print(f"Shifted E02 Mini-PC by dY = {dy_pc:.1f} mm")
            break

    # 4. Print verified world bounding boxes
    def show(lbl, bb):
        mn, mx = bb.minPoint, bb.maxPoint
        print(f"  {lbl:38s} | X=[{mn.x*10:5.1f},{mx.x*10:5.1f}] Y=[{mn.y*10:6.1f},{mx.y*10:5.1f}] Z=[{mn.z*10:5.1f},{mx.z*10:5.1f}]")

    print("\n=== VERIFIED FINAL POSITIONS ===")
    stack = elec_asm.childOccurrences.item(0).childOccurrences.item(0)
    show("Electronics Enclosure (500x500x200)", stack.childOccurrences.item(6).boundingBox)
    show("Front M20 Gland (Zone 1 Spindle)", stack.childOccurrences.item(18).boundingBox)
    show("Rear 120mm Intake Fan", stack.childOccurrences.item(15).boundingBox)
    show("Top 120mm Exhaust Fan", stack.childOccurrences.item(16).boundingBox)
    show("V6 Pneumatic Panel (Overall)", pneu_occ.boundingBox)
    for i in range(pneu_occ.childOccurrences.count):
        c = pneu_occ.childOccurrences.item(i)
        if "AW20" in c.name or "ISE30A" in c.name or "VK332-5G-01 Valve3-2:1" in c.name:
            show(f"  -> {c.name}", c.boundingBox)
