"""Read-only checks of the gantry, splash tub and ATC cover in Type_0_v6 (high-priority fixes plan,
12 Dec 2026, Tasks 1 and 2). Run through fusion_mcp_execute with readOnly. Works on transient copies: moves
parts along their travel and prints one PASS/FAIL line per test. check_gantry(): rollers against the tub.
check_tool_change(): all 14 pockets, rack out, spindle seated, backed out and raised.
"""
import adsk.core, adsk.fusion

SWEEP = range(0, -401, -50)      # gantry Y offsets from the modelled (rear) pose, mm
MIN_GAP = 1.5                    # sideplate to tub, mm


def bodies(root, match):
    """Visible bodies (with their occurrence path) for which match(path, body name) is true."""
    out = []
    for o in root.allOccurrences:
        if o.isVisible:
            out += [(o.fullPathName, b) for b in o.bRepBodies
                    if b.isVisible and match(o.fullPathName, b.name)]
    return out


def moved(body, dx=0, dy=0, dz=0):
    tb = adsk.fusion.TemporaryBRepManager.get()
    c = tb.copy(body)
    m = adsk.core.Matrix3D.create()
    m.translation = adsk.core.Vector3D.create(dx / 10, dy / 10, dz / 10)
    tb.transform(c, m)
    return c


def boxes_touch(a, b):
    p, q = a.boundingBox, b.boundingBox
    return all(getattr(p.minPoint, k) < getattr(q.maxPoint, k) and
               getattr(q.minPoint, k) < getattr(p.maxPoint, k) for k in 'xyz')


def overlap(a, b):
    """Common volume of two bodies, mm3."""
    if not boxes_touch(a, b):
        return 0.0
    tb = adsk.fusion.TemporaryBRepManager.get()
    c = tb.copy(a)
    try:
        tb.booleanOperation(c, b, adsk.fusion.BooleanTypes.IntersectionBooleanType)
        return c.volume * 1000
    except RuntimeError:         # Fusion raises when nothing is common
        return 0.0


def report(ok, text):
    print('PASS' if ok else 'FAIL', text)
    return ok


def check_gantry(root):
    mm = adsk.core.Application.get().measureManager
    plates = bodies(root, lambda p, n: 'Sideplate_Inner' in p)
    rollers = bodies(root, lambda p, n: p.startswith('V6 Mod Y-Rollers'))
    xaxis = bodies(root, lambda p, n: 'X HGR20 Rail' in n or 'X HGW20CC:' in p)
    tub = bodies(root, lambda p, n: 'Splash Shields (4-sided' in p or n.startswith('Splash Extension'))  # none: D-441
    bolts = bodies(root, lambda p, n: 'ATC Top Cover (10x' in p or 'Y Splash Shields (8x' in p)
    cover = bodies(root, lambda p, n: 'ATC Fixed Top Cover' in p)
    assert len(plates) == 2 and len(tub) == 3 and len(xaxis) >= 2 and len(bolts) >= 46 and cover, \
        (len(plates), len(tub), len(xaxis), len(bolts), len(cover))
    ok = True
    for path, p in plates:
        gap = min(mm.measureMinimumDistance(moved(p, dy=dy), t).value * 10
                  for dy in SWEEP for _, t in tub)
        ok &= report(gap >= MIN_GAP - 1e-6, '%s to tub: least gap %.2f mm' % (path.split('+')[-1], gap))
    gap = min(mm.measureMinimumDistance(moved(b, dy=dy), t).value * 10 for _, b in xaxis for dy in SWEEP for _, t in tub)
    ok &= report(gap >= MIN_GAP - 1e-6, 'X rail and block (%d bodies) to tub: least gap %.2f mm' % (len(xaxis), gap))
    hits = {}
    for dy in SWEEP:
        for _, r in rollers + xaxis:
            c = moved(r, dy=dy)
            for _, b in bolts + cover:
                v = overlap(c, b)
                if v > 0.01:
                    hits[b.name] = max(hits.get(b.name, 0), v)
    ok &= report(not hits, 'rollers, X rail and block against cover, bolts, nuts, washers: %d hit %s' % (
        len(hits), ', '.join('%s %.0f' % h for h in sorted(hits.items()))))
    return ok


