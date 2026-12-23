"""STEP assembly -> binary glTF (.glb) for Blender, keeping part names and colours (task 36).

Reads the STEP into an XDE document (assembly tree, names, colours), meshes it, and writes
a .glb in metres (glTF is Y-up; Blender's importer turns it back to Z-up).

    python tools/step_to_gltf.py cad/v6/render/Type_0_v6.step cad/v6/render/Type_0_v6.glb
    python tools/step_to_gltf.py <step> <glb> --check     # only check an existing .glb
    python tools/step_to_gltf.py <step> <glb> --bodies    # one part with many bodies: a node per body name

--check asserts: > 100 mesh nodes, > 90 % of them named (not Part.001-style), and every
side of the overall bounding box between 500 and 2000 mm (catches a x10 unit slip).
"""
import json
import re
import struct
import sys
import time
from pathlib import Path

import numpy as np


def convert(step: Path, out: Path, tol_mm: float = 0.05, ang_tol: float = 0.2) -> dict:
    from OCP.BRepMesh import BRepMesh_IncrementalMesh
    from OCP.IFSelect import IFSelect_RetDone
    from OCP.Message import Message_ProgressRange
    from OCP.RWGltf import RWGltf_CafWriter
    from OCP.RWMesh import RWMesh_CoordinateSystem_Zup, RWMesh_NameFormat_ProductOrInstance
    from OCP.STEPCAFControl import STEPCAFControl_Reader
    from OCP.TCollection import TCollection_AsciiString, TCollection_ExtendedString
    from OCP.TColStd import TColStd_IndexedDataMapOfStringString
    from OCP.TDF import TDF_LabelSequence
    from OCP.TDocStd import TDocStd_Document
    from OCP.XCAFDoc import XCAFDoc_DocumentTool

    t0 = time.time()
    doc = TDocStd_Document(TCollection_ExtendedString("XmlOcaf"))
    rd = STEPCAFControl_Reader()
    rd.SetNameMode(True)
    rd.SetColorMode(True)
    if rd.ReadFile(str(step)) != IFSelect_RetDone:
        raise SystemExit("cannot read %s" % step)
    if not rd.Transfer(doc):
        raise SystemExit("STEP transfer failed")
    t_read = time.time() - t0

    st = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
    labels = TDF_LabelSequence()
    st.GetFreeShapes(labels)
    for i in range(1, labels.Length() + 1):
        shp = st.GetShape_s(labels.Value(i))
        BRepMesh_IncrementalMesh(shp, tol_mm, False, ang_tol, True)
    t_mesh = time.time() - t0 - t_read

    w = RWGltf_CafWriter(TCollection_AsciiString(str(out)), True)
    cs = w.ChangeCoordinateSystemConverter()
    cs.SetInputLengthUnit(0.001)
    cs.SetInputCoordinateSystem(RWMesh_CoordinateSystem_Zup)
    w.SetNodeNameFormat(RWMesh_NameFormat_ProductOrInstance)
    w.SetMeshNameFormat(RWMesh_NameFormat_ProductOrInstance)
    if not w.Perform(doc, TColStd_IndexedDataMapOfStringString(), Message_ProgressRange()):
        raise SystemExit("glTF write failed")
    facts = check(out)
    facts["seconds"] = {"read": round(t_read), "mesh": round(t_mesh), "total": round(time.time() - t0)}
    return facts


