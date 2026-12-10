"""Port the V6 Mod X-Roller into Type_0_v6 (task 35 step 4; D-429..D-431).

Run through fusion_mcp_execute (NOT read-only) with Type_0_v6_Mod_X_Roller active: exec this
file, then call run('') (dry run: lists what it would hide, changes nothing) or run('go').
  1. Copies the bodies of `V6 Mod X-Roller (6061-T6)` (5 plates) and `Mod X-Roller Fasteners`
     (34 SHCS) from Type_0_v6_Mod_X_Roller (same world frame as Type_0_v6).
  2. In Type_0_v6: makes those two top-level components (re-running replaces only them), sets
     Aluminum 6061 on the plates, and imports the printed lid STEP
     (cad/v6/print/ModXRoller_Lid.step, world mm) as `Mod X-Roller Lid (PETG, D-431)`.
  3. Hides (lightbulb off, NEVER deletes) the replaced PrintNC parts: every leaf occurrence that
     v6_mod_x_roller_import.py put in `Old PrintNC X roller (to replace)`, except the kept ones
     (KEEP: M12 bottom, bottom-block and bottom roller screws, sensor/chain M6x12, chain M5x20), and the dropped
     tram bar + its 2 screws (D-430).
Gates (raise): every copy's centre of mass within 0.01 mm and volume within 0.1 % of its source;
the lid lands at X -317.5..-152.5, Z 534..542; timeline healthy. Never saves.
"""
import adsk.core, adsk.fusion

REPO = 'D:/Repos/Type_0_CNC/'
SRC_DOC = 'Type_0_v6_Mod_X_Roller'
DST_DOC = 'Type_0_v6'
COMPS = ['V6 Mod X-Roller (6061-T6)', 'Mod X-Roller Fasteners']
LID_COMP = 'Mod X-Roller Lid (PETG, D-431)'
LID_STEP = REPO + 'cad/v6/print/ModXRoller_Lid.step'
# full occurrence names: 'M6x12 (1):1' = bottom-block screws (kept), 'M6x12 (1):2' = the 16 top-block
# screws through the old tube (replaced by the 8 M6x25)
KEEP = ['M12_XRoller_Bottom_150x125x47_3mm_304SS:1', 'M6x12 (1):1', 'M6x12 Bottom Roller (1):1',
        'M6x12 (11):1', 'M5x20 (7):1']
HIDE_EXTRA = ['2Z ZPlate Tram Bar', 'M6x20 ZPlate Tram Bar (1)']


def _sig(b):
    p = b.getPhysicalProperties(adsk.fusion.CalculationAccuracy.HighCalculationAccuracy)
    c = p.centerOfMass
    return (c.x, c.y, c.z), p.volume


def _leaf(occ):
    return occ.name.rsplit(':', 1)[0]


def _old_occurrences(root, imp):
    out = []
    for occ in root.allOccurrences:
        if occ.bRepBodies.count == 0:
            continue
        g = imp['_group_of'](occ.fullPathName)
        if (g == imp['G_OLD'] and occ.name not in KEEP) or _leaf(occ) in HIDE_EXTRA:
            out.append(occ)
    return out


