"""Type_0_v7C, CAD task 7, first half: bench, electronics bay, drain and cables, in the component "Bench (v7C)".

    python -X utf8 tools/fusion/v7c_bench.py check     # changes nothing; stops with FAIL if something is not right
    python -X utf8 tools/fusion/v7c_bench.py build     # draws it again from zero, moves what comes down with it, hides what it replaces

The bench top is at Z 0 (v6.1: 74) and is one 18 ply sheet, not two; the floor stays at Z -711, so the legs are 56 shorter and all that
hangs under the top comes down 56. All sheet parts fit the sheets that are paid for: one 18 ply, the rest 3 mm white sheet.
Back and left side of the wet half are open, stiffened by a diagonal each (v6.1: 12 ply panels). Eight M8 screws from below hold the
cross tubes. Cables: routes of tools/fusion/v6_cable_entry.py, changed for the new heights; the Y chain is gone (D-547), so the bundles end
where the hanging loop will start; the loop itself waits for the owner's hose test
(sums: tools/v7c_loops.py). Four holes of 16 behind the loops take the three hoses (12 across) and the air tubes, one hole of 65 before."""
import json, math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from v7c_lib import COMMON, Fusion, say
from v6_cable_entry import C as RUNS, HI, LO, fil

R = lambda a, b: list(range(a, b+1))
B = json.loads((pathlib.Path(__file__).resolve().parents[2] / "cad/v7c/before_boxes.json").read_text(encoding="utf-8"))
REPLACED = {"bench: 56 lower, one 18 ply top, white sheet for the 12 ply": [1105, 1106, 1107, 1108, 1110, 1111, 1114, 1115, 1116, 1120, 1122, 1125] + R(1128, 1136),
            "bench doors: lower, on the spare 38 x 30 hinges": [575, 576, 577, 578, 579, 580, 581, 583, 584, 585, 586, 587, 588, 589] + R(591, 597),
            "one 500 W supply: three of 250 W come with the UK motor kit": [693, 1061],
            "cables: new heights, no Y chain": R(1544, 1559), "Y chain and its supports: a hanging loop instead (D-547)": R(1536, 1540),
            "brackets of the older cable chains": R(57, 65), "drain pipe: shorter": [1141], "bucket lid: the bucket moves, the drain hole does not": [1138],
            "standoffs of the electronics plate: it stands on timber feet": R(696, 703), "mains trunking on the bench: a low printed cover instead (D-566)": [1566, 1567],
            "old monitor and controls, hidden in v6.1 already": R(599, 689)}
EL = [i for i in R(691, 1075) if i not in (693, 1061) and not 696 <= i <= 703]
MOVED = {"standoffs of the electronics plate, hidden": [(0, 0, 0), R(696, 703)], "electronics, down with the bench top": [(0, 0, -56), [i for i in EL if B[i][7] < 0]], "mini PC, with its plate": [(4, -29, 0), [i for i in EL if B[i][7] > 0]],
         "trunking in the cabinet": [(0, 0, -56), [1560, 1561, 1562, 1563, 1570]], "trunking under the bench top": [(0, 13, -56), [1564, 1565]],
         "mains trunking on the bench, hidden": [(0, 0, 0), [1566, 1567]], "signal trunking on the bench top": [(0, 0, -74), [1568, 1569]], "cable hood, 74 left of its old place: inside the narrower right cover": [(-74, 0, -74), [1543]],
         "pneumatics, on the rear apron left of the coolant bucket": [(-345, -38, 42), R(1076, 1104)], "coolant bucket and pump: 15 forward, 10 left, clear of the pneumatics": [(-10, -15, 0), [1137, 1140]], "drain strainer, onto the floor of the tub": [(0, 0, -22), [1142]], "door pulls": [(0, 0, -56), [582, 590]]}


