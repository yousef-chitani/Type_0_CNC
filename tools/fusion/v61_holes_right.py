"""Type_0_v6.1: draws the missing holes and puts the wrong ones right (task 40, D-520; tables a and b of
docs/superpowers/specs/2026-12-25-fastener-register-and-reach-design.md). Run once on version 23, inside Fusion.

MODE "check" changes nothing: every new hole must start in solid metal, and the ring 1, 2 and 3 mm outside its wall must be
solid too. MODE "do" runs the stages in STAGES, one per call: casting, tubes, rails, move, lengths. New holes are drawn at the
tap drill size, like the rest of the model. A hole is moved by filling it and cutting its own shape again (threads and chamfers
kept): moving its faces crashed Fusion on 26 Dec.

The HGR15 rails were stretched from 300 to 350 (D-388) without a sixth hole. LiMo: "Bolt holes are symmetrically positioned
relative to both rail ends", so a 350 rail has six, 25 from each end. The Z plate already has those; the rails are put right."""
import adsk.core, adsk.fusion, json, math

MODE, STAGES = "check", ()
MACHINE, SCREWS = "Machine (unchanged):1", "Screws of the machine (D-518):1"
CAST, TUBE_X, TUBE_1, TUBE_2, ZPLATE = "EG Monolithic Base (D-397)", "XGantry Tubing", "YFrame Tubing", "YFrame Tubing (1)", "Body1 (26)"
X, Y, Z = 0, 1, 2
S2 = (-1, 1)
STUDS = [(sx * x, y) for y, x in ((120, 180), (80, 60), (260, 180), (260, 60), (480, 200), (620, 200)) for sx in S2]
# stage: [(body, axis, diameter, from, to, [(the two other coordinates, in x y z order)])]; "from" is the open end
NEW = {
    "casting": [(CAST, Z, 8.0, 80, 112, STUDS),                                                              # cast round the stud
                (CAST, Z, 6.8, 140, 109, [(x, y) for y in (85, 285) for x in (-175, -75, 75, 175)]),          # M8, tip at 111
                (CAST, Z, 3.33, 140, 127.7, [(x, y) for x in (-210, 210) for y in range(351, 652, 60)])],      # M4, tip at 129.7
    "tubes": [(TUBE_X, Y, 5.04, 556.5, 564.5, [(sx * x, z) for sx in S2 for x in (350, 380) for z in (335, 395)]),
              (TUBE_X, Y, 5.04, 676.5, 668.5, [(sx * x, z) for sx in S2 for x in (350, 380) for z in (335, 395)]),
              (TUBE_X, Z, 5.04, 430, 422, [(376, 601.5), (376, 631.5)]),
              (TUBE_1, X, 5.04, -325, -331, [(y, 160) for y in (160, 330, 500, 670)]),
              (TUBE_2, X, 5.04, 325, 331, [(y, 160) for y in (160, 330, 500, 670)]),
              (TUBE_1, Z, 5.04, 200, 194, [(-365, 15.6)]), (TUBE_2, Z, 5.04, 200, 194, [(365, 15.6)])]}
# (body, axis of the hole, plug radius, from, to, holes (the two other coordinates), shift, further copies of the last hole at)
MOVE = {"rails": [("2Z HGR15 Rail", Y, 4.2, 518.5, 533.5, [(-287, z) for z in range(304, 545, 60)], (0, 0, -5), [(0, 0, 60)]),
                  ("2Z HGR15 Rail (1)", Y, 4.2, 518.5, 533.5, [(-183, z) for z in range(304, 545, 60)], (0, 0, -5), [(0, 0, 60)]),
                  ("Body1 (45)", Z, 4.2, 140, 155, [(-210, y) for y in range(356, 597, 60)], (0, -5, 0), [(0, 60, 0)]),
                  ("Body2 (15)", Z, 4.2, 140, 155, [(210, y) for y in range(356, 597, 60)], (0, -5, 0), [(0, 60, 0)])],
        "move": [("Body1 (5)", Z, 3.6, 430, 460, [(-345.5, 593.5), (-345.5, 639.5)], (0.75, 0, 0), []),       # X BF12 riser
                 ("Body1 (4)", Z, 3.6, 200, 230, [(-388, 699), (-342, 699)], (0, -0.75, 0), []),              # Y1 BF12 riser
                 ("Body1 (6)", Z, 3.6, 200, 230, [(342, 699), (388, 699)], (0, -0.75, 0), []),                # Y2 BF12 riser
                 (TUBE_1, Z, 3.0, 193.7, 200, [(-380, 40), (-350, 40)], (0, 0.65, 0), []),
                 (TUBE_2, Z, 3.0, 193.7, 200, [(350, 40), (380, 40)], (0, 0.65, 0), [])]}
