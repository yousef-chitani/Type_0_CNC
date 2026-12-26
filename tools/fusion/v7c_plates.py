"""Type_0_v7C, CAD task 5: the seven plates sawn from flat bar and drilled by the owner (design section 3.3), component "Plates (v7C)".

    python -X utf8 tools/fusion/v7c_plates.py check     # changes nothing; stops with FAIL if a plate is not right
    python -X utf8 tools/fusion/v7c_plates.py build     # draws them again from zero, hides the v6.1 ones

Bars: Z plate 130 x 15, tram plate 130 x 12, belt plates 80 x 6, bearing risers 60 x 30. Every hole sits where v6.1 has it
(read from the old body, so to the last digit), except those listed in GONE and MOVED. Thread holes at the tap drill size.

What differs from v6.1, and why:
- Tram plate stays 12 thick (design said 15): at 15 the spindle moves 3 forward and the rear seven tools can no longer be reached.
- Belt plates stay 6 thick (design said 10): at 10 the pulleys, the belt and its cover no longer fit.
- Z plate 390 long, not 350: it reaches both screw rows of the real motor mount (must-verify 4.2). The milled nut block that hung
  from the mount goes. No counterbores: button heads (3.3 high) pass under the blocks (4.3).
- Walls: v6.1 had 1.0 to 2.5 next to some counterbores. BK12 risers get a lower step instead of two counterbores."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from v7c_lib import COMMON, Fusion, say

REPLACED = {"plates: drawn again from flat bar": [96, 157, 272, 273, 309, 424, 425],
            "motor mount nut block: the longer Z plate has the threads": [507, 1654, 1655],
            "Z plate to X roller bottom: new screws come with the rollers": [97, 98, 99, 100, 101]}

DATA = COMMON + r'''
NAME = "Plates (v7C)"
CY = adsk.core.SurfaceTypes.CylinderSurfaceType
XB, XC = (-300, -274, -196, -170), (-297.5, -172.5)          # Z blocks; clamp
def holes():
    """name: (old body, box, [(axis, diameter, place = other two coordinates, from, to)]). Counterbores are listed on their own."""
    d = {}
    d["Tram plate, 130x12 bar, 145 long"] = ("Body1 (25)", (-307.5, -162.5, 493.47, 505.47, 487.3, 617.3),
        [("Y", 4.5, (x, z), 493.47, 505.47) for x in XB for z in (514.3, 540.3, 578.3, 604.3)] + [("Y", 8, (x, z), 493.47, 497.97) for x in XB for z in (514.3, 540.3, 578.3, 604.3)]
        + [("Y", 5.5, (x, z), 493.47, 502.47) for x in (-252.5, -217.5) for z in (547.3, 571.3)] + [("Y", 9, (x, z), 493.47, 498.72) for x in (-252.5, -217.5) for z in (547.3, 571.3)]
        + [("Y", 5.04, p, 493.47, 505.47) for p in [(x, z) for x in XC for z in (495.3, 559.3)] + [(-235, 527.3)] + [(x, 591.3) for x in XB]])
    d["Z plate, 130x15 bar, 390 long"] = ("Body1 (26)", (-300, -170, 533.5, 548.5, 274, 664),
        [("Y", 3.33, (x, z), 533.5, 548.5) for x in (-287, -183) for z in range(299, 600, 60)] + [("Y", 7, (x, z), 533.5, 548.5) for x in (-267, -203) for z in (286.5, 310.5, 477, 501, 525)]
        + [("Y", 7, (-235, 286.5), 533.5, 548.5), ("Y", 8, (-235, 583), 533.5, 548.5)] + [("Y", 3.33, (x, 583), 533.5, 548.5) for x in (-247, -223)]
        + [("Y", 5.04, (x, z), 538.25, 548.5) for x in (-258, -212) for z in (605, 650)])
    for s, y in ((-1, "Y1"), (1, "Y2")):
        a, b = sorted((s*335, s*395)); c = s*365
        d[y + " BK12 riser, 60x30 bar, 47.15 long"] = (y + " Drive-Side BK12 Riser", (a, b, 0, 47.15, 200, 230),
            [("Z", 5, (c+u, v), 220, 230) for u in (-23, 23) for v in (14.75, 27.75)] + [("Z", 6.6, (c+u, 40.65), 200, 211.5) for u in (-15, 15)]
            + [("Z", 6.6, (c, 15.6), 200, 230), ("Z", 11, (c, 15.6), 223.5, 230)] + [("Y", 5, (c+u, 215), 0, 10) for u in (-20, 20)])
        a, b = sorted((s*325, s*405))
        d[y + " belt plate, 80x6 bar, 155 long"] = (y + " Motor Belt Plate 6mm (Slotted Riser)", (a, b, -6, 0, 120, 275),
            [("Y", 5.5, (c+u, z), -6, 0) for u in (-25, 25) for z in (130, 180)] + [("Y", 38.5, (c, 155), -6, 0)]
            + [("Y", 6.6, (c+u, z), -6, 0) for u in (-20, 20) for z in (211, 219)] + [("Y", 22, (c, z), -6, 0) for z in (251, 259)])
    d["X HM12 riser, 60x30 bar, 99 long"] = ("X HM12-60 Riser", (306, 405, 586.5, 646.5, 430, 460),
        [("Z", 5, (x, y), 430, 460) for x in (348.2, 361.2, 391.2) for y in (593.5, 639.5)] + [("Z", e, (x, y), t, 460) for x in (314.5, 376) for y in (601.5, 631.5) for e, t in ((6.6, 430), (11, 448))])
    return d
MOVED = {("X HM12-60 Riser", 314.5): 313.5}                      # 1 along the beam: wall beside the counterbore 3.0, was 2.0
GONE = {"Body1 (26)": [(x, z) for x in (-267, -203) for z in (429, 453)] + [(-235, 453), (-235, 314), (-258, 618), (-212, 618)]}      # no screw in v6.1 either

def old_holes(b):
    """(axis letter, exact other two coordinates, diameter) of every round hole of a body."""
    out = []
    for f in b.faces:
        g = f.geometry
        if g.surfaceType != CY: continue
        q = f.boundingBox; L = max(q.maxPoint.x-q.minPoint.x if abs(g.axis.x) > .9 else 0, q.maxPoint.y-q.minPoint.y if abs(g.axis.y) > .9 else 0, q.maxPoint.z-q.minPoint.z if abs(g.axis.z) > .9 else 0)
        if f.area < .3 * 2*math.pi*g.radius*L: continue          # the round corner of a pocket, not a hole
        a = [abs(g.axis.x), abs(g.axis.y), abs(g.axis.z)]; k = a.index(max(a)); o = [g.origin.x*10, g.origin.y*10, g.origin.z*10]
        ok, n = f.evaluator.getNormalAtPoint(f.pointOnFace); p = f.pointOnFace
        if (p.x-g.origin.x)*n.x + (p.y-g.origin.y)*n.y + (p.z-g.origin.z)*n.z > 0: continue
        o.pop(k); out.append(("XYZ"[k], tuple(o), g.radius*20))
    return out
def dist(p, q): return math.hypot(p[0]-q[0], p[1]-q[1])
def exact(old, name, ax, uv):
    """The v6.1 place nearest to uv, to the last digit; uv itself for a new hole."""
    for (n, x), was in MOVED.items():
        if n == name and uv[0] == x:
            q = exact(old, "", ax, (was, uv[1])); return (q[0] + x - was, q[1])
    q = min((o[1] for o in old if o[0] == ax), key=lambda q: dist(q, uv), default=uv)
    return q if dist(q, uv) < .1 else uv
'''

BUILD = DATA + r'''
def drill(ax, d, uv, t0, t1):
    p, q = list(uv), list(uv); k = "XYZ".index(ax); p.insert(k, t0); q.insert(k, t1)
    return T.createCylinderOrCone(P(*(v/10 for v in p)), d/20, P(*(v/10 for v in q)), d/20)
def pocket(x0, x1, y0, y1, z0, z1, r):
    """Milled or drilled out from the top: round corners of radius r at the bottom only."""
    return join(box(x0, x1, y0, y1, z0+r, z1), box(x0+r, x1-r, y0, y1, z0, z0+r), *[drill("Y", 2*r, (x, z0+r), y0, y1) for x in (x0+r, x1-r)])
def run(_context):
    t0 = time.time(); doc, D = design(); doc.activate(); root = D.rootComponent; M = comps_of(root)["Machine (unchanged)"].bRepBodies
    C = fresh(root, NAME)
    for name, (old, bx, hs) in holes().items():
        o = M.itemByName(old); at = old_holes(o); b = box(*bx); L = lim(o)
        k0 = {"X": 0, "Y": 2, "Z": 4}
        for ax, d, uv, a, c in hs:                                # an end on a face of the bar runs 1 out of it
            i = k0[ax]; a2 = a - 1 if abs(a - bx[i]) < .01 else a; c2 = c + 1 if abs(c - bx[i+1]) < .01 else c
            cut(b, drill(ax, d, exact(at, old, ax, uv), a2, c2))
        if name.startswith("Tram"): cut(b, pocket(-266, -204, 490, 510, 580.3, 620, 6), pocket(-266, -204, 502.47, 510, 540.3, 590, 5))
        if name.startswith("Z plate"): cut(b, pocket(-267, -203, 530, 538.25, 592, 670, 5))
        if "BK12" in name: cut(b, box(bx[0]-1, bx[1]+1, 34.15, 50, 211.5, 231))
        if "belt" in name:
            c = (bx[0]+bx[1])/2; cut(b, box(c-11, c+11, -7, 1, 251, 259), *[box(c+u-3.3, c+u+3.3, -7, 1, 211, 219) for u in (-20, 20)])
        n = C.bRepBodies.add(b); n.name = name; n.appearance = M.itemByName("YFrame Tubing").appearance
    print(json.dumps(dict(bodies=C.bRepBodies.count, faces={b.name: b.faces.count for b in C.bRepBodies}, kg=round(sum(b.volume for b in C.bRepBodies)*7.85/1000, 2), secs=round(time.time()-t0))))
'''

CHECK = DATA + r'''
def run(_context):
    t0 = time.time(); doc, D = design(); root = D.rootComponent; comps = comps_of(root); M = comps["Machine (unchanged)"].bRepBodies; bad = []
    if NAME not in comps: print(json.dumps(dict(result="FAIL", bad=["no plates drawn"]))); return
    mine = {b.name: b for b in comps[NAME].bRepBodies}; want = holes(); walls = []; seen = 0
    if set(mine) != set(want): bad.append("bodies: %s" % sorted(set(mine) ^ set(want)))
    IN = adsk.fusion.PointContainment.PointInsidePointContainment
    for name, (old, bx, hs) in want.items():
        b = mine.get(name)
        if not b: continue
        if b.lumps.count != 1 or any(abs(u-v) > .01 for u, v in zip(lim(b), bx)): bad.append("size of %s: %s" % (name, [round(v, 2) for v in lim(b)]))
        was = old_holes(M.itemByName(old)); now = old_holes(b); gone = GONE.get(old, [])
        # every v6.1 hole is still there, at the same place, unless listed
        for ax, uv, d in was:
            if any(dist(uv, g) < .1 for g in gone) or any(n == old and abs(uv[0]-w) < .1 for (n, x), w in MOVED.items()): continue
            if "Drive-Side" in old and ax == "Z" and abs(d-11) < .1 and abs(uv[1]-40.65) < .1: continue       # the lower step takes this counterbore's place
            if old == "Body1 (26)" and abs(d-11.5) < .1: continue                                             # button heads: no counterbores
            hit = [e for a, q, e in now if a == ax and dist(q, uv) < .01 and abs(e-d) < .1]
            if not hit and d < 40: bad.append("%s: v6.1 hole d %.2f at %s is gone" % (name[:12], d, [round(v, 2) for v in uv]))
            seen += bool(hit)
        # walls: 3 all round every hole, or to the next surface
        for ax, d, uv, a, c in hs:
            if "belt" in name and d in (6.6, 22): continue                                                    # slots: measured below
            q = exact(was, old, ax, uv); w = wall(b, ax, q, a, c, d/2)
            if any(h is not None and h[0] == ax and h[1] > d and dist(h[2], uv) < .01 for h in hs): w = max(w, wall(b, ax, q, a if ax == "Z" else max(h[4] for h in hs if h[0] == ax and h[1] > d and dist(h[2], uv) < .01), c if ax == "Y" else min(h[3] for h in hs if h[0] == ax and h[1] > d and dist(h[2], uv) < .01), d/2))
            walls.append(w)
            if w < 3: bad.append("%s: wall %.2f at hole d %s at %s" % (name[:12], w, d, [round(v, 1) for v in uv]))
        if "belt" in name:
            for u in (-20, 20):
                p = [(bx[0]+bx[1])/2 + u, -3, 222.3 + 3]
                if b.pointContainment(P(*(v/10 for v in p))) != IN: bad.append(name + ": wall above the slots")
    was = {"Tram": "Body1 (25)", "Z plate": "Body1 (26)", "X HM12": "X HM12-60 Riser", **{y + " BK12": y + " Drive-Side BK12 Riser" for y in ("Y1", "Y2")}, **{y + " belt": y + " Motor Belt Plate 6mm (Slotted Riser)" for y in ("Y1", "Y2")}}
    def ok(n, o):
        if n.startswith("Z plate") and "M4x16" in o: return "rail screws 5 off their holes: task 8 (D-520)"
        if n.startswith("Z plate") and o == "Machine: Body1": return "0.01 into v6.1's bent bracket, which goes with the rollers: task 4"
        if n.startswith("X HM12") and "X HM12-60 Riser to XGantry" in o: return "screw 1 along with its hole: task 8"
        if "BK12" in n and "Y Motor Belt Plates to Risers" in o: return "belt plate screws become M6x16: task 8"
    b2, passed, same = overlaps(comps, NAME, was, ok); bad += b2
    # what must touch: a plate that hangs free shows no overlap
    def gap(n, o, i, j):
        g = lim(mine[n])[i] - lim(M.itemByName(o))[j]
        if abs(g) > .04: bad.append("%s stands %.2f off %s" % (n, g, o))
    if len(mine) == 7:
        gap("Tram plate, 130x12 bar, 145 long", "80mm 3 Hole Spindle Clamp", 2, 3); gap("Tram plate, 130x12 bar, 145 long", "HGH15CA", 3, 2)
        gap("Z plate, 130x15 bar, 390 long", "2Z HGR15 Rail", 2, 3); gap("Y1 BK12 riser, 60x30 bar, 47.15 long", "Body1 (69)", 5, 4); gap("X HM12 riser, 60x30 bar, 99 long", "XGantry Tubing", 4, 5)
    print(json.dumps(dict(result="FAIL" if bad else "PASS", bad=bad[:60], passed=passed, same_as_v61=same, v61_holes_kept=seen, holes=len(walls), least_wall=min(walls or [0]), secs=round(time.time()-t0))))
'''

if __name__ == "__main__":
    if sys.argv[1:] == ["build"]:
        from v7c_hide import hide
        print(Fusion().script(BUILD, read_only=False)); print(hide(REPLACED), "v6.1 bodies hidden")
    sys.exit(0 if say(Fusion().script(CHECK)) else 1)
