"""Coolant collar for Type_0_v6 (D-434; high-priority fixes plan, Task 2 steps 4 and 4a). Run inside Fusion.
build(root) makes the collar as a transient body from the D-400 ring: bosses off, close collar down to 2 above the
nose, 4 down pipes, 6 straight jets. check_jets(root, body) is read-only. write(root) puts the collar in the model
(Remove + Base Feature at the end of the timeline; the ring's own features are not touched).
Local frame: origin on the spindle axis, angles from +X towards +Y, Z as in the model (modelled pose). mm.
"""
import math
import adsk.core, adsk.fusion

AX, AY, NOSE = -235.0, 441.47, 413.8
TOP_RING = 472.8                 # underside of the D-400 ring disc, kept
BOTTOM = NOSE + 2
STEP = 426.8                     # spindle: 72 nose below, 80 body above
R_OUT = 43                       # collar; the down pipes and jet bosses stand out from it
R_PIPE, R_LOBE, R_BORE = 46, 5, 3
# (angle, aim below the nose). Nothing may stand out past 43 towards +Y (90 deg): at a rear pocket it would hit the
# curtain strip and the cover edge on the way up. Near 0 and 180 the neighbouring holders are in the way.
JETS = [(50, 54), (130, 68), (215, 54), (250, 68), (290, 54), (325, 68)]
PIPES = (50, 130, 215, 325)      # 250 and 290 feed from the lower gallery: the clamp and its split are above them
JET_R, JET_D = 41, 2.5           # jet axis radius at BOTTOM, bore
GAL = (38.2, 41.4, 422.3, 425.3)  # lower gallery r, r, z, z
REPO = 'D:/Repos/Type_0_CNC/'
NUT = REPO + 'cad/vendor/er16m_nut_22.smt'   # the STEP of the same name, saved by Fusion so a script can load it
NUT_FACE = 35                    # nut face below the nose (to be measured on the real holder)

BT = adsk.fusion.BooleanTypes


def tb():
    return adsk.fusion.TemporaryBRepManager.get()


def pt(x, y, z):
    return adsk.core.Point3D.create((AX + x) / 10, (AY + y) / 10, z / 10)


def polar(r, a, z):
    return pt(r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), z)


def cyl(p, q, r):
    return tb().createCylinderOrCone(p, r / 10, q, r / 10)


def obb(c, u, v, lu, lv, lw):
    V = adsk.core.Vector3D.create
    return tb().createBox(adsk.core.OrientedBoundingBox3D.create(c, V(*u), V(*v), lu / 10, lv / 10, lw / 10))