# rail screws: 5 along with their holes, and one more for the sixth hole: (names in order, shift, copy of the last one, its name)
ZR = lambda *n: ["M4x16" + (f" ({k})" if k else "") for k in n]
RAIL_SCREWS = [(ZR(8, 6, 4, 2, 0), (0, 0, -5), (0, 0, 60), "M4x16 (40)"), (ZR(9, 7, 5, 3, 1), (0, 0, -5), (0, 0, 60), "M4x16 (41)"),
               ([f"ATC HGR15 Rails | M4x20_{k}" for k in range(1, 6)], (0, -5, 0), (0, 60, 0), "ATC HGR15 Rails | M4x20_11"),
               ([f"ATC HGR15 Rails | M4x20_{k}" for k in range(6, 11)], (0, -5, 0), (0, 60, 0), "ATC HGR15 Rails | M4x20_12")]
# stage "lengths": all point down (-Z): (names, thread, change of length, new names)
LENGTHS = [([f"ATC HGH15CA Carriages | M4x12_{k}" for k in range(1, 17)], 4, -4, lambda n, k: n.replace("M4x12", "M4x8")),
           ([f"ATC Fork Pairs | M5x12_{k}" for k in range(1, 15)], 5, 4, lambda n, k: n.replace("M5x12", "M5x16")),
           (["M4x12"] + [f"M4x12 ({k})" for k in range(1, 6)], 4, 4, lambda n, k: f"Z Ballscrew Nut | M4x16_{k + 1}")]
P = lambda p: adsk.core.Point3D.create(*(v / 10 for v in p))
IN = adsk.fusion.PointContainment.PointInsidePointContainment


def at(ax, t, uv):
    p = list(uv); p.insert(ax, t); return p


def ring(ax, t, uv, r, n=16):
    return [at(ax, t, (uv[0] + r * math.cos(2 * math.pi * k / n), uv[1] + r * math.sin(2 * math.pi * k / n))) for k in range(n)]


def shift(tmp, b, d):
    m = adsk.core.Matrix3D.create(); m.translation = adsk.core.Vector3D.create(*(v / 10 for v in d)); tmp.transform(b, m)


