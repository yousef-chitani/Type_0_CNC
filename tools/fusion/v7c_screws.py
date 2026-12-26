"""Type_0_v7C, CAD task 8: rails, beam holes and screws put right, in "Rails and screws (v7C)".

    python -X utf8 tools/fusion/v7c_screws.py check     # changes nothing; stops with FAIL if something is not right
    python -X utf8 tools/fusion/v7c_screws.py build     # draws it again from zero, moves and hides what goes with it

What v6.1 has wrong: the two rack rails, 350 long, get six holes, 25 from each end (D-520; the Z rails are 400 with seven since D-559); the BF12 risers' bearing holes go 0.75; the ball
nut's M4 are 16 long; 16 screws nobody had drawn (rear Y bearings and their risers, X chain, X home target). What v7C's own plates change: two beam holes go 1 (314.5), belt plate screws are M6 x 16 with button heads (3.3 high, not 4: more room for the belt), the Z motor mount is
bolted to the Z plate itself. Holes are moved by filling them and cutting their own shape again. The whole model is judged by tools/v7c_fasteners.py."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from v7c_lib import COMMON, Fusion, say
R = lambda a, b: list(range(a, b+1))
REPLACED = {"rails with five holes, 5 off (D-520)": [80, 81, 201, 202] + R(102, 111) + R(1748, 1757), "BF12 risers: bearing holes 0.75 off": [54, 55, 56],
            "beam: riser holes where the riser has them": [1, 1732, 1733], "belt plate screws: 16 long": R(1712, 1715), "ball nut screws: 16 long": R(112, 117),
            "screws of the Y chain supports": R(1599, 1604) + [413, 414]}
MOVED = {"Y motors, onto the holes of their belt plates": [(0, 0, -0.38), [274, 275]]}

DATA = COMMON + r'''
NAME = "Rails and screws (v7C)"
RAILS = [("Z rail left, HGR15 x 400", "2Z HGR15 Rail", "Y", (518.5, 533.5), [(-287, z) for z in range(304, 545, 60)], (0, 0, -11.7), (0, 0, 60), ["M4x16"] + ["M4x16 (%d)" % k for k in (2, 4, 6, 8)]),
         ("Z rail right, HGR15 x 400", "2Z HGR15 Rail (1)", "Y", (518.5, 533.5), [(-183, z) for z in range(304, 545, 60)], (0, 0, -11.7), (0, 0, 60), ["M4x16 (%d)" % k for k in (1, 3, 5, 7, 9)]),
         ("Rack rail left, HGR15 x 350", "Body1 (45)", "Z", (140, 155), [(-210, y) for y in range(356, 597, 60)], (0, -5, 0), (0, 60, 0), ["ATC HGR15 Rails | M4x20_%d" % k for k in range(1, 6)]),
         ("Rack rail right, HGR15 x 350", "Body2 (15)", "Z", (140, 155), [(210, y) for y in range(356, 597, 60)], (0, -5, 0), (0, 60, 0), ["ATC HGR15 Rails | M4x20_%d" % k for k in range(6, 11)])]
LONG = (272.3, 672.3)                                            # the Z rails of the final v7: 400, seven holes, 20 from each end
BF = [("X BF12 riser", "Body1 (5)", (430, 460), [(-345.5, 593.5), (-345.5, 639.5)], [(-344.75, 593.5), (-344.75, 639.5)]),
      ("Y BF12 riser left", "Body1 (4)", (200, 230), [(-388, 699), (-342, 699)], [(-388, 698.25), (-342, 698.25)]), ("Y BF12 riser right", "Body1 (6)", (200, 230), [(388, 699), (342, 699)], [(388, 698.25), (342, 698.25)])]
def bar(ax, uv, t0, t1, d):
    p, q = list(uv), list(uv); k = "XYZ".index(ax); p.insert(k, t0); q.insert(k, t1); return T.createCylinderOrCone(P(*(v/10 for v in p)), d/20, P(*(v/10 for v in q)), d/20)
'''

BUILD = DATA + r'''
def run(_context):
    t0 = time.time(); doc, D = design(); doc.activate(); root = D.rootComponent; comps = comps_of(root); M = comps["Machine (unchanged)"].bRepBodies; S = next(c for n, c in comps.items() if n.startswith("Screws of the machine")).bRepBodies; C = fresh(root, NAME)
    find = lambda n: M.itemByName(n) or S.itemByName(n)
    def put(name, b, like): n = C.bRepBodies.add(b); n.name = name; n.appearance = like.appearance; return n
    def rehole(old, ax, ends, places, sh, more, rp):
        """The same body with its holes moved by sh; one more hole at `more` from the last."""
        b = T.copy(old); plugs = [bar(ax, uv, *ends, rp*2) for uv in places]; voids = [cut(bar(ax, uv, *ends, rp*2), T.copy(old)) for uv in places]
        for k in range(2 if ax == "Y" else 1): voids.append(away(voids[-1], *more))
        join(b, *plugs)
        if ax == "Y": l = lim(old); b = join(away(b, 0, 0, LONG[0]-l[4]), away(b, 0, 0, LONG[1]-l[5]))          # two lengths of the maker's own profile, one over the other
        return cut(b, *[away(v, *sh) for v in voids])
    for name, old, ax, ends, places, sh, more, screws in RAILS:
        l = lim(M.itemByName(old)); ends = l[2:4] if ax == "Y" else l[4:]                       # the exact faces
        put(name, rehole(M.itemByName(old), ax, ends, places, sh, more, 4.2), M.itemByName(old)); k = 1; size = screws[0].split("| ")[-1][:5]
        for n in screws: put("Screw %s, %s #%d" % (size, name[:name.index(",")], k), away(find(n), *sh), find(n)); k += 1
        far = max((find(n) for n in screws), key=lambda b: sum(lim(b)[2:]))
        for m in range(1, 3 if ax == "Y" else 2): put("Screw %s, %s #%d" % (size, name[:name.index(",")], k), away(far, *(u+m*v for u, v in zip(sh, more))), far); k += 1
    for name, old, (z0, z1), was, now in BF:
        b = M.itemByName(old); put(name, cut(join(T.copy(b), *[bar("Z", p, z0, z1, 7) for p in was]), *[bar("Z", p, z0-1, z1+1, 5.04) for p in now]), b)
    b = M.itemByName("XGantry Tubing"); q = join(T.copy(b), *[bar("Z", (x, y), 422, 430, 5.6) for x in (313.5, 393.5) for y in (601.5, 631.5)])
    join(q, *[bar("Z", (s*x, y), 310, 318, 7) for s in S2 for x, y in ((337, 579.5), (393, 579.5), (365, 616.5), (337, 653.5), (393, 653.5))])          # holes to the rollers: 24 from their middle, not 28
    cut(q, *[bar("Z", (s*x, y), 309, 319, 6.5) for s in S2 for x, y in ((341, 579.5), (389, 579.5), (365, 616.5), (341, 653.5), (389, 653.5))], *[bar("Y", (s*x, z), 556, 565, 5.04) for s in S2 for x in (337, 393) for z in (328, 373)])
    put("Beam 120x120x8, 810 long", cut(q, *[bar("Z", (x, y), 421, 431, 5.04) for x in (314.5, 376) for y in (601.45, 631.45)]), b)
    a, e, c = find("M6x50 | M6x50"), find("Y BK12 Risers to YFrame | M6x20_3"), find("Y BK12 Risers to YFrame | M6x30_2")          # v6.1 has none here
    for k, x in enumerate((-388, -342, 342, 388), 1): put("Screw M6x50, Y BF12 to riser #%d" % k, away(a, x+344.75, 698.25-639.5, 261-491), a)
    for k, x in enumerate((-380, -350, 350, 380), 1): put("Screw M6x20, Y BF12 riser to tube #%d" % k, away(e, x-350, 682-40.65, .5), e)
    for k, x in enumerate((-365, 365), 1): put("Screw M6x30, Y BF12 riser to tube #%d" % k, away(c, x-365, 699-15.6, .5), c)
    a, e = find("M6x12 | M6x12 (3) (2)"), find("M6x12 | M6x12 (2) (2)")                                                         # X 0, Z 372.5 and 387.5
    for what, x, y, z in (("X chain support", -190, 0, 0), ("X chain fixed end", 285, 0, 0), ("X home sensor target", 170, -1, 30)):
        for k, b in enumerate((a, e), 1): put("Screw M6x12, %s #%d" % (what, k), away(b, x, y, z), b)
    for k in (1, 2): b = find("X HM12-60 Riser to XGantry | M6x25_%d" % k); put("Screw M6x25, X HM12 riser #%d" % k, away(b, 1), b)
    for k in range(1, 5): b = find("Y Motor Belt Plates to Risers | DIN7984_M6x20_%d" % k); l = lim(b); uv = ((l[0]+l[1])/2, (l[4]+l[5])/2); put("Screw M6x16 button, belt plate #%d" % k, join(bar("Y", uv, l[2]+4, l[2]+20, 6), bar("Y", uv, l[2]+.7, l[2]+4, 10.5)), b)
    for k, n in enumerate(["M4x12"] + ["M4x12 (%d)" % k for k in range(1, 6)]): b = M.itemByName(n); l = lim(b); put("Screw M4x16, ball nut #%d" % (k+1), join(T.copy(b), rod((l[0]+l[1])/2, (l[2]+l[3])/2, l[4]-4, l[4]+2, 4)), b)
    like = M.itemByName("M6x30")
    for x in (-258, -212):
        for z, seat, L in ((605, 512.7, 35), (650, 516.2, 30)):
            q = join(bar("Y", (x, z), seat, seat+L, 6), bar("Y", (x, z), seat-6, seat, 10)); put("Screw M6x%d, Z motor mount X %d" % (L, x), cut(q, lay(hexagon(0, 0, 5, seat-7, seat-3), "Y", x, z)), like)
    print(json.dumps(dict(bodies=C.bRepBodies.count, lumps=[b.name for b in C.bRepBodies if b.lumps.count != 1], secs=round(time.time()-t0))))
'''

CHECK = DATA + r'''
def run(_context):
    t0 = time.time(); doc, D = design(); root = D.rootComponent; comps = comps_of(root); bad = []; M = comps["Machine (unchanged)"].bRepBodies
    if NAME not in comps: print(json.dumps(dict(result="FAIL", bad=["no rails drawn"]))); return
    mine = {b.name: b for b in comps[NAME].bRepBodies}
    for stem, n in (("Z rail", 2), ("Rack rail", 2), ("Screw M4x16, Z rail", 14), ("Screw M4x20, Rack rail", 12), ("X BF12", 1), ("Y BF12", 2), ("Beam", 1), ("Screw M6x50, Y BF12", 4), ("Screw M6x20, Y BF12", 4), ("Screw M6x30, Y BF12", 2), ("Screw M6x12", 6), ("Screw M6x25", 2), ("Screw M6x16", 4), ("Screw M4x16, ball nut", 6), ("Screw M6x35", 2), ("Screw M6x30, Z motor", 2)):
        k = sum(x.startswith(stem) for x in mine)
        if k != n: bad.append("%s: %d drawn, %d wanted" % (stem, k, n))
    for s in S2:                                                   # beam to rollers: 6.5 holes below, M6 through the front wall
        for x, y in ((341, 579.5), (389, 579.5), (365, 616.5), (341, 653.5), (389, 653.5)):
            if common(bar("Z", (s*x, y), 309, 319, 6), mine["Beam 120x120x8, 810 long"]) > .5: bad.append("beam: no hole to the roller at X %d Y %.1f" % (s*x, y))
        for x in (337, 393):
            for z in (328, 373):
                if common(bar("Y", (s*x, z), 556, 565, 4.6), mine["Beam 120x120x8, 810 long"]) > .5: bad.append("beam: front hole not through at X %d Z %d" % (s*x, z))
    for name, old, ax, ends, places, sh, more, screws in RAILS:
        if name not in mine: continue
        for k in range(7 if ax == "Y" else 6):                      # open at each new place; same outside, the Z rails longer
            new = (places[0][0], places[0][1]+sum(sh)+60*k); q = bar(ax, new, ends[0]-1, ends[1]+1, 4.4)
            if common(q, mine[name]) > .5: bad.append("%s: hole %d is not open" % (name, k+1))
        l = lim(M.itemByName(old)); l[4:] = LONG if ax == "Y" else l[4:]
        if any(abs(u-v) > .01 for u, v in zip(lim(mine[name]), l)): bad.append("size of " + name)
    def why(n, o):
        if n.startswith(("Screw M4x16, Z rail", "Screw M6x35", "Screw M6x30")) and "Z plate" in o: return "thread in the Z plate"
        if n.startswith("Z rail") and ": HGH15CA" in o and common(mine[n], M.itemByName(o.split(": ")[1])) < 17: return "carriage on its own rail, as the maker draws it (16 mm3 in v6.1 too)"
        if n.startswith("Screw M4x20") and "Rack riser" in o: return "thread in the rack riser"
        if n.startswith("Screw M4x20") and any(x in o for x in ("Body3 (12)", "Body6 (5)", "Body9 (1)", "Body12 (1)")): return "head in the rail, which the bought carriage model fills, as in v6.1"
        if "M6x50" in n and "BF12 riser" in o or n.startswith(("Screw M6x20, Y", "Screw M6x30, Y")) and "Y tube" in o or n.startswith("Screw M6x12") and "Beam" in o: return "thread in v7C's own part"
        if n.startswith("Screw M6x25") and o.startswith("Beam"): return "thread in the beam"
        if n.startswith("Screw M6x16") and "BK12 riser" in o: return "thread in the BK12 riser"
        if n.startswith("Screw M4x16, ball nut") and "Nut Block" in o: return "thread in the nut block"
    was = {n: old for n, old, *_ in RAILS}; was.update({"Beam": "XGantry Tubing", **{n: o for n, o, *_ in BF}})
    b2, passed, same = overlaps(comps, NAME, was, lambda n, o: why(n, o) or why(o, n)); bad += b2
    print(json.dumps(dict(result="FAIL" if bad else "PASS", bad=bad[:60], passed=passed, same_as_v61=same, bodies=len(mine), secs=round(time.time()-t0))))
'''

if __name__ == "__main__":
    if sys.argv[1:] == ["build"]:
        from v7c_hide import hide
        from v7c_move import move
        print(move(MOVED), "v6.1 bodies moved;", Fusion().script(BUILD, read_only=False).strip()); print(hide(REPLACED), "v6.1 bodies hidden")
    sys.exit(0 if say(Fusion().script(CHECK)) else 1)
