"""Type_0_v7C, CAD task 4 and final v7 (D-561): Y and X rollers from tube with printed end caps, in "Rollers (v7C)".

    python -X utf8 tools/fusion/v7c_rollers.py check     # changes nothing; stops with FAIL if something is not right
    python -X utf8 tools/fusion/v7c_rollers.py build     # draws it again from zero, moves and hides what goes with it

The ball nuts bolt to LiMo's DSG16H housings (cad/vendor/dsg16h_limo.step), which sit on the tube floor and are screwed on from below.
A housing is 40 long and hides the block screws beside it, so one block of each pair moves: Y front blocks 7 forward, X upper right block
6 right and left block 1 left. Then a housing stands between two rows of block screws with 1 to spare on each side.
Y: an M5 washer, 1 thick, round each screw under the housing (axis Z 255). X: no shim (axis Z 485); the nut's flat is level with the floor, so a 38 hole frees it.
Ends: PrintNC's printed caps, fitted to these tubes by v7c_caps.py (the owner's choice, D-561, in place of steel plates). Outside lengths stay 165 and 171.
Y: 7.5 outside, so the tubes are 150 as in PrintNC; clamped by four M6 rods through the tube. X: 4 outside, tube 163, pressed in as on PrintNC's gantry.
The lower rod on the home sensors' side is at Z 275: their screws come through the wall there. Caps and rods go on last; the slot lets a cap pass the ball screw."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from v7c_lib import COMMON, Fusion, say
R = lambda a, b: list(range(a, b+1))
HIDE = {"bent X roller bottom, its screws; lower X blocks (v6.1 drilled their threads out)": [2, 31, 32] + R(1634, 1649), "X chain and X sensor screws: 20 long, through packers": R(1650, 1653)}
MOVED = {"ball nuts, to their housings": [(0, 21.5, 0), R(9, 13) + R(42, 46)], "X ball nut, to its housing": [(-60, 0, 0), R(19, 23)],
         "front Y blocks, room for the housing": [(0, -7, 0), [6, 40]], "X upper left block": [(-1, 0, 0), [33]], "X upper right block, room for the housing": [(6, 0, 0), [34]]}

DATA = COMMON + r'''
NAME = "Rollers (v7C)"; STEP = %(step)r; CAPS = %(caps)r
YR = (515.7, 665.7); XR = (-314, -151); YC, XC = 7.5, 4                # tube ends; caps outside them
YP = lambda out: [(-31.5, 290), (31.5, 290), (out*31.5, 275), (-out*31.5, 245)]          # rods in a Y roller: from its middle, Z. out: side of the home sensor
YB = [(dx, y) for y in (522, 562, 614, 654) for dx in (-26.5, 26.5)]                                 # block screws, from the Y roller's middle
XB = [(x, y) for x in (-298.5, -258.5, -206.5, -166.5) for y in (590, 643)]; XL = [(x, y) for x in (-297.5, -257.5, -212.5, -172.5) for y in (590, 643)]
HY, HX = 588, -232.5                                         # middle of the housings along their screw
RING = [(19*math.cos(math.radians(a)), 19*math.sin(math.radians(a))) for a in (0, 45, 135, 180, 225, 315)]     # six M5 of the nut flange, flats up and down
TOP = [(-24, 579.5), (24, 579.5), (0, 616.5), (-24, 653.5), (24, 653.5)]; TOE = [(-24, 526), (24, 526)]          # beam to roller, brace to roller
PLATE = [(x, z) for x in (-267, -203) for z in (477, 501, 525)]; LOW = [(x, z) for x in (-267, -203) for z in (286.5, 310.5)] + [(-235, 286.5)]
BACK = [(x, z) for x in (-285, -185) for z in (477.5, 492.5)]; SENSOR = [(641.5, z) for z in (247.5, 262.5)]; FRONT = [(dx, z) for dx in (-28, 28) for z in (328, 373)]
def pt(ax, uv, t): p = list(uv); p.insert("XYZ".index(ax), t); return P(*(v/10 for v in p))
def bar(ax, uv, t0, t1, d, e=None): return T.createCylinderOrCone(pt(ax, uv, t0), d/20, pt(ax, uv, t1), (d if e is None else e)/20)
def screw(ax, uv, seat, s, d, long, head=None):
    """Screw whose head sits at `seat`; its thread runs towards s. head: (across, high), or "csk": flush at the seat."""
    if head == "csk": return join(bar(ax, uv, seat, seat+s*long, d), bar(ax, uv, seat, seat+s*(d*2.24-d)/2, d*2.24, d))
    w, h = head or {6: (10, 6), 5: (8.5, 5)}[d]; return join(bar(ax, uv, seat, seat+s*long, d), bar(ax, uv, seat-s*h, seat, w))
def nut(ax, uv, t0, t1):
    b = cut(hexagon(0, 0, 10, t0, t1), rod(0, 0, t0-1, t1+1, 5.04)) if ax == "Y" else cut(hexagon(*uv, 10, t0, t1), rod(*uv, t0-1, t1+1, 5.04))
    return lay(b, "Y", *uv) if ax == "Y" else b
def flat(ax, uv, t0, t1, af):
    """Full nut or washer lying across the axis; its hole is the rod's size or wider."""
    b = hexagon(0, 0, af, t0, t1); return lay(b, ax, *uv)
