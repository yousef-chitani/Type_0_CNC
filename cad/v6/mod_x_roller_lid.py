"""PETG press-fit lid for the V6 Mod X-Roller (task 35, D-431).

The 6061 box (cad/v6/mod_x_roller.py) is open on top. The owner chose a printed press-fit lid:
a 2 mm top skin that rests on the tops of the 4 walls (Z 540) plus a hollow plug that pushes into
the 145 x 108 opening between them, held by crush ribs. It keeps chips and coolant out of the box;
it is not structural (PETG adds nothing useful to torsion stiffness).
Fusion check (10 Dec 2026): nothing fixed or carried sits in X -322..+307, Y 548..677, Z 540..560,
so the 2 mm skin above Z 540 is clear over the whole X travel. The skin stops 0.5 mm short of the
Z plate (Y 548.5) at the front.

Run: python cad/v6/mod_x_roller_lid.py          -> cad/v6/print/ModXRoller_Lid.step + .stl
     python cad/v6/mod_x_roller_lid.py --check  -> fit check only
Coordinates: world (Type_0_v6), mm. Print skin-down (the Z 540..542 face on the bed), no supports.
"""
import pathlib
import sys

import cadquery as cq

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import mod_x_roller as mxr  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "cad" / "v6" / "print"

SKIN = 2.0          # top skin thickness (on the wall tops)
PLUG = 6.0          # plug depth into the opening
WALL = 2.0          # plug wall thickness (hollow plug)
C = 0.20            # clearance per side, plug to plate faces
RIB_OVER = 0.25     # each crush rib reaches this far past the plate face (interference)
RIB_W = 2.0         # rib width
FRONT_GAP = 0.5     # skin stops short of the Z plate face
TOP = 540.0


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def opening():
    fw, bw = mxr.PLATES['Front_Wall']['box'], mxr.PLATES['Back_Wall']['box']
    return mxr.XM, mxr.XP, fw[3], bw[2]          # X -307.5..-162.5, Y 558.5..666.5


def ribs():
    """(x0, x1, y0, y1) of each crush rib, 2 per long side and 1 per short side."""
    x0, x1, y0, y1 = opening()
    xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    out = []
    for xc in (x0 + 35, x1 - 35):
        out.append((xc - RIB_W / 2, xc + RIB_W / 2, y0 - RIB_OVER, y0 + C))
        out.append((xc - RIB_W / 2, xc + RIB_W / 2, y1 - C, y1 + RIB_OVER))
    out.append((x0 - RIB_OVER, x0 + C, ym - RIB_W / 2, ym + RIB_W / 2))
    out.append((x1 - C, x1 + RIB_OVER, ym - RIB_W / 2, ym + RIB_W / 2))
    return out, xm


def lid():
    e = mxr.ENVELOPE
    x0, x1, y0, y1 = opening()
    s = box(e[0], e[1], e[2] + FRONT_GAP, e[3], TOP, TOP + SKIN)
    s = s.union(box(x0 + C, x1 - C, y0 + C, y1 - C, TOP - PLUG, TOP))
    s = s.cut(box(x0 + C + WALL, x1 - C - WALL, y0 + C + WALL, y1 - C - WALL, TOP - PLUG - 1, TOP))
    rs, _ = ribs()
    for r in rs:
        s = s.union(box(r[0], r[1], r[2], r[3], TOP - PLUG + 1.0, TOP))   # 1 mm lead-in at the bottom
    # engraved label on top
    s = s.cut(cq.Workplane(cq.Plane(origin=((x0 + x1) / 2, (y0 + y1) / 2, TOP + SKIN), xDir=(1, 0, 0),
                                    normal=(0, 0, 1)))
              .text("MOD X-ROLLER LID  PETG", 6.0, -0.6, combine=False, halign="center", valign="center"))
    return s.val()


def check(s):
    ok = True
    bb = s.BoundingBox()
    fits = max(bb.xlen, bb.ylen, bb.zlen) <= 256
    print(f"Lid: {bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm, {s.Volume() / 1000:.1f} cm3, "
          f"valid {s.isValid()}, fits P1S {fits}")
    ok &= s.isValid() and fits
    rs, _ = ribs()
    rib_vol = len(rs) * RIB_W * RIB_OVER * (PLUG - 1.0)
    total = 0.0
    for n, p in mxr.PLATES.items():
        v = s.intersect(box(*p['box']).val()).Volume()
        total += v
        print(f"  overlap with {n}: {v:.2f} mm3")
    good = abs(total - rib_vol) < 0.05
    print(f"  total {total:.2f} mm3 = crush ribs only ({rib_vol:.2f})", "OK" if good else "FAIL")
    ok &= good
    seat = abs(bb.zmax - (TOP + SKIN)) < 1e-6 and bb.ymin >= mxr.ENVELOPE[2] + FRONT_GAP - 1e-6
    print(f"  skin on wall tops Z {TOP}..{TOP + SKIN}, clear of the Z plate: {seat}", "OK" if seat else "FAIL")
    return ok and seat


def main():
    s = lid()
    ok = check(s)
    if "--check" not in sys.argv:
        OUT.mkdir(parents=True, exist_ok=True)
        stem = OUT / "ModXRoller_Lid"
        cq.exporters.export(cq.Workplane().add(s), str(stem.with_suffix(".step")))
        cq.exporters.export(cq.Workplane().add(s), str(stem.with_suffix(".stl")), tolerance=0.01, angularTolerance=0.1)
    print("ALL OK" if ok else "CHECK FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
