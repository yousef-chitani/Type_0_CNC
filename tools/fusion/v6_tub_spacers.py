"""Splash tub spaced off the Y frame, top-cover side bolts lowered, splash extensions dropped (high-priority fixes
plan, Task 1 steps 3 and 4; D-433, D-441). Run ONCE inside Fusion on Type_0_v6 (writes; new features go at the end of
the timeline, the old ones are not edited). Then run check_gantry() in v6_atc_change_check.py. mm.
"""
import adsk.core, adsk.fusion

BT = adsk.fusion.BooleanTypes
PANEL, GAP = 5.0, 3.2            # foam PVC as bought (N02); 2 stacked M6 washers
OUT = 325.0 - GAP                # panel outer face 321.8
IN = OUT - PANEL                 # panel inner face 316.8 = cover flange outer face
SHIFT = 319.0 - IN               # cover, screws, sealing washers move inwards by this: 2.2
BOLT_Y, BOLT_Z = (510, 590, 670), 215      # cover side bolts: below the Y-roller sideplates (Z 230)
REAR_X, REAR_Z = (-250, -85, 85, 250), 251
BELLOWS_Z = 270                  # D-441


def tb():
    return adsk.fusion.TemporaryBRepManager.get()


def box(x0, x1, y0, y1, z0, z1):
    p, v = adsk.core.Point3D.create, adsk.core.Vector3D.create
    return tb().createBox(adsk.core.OrientedBoundingBox3D.create(
        p((x0 + x1) / 20, (y0 + y1) / 20, (z0 + z1) / 20), v(1, 0, 0), v(0, 1, 0),
        (x1 - x0) / 10, (y1 - y0) / 10, (z1 - z0) / 10))


def op(a, b, kind):
    assert tb().booleanOperation(a, b, kind)
    return a


def keep(a, *lims):
    return op(a, box(*lims), BT.IntersectionBooleanType)


def add(a, b):
    return op(a, b, BT.UnionBooleanType)


def drill(a, axis, u, v, d, lo, hi):
    """axis 'x': u = Y, v = Z; axis 'y': u = X, v = Z."""
    P = adsk.core.Point3D.create
    p, q = ((lo, u, v), (hi, u, v)) if axis == 'x' else ((u, lo, v), (u, hi, v))
    return op(a, tb().createCylinderOrCone(P(*[c / 10 for c in p]), d / 20, P(*[c / 10 for c in q]), d / 20),
              BT.DifferenceBooleanType)


def moved(b, dx=0, dy=0, dz=0):
    c = tb().copy(b)
    m = adsk.core.Matrix3D.create()
    m.translation = adsk.core.Vector3D.create(dx / 10, dy / 10, dz / 10)
    tb().transform(c, m)
    return c


def occ(root, text):
    o = [o for o in root.allOccurrences if text in o.name]
    assert len(o) == 1 and all(abs(a - b) < 1e-9 for a, b in zip(
        o[0].transform2.asArray(), adsk.core.Matrix3D.create().asArray())), (text, len(o))
    return o[0]


def swap(o, new, feature):
    """new: [(old body name, new name, transient body)]; takes the old bodies' look, light bulb and material."""
    comp = o.component
    look = {}
    for old in {n for n, _, _ in new}:
        b = comp.bRepBodies.itemByName(old)
        look[old] = (b.appearance, b.material, b.isLightBulbOn)
    bf = comp.features.baseFeatures.add()
    bf.startEdit()
    for _, _, t in new:
        comp.bRepBodies.add(t, bf)
    bf.finishEdit()
    bf.name = feature
    for old in look:
        comp.features.removeFeatures.add(comp.bRepBodies.itemByName(old))
    assert bf.bodies.count == len(new)
    for i, (old, name, _) in enumerate(new):
        b = bf.bodies.item(i)
        b.name = name
        b.appearance, b.material, b.isLightBulbOn = look[old][0], look[old][1], look[old][2]