def clamp(ax, uv, a, b):
    """M6 rod through two end caps whose outer faces are at a and b, with its washers and nuts: [(name, body)]."""
    out = [("Rod M6x" + str(round(b-a+15)), bar(ax, uv, a-7.5, b+7.5, 6))]
    for s, f in ((-1, a), (1, b)):
        lo, hi = sorted((f, f+s*1.6)); out.append(("Washer M6", cut(bar(ax, uv, lo, hi, 12), bar(ax, uv, lo-1, hi+1, 6.4))))
        lo, hi = sorted((f+s*1.6, f+s*6.6)); out.append(("Nut M6", cut(flat(ax, uv, lo, hi, 10), bar(ax, uv, lo-1, hi+1, 5.04))))
    return out
def angle(a, b, t, z0, z1, r1=8, r2=4):
    """Hot-rolled angle standing up, heel on the origin, leg a along X and b along Y; root and toe radii as in EN 10056-1."""
    q = join(box(0, a, 0, t, z0, z1), box(0, t, 0, b, z0, z1), cut(box(t, t+r1, t, t+r1, z0, z1), rod(t+r1, t+r1, z0-1, z1+1, 2*r1)))
    return cut(q, cut(box(a-r2, a+1, t-r2, t+1, z0-1, z1+1), rod(a-r2, t-r2, z0-2, z1+2, 2*r2)), cut(box(t-r2, t+1, b-r2, b+1, z0-1, z1+1), rod(t-r2, b-r2, z0-2, z1+2, 2*r2)))
def put_at(b, o, x, y, z):
    m = adsk.core.Matrix3D.create(); m.setWithCoordinateSystem(P(*(v/10 for v in o)), V(*x), V(*y), V(*z)); assert T.transform(b, m); return b
