"""15 mm steel Z plate in Type_0_v6 (D-457, 14 Dec 2026). Run inside Fusion after exec of this file, one step per
call: both links suppressed, shift(movers(), -FWD) and a snapshot, plate(), sensor(), relink(). RUN ONCE (done 14 Dec).
The plate's back stays; its front and everything on it comes 3 mm forward (-Y). compare() checks every body.
"""
import json
import adsk.core, adsk.fusion

FWD = 3.0                        # mm forward
Z = 'Zaxis Dual Carriage HGH15CA:1'
F = Z + '+2Z Fasteners:1'
HW = 'Hardware:1+ZAxis Hardware:1'
PM = 'Printed-Milled Parts:1+ZAxis Printed-Milled Parts:1'
ZF = 'Fasteners:1+ZAxis Fasteners:1'
PLATE = Z + '+2Z 350mm ZPlate:1'
STAY = {Z + '+2Z 350mm ZPlate:1', Z + '+2Z ZPlate Tram Bar:1', F, F + '+M6x12 Bottom Roller (1):1',
        F + '+M6x20 Top Roller (1):1', F + '+M6x20 ZPlate Tram Bar (1):1'}
EXTRA = [HW + '+Z 1204 Ballscrew Set:1+' + n for n in (
            'Z D25L30 8-8mm Coupler:1', 'Z 1204 Ballscrew:1', 'Z BK10:1', 'Z HM10-57:1')]
EXTRA += [HW + '+Z NEMA23 Stepper :1', PM + '+HM10 Toolhead Adapter:1', PM + '+ZAxis Nema24 Stepper Mount:1',
          ZF + '+M6x50 (3):1', ZF + '+M6x30 (2):1', ZF + '+M4x16 (2):1', ZF + '+M4x8 Pan Head:1',
          'V6 KSS 80mm Coolant Ring (D-400):1', 'V6 Fasteners (Modeled):1+KSS Coolant Ring Clamp (1x M5x25 SHCS + Nut):1']


def design():
    return adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)


def occ(path):
    return next(o for o in design().rootComponent.allOccurrences if o.fullPathName == path)


def movers():
    """Occurrences to move: never a parent together with its child."""
    out = []
    for o in design().rootComponent.allOccurrences:
        p = o.fullPathName
        n = p.count('+')
        if p in EXTRA or (p not in STAY and ((p.startswith(Z + '+') and n == 1) or (p.startswith(F + '+') and n == 2))):
            out.append(o)
    return out


def unhealthy():
    t = design().timeline
    return sum(1 for i in range(t.count) if t.item(i).healthState != 0)


def table():
    r = design().rootComponent
    out = {}
    for o in [None] + list(r.allOccurrences):
        for i, b in enumerate((o or r).bRepBodies):
            q = b.boundingBox
            out['%s|%d|%s' % (o.fullPathName if o else '', i, b.name)] = [
                round(v * 10, 4) for v in q.minPoint.asArray() + q.maxPoint.asArray()] + [round(b.volume * 1000, 2)]
    return out


def compare(before_json):
    """Each body against the saved table: unchanged, exactly FWD forward, or other (printed)."""
    a, b = json.load(open(before_json, encoding='utf-8')), table()
    same, fwd, other = 0, [], []
    for k in sorted(set(a) | set(b)):
        if k not in a or k not in b:
            other.append((k, 'new' if k in b else 'gone'))
            continue
        d = [y - x for x, y in zip(a[k], b[k])]
        if max(map(abs, d[:6])) < 0.002:
            same += 1
        elif max(abs(d[0]), abs(d[2]), abs(d[3]), abs(d[5]), abs(d[1] + FWD), abs(d[4] + FWD)) < 0.002:
            fwd.append(k)
        else:
            other.append((k, [round(v, 3) for v in d]))
    print('unchanged %d, forward %d, other %d, unhealthy %d' % (same, len(fwd), len(other), unhealthy()))
    for k, v in other[:25]:
        print('  ', k[-90:], v)
    return fwd


def link(name):
    d = design()
    for c in d.allComponents:
        for col in (c.rigidGroups, c.asBuiltJoints):
            j = col.itemByName(name)
            if j:
                return j


def shift(occs, dy):
    ts = []
    for o in occs:
        m = o.transform2
        t = m.translation
        t.y += dy / 10
        m.translation = t
        ts.append(m)
    return design().rootComponent.transformOccurrences(occs, ts, True)


