"""Read-only: do the enclosure's side bellows fit at a given height and fold depth? Type_0_v6, 12 Dec 2026.
Run through fusion_mcp_execute (readOnly): exec v6_atc_change_check.py first, then this file, then run(None).
Each bellows is tested as the solid space its folds sweep, inwards from X +-325, at 3 gantry positions.
"""
FACE = 325                        # inner face of the top track; the sideplates start here too, so no room outwards
Y0, Y1, Y2, Y3 = -80, 547, 676.5, 790  # front pair, rear pair, gantry at home; the model's rear pair starts at 676, 0.5 into the gantry face
FIXED = ('V6 Enclosure', 'V6 Cast Base', 'V6 Y Motor', 'V6 Sealed', 'V6 Open', 'V6 Pneumatic', 'V6 Bench')
CASES = ((250, 270, 12), (250, 270, 15), (245, 270, 15), (245, 275, 15), (265, 255, 15), (265, 270, 15), (300, 270, 15))


def near(root):
    zone = [box(*sorted((s * 305, s * FACE)), Y0, Y3, 250, 575) for s in (-1, 1)]
    return [(p, b) for p, b in bodies(root, lambda p, n: 'Accordion' not in n)
            if any(common(b, z) for z in zone if boxes_touch(b, z))]


def check_bellows(root):
    parts = near(root)
    for height, low, deep in CASES:
        hits = {}
        for dy in (0, -200, -400):
            for s in (-1, 1):
                x = sorted((s * (FACE - deep), s * FACE))
                for name, a, b in (('front', Y0, Y1 + dy), ('rear', Y2 + dy, Y3)):
                    env = box(*x, a, b, low, low + height)
                    for p, part in parts:
                        # the Y belt drives are fixed to the frame but sit in the fasteners' group too: only FIXED moves by 0
                        c = part if p.startswith(FIXED) else moved(part, dy=dy)
                        v = overlap(env, c)
                        if v > 0.01:
                            q = common(env, c).boundingBox
                            in_ = abs(q.maxPoint.x - q.minPoint.x) * 10
                            k = ('L ' if s < 0 else 'R ') + name + ' / ' + p.split('+')[-1][:36] + ':' + part.name[:14]
                            hits[k] = max(hits.get(k, (0, 0)), (round(v), round(in_, 1)))
        report(not hits, '%d tall at Z %d to %d, folds %d: %s' % (height, low, low + height, deep,
               '; '.join('%s %d mm3, %.1f in X' % ((k,) + h) for k, h in sorted(hits.items())) or 'clear'))


def x_reach(root):
    """X-carried parts in front of the gantry against the fold faces, at the modelled X and shifted along X."""
    carried = bodies(root, lambda p, n: p.startswith(('Zaxis', 'V6 KSS')) or 'ZAxis' in p)
    carried = [(p, b) for p, b in carried if -32 < b.boundingBox.minPoint.x and b.boundingBox.maxPoint.x < -14
               and b.boundingBox.maxPoint.z > 27 and b.boundingBox.minPoint.y < 54.7]
    lo = min(carried, key=lambda t: t[1].boundingBox.minPoint.x)
    hi = max(carried, key=lambda t: t[1].boundingBox.maxPoint.x)
    print('spindle at X %.1f: leftmost carried part %.1f (%s), rightmost %.1f' % (
        AXIS[0], lo[1].boundingBox.minPoint.x * 10, lo[0].split('+')[-1], hi[1].boundingBox.maxPoint.x * 10))
    roller = bodies(root, lambda p, n: p.startswith('V6 Mod X-Roller'))
    stops = bodies(root, lambda p, n: any(k in p for k in ('X BF12', 'X HM12-60')) or 'X Motor & HM12' in p)
    gaps = {-1: [], 1: []}
    for _, r in roller:
        a = r.boundingBox
        for p, t in stops:
            q = t.boundingBox
            if min(a.maxPoint.y, q.maxPoint.y) > max(a.minPoint.y, q.minPoint.y) and \
                    min(a.maxPoint.z, q.maxPoint.z) > max(a.minPoint.z, q.minPoint.z):
                for s, g in ((-1, a.minPoint.x - q.maxPoint.x), (1, q.minPoint.x - a.maxPoint.x)):
                    if g > -0.2:
                        gaps[s].append((round(g * 10, 1), p.split('+')[-1]))
    print('X roller free travel from here (boxes): left', sorted(gaps[-1])[:2], 'right', sorted(gaps[1])[:2])


def run(_context):
    root = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct).rootComponent
    check_bellows(root)
    x_reach(root)