def run(context):
    go = context == 'go'
    app = adsk.core.Application.get()
    src_doc = app.activeDocument
    if src_doc.name != SRC_DOC:
        raise RuntimeError('active document is %s, want %s' % (src_doc.name, SRC_DOC))
    dst_doc = [d for d in app.documents if d.name == DST_DOC]
    if len(dst_doc) != 1:
        raise RuntimeError('%s is not open' % DST_DOC)
    dst_doc = dst_doc[0]
    src = adsk.fusion.Design.cast(src_doc.products.itemByProductType('DesignProductType'))
    tbm = adsk.fusion.TemporaryBRepManager.get()
    imp = {'__name__': 'imp'}
    exec(open(REPO + 'tools/fusion/v6_mod_x_roller_import.py', encoding='utf-8').read(), imp)

    # 1. copy from the Mod X design
    copies = {}
    for cname in COMPS:
        occ = [o for o in src.rootComponent.occurrences if o.component.name == cname]
        if len(occ) != 1:
            raise RuntimeError('%s: %d occurrences in %s' % (cname, len(occ), SRC_DOC))
        copies[cname] = [(b.name, tbm.copy(b), _sig(b)) for b in occ[0].bRepBodies]
    print('copied:', {k: len(v) for k, v in copies.items()})

    dst_doc.activate()
    try:
        des = adsk.fusion.Design.cast(dst_doc.products.itemByProductType('DesignProductType'))
        root = des.rootComponent
        old = _old_occurrences(root, imp)
        print('to hide (%d):' % len(old))
        for o in old:
            print('  ', o.fullPathName, 'on' if o.isLightBulbOn else 'already off',
                  '%d bodies' % o.bRepBodies.count)
        if not go:
            print('dry run: nothing changed')
            return
        # 2. new components (replace only our own)
        for name in COMPS + [LID_COMP]:
            for o in [o for o in root.occurrences if o.component.name == name]:
                o.deleteMe()
        for cname in COMPS:
            occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
            comp = occ.component
            comp.name = cname
            bf = comp.features.baseFeatures.add()
            bf.startEdit()
            for name, tmp, _ in copies[cname]:
                comp.bRepBodies.add(tmp, bf)
            bf.finishEdit()
            # names set inside the edit do not hold in Type_0_v6: name them after, in order
            if comp.bRepBodies.count != len(copies[cname]):
                raise RuntimeError('%s: %d bodies, want %d' % (cname, comp.bRepBodies.count, len(copies[cname])))
            for i, (name, _, _) in enumerate(copies[cname]):
                comp.bRepBodies.item(i).name = name
            if cname == COMPS[0]:
                lib = app.materialLibraries.itemByName('Fusion Material Library')
                mat = lib.materials.itemByName('Aluminum 6061') if lib else None
                if mat:
                    comp.material = mat
            got = {b.name: b for b in comp.bRepBodies}
            worst = 0.0
            for name, _, (c0, v0) in copies[cname]:
                c1, v1 = _sig(got[name])
                d = max(abs(a - b) for a, b in zip(c0, c1)) * 10
                worst = max(worst, d)
                if d > 0.01 or abs(v1 - v0) > 1e-3 * v0:
                    raise RuntimeError('%s/%s: com off %.4f mm or volume %.4f vs %.4f' % (cname, name, d, v1, v0))
            print('%s: %d bodies, worst com %.5f mm' % (cname, len(got), worst))
        # lid
        occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
        occ.component.name = LID_COMP
        im = app.importManager
        opts = im.createSTEPImportOptions(LID_STEP)
        im.importToTarget(opts, occ.component)
        lb = [b for o in [occ] + list(occ.childOccurrences) for b in o.bRepBodies]
        if len(lb) != 1:
            raise RuntimeError('lid import: %d bodies' % len(lb))
        bb = lb[0].boundingBox
        lo = (bb.minPoint.x * 10, bb.minPoint.z * 10)
        hi = (bb.maxPoint.x * 10, bb.maxPoint.z * 10)
        if abs(lo[0] + 317.5) > 0.05 or abs(hi[0] + 152.5) > 0.05 or abs(lo[1] - 534) > 0.05 or abs(hi[1] - 542) > 0.05:
            raise RuntimeError('lid landed at X %.2f..%.2f Z %.2f..%.2f' % (lo[0], hi[0], lo[1], hi[1]))
        print('lid: X %.1f..%.1f Z %.1f..%.1f, %.1f cm3' % (lo[0], hi[0], lo[1], hi[1], lb[0].volume))
        # 3. hide the replaced parts
        for o in old:
            o.isLightBulbOn = False
        print('hidden: %d occurrences' % len(old))
        # Type_0_v6 already has 49 warnings and groups report Unknown: gate on errors only
        bad = [des.timeline.item(i).name for i in range(des.timeline.count)
               if des.timeline.item(i).healthState == adsk.fusion.FeatureHealthStates.ErrorFeatureHealthState]
        print('timeline errors:', bad)
        if bad:
            raise RuntimeError('timeline errors: %s' % bad)
    finally:
        print('active:', app.activeDocument.name)
