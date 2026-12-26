"""Type_0_v7C, CAD task 6: the tool rack without bent sheet (design section 3.4), component "Tool rack (v7C)".

    python -X utf8 tools/fusion/v7c_rack.py check     # changes nothing; stops with FAIL if the rack is not right
    python -X utf8 tools/fusion/v7c_rack.py build     # draws it again from zero, hides the v6.1 bridge, forks and their screws

Only 32 mm is free between the two rows of tool holders, so the angle stands on edge there: 100 leg upright, forks on its top
edge, 50 leg low down (top at Z 109, v6.1's floor was at 110: no tool length lost). A printed arch at each end goes over the way
cover to the blocks, as the bent sheet did. Rails, blocks, cylinders, sliders, stops, covers and all 14 places stay v6.1's.
Per side 6 block screws, not 8: the two at Y 538 sat under the cylinder's slider, out of reach. Check: parked, five places
along the stroke, and the spindle over all 14 tools."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from v7c_lib import COMMON, TT, Fusion, say

REPLACED = {"rack bridge, forks and shims: steel angle, printed arches and forks": [252, 253, 254] + list(range(233, 240)),
            "rack screws: other lengths, drawn again": list(range(1758, 1774)) + list(range(1782, 1810))}

DATA = COMMON + "TT = %r\n" % TT + r'''
NAME = "Tool rack (v7C)"
XT, YF, YR = [56*k for k in range(-3, 4)], 513.0, 577.99       # tool places, parked; v6.1's rack comes 155.3 forward (D-435)
STROKE = 155.3 + TT - 12                                      # as much further as the tram plate is thicker: the spindle stands that much further forward
LEG, FACE, TOP = (542.5, 548.5), (532.4, 558.6), 203.15        # upright leg of the angle; outer faces of the printed cheeks; fork seat
FB = lambda x: (x-9, x+9) if abs(x) < 150 else tuple(math.copysign(v, x) for v in (147.5, 159.5))      # fork bolts, X
AB = [(x, z) for x in (138, 160) for z in (150, 166)]          # arch bolts, X and Z
BS = [(x, y) for x in (197, 223) for y in (512, 592, 618)]     # block screws
'''

BUILD = DATA + r'''
def rody(x, z, y0, y1, d): return T.createCylinderOrCone(P(x/10, y0/10, z/10), d/20, P(x/10, y1/10, z/10), d/20)
def cone(x, y, z0, z1, d0, d1): return T.createCylinderOrCone(P(x/10, y/10, z0/10), d0/20, P(x/10, y/10, z1/10), d1/20)
def bolt_room(b, x, z):
    """Hole, sunk head in front, nut pocket behind."""
    cut(b, rody(x, z, 530, 562, 5.5), rody(x, z, 530, 537.9, 9.5), lay(hexagon(0, 0, 8.2, 553.1, 562), "Y", x, z))
def run(_context):
    t0 = time.time(); doc, D = design(); doc.activate(); root = D.rootComponent; M = comps_of(root)["Machine (unchanged)"].bRepBodies
    C = fresh(root, NAME); steel = M.itemByName("YFrame Tubing").appearance; white = M.itemByName("Left Y Splash Shield 5mm PVC").appearance
    def put(name, b, a=steel):
        n = C.bRepBodies.add(b); n.name = name; n.appearance = a; return n
    # beam: EN 10056 angle 100 x 50 x 6, root radius 8, toes 4
    y0, y1 = LEG; z0 = TOP - 100
    b = join(box(-178, 178, y0, y1, z0, TOP-4), box(-178, 178, y0, y1-4, TOP-5, TOP), cut(box(-178, 178, y1-4.1, y1, TOP-4.1, TOP), cut(box(-179, 179, y1-4, y1+1, TOP-4, TOP+1), T.createCylinderOrCone(P(-18, (y1-4)/10, (TOP-4)/10), .4, P(18, (y1-4)/10, (TOP-4)/10), .4))))
    f = join(box(-178, 178, y0, y0+46, z0, z0+6), box(-178, 178, y0, y0+50, z0, z0+2), cut(box(-178, 178, y0+45.9, y0+50, z0+1.9, z0+6), cut(box(-179, 179, y0+46, y0+51, z0+2, z0+7), T.createCylinderOrCone(P(-18, (y0+46)/10, (z0+2)/10), .4, P(18, (y0+46)/10, (z0+2)/10), .4))))
    r = cut(box(-178, 178, y1-1, y1+8, z0+5, z0+14), T.createCylinderOrCone(P(-18, (y1+8)/10, (z0+14)/10), .8, P(18, (y1+8)/10, (z0+14)/10), .8))
    join(b, f, r); cut(b, *[rody(x, 189, 540, 550, 5.5) for t in XT for x in FB(t)], *[rody(s*x, z, 540, 550, 5.5) for s in S2 for x, z in AB])
    put("Rack beam, angle 100x50x6, 356 long", b)
    # forks: v6.1's plate, old screw holes filled, a cheek down each side of the leg
    for k, x in enumerate(XT):
        b = T.copy(M.itemByName("ISO20 Modular Fork Pair %d (X=%d)" % (k+1, x))); join(b, *[rod(x+u, 545.5, 203.15, 213.15, 9.6) for u in (-9, 9)])
        c0, c1 = (x-14, x+14) if abs(x) < 150 else sorted((math.copysign(142, x), math.copysign(165, x)))
        join(b, box(c0, c1, FACE[0], 542.4, 177, 204), box(c0, c1, 548.6, FACE[1], 177, 204))
        if abs(x) > 150: cut(b, box(*sorted((math.copysign(178, x), math.copysign(200, x))), 531, 560, 200, 215))
        for u in FB(x): bolt_room(b, u, 189)
        put("Fork pair %d, X %d (printed)" % (k+1, x), b, M.itemByName("ISO20 Modular Fork Pair %d (X=%d)" % (k+1, x)).appearance or white)
    # arches
    for s, side in ((-1, "left"), (1, "right")):
        X = lambda a, b: tuple(sorted((s*a, s*b)))
        b = join(box(*X(130, 178.2), FACE[0], FACE[1], 142, 175), box(*X(167, 178.2), FACE[0], FACE[1], 174, TOP), box(*X(178.1, 187.5), FACE[0], FACE[1], 142, 211), box(*X(187, 193), FACE[0], FACE[1], 200.15, 211),
                 box(*X(192.5, 252), 502, 604, 200.15, 211), box(*X(240, 252), 502, 604, 144, 201), box(*X(229, 241), 502, 604, 144, 170.15),
                 box(*X(193, 230), 500.5, 604.5, 164, 170.15), box(*X(193, 229), 604, 633, 164, 169.5))
        cut(b, box(*X(120, 178.2), 542.4, 548.6, 140, 204))
        for x, z in AB: bolt_room(b, s*x, z)
        for x, y in BS:
            top = 169.5 if y > 604 else 170.15
            cut(b, rod(s*x, y, 160, 175, 4.5), cone(s*x, y, top-2.2, top+.2, 4.0, 8.8))
            put("Screw M4x10 countersunk, block %s X %d Y %d" % (side, s*x, y), join(cone(s*x, y, top-2, top, 4, 8), rod(s*x, y, top-10, top-1.9, 4)))
        for x in (202, 218):
            for y in (537.5, 553.5): cut(b, rod(s*x, y, 160, 175, 3.5), cone(s*x, y, 163.8, 166, 6.8, 3.0))
        put("Rack arch %s (printed)" % side, b, white)
    n = 0
    for x, z in [(x, 189) for t in XT for x in FB(t)] + [(s*x, z) for s in S2 for x, z in AB]:
        n += 1; what = "fork" if z == 189 else "arch"
        b = cut(join(rody(x, z, 537.9, 557.9, 5), rody(x, z, 532.9, 537.9, 8.5)), lay(hexagon(0, 0, 4, 532.8, 535.4), "Y", x, z))
        put("Screw M5x20, %s #%d" % (what, n), b); put("Nut M5, %s #%d" % (what, n), cut(lay(hexagon(0, 0, 8, 553.1, 558.1), "Y", x, z), rody(x, z, 553, 559, 5)))
    big = [b for b in C.bRepBodies if b.name.startswith(("Rack", "Fork"))]
    print(json.dumps(dict(bodies=C.bRepBodies.count, lumps=[b.name for b in big if b.lumps.count != 1], cm3={b.name[:16]: round(b.volume, 1) for b in big}, secs=round(time.time()-t0))))
'''

CHECK = DATA + r'''
def shift(b, dx=0, dy=0, dz=0):
    c = T.copy(b); m = adsk.core.Matrix3D.create(); m.translation = V(dx/10, dy/10, dz/10); T.transform(c, m); return c
def run(_context):
    t0 = time.time(); doc, D = design(); root = D.rootComponent; comps = comps_of(root); M = comps["Machine (unchanged)"].bRepBodies; bad = []
    if NAME not in comps: print(json.dumps(dict(result="FAIL", bad=["no rack drawn"]))); return
    mine = {b.name: b for b in comps[NAME].bRepBodies}
    for stem, n in (("Rack beam", 1), ("Fork pair", 7), ("Rack arch", 2), ("Screw M5x20", 22), ("Nut M5", 22), ("Screw M4x10", 12)):
        k = sum(x.startswith(stem) for x in mine)
        if k != n: bad.append("%s: %d drawn, %d wanted" % (stem, k, n))
    big = {n: b for n, b in mine.items() if n.startswith(("Rack", "Fork"))}
    for n, b in big.items():
        if b.lumps.count != 1: bad.append("in pieces: " + n)
        l = lim(b)
        if n.startswith(("Fork", "Rack arch")) and sorted((l[1]-l[0], l[3]-l[2], l[5]-l[4]))[1] > 250: bad.append("too big for the 256 printer bed: " + n)
    # 1. the 14 places: the ring that holds each tool is where v6.1 has it, and so is its holder
    ring = set()
    for n, b in big.items():
        for f in b.faces:
            g = f.geometry
            if n.startswith("Fork") and g.surfaceType == adsk.core.SurfaceTypes.CylinderSurfaceType and abs(g.radius*20 - 29.12) < .02: ring.add((round(g.origin.x*10), round(g.origin.y*10, 1)))
    if ring != {(x, round(y, 1)) for x in XT for y in (YF, YR)}: bad.append("tool places: %s" % sorted(ring))
    # 2. nothing overlaps, parked
    def ok(n, o):
        if "Nut M5" in n[:6] + o[:6] and "Screw M5x20" in n[:11] + o[:11]: return "thread in its nut"
        if "Screw M4x10" in n and "HGH15CA" in o or "Screw M4x10" in n and "Body" in o and "Machine" in o: return "thread in the block"
        if "Rack arch" in n and "Sliders" in o: return "slider screw heads in their countersinks" 
    was = {"Fork": tuple(b.name for b in M if b.name.startswith("ISO20 Modular Fork"))}
    b2, passed, same = overlaps(comps, NAME, was, ok); bad += b2
    # 3. along the stroke, against all that stands still
    ride = lambda n: n.startswith(("HGH15", "ISO20", "ATC HGH15", "ATC CY3B10 Sl", "ATC Fork")) or "Sliders" in n
    box0 = lambda l: 494 <= l[2] and l[3] <= 637 and 140 <= l[4] and l[5] <= 260 and max(abs(l[0]), abs(l[1])) < 240       # holders, blocks, sliders: they ride too
    still = [(cn, b, lim(b)) for cn, b in shown(comps, (NAME,))]
    CURTAIN = ("Body1 (67)", "Body2 (21)")       # two soft sheets at the front of the rack (D-423): v6.1's rack pushed through them as well
    still = [(cn, b, l) for cn, b, l in still if not (cn.startswith("Machine") and b.name in CURTAIN) and not (cn[:7] in ("Machine", "Screws ") and box0(l)) and l[1] > -260 and l[0] < 260 and l[3] > 340 and l[2] < 640 and l[5] > 100 and l[4] < 215]
    hits = {}
    for d in (40, 80, 120, STROKE):
        for n, b in mine.items():
            c = shift(b, dy=-d); l = lim(c)
            for cn, o, k in still:
                if near(l, k):
                    v = common(c, o)
                    if v > 1: hits[(n[:30], o.name[:40])] = max(hits.get((n[:30], o.name[:40]), 0), v)
    bad += ["on the way, %s / %s: %.0f mm3" % (a, b, v) for (a, b), v in hits.items()]
    # 3b. what rides with it and v6.1 drew: carriages against the stop, sliders on their cylinders
    seal = lim(M.itemByName("Body2 (18)")); stop = min(f.boundingBox.minPoint.y*10 for f in comps["Bed (v7C)"].bRepBodies.itemByName("Rack cylinder mount left front, flat at Z 140").faces if f.geometry.surfaceType == 0 and abs(f.boundingBox.maxPoint.y-f.boundingBox.minPoint.y) < 1e-4 and abs(f.boundingBox.maxPoint.x-f.boundingBox.minPoint.x) > 3.9 and f.boundingBox.minPoint.y > 33)
    if abs(seal[2] - STROKE - stop) > .05: bad.append("stop at Y %.2f, carriage at the end of the stroke at %.2f" % (stop, seal[2]-STROKE))
    room = lim(M.itemByName("Body6 (4)"))[2] - STROKE - lim(M.itemByName("Body2 (16)"))[3]
    if room < 5: bad.append("slider only %.1f from the end of its cylinder" % room)
    # 4. the spindle on every tool, rack out: down on it, 7 and 14.5 out, then up
    AX, DZ = (-235.0, 450.47-TT), -217.4                         # spindle axis; down to the tools: 17 more than v7C, the head rides higher (D-559)
    if DZ < -220: bad.append("the Z travel does not reach the tools")
    if (YR-STROKE) + 14.5 > AX[1]: bad.append("rear row: the gantry stops %.2f before a tool is out of its fork" % ((YR-STROKE) + 14.5 - AX[1]))
    head = [b for b in M if not b.attributes.itemByName("v7C", "dropped") and lim(b)[3] <= 505.6 and lim(b)[0] >= -310 and lim(b)[1] <= -160 and lim(b)[4] > 370 and lim(b)[5] < 830 and lim(b)[2] > 370]
    head += [b for b in comps["Plates (v7C)"].bRepBodies if b.name.startswith("Tram")] + list(comps["Coolant ring (v7C)"].bRepBodies); low = [b for b in head if lim(b)[4] + DZ < 262]
    out = [(n, shift(b, dy=-STROKE)) for n, b in big.items()]; out = [(n, b, lim(b)) for n, b in out]; spin = {}
    for x in XT:
        for y, w in ((YF, -1), (YR, 1)):
            for e, up in ((0, 0), (7, 0), (14.5, 0), (14.5, 30)):
                for h in low:
                    c = shift(h, x-AX[0], y-STROKE-AX[1]+w*e, DZ+up); l = lim(c)
                    for n, b, k in out:
                        if near(l, k):
                            v = common(c, b)
                            if v > 1: spin[(h.name[:30], n[:16])] = max(spin.get((h.name[:30], n[:16]), 0), v)
    bad += ["spindle down, %s / %s: %.0f mm3" % (a, b, v) for (a, b), v in spin.items()]
    # 5. walls round the holes in the steel, and the room under the tools
    beam = mine["Rack beam, angle 100x50x6, 356 long"]; w = [wall(beam, "Y", (x, z), *LEG, 2.75) for x, z in [(x, 189) for t in XT for x in FB(t)] + [(s*x, z) for s in S2 for x, z in AB]]
    if min(w) < 3: bad.append("wall in the beam %.2f" % min(w))
    if lim(beam)[4] + 6 > 110.01: bad.append("flange higher than v6.1's floor")
    print(json.dumps(dict(result="FAIL" if bad else "PASS", bad=bad[:50], passed=passed, same_as_v61=same, still=len(still), spindle_parts=[b.name[:22] for b in low], least_wall=min(w), bodies=len(mine), secs=round(time.time()-t0))))
'''

if __name__ == "__main__":
    if sys.argv[1:] == ["build"]:
        from v7c_hide import hide
        print(Fusion().script(BUILD, read_only=False)); print(hide(REPLACED), "v6.1 bodies hidden")
    sys.exit(0 if say(Fusion().script(CHECK)) else 1)