def run(_context):
    app = adsk.core.Application.get(); doc = app.activeDocument
    assert doc.name.split(" v")[0] == "Type_0_v6.1", doc.name
    root = adsk.fusion.Design.cast(app.activeProduct).rootComponent; occ = {o.fullPathName: o for o in root.allOccurrences}
    comp = occ[MACHINE].component; body = {b.name: b for b in comp.bRepBodies}; log = []
    if MODE == "check":
        for stage, rows in NEW.items():
            for name, ax, d, t0, t1, places in rows:
                b = body[name]; s = 1 if t1 > t0 else -1; n = int(abs(t1 - t0)); ts = [t0 + s * (0.3 + i * (abs(t1 - t0) - 0.6) / n) for i in range(n + 1)]
                for uv in places:
                    solid = lambda r: all(b.pointContainment(P(p)) == IN for t in ts for p in (ring(ax, t, uv, r) if r else [at(ax, t, uv)]))
                    bad = [r for r in (0, d / 2 - 0.05, d / 2 + 1, d / 2 + 2, d / 2 + 3) if not solid(r)]
                    past = b.pointContainment(P(at(ax, t1 + s * 1.0, uv))) == IN
                    log.append([stage, name[:12], "XYZ"[ax], uv, d, "not solid at r " + str([round(r, 2) for r in bad]) if bad else "ok", "blind" if past else "through"])
        allb = {b.name: b for o in (MACHINE, SCREWS) for b in occ[o].component.bRepBodies}
        for stage, rows in MOVE.items():
            for name, ax, rp, t0, t1, places, sh, more in rows:
                b = body[name]; rim = lambda uv, r: all(b.pointContainment(P(p)) == IN for t in (t0 + 0.3, (t0 + t1) / 2, t1 - 0.3) for p in ring(ax, t, uv, r))
                for uv in places:
                    d = list(sh); d.pop(ax); e = (uv[0] + d[0], uv[1] + d[1])
                    log.append([stage, name, uv, "hole open" if b.pointContainment(P(at(ax, (t0 + t1) / 2, uv))) != IN else "NO HOLE", "plug in metal" if rim(uv, rp) else "PLUG RIM NOT SOLID"])
        for names in [x[0] for x in RAIL_SCREWS] + [x[0] for x in LENGTHS]:
            log.append([names[0], len(names), "missing " + str([n for n in names if n not in allb]),
                        "faces " + str(sorted({allb[n].faces.count for n in names if n in allb})), [[round(v * 10, 2) for q in (allb[n].boundingBox.minPoint, allb[n].boundingBox.maxPoint) for v in (q.x, q.y, q.z)] for n in (names[0], names[-1]) if n in allb]])
        print(json.dumps(log)); return
    tmp = adsk.fusion.TemporaryBRepManager.get()
    for stage in STAGES:
        for name, ax, d, t0, t1, places in NEW.get(stage, []):
            b = body[name]; s = 1 if t1 > t0 else -1; v0 = b.volume; tools = adsk.core.ObjectCollection.create()
            through = b.pointContainment(P(at(ax, t1 + s * 1.0, places[0]))) != IN
            for uv in places:                      # start 1 mm outside; end exactly, or 0.5 into the open space of a tube
                tools.add(comp.bRepBodies.add(tmp.createCylinderOrCone(P(at(ax, t0 - s, uv)), d / 20, P(at(ax, t1 + s * 0.5 * through, uv)), d / 20)))
            i = comp.features.combineFeatures.createInput(b, tools); i.operation = adsk.fusion.FeatureOperations.CutFeatureOperation; i.isKeepToolBodies = False
            comp.features.combineFeatures.add(i)
            log.append([stage, name, d, len(places), "removed mm3 per hole", round((v0 - b.volume) * 1000 / len(places), 2), "expected", round(math.pi * d * d / 4 * abs(t1 - t0), 2)])
        if stage == "casting":
            for name in ("M8 Shear Stud 1", "M8 Shear Stud 4"):
                b = body[name]; c = adsk.core.ObjectCollection.create(); c.add(b); y = 12.0 - (b.boundingBox.minPoint.y + b.boundingBox.maxPoint.y) / 2
                i = comp.features.moveFeatures.createInput2(c); V = adsk.core.ValueInput.createByReal
                i.defineAsTranslateXYZ(V(0), V(y), V(0), True); comp.features.moveFeatures.add(i); log.append([name, "moved Y", round(y * 10, 3)])
        for name, ax, rp, t0, t1, places, sh, more in MOVE.get(stage, []):
            b = body[name]; v0 = b.volume; n0 = b.faces.count; B = adsk.fusion.BooleanTypes; plugs, voids = [], []
            for uv in places:
                plug = lambda: tmp.createCylinderOrCone(P(at(ax, t0, uv)), rp / 10, P(at(ax, t1, uv)), rp / 10)
                v = plug(); assert tmp.booleanOperation(v, tmp.copy(b), B.DifferenceBooleanType); plugs.append(plug()); voids.append(v)
            for d in more: v = tmp.copy(voids[-1]); shift(tmp, v, d); voids.append(v)
            hole = voids[0].volume
            for v in voids: shift(tmp, v, sh)
            for tools, op in ((plugs, adsk.fusion.FeatureOperations.JoinFeatureOperation), (voids, adsk.fusion.FeatureOperations.CutFeatureOperation)):
                c = adsk.core.ObjectCollection.create()
                for t in tools: c.add(comp.bRepBodies.add(t))
                i = comp.features.combineFeatures.createInput(b, c); i.operation = op; i.isKeepToolBodies = False; comp.features.combineFeatures.add(i)
            log.append([stage, name, len(places), "holes moved", sh, "one hole mm3", round(hole * 1000, 1), "body change mm3", round((b.volume - v0) * 1000, 2), "faces", n0, b.faces.count, "bodies", comp.bRepBodies.count])
        if stage == "rails":
            for names, sh, more, new in RAIL_SCREWS:
                c = next(occ[o].component for o in (MACHINE, SCREWS) if occ[o].component.bRepBodies.itemByName(names[0])); V = adsk.core.ValueInput.createByReal
                col = adsk.core.ObjectCollection.create()
                for n in names: col.add(c.bRepBodies.itemByName(n))
                i = c.features.moveFeatures.createInput2(col); i.defineAsTranslateXYZ(*(V(v / 10) for v in sh), True); c.features.moveFeatures.add(i)
                last = c.bRepBodies.itemByName(names[-1]); t = tmp.copy(last); shift(tmp, t, more); nb = c.bRepBodies.add(t); nb.name = new
                if last.appearance: nb.appearance = last.appearance
                log.append([nb.name, "added at", [round(v * 10, 2) for v in (nb.boundingBox.minPoint.x, nb.boundingBox.minPoint.y, nb.boundingBox.minPoint.z)], "moved", col.count, sh])
        if stage == "lengths":
            for names, m, dl, new in LENGTHS:
                c = next(occ[o].component for o in (MACHINE, SCREWS) if occ[o].component.bRepBodies.itemByName(names[0])); out = []
                for k, n in enumerate(names):
                    b = c.bRepBodies.itemByName(n); bb = b.boundingBox; mid = [(bb.minPoint.x + bb.maxPoint.x) * 5, (bb.minPoint.y + bb.maxPoint.y) * 5]; tip = bb.minPoint.z * 10; v0 = b.volume
                    lo, hi, r = (tip - 1, tip - dl, m / 2 + 0.3) if dl < 0 else (tip - dl, tip + 1, m / 2)
                    col = adsk.core.ObjectCollection.create(); col.add(c.bRepBodies.add(tmp.createCylinderOrCone(P(mid + [lo]), r / 10, P(mid + [hi]), r / 10)))
                    i = c.features.combineFeatures.createInput(b, col); O = adsk.fusion.FeatureOperations; i.operation = O.CutFeatureOperation if dl < 0 else O.JoinFeatureOperation; i.isKeepToolBodies = False
                    c.features.combineFeatures.add(i); b.name = new(n, k); out.append((round(b.boundingBox.minPoint.z * 10 - tip, 2), round((b.volume - v0) * 1000, 1), b.faces.count))
                log.append([names[0], len(names), "now", b.name, "tip moved, mm3, faces", sorted(set(out))])
    print(json.dumps(log))
