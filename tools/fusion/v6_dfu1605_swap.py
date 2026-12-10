"""Swap the 3 SFU1610 ballnuts in Type_0_v6 for the real DFU1605 (D-414, D-426, D-427, P2 step 1a).

Run through fusion_mcp_execute (not read-only). Fusion only, never with python. Never saves.

For each nut (Y1, Y2, X) the vendor STEP `cad/vendor/dfu1605_nut.step` is imported as a child
occurrence INSIDE the old `... SFU1610 Nut` component, so it rides the same joints and rigid groups
(`V6_Gantry_Attached_Parts`, `Rigid 60`). The old SFU1610 body is hidden, not deleted.
Vendor frame: local X = screw axis, flange outer face x -15, nut to x -115 (100 long), flange
Ø48 x 10, 6 x Ø5.5 on PCD 38, no flats. Like V5 (`v5_y1_place.py`): the 130 screw piece is hidden,
the 40 flats are cut (local |y| > 20, flange body only, `DFU flats 40`), and a Move feature
`DFU place` moves the bodies (occurrence transforms do not hold for this part). Idempotent: a nut
whose DFU child exists is not re-imported, only re-placed.
"""
import adsk.core, adsk.fusion

STEP = r'D:\Repos\Type_0_CNC\cad\vendor\dfu1605_nut.step'
# name of old nut occurrence -> (child name, local x / y / z axes in world, world point of the
# vendor origin). Flange outer face = the SFU1610 flange outer face; flats top/bottom (world Z).
#   Y1/Y2: flange face Y 536.5 on Front_Plate, body runs +Y, axis Z 255.
#   X:     flange face X -142.5 on X 1610 Nut Plate, body runs -X, axis Y 616.5 Z 485.
TARGETS = {
    'Y SFU1610 Nut:1':  ('Y1 DFU1605 Nut', (0, -1, 0), (0, 0, 1), (-1, 0, 0), (-365.0, 521.5, 255.0)),
    'Y2 SFU1610 Nut:1': ('Y2 DFU1605 Nut', (0, -1, 0), (0, 0, 1), (-1, 0, 0), (365.0, 521.5, 255.0)),
    'X SFU1610 Nut:1':  ('X DFU1605 Nut', (1, 0, 0), (0, 0, 1), (0, -1, 0), (-127.5, 616.5, 485.0)),
}
ONLY = None  # e.g. ('Y SFU1610 Nut:1',) to do one nut


def v(t):
    return adsk.core.Vector3D.create(*t)


def world(xa, ya, za, o_mm):
    m = adsk.core.Matrix3D.create()
    m.setWithCoordinateSystem(adsk.core.Point3D.create(*[c / 10 for c in o_mm]), v(xa), v(ya), v(za))
    return m


def run(_context):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    root = design.rootComponent
    occs = {o.name: o for o in root.allOccurrences if o.name in TARGETS}
    for key, (child, xa, ya, za, o_mm) in TARGETS.items():
        if ONLY and key not in ONLY:
            continue
        p = occs[key]
        c = p.component
        have = [ch for ch in c.occurrences if ch.component.name == child]
        if have:
            d = have[0].component
        else:
            d = add_nut(app, c, child)
        # Move: a Move feature made from the root applies its matrix in WORLD space (found 10 Dec
        # 2026: a parent-frame matrix landed the nut at the parent-frame point). So the matrix is
        # M_world * W^-1, W = the parent's world matrix, checked against an SFU1610 vertex.
        for f in list(d.features.moveFeatures):
            if f.name == 'DFU place':
                f.deleteMe()
        w = world_of(p)
        m = w.copy()
        m.invert()
        m.transformBy(world(xa, ya, za, o_mm))
        loc = m
        col = adsk.core.ObjectCollection.create()
        for b in d.bRepBodies:
            col.add(b)
        mi = d.features.moveFeatures.createInput2(col)
        mi.defineAsFreeMove(loc)
        d.features.moveFeatures.add(mi).name = 'DFU place'
        for b in c.bRepBodies:
            if 'SFU1610' in b.name:
                b.isLightBulbOn = False
        print(child, 'placed; bodies', d.bRepBodies.count)


def world_of(p):
    """World matrix of proxy occurrence p (its transform2), checked on one vertex of its body."""
    w = p.transform2
    nb = p.component.bRepBodies.item(0)
    pb = nb.createForAssemblyContext(p)
    a = nb.vertices.item(0).geometry.copy()
    a.transformBy(w)
    if a.distanceTo(pb.vertices.item(0).geometry) > 1e-4:
        raise RuntimeError('transform2 of %s is not its world matrix' % p.fullPathName)
    return w


def add_nut(app, c, child):
    """Import the vendor STEP into component c; hide the screw piece; cut the 40 flats."""
    opts = app.importManager.createSTEPImportOptions(STEP)
    new = app.importManager.importToTarget2(opts, c)
    d = adsk.fusion.Occurrence.cast(new.item(0)).component
    d.name = child
    flange = None  # the 130 screw piece is long and thin, the flange body spans Ø48
    for b in d.bRepBodies:
        bb = b.boundingBox
        lx = (bb.maxPoint.x - bb.minPoint.x) * 10
        ly = (bb.maxPoint.y - bb.minPoint.y) * 10
        if lx > 120 and ly < 20:
            b.isLightBulbOn = False
            b.name = 'screw piece 130 (vendor, hidden)'
        elif ly > 47:
            flange = b
    sk = d.sketches.add(d.xYConstructionPlane)
    L = sk.sketchCurves.sketchLines
    for y0, y1 in ((2.0, 3.0), (-3.0, -2.0)):
        L.addTwoPointRectangle(adsk.core.Point3D.create(-6.1, y0, 0), adsk.core.Point3D.create(-1.4, y1, 0))
    prof = adsk.core.ObjectCollection.create()
    for pr in sk.profiles:
        prof.add(pr)
    ei = d.features.extrudeFeatures.createInput(prof, adsk.fusion.FeatureOperations.CutFeatureOperation)
    ei.setSymmetricExtent(adsk.core.ValueInput.createByString('30 mm'), True)
    ei.participantBodies = [flange]
    d.features.extrudeFeatures.add(ei).name = 'DFU flats 40'
    return d