def runs():
    """[old body name, diameter, points] of every cable."""
    out = []; old = {c[0]: c for c in RUNS}; up = 420.0
    def add(name, pts): n, d, _, r, _, _ = old[name]; q, tight = fil(pts, r); assert tight > .8*r, (n, tight, r); out.append(["%s d %g" % (n, d), d, [[round(v, 2) for v in p] for p in q]])
    # the spindle cable passes right of the hood's hole now, not through where the signal cables rise
    spindle = [(446.5, 35, -145), (486, 40, -94), (483.5, 120, -3.2), *old["Spindle C10"][4][3:]]
    for n, d, _, r, p, _ in RUNS[:4]: add(n, [(q[0]-(74 if i > 3 else 0), q[1], q[2]-56) for i, q in enumerate(p[:6])] + [(q[0]-(74 if i < 2 else 0), q[1], q[2]-74) for i, q in enumerate(p[6:10])] + [(*p[10][:2], up)])
    for n, at in (("X motor C12", (487.5, 736)), ("Z motor C15", (479.7, 735)), ("Gantry earth C42", (474.5, 741.5)), ("Spindle C10", (500, 741))):
        p = [(x, 664. if y == 652 else y, z-56) for x, y, z in (spindle if n == "Spindle C10" else old[n][4])]; add(n, p[:-3] + [(*at, p[-3][2]), (*at, up)])
    p = old["Flow switch C60"][4]; add("Flow switch C60", [(q[0]-(74 if 3 < i < 8 else 68 if i == 10 else 0), q[1], q[2]-(56 if i < 6 else 74)) for i, q in enumerate(p)])
    p = old["Console C30"][4]; add("Console C30", [(q[0]-(74 if i > 3 else 0), q[1], q[2]-(56 if i < 6 else 74)) for i, q in enumerate(p[:-1])] + [(431, -44, 45), (463, -60, 109)])
    for n in ("Y1 encoder C51", "Y2 encoder C52"): add(n, [(x, y, z-56 if z < 0 else z) for x, y, z in old[n][4]])
    add("Y1 motor C13", [(-55, 103.5, -157.5), (-55, 103.5, -120.8), (-300, 103.5, -120.8), (-360, 145, -120.8), (-360, 145, 107), (-356, 190, 107)])
    add("Y2 motor C14", [(-14, 111, -157.5), (-14, 111, -122), (60, 112, -124), (245, 112, -124), (272, 112, -111.5), (317, 145, -111.5), (360, 145, -111.5), (360, 145, 107), (356, 190, 107)])
    # mains, away from everything else: C02 comes up through a hole of its own behind the console, straight under the isolator. The lead C01 starts at the inlet
    # in the back of the bench, runs under the top beside the right apron and comes up next to C02 (D-567)
    add("Mains, isolator to cabinet C02", [(150, 91.7, -169), (150, 91.7, -130.5), (425, 91.7, -130.5), (525, 91.7, -165), (525, -46, -165), (525, -46, 85)])
    add("Mains lead from the wall C01", [(470, 748, -150), (470, 690, -150), (550, 620, -100), (550, 540, -60), (550, 100, -60), (503, 40, -60), (503, -46, -60), (503, -46, 85)])
    return out



def apart(R=None):
    """Least distance, surface to surface, from a power cable to a signal cable, outside the electronics bay (behind Y 153 or above the bench). Not Y1 and Y2: motor and encoder cable share a frame tube, 9 apart (D-508)."""
    R = R or runs(); P = {}; kind = {c[0]: c[5] for c in RUNS}
    for n, d, pts in R:
        if n.startswith(("Y1", "Y2")): continue
        q = []
        for a, b in zip(pts, pts[1:]):
            k = max(1, int(math.dist(a, b)/3)); q += [[a[j]+(b[j]-a[j])*m/k for j in range(3)] for m in range(k+1)]
        P[n] = (kind[n.rsplit(" d ", 1)[0]], d, [v for v in q if v[1] > 153 or v[2] > -18])
    return min((math.dist(a, b)-(d+e)/2, n, m, [round(v) for v in a]) for n, (k, d, A) in P.items() if k == "P" for m, (h, e, C) in P.items() if h == "S" for a in A for b in C if abs(a[0]-b[0]) < 90 and abs(a[1]-b[1]) < 90)