def plate():
    """Join a new front on to the plate: its front 2 mm (chamfers, countersink) moved FWD forward, and a copy of the
    straight section behind that to fill the gap. Counterbores get deeper, chamfers keep their size.
    (A move of the faces fails through the API: 'featVec.size() > 0'.)"""
    tb = adsk.fusion.TemporaryBRepManager.get()
    p, v = adsk.core.Point3D.create, adsk.core.Vector3D.create
    o = occ(PLATE)
    old = o.bRepBodies.item(0)
    q = old.boundingBox
    y0 = q.minPoint.y

    def slab(a, b):                  # mm behind the front, as it will sit after the move
        c = tb.copy(old)
        mid = p((q.minPoint.x + q.maxPoint.x) / 2, y0 + (a + b) / 20, (q.minPoint.z + q.maxPoint.z) / 2)
        box = tb.createBox(adsk.core.OrientedBoundingBox3D.create(mid, v(1, 0, 0), v(0, 1, 0), 30, (b - a) / 10, 60))
        tb.booleanOperation(c, box, adsk.fusion.BooleanTypes.IntersectionBooleanType)
        m = adsk.core.Matrix3D.create()
        m.translation = v(0, -FWD / 10, 0)
        tb.transform(c, m)
        return c
    new = slab(0, 2)
    tb.booleanOperation(new, slab(2, 2 + FWD), adsk.fusion.BooleanTypes.UnionBooleanType)
    inv = o.transform2
    inv.invert()
    tb.transform(new, inv)
    comp = o.component
    base = comp.features.baseFeatures.add()
    base.name = 'D-457 steel plate front, 3 thicker'
    base.startEdit()
    comp.bRepBodies.add(new, base)
    base.finishEdit()
    tools = adsk.core.ObjectCollection.create()
    tools.add(next(b for b in comp.bRepBodies if b.name != old.name))
    cf = comp.features.combineFeatures
    ci = cf.createInput(old.nativeObject, tools)
    ci.operation = adsk.fusion.FeatureOperations.JoinFeatureOperation
    cf.add(ci).name = 'D-457 plate 15 thick'
    b = comp.bRepBodies.item(0)
    lib = adsk.core.Application.get().materialLibraries
    b.material = next(m for m in (x.materials.itemByName(n) for x in lib for n in ('Steel, Mild', 'Steel')) if m)
    print(b.material.name, comp.bRepBodies.count, 'body, faces', b.faces.count, 'volume %.2f' % (b.volume * 1000))


def sensor():
    """Sensor body 2 forward in its mount, not 3: as drawn before, its tip stood 0.3 inside the ball nut."""
    o = occ(HW + '+Z M8 NPN-NC Inductive Sensor:1')
    c = adsk.core.ObjectCollection.create()
    c.add(next(b for b in o.bRepBodies if b.name == 'Body3').nativeObject)
    v = adsk.core.Vector3D.create(0, -0.2, 0)      # world axes: Fusion does not turn it into the part's own
    m = adsk.core.Matrix3D.create()
    m.translation = v
    mf = o.component.features.moveFeatures
    i = mf.createInput2(c)
    i.defineAsFreeMove(m)
    mf.add(i).name = 'D-457 Z sensor 2 forward'


def relink():
    """The two links that held the Z parts to the plate, made again at the new place: same names, members, travel."""
    r = design().rootComponent
    g = link('V6_XCarriage_And_ZPlate')
    members = adsk.core.ObjectCollection.create()
    for o in g.occurrences:
        members.add(o)
    g.deleteMe()
    link('V6_Z_Axis_Slider').deleteMe()
    r.rigidGroups.add(members, False).name = 'V6_XCarriage_And_ZPlate'
    tram, pl = occ(Z + '+2Z Tram Plate:1'), occ(PLATE)
    top = max((f for f in tram.bRepBodies.item(0).faces if f.geometry.objectType.endswith('Plane')
               and abs(f.geometry.normal.z) > 0.999), key=lambda f: f.centroid.z)
    geo = adsk.fusion.JointGeometry.createByPlanarFace(top, None, adsk.fusion.JointKeyPointTypes.CenterKeyPoint)
    inp = r.asBuiltJoints.createInput(tram, pl, geo)
    inp.setAsSliderJointMotion(adsk.fusion.JointDirections.ZAxisJointDirection)
    j = r.asBuiltJoints.add(inp)
    j.name = 'V6_Z_Axis_Slider'
    up = j.jointMotion.slideDirectionVector.z > 0
    lim = j.jointMotion.slideLimits          # 220 down, 0 up, whichever way the joint counts
    lim.isMinimumValueEnabled = lim.isMaximumValueEnabled = True
    lim.minimumValue, lim.maximumValue = (-22.0, 0.0) if up else (0.0, 22.0)
    print(members.count, 'in the group; slider', j.jointMotion.slideDirectionVector.asArray(), lim.minimumValue,
          lim.maximumValue, 'at', j.jointMotion.slideValue)


def pocket():
    """Raise the floor of the motor mount's pocket until it meets the mount's foot: 4.75 deep, not 9. plate() had
    left the floor where it was, 4.25 behind the foot (and it was 1.25 behind it on the 12 mm plate)."""
    o = occ(PLATE)
    floor = max((f for f in o.bRepBodies.item(0).faces if f.geometry.objectType.endswith('Plane')
                 and abs(f.centroid.y - 54.25) < 1e-4), key=lambda f: f.area)
    mount = occ(HW + '+Z 1204 Ballscrew Set:1+Z HM10-57:1').bRepBodies.item(0)
    foot = max((f for f in mount.faces if f.geometry.objectType.endswith('Plane')
                and abs(f.geometry.normal.y) > 0.999), key=lambda f: f.area)
    up = floor.centroid.y - foot.centroid.y
    assert 0 < up < 0.6 and 20 < floor.area < 23, (up, floor.area)
    e = o.component.features.extrudeFeatures.addSimple(
        floor.nativeObject, adsk.core.ValueInput.createByReal(up), adsk.fusion.FeatureOperations.JoinFeatureOperation)
    e.name = 'D-457 motor mount pocket 4.75 deep'
    print('floor raised %.3f mm' % (up * 10))
