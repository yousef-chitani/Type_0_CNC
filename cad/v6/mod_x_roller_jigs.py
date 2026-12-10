"""PETG edge drill jigs for the V6 Mod X-Roller plates (task 35; D-428 method, D-429..D-431).

Same build as cad/v6/mod_y_roller_jigs.py: a cap that sits on the plate's edge face while the plate
stands on edge in the pillar-drill vice (10 mm guide block with plain printed guide holes, two legs
that hug the plate faces, an end wall the plate's reference side butts against). Drill guide only.
All edge holes are at mid-thickness, so either face may be towards either leg.
  Floor_End  : 2 x Dia 4.2 (M5) x 16.5 on each 118 x 15 end face. Reference = the BACK face.
               A key fills the middle of the front rebate, so the plate only seats back-face-first.
               Same jig for both ends.
  Floor_Back : 2 x Dia 3.3 (M4) x 13.5 on the 145 x 15 back face. Reference = the -X end (the end
               WITHOUT the open trough). Not symmetric: check the end before drilling.
  Front_Wall : 2 x Dia 3.3 (M4) x 13.5 on each 10 x 75 end face. Reference = the BOTTOM edge.
  Back_Wall  : 2 x Dia 3.3 (M4) x 13.5 on each 10 x 80 end face. Reference = the BOTTOM edge.
               The wall jigs have long legs with a Dia 5.3 check hole on one of the plate's own
               Dia 5.0 holes: push a 5 mm drill shank through it; if it does not go into the
               plate, the plate is upside down.
Hole data: cad/v6/mod_x_roller.py (edge=True). Fit checked against the real face-only STEPs in
cad/v6/jlc-step/special-deal/ (ModXRoller_*_FaceOnly_6061.step).

Run: python cad/v6/mod_x_roller_jigs.py          -> cad/v6/print/ModXRoller_*_EdgeJig.step + .stl
     python cad/v6/mod_x_roller_jigs.py --check  -> fit check only (no files written)

Jig frame (as printed, guide block on the bed): X along the edge (0 = reference side), Y across
the plate thickness (0 = mid-thickness), Z up; the plate's edge face rests at Z = H.
"""
import math
import pathlib
import sys

import cadquery as cq
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from OCP.gp import gp_Trsf

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import mod_x_roller as mxr  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
STEP_DIR = ROOT / "cad" / "v6" / "jlc-step" / "special-deal"
OUT = ROOT / "cad" / "v6" / "print"

H = 10.0       # guide block thickness (guide length)
W = 4.0        # leg wall thickness
E = 4.0        # end wall thickness
C = 0.15       # clearance per side between plate faces and legs
GUIDE_OVER = 0.2   # printed holes shrink: model guide holes at drill + 0.2
CHAMFER = 0.5
RELIEF_R = 0.75
TEXT_DEPTH = 0.6
CHECK_D = 5.3      # check hole for a 5 mm drill shank


def _edge_holes(plate, axis):
    return [h for h in mxr.PLATES[plate]['holes'] if h['edge'] and h['axis'] == axis]


