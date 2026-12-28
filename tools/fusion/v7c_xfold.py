"""Type_0_v7C, enclosure plan task 1 (D-563): the X motor folded behind its screw, in "X drive (v7C)".

    python -X utf8 tools/fusion/v7c_xfold.py check     # changes nothing; stops with FAIL if something is not right
    python -X utf8 tools/fusion/v7c_xfold.py build     # draws it again from zero, hides what it replaces

The right Y drive is the pattern: turned 90 degrees, its y becomes X = XP - y and its screw axis lies at Y 616.5, Z 485. BK12, pulleys, belt and
motor are copies of its bodies. Belt and pulleys lean 80 degrees round the screw axis, so that the motor lies behind the screw and 17 lower;
the motor itself stays upright. The riser is in v7c_plates.py, its beam screws in v7c_screws.py.
Not as on Y: the plate's two screws sit beside the belt, not under it, so they press on steel with a washer (the cover's base is open there). The motor
screws have button heads: with the belt leaning 10 degrees to the motor's square, one of them stands behind the belt's edge."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from v7c_lib import COMMON, Fusion, say
R = lambda a, b: list(range(a, b+1))
REPLACED = {"X motor in line: HM12-60, coupling, motor and their screws (folded, D-563)": R(24, 28) + R(276, 308) + R(1736, 1745), "X screw: 825 long, not 725": [30]}

DATA = COMMON + r'''
NAME = "X drive (v7C)"; XP = 453; SCREW = (616.5, 485); MOTOR = (714.6, 467.7); LEAN = 80
SX, SZ = (596.5, 636.5), 445                                                          # the plate's screws in the riser
MS = [(MOTOR[0]+u, MOTOR[1]+w) for u in (-25, 25) for w in (-25, 25)]
BK = ["Body26 (1)"] + ["Body%d" % k for k in range(27, 51)]
def bar(uv, x0, x1, d): return T.createCylinderOrCone(P(x0/10, uv[0]/10, uv[1]/10), d/20, P(x1/10, uv[0]/10, uv[1]/10), d/20)
def slot(uv, x0, x1, d): return join(box(x0, x1, uv[0]-4, uv[0]+4, uv[1]-d/2, uv[1]+d/2), bar((uv[0]-4, uv[1]), x0, x1, d), bar((uv[0]+4, uv[1]), x0, x1, d))
def lying(b): return away(turned(b, (365, 0), 90), XP-365, SCREW[0], 230)
def leaning(b):
    c = lying(b); m = adsk.core.Matrix3D.create(); m.setToRotation(math.radians(LEAN), V(1, 0, 0), P(0, SCREW[0]/10, SCREW[1]/10)); T.transform(c, m); return c
'''

BUILD = DATA + r'''
def run(_context):
    t0 = time.time(); doc, D = design(); doc.activate(); root = D.rootComponent; comps = comps_of(root); M = comps["Machine (unchanged)"].bRepBodies
    S = next(c for n, c in comps.items() if n.startswith("Screws of the machine")).bRepBodies; C = fresh(root, NAME); steel, black = M.itemByName("YFrame Tubing").appearance, M.itemByName("M6x30").appearance
    def put(name, b, a): n = C.bRepBodies.add(b); n.name = name; n.appearance = getattr(a, "appearance", a) or steel
    def copy(name, old, f): put(name, f(M.itemByName(old)), M.itemByName(old))
    for k, n in enumerate(BK): copy("BK12, X, LiMo" + (" #%d" % k if k else ""), n, lying)
    old = M.itemByName("X 1610 Ballscrew"); a = T.copy(old); b = lying(M.itemByName("Y 1610 Ballscrew (1)")); cut(a, box(0, 900, 500, 700, 400, 600)); cut(b, box(-900, 0, 500, 700, 400, 600))
    put("X 1610 Ballscrew, 825 long", join(a, b), old)
    p = box(XP, XP+6, 586, 751, 435, 515)
    put("X motor plate, 80x6 bar, 165 long", cut(p, bar(MOTOR, XP-1, XP+7, 38.5), slot(SCREW, XP-1, XP+7, 22), *[bar(q, XP-1, XP+7, 5.5) for q in MS], *[slot((y, SZ), XP-1, XP+7, 6.6) for y in SX]), steel)
    copy("X motor 24HS40-5004D-E1000", "Y2_24HS40_Motor", lambda b: away(lying(b), 0, MOTOR[0]-SCREW[0], MOTOR[1]-SCREW[1]+100))
    copy("Pulley HTD 5M 20T, X motor", "Body3 (14)", leaning); copy("Pulley HTD 5M 20T, X screw", "Body4 (12)", leaning); copy("Belt HTD 5M-300 x 15, X", "Y2 HTD 5M-300 Belt", leaning)
    like = M.itemByName("Y2 Belt Cover Lid (PETG)"); f = XP+6; b = cut(box(f, f+10, 586, 751, 435, 515), box(f+2, f+11, 588.4, 748.6, 437.4, 512.6))
    put("X belt cover base, printed", cut(b, bar(MOTOR, f-1, f+3, 38.5), slot(SCREW, f-1, f+3, 24), *[bar(q, f-1, f+3, 5.5) for q in MS], box(f-1, f+11, 585, 648, 434, 454)), like)
    put("X belt cover lid, printed", cut(box(f, XP+40, 583.4, 753.6, 432.4, 517.6), box(f-1, XP+37.6, 585.8, 751.2, 434.8, 515.2)), like)
    for k, n in enumerate(range(5, 9), 1): b = S.itemByName("Y Front BK12 to Risers | M6x35_%d" % n); put("Screw M6x35, X BK12 to riser #%d" % k, lying(b), b)
    for k, y in enumerate(SX, 1):
        q = (y, SZ); put("Washer M6, X motor plate #%d" % k, cut(bar(q, f, f+1.6, 12), bar(q, f-1, f+2, 6.4)), steel); put("Screw M6x16 button, X motor plate #%d" % k, join(bar(q, f-14.4, f+1.6, 6), bar(q, f+1.6, f+4.9, 10.5)), black)
    for k, q in enumerate(MS, 1): put("Washer M5, X motor #%d" % k, cut(bar(q, f+2, f+3, 10), bar(q, f+1, f+4, 5.3)), steel); put("Screw M5x16 button, X motor #%d" % k, join(bar(q, f-13, f+3, 5), bar(q, f+3, f+5.75, 9.5)), black)
    print(json.dumps(dict(bodies=C.bRepBodies.count, lumps=[b.name for b in C.bRepBodies if b.lumps.count != 1], secs=round(time.time()-t0))))
'''

CHECK = DATA + r'''
def run(_context):
    t0 = time.time(); doc, D = design(); root = D.rootComponent; comps = comps_of(root); bad = []; M = comps["Machine (unchanged)"].bRepBodies
    if NAME not in comps: print(json.dumps(dict(result="FAIL", bad=["no X drive drawn"]))); return
    G = {b.name: b for b in comps[NAME].bRepBodies}; L = {n: lim(b) for n, b in G.items()}; PL = comps["Plates (v7C)"].bRepBodies
    def want(n, box_, tol=.1, l=None):                    # None: not asked for
        l = l or L.get(n)
        if not l: bad.append("not drawn: " + n)
        elif any(w is not None and abs(v-w) > tol for v, w in zip(l, box_)): bad.append("%s: %s, wanted %s" % (n, [round(v, 2) for v in l], box_))
    r = PL.itemByName("X BK12 riser, 60x30 bar, 147 long"); want("X BK12 riser", (306, 453, 586.5, 646.5, 430, 460), l=lim(r) if r else None)
    want("X 1610 Ballscrew, 825 long", (-351.75, 472.75, 608.6, 624.4, 477.1, 492.9)); want("X motor plate, 80x6 bar, 165 long", (453, 459, 586, 751, 435, 515))
    want("BK12, X, LiMo", (419.25, 444.25, 586.5, 646.5, 460, 503)); want("X belt cover lid, printed", (459, 493, None, None, None, None)); want("Belt HTD 5M-300 x 15, X", (465.6, 480.6, None, None, None, None))
    want("X motor 24HS40-5004D-E1000", (326.75, 472.75, 684.1, 745.1, None, None))          # the plan's "327" is this 326.75
    if len(G) != 25 + 1 + 1 + 1 + 3 + 2 + 4 + 4 + 8: bad.append("%d bodies" % len(G))
    bad += ["in pieces: " + n for n, b in G.items() if b.lumps.count != 1]
    mid = lambda n: [(L[n][2]+L[n][3])/2, (L[n][4]+L[n][5])/2] if n in L else (0, 0)
    a, b = mid("Pulley HTD 5M 20T, X screw"), mid("Pulley HTD 5M 20T, X motor"); c = math.hypot(a[0]-b[0], a[1]-b[1])
    if abs(c-99.62) > .05: bad.append("belt centres %.3f" % c)
    for what, p, q in (("screw pulley", a, SCREW), ("motor pulley", b, MOTOR), ("ball screw", mid("X 1610 Ballscrew, 825 long"), SCREW)):
        if math.hypot(p[0]-q[0], p[1]-q[1]) > .1: bad.append("%s not on its axis: %s" % (what, p))
    def axis(b, r):                                       # places of the round faces of this radius along X
        return [(f.geometry.origin.y*10, f.geometry.origin.z*10) for f in b.faces if f.geometry.surfaceType == adsk.core.SurfaceTypes.CylinderSurfaceType and abs(f.geometry.axis.x) > .99 and abs(f.geometry.radius*10-r) < .06]
    if not any(math.hypot(p[0]-MOTOR[0], p[1]-MOTOR[1]) < .1 for p in axis(G["X motor 24HS40-5004D-E1000"], 5)): bad.append("motor shaft not on its axis")
    if not any(math.hypot(p[0]-SCREW[0], p[1]-SCREW[1]) < .1 for b in (G[n] for n in G if n.startswith("BK12")) for r in (6, 8, 11, 14, 16) for p in axis(b, r)): bad.append("BK12 bore not at the screw's height")
    p = G["X motor plate, 80x6 bar, 165 long"]; W = {"motor screw": min(wall(p, "X", q, 453, 459, 2.75) for q in MS), "pilot": wall(p, "X", MOTOR, 453, 459, 19.25)}
    IN = adsk.fusion.PointContainment.PointInsidePointContainment; solid = lambda b, x, y, z: b.pointContainment(P(x/10, y/10, z/10)) == IN
    for (y, z, d) in [(y, SZ, 6.6) for y in SX] + [(*SCREW, 22)]:      # slots: 3 of steel at both ends and beside
        for s in S2:
            if not solid(p, 456, y+s*(4+d/2+2.9), z): bad.append("slot at Y %.1f: thin end" % y)
            if not all(solid(p, 456, y+u, z+s*(d/2+2.9)) for u in (-4, 0, 4)): bad.append("slot at Y %.1f: thin side" % y)
    if min(W.values()) < 3: bad.append("motor plate: thin wall %s" % W)
    # the plate slides 4 either way with motor, belt cover base and washers' seats; its screws stay
    for s in S2:
        q = away(p, 0, 4*s)
        for n in G:
            if n.startswith(("Screw M6x16", "Screw M6x35", "BK12", "X 1610")) and common(q, G[n]) > .5: bad.append("plate moved %d meets %s" % (4*s, n))
        for n in ("X belt cover base, printed", "X motor 24HS40-5004D-E1000"):
            for m in G:
                if m.startswith(("Screw M6x16", "Washer M6", "BK12", "X 1610", "Screw M6x35")) and common(away(G[n], 0, 4*s), G[m]) > .5: bad.append("%s moved %d meets %s" % (n, 4*s, m))
    def why(n, o):
        o = o.split(": ", 1)[-1]
        if n.startswith("BK12") and o.startswith("BK12"): return "inside the BK12, as the maker draws it"
        if n.startswith("BK12") and o.startswith("X 1610"): return "screw in its bearing, as on Y"
        if n.startswith("Pulley") and o.startswith(("X motor 24", "X 1610")): return "shaft in the pulley model's pilot bore, as on Y"
        if n.startswith("Pulley") and o.startswith("Belt"): return "belt on its pulley, as on Y"
        if n.startswith("Screw M5x16") and o.startswith("X motor 24"): return "motor screw in the flange, as on Y"
        if n.startswith(("Screw M6x35", "Screw M6x16")) and o.startswith("X BK12 riser"): return "thread in the riser"
        if n.startswith("X 1610") and any(w in o for w in ("Body6 (1)", "BF12")): return "screw in its nut and rear bearing, as before"
    b2, passed, same = overlaps(comps, NAME, {"X 1610": "X 1610 Ballscrew"}, lambda n, o: why(n, o) or why(o, n)); bad += b2
    print(json.dumps(dict(result="FAIL" if bad else "PASS", bad=bad[:60], passed=passed, same_as_v61=same, centres=round(c, 3), walls=W, bodies=len(G), secs=round(time.time()-t0))))
'''

if __name__ == "__main__":
    if sys.argv[1:] == ["build"]:
        from v7c_hide import hide
        print(Fusion().script(BUILD, read_only=False).strip()); print(hide(REPLACED), "v6.1 bodies hidden")
    sys.exit(0 if say(Fusion().script(CHECK)) else 1)
