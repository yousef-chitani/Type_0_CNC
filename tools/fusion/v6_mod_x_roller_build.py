"""Build the V6 Mod X-Roller plates and fasteners in Type_0_v6_Mod_X_Roller (task 35; D-429, D-430).

Run through fusion_mcp_execute (NOT read-only) with Type_0_v6_Mod_X_Roller active: exec this file,
then call run(''). Data (world mm) comes from cad/v6/mod_x_roller.py (exec'd from REPO).
Makes two top-level components (re-running replaces them, nothing else is deleted):
  V6 Mod X-Roller (6061-T6)   Floor, Front_Wall, Back_Wall, End_Minus_X, End_Plus_X
  Mod X-Roller Fasteners      one body per new SHCS, named '<group> #n'
Visibility: shows again the kept old bodies (M12 bottom, bottom block screws, bottom roller
screws, sensor/chain M6x12, chain M5x20); hides the tram bar and its 2 screws (D-430).
Never saves; never touches Type_0_v6 or Type_0_v6_Mod_Y_Roller.
"""
import adsk.core, adsk.fusion

REPO = r'D:\Repos\Type_0_CNC'
DOC = 'Type_0_v6_Mod_X_Roller'
PLATE_COMP = 'V6 Mod X-Roller (6061-T6)'
FAST_COMP = 'Mod X-Roller Fasteners'
OLD_GROUP = 'Old PrintNC X roller (to replace)'
SHOW_OLD = ['M12_XRoller_Bottom_150x125x47_3mm_304SS:1', 'M6x12 (1):1', 'M6x12 Bottom Roller (1):1',
            'M6x12 (11):1', 'M5x20 (7):1']
HIDE_CARRIED = ['2Z ZPlate Tram Bar:1', 'M6x20 ZPlate Tram Bar (1):1']
AXV = {'X': (1, 0, 0), 'Y': (0, 1, 0), 'Z': (0, 0, 1)}
EPS = 0.05     # mm: cutters run past the faces they open


def _p(x, y, z):
    return adsk.core.Point3D.create(x / 10, y / 10, z / 10)


