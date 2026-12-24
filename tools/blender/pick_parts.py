"""Single parts of a STEP for highlighting in a clip: pick_parts.py <in.step> <out.npz>

Per part: v (n x 3 points, mm), t (triangles) and c (its body's colour). CAD faces stay apart, as in
step_to_gltf.py, so cad_look.cad_edges() finds the CAD edges. PARTS picks bodies by name, or by place where the
names say nothing (the spindle came in as Body1, Body2...)."""
import re
import sys

import numpy as np

PARTS = {  # name -> test(body name, low corner, high corner in mm)
    "spindle": lambda n, lo, hi: n.startswith("Body") and lo[0] > -279 and hi[0] < -191 and lo[1] > 395 and hi[1] < 482 and lo[2] > 380 and hi[2] < 752,
    "base": lambda n, lo, hi: n.startswith("EG Monolithic Base"),
    "plate": lambda n, lo, hi: n.startswith("Fixture Plate"),
    "keyboard": lambda n, lo, hi: lo[0] > 277 and hi[0] < 625 and lo[1] > -350 and hi[1] < -177 and lo[2] > 263 and hi[2] < 345,
    "locker": lambda n, lo, hi: n.startswith("Locker"),
}


def names(step):
    """Each body's name and colour, in the file's order."""
    text = open(step, encoding="utf-8", errors="replace").read()
    ent = dict(re.findall(r"^#(\d+)=(.*?);\s*$", text, re.M | re.S))
    style = {}
    for v in ent.values():
        m = re.match(r"STYLED_ITEM\('[^']*',\(#(\d+)[^)]*\),#(\d+)\)", v)
        todo, seen = [m[1]] if m and "_BREP" in ent[m[2]][:22] else [], set()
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
    for v in ent.values():
        if v.startswith("ADVANCED_BREP_SHAPE_REPRESENTATION"):
            for i in re.findall(r"#(\d+)", v):
                m = re.match(r"(?:MANIFOLD_SOLID_BREP|BREP_WITH_VOIDS)\(\s*'((?:[^']|'')*)'", ent[i])
                if m:
                    yield m[1], style.get(i, (0.6, 0.6, 0.6))


def solids(step):
    """Every body of the STEP: [(name, colour, shape)], in the file's order."""
    from OCP.STEPControl import STEPControl_Reader
    from OCP.TopAbs import TopAbs_SOLID
    from OCP.TopExp import TopExp_Explorer
    rd = STEPControl_Reader()
    rd.ReadFile(step)
    rd.TransferRoots()
    got, x = [], TopExp_Explorer(rd.OneShape(), TopAbs_SOLID)
    while x.More():
        got.append(x.Current())
        x.Next()
    name = list(names(step))
    if len(name) != len(got):
        raise SystemExit("%d names, %d solids" % (len(name), len(got)))
    return [(n, c, s) for (n, c), s in zip(name, got)]


def mesh(s, V, T):
    """Adds the body's triangles to V (point lists, mm) and T; returns how many triangles."""
    from OCP.BRep import BRep_Tool
    from OCP.BRepMesh import BRepMesh_IncrementalMesh
    from OCP.TopAbs import TopAbs_FACE, TopAbs_REVERSED
    from OCP.TopExp import TopExp_Explorer
    from OCP.TopLoc import TopLoc_Location
    from OCP.TopoDS import TopoDS
    BRepMesh_IncrementalMesh(s, 0.05, False, 0.2, True)
    f, was, at = TopExp_Explorer(s, TopAbs_FACE), len(T), sum(map(len, V))
    while f.More():
        face, loc = TopoDS.Face_s(f.Current()), TopLoc_Location()
        f.Next()
        m = BRep_Tool.Triangulation_s(face, loc)
        if m is None:
            continue
        tr = loc.Transformation()
        p = [m.Node(j + 1).Transformed(tr) for j in range(m.NbNodes())]
        V.append([(a.X(), a.Y(), a.Z()) for a in p])
        t = [m.Triangle(j + 1).Get() for j in range(m.NbTriangles())]
        flip = face.Orientation() == TopAbs_REVERSED
        T += [(at + a - 1, at + (c if flip else b) - 1, at + (b if flip else c) - 1) for a, b, c in t]
        at += len(p)
    return len(T) - was


def main(step, out):
    from OCP.Bnd import Bnd_Box
    from OCP.BRepBndLib import BRepBndLib
    got = {k: ([], [], [], []) for k in PARTS}
    for n, colour, s in solids(step):
        b = Bnd_Box()
        BRepBndLib.Add_s(s, b)
        q = b.Get()
        for k, test in PARTS.items():
            if test(n, q[:3], q[3:]):
                V, T, C, N = got[k]
                N.append(n)
                C += [colour] * mesh(s, V, T)
    keep = {}
    for k, (V, T, C, N) in got.items():
        v = np.concatenate(V).astype("f4")
        print("%s: %d bodies, %d triangles, %s to %s; %s" % (k, len(N), len(T), v.min(0).round(), v.max(0).round(), ", ".join(N[:4])))
        keep |= {k + "_v": v, k + "_t": np.array(T, "i4"), k + "_c": np.array(C, "f4")}
    np.savez_compressed(out, **keep)


if __name__ == "__main__":
    main(*sys.argv[1:3])