# name, box, look. CLS timber must come out 38 x 63 or 38 x 89 (a leg: two of those)
BOXES = [
    ("Shelf ledge", None, None),   # v6.1's shelf, ledges, lower rails and feet stay
    *[("Leg %s, 2 x CLS 38x89, 663 long" % n, (x, x+76, y, y+89, -681, -18), "wood") for n, x, y in (("left front", -413, -100), ("left rear", -413, 709), ("right front", 534, -100), ("right rear", 534, 709))],
    ("Apron front, CLS 38x89, 871 long", (-337, 534, -100, -62, -107, -18), "wood"), ("Apron rear, CLS 38x89, 871 long", (-337, 534, 760, 798, -107, -18), "wood"),
    ("Apron left, CLS 38x89, 720 long", (-413, -375, -11, 709, -107, -18), "wood"), ("Apron right, CLS 38x89, 720 long", (572, 610, -11, 709, -107, -18), "wood"),
    ("Joist left, 2 x CLS 38x89, 822 long", (-337, -261, -62, 760, -107, -18), "wood"), ("Joist right, 2 x CLS 38x89, 822 long", (327, 403, -62, 760, -107, -18), "wood"),
    ("Block over the partition, CLS 38x89, 588 long", (-261, 327, 153, 191, -107, -18), "wood"), ("Block over the partition, CLS 38x89, 169 long", (403, 572, 153, 191, -107, -18), "wood"),
    ("Block over the partition, CLS 38x89, 38 long", (-375, -337, 153, 191, -107, -18), "wood"),
    ("Batten behind the partition, CLS 38x63, 947 long", (-375, 572, 153, 191, -170, -107), "wood"), ("Batten on the shelf, CLS 38x63, 871 long", (-337, 534, 87, 150, -591, -553), "wood"),
    ("Side infill 1, CLS 38x89, 268 long", (572, 610, -11, 78, -375, -107), "wood"), ("Side infill 2, CLS 38x89, 268 long", (572, 610, 78, 167, -375, -107), "wood"),
    ("Partition, 3 white sheet, 985 x 484", (-413, 572, 150, 153, -591, -107), "white"), ("Back of the bench, 12 ply, 1047 x 663", (-437, 610, 798, 810, -681, -18), "wood"), ("Left side of the bench, 12 ply, 898 x 663", (-437, -425, -100, 798, -681, -18), "wood"),
    *[("Packer %s, 12 ply, %d x 63" % (n, max(y1-y0, z1-z0)), (-425, -413, y0, y1, z0, z1), "wood") for n, y0, y1, z0, z1 in (("front", -100, -37, -681, -18), ("rear", 735, 798, -681, -18), ("top", -37, 735, -81, -18), ("bottom", -37, 735, -681, -618))],
    ("Electronics plate, 18 ply, 820 x 310", (-318, 502, 129, 147, -446, -136), "wood"), ("Face of the electronics plate, 3 white sheet, 820 x 310", (-318, 502, 126, 129, -446, -136), "white"),
    ("Foot of the electronics plate 1, CLS 38x63, 107 long", (-280, -217, 109, 147, -553, -446), "wood"), ("Foot of the electronics plate 2, CLS 38x63, 107 long", (400, 463, 109, 147, -553, -446), "wood"),
    ("Electronics door left, 18 ply, 432 x 480", (-335, 97, -100, -82, -589, -109), "wood"), ("Electronics door right, 18 ply, 432 x 480", (100, 532, -100, -82, -589, -109), "wood"),
    ("Sump door, 12 ply, 538 x 498", (598, 610, 169, 707, -607, -109), "wood"),
    ("Door stop front, 18 ply", (48, 149, -82, -64, -125, -107), "wood"), ("Door stop side, 18 ply", (580, 598, 167, 185, -609, -107), "wood"),
    ("ROOM for the box on the mains inlet, 60 x 50 x 60", (440, 500, 748, 798, -180, -120), "white"),
    # room for the supplies: outside size on the maker's page (LE-250-48, 215 x 115 x 30), on edge, 20 apart; not the real shape
    *[("ROOM for 48 V supply LE-250-48 #%d, 215 x 115 x 30" % (k+1), (58, 273, 11, 126, -441+50*k, -411+50*k), "white") for k in range(3)],
][1:]

