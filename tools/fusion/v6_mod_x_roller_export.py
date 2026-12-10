"""Export the V6 Mod X-Roller plates from Type_0_v6_Mod_X_Roller as JLCCNC STEPs (task 35, D-429..D-431).

Run through fusion_mcp_execute (NOT read-only: it makes a scratch document per part, exports one
STEP from it and closes that scratch document without saving), with Type_0_v6_Mod_X_Roller
active: exec this file, then call run(''). The source design is only read and is re-activated at
the end. Method copied from v6_mod_y_roller_export.py.

FACE-ONLY: the edge tap holes (edge=True in cad/v6/mod_x_roller.py) are healed with Delete Face in
the export copy; the owner drills/taps them through the printed jigs (cad/v6/mod_x_roller_jigs.py).
  Floor      4 x dia 4.2 x 16.5 (X, M5, end faces) + 2 x dia 3.3 x 13.5 (Y, M4, back face)
  Front_Wall 4 x dia 3.3 x 13.5 (X, M4, end faces)
  Back_Wall  4 x dia 3.3 x 13.5 (X, M4, end faces)
  End_Minus_X, End_Plus_X: as modelled (all holes on their faces).

Each file: one solid, min corner at origin, axes as in the model (world X, Y, Z). Fusion writes
STEP from an unsaved document in CM: run `python tools/step_to_mm.py` on the files afterwards.
Gates (raise on failure): 1 solid / 1 lump, bbox unchanged, min corner at 0, face-only: no
edge-hole cylinders left and volume up by sum(n*pi*r^2*depth) (+-0.01 cm3).
"""
import math
import adsk.core, adsk.fusion

OUT = 'D:/Repos/Type_0_CNC/cad/v6/jlc-step/special-deal/'
DOC = 'Type_0_v6_Mod_X_Roller'
PLATE_COMP = 'V6 Mod X-Roller (6061-T6)'
# (body name, output file, edge holes: [(tap drill dia mm, depth mm, count, axis)])
PARTS = [
    ('Floor', 'ModXRoller_Floor_145x118x15_FaceOnly_6061.step', [(4.2, 16.5, 4, 'X'), (3.3, 13.5, 2, 'Y')]),
    ('Front_Wall', 'ModXRoller_Front_Wall_145x10x75_FaceOnly_6061.step', [(3.3, 13.5, 4, 'X')]),
    ('Back_Wall', 'ModXRoller_Back_Wall_145x10x80_FaceOnly_6061.step', [(3.3, 13.5, 4, 'X')]),
    ('End_Minus_X', 'ModXRoller_End_Minus_X_10x128x80_6061.step', []),
    ('End_Plus_X', 'ModXRoller_End_Plus_X_10x128x80_6061.step', []),
]


def _dims(body):
    b = body.boundingBox
    return (b.maxPoint.x - b.minPoint.x, b.maxPoint.y - b.minPoint.y, b.maxPoint.z - b.minPoint.z), b.minPoint


def _is_edge_cyl(f, dia_mm, axis):
    g = f.geometry
    if g.surfaceType != adsk.core.SurfaceTypes.CylinderSurfaceType:
        return False
    c = adsk.core.Cylinder.cast(g)
    a = {'X': c.axis.x, 'Y': c.axis.y, 'Z': c.axis.z}[axis]
    return abs(abs(a) - 1) < 1e-6 and abs(c.radius - dia_mm / 20.0) < 1e-5


def _edge_hole_faces(body, dia_mm, axis):
    """Cylinder faces of the edge holes and their flat bottoms."""
    r = dia_mm / 20.0
    out = []
    for f in body.faces:
        if not _is_edge_cyl(f, dia_mm, axis):
            continue
        out.append(f)
        for e in f.edges:
            for nf in e.faces:
                if nf != f and nf.geometry.surfaceType == adsk.core.SurfaceTypes.PlaneSurfaceType \
                        and abs(nf.area - math.pi * r * r) < 1e-4 and nf not in out:
                    out.append(nf)
    return out


def run(_context):
    app = adsk.core.Application.get()
    src_doc = app.activeDocument
    if src_doc.name != DOC:
        raise RuntimeError('active document is %s, not %s' % (src_doc.name, DOC))
    src = adsk.fusion.Design.cast(src_doc.products.itemByProductType('DesignProductType'))
    occ = [o for o in src.rootComponent.occurrences if o.name.rsplit(':', 1)[0] == PLATE_COMP]
    if len(occ) != 1:
        raise RuntimeError('%d occurrences of %s' % (len(occ), PLATE_COMP))
    bodies = {b.name: b for b in occ[0].bRepBodies}
    tbm = adsk.fusion.TemporaryBRepManager.get()
    try:
        _export_all(app, bodies, tbm)
    finally:
        src_doc.activate()
    print('active:', app.activeDocument.name)


def _export_all(app, bodies, tbm):
    for name, fname, edges in PARTS:
        live = bodies[name]
        live_dims, live_min = _dims(live)
        tmp = tbm.copy(live)
        m = adsk.core.Matrix3D.create()
        m.translation = adsk.core.Vector3D.create(-live_min.x, -live_min.y, -live_min.z)
        tbm.transform(tmp, m)

        doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
        try:
            des = adsk.fusion.Design.cast(doc.products.itemByProductType('DesignProductType'))
            root = des.rootComponent
            bf = root.features.baseFeatures.add()
            bf.startEdit()
            root.bRepBodies.add(tmp, bf)
            bf.finishEdit()
            body = root.bRepBodies.item(0)
            body.name = fname[:-5]
            v0 = body.volume
            if edges:
                coll = adsk.core.ObjectCollection.create()
                want = 0.0
                for dia, depth, n, axis in edges:
                    faces = _edge_hole_faces(body, dia, axis)
                    if len(faces) != 2 * n:
                        raise RuntimeError('%s: found %d faces for %g/%s edge holes, want %d'
                                           % (name, len(faces), dia, axis, 2 * n))
                    for f in faces:
                        coll.add(f)
                    want += n * math.pi * (dia / 20.0) ** 2 * (depth / 10.0)
                root.features.deleteFaceFeatures.add(coll)
                body = root.bRepBodies.item(0)
                if abs((body.volume - v0) - want) > 0.01:
                    raise RuntimeError('%s: volume +%.4f, want +%.4f' % (name, body.volume - v0, want))
                for dia, depth, n, axis in edges:
                    if any(_is_edge_cyl(f, dia, axis) for f in body.faces):
                        raise RuntimeError('%s: edge-hole cylinders left' % name)
            if root.bRepBodies.count != 1 or body.lumps.count != 1 or not body.isSolid:
                raise RuntimeError('%s: not one solid' % name)
            dims, mn = _dims(body)
            if max(abs(a - b) for a, b in zip(dims, live_dims)) > 1e-5 or \
                    max(abs(mn.x), abs(mn.y), abs(mn.z)) > 1e-5:
                raise RuntimeError('%s: bbox/origin changed %s %s' % (name, dims, (mn.x, mn.y, mn.z)))
            em = des.exportManager
            if not em.execute(em.createSTEPExportOptions(OUT + fname, root)):
                raise RuntimeError('%s: STEP export failed' % fname)
            with open(OUT + fname) as fh:
                txt = fh.read()
            if txt.count('MANIFOLD_SOLID_BREP') != 1:
                raise RuntimeError('%s: STEP is not 1 solid' % fname)
            print('%s  %s mm  vol %.3f cm3 (live %.3f)  faces %d' % (
                fname, ' x '.join('%.2f' % (d * 10) for d in dims), body.volume, v0, body.faces.count))
        finally:
            doc.close(False)