def convert_bodies(step: Path, out: Path, tol_mm: float = 0.03, ang_tol: float = 0.15) -> dict:
    """For a STEP that is one part with many named bodies (convert() would give one lump). Bodies with the same
    name become one node; colours are the bodies' own, read from the file's text."""
    from OCP.BRep import BRep_Builder
    from OCP.BRepMesh import BRepMesh_IncrementalMesh
    from OCP.IFSelect import IFSelect_RetDone
    from OCP.Message import Message_ProgressRange
    from OCP.Quantity import Quantity_Color, Quantity_TOC_sRGB
    from OCP.RWGltf import RWGltf_CafWriter
    from OCP.RWMesh import RWMesh_CoordinateSystem_Zup, RWMesh_NameFormat_ProductOrInstance
    from OCP.STEPControl import STEPControl_Reader
    from OCP.TCollection import TCollection_AsciiString, TCollection_ExtendedString
    from OCP.TColStd import TColStd_IndexedDataMapOfStringString
    from OCP.TDataStd import TDataStd_Name
    from OCP.TDocStd import TDocStd_Document
    from OCP.TopAbs import TopAbs_SOLID
    from OCP.TopExp import TopExp_Explorer
    from OCP.TopoDS import TopoDS_Compound
    from OCP.XCAFDoc import XCAFDoc_ColorSurf, XCAFDoc_DocumentTool

    ent = dict(re.findall(r"^#(\d+)=(.*?);\s*$", step.read_text(encoding="utf-8", errors="replace"), re.M | re.S))
    style = {}
    for v in ent.values():
        m = re.match(r"STYLED_ITEM\('[^']*',\(#(\d+)[^)]*\),#(\d+)\)", v)
        if m and ent[m[2]].startswith("MANIFOLD_SOLID_BREP"):
            todo, seen = [m[1]], set()
            while todo:
                i = todo.pop()
                if i in seen:
                    continue
                seen.add(i)
                c = re.match(r"COLOUR_RGB\('[^']*',([^,]+),([^,]+),([^)]+)\)", ent[i])
                if c:
                    style[m[2]] = tuple(float(x) for x in c.groups())
                    break
                todo += re.findall(r"#(\d+)", ent[i])
    rd = STEPControl_Reader()
    if rd.ReadFile(str(step)) != IFSelect_RetDone or not rd.TransferRoots():
        raise SystemExit("cannot read %s" % step)
    solids, x = [], TopExp_Explorer(rd.OneShape(), TopAbs_SOLID)
    while x.More():
        solids.append(x.Current())
        x.Next()
    # the reader drops the names but keeps the order of the representation's list
    lists = [v for v in ent.values() if v.startswith("ADVANCED_BREP_SHAPE_REPRESENTATION")]
    bodies = [i for v in lists for i in re.findall(r"#(\d+)", v) if ent[i].startswith("MANIFOLD_SOLID_BREP")]
    if len(lists) != 1 or len(bodies) != len(solids):
        raise SystemExit("not one part with named bodies: %d lists, %d names, %d solids" % (len(lists), len(bodies), len(solids)))
    groups, colour, b = {}, {}, BRep_Builder()
    for i, shape in zip(bodies, solids):
        name = re.match(r"MANIFOLD_SOLID_BREP\(\s*'((?:[^']|'')*)'", ent[i])[1]
        if name not in groups:
            groups[name] = TopoDS_Compound()
            b.MakeCompound(groups[name])
            colour[name] = style.get(i)
        b.Add(groups[name], shape)
    doc = TDocStd_Document(TCollection_ExtendedString("XmlOcaf"))
    st, ct = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main()), XCAFDoc_DocumentTool.ColorTool_s(doc.Main())
    for name, shp in groups.items():
        BRepMesh_IncrementalMesh(shp, tol_mm, False, ang_tol, True)
        lab = st.AddShape(shp, False)
        TDataStd_Name.Set_s(lab, TCollection_ExtendedString(name))
        if colour[name]:
            ct.SetColor(lab, Quantity_Color(*colour[name], Quantity_TOC_sRGB), XCAFDoc_ColorSurf)
    w = RWGltf_CafWriter(TCollection_AsciiString(str(out)), True)
    cs = w.ChangeCoordinateSystemConverter()
    cs.SetInputLengthUnit(0.001)
    cs.SetInputCoordinateSystem(RWMesh_CoordinateSystem_Zup)
    w.SetNodeNameFormat(RWMesh_NameFormat_ProductOrInstance)
    w.SetMeshNameFormat(RWMesh_NameFormat_ProductOrInstance)
    if not w.Perform(doc, TColStd_IndexedDataMapOfStringString(), Message_ProgressRange()):
        raise SystemExit("glTF write failed")
    return check(out) | {"no_colour": [n for n, c in colour.items() if not c]}


