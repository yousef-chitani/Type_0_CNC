"""Printed roller end caps (D-561): PrintNC's own parts, fitted to v7C's tubes. Writes cad/v7c/print/roller_cap_*.step and .stl.

    python -X utf8 tools/fusion/v7c_caps.py [PrintNC V4.0.33 STEP]     # the owner's file, in the main checkout; about 1 minute; needs cadquery

Y: PrintNC's "Y 1610 Fill Plate" (80 x 80, 7.5 outside the tube, 7.5 in it, slot for the ball screw 15 below the middle). Its plug is made for a 3 mm wall:
73 wide becomes 71 for our 4 mm wall, with the same 0.5 of play. Its six M5 rod holes sit where our nut housing has blind threads: filled, and
six holes for the M6 rods instead, so that one part does for all four ends (four are used). Room in the plug for screw heads and nuts inside the tube.
X: PrintNC's "XGantry Endcap" for 120 x 80 x 5 tube, 4 outside, pressed in, as it is; plus the same slot for the ball screw. Left and right are mirror images.
In the files: x across, y out of the tube (its end is y = 0), z up; the origin is the tube's middle."""
import pathlib, sys
import cadquery as cq
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TCollection import TCollection_ExtendedString
from OCP.TDataStd import TDataStd_Name
from OCP.TDF import TDF_Label, TDF_LabelSequence
from OCP.TDocStd import TDocStd_Document
from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ShapeTool
ROOT = pathlib.Path(__file__).resolve().parents[2]; OUT = ROOT / "cad/v7c/print"
FILE = "PrintNC V4 Metalcutter V4.0.33 Elements to take.step"


def parts(path, names):
    """{name: first solid} of the parts with these names, at the origin of their own box."""
    doc = TDocStd_Document(TCollection_ExtendedString("d")); r = STEPCAFControl_Reader(); r.SetNameMode(True); r.ReadFile(str(path)); r.Transfer(doc)
    st = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main()); out = {}
    def name(l): n = TDataStd_Name(); return n.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(), n) else ""
    def walk(l):
        if XCAFDoc_ShapeTool.IsReference_s(l): ref = TDF_Label(); XCAFDoc_ShapeTool.GetReferredShape_s(l, ref); l = ref
        if name(l) in names and name(l) not in out: out[name(l)] = cq.Workplane(cq.Shape.cast(XCAFDoc_ShapeTool.GetShape_s(l))).solids().vals()[0]
        if XCAFDoc_ShapeTool.IsAssembly_s(l):
            s = TDF_LabelSequence(); XCAFDoc_ShapeTool.GetComponents_s(l, s); [walk(s.Value(i)) for i in range(1, s.Length() + 1)]
    s = TDF_LabelSequence(); st.GetFreeShapes(s); [walk(s.Value(i)) for i in range(1, s.Length() + 1)]
    for n, b in out.items(): c = b.BoundingBox().center; out[n] = cq.Workplane(b.translate(cq.Vector(-c.x, -c.y, -c.z)))
    return out


def box(x0, x1, y0, y1, z0, z1): return cq.Workplane().box(x1-x0, y1-y0, z1-z0, centered=False).translate((x0, y0, z0))
def rod(ax, u, v, a, b, d):
    """Cylinder along y (u, v = x, z) or z (u, v = x, y) from a to b."""
    w = cq.Workplane().circle(d/2).extrude(b-a); return w.rotate((0, 0, 0), (1, 0, 0), -90).translate((u, a, v)) if ax == "y" else w.translate((u, v, a))
def slot(x): return rod("y", x, -15, -20, 20, 18).union(box(x-9, x+9, -20, 20, -60, -15))


def y_cap(b):
    q = b.val().BoundingBox(); assert abs(b.val().Volume()-77067) < 2 and abs(q.ymin+7.5) < .01 and abs(q.xlen-80) < .01, "not the fill plate of V4.0.33"
    assert b.intersect(box(-50, 50, -7, -5, -50, 50)).val().BoundingBox().xlen < 74 and b.intersect(box(-1, 1, -1, 1, -40, -20)).solids().size() == 0, "turned another way"
    ring = [(19, 0), (-19, 0)] + [(i*13.435, j*13.435) for i in (1, -1) for j in (1, -1)]
    for x, z in ring: b = b.union(rod("y", x, z-15, -7.5, 7.5, 8.4))
    b = b.cut(slot(0))
    plug = cq.Workplane().box(71, 7.5, 71).edges("|Y").fillet(6).faces("<Y").edges().chamfer(1).translate((0, -3.75, 0)); b = b.intersect(box(-41, 41, 0, 8, -41, 41).union(plug))
    for s in (1, -1):
        for z in (20, 5, -25): b = b.cut(rod("y", s*31.5, z, -9, 9, 6.6))
        for y in (-6, -12): b = b.cut(rod("z", s*26.5, y, -37, -29, 12).intersect(box(-41, 41, -9, 0, -41, 41)))        # heads of the block screws, 6 and 12 from the tube's end
        for y in (-10, -12.5): b = b.cut(rod("z", s*24, y, 25, 37, 14).intersect(box(-41, 41, -9, 0, -41, 41)))            # nuts of the brace and of the beam
    return b


def x_cap(b, side):
    q = b.val().BoundingBox(); assert abs(b.val().Volume()-40885) < 2 and [round(v, 1) for v in (q.xlen, q.ylen, q.zlen)] == [80, 14, 120], "not the gantry end cap of V4.0.33"
    out = b.intersect(box(-50, 50, -6.5, -6, -70, 70)).val().BoundingBox().xlen > 75                                                # is its outside at -y?
    b = b.rotate((0, 0, 0), (0, 1, 0), 90).rotate((0, 0, 0), (0, 0, 1), 180 if out else 0).translate((0, -3, 0))
    return b.cut(slot(8 if side == "left" else -8))


if __name__ == "__main__":
    src = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else next(p for d in (ROOT, ROOT.parents[2]) for p in [d / FILE] if p.exists())
    P = parts(src, ("Y 1610 Fill Plate", "XGantry Endcap")); OUT.mkdir(exist_ok=True)
    for n, b in (("roller_cap_y", y_cap(P["Y 1610 Fill Plate"])), ("roller_cap_x_left", x_cap(P["XGantry Endcap"], "left")), ("roller_cap_x_right", x_cap(P["XGantry Endcap"], "right"))):
        q = b.val().BoundingBox(); assert b.solids().size() == 1 and b.val().isValid(), n
        cq.exporters.export(b, str(OUT / (n + ".step"))); cq.exporters.export(b, str(OUT / (n + ".stl")), tolerance=.03, angularTolerance=.15)
        print("%s: x %.1f to %.1f, y %.1f to %.1f, z %.1f to %.1f, %.1f cm3" % (n, q.xmin, q.xmax, q.ymin, q.ymax, q.zmin, q.zmax, b.val().Volume()/1000))
