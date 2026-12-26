"""Type_0_v7C: moves whole v6.1 bodies that stay as they are but stand somewhere else in v7C, and marks each with how far.

`move({reason: [(dx, dy, dz), rows of before_boxes.json]})`. A body already moved goes only the rest of the way, so it is safe to
run again. The list goes to cad/v7c/moved.json. Whole bodies only, never single faces (that crashed Fusion)."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "twin"))
from fusion_export import Fusion
B = json.loads((ROOT / "cad/v7c/before_boxes.json").read_text(encoding="utf-8")); LIST = ROOT / "cad/v7c/moved.json"

SCRIPT = r'''
import adsk.core, adsk.fusion, json
def run(_context):
    app = adsk.core.Application.get(); doc = next(d for d in app.documents if d.name.split(" v")[0] == "Type_0_v7C"); doc.activate()
    root = adsk.fusion.Design.cast(doc.products.itemByProductType("DesignProductType")).rootComponent
    comps = {o.name: o.component for o in root.occurrences}; todo = {}; n = 0
    for path, name, box, by in json.loads(%(want)r):
        b = comps[path].bRepBodies.itemByName(name); assert b, name
        a = b.attributes.itemByName("v7C", "moved"); was = json.loads(a.value) if a else [0, 0, 0]
        bb = b.boundingBox; now = [bb.minPoint.x, bb.maxPoint.x, bb.minPoint.y, bb.maxPoint.y, bb.minPoint.z, bb.maxPoint.z]
        assert max(abs(v*10 - w - was[k//2]) for k, (v, w) in enumerate(zip(now, box))) < .02, (name, now, box, was)
        step = tuple(round(p-q, 4) for p, q in zip(by, was))
        if any(step): todo.setdefault((path, step), []).append((b, by))
    for (path, step), L in todo.items():
        c = adsk.core.ObjectCollection.create()
        for b, _ in L: c.add(b)
        m = adsk.core.Matrix3D.create(); m.translation = adsk.core.Vector3D.create(*(v/10 for v in step))
        F = comps[path].features.moveFeatures; F.add(F.createInput(c, m))
        for b, by in L: b.attributes.add("v7C", "moved", json.dumps(by)); n += 1
    print(n)
'''


def move(table):
    want = [[B[i][0], B[i][1], B[i][3:9], list(by)] for by, rows in table.values() for i in rows]
    n = int(Fusion().script(SCRIPT % dict(want=json.dumps(want)), read_only=False))
    old = json.loads(LIST.read_text(encoding="utf-8")) if LIST.exists() else {}
    old.update({why: [list(by), rows] for why, (by, rows) in table.items()})
    LIST.write_text("{\n" + ",\n".join(json.dumps(k) + ": " + json.dumps(v) for k, v in old.items()) + "\n}\n", encoding="utf-8")
    return n
