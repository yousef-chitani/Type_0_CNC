"""Type_0_v7C, enclosure (D-563, D-565): a sealed cell round the wet middle, low dry covers on both sides, in "Enclosure (v7C)".

    python -X utf8 tools/fusion/v7c_enclosure.py check     # changes nothing; stops with FAIL if something is not right
    python -X utf8 tools/fusion/v7c_enclosure.py build     # draws it again from zero, moves what comes along, hides what it replaces

Outside X -435 to 515, Y -100 to 810; the cell X -366 to 366 is 884 high, the sides 583; the console's own pocket reaches X 607. CLS 38 x 63 is
only cut square to length. White sheet is 3 thick, plain rectangles, on the outside of the timber. The bellows, hinges, handles and the whole console
are v6.1's. The front doors are two 4 mm leaves hinged to each other: they fold to the left. The right door ends above the mains trunking on the bench
and laps the right kerb by 9; the kerb is short, for the cable hood in front and the power cables behind: a strip of sheet closes each end.
Not drawn: knobs, pegs, inserts, foam, catch, tool holders."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from v7c_lib import COMMON, Fusion, say
from v7c_nest import SHEETS

R = lambda a, b: list(range(a, b+1))
REPLACED = {"enclosure panels: other sizes, on timber": [515, 516, 517, 519, 520, 521, 522, 531, 532, 533, 566, 567, 570, 571, 572, 574],
            "control panel and arm plate: on the front of the timber": [1206, 1279], "tool locker lid and its parts: 18 right, 10 lower": R(1505, 1530),
            "mini PC screws: 25 long for the 18 ply": [1541, 1542], "front doors: 4 mm, not 6": [527, 529],
            "right door hinges: drawn again between the two leaves": R(555, 560), "left door handle: would hit the front strip; a copy is on the right door": [528],
            "Y belt cover lids: open at the bottom, so that they lift off upwards; only 19 free in front of them": [269, 271]}
MOVED = {"drip lip, onto the kerb": [(0, 0, -31), [514]], "front doors, handles, hinges, interlock": [(0, 3, -31), R(549, 554)], "LED bar": [(0, 0, -1), [573]],
         "interlock, to the right post": [(302, 3, -31), [518]], "right door handle, near the free edge, left of the monitor": [(216, 3, -31), [530]], "right door hinges and left handle, hidden": [(0, 0, 0), R(555, 560) + [528]],
         "control panel parts": [(0, -22, 0), R(1145, 1205) + R(1207, 1210)], "monitor, arm, keyboard": [(0, -35, 0), R(1211, 1278) + R(1280, 1504)], "mini PC screws, hidden": [(0, 0, 0), [1541, 1542]], "front doors, hidden": [(0, 0, 0), [527, 529]]}


def cls(name, x0, x1, y0, y1, z0, z1, long=None): return ["%s, CLS 38x63, %g long" % (name, long or max(x1-x0, y1-y0, z1-z0)), [x0, x1, y0, y1, z0, z1], "wood"]
def acm(name, a, b, *box): return ["White %s, %g x %g" % (name, a, b), list(box), "white"]

BOXES = [
    # the cell
    cls("Post front left", -388, -325, -97, -59, 0, 843), cls("Post front right", 325, 388, -97, -59, 0, 843), cls("Post rear left", -363, -325, 744, 807, 0, 843), cls("Post rear right", 325, 388, 769, 807, 0, 843),
    cls("Top rail front", -366, 366, -97, -34, 843, 881), cls("Top rail rear", -366, 366, 744, 807, 843, 881), *[cls("Top rail %s" % n, x, x+38, -34, 744, 818, 881) for n, x in (("left", -363), ("right", 325))],
    *[cls("Middle rail %s" % n, x, x+38, -59, y, 520, 583) for n, x, y in (("left", -363, 744), ("right", 325, 769))],
    cls("Kerb front", -321.5, 321.5, -97, -59, 0, 63), cls("Kerb rear", -321.5, 321.5, 769, 807, 0, 63),
    acm("inner upper wall left", 844, 307, -325, -322, -75, 769, 536, 843), acm("inner upper wall right", 844, 307, 322, 325, -75, 769, 536, 843),
    acm("lower cheek 1", 270, 75, -324.8, -321.8, -76, -1, 0, 270), acm("lower cheek 2", 270, 75, 321.8, 324.8, -76, -1, 0, 270), acm("lower cheek 3", 270, 75, -324.8, -321.8, 711, 786, 0, 270), acm("lower cheek 4", 270, 75, 321.8, 324.8, 711, 786, 0, 270),
    acm("rear panel", 732, 881, -366, 366, 807, 810, 0, 881), acm("roof", 910, 732, -366, 366, -100, 810, 881, 884),
    *[["French Door %s, 4 mm polycarbonate, 776 x %d" % (n, w), [x, x+w, -97, -93, 65, 841], "clear"] for n, x, w in (("Left", -325, 323), ("Right", 2, 321))],      # outside face as v6.1's, for hinges and handles
    # left cover
    cls("Stub left front low", -432, -388, -97, -59, 0, 63, 44), cls("Stub left front high", -432, -388, -97, -59, 517, 580, 44), cls("Post outer rear left", -432, -394, 744, 807, 0, 542),
    acm("left cover side", 910, 603, -435, -432, -100, 810, -20, 583), acm("left cover top", 865, 69, -432, -363, -58, 807, 580, 583), acm("left cap", 44, 42, -432, -388, -100, -58, 580, 583),
    acm("front strip left", 580, 69, -432, -363, -100, -97, 0, 580), acm("rear strip left", 583, 66, -432, -366, 807, 810, 0, 583),
    # right cover
    cls("Post right front", 449, 512, -38, 0, 0, 542), cls("Post right rear", 449, 512, 769, 807, 0, 542), cls("Rail right, laid flat", 449, 512, -38, 807, 542, 580),
    cls("Kerb right", 474, 512, 160, 715, 0, 63), cls("Kerb rear right", 388, 449, 769, 807, 0, 63, 61),
    acm("right door", 800, 529, 512, 515, -30, 770, 54, 583), acm("right door packer", 583, 38, 512, 515, 772, 810, 0, 583), acm("kerb strip front", 230, 51, 512, 515, -30, 200, 0, 51), acm("kerb strip rear", 95, 51, 512, 515, 675, 770, 0, 51),
    acm("right roof", 802, 149, 363, 512, -34, 768, 580, 583), acm("right rear cap", 124, 38, 388, 512, 769, 807, 580, 583), acm("rear strip right", 583, 146, 366, 512, 807, 810, 0, 583),
    *[["Ledge %d under the right roof, printed" % k, [363, 378, y, y+40, 565, 580], "white"] for k, y in enumerate((0, 335, 670), 1)],
    # the console's pocket
    cls("Console post", 569, 607, -97, -34, 0, 580), cls("Rail console front", 388, 569, -97, -59, 517, 580), cls("Kerb console front", 388, 569, -97, -59, 0, 63),
    acm("console back", 580, 95, 512, 607, -34, -31, 0, 580), acm("console cap", 219, 63, 388, 607, -97, -34, 580, 583), ["Filler in the corner of the console cap, printed", [363, 388, -59, -34, 580, 583], "white"],
    # on the beam, rides with the gantry (v7c_travel.py)
    acm("beam lip", 810, 45, -405, 405, 553.5, 556.5, 412, 457),
]

DATA = COMMON + r'''
NAME = "Enclosure (v7C)"; BOXES = json.loads(%(boxes)r)
JOINT, LEFT = (0, -88.5), (-325, -101.5)      # hinge lines of the front doors: between the leaves (inside), at the left post (outside)
RIGHT = (519.5, 771)                          # hinge line of the right door
MAINS = (557.5, 24.5, 24)                     # hole for the mains lead in the console back: X, Z, across
'''

BUILD = DATA + r'''
def run(_context):
    t0 = time.time(); doc, D = design(); doc.activate(); root = D.rootComponent; comps = comps_of(root); M = comps["Machine (unchanged)"].bRepBodies
    of = lambda s: next(c for n, c in comps.items() if n.startswith(s)).bRepBodies
    enc, con, cha = of("Enclosure (smaller"), of("Console A"), of("Cable chains")
    look = dict(white=M.itemByName("Left Y Splash Shield 5mm PVC").appearance, wood=of("Bench (1035").itemByName("Side Apron L").appearance, printed=cha.itemByName("X chain fixed end support (PETG)").appearance, clear=enc.itemByName("PC French Door Left (6mm)").appearance); C = fresh(root, NAME)
    def put(name, b, a):
        n = C.bRepBodies.add(b); n.name = name; a = look[a] if isinstance(a, str) else a
        if a: n.appearance = a
        return n
    for name, b, a in BOXES:
        q = box(*b)
        if name.startswith("White console back"): cut(q, lay(rod(0, 0, -40, -25, MAINS[2]), "Y", *MAINS[:2]))
        put(name, q, "printed" if "printed" in name else a)
    # control panel: v6.1's holes, 19 narrower on the left, 35 longer at the bottom so that it screws to the kerb
    old = con.itemByName("Control panel 284x222x5, one piece"); q = cut(away(old, 0, -22, 0), box(300, 345, -110, -90, 0, 400)); join(q, box(345, 610, -102, -97, 40, 76)); put("Control panel, 5 acrylic, 265 x 257", q, old.appearance)
    # monitor arm plate: 18 ply on the front of the timber, holes of the old plate
    old = con.itemByName("Arm mounting plate, 12 mm ply 284x221"); l = lim(old); plugs = cut(box(l[0], l[1], l[2]+.01, l[3]-.01, l[4], l[5]), old); q = box(345, 607, -115, -97, 300, 537)
    if plugs.volume*1000 > 1: cut(q, away(plugs, 0, -35, 0), away(plugs, 0, -29.02, 0))
    for b in (cha.itemByName("M3x20 pan head + 9 mm washer, mini PC 1"), cha.itemByName("M3x20 pan head + 9 mm washer, mini PC 2")):
        l = lim(b); x, z = (l[0]+l[1])/2+4, (l[4]+l[5])/2; cut(q, lay(rod(0, 0, -120, -90, 3.4), "Y", x, z)); put("M3x25 pan head + 9 mm washer, " + b.name[-9:], join(away(b, 4, -35, 0), lay(rod(0, 0, -97, -90.8, 3), "Y", x, z)), b.appearance)
    put("Monitor arm plate, 18 ply, 262 x 237", q, "wood")
    for k in (5, 6, 7):                      # v6.1's right hinges, turned round, on the inside of the joint between the leaves
        for n in ("Hinge 2020 38x30 (Vendor Drawing):%d" % k, "Hinge 2020 38x30 (Vendor Drawing):%d (1)" % k):
            q = away(turned(away(home(enc.itemByName(n)), 0, 3, -31), (325, -101.5), 180), JOINT[0]-325, JOINT[1]+101.5); put("Hinge 38x30, between the leaves %d%s" % (k-4, " pin" if n.endswith("(1)") else ""), q, enc.itemByName(n).appearance)
    for k, z in enumerate((140, 400)):       # hinges of the right door: the last two 38 x 30
        for n in ("Hinge 2020 38x30 (Vendor Drawing):2", "Hinge 2020 38x30 (Vendor Drawing):2 (1)"):
            put("Hinge 38x30, right door %d%s" % (k+1, " pin" if n.endswith("(1)") else ""), away(turned(away(home(enc.itemByName(n)), 325, 100, z-220), (0, 0), 90), 515, 771, 0), enc.itemByName(n).appearance)
    for y, a, b in (("Y1", -405.2, -325.2), ("Y2", 325.2, 405.2)):       # v6.1's lids without the bottom and the clips: they hang on their bases and lift straight up
        old = comps["Machine (unchanged)"].bRepBodies.itemByName(y + " Belt Cover Lid (PETG)"); q = T.copy(old); m = (a+b)/2
        put(y + " belt cover lid, open at the bottom, printed", cut(q, box(a-9, b+9, -50, 0, 100, 120), box(a-9, a, -50, 0, 100, 300), box(b, b+9, -50, 0, 100, 300), box(m-37.4, m+37.4, -16.2, 0, 100, 280.1)), old.appearance)
    old = enc.itemByName("Door Handle Left"); put("Right Door Handle", away(turned(home(old), (-25, -100), 90), 540, 110, -200), old.appearance)
    print(json.dumps(dict(bodies=C.bRepBodies.count, lumps=[b.name for b in C.bRepBodies if b.lumps.count != 1], secs=round(time.time()-t0))))
'''

CHECK = DATA + r'''
def run(_context):
    t0 = time.time(); doc, D = design(); root = D.rootComponent; comps = comps_of(root); bad = []
    if NAME not in comps: print(json.dumps(dict(result="FAIL", bad=["no enclosure drawn"]))); return
    mine = {b.name: b for b in comps[NAME].bRepBodies}; L = {n: lim(b) for n, b in mine.items()}
    want = len(BOXES) + 4 + 6 + 4 + 1 + 2
    if len(mine) != want: bad.append("%d bodies, %d wanted" % (len(mine), want))
    for n, l, _ in BOXES:
        if n not in L: bad.append("not drawn: " + n)
        elif max(abs(a-b) for a, b in zip(L[n], l)) > .02: bad.append("not at its place: %s %s" % (n, L[n]))
    for n, l in L.items():
        s = sorted(round(v, 1) for v in (l[1]-l[0], l[3]-l[2], l[5]-l[4]))
        if "CLS" in n and s != sorted([38, 63, float(n.split(", ")[-1].split()[0])]): bad.append("not a CLS size: %s %s" % (n, s))
        if n.startswith("White") and s != sorted([3, *(float(v) for v in n.split(", ")[-1].split(" x "))]): bad.append("not its size: %s %s" % (n, s))
        if n.startswith("White") or "CLS" in n:
            right = 607 if "onsole" in n else 515
            if l[0] < -435.01 or l[1] > right+.01 or l[2] < -100.01 or l[3] > 810.01 or l[5] > 884.01: bad.append("outside the enclosure: %s %s" % (n, l))
            if (l[0] < -388.01 or l[1] > 388.01) and l[5] > 583.01: bad.append("a side is higher than 583: %s %s" % (n, l))
            if n.startswith("White") and l[5]-l[4] > 320 and l[4] > (54.01 if "right door" in n else .01): bad.append("lower edge does not lap kerb, tub or bench: %s" % n)
        if mine[n].lumps.count != 1: bad.append("in pieces: " + n)
    out = lambda f, k: f([lim(b)[k] for n, b in mine.items() if (n.startswith("White") or "CLS" in n) and "onsole" not in n] or [0])
    if [round(v, 1) for v in (out(min, 0), out(max, 1), out(min, 2), out(max, 3), out(max, 5))] != [-435, 515, -100, 810, 884]: bad.append("outside is not 950 x 910 x 884")
    for cn, b in shown(comps, (NAME,)):         # the left cover stays 10 or more from what is under it (the Y home sensor reaches X -420)
        l = lim(b)
        if l[0] < -422 and l[1] > -470 and l[5] > 0 and l[4] < 583 and l[3] > -100 and l[2] < 810: bad.append("under 10 from the left cover: %s | %s, X %.1f" % (cn, b.name, l[0]))
    was = next(c for n, c in comps.items() if n.startswith("Console A")).bRepBodies.itemByName("Control panel 284x222x5, one piece")
    def why(n, o):
        if n.startswith("Control panel") and o.startswith("Console") and common(away(was, 0, -22, 0), next(b for b in comps[next(c for c in comps if c.startswith("Console A"))].bRepBodies if b.name == o.split(": ", 1)[1])) > 1: return "control panel parts, as in v6.1"
        if n.startswith("Hinge") and o == n + " pin": return "hinge and its own pin, as the maker draws it"
        if n.startswith("M3x25") and "NUC" in o: return "thread in the mini PC"
        if n.startswith("White lower cheek") and "Bellows" in o: return "bellows glued to the cheek"
    b2, passed, same = overlaps(comps, NAME, {}, lambda n, o: why(n, o) or why(o, n)); bad += b2
    # what opens: the folding front doors with the monitor in place, and the right door
    all_ = [(cn[:9]+": "+b.name, b, lim(b)) for cn, b in shown(comps)]
    pick = lambda *s: [b for cn, b, l in all_ if any(k in b.name for k in s)]
    def hold(what, q, own):
        k = lim(q)
        for cn, b, l in all_:
            if b.name in own or "inge" in b.name or not near(k, l): continue
            v = common(q, b)
            if v > 1: bad.append("%s hits %s: %.0f mm3" % (what, cn[:56], v))
    one, two, door = pick("French Door Left"), pick("French Door Right", "Door Handle Right"), pick("White right door,", "Right Door Handle"); swung = 0
    if (len(one), len(two), len(door)) != (1, 2, 2): bad.append("doors or handles missing: %s" % [len(one), len(two), len(door)])
    for deg in (1, 2, 5, 10, 20, 30, 45, 60, 75, 90, 105, 120, 135, 150, 165, 180):       # the free edge follows the front until the leaves are folded at 90; then both swing on to 180
        f = lambda g: turned(turned(g, JOINT, min(2*deg, 180)), LEFT, -deg); A, C2 = [turned(g, LEFT, -deg) for g in one], [f(g) for g in two]; own = [b.name for b in one+two]; swung += 1
        for q in A + C2: hold("front doors open %d degrees" % deg, q, own)
        for a in A:
            for c in C2:
                if common(a, c) > 1: bad.append("the two leaves meet at %d degrees" % deg)
    for deg in (1, 3, 10, 25, 45, 70, 90, 120, 180):
        for g in door: hold("right door open %d degrees" % deg, turned(g, RIGHT, deg), [b.name for b in door])
    print(json.dumps(dict(result="FAIL" if bad else "PASS", bad=bad[:60], passed=passed, same_as_v61=same, bodies=len(mine), white=[n for n in mine if n.startswith("White")], secs=round(time.time()-t0))))
'''


def sizes(names):
    """The panels drawn must be the panels nested in tools/v7c_nest.py; the last four there belong to the bench."""
    drawn = sorted(n[6:] for n in names); nest = sorted("%s, %g x %g" % p for p in SHEETS["white sheet 3, 2440 x 1220"][1][:-4])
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
