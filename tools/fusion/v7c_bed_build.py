"""Drawing part of v7c_bed_cad.py (run that one). BUILD runs inside Fusion after COMMON; REPLACED: rows of before_boxes.json."""

REPLACED = {"Y tubes: the bed has them with M8 holes": [0, 3], "tub walls: the bed has them down to the floor": [185, 186, 187],
            "rack cylinder mounts: the bed has them cut flat at Z 140": [215, 216, 217, 218], "fixture plate: 3 shorter at the back": [183]}

BUILD = r'''
def holder(x0, x1, y0, y1, floor, wall, nuts, posts):
    """Printed table inside a tube: holds nuts up against the top wall. wall = underside of that wall."""
    b = box(x0, x1, y0, y1, wall-16, wall-.5)
    join(b, *[box(x-5, x+5, y-5, y+5, floor, wall-16) for x, y in posts])
    return b

def run(_context):
    t0 = time.time(); doc, D = design(); doc.activate(); root = D.rootComponent
    for o in list(root.occurrences):
        if o.component.name == BED: o.deleteMe()
    M = next(o.component for o in root.occurrences if o.component.name == "Machine (unchanged)").bRepBodies
    look = {"steel": M.itemByName("YFrame Tubing").appearance, "white": M.itemByName("Left Y Splash Shield 5mm PVC").appearance}
    C = root.occurrences.addNewComponent(adsk.core.Matrix3D.create()).component; C.name = BED
    def put(name, b, a="steel"):
        n = C.bRepBodies.add(b); n.name = name
        if a in look: n.appearance = look[a]
        return n
    old = lambda n: T.copy(M.itemByName(n))

    # cross tubes: 9 mm holes in the top wall only
    for i, yc in enumerate(CROSS, 1):
        b = lay(tube(80, 4, -405, 405), "X", yc, 40)
        at = [(s*x, yc+q*20) for s in S2 for x in YB for q in S2]
        at += [(s*x, yc+q*14) for s in S2 for x in PR for q in S2] if i < 3 else [(s*RX+q*14, yc) for s in S2 for q in S2]
        cut(b, *[rod(x, y, 74, 82, 9) for x, y in at], *[rod(x, yc, -2, 6, 6.8) for x in HOLD])
        put("Cross tube %d, 80x80x4, 810 long, Y %d" % (i, yc), b)
        for s in S2:
            put("Cap 80x80x4, cross tube %d, X %+d" % (i, s), lay(cap(80, 4, 405, 3), "X", yc, 40, s), "white")
            p = lay(prism(71.4, 71.4, 4, 300, 312), "X", yc, 40, s)
            put("Sand plug, cross tube %d, X %+d" % (i, s), p, "white")

    # Y tubes: v6.1's tube, underside made whole, then M8 tap holes and the lead holes
    for n, s, side in (("YFrame Tubing", -1, "left"), ("YFrame Tubing (1)", 1, "right")):
        b = join(old(n), box(*sorted((s*338, s*392)), 0, 710, 80, 86.3))
        cut(b, *[rod(s*x, yc+q*20, 79, 88, 6.8) for x in YB for yc in CROSS for q in S2], *[rod(s*360, y, 79, 88, 14) for y in LEAD])
        across = lambda x0, x1, y, z, d: T.createCylinderOrCone(P(s*x0/10, y/10, z/10), d/20, P(s*x1/10, y/10, z/10), d/20)
        join(b, *[rod(s*x, 40, 193.7, 200, 5.6) for x in (350, 380)])                         # M6 in the top 0.65 along, two more, four in the inner wall (D-520)
        if s > 0: join(b, *[across(398.7, 405, y, z, 5.6) for y in (41.5, 341.5, 641.5) for z in (142.5, 157.5)])      # the Y chain is gone
        cut(b, *[rod(s*x, y, 193, 201, 5.04) for x, y in TAPS], *[across(324, 332, y, 160, 5.04) for y in SHIELD])
        put("Y tube %s, 120x80x6, 710 long" % side, b)

    # risers: 9 mm below, 14 mm above each screw for the key
    HD = [75, 175]
    for i, yc in enumerate(CROSS[:2], 1):
        b = lay(tube(60, 4, -225, 225), "X", yc, 110); at = [(s*x, yc+q*14) for s in S2 for x in PR for q in S2]
        cut(b, *[rod(x, y, 78, 86, 9) for x, y in at], *[rod(x, y, 134, 142, 14) for x, y in at], *[rod(s*x, yc, 134, 142, 9) for s in S2 for x in HD])
        put("Plate riser %d, 60x60x4, 450 long" % i, b)
        for s in S2: put("Cap 60x60x4, plate riser %d, X %+d" % (i, s), lay(cap(60, 4, 225, 2), "X", yc, 110, s), "white")
    for s, side in ((-1, "left"), (1, "right")):
        b = lay(tube(60, 4, RY0, RY1), "Y", s*RX, 110); at = [(s*RX+q*14, yc) for q in S2 for yc in CROSS[2:]]
        cut(b, *[rod(x, y, 78, 86, 9) for x, y in at], *[rod(x, y, 134, 142, 14) for x, y in at],
            *[rod(s*RX, 351+60*k, 134, 142, 3.3) for k in range(6)],                        # M4, rail 350 long: six holes, 25 from each end (D-520)
            *[rod(s*x, y, 134, 142, 4.2) for x, y in MOUNT])                                  # M5, cylinder mounts
        put("Rack riser %s, 60x60x4, 363 long" % side, b)
        put("Cap 60x60x4, rack riser %s, rear" % side, lay(cap(60, 4, RY1, 2), "Y", s*RX, 110), "white")
        put("Cap 60x60x4, rack riser %s, front" % side, lay(cap(60, 4, -RY0, 2), "Y", s*RX, 110, -1), "white")

    # floor and walls of the tub
    b = box(-324, 324, 0, 710, 80, 85)
    cut(b, *[box(-228, 228, yc-31, yc+31, 79, 86) for yc in CROSS[:2]], *[box(s*RX-31, s*RX+31, RY0-3, RY1+3, 79, 86) for s in S2], rod(0, 660, 79, 86, 50),
        *[join(rod(21*i, 660+21*j, 79, 86, 3.4), T.createCylinderOrCone(P(2.1*i, 66+2.1*j, 8.33), .16, P(2.1*i, 66+2.1*j, 8.51), .325)) for i in S2 for j in S2])   # countersunk M3 of the drain collar
    put("Floor of the tub, 5 mm foam PVC, 648 x 710", b, "white")
    for n, x0, x1, side in (("Left Y Splash Shield 5mm PVC", -321.8, -316.8, "left"), ("Right Y Splash Shield 5mm PVC", 316.8, 321.8, "right")):
        put("Tub wall %s, 5 mm PVC, 710 x 185" % side, join(old(n), box(x0, x1, 0, 710, 85, 123)), "white")
    f = join(old("Front Splash Wall 5mm PVC (Z122..190)"), box(-316.8, 316.8, 0, 5, 85, 123)); r = T.copy(f)
    put("Tub wall front, 5 mm PVC, 634 x 105", f, "white")
    m = adsk.core.Matrix3D.create(); m.translation = V(0, 70.5, 0); T.transform(r, m)
    put("Tub wall rear, 5 mm PVC, 634 x 105 (new)", r, "white")

    p = old("Fixture Plate 6082 450x280x25"); look["plate"] = M.itemByName("Fixture Plate 6082 450x280x25").appearance; put("Fixture plate 6082, 450x275x25", cut(p, box(-300, 300, PE, 340, 130, 170), box(-300, 300, 30, PF, 130, 170)), "plate")

    # rack cylinder mounts: the legs that hung beside the casting are cut off at Z 140
    for n, what in (("Body1 (47)", "left front"), ("Body2 (17)", "left rear"), ("Body3 (11)", "right front"), ("Body4 (9)", "right rear")):
        s, y = (-1 if "left" in what else 1), (MY if "front" in what else 655)
        b = join(cut(old(n), box(-250, 250, 300, 700, 100, 140)), *[rod(s*x, 335 if y < 400 else y, 140, 197, 5.7) for x in (195, 231.5)])   # v6.1's holes filled, drilled again
        if y < 400:                                                                               # grown by its own slices, so that the cylinder's hole goes on through
            grow = lambda c, *d: join(b, away(c, *d)); slab = lambda *q: (lambda c: (T.booleanOperation(c, box(*q), B.IntersectionBooleanType), c)[1])(T.copy(b))
            grow(slab(-250, 250, 325, 329.1, 139, 198), 0, -3); grow(slab(-250, 250, 322, 325.1, 165.9, 198), 0, -1.6)
            join(b, box(*sorted((s*186.5, s*189.1)), 323, 344, 140, 197), box(*sorted((s*186.5, s*189.1)), 321.4, 323.1, 165.9, 197))
            under = T.createBox(adsk.core.OrientedBoundingBox3D.create(P(s*21, 32.24-.7071, 16.69-.7071), V(1, 0, 0), V(0, .70711, -.70711), 7, 2, 2)); T.booleanOperation(under, box(-250, 250, 310, 323, 160, 175), B.IntersectionBooleanType); cut(b, under)   # the lip's underside at 45 degrees: prints without support
        for x in (195, 228):
            cone = T.createCylinderOrCone(P(s*x/10, y/10, 19.35), .25, P(s*x/10, y/10, 19.61), .51)
            if x == 195 and "front" in what and STOP < 339: cut(b, box(*sorted((s*191, s*231)), STOP, 340, 139, 168), box(*sorted((s*186, s*239)), 341, 345, 139, 171.5))     # the stop, and room for the arch above and beside it
            cut(b, rod(s*x, y, 139, 198, 5.5), cone, rod(s*x, y, 196.1, 198, 10.2))
            c = T.createCylinderOrCone(P(s*x/10, y/10, 19.35), .25, P(s*x/10, y/10, 19.6), .5)
            put("Screw M5x60 countersunk, cylinder mount %s, X %d" % (what, s*x), join(rod(s*x, y, 136, 193.6, 5), c))
        put("Rack cylinder mount %s, flat at Z 140" % what, b)

    # bolts, washers, nuts (plain shapes, no thread): ISO 4017, 7089, 4762, 4032
    k = 0
    for i, yc in enumerate(CROSS, 1):
        for s in S2:
            for x in YB:
                for q in S2:
                    k += 1; X, Y = s*x, yc+q*20
                    put("Bolt M8x16, Y tube, cross tube %d #%d" % (i, k), join(rod(X, Y, 74.4, 90.4, 8), hexagon(X, Y, 13, 69.1, 74.4)))
                    put("Washer M8, Y tube, cross tube %d #%d" % (i, k), cut(rod(X, Y, 74.4, 76, 16), rod(X, Y, 74, 77, 8.4)))
    k = 0
    def screw(X, Y, what):
        nonlocal k; k += 1
        put("Screw M8x20 cap head, %s #%d" % (what, k), cut(join(rod(X, Y, 64, 84, 8), rod(X, Y, 84, 92, 13)), hexagon(X, Y, 6, 88, 93)))
        put("Nut M8, %s #%d" % (what, k), cut(hexagon(X, Y, 13, 69.2, 76), rod(X, Y, 69, 77, 8)))
    for i, yc in enumerate(CROSS[:2], 1):
        for s in S2:
            for x in PR:
                for q in S2: screw(s*x, yc+q*14, "plate riser %d" % i)
            for x in HD: put("Nut M8, hold-down, riser %d, X %+d" % (i, s*x), cut(hexagon(s*x, yc, 13, 129.2, 136), rod(s*x, yc, 129, 137, 8)))
            b = holder(*sorted((s*110, s*215)), yc-25, yc+25, 4, 76, 0, [(s*x, yc+q*19) for x in (116, 209) for q in S2])
            cut(b, *[hexagon(s*x, yc+q*14, 13.3, 69.2, 77) for x in PR for q in S2], *[rod(s*x, yc+q*14, 62, 70, 9) for x in PR for q in S2])
            put("Nut holder, cross tube %d, X %+d (printed)" % (i, s), b, "white")
            b = join(box(*sorted((s*63, s*110)), yc-10, yc+10, 120, 135.5), box(*sorted((s*110, s*140)), yc-5.5, yc+5.5, 120, 135.5), box(*sorted((s*140, s*187)), yc-10, yc+10, 120, 135.5),
                     *[box(s*x-5, s*x+5, yc-5, yc+5, 84, 120) for x in (100, 150)])
            cut(b, *[hexagon(s*x, yc, 13.3, 129.2, 137) for x in HD], *[rod(s*x, yc, 119, 130, 9) for x in HD])
            put("Nut holder, plate riser %d, X %+d (printed)" % (i, s), b, "white")
    for s, side in ((-1, "left"), (1, "right")):
        for i, yc in ((3, CROSS[2]), (4, CROSS[3])):
            for q in S2: screw(s*RX+q*14, yc, "rack riser %s, cross tube %d" % (side, i))
            b = holder(s*RX-30, s*RX+30, yc-14, yc+14, 4, 76, 0, [(s*RX+q*25, yc+w*9) for q in S2 for w in S2])
            cut(b, *[hexagon(s*RX+q*14, yc, 13.3, 69.2, 77) for q in S2], *[rod(s*RX+q*14, yc, 62, 70, 9) for q in S2])
            put("Nut holder, cross tube %d, X %+d (printed)" % (i, s), b, "white")
    faces = {b.name: b.faces.count for b in C.bRepBodies if b.name.startswith(("Cross", "Plate r", "Rack r", "Y tube", "Floor", "Tub"))}
    print(json.dumps(dict(bodies=C.bRepBodies.count, faces=faces, lumps=[b.name for b in C.bRepBodies if b.lumps.count != 1], secs=round(time.time()-t0))))
'''
