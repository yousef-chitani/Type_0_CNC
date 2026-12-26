"""Puts the screws, nuts and washers of Type_0_v6 that never reached Type_0_v6.1 into it (26 Dec 2026, D-518).

    python -X utf8 tools/fusion/v6_add_screws.py V6_SCREWS.json.gz [--write]

V6_SCREWS: tools/twin/fusion_export.py OUT Type_0_v6 "Fasteners,V6 Fasteners,Mod X-Roller Fasteners". Both documents must
be open. v6_small_enclosure_sketch.py, which made Type_0_v6.1, copied ten groups by name and left these three out.
Replaces its own component when run again. Does not save."""
import gzip, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "twin"))
from fusion_export import DOC, Fusion

NAME = "Screws of the machine (D-518)"
# Left out: they hold parts that were replaced. (group, why)
OLD = {"M5x20 (7)": "old X chain", "M5x20 (8)": "old X chain", "M5x20 (9)": "old Y chain", "M6x12 (9)": "old X chain support", "M6x20 (5)": "holds nothing",
       "M4x16 (2)": "old Z motor NEMA23, holes 2 mm off on the 24HS34"}
OLD_PART = {"M6x12 (10)": lambda c: abs(c[0]) > 1, "M6x30 (2)": lambda c: True}      # chain supports that are gone; old HM10-57 bracket
MOVED = {"Y BK12 Risers to YFrame": 5.65, "Y Front BK12 to Risers": 5.65}            # the front BK12s and the rear riser screws went back 5.65 (v6_y_riser_back.py)
SCRIPT = r'''
import adsk.core, adsk.fusion, json
def run(_context):
    app = adsk.core.Application.get(); D = {d.name.split(" v")[0]: d for d in app.documents}
    des = lambda n: adsk.fusion.Design.cast(D[n].products.itemByProductType("DesignProductType"))
    src = []
    for o in des("Type_0_v6").rootComponent.allOccurrences:
        for b in o.bRepBodies: src.append(b)
    base = des("Type_0_v6").rootComponent.bRepBodies.count
    if D[%(doc)r] != app.activeDocument: raise RuntimeError("make %(doc)s the active document first")
    root = des(%(doc)r).rootComponent
    for o in list(root.occurrences):
        if o.component.name == %(name)r: o.deleteMe()
    occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create()); C = occ.component; C.name = %(name)r
    T = adsk.fusion.TemporaryBRepManager.get(); n = 0
    for i, name, dy, new in json.load(open(%(inp)r, encoding="utf-8")):
        b = src[i - base]
        if b.name != name: raise RuntimeError(b.name + " is not " + name)
        t = T.copy(b)
        if dy: m = adsk.core.Matrix3D.create(); m.translation = adsk.core.Vector3D.create(0, dy / 10, 0); T.transform(t, m)
        q = C.bRepBodies.add(t); q.name = new; n += 1
        if b.appearance: q.appearance = b.appearance
    print(json.dumps({"added": n, "modified": app.activeDocument.isModified}))
'''


def main():
    X = json.load(gzip.open(sys.argv[1], "rt", encoding="utf-8")); jobs = []; out = {}
    for b in X["bodies"]:
        if not b["vis"]: continue
        g = b["path"].split("+")[-1].rsplit(":", 1)[0]; full = b["path"]; c = [(b["box"][i] + b["box"][3 + i]) / 2 for i in range(3)]
        if g in OLD or g in OLD_PART and OLD_PART[g](c): out[g] = out.get(g, 0) + 1; continue
        dy = next((v for k, v in MOVED.items() if k in full and not (k == "Y BK12 Risers to YFrame" and b["name"].startswith("M6x30"))), 0)   # the middle riser screw stayed
        label = next((p for p in reversed(full.split("+")) if "Fasteners" not in p or "Mod X" in p), g).rsplit(":", 1)[0]
        for k in ("Y BK12 Risers", "Y Splash", "Y Motor Belt", "Y1-Y2 Motors", "X HM12-60 to", "KSS", "ATC Fork", "ATC Top"):
            if k in full: label = next(p for p in full.split("+") if k in p).rsplit(":", 1)[0]
        jobs.append([b["i"], b["name"], dy, f"{label.split(' (')[0]} | {b['name']}"])
    print(len(jobs), "to add,", sum(1 for j in jobs if j[2]), "of them moved 5.65 in Y; left out:", {k: (v, OLD.get(k, "see OLD_PART")) for k, v in out.items()})
    if "--write" not in sys.argv: return
    inp = pathlib.Path(sys.argv[1]).with_suffix(".in"); inp.write_text(json.dumps(jobs), encoding="utf-8")
    print(Fusion().script(SCRIPT % {"doc": DOC, "name": NAME, "inp": str(inp)}, read_only=False)); inp.unlink()


if __name__ == "__main__":
    main()
