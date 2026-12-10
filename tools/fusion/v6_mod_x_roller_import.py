"""Make a new design for a plate-built X roller (like the V6 Mod Y-Rollers, D-425) with the
real Type_0_v6 geometry around it, in world coordinates (same frame as Type_0_v6).

Run through fusion_mcp_execute (NOT read-only) with Type_0_v6 active. Type_0_v6 is only read
(visible bodies are copied with TemporaryBRepManager; a proxy copy is world-frame); the new
document is left open, UNSAVED (the owner saves it). Never touches Type_0_v6_Mod_Y_Roller.

New document `Type_0_v6_Mod_X_Roller`, components:
  Reference (Type_0_v6)
    Gantry & X drive (fixed)      XGantry tube, X rails, ballscrew, BF12 + riser, coupler,
                                  X motor + HM12-60 + riser, endcaps, trigger mount, chain support,
                                  gantry fasteners
    Travel limits (fixed)         both Mod Y-Rollers (plates + 98 SHCS), ATC covers (top cover = floor)
    Carried by X roller           4 X HGW20CC (+ grease fittings), X DFU1605 nut, X sensor + mount,
                                  X chain travel end, whole Z axis (plate, rails, blocks, screw,
                                  motor, nut block, tram, spindle clamp, spindle), KSS coolant ring
  Old PrintNC X roller (to replace)   hidden: XRollers tube + shim, M12 bottom, X 1610 nut/fill
                                  plates, XRoller fasteners, 2Z roller screws
One component per source occurrence (its visible solid bodies). Gates: every copy's centre of
mass within 0.01 mm and volume within 0.1 % (Fusion volume estimate) of its source body; Type_0_v6 still unmodified.
"""
import adsk.core, adsk.fusion

DOC_NAME = 'Type_0_v6_Mod_X_Roller'
REF = 'Reference (Type_0_v6)'
G_FIXED = 'Gantry & X drive (fixed)'
G_LIMIT = 'Travel limits (fixed)'
G_CARRY = 'Carried by X roller'
G_OLD = 'Old PrintNC X roller (to replace)'

# (group, fullPathName prefix, 'own' = that occurrence's bodies only | 'tree' = it and below)
SPECS = [
    (G_FIXED, 'PrintNC Structure:1+XGantry:1', 'own'),
    (G_FIXED, 'Hardware:1+XAxis Hardware:1+X HGR20:', 'tree'),
    (G_FIXED, 'Hardware:1+XAxis Hardware:1+X 1610 Ballscrew Set:1+X 1610 Ballscrew:1', 'tree'),
    (G_FIXED, 'Hardware:1+XAxis Hardware:1+X 1610 Ballscrew Set:1+X BF12:1', 'tree'),
    (G_FIXED, 'Hardware:1+XAxis Hardware:1+X 1610 Ballscrew Set:1+X D30L40', 'tree'),
    (G_FIXED, 'Printed-Milled Parts:1+XAxis Printed-Milled Parts:1+X 1610 BFBKHM12:1+X BF12 Riser:1', 'tree'),
    (G_FIXED, 'V6 X Motor & HM12-60:1', 'tree'),
    (G_FIXED, 'Printed-Milled Parts:1+Frame Endcaps:1+XGantry Endcap:1', 'tree'),
    (G_FIXED, 'Printed-Milled Parts:1+Sensor Mounts:1+XGantry Trigger Mount:1', 'tree'),
    (G_FIXED, 'Printed-Milled Parts:1+Cable Chain Supports:1+XAxis Chain Support:1', 'tree'),
    (G_FIXED, 'Fasteners:1+XGantryFasteners:1', 'tree'),
    (G_FIXED, 'V6 Fasteners (Modeled):1+X ', 'tree'),
    (G_LIMIT, 'V6 Mod Y-Rollers (Y1 & Y2, 6061-T6):1', 'tree'),
    (G_LIMIT, 'V6 Cast Base & ATC:1+ATC Assembly (14-Tool Sliding):1+ATC Covers', 'tree'),
    (G_CARRY, 'Hardware:1+XAxis Hardware:1+X HGW20CC', 'tree'),
    (G_CARRY, 'Hardware:1+XAxis Hardware:1+X 1610 Ballscrew Set:1+X SFU1610 Nut:1', 'tree'),
    (G_CARRY, 'Hardware:1+XAxis Hardware:1+X 1610 Ballscrew Set:1+M6-1.0 90 Grease Fitting', 'tree'),
    (G_CARRY, 'Hardware:1+XAxis Hardware:1+X M8 NPN-NC Inductive Sensor:1', 'tree'),
    (G_CARRY, 'Printed-Milled Parts:1+Sensor Mounts:1+XRoller Sensor Mount:1', 'tree'),
    (G_CARRY, 'Printed-Milled Parts:1+Cable Chain Supports:1+XAxis Chain Travel End Support:1', 'tree'),
    (G_CARRY, 'Zaxis Dual Carriage HGH15CA:1', 'tree'),
    (G_CARRY, 'Hardware:1+ZAxis Hardware:1', 'tree'),
    (G_CARRY, 'Fasteners:1+ZAxis Fasteners:1', 'tree'),
    (G_CARRY, 'V6 KSS 80mm Coolant Ring (D-400):1', 'tree'),
    (G_OLD, 'PrintNC Structure:1+XGantry:1+XRollers:1', 'tree'),
    (G_OLD, 'PrintNC Structure:1+XGantry:1+M12_XRoller_Bottom', 'tree'),
    (G_OLD, 'Printed-Milled Parts:1+XAxis Printed-Milled Parts:1+X 1610 BFBKHM12:1+X 1610 Roller Plates:1', 'tree'),
    (G_OLD, 'Fasteners:1+XRoller Fasteners:1', 'tree'),
]
# 2Z screws into the old roller go to G_OLD, not G_CARRY
OLD_SCREWS = ('M6x12 Bottom Roller', 'M6x20 Top Roller')