def box(x0, x1, y0, y1, z0, z1):
    return obb(pt((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), (1, 0, 0), (0, 1, 0), x1 - x0, y1 - y0, z1 - z0)


def add(a, b):
    assert tb().booleanOperation(a, b, BT.UnionBooleanType)


def cut(a, b):
    assert tb().booleanOperation(a, b, BT.DifferenceBooleanType)


def ring_occ(root):
    return next(o for o in root.allOccurrences if 'KSS 80mm Coolant Ring (D-400)' in o.name)


def jet_point(a, aim, z):
    """Jet axis at height z (signed radius: negative past the spindle axis)."""
    return polar(JET_R * (z - (NOSE - aim)) / (BOTTOM - (NOSE - aim)), a, z)


def build(root):
    b = tb().copy(ring_occ(root).bRepBodies.itemByName('KSS 80mm Coolant Ring'))
    cut(b, box(-80, 80, -80, 80, 440, TOP_RING))                     # the 3 nozzle bosses
    for a in (90, 210, 330):                                         # their holes
        add(b, cyl(polar(50.5, a, TOP_RING), polar(50.5, a, 476.8), 6.2))
    for a in (210, 330):                                             # round the upper gallery's ends off past the pipes
        cut(b, cyl(polar(50.5, a, 476.8), polar(50.5, a, 483.8), 6))
    add(b, cyl(pt(0, 0, BOTTOM), pt(0, 0, 475), R_OUT))
    for a, _ in JETS:
        if a in PIPES:
            add(b, cyl(polar(R_PIPE, a, BOTTOM), polar(R_PIPE, a, 473.5), R_LOBE))
            continue
        lobe = cyl(polar(R_PIPE, a, BOTTOM), polar(R_PIPE, a, 440), R_LOBE)
        c, s, k = math.cos(math.radians(a)), math.sin(math.radians(a)), math.sqrt(0.5)
        top = polar(R_PIPE + R_LOBE + 30 * k, a, 427.5 + 30 * k)     # 45 deg top, prints without support
        cut(lobe, obb(top, (-s, c, 0), (c * k, s * k, -k), 60, 90, 60))
        add(b, lobe)
    cut(b, cyl(pt(0, 0, BOTTOM - 1), pt(0, 0, STEP), 36.4))
    cut(b, cyl(pt(0, 0, STEP - 0.3), pt(0, 0, 480), 40.25))
    cut(b, box(-1.5, 1.5, -50, -38, 437, 476))                       # clamp split carried down the collar
    gal = cyl(pt(0, 0, GAL[2]), pt(0, 0, GAL[3]), GAL[1])
    cut(gal, cyl(pt(0, 0, GAL[2] - 1), pt(0, 0, GAL[3] + 1), GAL[0]))
    cut(b, gal)
    for a, aim in JETS:
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        cut(b, cyl(polar(R_PIPE, a, GAL[2]), polar(R_PIPE, a, 477.5 if a in PIPES else GAL[3]), R_BORE))
        cut(b, obb(polar(43, a, (GAL[2] + GAL[3]) / 2), (c, s, 0), (-s, c, 0), 6, 4, GAL[3] - GAL[2]))
        cut(b, cyl(jet_point(a, aim, BOTTOM - 1), jet_point(a, aim, GAL[2] + 0.5), JET_D / 2))
    cut(b, box(-80, 80, 54.5, 80, 486.8, 490))                       # 1.0 off under the tram plate
    return b


def nut_body():
    n = tb().createFromFile(NUT).item(0)
    m = adsk.core.Matrix3D.create()                                  # nut +X (outer face X 18) to model -Z
    V = adsk.core.Vector3D.create
    m.setWithCoordinateSystem(pt(0, 0, NOSE - NUT_FACE + 18), V(0, 0, -1), V(0, 1, 0), V(1, 0, 0))
    tb().transform(n, m)
    return n


def check_jets(root, collar, chk):
    """chk: namespace of v6_atc_change_check.py."""
    report, overlap = chk['report'], chk['overlap']
    mm = adsk.core.Application.get().measureManager
    spindle = [b for _, b in chk['bodies'](root, lambda p, n: 'jianken_jgl80' in p and 'iso  10' not in p)]
    h = next(b for p, b in chk['bodies'](root, lambda p, n: p.endswith('ISO20-ER16 Holder:17')))
    q = h.boundingBox
    holder = chk['moved'](h, AX - (q.minPoint.x + q.maxPoint.x) * 5, AY - (q.minPoint.y + q.maxPoint.y) * 5, 200.4)
    nut = nut_body()
    z = [round(v * 10, 2) for v in (nut.boundingBox.minPoint.z, nut.boundingBox.maxPoint.z)]
    print('nut Z %s, volume of nut in holder %.1f mm3' % (z, overlap(nut, holder)))
    ok = True
    for a, aim in JETS:
        end = NOSE - 80
        j5 = cyl(jet_point(a, aim, BOTTOM), jet_point(a, aim, end), 2.5)
        j = cyl(jet_point(a, aim, BOTTOM), jet_point(a, aim, end), JET_D / 2)
        hit = {n: overlap(j5, b) for n, bs in (('spindle', spindle), ('holder', [holder]), ('nut', [nut])) for b in bs
               if overlap(j5, b) > 0.01}
        gaps = [mm.measureMinimumDistance(j, b).value * 10 for b in (spindle[0], holder, nut)]
        ok &= report(not hit, 'jet %3d aimed %d below: 5 mm wide, hits %s; real 2.5 jet clears nose %.2f holder %.2f '
                     'nut %.2f' % (a, aim, hit or 'nothing', *gaps))
    for d, lim in ((45, 7), (50, 5), (55, 5), (60, 5), (65, 5), (70, 5), (78, 6)):
        # the plan's limits are for the nearer group of three; the other group is printed for information
        r = sorted(abs(JET_R * (d - m) / (m + 2)) for m in {m for _, m in JETS})
        ok &= report(r[0] <= lim, '%d below the nose: nearer 3 jets %.1f from the axis (max %d), other 3 at %.1f' % (
            d, r[0], lim, r[1]))
    for n, bs in (('spindle', spindle), ('clamp', [b for _, b in chk['bodies'](
            root, lambda p, n: 'Spindle Clamp' in p or '2Z Tram Plate' in p)])):
        v = sum(overlap(collar, b) for b in bs)
        ok &= report(v < 0.01, 'collar against %s: overlap %.2f mm3' % (n, v))
    return ok


def write(root):
    body = build(root)
    occ = ring_occ(root)
    old = occ.component.bRepBodies.itemByName('KSS 80mm Coolant Ring')
    look, material = old.appearance, old.material
    inv = occ.transform2
    inv.invert()
    tb().transform(body, inv)
    occ.component.features.removeFeatures.add(old)
    bf = occ.component.features.baseFeatures.add()
    bf.startEdit()
    new = occ.component.bRepBodies.add(body, bf)
    bf.finishEdit()
    bf.name = 'D-434 coolant collar'
    new = bf.bodies.item(0)
    new.name = 'KSS 80mm Coolant Ring'
    new.material, new.appearance = material, look
    return new


def run(_context):
    """Read-only checks of the modelled collar: jets, then all 14 pockets with the nut on every holder."""
    chk = {}
    exec(open(REPO + 'tools/fusion/v6_atc_change_check.py', encoding='utf8').read(), chk)
    root = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct).rootComponent
    ring = next(b for b in ring_occ(root).bRepBodies if b.name == 'KSS 80mm Coolant Ring')
    check_jets(root, ring, chk)
    chk['check_tool_change'](root, nut=nut_body())