''' % dict(step=str(ROOT / "cad/vendor/dsg16h_limo.step"), caps=str(ROOT / "cad/v7c/print/roller_cap_%s.step"))

BUILD = DATA + r'''
def run(_context):
    t0 = time.time(); doc, D = design(); doc.activate(); root = D.rootComponent; comps = comps_of(root); M = comps["Machine (unchanged)"].bRepBodies; C = fresh(root, NAME)
    def load(path):
        im = adsk.core.Application.get().importManager; n = root.occurrences.count; im.importToTarget(im.createSTEPImportOptions(path), root); o = root.occurrences.item(root.occurrences.count-1); assert root.occurrences.count == n+1
        b = T.copy(next(b for q in [o] + list(o.childOccurrences or []) for b in q.component.bRepBodies)); o.deleteMe(); return b
    H = load(STEP); K = {n: load(CAPS.replace("%s", n)) for n in ("y", "x_left", "x_right")}
    look = {"steel": comps["Bed (v7C)"].bRepBodies.itemByName("Y tube left, 120x80x6, 710 long").appearance, "black": M.itemByName("HGW20CC").appearance, "printed": M.itemByName("Left Y Splash Shield 5mm PVC").appearance}
    def put(name, b, a="steel"): q = C.bRepBodies.add(b); q.name = name; q.appearance = look[a]; return q
    for side, cx in (("left", -365), ("right", 365)):
        at = lambda ps: [(cx+dx, y) for dx, y in ps]; feet = [(cx+dx, HY+dy) for dx in (-20, 20) for dy in (-12, 12)]; out = 1 if cx > 0 else -1
        b = lay(tube(80, 4, *YR), "Y", cx, 270)
        cut(b, *[bar("Z", p, 229, 235, 6.5) for p in at(YB)], *[bar("Z", p, 229, 235, 5.5) for p in feet], *[bar("Z", p, 229.9, 233, 11.4, 5.2) for p in feet], *[bar("Z", p, 305, 311, 6.5) for p in at(TOP+TOE)], *[bar("X", p, cx+out*35, cx+out*41, 5.04) for p in SENSOR])
        put("Y roller %s, 80x80x4 tube, 150 long" % side, b)
        for end, y, s in (("front", YR[0], -1), ("rear", YR[1], 1)): put("End cap, Y roller %s %s, printed" % (side, end), put_at(T.copy(K["y"]), (cx, y, 270), (s, 0, 0), (0, s, 0), (0, 0, 1)), "printed")
        for k, (dx, z) in enumerate(YP(out), 1):
            for m, (n, b) in enumerate(clamp("Y", (cx+dx, z), YR[0]-YC, YR[1]+YC)): put("%s, rod in Y roller %s #%d%s" % (n, side, k, "" if m == 0 else " front" if m < 3 else " rear"), b, "black" if m == 0 else "steel")
        for k, p in enumerate(feet, 1): put("Washer M5, under Y housing %s #%d" % (side, k), cut(bar("Z", p, 234, 235, 10), bar("Z", p, 233, 236, 5.3)))
        put("Ball nut housing DSG16H, Y %s" % side, put_at(T.copy(H), (cx, HY, 255), (1, 0, 0), (0, 0, 1), (0, -1, 0)), "black")
        b = put_at(angle(60, 80, 6, -cx-40, -cx+40), (0, 556.5, 310), (0, -1, 0), (0, 0, 1), (-1, 0, 0))
        put("Brace %s, angle 80x60x6, 80 long" % side, cut(b, *[bar("Z", p, 309, 317, 6.5) for p in at(TOE)], *[bar("Y", (cx+dx, z), 549, 557, 6.5) for dx, z in FRONT]))
        for k, p in enumerate(at(YB), 1): put("Screw M6x12, Y roller %s to block #%d" % (side, k), screw("Z", p, 234, -1, 6, 12), "black")
        for k, p in enumerate(feet, 1): put("Screw M5x16 countersunk, Y housing %s #%d" % (side, k), screw("Z", p, 230, 1, 5, 16, "csk"), "black")
        for k, (u, w) in enumerate(RING, 1): put("Screw M5x20, Y nut %s #%d" % (side, k), screw("Y", (cx+u, 255+w), HY-30, 1, 5, 20), "black")
        for k, p in enumerate(at(TOP), 1): put("Screw M6x20, beam to Y roller %s #%d" % (side, k), screw("Z", p, 318, -1, 6, 20), "black"); put("Nut M6 nyloc, beam to Y roller %s #%d" % (side, k), nut("Z", p, 300, 306))
        for k, p in enumerate(at(TOE), 1): put("Screw M6x20, brace to Y roller %s #%d" % (side, k), screw("Z", p, 316, -1, 6, 20), "black"); put("Nut M6 nyloc, brace to Y roller %s #%d" % (side, k), nut("Z", p, 300, 306))
        for k, (dx, z) in enumerate(FRONT, 1): put("Screw M6x12, brace to beam %s #%d" % (side, k), screw("Y", (cx+dx, z), 550.5, 1, 6, 12), "black")
    feet = [(HX+dx, 616.5+dy) for dx in (-12, 12) for dy in (-20, 20)]
    b = lay(cut(prism(120, 80, 10, *XR), prism(110, 70, 5, XR[0]-1, XR[1]+1)), "X", 608.5, 500)
    cut(b, *[bar("Z", p, 459, 466, 6.5) for p in XB], *[bar("Z", p, 459, 466, 5.5) for p in feet], *[bar("Z", p, 459.9, 463, 11.4, 5.2) for p in feet], bar("Z", (-199.5, 616.5), 459, 466, 38), *[bar("Y", p, 548, 554, 7) for p in PLATE], *[bar("Y", p, 663, 669, 5.04) for p in BACK])
    for end, x, s in (("left", XR[0], -1), ("right", XR[1], 1)): put("End cap, X roller %s, printed" % end, put_at(T.copy(K["x_" + end]), (x, 608.5, 500), (0, -s, 0), (s, 0, 0), (0, 0, 1)), "printed")
    put("X roller, 120x80x5 tube, 163 long", b); put("Ball nut housing DSG16H, X", put_at(T.copy(H), (HX, 616.5, 485), (0, 1, 0), (0, 0, 1), (1, 0, 0)), "black")
    b = put_at(angle(100, 50, 6, -310, -160), (0, 548.5, 274), (0, 1, 0), (0, 0, 1), (1, 0, 0))
    put("X roller bottom, angle 100x50x6, 150 long", cut(b, *[bar("Z", p, 273, 281, 6.5) for p in XL], *[bar("Y", p, 548, 555, 5.04) for p in LOW]))
    for n, up in (("left", "HGW20CC (1) (2)"), ("right", "HGW20CC (3)")): put("X lower block %s, HGW20CC" % n, turned(home(M.itemByName(up)), (-235, 370), 180, "Y"), "black")
    for k, (x, n) in enumerate(((-285, "X home sensor"), (-185, "X chain end")), 1): put("Packer 8 thick, %s, 30x30, printed" % n, cut(box(x-15, x+15, 668.5, 676.5, 470, 500), *[bar("Y", (x, z), 668, 677, 6.5) for z in (477.5, 492.5)]))
    for k, p in enumerate(XB, 1): put("Screw M6x12, X roller to block #%d" % k, screw("Z", p, 465, -1, 6, 12), "black")
    for k, p in enumerate(XL, 1): put("Screw M6x12, X roller bottom to block #%d" % k, screw("Z", p, 274, 1, 6, 12), "black")
    for k, p in enumerate(feet, 1): put("Screw M5x16 countersunk, X housing #%d" % k, screw("Z", p, 460, 1, 5, 16, "csk"), "black")
    for k, (u, w) in enumerate(RING, 1): put("Screw M5x20, X nut #%d" % k, screw("X", (616.5+u, 485+w), HX+30, -1, 5, 20), "black")
    for k, p in enumerate(PLATE, 1): put("Screw M6x30 button, Z plate to X roller #%d" % k, screw("Y", p, 533.5, 1, 6, 30, (10.5, 3.3)), "black"); put("Nut M6 nyloc, Z plate to X roller #%d" % k, nut("Y", p, 553.5, 559.5))
    for k, p in enumerate(LOW, 1): put("Screw M6x20 button, Z plate to X roller bottom #%d" % k, screw("Y", p, 533.5, 1, 6, 20, (10.5, 3.3)), "black")
    for k, p in enumerate(BACK, 1): put("Screw M6x20, %s #%d" % ("X home sensor" if p[0] < -200 else "X chain end", k), screw("Y", p, 680.5 if p[0] < -200 else 681.5, -1, 6, 20), "black")
    print(json.dumps(dict(bodies=C.bRepBodies.count, lumps=[b.name for b in C.bRepBodies if b.lumps.count != 1], secs=round(time.time()-t0))))
