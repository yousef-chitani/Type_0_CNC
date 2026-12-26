"""Exports the box, volume and visibility of every body of an open Fusion document (read-only), millimetres.

    python -X utf8 tools/fusion/v7c_boxes.py OUT.json [document, default Type_0_v7C]

One row per body: [path, body, visible, x0, x1, y0, y1, z0, z1, volume in mm3]. Needs Fusion open with the document loaded."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "twin"))
from fusion_export import Fusion

SCRIPT = r'''
import adsk.core, adsk.fusion, json
def run(_context):
    app = adsk.core.Application.get()
    doc = next(d for d in app.documents if d.name.split(" v")[0] == %(doc)r)
    root = adsk.fusion.Design.cast(doc.products.itemByProductType("DesignProductType")).rootComponent
    r = lambda v: round(v * 10, 3); out = []
    items = [("", b, True) for b in root.bRepBodies] + [(o.fullPathName, b, o.isVisible) for o in root.allOccurrences for b in o.bRepBodies]
    for path, b, vis in items:
        a, c = b.boundingBox.minPoint, b.boundingBox.maxPoint
        out.append([path, b.name, bool(vis and b.isVisible), r(a.x), r(c.x), r(a.y), r(c.y), r(a.z), r(c.z), round(b.volume * 1000, 1)])
    open(%(tmp)r, "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False))
    print(len(out))
'''


def export(out, doc="Type_0_v7C"):
    tmp = pathlib.Path(out).resolve()
    n = Fusion().script(SCRIPT % dict(doc=doc, tmp=str(tmp)))
    rows = json.loads(tmp.read_text(encoding="utf-8"))
    tmp.write_text("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n", encoding="utf-8")
    return int(n), rows


if __name__ == "__main__":
    n, rows = export(sys.argv[1], *sys.argv[2:3])
    print(n, "bodies,", sum(r[2] for r in rows), "visible")
