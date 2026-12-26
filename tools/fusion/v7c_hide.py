"""Type_0_v7C, CAD task 2: hides (never deletes) what v7C drops from v6.1, and marks each body with the reason.

    python -X utf8 tools/fusion/v7c_hide.py

Bodies are picked by row in cad/v7c/before_boxes.json; name and box must still match, so a changed model stops it.
Each one gets the attribute v7C/dropped = reason. The list goes to cad/v7c/dropped.json. Safe to run again."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "twin"))
from fusion_export import Fusion

B = json.loads((ROOT / "cad/v7c/before_boxes.json").read_text(encoding="utf-8"))
R = lambda a, b: list(range(a, b + 1))
DROP = {
    "casting": [184], "base plate": [188], "studs in the base plate": R(189, 200),
    "machined X roller": R(419, 423), "machined X roller, its screws": R(1848, 1881),
    "machined Y rollers": R(311, 320), "machined Y rollers, their screws": R(321, 412),
    "electronics plate E12": [690],
    "aluminium enclosure frame": [i for i, r in enumerate(B) if r[0].startswith("Enclosure") and r[1].startswith("2020 ")],
}
SCRIPT = r'''
import adsk.core, adsk.fusion, json
def run(_context):
    app = adsk.core.Application.get()
    doc = next(d for d in app.documents if d.name.split(" v")[0] == "Type_0_v7C")
    root = adsk.fusion.Design.cast(doc.products.itemByProductType("DesignProductType")).rootComponent
    want = json.loads(%(want)r); n = 0
    comps = {o.name: o.component for o in root.occurrences}
    todo = []
    for path, name, box, why in want:
        b = comps[path].bRepBodies.itemByName(name); assert b, name
        bb = b.boundingBox; now = [bb.minPoint.x, bb.maxPoint.x, bb.minPoint.y, bb.maxPoint.y, bb.minPoint.z, bb.maxPoint.z]
        assert max(abs(v * 10 - w) for v, w in zip(now, box)) < 0.01, (name, now, box)
        todo.append((b, why))
    for b, why in todo:
        b.isLightBulbOn = False; b.attributes.add("v7C", "dropped", why); n += 1
    print(n)
'''


def hide(drop):
    """drop: {reason: [rows of before_boxes.json]}. Adds to cad/v7c/dropped.json."""
    want = [[B[i][0], B[i][1], B[i][3:9], why] for why, rows in drop.items() for i in rows]
    n = int(Fusion().script(SCRIPT % dict(want=json.dumps(want)), read_only=False))
    p = ROOT / "cad/v7c/dropped.json"
    old = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    old.update({why: [B[i][1] for i in rows] for why, rows in drop.items()})
    p.write_text("{\n" + ",\n".join(json.dumps(k) + ": " + json.dumps(v, ensure_ascii=False) for k, v in old.items()) + "\n}\n", encoding="utf-8")
    return n


if __name__ == "__main__":
    print(hide(DROP), "bodies hidden;", {k: len(v) for k, v in DROP.items()})