def _group_of(path):
    if any(s in path for s in OLD_SCREWS):
        return G_OLD
    best = None
    for g, pre, mode in SPECS:
        if mode == 'own' and path != pre:
            continue
        if mode == 'tree' and not path.startswith(pre):
            continue
        if best is None or len(pre) > len(best[1]):
            best = (g, pre)
    return best[0] if best else None


def _sig(b):
    """Centre of mass (cm) and volume (cm3). Bounding boxes are not tight on rotated curved
    bodies (a grease fitting's box differed by 1.7 mm), so they cannot gate placement."""
    p = b.getPhysicalProperties(adsk.fusion.CalculationAccuracy.HighCalculationAccuracy)
    c = p.centerOfMass
    return (c.x, c.y, c.z), p.volume


def _new_comp(parent, name):
    occ = parent.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    occ.component.name = name
    return occ


def run(_context):
    app = adsk.core.Application.get()
    src_doc = app.activeDocument
    if src_doc.name != 'Type_0_v6':
        raise RuntimeError('active document is %s, not Type_0_v6' % src_doc.name)
    if any(d.name == DOC_NAME for d in app.documents):
        raise RuntimeError('%s is already open: close it first' % DOC_NAME)
    src = adsk.fusion.Design.cast(src_doc.products.itemByProductType('DesignProductType'))
    tbm = adsk.fusion.TemporaryBRepManager.get()

    # 1. copy while Type_0_v6 is active: [(group, occ name, [(body name, tmp, src bbox)])]
    items = []
    for occ in src.rootComponent.allOccurrences:
        g = _group_of(occ.fullPathName)
        if g is None:
            continue
        bodies = [(b.name, tbm.copy(b), _sig(b)) for b in occ.bRepBodies if b.isVisible and b.isSolid]
        if bodies:
            items.append((g, occ.name.rsplit(':', 1)[0], bodies))
    if not items:
        raise RuntimeError('nothing matched')

    # 2. new document (closed unsaved again if any gate fails)
    doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    try:
        _build(app, src_doc, doc, items)
    except Exception:
        doc.close(False)
        src_doc.activate()
        raise


def _build(app, src_doc, doc, items):
    doc.name = DOC_NAME
    des =adsk.fusion.Design.cast(doc.products.itemByProductType('DesignProductType'))
    des.fusionUnitsManager.distanceDisplayUnits = adsk.fusion.DistanceUnits.MillimeterDistanceUnits
    root = des.rootComponent
    ref = _new_comp(root, REF)
    groups = {g: _new_comp(ref.component, g) for g in (G_FIXED, G_LIMIT, G_CARRY)}
    groups[G_OLD] = _new_comp(root, G_OLD)

    worst, n_bodies, counts = 0.0, 0, {}
    for g, oname, bodies in items:
        comp = _new_comp(groups[g].component, oname).component
        bf = comp.features.baseFeatures.add()
        bf.startEdit()
        for bname, tmp, _ in bodies:
            comp.bRepBodies.add(tmp, bf)
        bf.finishEdit()
        if comp.bRepBodies.count != len(bodies):
            raise RuntimeError('%s: %d bodies, want %d' % (oname, comp.bRepBodies.count, len(bodies)))
        for i, (bname, _, (scom, svol)) in enumerate(bodies):
            nb = comp.bRepBodies.item(i)
            nb.name = bname
            com, vol = _sig(nb)
            d = max(abs(a - b) for a, b in zip(com, scom)) * 10.0
            worst = max(worst, d)
            if d > 0.01 or abs(vol - svol) > 1e-3 * max(svol, 1e-3):
                raise RuntimeError('%s/%s moved %.4f mm, vol %.5f vs %.5f cm3' % (oname, bname, d, vol, svol))
        n_bodies += len(bodies)
        counts[g] = counts.get(g, 0) + len(bodies)
    groups[G_OLD].isLightBulbOn = False

    print('%s: %d components, %d bodies, worst COM error %.5f mm' % (DOC_NAME, len(items), n_bodies, worst))
    for g in (G_FIXED, G_LIMIT, G_CARRY, G_OLD):
        print('  %-36s %4d bodies' % (g, counts.get(g, 0)))
    print('source %s modified: %s' % (src_doc.name, src_doc.isModified))
    print('active: %s (unsaved)' % app.activeDocument.name)
