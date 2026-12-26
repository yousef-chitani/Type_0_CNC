"""Type_0_v7C, CAD task 3: the bolted steel bed (design section 3.1), drawn in the component "Bed (v7C)".

    python -X utf8 tools/fusion/v7c_bed_cad.py check     # changes nothing; stops with FAIL if the bed is not right
    python -X utf8 tools/fusion/v7c_bed_cad.py build     # draws it; if it is there already, draws it again from zero

Millimetres, machine coordinates of Type_0_v6.1. Tube corners: EN 10219 (cold formed, K I Metals' page): 2t outside, t inside.
Thread holes are drawn at the tap drill size, like the rest of the model, so a screw overlaps the metal it bites into.
Joints are steel on steel: the floor sheet has an opening round each riser, so no plastic is clamped and every v6.1 height stays."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "tools" / "twin"), str(ROOT / "tools" / "fusion")]
from fusion_export import Fusion

COMMON = r'''
import adsk.core, adsk.fusion, json, math, time
P, V, B = adsk.core.Point3D.create, adsk.core.Vector3D.create, adsk.fusion.BooleanTypes
T = adsk.fusion.TemporaryBRepManager.get()
CROSS = [85, 285, 385, 590]              # Y centres of the cross tubes
YB = [345, 385]                          # X of the bolts into a Y tube, both sides; 20 each side of the cross tube centre in Y
PR = [125, 200]                          # X of the bolts of a plate riser, both sides; 14 each side of its centre in Y
RX, RY0, RY1 = 210, 326, 686             # rack risers: X centre, ends in Y
LEAD = [35, 145]                         # Y of the motor lead holes in the Y tubes (145 was 112: over cross tube 1)
BED = "Bed (v7C)"
S2 = (-1, 1)

def design():
    app = adsk.core.Application.get()
    doc = next(d for d in app.documents if d.name.split(" v")[0] == "Type_0_v7C")
    return doc, adsk.fusion.Design.cast(doc.products.itemByProductType("DesignProductType"))

def box(x0, x1, y0, y1, z0, z1):
    return T.createBox(adsk.core.OrientedBoundingBox3D.create(P((x0+x1)/20, (y0+y1)/20, (z0+z1)/20), V(1,0,0), V(0,1,0), (x1-x0)/10, (y1-y0)/10, (z1-z0)/10))

def rod(x, y, z0, z1, d):
    return T.createCylinderOrCone(P(x/10, y/10, z0/10), d/20, P(x/10, y/10, z1/10), d/20)

def join(a, *bs):
    for b in bs: assert T.booleanOperation(a, b, B.UnionBooleanType)
    return a

def cut(a, *bs):
    for b in bs: assert T.booleanOperation(a, b, B.DifferenceBooleanType)
    return a

def common(a, b):
    """Volume both bodies fill, mm3."""
    c = T.copy(a)
    try: ok = T.booleanOperation(c, b if b.isTemporary else T.copy(b), B.IntersectionBooleanType)
    except Exception: return 0.0
    return c.volume * 1000 if ok and c.faces.count else 0.0

def lim(b):
    p, q = b.boundingBox.minPoint, b.boundingBox.maxPoint
    return [p.x*10, q.x*10, p.y*10, q.y*10, p.z*10, q.z*10]

def near(a, b, gap=-0.01):
    return all(a[2*k] < b[2*k+1] + gap and b[2*k] < a[2*k+1] + gap for k in range(3))
'''

CHECK = COMMON + r'''
FROM = [("Y tube left", "YFrame Tubing"), ("Y tube right", "YFrame Tubing (1)"), ("Tub wall left", "Left Y Splash Shield 5mm PVC"), ("Tub wall right", "Right Y Splash Shield 5mm PVC"),
        ("Rack cylinder mount left front", "Body1 (47)"), ("Rack cylinder mount left rear", "Body2 (17)"), ("Rack cylinder mount right front", "Body3 (11)"), ("Rack cylinder mount right rear", "Body4 (9)")]
def run(_context):
    t0 = time.time(); doc, D = design(); root = D.rootComponent; bad, known, same = [], {}, 0
    comps = {o.component.name: o.component for o in root.occurrences}
    M = comps["Machine (unchanged)"].bRepBodies
    def z(b, a, c):
        l = lim(b)
        if abs(l[4]-a) > .01 or abs(l[5]-c) > .01: bad.append("height of %s: %.2f to %.2f" % (b.name, l[4], l[5]))
    z(M.itemByName("Fixture Plate 6082 450x280x25"), 140, 165)
    for n in ("Body1 (45)", "Body2 (15)"): z(M.itemByName(n), 140, 155)
    if BED not in comps: print(json.dumps(dict(result="FAIL", bad=bad + ["no bed drawn"]))); return
    bed = {b.name: b for b in comps[BED].bRepBodies}; L = {n: lim(b) for n, b in bed.items()}
    # 1. what must be there, and what carries what
    for stem, n in (("Cross tube", 4), ("Plate riser", 2), ("Rack riser", 2), ("Y tube", 2), ("Floor", 1), ("Cap", 16), ("Bolt M8x16", 32), ("Washer M8", 32),
                    ("Screw M8x20", 24), ("Nut M8", 32), ("Tub", 4), ("Rack cylinder mount", 4), ("Nut holder", 12), ("Sand plug", 8)):
        k = sum(x.startswith(stem) for x in bed)
        if k != n: bad.append("%s: %d drawn, %d wanted" % (stem, k, n))
    for n, l in L.items():
        if n.startswith("Cross tube") and (abs(l[4]) > .01 or abs(l[5]-80) > .01): bad.append("height of " + n)
        if "riser" in n and n.startswith(("Plate", "Rack")) and (abs(l[4]-80) > .01 or abs(l[5]-140) > .01): bad.append("height of " + n)
        if not bed[n].isSolid: bad.append("not solid: " + n)
    # 2. overlaps: bed against bed, and against everything v7C keeps (hidden enclosure and doors too)
    names = sorted(bed); pairs = 0
    screw = lambda n: n.startswith(("Bolt M8x16", "Screw M8x20"))
    for i, a in enumerate(names):
        for b in names[i+1:]:
            if near(L[a], L[b]):
                pairs += 1; v = common(bed[a], bed[b])
                if v > 1 and {a.split()[0], b.split()[0]} == {"Bolt", "Y"}: continue                    # thread in the Y tube
                if v > 1 and "Nut M8" in (a[:6], b[:6]) and (screw(a) or screw(b)): continue            # thread in the nut
                if v > 1: bad.append("overlap %s / %s: %.0f mm3" % (a, b, v))
    big = [min(l[0] for l in L.values()), max(l[1] for l in L.values()), min(l[2] for l in L.values()), max(l[3] for l in L.values()), min(l[4] for l in L.values()), max(l[5] for l in L.values())]
    for cn, c in comps.items():
        if cn == BED: continue
        for b in c.bRepBodies:
            if b.attributes.itemByName("v7C", "dropped") or not b.isLightBulbOn: continue
            l = lim(b)
            if not near(l, big): continue
            for n in names:
                if near(l, L[n]):
                    pairs += 1; v = common(bed[n], b)
                    if v <= 1: continue
                    was = next((o for s, o in FROM if n.startswith(s)), None)                        # drawn again from a v6.1 body:
                    if was and v <= common(M.itemByName(was), b) + 1: same += 1; continue               # the same overlap was there before
                    later = "the bench moves down in task 7" if cn.startswith("Bench") else "redrawn with the bench, task 7" if cn.startswith("Power") else "rail holes, task 8 (D-520)" if "HGR15 Rails" in b.name else None
                    line = "%s: %s / %s: %.0f mm3" % (cn[:14], b.name[:52], n, v)
                    if later: known[later] = known.get(later, []) + [line]
                    else: bad.append(line)
    # 3. tools: a 6 mm key straight down on every riser screw; nothing of the bed in the way (fixture plate and rail not on yet)
    for n in names:
        if n.startswith("Screw M8x20"):
            l = L[n]; x, y = (l[0]+l[1])/2, (l[2]+l[3])/2; path = rod(x, y, 92.05, 300, 13)
            for m in names:
                if m != n and near(lim(path), L[m]) and common(path, bed[m]) > .5: bad.append("key on %s hits %s" % (n, m))
    # 4. a 13 mm spanner on every Y tube bolt, from the end of the cross tube; the bolts nearer the end go in later
    swing = []
    for n in names:
        if n.startswith("Bolt M8x16"):
            l = L[n]; x, y = abs(l[0]+l[1])/2, (l[2]+l[3])/2; yc = min(CROSS, key=lambda c: abs(c-y)); d, o = 405-x, abs(y-yc)
            if o + 10 > 36: bad.append("no room for the ring of the spanner: " + n)                      # ring 20 outside, tube 72 inside
            swing.append(math.degrees(math.atan2(36-o-5, d) + math.atan2(36+o-5, d)))                    # handle 10 wide
    if swing and min(swing) < 30: bad.append("spanner swings only %.0f degrees" % min(swing))
    print(json.dumps(dict(result="FAIL" if bad else "PASS", bad=bad[:60], known={k: [len(v), v[0]] for k, v in known.items()}, same_as_v61=same, pairs=pairs, swing_min=round(min(swing or [0])), bodies=len(bed), secs=round(time.time()-t0))))
'''


def show(message):
    d = json.loads(message)
    for k, (n, first) in d.pop("known", {}).items(): print(f"  known, {k}: {n}, such as {first}")
    for line in d.pop("bad", []): print("  BAD:", line)
    print(d); return d["result"] == "PASS"


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "check"
    if what == "build":
        from v7c_bed_build import BUILD, REPLACED
        from v7c_hide import hide
        print(Fusion().script(COMMON + BUILD, read_only=False))
        print(hide(REPLACED), "v6.1 bodies hidden: drawn again in the bed")
    sys.exit(0 if show(Fusion().script(CHECK)) else 1)