def make(root):
    """All new bodies: {occurrence text: (feature name, [(old name, new name, body)])}."""
    out = {}
    tub = occ(root, 'Splash Shields (4-sided').component.bRepBodies
    rows = []
    for side, s in (('Left', -1), ('Right', 1)):
        n = side + ' Y Splash Shield 6mm PC'
        b = moved(tub.itemByName(n), dx=-s * GAP)
        x = sorted((s * IN, s * OUT))
        b = keep(b, x[0], x[1], -10, 720, 100, 280)
        for y in BOLT_Y:
            drill(b, 'x', y, BOLT_Z, 5.5, s * 300, s * 340)
        rows.append((n, side + ' Y Splash Shield 5mm PVC', b))
    n = 'Front Splash Wall 6mm PC (Z122..190)'
    rows.append((n, 'Front Splash Wall 5mm PVC (Z122..190)', keep(tb().copy(tub.itemByName(n)), -IN, IN, 0, PANEL, 100, 200)))
    n = 'Rear Splash Wall 6mm PC'
    b = keep(tb().copy(tub.itemByName(n)), -IN, IN, 710 - PANEL, 710, 100, 280)
    for x in REAR_X:
        drill(b, 'y', x, REAR_Z, 5.5, 690, 720)
    rows.append((n, 'Rear Splash Wall 5mm PVC', b))
    out['Splash Shields (4-sided'] = ('D-433 tub 5 mm, 3.2 off the frame', rows)

    old = occ(root, 'ATC Fixed Top Cover').component.bRepBodies.itemByName('Body1')
    c = keep(tb().copy(old), -300, 300, 400, 800, 200, 300)          # narrower by moving both ends in
    for s in (-1, 1):
        x = sorted((s * 300, s * 330))
        c = add(c, moved(keep(tb().copy(old), x[0], x[1], 400, 800, 200, 300), dx=-s * SHIFT))
    rear = moved(keep(tb().copy(c), -330, 330, 680, 800, 200, 300), dy=SHIFT)     # rear flange follows the 5 mm wall
    c = add(keep(c, -330, 330, 400, 685, 200, 300), rear)
    for s in (-1, 1):
        x = sorted((s * IN, s * (IN - 2)))
        c = add(c, box(x[0], x[1], 485, 698, BOLT_Z - 8, 258))       # flange down to Z 207; fills the old holes
        for y in BOLT_Y:
            drill(c, 'x', y, BOLT_Z, 5.5, s * 300, s * 340)
    out['ATC Fixed Top Cover'] = ('D-433 cover 633.6 wide, side bolts Z 215', [('Body1', 'Body1', c)])

    cur = occ(root, 'ATC Compliant Curtain Door').component.bRepBodies       # 628 wide touches the cover's bends by 0.2
    out['ATC Compliant Curtain Door'] = ('D-433 curtain 627 wide', [
        (n, n, keep(tb().copy(cur.itemByName(n)), -313.5, 313.5, 400, 600, 100, 300))
        for n in ('Body1', 'Body2', 'Body3', 'Body4')])

    m6 = occ(root, 'Y Splash Shields (8x M6x20').component.bRepBodies
    rows, k = [], 1
    for i in range(1, 9):
        s = -1 if i <= 4 else 1
        for n in ('M6_Washer_%d' % i, 'M6x20_%d' % i):
            rows.append((n, n, moved(m6.itemByName(n), dx=-s * SHIFT)))
        for d in (4.4, 6.0):                                         # spacers fill 321.8 to 325
            rows.append(('M6_Washer_%d' % i, 'M6_Spacer_%d' % k, moved(m6.itemByName('M6_Washer_%d' % i), dx=s * d)))
            k += 1
    out['Y Splash Shields (8x M6x20'] = ('D-433 spacers', rows)

    m5 = occ(root, 'ATC Top Cover (10x').component.bRepBodies
    rows = []
    for i in range(1, 11):
        s = -1 if i <= 7 else 1
        for n, d in (('M5_Washer_%d', SHIFT), ('M5x16_%d', SHIFT), ('M5_Nyloc_%d', GAP)):
            b = m5.itemByName(n % i)
            rows.append((n % i, n % i, moved(b, dy=d if d == SHIFT else 1.2) if i <= 4 else
                         moved(b, dx=-s * d, dz=BOLT_Z - 251)))
    out['ATC Top Cover (10x'] = ('D-433 cover bolts', rows)

    enc = occ(root, 'V6 Enclosure Panels & Bellows').component.bRepBodies
    rows = []
    for side in ('Left', 'Right'):
        for end in ('Front', 'Rear'):
            n = 'Accordion Bellows %s %s' % (side, end)
            q = enc.itemByName(n).boundingBox
            lim = [v * 10 for v in (q.minPoint.x, q.maxPoint.x, q.minPoint.y, q.maxPoint.y)]
            rows.append((n, n, add(tb().copy(enc.itemByName(n)), box(*lim, BELLOWS_Z, 306))))
            n = 'Lower %s Cheek %s' % (end, side)
            rows.append((n, n, keep(tb().copy(enc.itemByName(n)), -330, 330, -90, 800, 70, BELLOWS_Z) if end == 'Front'
                         else keep(tb().copy(enc.itemByName(n)), -330, 330, 710, 800, 70, BELLOWS_Z)))
    out['V6 Enclosure Panels & Bellows'] = ('D-441 bellows from Z 270', rows)
    return out


def run(_context):
    des = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)
    root = des.rootComponent
    sets = make(root)
    for text, (feature, rows) in sets.items():
        swap(occ(root, text), rows, feature)
    enc = occ(root, 'V6 Enclosure Panels & Bellows').component
    for side in ('Left', 'Right'):
        enc.features.removeFeatures.add(enc.bRepBodies.itemByName('Splash Extension %s (Z270..305)' % side))
    tl = des.timeline
    print(tl.count, 'items, not healthy:', sum(tl.item(i).healthState != 0 for i in range(tl.count)))
