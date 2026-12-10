"""Add `Y1 2x M6x12 SHCS (Sensor->Sideplate)` to `Mod Y-Roller Fasteners` in Type_0_v6 (D-427,
P2 step 1b). Run through fusion_mcp_execute (not read-only). Never saves.

The 2 screws are copies of the Y2 sensor-hole screws (`Y2 4x M6x12 SHCS (CableChain+Sensor->
Sideplate)`, the 2 at Y 641.5), turned 180 deg about the Y-direction line X 0, Z 255 (the screws
are round, and the Z 247.5 / 262.5 pair maps onto itself), so they sit in Y1_Sideplate_Outer's
2 M6 holes at X -405..-397. PrintNC's `M6x12 (8)` in the same holes is hidden (not deleted).
The group is renamed `Mod Y-Roller Fasteners (98 SHCS)`. Idempotent.
"""
import adsk.core, adsk.fusion, math

NEW = 'Y1 2x M6x12 SHCS (Sensor->Sideplate)'


def run(_context):
    d = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)
    root = d.rootComponent
    occ = {o.name: o for o in root.allOccurrences}
    grp = [o for o in root.allOccurrences if o.component.name.startswith('Mod Y-Roller Fasteners')][0]
    gc = grp.component
    if any(o.component.name == NEW for o in gc.occurrences):
        print('exists, skipped')
        return
    y2 = [o for o in root.allOccurrences if o.component.name.startswith('Y2 4x M6x12 SHCS')][0]
    tb = adsk.fusion.TemporaryBRepManager.get()
    rot = adsk.core.Matrix3D.create()
    rot.setToRotation(math.pi, adsk.core.Vector3D.create(0, 1, 0), adsk.core.Point3D.create(0, 0, 25.5))
    temps = []
    for b in y2.bRepBodies:  # proxies: world coordinates
        bb = b.boundingBox
        if abs((bb.minPoint.y + bb.maxPoint.y) * 5 - 641.5) < 1:
            t = tb.copy(b)
            tb.transform(t, rot)
            temps.append(t)
    assert len(temps) == 2, len(temps)
    new = gc.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    new.component.name = NEW
    proxy = [o for o in root.allOccurrences if o.component.name == NEW][0]
    w = proxy.transform2.copy()
    w.invert()
    bf = new.component.features.baseFeatures.add()
    bf.startEdit()
    for i, t in enumerate(temps):
        tb.transform(t, w)
        new.component.bRepBodies.add(t, bf).name = 'M6x12 SHCS %d' % (i + 1)
    bf.finishEdit()
    gc.name = 'Mod Y-Roller Fasteners (98 SHCS)'
    old = occ.get('M6x12 (8):1')
    if old:
        old.isLightBulbOn = False
    print('added', NEW, 'hid', old.fullPathName if old else None)