def _jigs():
    """Each jig: plate-local (u, v, w) = world - plate min corner -> jig frame by `rows` (3 x 4);
    `flip` = rows of the move that puts the plate's other edge where the first one was."""
    out = {}
    fl = mxr.PLATES['Floor']['box']
    u0, v0, w0 = fl[0], fl[2], fl[4]
    L, t = fl[3] - fl[2], fl[5] - fl[4]                       # 118, 15
    hs = [h for h in _edge_holes('Floor', 'X') if h['sign'] > 0]
    out['Floor_End'] = dict(
        step="ModXRoller_Floor_145x118x15_FaceOnly_6061.step", length=L, t=t, leg=15.0,
        drill=hs[0]['d'], depth=hs[0]['depth'], pos=sorted(fl[3] - h['at'][1] for h in hs),
        rows=[[0, -1, 0, L], [0, 0, -1, t / 2], [1, 0, 0, H]],             # (L - v, t/2 - w, u + H)
        flip=[[-1, 0, 0, fl[1] - fl[0]], [0, 1, 0, 0], [0, 0, -1, t]],      # turn about v: other end
        key=(L - 10.0, L, 2.5, 4.0), check=None, text=4.5,
        label="FLOOR END  M5  DRILL 4.2 x 16.5", end="BACK FACE ON THIS WALL ->")
    hs = _edge_holes('Floor', 'Y')
    out['Floor_Back'] = dict(
        step="ModXRoller_Floor_145x118x15_FaceOnly_6061.step", length=fl[1] - fl[0], t=t, leg=15.0,
        drill=hs[0]['d'], depth=hs[0]['depth'], pos=sorted(h['at'][0] - fl[0] for h in hs),
        rows=[[1, 0, 0, 0], [0, 0, 1, -t / 2], [0, -1, 0, L + H]],         # (u, w - t/2, L - v + H)
        flip=None, key=None, check=None, text=4.5,
        label="FLOOR BACK  M4  DRILL 3.3 x 13.5", end="-X END (NO TROUGH) ON THIS WALL ->",
        wrong=[[-1, 0, 0, fl[1] - fl[0]], [0, 1, 0, 0], [0, 0, -1, t]])     # +X end at the wall
    for name, check_hole in (('Front_Wall', ('zplate', -267.0, 477.0)), ('Back_Wall', ('sensor', -285.0, 477.5))):
        b = mxr.PLATES[name]['box']
        L, t = b[5] - b[4], b[3] - b[2]
        hs = [h for h in _edge_holes(name, 'X') if h['sign'] > 0]
        out[name] = dict(
            step="ModXRoller_%s_145x10x%d_FaceOnly_6061.step" % (name, round(L)), length=L, t=t, leg=46.0,
            drill=hs[0]['d'], depth=hs[0]['depth'], pos=sorted(h['at'][2] - b[4] for h in hs),
            rows=[[0, 0, 1, 0], [0, -1, 0, t / 2], [1, 0, 0, H]],           # (w, t/2 - v, u + H)
            flip=[[-1, 0, 0, b[1] - b[0]], [0, -1, 0, t], [0, 0, 1, 0]],    # turn about w: other end
            key=None, check=(check_hole[2] - b[4], check_hole[1] - b[0] + H), text=3.5,
            label="%s  M4  DRILL 3.3 x 13.5" % name.split('_')[0].upper(),
            end="BOTTOM EDGE ON THIS WALL ->")
    return out


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def jig(p):
    L, t, leg = p["length"], p["t"], p["leg"]
    hw = t / 2 + C
    ow = hw + W
    top = H + leg
    j = box(-E, L, -ow, ow, 0, top)
    j = j.cut(box(0, L + 1, -hw, hw, H, top + 1))
    for y in (-hw, hw):
        j = j.cut(cq.Workplane("YZ").center(y, H).circle(RELIEF_R).extrude(L + 1))
        j = j.cut(cq.Workplane("XY").center(0, y).circle(RELIEF_R).extrude(top + 1).translate((0, 0, H)))
    j = j.cut(cq.Workplane("XZ").center(0, H).circle(RELIEF_R).extrude(hw, both=True))
    if p["key"]:                       # Floor_End: key in the middle band of the front rebate
        x0, x1, half, kd = p["key"]
        j = j.union(box(x0 + C, x1 - C, -half + C, half - C, H - 0.01, H + kd))
    d = p["drill"] + GUIDE_OVER
    for x in p["pos"]:
        j = j.cut(cq.Workplane("XY").center(x, 0).circle(d / 2).extrude(H + 1).translate((0, 0, -0.5)))
        j = j.cut(cq.Workplane("XY").center(x, 0).circle(d / 2 + CHAMFER).workplane(offset=CHAMFER)
                  .circle(d / 2).loft())
    if p["check"]:                     # check hole through both legs on one of the plate's 5.0 holes
        cx, cz = p["check"]
        j = j.cut(cq.Workplane("XZ").center(cx, cz).circle(CHECK_D / 2).extrude(ow + 1, both=True))
    zc = H + leg / 2 if not p["check"] else H + leg * 0.3
    for y, txt in ((ow, p["label"]), (-ow, p["end"])):
        wp = cq.Workplane(cq.Plane(origin=(L / 2 - E / 2, y, zc), xDir=(1 if y > 0 else -1, 0, 0),
                                   normal=(0, 1 if y > 0 else -1, 0)))
        tx = wp.text(txt, p["text"], -TEXT_DEPTH, combine=False, halign="center", valign="center")
        if tx.val().BoundingBox().xlen > L + E - 4:
            raise ValueError("%s: label %r too long" % (p["label"], txt))
        j = j.cut(tx)
    return j.val()


