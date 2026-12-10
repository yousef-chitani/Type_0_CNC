"""Read-only checks of the V6 Mod X-Roller in Type_0_v6_Mod_X_Roller (task 35, plan Task 3).

Run through fusion_mcp_execute with readOnly true: exec this file, then call run('').
Gates (raises at the end if any FAILs):
  1 timeline healthy
  2 static clash at home: new plates + fasteners against every visible solid body; allowed only
    plate-plate touching and each fastener / reused screw with the one body it threads into
  3 front wall bearing contact on the floor lip (Z 465) and step (Y 558.5): area > 0
  4 envelope: plates inside ENVELOPE; plates + fasteners inside the old X extremes
  5 X travel sweep: limits from the risers against the top blocks; new parts against
    'Gantry & X drive (fixed)' + 'Travel limits (fixed)' every <= 5 mm and at both ends
  6 DFA reach (report only): Dia 6 x 80 hex-key path out of each new screw head
"""
import adsk.core, adsk.fusion

REPO = r'D:\Repos\Type_0_CNC'
PLATE_COMP = 'V6 Mod X-Roller (6061-T6)'
FAST_COMP = 'Mod X-Roller Fasteners'
FIXED = ('Gantry & X drive (fixed)', 'Travel limits (fixed)')
INTO_EXTRA = {'HGW20CC': 'X HGW20CC(Mirror)'}      # 'into' that is not a plate -> occurrence name prefix
REUSED_OCC = 'M6x12 (11):1'                        # old sensor/chain screws into Back_Wall
# the DFU1605 grease nipple touches the nut plate face by 0.20 mm3, exactly as on the old PrintNC
# nut plate (model geometry, measured 77th session): allowed up to this volume only
PRE_EXISTING = ('M6-1.0 90 Grease Fitting (2):1', 0.25)
STEP = 5.0
TOL = 0.01      # mm3 / mm


def _bb(b):
    x = b.boundingBox
    return [x.minPoint.x * 10, x.maxPoint.x * 10, x.minPoint.y * 10, x.maxPoint.y * 10,
            x.minPoint.z * 10, x.maxPoint.z * 10]


def _bbo(a, b, g=0.0):
    return all(a[2 * k] - g < b[2 * k + 1] and b[2 * k] - g < a[2 * k + 1] for k in range(3))


def _inter(tb, a, b):
    A = tb.copy(a)
    tb.booleanOperation(A, tb.copy(b), adsk.fusion.BooleanTypes.IntersectionBooleanType)
    return A.volume * 1000 if A else 0.0


def _move(tb, body, dx=0.0, dy=0.0, dz=0.0):
    m = adsk.core.Matrix3D.create()
    m.translation = adsk.core.Vector3D.create(dx / 10, dy / 10, dz / 10)
    tb.transform(body, m)


