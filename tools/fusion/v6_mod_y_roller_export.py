"""Export the V6 Mod Y-Roller plates from Type_0_v6 as JLCCNC STEPs (P2 step 1d, D-424..D-427).

Run through fusion_mcp_execute (NOT read-only: it makes a scratch document per part,
exports one STEP from it and closes that scratch document without saving).
Type_0_v6 itself is only read; it is re-activated at the end and must stay unmodified.

Unique parts (checked 74th session; Y1 Bottom/Front/Back = Y2, inner sideplates are mirror
pairs, outer sideplates differ by their sensor holes):
  Bottom x2, Front x2, Back x2 -> FACE-ONLY: the edge tap holes (x-axis, D-426) are healed
  with Delete Face in the export copy; the owner drills/taps them through the printed jig.
  Y1/Y2 Sideplate Inner, Y1/Y2 Sideplate Outer -> as modelled (x1 each).

Each file: one solid, min corner at origin, axes as in the model. Fusion writes STEP from an
unsaved document in CM whatever the units are set to: run `python tools/step_to_mm.py` on the
files afterwards (rewrites them in mm and checks them).
Gates (raise on failure, nothing kept): 1 solid / 1 lump, bbox unchanged, min corner at 0,
face-only: no edge-hole cylinders left and volume up by n*pi*r^2*depth (+-0.01 cm3).
"""
import math
import adsk.core, adsk.fusion

OUT = 'D:/Repos/Type_0_CNC/cad/v6/jlc-step/special-deal/'
ROLLERS = 'V6 Mod Y-Rollers (Y1 & Y2, 6061-T6)'
# (source occurrence name, output file, face-only edge holes: (tap drill dia mm, depth mm, count) or None)
PARTS = [
    ('Y1_Bottom_Plate_170x64x15_6061', 'ModYRoller_Bottom_Plate_64x170x15_FaceOnly_6061.step', (4.2, 12.5, 8)),
    ('Y1_Front_Plate_185x64x10_6061', 'ModYRoller_Front_Plate_64x10x185_FaceOnly_6061.step', (3.3, 11.0, 8)),
    ('Y1_Back_Plate_175x64x10_6061', 'ModYRoller_Back_Plate_64x10x175_FaceOnly_6061.step', (3.3, 11.0, 8)),
    ('Y1_Sideplate_Inner_190x170x8_6061', 'ModYRoller_Y1_Sideplate_Inner_8x170x190_6061.step', None),
    ('Y2_Sideplate_Inner_190x170x8_6061', 'ModYRoller_Y2_Sideplate_Inner_8x170x190_6061.step', None),
    ('Y1_Sideplate_Outer_190x170x8_6061', 'ModYRoller_Y1_Sideplate_Outer_8x170x190_6061.step', None),
    ('Y2_Sideplate_Outer_190x170x8_6061', 'ModYRoller_Y2_Sideplate_Outer_8x170x190_6061.step', None),
]


def _dims(body):
    b = body.boundingBox
    return (b.maxPoint.x - b.minPoint.x, b.maxPoint.y - b.minPoint.y, b.maxPoint.z - b.minPoint.z), b.minPoint


def _edge_hole_faces(body, dia_mm):
    """Cylindrical x-axis faces of the edge holes and their flat bottoms."""
    r = dia_mm / 20.0
    out = []
    for f in body.faces:
        g = f.geometry
        if g.surfaceType != adsk.core.SurfaceTypes.CylinderSurfaceType:
            continue
        c = adsk.core.Cylinder.cast(g)
        if abs(abs(c.axis.x) - 1) > 1e-6 or abs(c.radius - r) > 1e-5:
            continue
        out.append(f)
        for e in f.edges:
            for nf in e.faces:
                if nf != f and nf.geometry.surfaceType == adsk.core.SurfaceTypes.PlaneSurfaceType \
                        and abs(nf.area - math.pi * r * r) < 1e-4 and nf not in out:
                    out.append(nf)
    return out


def _count_edge_cyl(body, dia_mm):
    r = dia_mm / 20.0
    n = 0
    for f in body.faces:
        g = f.geometry
        if g.surfaceType == adsk.core.SurfaceTypes.CylinderSurfaceType:
            c = adsk.core.Cylinder.cast(g)
            if abs(abs(c.axis.x) - 1) < 1e-6 and abs(c.radius - r) < 1e-5:
                n += 1
    return n


def run(_context):
    app = adsk.core.Application.get()
    src_doc = app.activeDocument
    if src_doc.name != 'Type_0_v6':
        raise RuntimeError('active document is %s, not Type_0_v6' % src_doc.name)
    src = adsk.fusion.Design.cast(src_doc.products.itemByProductType('DesignProductType'))
    occs = {o.name.rsplit(':', 1)[0]: o for o in src.rootComponent.allOccurrences
            if o.fullPathName.startswith(ROLLERS)}
    tbm = adsk.fusion.TemporaryBRepManager.get()
    try:
        _export_all(app, occs, tbm)
    finally:
        src_doc.activate()
    print('active:', app.activeDocument.name, 'modified:', app.activeDocument.isModified)


def _export_all(app, occs, tbm):
    for occ_name, fname, edge in PARTS:
        occ = occs[occ_name]
        bodies = [b for b in occ.bRepBodies if b.isVisible and b.isSolid]
        if len(bodies) != 1:
            raise RuntimeError('%s: %d visible solids' % (occ_name, len(bodies)))
        live = bodies[0]
        live_dims, live_min = _dims(live)
        tmp = tbm.copy(live)  # proxy -> world-frame copy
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
            if edge:
                dia, depth, n = edge
                faces = _edge_hole_faces(body, dia)
                if len(faces) != 2 * n:
                    raise RuntimeError('%s: found %d edge-hole faces, want %d' % (occ_name, len(faces), 2 * n))
                coll = adsk.core.ObjectCollection.create()
                for f in faces:
                    coll.add(f)
                root.features.deleteFaceFeatures.add(coll)
                body = root.bRepBodies.item(0)
                want = n * math.pi * (dia / 20.0) ** 2 * (depth / 10.0)
                if abs((body.volume - v0) - want) > 0.01:
                    raise RuntimeError('%s: volume +%.4f, want +%.4f' % (occ_name, body.volume - v0, want))
                if _count_edge_cyl(body, dia):
                    raise RuntimeError('%s: edge-hole cylinders left' % occ_name)
            if root.bRepBodies.count != 1 or body.lumps.count != 1 or not body.isSolid:
                raise RuntimeError('%s: not one solid' % occ_name)
            dims, mn = _dims(body)
            if max(abs(a - b) for a, b in zip(dims, live_dims)) > 1e-5 or \
                    max(abs(mn.x), abs(mn.y), abs(mn.z)) > 1e-5:
                raise RuntimeError('%s: bbox/origin changed %s %s' % (occ_name, dims, (mn.x, mn.y, mn.z)))
            com = body.physicalProperties.centerOfMass
            em = des.exportManager
            if not em.execute(em.createSTEPExportOptions(OUT + fname, root)):
                raise RuntimeError('%s: STEP export failed' % fname)
            with open(OUT + fname) as fh:
                txt = fh.read()
            if txt.count('MANIFOLD_SOLID_BREP') != 1:
                raise RuntimeError('%s: STEP is not 1 solid' % fname)
            print('%s  %s mm  vol %.3f cm3 (live %.3f)  com %.2f %.2f %.2f mm  faces %d' % (
                fname, ' x '.join('%.2f' % (d * 10) for d in dims), body.volume, v0,
                com.x * 10, com.y * 10, com.z * 10, body.faces.count))
        finally:
            doc.close(False)