def move(shape, rows):
    t = gp_Trsf()
    t.SetValues(*[float(v) for r in rows for v in r])
    return cq.Shape.cast(BRepBuilderAPI_Transform(shape.wrapped, t, True).Shape())


def plate_in_jig(p, pre=None):
    s = cq.importers.importStep(str(STEP_DIR / p["step"])).val()
    if pre:
        s = move(s, pre)
    return move(s, p["rows"])


def check(name, p, j):
    ok = True
    bb = j.BoundingBox()
    fits = max(bb.xlen, bb.ylen, bb.zlen) <= 256
    print(f"{name}: jig {bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm, {j.Volume() / 1000:.1f} cm3, "
          f"valid {j.isValid()}, fits P1S {fits}, holes at {p['pos']}")
    ok &= j.isValid() and fits
    r = p["drill"] / 2
    for label, pre in (("edge 1", None), ("edge 2", p["flip"])) if p["flip"] else (("edge 1", None),):
        s = plate_in_jig(p, pre)
        sb = s.BoundingBox()
        clash = j.intersect(s).Volume()
        gap = min(abs(sb.ymin + (p["t"] / 2 + C)), abs(sb.ymax - (p["t"] / 2 + C)))
        seat = abs(sb.zmin - H) < 1e-6 and abs(sb.xmin) < 1e-6
        line = f"  {label}: clash {clash:.4f} mm3, side gap {gap:.2f}, seated {seat}"
        good = clash < 1e-3 and seat and abs(gap - C) < 1e-6
        for x in p["pos"]:
            cyl = cq.Solid.makeCylinder(r, H + p["depth"] + 1, cq.Vector(x, 0, -1))
            in_jig = j.intersect(cyl).Volume()
            in_metal = s.intersect(cq.Solid.makeCylinder(r, p["depth"], cq.Vector(x, 0, H))).Volume()
            full = math.pi * r * r * p["depth"]
            good &= in_jig < 1e-3 and abs(in_metal - full) < 0.01 * full
            line += f" | {x:g}: jig {in_jig:.3f}, metal {in_metal / full:.3f}"
        if p["check"]:   # a 4.8 rod through the check hole passes the plate's hole
            cx, cz = p["check"]
            rod = cq.Solid.makeCylinder(2.4, 40, cq.Vector(cx, -20, cz), cq.Vector(0, 1, 0))
            v = s.intersect(rod).Volume()
            good &= v < 1e-3 and j.intersect(rod).Volume() < 1e-3
            line += f" | check rod in plate {v:.3f}"
        print(line, "OK" if good else "FAIL")
        ok &= good
    # the wrong way round must be refused (key) or caught (check rod)
    if p["key"]:
        s = move(plate_in_jig(p), [[-1, 0, 0, p["length"]], [0, -1, 0, 0], [0, 0, 1, 0]])
        wrong = j.intersect(s).Volume()
        print(f"  reversed plate clashes with key: {wrong:.1f} mm3", "OK" if wrong > 1 else "FAIL")
        ok &= wrong > 1
    if p["check"]:
        s = move(plate_in_jig(p), [[-1, 0, 0, p["length"]], [0, -1, 0, 0], [0, 0, 1, 0]])
        cx, cz = p["check"]
        rod = cq.Solid.makeCylinder(2.4, 40, cq.Vector(cx, -20, cz), cq.Vector(0, 1, 0))
        wrong = s.intersect(rod).Volume()
        print(f"  upside-down plate blocks the check rod: {wrong:.1f} mm3", "OK" if wrong > 1 else "FAIL")
        ok &= wrong > 1
    if p.get("wrong"):
        print(f"  NOTE wrong end at the wall: holes would land {[round(x, 1) for x in p['pos']]} from the +X end "
              f"(designed from -X); no key possible: label only")
    return ok


def main():
    only_check = "--check" in sys.argv
    if not only_check:
        OUT.mkdir(parents=True, exist_ok=True)
    all_ok = True
    for name, p in _jigs().items():
        j = jig(p)
        all_ok &= check(name, p, j)
        if not only_check:
            stem = OUT / f"ModXRoller_{name}_EdgeJig"
            cq.exporters.export(cq.Workplane().add(j), str(stem.with_suffix(".step")))
            cq.exporters.export(cq.Workplane().add(j), str(stem.with_suffix(".stl")), tolerance=0.01, angularTolerance=0.1)
    print("ALL OK" if all_ok else "CHECK FAILED")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