def run(_context):
    app = adsk.core.Application.get()
    des = adsk.fusion.Design.cast(app.activeProduct)
    root = des.rootComponent
    tb = adsk.fusion.TemporaryBRepManager.get()
    data = {'__name__': 'mod_x_roller'}
    exec(open(REPO + r'\cad\v6\mod_x_roller.py', encoding='utf-8').read(), data)
    fails = []

    # 1 timeline
    bad = [des.timeline.item(i).name for i in range(des.timeline.count)
           if des.timeline.item(i).healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState]
    print('1 timeline: %d unhealthy' % len(bad))
    fails += ['timeline ' + n for n in bad]

    plates, screws, others = {}, {}, []
    for occ in root.allOccurrences:
        for b in occ.bRepBodies:
            if not (b.isSolid and b.isVisible):
                continue
            cn = occ.component.name
            if cn == PLATE_COMP:
                plates[b.name] = b
            elif cn == FAST_COMP:
                screws[b.name] = b
            else:
                others.append((occ.fullPathName, occ.name, b))
    new = list(plates.items()) + list(screws.items())
    groups = {f['group']: f['into'] for f in data['FASTENERS']}
    into, cnt = {}, {}
    for f in data['FASTENERS']:
        cnt[f['group']] = cnt.get(f['group'], 0) + 1
        into['%s #%d' % (f['group'], cnt[f['group']])] = f['into']

    def into_of(name):
        return into.get(name)

    # 2 static clash
    n_pairs = 0
    kinds = {}
    for nn, nb in new:
        nbb = _bb(nb)
        for on, ob in new:
            if on <= nn or not _bbo(nbb, _bb(ob)):
                continue
            v = _inter(tb, nb, ob)
            ok = v < TOL or into_of(nn) == on or into_of(on) == nn
            if v >= TOL:
                n_pairs += 1
                if ok:
                    kinds['screw in plate'] = kinds.get('screw in plate', 0) + 1
                if not ok:
                    fails.append('clash %s x %s %.2f mm3' % (nn, on, v))
        for path, oname, ob in others:
            if not _bbo(nbb, _bb(ob)):
                continue
            v = _inter(tb, nb, ob)
            if v < TOL:
                continue
            n_pairs += 1
            t = into_of(nn)
            allowed = (t in INTO_EXTRA and oname.startswith(INTO_EXTRA[t])) or \
                (nn == 'Back_Wall' and oname == REUSED_OCC) or \
                (nn == 'End_Plus_X' and oname == PRE_EXISTING[0] and v <= PRE_EXISTING[1])
            if not allowed:
                fails.append('clash %s x %s|%s %.2f mm3' % (nn, path, ob.name, v))
            else:
                kind = 'HGW20CC' if t in INTO_EXTRA else ('reused M6x12' if oname == REUSED_OCC else 'grease nipple')
                kinds[kind] = kinds.get(kind, 0) + 1
    print('2 static: %d overlapping pairs checked, %d not allowed; allowed by kind %s'
          % (n_pairs, sum('clash' in f for f in fails), kinds))

    # 3 bearing contact
    for label, dz, dy, want in (('lip Z465', -0.1, 0.0, 1400.0), ('step Y558.5', 0.0, 0.1, 1400.0)):
        w = tb.copy(plates['Front_Wall'])
        _move(tb, w, 0, dy, dz)
        area = _inter(tb, w, plates['Floor']) / 0.1
        print('3 contact %s: %.0f mm2' % (label, area))
        if area < want:
            fails.append('contact %s only %.0f mm2' % (label, area))

    # 4 envelope
    E = data['ENVELOPE']
    xs = data['OLD_X_EXTREMES']
    for nn, nb in new:
        b = _bb(nb)
        if nn in plates and not all(E[2 * k] - TOL <= b[2 * k] and b[2 * k + 1] <= E[2 * k + 1] + TOL for k in range(3)):
            fails.append('envelope %s %s' % (nn, ['%.2f' % v for v in b]))
        if b[0] < xs[0] - TOL or b[1] > xs[1] + TOL:
            fails.append('old X extremes %s %.2f..%.2f' % (nn, b[0], b[1]))
    print('4 envelope: checked %d bodies' % len(new))

    # 5 travel sweep
    def first(prefix, top=None):
        for path, oname, ob in others:
            if oname.startswith(prefix) and (top is None or _bb(ob)[5] > top):
                return _bb(ob)
        raise RuntimeError('no body ' + prefix)
    riser_l = first('X BF12 Riser')
    riser_r = first('X HM12-60 Riser')
    blocks = [_bb(ob) for p, o, ob in others if o.startswith('X HGW20CC(Mirror)') and _bb(ob)[5] > 450]
    bmin = min(b[0] for b in blocks)
    bmax = max(b[1] for b in blocks)
    dx0, dx1 = riser_l[1] - bmin, riser_r[0] - bmax
    steps = [dx0]
    while steps[-1] + STEP < dx1:
        steps.append(steps[-1] + STEP)
    steps.append(dx1)
    fixed = [(p, ob, _bb(ob)) for p, o, ob in others if any(g in p for g in FIXED)]
    longs = [f for f in fixed if f[2][1] - f[2][0] > 400]
    shorts = [f for f in fixed if f[2][1] - f[2][0] <= 400]
    movers = [(nn, tb.copy(nb)) for nn, nb in new]
    at = 0.0
    hits = set()
    for dx in steps + [0.0]:
        for nn, mb in movers:
            _move(tb, mb, dx - at)
        at = dx
        pool = longs + shorts if dx in (dx0, dx1, 0.0) else shorts
        for nn, mb in movers:
            mbb = _bb(mb)
            for p, ob, obb in pool:
                if _bbo(mbb, obb) and _inter(tb, mb, ob) >= TOL:
                    hits.add('%s x %s|%s' % (nn, p, ob.name))
    print('5 travel: dx %.1f .. %.1f mm, %d steps, %d fixed bodies (%d long), %d clashes'
          % (dx0, dx1, len(steps), len(fixed), len(longs), len(hits)))
    fails += ['travel ' + h for h in sorted(hits)]

    # 6 DFA reach (report only)
    blocked = {}
    fl = data['FASTENERS']
    count = {}
    for f in fl:
        count[f['group']] = count.get(f['group'], 0) + 1
        name = '%s #%d' % (f['group'], count[f['group']])
        i = {'X': 0, 'Y': 1, 'Z': 2}[f['axis']]
        hh = data['HEAD'][f['size']][1]
        a = list(f['seat'])
        a[i] -= f['sign'] * (hh + 0.2)
        b = list(a)
        b[i] -= f['sign'] * 80
        key = tb.createCylinderOrCone(adsk.core.Point3D.create(*[v / 10 for v in a]), 0.3,
                                      adsk.core.Point3D.create(*[v / 10 for v in b]), 0.3)
        kbb = _bb(key)
        for path, oname, ob in others + [(n, n, x) for n, x in new]:
            if ob is screws.get(name) or not _bbo(kbb, _bb(ob)):
                continue
            if _inter(tb, key, ob) >= TOL:
                blocked.setdefault(f['group'], set()).add(oname)
    for g, s in blocked.items():
        print('6 DFA note: %s key path meets %s' % (g, sorted(s)[:6]))
    print('6 DFA: %d of %d groups have something in the key path' % (len(blocked), len(set(groups))))

    for m in fails:
        print('FAIL', m)
    if fails:
        raise RuntimeError('%d check failures' % len(fails))
    print('ALL GATES PASS')
