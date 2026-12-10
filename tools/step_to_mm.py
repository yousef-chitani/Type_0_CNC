"""Rewrite STEP files in millimetres (in place) and check them, for JLCCNC uploads.

Fusion writes STEP from an unsaved scratch document in centimetres whatever its units are
(see tools/fusion/v6_mod_y_roller_export.py). This reads each file with CadQuery/OCP and
writes it back in mm, then checks: one solid, bounding box and volume unchanged (to 1e-4).

    python tools/step_to_mm.py cad/v6/jlc-step/special-deal/ModYRoller_*.step
"""
import glob
import sys

import cadquery as cq


def _facts(shape):
    bb = shape.BoundingBox()
    return len(shape.Solids()), (bb.xmin, bb.ymin, bb.zmin, bb.xlen, bb.ylen, bb.zlen), shape.Volume()


def convert(path):
    src = cq.importers.importStep(path).val()
    n, bb, vol = _facts(src)
    if n != 1:
        raise SystemExit('%s: %d solids' % (path, n))
    cq.exporters.export(src, path, cq.exporters.ExportTypes.STEP)  # OCP writes mm by default
    with open(path) as fh:
        txt = fh.read()
    if 'SI_UNIT(.MILLI.,.METRE.)' not in txt or 'CENTI' in txt:
        raise SystemExit('%s: not written in mm' % path)
    n2, bb2, vol2 = _facts(cq.importers.importStep(path).val())
    if n2 != 1 or max(abs(a - b) for a, b in zip(bb, bb2)) > 1e-4 or abs(vol - vol2) > 1e-3:
        raise SystemExit('%s: changed on rewrite %s %s %s' % (path, bb2, vol, vol2))
    print('%s  %s mm  min (%.3f, %.3f, %.3f)  vol %.3f cm3' % (
        path, ' x '.join('%.2f' % v for v in bb2[3:]), *bb2[:3], vol2 / 1000))


if __name__ == '__main__':
    for arg in sys.argv[1:]:
        for p in sorted(glob.glob(arg)):
            convert(p)
