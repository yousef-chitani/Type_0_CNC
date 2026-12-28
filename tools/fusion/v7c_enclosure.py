"""Type_0_v7C, CAD task 7, second half: timber frame, kerb, white panels, locker lid and right bay, in "Enclosure (v7C)".

    python -X utf8 tools/fusion/v7c_enclosure.py check     # changes nothing; stops with FAIL if something is not right
    python -X utf8 tools/fusion/v7c_enclosure.py build     # draws it again from zero, moves what comes along, hides what it replaces

Outside stays 1035 x 910 (X -425 to 610, Y -100 to 810); the top is at Z 884 (v6.1: 894). CLS 38 x 63 is only cut square to length.
White sheet is 3 thick and goes on the outside of the timber, so the timber stops 3 inside. The bellows, hinges, handles and the whole
console are v6.1's; the front doors are drawn again, 4 thick. The kerb is the bottom rail: 63 high, because the machine now stands 74 lower. Left of the bed there is no room for
a kerb (the cross tubes reach X -408), so the left wall stands on four blocks between them."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from v7c_lib import COMMON, Fusion, say
from v7c_nest import SHEETS

R = lambda a, b: list(range(a, b+1))
REPLACED = {"enclosure panels: other sizes, on timber": [515, 516, 517, 519, 520, 521, 522, 531, 532, 533, 566, 567, 570, 571, 572, 574],
            "control panel and arm plate: on the front of the timber": [1206, 1279], "tool locker lid and its parts: 18 right, 10 lower": R(1505, 1530),
            "mini PC screws: 25 long for the 18 ply": [1541, 1542], "front doors: 4 mm, not 6": [527, 529]}
MOVED = {"drip lip, onto the kerb": [(0, 0, -31), [514]], "front doors, handles, hinges, interlock": [(0, 3, -31), [518, 528, 530] + R(549, 560)], "LED bar": [(0, 0, -1), [573]],
         "control panel parts": [(0, -22, 0), R(1145, 1205) + R(1207, 1210)], "monitor, arm, keyboard": [(0, -35, 0), R(1211, 1278) + R(1280, 1504)], "mini PC screws, hidden": [(0, 0, 0), [1541, 1542]], "front doors, hidden": [(0, 0, 0), [527, 529]]}


def cls(name, x0, x1, y0, y1, z0, z1): return ["%s, CLS 38x63, %g long" % (name, max(x1-x0, y1-y0, z1-z0)), [x0, x1, y0, y1, z0, z1], "wood"]
def acm(name, a, b, *box): return ["White %s, %g x %g" % (name, a, b), list(box), "white"]

BOXES = [
    cls("Post front left", -388, -325, -97, -59, 0, 843), cls("Post front right", 325, 388, -97, -59, 0, 843), cls("Post rear left", -363, -325, 744, 807, 0, 843),
    cls("Post rear right", 325, 388, 769, 807, 0, 843), cls("Post outer rear left", -422, -384, 744, 807, 0, 843), cls("Bay post front", 569, 607, -97, -34, 0, 474), cls("Bay post rear", 569, 607, 744, 807, 0, 474),
    cls("Top rail front", -422, 363, -97, -34, 843, 881), cls("Top rail rear", -422, 363, 744, 807, 843, 881),
    *[cls("Top rail %s" % n, x, x+38, -34, 744, 818, 881) for n, x in (("outer left", -422), ("left", -363), ("right", 325))],
    *[cls("Middle rail %s" % n, x, x+38, -59, y, 520, 583) for n, x, y in (("left", -363, 744), ("right", 325, 769))],
    cls("Bay rail right", 569, 607, -97, 807, 474, 537), cls("Bay rail front", 388, 569, -97, -59, 474, 537), cls("Bay rail rear", 363, 569, 769, 807, 474, 537),
    cls("Kerb front", -321.5, 321.5, -97, -59, 0, 63), cls("Kerb rear", -321.5, 321.5, 769, 807, 0, 63), cls("Kerb bay front", 388, 569, -97, -59, 0, 63), cls("Kerb bay rear", 363, 569, 769, 807, 0, 63),
    cls("Kerb right", 569, 607, -34, 744, 0, 63), *[cls("Block %d under the left wall" % k, -422, -384, a, b, 0, 63) for k, (a, b) in enumerate(((-57, 38), (131, 239), (431, 544), (636, 744)), 1)],
    acm("left wall", 904, 881, -425, -422, -97, 807, 0, 881), acm("roof", 910, 788, -425, 363, -100, 810, 881, 884), acm("front left strip", 881, 79, -425, -346, -100, -97, 0, 881),
    acm("inner upper wall left", 844, 307, -325, -322, -75, 769, 536, 843), acm("inner upper wall right", 844, 307, 322, 325, -75, 769, 536, 843),
    acm("lower cheek 1", 270, 75, -324.8, -321.8, -76, -1, 0, 270), acm("lower cheek 2", 270, 75, 321.8, 324.8, -76, -1, 0, 270), acm("lower cheek 3", 270, 75, -324.8, -321.8, 711, 786, 0, 270), acm("lower cheek 4", 270, 75, 321.8, 324.8, 711, 786, 0, 270),
    acm("bay roof", 866, 244, 363, 607, -59, 807, 537, 540), acm("bay side door", 830, 430, 607, 610, -60, 770, 54, 484),
    *[["Ledge %d under the bay roof, printed" % k, [363, 378, y, y+40, 522, 537], "white"] for k, y in enumerate((0, 335, 670), 1)],
    *[["Packer behind bay door hinge %d, 3 white sheet" % k, [607, 610, 771.5, 791.5, z-15, z+15], "white"] for k, z in ((1, 140), (2, 400))],
    *[["French Door %s, 4 mm polycarbonate, 776 x 323" % n, [x, x+323, -97, -93, 65, 841], "clear"] for n, x in (("Left", -325), ("Right", 2))],      # outside face as v6.1's, for hinges and handles
]

DATA = COMMON + r'''
NAME = "Enclosure (v7C)"; BOXES = json.loads(%(boxes)r)
PIN0, PIN = (350, 894), (368, 884); TILT = math.degrees(math.atan2(PIN[1]-540, 612-PIN[0]) - math.atan2(PIN0[1]-540, 612-PIN0[0])); FRONT = 62     # locker lid: pin, new pin, steeper by, front strut back by
LOCK = ["Locker lid pull", "Lid hinge 38x30, leaf on the rail", "Lid hinge 38x30, leaf on the lid", "Lid hinge pin", "Lid hinge 38x30, leaf on the rail (1)", "Lid hinge 38x30, leaf on the lid (1)", "Lid hinge pin (1)"] + [
    "%s, %s" % (n, s) for s in ("front", "back") for n in ("Strut bracket on the post, PETG", "Strut bracket under the lid, PETG", "Ball stud 10 mm, post", "Ball stud 10 mm, lid", "Gas strut GS235-050N tube 15", "Gas strut rod 6", "Strut end socket (approx)")] + ["Strut end socket (approx), front (1)", "Strut end socket (approx), back (1)"]
'''

BUILD = DATA + r'''
def run(_context):
    t0 = time.time(); doc, D = design(); doc.activate(); root = D.rootComponent; comps = comps_of(root); M = comps["Machine (unchanged)"].bRepBodies
    of = lambda s: next(c for n, c in comps.items() if n.startswith(s)).bRepBodies
    enc, con, loc, cha = of("Enclosure (smaller"), of("Console A"), of("Tool locker"), of("Cable chains")
    look = dict(white=M.itemByName("Left Y Splash Shield 5mm PVC").appearance, wood=of("Bench (1035").itemByName("Side Apron L").appearance, printed=cha.itemByName("X chain fixed end support (PETG)").appearance, clear=enc.itemByName("PC French Door Left (6mm)").appearance); C = fresh(root, NAME)
    def put(name, b, a):
        n = C.bRepBodies.add(b); n.name = name; a = look[a] if isinstance(a, str) else a
        if a: n.appearance = a
        return n
    for name, b, a in BOXES: put(name, box(*b), "printed" if "printed" in name else a)
    put("White rear wall, 788 x 881", box(-425, 363, 807, 810, 0, 881), "white")
    put("White bay rear, 537 x 247", cut(box(363, 610, 807, 810, 0, 537), lay(rod(0, 0, 800, 820, 20), "Y", 540, 72)), "white")
    for k in range(4): put("Corner strip %d, front left, printed" % (k+1), join(box(-422, -407, -97, -94, 3+210*k, 210+210*k), box(-422, -419, -97, -82, 3+210*k, 210+210*k)), "printed")
    # control panel: v6.1's holes, 19 narrower on the left, 35 longer at the bottom so that it screws to the kerb
    old = con.itemByName("Control panel 284x222x5, one piece"); q = cut(away(old, 0, -22, 0), box(300, 345, -110, -90, 0, 400)); join(q, box(345, 610, -102, -97, 40, 76)); put("Control panel, 5 acrylic, 265 x 257", q, old.appearance)
    # monitor arm plate: 18 ply on the front of the timber, holes of the old plate
    old = con.itemByName("Arm mounting plate, 12 mm ply 284x221"); l = lim(old); plugs = cut(box(l[0], l[1], l[2]+.01, l[3]-.01, l[4], l[5]), old); q = box(345, 607, -115, -97, 300, 537)
    if plugs.volume*1000 > 1: cut(q, away(plugs, 0, -35, 0), away(plugs, 0, -29.02, 0))
    for b in (cha.itemByName("M3x20 pan head + 9 mm washer, mini PC 1"), cha.itemByName("M3x20 pan head + 9 mm washer, mini PC 2")):
        l = lim(b); x, z = (l[0]+l[1])/2+4, (l[4]+l[5])/2; cut(q, lay(rod(0, 0, -120, -90, 3.4), "Y", x, z)); put("M3x25 pan head + 9 mm washer, " + b.name[-9:], join(away(b, 4, -35, 0), lay(rod(0, 0, -97, -90.8, 3), "Y", x, z)), b.appearance)
    put("Monitor arm plate, 18 ply, 262 x 237", q, "wood")
    # locker: the whole group of v6.1 moves with its hinge pin and leans TILT more, so that the lid still ends at the bay's right edge
    dx, dz = PIN[0]-PIN0[0], PIN[1]-PIN0[1]
    def lean(name):
        if "leaf on the rail" in name: return away(loc.itemByName(name), dx, 0, dz)
        return turned(away(loc.itemByName(name), dx, FRONT if name.endswith((", front", ", front (1)")) else 0, dz), PIN, TILT, "Y")
    q = lean("Locker lid, 3 mm ACM, 910x436"); f = max((f for f in q.faces), key=lambda f: f.area); n = f.geometry.normal; n = (n.x, n.z) if n.x > 0 else (-n.x, -n.z); d = (n[1], -n[0])
    vs = [(v.geometry.x*10, v.geometry.z*10) for v in q.vertices]; along = lambda v: v[0]*d[0]+v[1]*d[1]; out = lambda v: v[0]*n[0]+v[1]*n[1]; a0, h0, h1 = min(map(along, vs)), min(map(out, vs)), max(map(out, vs))
    def slab(a, b, u, w):      # from a to b down the slope, u to w outwards
        m, k = (a+b)/2, (u+w)/2; return T.createBox(adsk.core.OrientedBoundingBox3D.create(P((d[0]*m+n[0]*k)/10, 35.5, (d[1]*m+n[1]*k)/10), V(d[0], 0, d[1]), V(0, 1, 0), (b-a)/10, 200, (w-u)/10))
    put("White locker lid, 910 x 417", cut(q, slab(a0+417, a0+700, h0-50, h1+50)), "white")
    for name, y, x in (("front, 341 x 264", -100, 346), ("back, 341 x 247", 807, 363)): put("White locker triangle " + name, cut(box(x, 610, y, y+3, 540, 881), slab(a0-300, a0+900, h0-.5, h0+600)), "white")
    for name in LOCK:
        q = lean(name)
        if name.startswith("Strut bracket on the post"):    # printed: back made flat on the timber again
            k = lim(q); join(q, box(362, 366, k[2], k[3], k[4]+4, k[5]-4)); cut(q, box(340, 363, k[2]-1, k[3]+1, k[4]-5, k[5]+5))
        put("Locker: " + name, q, loc.itemByName(name).appearance)
    for k, z in enumerate((140, 400)):       # hinges of the bay door: the last two 38 x 30
        for n in ("Hinge 2020 38x30 (Vendor Drawing):2", "Hinge 2020 38x30 (Vendor Drawing):2 (1)"):
            put("Hinge 38x30, bay door %d%s" % (k+1, " pin" if n.endswith("(1)") else ""), away(turned(away(home(enc.itemByName(n)), 325, 100, z-220), (0, 0), 90), 610, 771, 0), enc.itemByName(n).appearance)
    print(json.dumps(dict(bodies=C.bRepBodies.count, tilt=round(TILT, 2), lumps=[b.name for b in C.bRepBodies if b.lumps.count != 1], secs=round(time.time()-t0))))
'''

CHECK = DATA + r'''
def run(_context):
    t0 = time.time(); doc, D = design(); root = D.rootComponent; comps = comps_of(root); bad = []
    if NAME not in comps: print(json.dumps(dict(result="FAIL", bad=["no enclosure drawn"]))); return
    mine = {b.name: b for b in comps[NAME].bRepBodies}; L = {n: lim(b) for n, b in mine.items()}; loc = next(c for n, c in comps.items() if n.startswith("Tool locker")).bRepBodies
    want = len(BOXES) + 2 + 4 + 1 + 3 + 3 + len(LOCK) + 4
    if len(mine) != want: bad.append("%d bodies, %d wanted" % (len(mine), want))
    for n, l in L.items():
        s = sorted(round(v, 1) for v in (l[1]-l[0], l[3]-l[2], l[5]-l[4]))
        if "CLS" in n and s != sorted([38, 63, float(n.split(", ")[-1].split()[0])]): bad.append("not a CLS size: %s %s" % (n, s))
        if n.startswith("White") and "lid" not in n and s != sorted([3, *(float(v) for v in n.split(", ")[-1].split(" x "))]): bad.append("not its size: %s %s" % (n, s))
        if n.startswith(("White", "Post", "Top", "Middle", "Kerb", "Bay", "Block")) and (l[0] < -425.01 or l[1] > 612.6 or l[2] < -100.01 or l[3] > 810.01 or l[4] < -.01 or l[5] > 887): bad.append("outside the enclosure: %s %s" % (n, l))
        if mine[n].lumps.count != 1: bad.append("in pieces: " + n)
    was = next(c for n, c in comps.items() if n.startswith("Console A")).bRepBodies.itemByName("Control panel 284x222x5, one piece")
    def why(n, o):
        if n.startswith("Control panel") and o.startswith("Console") and common(away(was, 0, -22, 0), next(b for b in comps[next(c for c in comps if c.startswith("Console A"))].bRepBodies if b.name == o.split(": ", 1)[1])) > 1: return "control panel parts, as in v6.1"
        if n.startswith("Hinge") and o == n + " pin": return "hinge and its own pin, as the maker draws it"
        if n.startswith("Locker: ") and o.startswith("Locker: "):
            if common(loc.itemByName(n[8:]), loc.itemByName(o[8:])) > 1: return "locker parts, as in v6.1"
        if n.startswith("M3x25") and "NUC" in o: return "thread in the mini PC"
        if n.startswith("White lower cheek") and "Bellows" in o: return "bellows glued to the cheek"
    b2, passed, same = overlaps(comps, NAME, {}, lambda n, o: why(n, o) or why(o, n)); bad += b2
    # what opens: doors to 100 degrees, lid up to 60; the two gas struts change length then, so they are left out
    all_ = [(cn[:9]+": "+b.name, b, lim(b)) for cn, b in shown(comps)]
    pick = lambda *s: [b for cn, b, l in all_ if any(k in b.name for k in s)]
    turns = [("left door", pick("French Door Left", "Handle Left"), (-325, -101.5), "Z", -1, (2, 10, 40, 80, 100)), ("right door", pick("French Door Right", "Handle Right"), (325, -101.5), "Z", 1, (2, 10, 40, 80, 100)),
             ("bay side door", pick("bay side door"), (614.5, 771), "Z", 1, (3, 10, 40, 80, 100)), ("locker lid", pick("White locker lid", "Lid pull", "Locker lid pull"), PIN, "Y", -1, (2, 10, 30, 54, 70))]
    for what, goes, pin, axis, way, degs in turns:
        if not goes: bad.append("missing: " + what)
        for deg in degs:
            for g in goes:
                q = turned(g, pin, way*deg, axis); k = lim(q)
                for cn, b, l in all_:
                    if any(b.name == h.name for h in goes) or "inge" in b.name or "trut" in b.name or "Ball stud" in b.name or not near(k, l): continue
                    v = common(q, b)
                    if v > 5 and what == "right door" and cn.startswith(("Console A", "Keyboard")): passed["right door past 40 degrees: swing the monitor aside first, as in v6.1"] = 1; continue
                    if v > 5: bad.append("%s open %d degrees hits %s: %.0f mm3" % (what, deg, cn[:56], v))
    print(json.dumps(dict(result="FAIL" if bad else "PASS", bad=bad[:60], passed=passed, same_as_v61=same, bodies=len(mine), white=[n for n in mine if n.startswith("White")], secs=round(time.time()-t0))))
'''


def sizes(names):
    """The panels drawn must be the panels nested in tools/v7c_nest.py."""
    drawn = sorted(n[6:] for n in names if "triangle" not in n); nest = sorted("%s, %g x %g" % p for p in SHEETS["white sheet 3, 2440 x 1220"][1][:15] if "triangle" not in p[0])
    for n in sorted(set(drawn) ^ set(nest)): print("  BAD: drawn and nested differ:", n)
    return drawn == nest


if __name__ == "__main__":
    fill = lambda s: s.replace("%(boxes)r", repr(json.dumps(BOXES)))
    if sys.argv[1:] == ["build"]:
        from v7c_hide import hide
        from v7c_move import move
        print(move(MOVED), "v6.1 bodies moved;", Fusion().script(fill(BUILD), read_only=False).strip()); print(hide(REPLACED), "v6.1 bodies hidden")
    m = json.loads(Fusion().script(fill(CHECK))); names = m.pop("white", []); same = sizes(names) if names else False
    ok = say(json.dumps(m)); sys.exit(0 if ok and same else 1)