AXIS = (-235.0, 441.47)          # spindle axis in the modelled pose
SEAT_DZ = -200.4                 # modelled pose to nose seated on a rack tool
EXITS = (0, 7, 14.5, 16.5)       # mm out of the fork; 14.5 clears it
RAISE = range(10, 61, 10)        # then up, mm: every step, as the collar passes the curtain strip and cover edge
EXIT_Y_MAX = 439.5               # spindle axis at 14.5 out: 2 short of home (441.47)
RING_GAP = 4                     # ring above the cover, mm


def box(x0, x1, y0, y1, z0, z1):
    p, v = adsk.core.Point3D.create, adsk.core.Vector3D.create
    b = adsk.core.OrientedBoundingBox3D.create(
        p((x0 + x1) / 20, (y0 + y1) / 20, (z0 + z1) / 20), v(1, 0, 0), v(0, 1, 0),
        (x1 - x0) / 10, (y1 - y0) / 10, (z1 - z0) / 10)
    return adsk.fusion.TemporaryBRepManager.get().createBox(b)


def common(a, b):
    """Intersection body of two bodies, or None."""
    c = adsk.fusion.TemporaryBRepManager.get().copy(a)
    try:
        adsk.fusion.TemporaryBRepManager.get().booleanOperation(
            c, b, adsk.fusion.BooleanTypes.IntersectionBooleanType)
    except RuntimeError:
        return None
    return c if c.faces.count else None


def rack_stroke(root):
    """Parked carriage seals to the front mounts' stop face, both sides; the shorter counts."""
    seals = bodies(root, lambda p, n: 'ATC Moving Carriage' in p and 'HGH15CA Carriages' in p)
    mounts = bodies(root, lambda p, n: 'CY3B10 Stepped Mounts' in p)
    out = []
    for side in (-1, 1):
        x = sorted((side * 194, side * 226))
        seal = min(b.boundingBox.minPoint.y * 10 for _, b in seals if b.boundingBox.minPoint.x * side > 0)
        zone = box(x[0], x[1], 300, 400, 141, 159)
        stops = [common(b, zone) for _, b in mounts]
        out.append(seal - max(c.boundingBox.maxPoint.y * 10 for c in stops if c))
    return min(out)


