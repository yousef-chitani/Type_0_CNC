"""Side bellows 265 tall, folds 15 deep inwards (D-447, 12 Dec 2026). Run inside Fusion AFTER exec of
v6_atc_change_check.py. run() replaces the 4 bellows: run once, do not run again. check() is read-only.
"""
import math
LOW, TOP, OUTER, DEEP, SKIN = 270, 535, 325, 15, 2
ENDS = {'Front': (-80, 547, 32), 'Rear': (676.5, 790, 10)}      # Y from, to, fold faces as before (gantry at home)


def enclosure(root):
    return next(o for o in root.allOccurrences if o.component.name.startswith('V6 Enclosure Panels & Bellows'))


def pleats(s, y0, y1, n):
    """Zigzag of n flat panels between X OUTER and OUTER - DEEP on side s (-1 left, 1 right), trimmed to its envelope."""
    tb, p, v = adsk.fusion.TemporaryBRepManager.get(), adsk.core.Point3D.create, adsk.core.Vector3D.create
    t = adsk.fusion.BooleanTypes
    far, near, step, body = s * (OUTER - SKIN / 2), s * (OUTER - DEEP + SKIN / 2), (y1 - y0) / n, None
    for i in range(n):
        a, b = (far, near) if i % 2 == 0 else (near, far)
        ya = y0 + i * step
        dx, dy = b - a, step
        L = math.hypot(dx, dy)
        along, across = v(dx / L, dy / L, 0), v(-dy / L, dx / L, 0)
        c = tb.createBox(adsk.core.OrientedBoundingBox3D.create(
            p((a + b) / 20, (ya + step / 2) / 10, (LOW + TOP) / 20), along, across, (L + 2 * SKIN) / 10, SKIN / 10, (TOP - LOW) / 10))
        if body:
            tb.booleanOperation(body, c, t.UnionBooleanType)
        else:
            body = c
    x = sorted((s * OUTER, s * (OUTER - DEEP)))
    tb.booleanOperation(body, box(x[0], x[1], y0, y1, LOW, TOP), t.IntersectionBooleanType)
    return body


def check(root):
    """The modelled bellows against every other visible body, gantry at home."""
    rest = bodies(root, lambda p, n: 'Accordion' not in n)
    good = True
    for p, b in bodies(root, lambda p, n: 'Accordion' in n):
        q = b.boundingBox
        size = ' '.join('%.1f..%.1f' % (getattr(q.minPoint, k) * 10, getattr(q.maxPoint, k) * 10) for k in 'xyz')
        hits = {(r.split('+')[-1][:34], c.name[:24]): round(overlap(b, c), 1) for r, c in rest}
        hits = {k: h for k, h in hits.items() if h > 0.01}
        good &= report(not hits, '%s, %s, %d lump: %s' % (b.name, size, b.lumps.count, hits or 'clear'))
    return good


def run(_context):
    des = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)
    comp = enclosure(des.rootComponent).component
    names = ['Accordion Bellows %s %s' % (side, end) for side in ('Left', 'Right') for end in ENDS]
    old = [comp.bRepBodies.itemByName(n) for n in names]
    assert all(old) and all(abs(b.boundingBox.maxPoint.z - 52) < 1e-3 for b in old), 'already changed'
    new = [pleats(s, *ENDS[end]) for s in (-1, 1) for end in ENDS]
    assert all(b.lumps.count == 1 for b in new)
    look = [(b.appearance, b.material, b.isLightBulbOn) for b in old]
    bf = comp.features.baseFeatures.add()
    bf.startEdit()
    for b in new:
        comp.bRepBodies.add(b, bf)
    bf.finishEdit()
    bf.name = 'D-447 bellows 265 tall, folds 15'
    for b in old:
        comp.features.removeFeatures.add(b)
    for i, n in enumerate(names):
        b = bf.bodies.item(i)
        b.name = n
        b.appearance, b.material, b.isLightBulbOn = look[i]
    tl = des.timeline
    print(tl.count, 'items, not healthy:', sum(tl.item(i).healthState != 0 for i in range(tl.count)))
    check(des.rootComponent)