'''

CHECK = DATA + r'''
def run(_context):
    t0 = time.time(); doc, D = design(); root = D.rootComponent; comps = comps_of(root); bad = []; M = comps["Machine (unchanged)"].bRepBodies
    if NAME not in comps: print(json.dumps(dict(result="FAIL", bad=["no rollers drawn"]))); return
    G = {b.name: b for b in comps[NAME].bRepBodies}; g = lambda s: next(b for n, b in G.items() if n.startswith(s))
    for stem, n in (("Y roller", 2), ("X roller, ", 1), ("X roller bottom", 1), ("Brace", 2), ("Washer M5", 8), ("Ball nut housing", 3), ("X lower block", 2), ("Packer", 2), ("Screw M6x12, Y roller", 16), ("Screw M6x12, X roller", 16), ("Screw M5x16", 12), ("Screw M5x20", 18),
                    ("Screw M6x20, b", 14), ("Screw M6x12, brace", 8), ("Screw M6x30 button", 6), ("Screw M6x20 button", 5), ("Screw M6x20, X", 4), ("Nut M6 nyloc", 20), ("End cap, Y", 4), ("End cap, X", 2), ("Rod M6x180", 8), ("Washer M6", 16), ("Nut M6, rod", 16)):
        k = sum(x.startswith(stem) for x in G)
        if k != n: bad.append("%s: %d drawn, %d wanted" % (stem, k, n))
    if bad: print(json.dumps(dict(result="FAIL", bad=bad))); return
    want = lambda what, a, b, tol=.03: bad.append("%s: %s, wanted %s" % (what, a, b)) if any(abs(u-v) > tol for u, v in zip(a, b)) else None
    # screw axes: bore of each housing, the ball screw and the nut on one line
    def axis(b, r):
        for f in b.faces:
            if f.geometry.surfaceType == adsk.core.SurfaceTypes.CylinderSurfaceType and abs(f.geometry.radius*10 - r) < .02: return [f.geometry.origin.x*10, f.geometry.origin.y*10, f.geometry.origin.z*10]
    mid = lambda b, k: (lim(b)[2*k] + lim(b)[2*k+1]) / 2
    for h, sc, nu, ks, to in (("Ball nut housing DSG16H, X", "X 1610 Ballscrew", "Body6 (1)", (1, 2), (616.5, 485)), ("Ball nut housing DSG16H, Y left", "Y 1610 Ballscrew", "Body6", (0, 2), (-365, 255)), ("Ball nut housing DSG16H, Y right", "Y 1610 Ballscrew (1)", "Body6 (2)", (0, 2), (365, 255))):
        a = axis(G[h], 14)
        if a is None: bad.append("no 28 bore in " + h); continue
        want(h + " bore", [a[k] for k in ks], to); want(sc, [mid(M.itemByName(sc), k) for k in ks], to); want(nu, [mid(M.itemByName(nu), k) for k in ks], to)
        ax = "X" if ks[0] else "Y"; seat = HX+20 if ks[0] else HY-20; s = 1 if ks[0] else -1
        want(nu + " flange on its housing", [seat+s*10], [lim(M.itemByName(nu))[1 if ks[0] else 2]])
        for u, w in RING:
            q = bar(ax, (to[0]+u, to[1]+w), seat+s*11, seat-s*12, 4)
            if common(q, M.itemByName(nu)) + common(q, G[h]) > .5: bad.append("flange hole and housing hole not in line: " + h)
        for u in (-20, 20):
            for w in (-12, 12):
                p, z = ((HX+w, to[0]+u), 465) if ks[0] else ((to[0]+u, HY+w), 235)
                if common(bar("Z", p, z-6, z+14, 4), G[h]) > .5: bad.append("floor hole and housing hole not in line: " + h)
        tb = g("X roller, ") if ks[0] else g("Y roller " + h.split()[-1])
        if common(away(M.itemByName(nu), 0, 0, -.8), tb) > 1: bad.append("nut flange less than 0.8 above the floor: " + h)
        if sum(common(away(G[h], 0, 0, -.1), b) for b in ([tb] if ks[0] else [b for n, b in G.items() if n.startswith("Washer M5, under Y housing " + h.split()[-1])])) < 15: bad.append("housing does not stand on its seat: " + h)
    # seats: rollers on the blocks, front faces, beam on the rollers
    want("Y roller", lim(g("Y roller left")), [-405, -325, *YR, 230, 310]); want("X roller", lim(g("X roller, ")), [*XR, 548.5, 668.5, 460, 540])
    for n, b in G.items():                                       # end caps: flat on the tube's end, open for the ball screw and the rods, 3 of plastic round each rod
        if not n.startswith("End cap"): continue
        y = " Y " in n; l = lim(b); tb = g("Y roller " + n.split()[4]) if y else g("X roller, "); k = 2 if y else 0; first = n.split(",")[1].split()[-1] in ("front", "left"); ax = "Y" if y else "X"; t = YC if y else XC
        end = lim(tb)[k] if first else lim(tb)[k+1]; f0, f1 = (l[k], l[k]+t) if first else (l[k+1]-t, l[k+1]); want(n[:32] + " on its tube", [f1 if first else f0], [end]); cx = (l[0]+l[1])/2
        ps = [(cx+dx, z) for dx, z in YP(1 if cx > 0 else -1)] if y else []; c = (cx, 255) if y else (616.5, 485); w = [wall(b, ax, p, f0, f1, 3.3) for p in ps]
        if any(common(bar(ax, p, f0-9, f1+9, 6.4), b) > .5 for p in ps): bad.append(n + ": a rod does not pass")
        if ps and min(w) < 3: bad.append("%s: only %.2f of plastic round a rod" % (n, min(w)))
        if common(bar(ax, c, l[k]-1, l[k+1]+1, 17.9), b) > .5: bad.append(n + ": no 1 round the ball screw")
        q = common(away(b, *[(-.1 if (i == k // 2) != 0 and not first else .1) if i == k // 2 else 0 for i in range(3)]), tb)
        if q < 80: bad.append("%s: rests on only %.0f mm2 of its tube" % (n, q*10))
    want("rods", [lim(b)[3]-lim(b)[2] for n, b in G.items() if n.startswith("Rod M6x180")], [180]*8); want("bottom angle", lim(g("X roller bottom")), [-310, -160, 548.5, 648.5, 274, 324])
    for n, z in (("HGW20CC", 230), ("HGW20CC (1)", 230), ("HGW20CC (4)", 230), ("HGW20CC (1) (3)", 230), ("HGW20CC (3)", 460), ("HGW20CC (1) (2)", 460)): want(n + " top", [lim(M.itemByName(n))[5]], [z])
    for n in ("left", "right"): want("lower block", [lim(g("X lower block " + n))[4]], [280])
    want("beam", [lim(comps["Rails and screws (v7C)"].bRepBodies.itemByName("Beam 120x120x8, 810 long"))[4]], [310])
    # blocks stay on their rails over the whole travel: Y 0 to -450, X 0 to +450
    if lim(M.itemByName("HGW20CC (1)"))[2] - 450 < lim(M.itemByName("Y HGR20 Rail"))[2]: bad.append("front Y block leaves its rail")
    if lim(M.itemByName("HGW20CC (1) (2)"))[1] + 450 > lim(M.itemByName("X HGR20 Rail"))[1]: bad.append("X block leaves its rail")
    nose = min(lim(b)[4] for b in M if b.name == "Body1 (27)"); want("nose above the plate, up and down", [nose-165, nose-165-220.5], [255.5, 35], .3)   # used: 35 to 255 (D-562)
    # block threads under the holes; room for a 5 mm key, short arm 28, over every block screw (nut, beam, end caps and rods not there yet: rods go in last)
    U = [(M.itemByName(n), 230, 220.6, 1) for n in ("HGW20CC", "HGW20CC (1)", "HGW20CC (4)", "HGW20CC (1) (3)")] + [(M.itemByName(n), 460, 451.6, 1) for n in ("HGW20CC (3)", "HGW20CC (1) (2)")] + [(g("X lower block " + n), 280, 288.4, -1) for n in ("left", "right")]
    for places, tb, z0 in *[([(cx+dx, y) for dx, y in YB], g("Y roller " + n), 230) for n, cx in (("left", -365), ("right", 365))], (XB, g("X roller, "), 460), (XL, g("X roller bottom"), 280):
        for p in places:
            hits = [1 for b, z, e, s in U if z == z0 and lim(b)[0] < p[0] < lim(b)[1] and lim(b)[2] < p[1] < lim(b)[3] and common(bar("Z", p, z, e, 4.5), b) < .5]
            if len(hits) != 1: bad.append("no block thread under %s at %s" % (tb.name[:24], p))
            z = {230: 240, 460: 471}.get(z0)
            if z and any(common(bar("Z", p, z, z+28, 5.8), G[n]) > .5 for n in G if n != tb.name and not n.startswith(("Screw M6x12", "End cap")) and "rod in " not in n) or z and common(bar("Z", p, z, z+28, 5.8), tb) > .5: bad.append("no room for the key at %s" % (p,))
    # least metal round the holes
    W = {}
    for n, cx in (("left", -365), ("right", 365)):
        tb = g("Y roller " + n); br = g("Brace " + n); feet = [(cx+dx, HY+dy) for dx in (-20, 20) for dy in (-12, 12)]
        W["Y roller " + n] = [wall(tb, "Z", (cx+dx, y), 230, 234, 3.25) for dx, y in YB] + [wall(tb, "Z", p, 233, 234, 2.75) for p in feet] + [wall(tb, "Z", (cx+dx, y), 306, 310, 3.25) for dx, y in TOP+TOE] + [wall(tb, "X", p, cx+(36 if cx > 0 else -40), cx+(40 if cx > 0 else -36), 2.52) for p in SENSOR]
        W["Brace " + n] = [wall(br, "Z", (cx+dx, y), 310, 316, 3.25) for dx, y in TOE] + [wall(br, "Y", (cx+dx, z), 550.5, 556.5, 3.25) for dx, z in FRONT]
    b = g("X roller, "); W["X roller"] = [wall(b, "Z", p, 460, 465, 3.25) for p in XB] + [wall(b, "Z", (HX+dx, 616.5+dy), 463.5, 465, 2.75) for dx in (-12, 12) for dy in (-20, 20)] + [wall(b, "Y", p, 548.5, 553.5, 3.5) for p in PLATE] + [wall(b, "Y", p, 663.5, 668.5, 2.52) for p in BACK] + [wall(b, "Z", (-199.5, 616.5), 460, 465, 19)]
    b = g("X roller bottom"); W["X roller bottom, inner row"] = [wall(b, "Z", p, 274, 280, 3.25) for p in XL if p[1] == 590] + [wall(b, "Y", p, 548.5, 554.5, 2.52) for p in LOW]
    outer = [wall(b, "Z", p, 274, 276, 3.25) for p in XL if p[1] == 643]
    for n, v in W.items():
        if min(v) < 3: bad.append("%s: only %.2f of metal round a hole (number %d)" % (n, min(v), v.index(min(v))))
    if min(outer) < 2: bad.append("bottom angle, outer row: %.2f" % min(outer))
    def why(n, o):
        if n.startswith("Screw M6x12") and ("HGW20CC" in o): return "thread in the block"
        if n.startswith(("Screw M5x16", "Screw M5x20")) and "housing DSG16H" in o: return "thread in the housing"
        if n.startswith("Screw M6x12, brace") and "Beam" in o or n.startswith("Screw M6x20 button") and "X roller bottom" in o or n.startswith("Screw M6x20, X") and "X roller, " in o: return "thread in steel"
        if n.startswith("Rod M6") and o.startswith("Nut M6, rod") and o.split("rod in ")[1].startswith(n.split("rod in ")[1]): return "rod in its nut"
        if n.startswith("Screw M6") and o.startswith("Nut M6") and n.split(", ")[1] == o.split(", ")[1]: return "thread in its nut"
        if n.startswith("Y roller") and any(x in o for x in ("Body1 (92)", "Body2 (36)", "Body3 (27)", "Body4 (25)")): return "thread in steel"
        if n.startswith("X lower block") and "X HGR20 Rail" in o: return "block on its rail, as the maker draws it"
    b2, passed, same = overlaps(comps, NAME, {}, lambda n, o: why(n, o) or why(o, n)); bad += b2
    print(json.dumps(dict(result="FAIL" if bad else "PASS", bad=bad[:60], passed=passed, same_as_v61=same, outer_row_wall=min(outer), bodies=len(G), secs=round(time.time()-t0))))
'''

if __name__ == "__main__":
    if sys.argv[1:] == ["build"]:
        from v7c_hide import hide
        from v7c_move import move
        print(move(MOVED), "v6.1 bodies moved;", Fusion().script(BUILD, read_only=False).strip()); print(hide(HIDE), "v6.1 bodies hidden")
    sys.exit(0 if say(Fusion().script(CHECK)) else 1)