def _load_glb(path: Path) -> dict:
    data = path.read_bytes()
    magic, _ver, _len = struct.unpack_from("<4sII", data, 0)
    if magic != b"glTF":
        raise SystemExit("%s: not a .glb" % path)
    clen, ctype = struct.unpack_from("<I4s", data, 12)
    assert ctype == b"JSON"
    return json.loads(data[20:20 + clen])


def _matrix(node: dict) -> np.ndarray:
    if "matrix" in node:
        return np.array(node["matrix"], float).reshape(4, 4).T
    m = np.eye(4)
    if "scale" in node:
        m = np.diag(list(node["scale"]) + [1.0]) @ m
    if "rotation" in node:
        x, y, z, w = node["rotation"]
        r = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                      [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                      [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
        rm = np.eye(4)
        rm[:3, :3] = r
        m = rm @ m
    if "translation" in node:
        t = np.eye(4)
        t[:3, 3] = node["translation"]
        m = t @ m
    return m


GENERIC = re.compile(r"^(|Part|Body|Mesh|Node|Solid|Shape)[ ._]?\d*$", re.I)


def check(glb: Path) -> dict:
    g = _load_glb(glb)
    nodes, meshes, acc = g["nodes"], g.get("meshes", []), g["accessors"]
    lo, hi = np.full(3, np.inf), np.full(3, -np.inf)
    parts = named = 0

    def walk(i, parent):
        nonlocal parts, named, lo, hi
        n = nodes[i]
        m = parent @ _matrix(n)
        if "mesh" in n:
            parts += 1
            if not GENERIC.match(n.get("name", "")):
                named += 1
            for p in meshes[n["mesh"]]["primitives"]:
                a = acc[p["attributes"]["POSITION"]]
                mn, mx = np.array(a["min"]), np.array(a["max"])
                corners = np.array([[x, y, z, 1] for x in (mn[0], mx[0]) for y in (mn[1], mx[1]) for z in (mn[2], mx[2])])
                w = (m @ corners.T).T[:, :3]
                lo, hi = np.minimum(lo, w.min(0)), np.maximum(hi, w.max(0))
        for c in n.get("children", []):
            walk(c, m)

    for s in g["scenes"][g.get("scene", 0)]["nodes"]:
        walk(s, np.eye(4))
    size = hi - lo
    bbox_mm = tuple(round(float(v) * 1000, 1) for v in (size[0], size[2], size[1]))  # back to Z-up X, Y, Z
    return {"parts": parts, "named": named, "bbox_mm": bbox_mm}


def _assert(f: dict) -> None:
    errs = []
    if f["parts"] <= 100:
        errs.append("parts %d <= 100" % f["parts"])
    if f["parts"] and f["named"] / f["parts"] <= 0.9:
        errs.append("named %d / %d <= 0.9" % (f["named"], f["parts"]))
    if not all(500 <= s <= 2000 for s in f["bbox_mm"]):
        errs.append("bbox %s outside 500..2000 mm" % (f["bbox_mm"],))
    print(json.dumps(f))
    if errs:
        raise SystemExit("FAIL: " + "; ".join(errs))
    print("PASS")


if __name__ == "__main__":
    step, glb = Path(sys.argv[1]), Path(sys.argv[2])
    if "--bodies" in sys.argv:
        print(json.dumps(convert_bodies(step, glb)))
    elif "--check" in sys.argv and glb.exists() and "--convert" not in sys.argv:
        _assert(check(glb))
    else:
        if not glb.exists() and "--check" in sys.argv and "--convert" not in sys.argv:
            raise SystemExit("FAIL: %s does not exist" % glb)
        _assert(convert(step, glb))