DATA = COMMON + r'''
NAME = "Bench (v7C)"
BOXES = json.loads(%(boxes)r); RUNS = json.loads(%(runs)r)
LEAD = (354, 145, 28)   # the Y2 motor cable bends inside this one
CROSS = [85, 285, 385, 590]; HOLD = [(x, y) for x in (-356, 270) for y in CROSS]                                        # hold-down screws of the cross tubes
TOPHOLES = [(0, 660, 65), (456, 80, 65), (489, 740, 35), (525, -46, 14), (503, -46, 14)] + [(x, y, 16) for x, y in ((418, 724), (418, 748), (438, 748), (458, 748))] + [(-360, 35, 14), (-360, 145, 14), (360, 35, 14), LEAD] + [(x, y, 9) for x, y in HOLD]
OUTLET, FAN = (70, -250), (78, -475)          # Y and Z: middle of the four 65 holes in the left side, under one grille; middle of the filter fan E18 at the right, blowing in
PIN = {"left": (-336, -104.5), "right": (533, -104.5), "side": (614.5, 708)}                                             # hinge pins of the bench doors
'''

BUILD = DATA + r'''
def run(_context):
    t0 = time.time(); doc, D = design(); doc.activate(); root = D.rootComponent; comps = comps_of(root); M = comps["Machine (unchanged)"].bRepBodies
    old = next(c for n, c in comps.items() if n.startswith("Bench (1035")).bRepBodies; enc = next(c for n, c in comps.items() if n.startswith("Enclosure (smaller")).bRepBodies
    steel, white, wood = M.itemByName("YFrame Tubing").appearance, M.itemByName("Left Y Splash Shield 5mm PVC").appearance, None
    look = dict(steel=steel, white=white, wood=paint(D), black=enc.itemByName("Hinge 2020 38x30 (Vendor Drawing):2").appearance); C = fresh(root, NAME)
    def put(name, b, a="steel"):
        n = C.bRepBodies.add(b); n.name = name
        a = look[a] if isinstance(a, str) else a
        if a: n.appearance = a
        return n
    for name, b, a in BOXES:
        q = box(*b)
        if name.startswith("Joist right"): cut(q, rod(360, 35, -110, -10, 14), rod(*LEAD[:2], -110, -10, LEAD[2]))
        if "169 long" in name: cut(q, lay(rod(0, 0, 150, 195, 35), "Y", 473.5, -54.5), lay(rod(0, 0, 150, 195, 14), "Y", 550, -60))
        # back: hose of the compressor, which stands outside, and the mains inlet (cut-out of IEC C14, 28 x 20: read the maker's drawing first). Air for the electronics: in at the right, out at the left
        if name.startswith("Back of"): cut(q, lay(rod(0, 0, 790, 815, 30), "Y", -181, -120), box(456, 484, 790, 815, -160, -140))
        if name.startswith("Left side"): cut(q, *[lay(rod(0, 0, -440, -420, 65), "X", OUTLET[0]+37*a, OUTLET[1]+37*b_) for a in S2 for b_ in S2])
        put(name, q, a)
    for b in old:
        if b.name in ("Side Rail L", "Side Rail R", "Front Rail (38x63)", "Rear Rail (38x63)", "Lower Shelf (18mm Ply)"): b.appearance = look["wood"]
    top = box(-437, 610, -100, 810, -18, 0); cut(top, *[rod(x, y, -20, 2, d) for x, y, d in TOPHOLES]); put("Bench top, 18 ply, 1047 x 910", top, "wood")
    # right: a printed box in the place of timber, 178 x 234 x 38, holds the filter fan and closes the end of the partition. left: a printed grille over the four holes
    y, z = FAN; q = cut(box(572, 610, -11, 167, -609, -375), box(571, 606, -7, 148, -605, -379), box(600, 611, y-62, y+62, z-62, z+62)); put("Fan panel, right side of the bench, printed, 178 x 234 x 38", q, "black")
    put("ROOM for filter fan E18 (9803-230): frame 148.5 square, body 122 square, 60 deep", join(box(610, 618, y-74.25, y+74.25, z-74.25, z+74.25), box(550, 610.1, y-61, y+61, z-61, z+61)), "black")
    y, z = OUTLET; q = cut(box(-445, -437, y-85, y+85, z-85, z+85), box(-446, -436, y-77, y+77, z-77, z+77)); join(q, *[box(-445, -437, y-78, y+78, z-66+16*k, z-62+16*k) for k in range(9)]); put("Grille over the air outlet, left side of the bench, printed, 170 x 170 x 8", q, "black")
    # hinges: the six 38 x 30 that the enclosure leaves over
    leaf, pin = "Hinge 2020 38x30 (Vendor Drawing):2", "Hinge 2020 38x30 (Vendor Drawing):2 (1)"
    for side, dx in (("left", -11), ("right", 858)):
        for k, z in enumerate((-525, -173)):
            for n in (leaf, pin): put("Hinge 38x30, electronics door %s %d%s" % (side, k+1, " pin" if n == pin else ""), away(home(enc.itemByName(n)), dx, 0, z-220), enc.itemByName(n).appearance)
    for k, z in enumerate((-540, -176)):
        for n in (leaf, pin):
            q = away(home(enc.itemByName(n)), 325, 100, z-220); q = turned(q, (0, 0), 90); put("Hinge 38x30, sump door %d%s" % (k+1, " pin" if n == pin else ""), away(q, 610, 708, 0), enc.itemByName(n).appearance)
    # cross tubes held down from below: M8 x 30, big washer, thread in the tube's 4 mm wall
    for k, (x, y) in enumerate(HOLD):
        put("Bolt M8x30, bench to cross tube #%d" % (k+1), join(rod(x, y, -20, 10, 8), hexagon(x, y, 13, -25.3, -20))); put("Washer M8 24 wide, bench to cross tube #%d" % (k+1), cut(rod(x, y, -20, -18, 24), rod(x, y, -21, -17, 8.4)))
    # drain: the strainer's skirt goes through the floor into a printed collar, sealed under the sheet; the pipe ends inside the collar
    q = cut(rod(0, 660, 58, 80, 70), box(-40, 40, 600, 631, 50, 90), rod(0, 660, 50, 74, 41.4), rod(0, 660, 73.9, 90, 48.6))
    s = [(21*sx, 660+21*sy) for sx in S2 for sy in S2]; cut(q, *[rod(x, y, 66, 90, 2.5) for x, y in s]); put("Drain collar, printed", q, "white")
    put("Lid of the coolant bucket, 330 across, holes 65 for drain and pump", cut(rod(50, 585, -276, -273, 330), rod(0, 660, -277, -272, 65), rod(91, 544, -277, -272, 65)), "white")
    put("Drain pipe 41 outside, 330 long", cut(rod(0, 660, -256, 74, 41), rod(0, 660, -257, 75, 37)), "white")
    for k, (x, y) in enumerate(s): put("Screw M3x16 countersunk, drain collar #%d" % (k+1), join(rod(x, y, 69, 83.5, 3), T.createCylinderOrCone(P(x/10, y/10, 8.35), .15, P(x/10, y/10, 8.5), .3)))
    cab = {b.name: b.appearance for n, c in comps.items() if n.startswith(("Signal cables", "Power cables")) for b in c.bRepBodies}
    for name, d, pts in RUNS:
        q = None
        for i, (a, e) in enumerate(zip(pts, pts[1:])):
            s = T.createCylinderOrCone(P(*(v/10 for v in a)), d/20, P(*(v/10 for v in e)), d/20); q = s if q is None else join(q, s)
            if i < len(pts)-2: join(q, T.createSphere(P(*(v/10 for v in e)), d/20))
        put("Cable " + name, q, cab[name])
    print(json.dumps(dict(bodies=C.bRepBodies.count, lumps=[b.name for b in C.bRepBodies if b.lumps.count != 1], secs=round(time.time()-t0))))
'''

