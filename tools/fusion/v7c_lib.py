"""Shared by the v7C drawing scripts: text that runs inside Fusion before each of them (COMMON), and two small helpers outside.

Millimetres, machine coordinates. A script draws with temporary bodies in a component of its own; `overlaps` compares that
component with everything still shown, and lets through what the replaced v6.1 bodies already did."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "tools" / "twin"), str(ROOT / "tools" / "fusion")]
from fusion_export import Fusion

TT = 15                                  # tram plate thickness; 12 is the fallback of the final v7 design (row 6). Plates, screws, ring and rack all follow it

COMMON = r'''
import adsk.core, adsk.fusion, json, math, time
P, V, B = adsk.core.Point3D.create, adsk.core.Vector3D.create, adsk.fusion.BooleanTypes
T = adsk.fusion.TemporaryBRepManager.get()
S2 = (-1, 1)

def design():
    app = adsk.core.Application.get()
    doc = next(d for d in app.documents if d.name.split(" v")[0] == "Type_0_v7C")
    return doc, adsk.fusion.Design.cast(doc.products.itemByProductType("DesignProductType"))

def paint(D):
    """Anthracite, RAL 7016, for timber and plywood (D-567)."""
    a = D.appearances.itemByName("Paint anthracite")
    if not a:
        src = next(q for q in D.appearances if q.name.startswith("Opaque(")); a = D.appearances.addByCopy(src, "Paint anthracite")
        next(adsk.core.ColorProperty.cast(p) for p in a.appearanceProperties if p.id == "opaque_albedo").value = adsk.core.Color.create(56, 62, 66, 255)
    return a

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

def prism(w, h, r, z0, z1):
    """Upright bar centred on the origin, w in X, h in Y, corner radius r."""
    b = box(-w/2, w/2, -h/2+r, h/2-r, z0, z1)
    return join(b, box(-w/2+r, w/2-r, -h/2, h/2, z0, z1), *[rod(sx*(w/2-r), sy*(h/2-r), z0, z1, 2*r) for sx in S2 for sy in S2])

def lay(b, axis, u, v, sign=1):
    """Turns an upright bar so that its Z runs along +-X (u, v = Y, Z) or +-Y (u, v = X, Z)."""
    m = adsk.core.Matrix3D.create()
    if axis == "X": o, x, y, z = P(0, u/10, v/10), V(0, sign, 0), V(0, 0, 1), V(sign, 0, 0)
    else:           o, x, y, z = P(u/10, 0, v/10), V(-sign, 0, 0), V(0, 0, 1), V(0, sign, 0)
    m.setWithCoordinateSystem(o, x, y, z); assert T.transform(b, m); return b

def tube(s, t, a0, a1): return cut(prism(s, s, 2*t, a0, a1), prism(s-2*t, s-2*t, t, a0-1, a1+1))

def cap(s, t, end, flange):
    """Printed end cap: flange outside the end, a hollow plug 10 deep with 0.3 of play all round."""
    i = s - 2*t - 0.6
    return cut(join(prism(s, s, 2*t, end, end+flange), prism(i, i, t, end-10, end)), prism(i-5, i-5, max(t-2.5, .5), end-11, end))

def hexagon(x, y, af, z0, z1):
    b = None
    for k in range(3):
        a = math.radians(60*k); q = T.createBox(adsk.core.OrientedBoundingBox3D.create(P(x/10, y/10, (z0+z1)/20), V(math.cos(a), math.sin(a), 0), V(-math.sin(a), math.cos(a), 0), af/10, 5, (z1-z0)/10))
        if b is None: b = q
        else: assert T.booleanOperation(b, q, B.IntersectionBooleanType)
    return b

def home(b):
    """Copy of a v6.1 body at its v6.1 place, also after move() has taken the body itself elsewhere."""
    a = b.attributes.itemByName("v7C", "moved"); return away(b, *(-v for v in (json.loads(a.value) if a else (0, 0, 0))))
def away(b, dx=0, dy=0, dz=0):
    """A copy, moved."""
    c = T.copy(b); m = adsk.core.Matrix3D.create(); m.translation = V(dx/10, dy/10, dz/10); T.transform(c, m); return c

def turned(b, at, deg, axis="Z"):
    """A copy, turned about an upright axis through at = (x, y), or about a line along Y through at = (x, z)."""
    c = T.copy(b); m = adsk.core.Matrix3D.create(); o, a = (P(at[0]/10, at[1]/10, 0), V(0, 0, 1)) if axis == "Z" else (P(at[0]/10, 0, at[1]/10), V(0, 1, 0))
    m.setToRotation(math.radians(deg), a, o); T.transform(c, m); return c

def comps_of(root): return {o.component.name: o.component for o in root.occurrences}

def shown(comps, but=()):
    """Every body still in v7C: (component, body). Hidden enclosure and doors too; dropped v6.1 bodies not."""
    for cn, c in comps.items():
        if cn in but: continue
        for b in c.bRepBodies:
            if not b.attributes.itemByName("v7C", "dropped") and b.isLightBulbOn: yield cn, b

def fresh(root, name):
    """An empty component of this name at the origin; an older one is deleted first."""
    for o in list(root.occurrences):
        if o.component.name == name: o.deleteMe()
    c = root.occurrences.addNewComponent(adsk.core.Matrix3D.create()).component; c.name = name; return c

def overlaps(comps, mine, was, ok):
    """Overlaps over 1 mm3 of the component `mine` with itself and with all that is shown. was: {start of new name: old v6.1
    body or bodies it replaces}; ok(new name, other name): reason to let it pass, or None. Gives (bad, passed, same as v6.1)."""
    M = comps["Machine (unchanged)"].bRepBodies; new = [(b.name, b, lim(b)) for b in comps[mine].bRepBodies]; bad, passed, same = [], {}, 0
    def judge(n, b, on, o):
        nonlocal same
        v = common(b, o)
        if v <= 1: return
        old = next((x for s, x in was.items() if n.startswith(s)), ())
        if old and v <= sum(common(M.itemByName(x), o) for x in ((old,) if isinstance(old, str) else old)) + 1: same += 1; return
        r = ok(n, on)
        if r: passed[r] = passed.get(r, 0) + 1
        else: bad.append("overlap %s / %s: %.0f mm3" % (n[:60], on[:60], v))
    for i, (n, b, l) in enumerate(new):
        for m, c, k in new[i+1:]:
            if near(l, k): judge(n, b, m, c)
    for cn, o in shown(comps, (mine,)):
        k = lim(o)
        for n, b, l in new:
            if near(l, k): judge(n, b, cn[:7] + ": " + o.name, o)
    return bad, passed, same

def wall(b, axis, uv, t0, t1, r, need=3.0):
    """Least metal round a hole of radius r (up to `need`), from t0 to t1 along the axis. uv: the other two coordinates."""
    IN = adsk.fusion.PointContainment.PointInsidePointContainment; k = "XYZ".index(axis); best = need
    for t in (t0 + .3, (t0 + t1) / 2, t1 - .3):
        for a in range(24):
            for e in range(1, int(need * 4) + 1):
                p = [uv[0] + (r + e/4 - .06) * math.cos(a * math.pi / 12), uv[1] + (r + e/4 - .06) * math.sin(a * math.pi / 12)]; p.insert(k, t)
                if b.pointContainment(P(*(v/10 for v in p))) != IN: best = min(best, (e - 1) / 4); break
    return best
'''


def say(message):
    d = json.loads(message)
    for line in d.pop("bad", []): print("  BAD:", line)
    print(d); return d["result"] == "PASS"
