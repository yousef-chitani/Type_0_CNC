"""Read-only clash check of the 3 DFU1605 nuts in Type_0_v6 (P2 step 1a). Run through
fusion_mcp_execute with readOnly. Checks each nut's visible bodies against every visible body
whose box comes within 2 mm, at the current joint positions (drive the sliders in a separate,
non-read-only call). The ballscrew through the nut is listed but expected (screw in its nut).
"""
import adsk.core, adsk.fusion

NUTS = ('Y1 DFU1605 Nut', 'Y2 DFU1605 Nut', 'X DFU1605 Nut')


def near(a, b, tol=0.2):
    return (a.minPoint.x - tol < b.maxPoint.x and b.minPoint.x - tol < a.maxPoint.x and
            a.minPoint.y - tol < b.maxPoint.y and b.minPoint.y - tol < a.maxPoint.y and
            a.minPoint.z - tol < b.maxPoint.z and b.minPoint.z - tol < a.maxPoint.z)


def run(_context):
    d = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)
    root = d.rootComponent
    allb = []
    for o in root.allOccurrences:
        if not o.isVisible:
            continue
        for b in o.bRepBodies:
            if b.isVisible:
                allb.append((o, b))
    for b in root.bRepBodies:
        if b.isVisible:
            allb.append((None, b))
    for nut in NUTS:
        mine = [(o, b) for o, b in allb if o and o.component.name == nut]
        bb = mine[0][1].boundingBox
        for _, b in mine[1:]:
            bb.combine(b.boundingBox)
        others = [(o, b) for o, b in allb if not (o and o.component.name == nut) and near(bb, b.boundingBox)]
        col = adsk.core.ObjectCollection.create()
        for _, b in mine + others:
            col.add(b)
        res = d.analyzeInterference(d.createInterferenceInput(col))
        hits = []
        for r in res:
            n1 = r.entityOne.assemblyContext.component.name if r.entityOne.assemblyContext else 'root'
            n2 = r.entityTwo.assemblyContext.component.name if r.entityTwo.assemblyContext else 'root'
            if (n1 == nut) == (n2 == nut):
                continue  # only clashes that involve this nut
            other = n2 if n1 == nut else n1
            hits.append('%s (%.1f mm3)' % (other, r.interferenceBody.volume * 1000))
        print(nut, 'neighbours', len(others), 'clashes', len(hits), '; '.join(hits))