def check_tool_change(root, trial_ring=None, nut=None):
    """trial_ring: transient body tested in place of the modelled ring. nut: collet nut as it sits under the
    spindle in the modelled pose (v6_coolant_collar.py), fitted to all 14 holders."""
    stroke = rack_stroke(root)
    print('rack stroke %.1f mm' % stroke)
    ok = True
    rack = bodies(root, lambda p, n: 'ATC Moving Carriage' in p or
                  any(k in p for k in ('ATC Fork Pairs', 'ATC HGH15CA Carriages (', 'ATC CY3B10 Sliders')))
    holders = {}
    for p, b in rack:
        if 'ISO20-ER16 Holder:' in p:
            q = b.boundingBox
            holders[(round((q.minPoint.x + q.maxPoint.x) * 5), round((q.minPoint.y + q.maxPoint.y) * 5))] = b
    assert len(holders) == 14, sorted(holders)
    nuts = {k: moved(nut, k[0] - AXIS[0], k[1] - AXIS[1], SEAT_DZ) for k in holders} if nut else {}
    fixed = bodies(root, lambda p, n: 'ATC Covers' in p and
                   not ('Curtain Door' in p and n in ('Body1', 'Body2')))          # Body1/2: the soft curtain
    fixed += bodies(root, lambda p, n: 'CY3B10 Stepped Mounts' in p or 'Fixture Plate (' in p or
                    'Splash Shields (4-sided' in p or 'ATC Top Cover (10x' in p or 'ATC Way Covers (8x' in p)
    cylinders = bodies(root, lambda p, n: 'ATC Dual CY3B10' in p)
    cover = [b for p, b in fixed if 'ATC Fixed Top Cover' in p]
    ring = bodies(root, lambda p, n: 'Coolant Ring' in p)                      # ring, its screw, nut, fittings
    if trial_ring:
        ring = [(p, trial_ring if b.name == 'KSS 80mm Coolant Ring' else b) for p, b in ring]
    spindle = bodies(root, lambda p, n: 'jianken_jgl80' in p and 'iso  10' not in p)
    clamp = bodies(root, lambda p, n: 'Spindle Clamp' in p or '2Z Tram Plate' in p)
    assert cover and ring and spindle and clamp and len(fixed) > 10, (len(cover), len(ring), len(spindle), len(clamp))

    # the rack itself, parked to fully out, against what stays still
    out = [(p, b, moved(b, dy=-stroke)) for p, b in rack]
    hits = {}
    for p, c in [(p, c) for p, _, c in out] + [('collet nut', moved(n, dy=-stroke)) for n in nuts.values()]:
        for q, f in fixed + cylinders:
            if 'Coupling Shims' in p and 'CY3B10-200' in q:
                continue
            v = overlap(c, f)
            if v > 0.01:
                hits[(p.split('+')[-1][:28], q.split('+')[-1][:28])] = round(v, 1)
    ok &= report(not hits, 'rack out against fixed parts: %s' % (hits or 'clear'))

    # parts that stay above the cover, its screws and the tools at every pose cannot touch: skip them
    top = max(f.boundingBox.maxPoint.z for _, f in fixed + rack) * 10
    moving = [(p, b) for p, b in spindle + clamp + ring if b.boundingBox.minPoint.z * 10 + SEAT_DZ < top]
    good, grip = 0, 0
    for (px, py), held in sorted(holders.items(), key=lambda k: (k[0][1], k[0][0])):
        front = py < 540
        still = fixed + [(p, c) for p, b, c in out if b != held and b.entityToken != held.entityToken]
        still += [('collet nut', moved(n, dy=-stroke)) for k, n in nuts.items() if k != (px, py)]
        hits = {}
        # slide out with the tool, then rise with it; and rise off a tool left in its fork (also the way down on to one)
        poses = [(e, 0, True) for e in EXITS] + [(e, up, e > 0) for e in (0, *EXITS[-2:]) for up in RAISE]
        for e, up, holding in poses:
            back = -e if front else e
            dx, dy, dz = px - AXIS[0], py - stroke + back - AXIS[1], SEAT_DZ + up
            parts = [(p, moved(b, dx, dy, dz)) for p, b in moving]
            if holding:
                parts.append(('held tool', moved(held, dy=back - stroke, dz=up)))
            if nuts and holding:
                parts.append(('held nut', moved(nuts[(px, py)], dy=back - stroke, dz=up)))
            for p, c in parts:
                for q, f in still:
                    v = overlap(c, f)
                    if p == 'held tool' and 'Fork Pairs' in q and e < 14.5:
                        grip = max(grip, v)          # the fork grips the holder's groove
                    elif v > 0.01:
                        k = (p.split('+')[-1][:24], q.split('+')[-1][:24], '%g out%s' % (e, ', up %d' % up if up else ''))
                        hits[k] = round(hits.get(k, 0) + v, 1)
            for p, b in ring:
                low = moved(b, dx, dy, dz - RING_GAP)
                if any(overlap(low, f) > 0.01 for f in cover):
                    hits['ring gap to cover < %g' % RING_GAP] = '%g out' % e
        exit_y = py - stroke + (-14.5 if front else 14.5)
        reach = exit_y <= EXIT_Y_MAX
        good += report(not hits and reach, 'pocket X %4d %s: exit Y %.1f%s %s' % (
            px, 'front' if front else 'rear ', exit_y, '' if reach else ' (max %.1f)' % EXIT_Y_MAX,
            list(hits.items())[:4] or ''))
    print('holder into its own fork, seated and sliding: at most %.1f mm3 (grip, not counted)' % grip)
    plate = max(b.boundingBox.maxPoint.y * 10 for p, b in fixed if 'Fixture Plate (' in p)
    row = min(y for _, y in holders)
    print('%d of 14 pockets pass. Front-row tools below the plate top: largest diameter %.1f' % (
        good, 2 * (row - stroke - 14.5 - plate)))
    return ok and good == 14


def run(_context):
    d = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)
    check_gantry(d.rootComponent)
    check_tool_change(d.rootComponent)