def _box(tb, b):
    x0, x1, y0, y1, z0, z1 = b
    obb = adsk.core.OrientedBoundingBox3D.create(
        _p((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2),
        adsk.core.Vector3D.create(1, 0, 0), adsk.core.Vector3D.create(0, 1, 0),
        (x1 - x0) / 10, (y1 - y0) / 10, (z1 - z0) / 10)
    return tb.createBox(obb)


def _cyl(tb, a, b, d):
    return tb.createCylinderOrCone(_p(*a), d / 20, _p(*b), d / 20)


def _along(pt, axis, t):
    v = AXV[axis]
    return tuple(pt[k] + v[k] * t for k in range(3))


def _cut(tb, body, tool):
    tb.booleanOperation(body, tool, adsk.fusion.BooleanTypes.DifferenceBooleanType)


def _union(tb, body, tool):
    tb.booleanOperation(body, tool, adsk.fusion.BooleanTypes.UnionBooleanType)


def build_plate(tb, data, name):
    p = data['PLATES'][name]
    box = p['box']
    body = _box(tb, box)
    for c in p['cuts']:
        x0, x1, y0, y1, z0, z1 = c['box']
        # open sides run past the plate faces they meet
        X0 = x0 - EPS if abs(x0 - box[0]) < 1e-6 else x0
        X1 = x1 + EPS if abs(x1 - box[1]) < 1e-6 else x1
        Y0 = y0 - EPS if abs(y0 - box[2]) < 1e-6 else y0
        Z1 = z1 + EPS if abs(z1 - box[5]) < 1e-6 else z1
        if c['kind'] == 'trough':
            r = c['r']
            _cut(tb, body, _box(tb, (x0 + r, X1, y0, y1, z0, Z1)))
            _cut(tb, body, _box(tb, (x0, x0 + r, y0 + r, y1 - r, z0, Z1)))
            for yy in (y0 + r, y1 - r):
                _cut(tb, body, _cyl(tb, (x0 + r, yy, z0), (x0 + r, yy, Z1), 2 * r))
        else:
            _cut(tb, body, _box(tb, (X0, X1, Y0, y1, z0, Z1)))
    i_of = {'X': 0, 'Y': 1, 'Z': 2}
    for h in p['holes']:
        i = i_of[h['axis']]
        s = h['sign']
        start = _along(h['at'], h['axis'], -s * EPS)
        if h['depth'] is None:
            far = box[2 * i + 1] if s > 0 else box[2 * i]
            L = abs(far - h['at'][i]) + 2 * EPS
        else:
            L = h['depth'] + EPS
        _cut(tb, body, _cyl(tb, start, _along(start, h['axis'], s * L), h['d']))
        if h['cb_d']:
            _cut(tb, body, _cyl(tb, start, _along(start, h['axis'], s * (h['cb_depth'] + EPS)), h['cb_d']))
    return body


def build_screw(tb, data, f):
    dh, hh = data['HEAD'][f['size']]
    s = f['sign']
    seat = f['seat']
    shank = _cyl(tb, seat, _along(seat, f['axis'], s * f['length']), data['NOMINAL'][f['size']])
    head = _cyl(tb, _along(seat, f['axis'], -s * hh), seat, dh)
    _union(tb, head, shank)
    return head


def _new_comp(root, name):
    for occ in [o for o in root.occurrences if o.component.name == name]:
        occ.deleteMe()
    occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    occ.component.name = name
    return occ.component


def _add_bodies(comp, items):
    bf = comp.features.baseFeatures.add()
    bf.startEdit()
    out = []
    for name, body in items:
        b = comp.bRepBodies.add(body, bf)
        b.name = name
        out.append(b)
    bf.finishEdit()
    return out


def run(_context):
    app = adsk.core.Application.get()
    if app.activeDocument.name != DOC:
        raise RuntimeError('active document is %s, want %s' % (app.activeDocument.name, DOC))
    des = adsk.fusion.Design.cast(app.activeProduct)
    root = des.rootComponent
    data = {'__name__': 'mod_x_roller'}
    exec(open(REPO + r'\cad\v6\mod_x_roller.py', encoding='utf-8').read(), data)
    fails = data['check']()
    if fails:
        raise RuntimeError('data module check failed: %s' % fails[:5])
    tb = adsk.fusion.TemporaryBRepManager.get()

    pc = _new_comp(root, PLATE_COMP)
    plates = _add_bodies(pc, [(n, build_plate(tb, data, n)) for n in data['PLATES']])
    lib = app.materialLibraries.itemByName('Fusion Material Library')
    mat = lib.materials.itemByName('Aluminum 6061') if lib else None
    if mat:
        pc.material = mat
    for b in plates:
        print('%-12s vol %9.1f mm3' % (b.name, b.volume * 1000))

    fc = _new_comp(root, FAST_COMP)
    count = {}
    items = []
    for f in data['FASTENERS']:
        count[f['group']] = count.get(f['group'], 0) + 1
        items.append(('%s #%d' % (f['group'], count[f['group']]), build_screw(tb, data, f)))
    _add_bodies(fc, items)
    print('fasteners:', len(items), count)

    # the old group occurrence is on; inside it only the kept occurrences are on
    hidden = 0
    for occ in root.occurrences:
        if occ.name.startswith(OLD_GROUP):
            occ.isLightBulbOn = True
            for c in occ.childOccurrences:
                keep = c.name in SHOW_OLD
                c.isLightBulbOn = keep
                for b in c.bRepBodies:
                    b.isLightBulbOn = keep
    for occ in root.allOccurrences:
        if occ.name in HIDE_CARRIED:
            occ.isLightBulbOn = False
            hidden += 1
    vis = sum(1 for occ in root.allOccurrences if OLD_GROUP in occ.fullPathName
              for b in occ.bRepBodies if b.isVisible)
    print('old bodies visible: %d (want 30); tram bar occurrences hidden: %d' % (vis, hidden))
    if vis != 30:
        raise RuntimeError('kept old bodies visible: %d, want 30' % vis)
    bad = [des.timeline.item(i).name for i in range(des.timeline.count)
           if des.timeline.item(i).healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState]
    print('timeline unhealthy:', bad)
