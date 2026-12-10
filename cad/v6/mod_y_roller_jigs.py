"""PETG edge drill jigs for the V6 Mod Y-Roller plates (P2 step 1e; D-426, D-428).

One jig per plate type (Bottom, Front, Back). Each is a cap that sits on the plate's 64 mm edge
while the plate stands on edge in the pillar-drill vice: a 10 mm guide block with plain printed
guide holes, two legs that hug the plate faces, and an end wall that the plate's reference end
butts against. Drill guide only (no tap guide). Each plate is symmetric across its 64 width, so the
same jig drills both edges of both rollers (Y1 = Y2).
  Bottom: 4 x Dia 4.2 (M5), 12.5 deep, at z = 7.5. A key drops into the plate's 10 x 10 edge slot
          (y 30..40), so the jig only fits the right way round.
  Front:  4 x Dia 3.3 (M4), 11 deep, at y = 5. Reference end = the Dia 29 nut-bore end (z = 0).
  Back:   4 x Dia 3.3 (M4), 11 deep, at y = 5. Reference end = the Dia 24 screw-bore end (z = 0).
Hole positions: cad/v6/jlc-step/README.md, last section. Fit checked against the real plate STEPs
(special-deal/ModYRoller_*_FaceOnly_6061.step).

Run: python cad/v6/mod_y_roller_jigs.py          -> cad/v6/print/ModYRoller_*_EdgeJig.step + .stl
     python cad/v6/mod_y_roller_jigs.py --check  -> fit check only (no files written)

Jig frame (as printed, guide block on the bed): X along the edge (0 = plate's reference end),
Y across the plate thickness (0 = mid-thickness), Z up; the plate's edge face rests at Z = H and
the plate goes in from above (its plate-local x becomes Z - H).
"""
import math
import pathlib
import sys

import cadquery as cq
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from OCP.gp import gp_Trsf

ROOT = pathlib.Path(__file__).resolve().parents[2]
STEP_DIR = ROOT / "cad" / "v6" / "jlc-step" / "special-deal"
OUT = ROOT / "cad" / "v6" / "print"

H = 10.0       # guide block thickness (guide length)
W = 4.0        # leg wall thickness
LEG = 15.0     # how far the legs reach down the plate faces
E = 4.0        # end wall thickness
C = 0.15       # clearance per side between plate faces and legs
GUIDE_OVER = 0.2   # printed holes shrink: model guide holes at drill + 0.2
CHAMFER = 0.5      # lead-in on the drill entry face
RELIEF_R = 0.75    # relief along the inside corners so a sharp plate corner seats fully
TEXT_H = 4.5
TEXT_DEPTH = 0.6

# name: plate STEP stem, length along the edge, thickness, drill, depth, hole positions along the edge,
#       reference-end label, Bottom key (x0, x1 along edge; y0, y1 in plate thickness coords; depth)
PLATES = {
    "Bottom": dict(step="ModYRoller_Bottom_Plate_64x170x15_FaceOnly_6061.step", length=170.0, t=15.0,
                   drill=4.2, depth=12.5, pos=[66.75, 86.75, 117.50, 154.75], b=7.5,
                   label="BOTTOM  M5  DRILL 4.2 x 12.5", end="KEY IN SLOT",
                   key=(30.0, 40.0, 5.0, 10.0, 4.0)),
    "Front": dict(step="ModYRoller_Front_Plate_64x10x185_FaceOnly_6061.step", length=185.0, t=10.0,
                  drill=3.3, depth=11.0, pos=[45.0, 80.0, 130.0, 177.0], b=5.0,
                  label="FRONT  M4  DRILL 3.3 x 11", end="NUT BORE END", key=None),
    "Back": dict(step="ModYRoller_Back_Plate_64x10x175_FaceOnly_6061.step", length=175.0, t=10.0,
                 drill=3.3, depth=11.0, pos=[35.0, 70.0, 120.0, 167.0], b=5.0,
                 label="BACK  M4  DRILL 3.3 x 11", end="SCREW BORE END", key=None),
}


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def jig(p):
    L, t = p["length"], p["t"]
    hw = t / 2 + C                       # pocket half-width
    ow = hw + W                          # outer half-width
    top = H + LEG
    j = box(-E, L, -ow, ow, 0, top)
    j = j.cut(box(0, L + 1, -hw, hw, H, top + 1))                          # plate pocket
    # reliefs along the inside corners (pocket floor edges and the end-wall edges)
    for y in (-hw, hw):
        j = j.cut(cq.Workplane("YZ").center(y, H).circle(RELIEF_R).extrude(L + 1))
        j = j.cut(cq.Workplane("XY").center(0, y).circle(RELIEF_R).extrude(top + 1).translate((0, 0, H)))
    j = j.cut(cq.Workplane("XZ").center(0, H).circle(RELIEF_R).extrude(hw, both=True))
    if p["key"]:                          # Bottom: key into the 10 x 10 edge slot
        x0, x1, b0, b1, kd = p["key"]
        y0, y1 = b0 - p["b"] + C, b1 - p["b"] - C   # slot part shared by both edges (b 5..10)
        j = j.union(box(x0 + C, x1 - C, y0, y1, H - 0.01, H + kd))
    d = p["drill"] + GUIDE_OVER
    for x in p["pos"]:
        j = j.cut(cq.Workplane("XY").center(x, p["b"] - t / 2).circle(d / 2).extrude(H + 1).translate((0, 0, -0.5)))
        j = j.cut(cq.Workplane("XY").center(x, p["b"] - t / 2)
                  .circle(d / 2 + CHAMFER).workplane(offset=CHAMFER).circle(d / 2).loft())
    # engraved labels on the two outer leg faces, upright when the jig sits on the plate (block on top);
    # on the -Y face the text runs towards X = 0, so the arrow points at the end wall
    zc = top / 2
    for y, txt in ((ow, p["label"]), (-ow, p["end"] + ": PLATE END ON THIS WALL ->")):
        wp = cq.Workplane(cq.Plane(origin=(L / 2 - E / 2, y, zc), xDir=(1 if y > 0 else -1, 0, 0),
                                   normal=(0, 1 if y > 0 else -1, 0)))
        j = j.cut(wp.text(txt, TEXT_H, -TEXT_DEPTH, combine=False, halign="center", valign="center"))
    return j.val()


