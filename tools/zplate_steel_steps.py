"""Z plate in steel, for quoting (14 Dec 2026): the exported 12 mm plate with 3 or 8 added inside its front face.
The holes run on through, so the counterbores get deeper and the M6 screws keep their length.
The motor mount's pocket is the exception: always POCKET deep, so its floor meets the mount's foot.
Run: python tools/zplate_steel_steps.py (needs cadquery)"""
import os
import cadquery as cq

D = os.path.join(os.path.dirname(__file__), '..', 'cad', 'v6', 'jlc-step')
plate = cq.importers.importStep(os.path.join(D, 'mill-6061', 'M12_2Z_ZPlate_125x350x12_6061.step')).val()
os.makedirs(os.path.join(D, 'mill-steel'), exist_ok=True)
POCKET = 4.75                    # front face to the foot of the Z motor mount, read in Type_0_v6
CUT = 2.0                        # cut behind the front edge's 1 mm chamfer, above the counterbore floors


def slab(y0, y1):
    return plate.intersect(cq.Solid.makeBox(200, y1 - y0, 400, cq.Vector(-20, y0, -20)))


head, body = slab(0, CUT), slab(CUT, 12)
face = max((f for f in head.Faces() if f.geomType() == 'PLANE' and f.normalAt().y > 0.99), key=lambda f: f.Area())
for t in (12, 15, 20):
    add = t - 12
    s = plate
    if add:
        mid = cq.Solid.extrudeLinear(face.outerWire(), face.innerWires(), cq.Vector(0, -add, 0))
        s = body.fuse(mid, head.moved(cq.Location(cq.Vector(0, -add, 0)))).clean()
        want = plate.Volume() + face.Area() * add
        assert abs(s.Volume() - want) < 1, (s.Volume(), want)
    floor = max((f for f in s.Faces() if f.geomType() == 'PLANE' and abs(f.Center().y - 6) < 1e-6),
                key=lambda f: f.Area())
    up, before = 6 + add - POCKET, s.Volume()
    s = s.fuse(cq.Solid.extrudeLinear(floor.outerWire(), floor.innerWires(), cq.Vector(0, -up, 0))).clean()
    assert 2000 < floor.Area() < 2300 and abs(s.Volume() - before - floor.Area() * up) < 1, (floor.Area(), s.Volume())
    b = s.BoundingBox()
    assert s.isValid() and len(s.Solids()) == 1 and abs(b.ylen - t) < 1e-6, (s.isValid(), b.ylen)
    out = os.path.join(D, 'mill-steel', 'M12_2Z_ZPlate_125x350x%d_steel.step' % t)
    cq.exporters.export(cq.Workplane(obj=s), out)
    print('%d mm: %.2f kg, volume %.1f, faces %d' % (t, s.Volume() * 7.85e-6, s.Volume(), len(s.Faces())))