CHECK = DATA + r'''
def run(_context):
    t0 = time.time(); doc, D = design(); root = D.rootComponent; comps = comps_of(root); bad = []
    if NAME not in comps: print(json.dumps(dict(result="FAIL", bad=["no bench drawn"]))); return
    mine = {b.name: b for b in comps[NAME].bRepBodies}; L = {n: lim(b) for n, b in mine.items()}
    if len(mine) != len(BOXES) + 1 + 12 + 16 + 7 + 3 + len(RUNS): bad.append("%d bodies" % len(mine))
    # sizes: real timber, tubes stand on the top, floor where it was, inside 1035 x 910
    for n, l in L.items():
        s = sorted((l[1]-l[0], l[3]-l[2], l[5]-l[4]))
        if "CLS 38x" in n and not n.startswith("Brace"):
            w = float(n.split("CLS 38x")[1].split(",")[0]); long = float(n.split(", ")[-1].split()[0])
            if sorted(round(v) for v in s) != sorted((76 if "2 x" in n else 38, w, long)): bad.append("not a CLS size: %s %s" % (n, s))
        if not n.startswith(("Cable", "Hinge", "ROOM for filter fan", "Grille over")) and (l[0] < -437.01 or l[1] > 610.01 or l[2] < -100.01 or l[3] > 810.01): bad.append("outside 1047 x 910: " + n)
        if mine[n].lumps.count != 1: bad.append("in pieces: " + n)
    # overlaps
    def ok(n, o): return why(n, o) or why(o, n)
    def why(n, o):
        if n.startswith("Cable Mains lead") and o.find("ROOM for the box on the mains") >= 0: return "mains lead in its box"
        if n.startswith("Bolt M8x30") and "Cross tube" in o: return "thread in the cross tube"
        if n.startswith("Screw M3x16") and o.startswith("Drain collar"): return "thread in the collar"
        if n.startswith("Hinge") and o == n + " pin": return "hinge and its own pin, as the maker draws it"
        if n.startswith("Cable") and "GF-DIN" in o: return "cable in its trunking"
        if n.startswith("Cable") and "Mains" in n and "Isol" in o: return "cable in the isolator"
    b2, passed, same = overlaps(comps, NAME, {}, ok); bad += b2
    # doors open to 100 degrees, past everything that does not turn with them
    all_ = [(cn[:7]+": "+b.name, b, lim(b)) for cn, b in shown(comps)]
    for side, part, way in (("left", "Electronics door left", -1), ("right", "Electronics door right", 1), ("side", "Sump door", 1)):
        n0 = next(n for n in mine if n.startswith(part)); goes = [mine[n0]]
        for cn, b, l in all_:
            if "Pull" in cn and near(l, L[n0], .5): goes.append(b)
        for deg in (3, 15, 45, 90, 100):
            for g in goes:
                q = turned(g, PIN[side], way*deg); k = lim(q)
                for cn, b, l in all_:
                    if any(b.name == h.name for h in goes) or "inge" in b.name or not near(k, l): continue
                    v = common(q, b)
                    if v > 5: bad.append("%s open %d degrees hits %s: %.0f mm3" % (n0[:22], deg, cn[:50], v))
    # air hose of the compressor, 20 thick, from behind to the inlet side of the filter regulator
    hose = join(lay(rod(0, 0, 726, 900, 20), "Y", -181, -120), T.createSphere(P(-18.1, 72.6, -12), 1), rod(-181, 726, -120, -82, 20), T.createSphere(P(-18.1, 72.6, -8.2), 1), lay(rod(0, 0, -181, -140, 20), "X", 726, -82)); k = lim(hose)
    for cn, b, l in all_:
        if near(k, l) and common(hose, b) > 1: bad.append("air hose hits " + cn[:60])
    for x, y in HOLD:
        if common(rod(x, y, -.5, 4.5, 6.6), next(b for b in comps["Bed (v7C)"].bRepBodies if b.name.startswith("Cross tube") and lim(b)[2] < y < lim(b)[3])) > 1: bad.append("no M8 hole in the cross tube at X %d Y %d" % (x, y))
    print(json.dumps(dict(result="FAIL" if bad else "PASS", bad=bad[:60], passed=passed, same_as_v61=same, bodies=len(mine), secs=round(time.time()-t0))))
'''

if __name__ == "__main__":
    fill = lambda s: s.replace("%(boxes)r", repr(json.dumps(BOXES))).replace("%(runs)r", repr(json.dumps(runs())))
    if sys.argv[1:] == ["build"]:
        from v7c_hide import hide
        from v7c_move import move
        print(move(MOVED), "v6.1 bodies moved;", Fusion().script(fill(BUILD), read_only=False).strip()); print(hide(REPLACED), "v6.1 bodies hidden")
    g = apart(); print("  power to signal, outside the electronics bay: %.1f, %s / %s at %s" % tuple(g)); near = g[0] < 23
    if near: print("  BAD: power less than 23 from signal")
    sys.exit(0 if say(Fusion().script(fill(CHECK))) and not near else 1)
