#!/usr/bin/env python3
"""Write test_part.ngc: a circle-diamond-square test piece (110 mm square, 6 mm end mill) for the simulator.
Screen footage only: the feeds and depths are not a proven recipe for the real machine."""
import math
from pathlib import Path

R, FEED, PLUNGE = 3.0, 1900, 400  # cutter radius, mm/min
g = ["(circle-diamond-square test piece, 6 mm end mill, G54 at the centre of the top)", "G21 G90 G17 G40 G64 P0.02",
     "S12000 M3", "G0 Z10"]


def polygon(pts, z, first):
    x, y = pts[0]
    if first:
        g.extend(["G0 X%.3f Y%.3f" % (x, y), "G0 Z2"])
    else:
        g.append("G1 X%.3f Y%.3f F%d" % (x, y, FEED))
    g.append("G1 Z%.2f F%d" % (z, PLUNGE))
    for x, y in pts[1:] + pts[:1]:
        g.append("G1 X%.3f Y%.3f F%d" % (x, y, FEED))


def ring(r, z, first):
    if first:
        g.extend(["G0 X%.3f Y0" % r, "G0 Z2"])
    else:
        g.append("G1 X%.3f Y0 F%d" % (r, FEED))
    g.append("G1 Z%.2f F%d" % (z, PLUNGE))
    g.append("G2 X%.3f Y0 I%.3f J0 F%d" % (r, -r, FEED))


def diamond(a):
    return [(a, 0), (0, -a), (-a, 0), (0, a)]


def square(a):
    return [(a, a), (a, -a), (-a, -a), (-a, a)]


g.append("(circle)")
for z in (-3, -6):
    for i, r in enumerate((48, 43.5, 39, 34.5)):
        ring(r + R, z, i == 0)
    g.append("G0 Z10")
g.append("(diamond)")
for z in (-9, -12):
    for i, a in enumerate((74, 68, 62)):
        polygon(diamond(a + R * math.sqrt(2)), z, i == 0)
    g.append("G0 Z10")
g.append("(square)")
for z in (-15, -18):
    polygon(square(55 + R), z, True)
    g.append("G0 Z10")
g.append("(centre bore)")
g.extend(["G0 X9 Y0", "G0 Z1"])
for i in range(1, 8):
    g.append("G3 X9 Y0 Z%.1f I-9 J0 F1200" % (-2.5 * i))
g.extend(["G3 X9 Y0 I-9 J0", "G0 Z10", "(corner holes)"])
for x, y in square(44):
    g.extend(["G0 X%.1f Y%.1f" % (x + 2.5, y), "G0 Z-11"])
    for i in range(1, 5):
        g.append("G3 X%.1f Y%.1f Z%.1f I-2.5 J0 F800" % (x + 2.5, y, -11 - 1.75 * i))
    g.append("G0 Z10")
g.extend(["M5", "G53 G0 Z-2", "M30"])
out = Path(__file__).with_name("test_part.ngc")
out.write_text("\n".join(g) + "\n")
print(out, len(g), "lines")