def move(shape, rows):
    """Rigid move by a 3 x 4 matrix (rotation must be proper; cq.Matrix refuses some of these)."""
    t = gp_Trsf()
    t.SetValues(*[float(v) for r in rows for v in r])
    return cq.Shape.cast(BRepBuilderAPI_Transform(shape.wrapped, t, True).Shape())


def plate_in_jig(p, other_edge=False):
    """The real plate STEP moved into the jig frame (plate-local x -> Z - H)."""
    s = cq.importers.importStep(str(STEP_DIR / p["step"])).val()
    if p["key"]:   # Bottom: edge along plate y, thickness along plate z
        if other_edge:   # flip about plate y: x -> 64 - x, z -> 15 - z
            s = move(s, [[-1, 0, 0, 64], [0, 1, 0, 0], [0, 0, -1, p["t"]]])
        m = [[0, 1, 0, 0], [0, 0, 1, -p["t"] / 2], [1, 0, 0, H]]        # (y, z - t/2, x + H)
    else:          # Front/Back: edge along plate z, thickness along plate y
        if other_edge:   # turn about plate z: x -> 64 - x, y -> 10 - y
            s = move(s, [[-1, 0, 0, 64], [0, -1, 0, p["t"]], [0, 0, 1, 0]])
        m = [[0, 0, 1, 0], [0, -1, 0, p["t"] / 2], [1, 0, 0, H]]      # (z, t/2 - y, x + H)
    return move(s, m)


def check(name, p, j):
    ok = True
    bb = j.BoundingBox()
    fits_bed = max(bb.xlen, bb.ylen, bb.zlen) <= 256
    print(f"{name}: jig {bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm, {j.Volume() / 1000:.1f} cm3, "
          f"valid {j.isValid()}, fits P1S {fits_bed}")
    ok &= j.isValid() and fits_bed
    r = p["drill"] / 2
    for edge in (False, True):
        s = plate_in_jig(p, edge)
        sb = s.BoundingBox()
        clash = j.intersect(s).Volume()
        gap = min(abs(sb.ymin + (p["t"] / 2 + C)), abs(sb.ymax - (p["t"] / 2 + C)))
        seat = abs(sb.zmin - H) < 1e-6 and abs(sb.xmin) < 1e-6
        line = f"  edge {'x=64' if edge else 'x=0 '}: clash {clash:.4f} mm3, side gap {gap:.2f}, seated {seat}"
        good = clash < 1e-3 and seat and abs(gap - C) < 1e-6
        for x in p["pos"]:     # the drill through each guide hole: misses the jig, cuts only solid metal
            cyl = cq.Solid.makeCylinder(r, H + p["depth"] + 1, cq.Vector(x, p["b"] - p["t"] / 2, -1))
            in_jig = j.intersect(cyl).Volume()
            in_metal = s.intersect(cq.Solid.makeCylinder(r, p["depth"], cq.Vector(x, p["b"] - p["t"] / 2, H))).Volume()
            full = math.pi * r * r * p["depth"]
            good &= in_jig < 1e-3 and abs(in_metal - full) < 0.01 * full
            line += f" | {x}: jig {in_jig:.3f}, metal {in_metal / full:.3f}"
        print(line, "OK" if good else "FAIL")
        ok &= good
    if p["key"]:   # the key must stop the plate going in the wrong way round
        s = move(plate_in_jig(p), [[-1, 0, 0, p["length"]], [0, -1, 0, 0], [0, 0, 1, 0]])
        wrong = j.intersect(s).Volume()
        print(f"  reversed plate clashes with key: {wrong:.1f} mm3", "OK" if wrong > 1 else "FAIL")
        ok &= wrong > 1
    return ok


def main():
    only_check = "--check" in sys.argv
    if not only_check:
        OUT.mkdir(parents=True, exist_ok=True)
    all_ok = True
    for name, p in PLATES.items():
        j = jig(p)
        all_ok &= check(name, p, j)
        if not only_check:
            stem = OUT / f"ModYRoller_{name}_EdgeJig"
            cq.exporters.export(cq.Workplane().add(j), str(stem.with_suffix(".step")))
            cq.exporters.export(cq.Workplane().add(j), str(stem.with_suffix(".stl")), tolerance=0.01, angularTolerance=0.1)
    print("ALL OK" if all_ok else "CHECK FAILED")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
