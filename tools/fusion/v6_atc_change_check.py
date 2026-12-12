"""Read-only checks of the gantry, splash tub and ATC cover in Type_0_v6 (high-priority fixes plan,
12 Dec 2026, Task 1). Run through fusion_mcp_execute with readOnly. Works on transient copies: moves
the Y rollers along the travel and prints one PASS/FAIL line per test. Task 2 adds check_tool_change().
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
    tub = bodies(root, lambda p, n: 'Splash Shields (4-sided' in p or n.startswith('Splash Extension'))
    bolts = bodies(root, lambda p, n: 'ATC Top Cover (10x' in p or 'Y Splash Shields (8x' in p)
    cover = bodies(root, lambda p, n: 'ATC Fixed Top Cover' in p)
    assert len(plates) == 2 and len(tub) == 5 and len(bolts) >= 46 and cover, \
        (len(plates), len(tub), len(bolts), len(cover))
    ok = True
    for path, p in plates:
        gap = min(mm.measureMinimumDistance(moved(p, dy=dy), t).value * 10
                  for dy in SWEEP for _, t in tub)
        ok &= report(gap >= MIN_GAP - 1e-6, '%s to tub: least gap %.2f mm' % (path.split('+')[-1], gap))
    hits = {}
    for dy in SWEEP:
        for _, r in rollers:
            c = moved(r, dy=dy)
            for _, b in bolts + cover:
                v = overlap(c, b)
                if v > 0.01:
                    hits[b.name] = max(hits.get(b.name, 0), v)
    ok &= report(not hits, 'rollers against cover, bolts, nuts, washers: %d hit %s' % (
        len(hits), ', '.join('%s %.0f' % h for h in sorted(hits.items()))))
    return ok


def run(_context):
    d = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)
    check_gantry(d.rootComponent)
