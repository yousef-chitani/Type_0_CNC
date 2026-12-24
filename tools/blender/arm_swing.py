"""The monitor arm's joints, from tools/fusion/v6_small_enclosure_console.py (D-477): where each part goes when the monitor
is at (x, y) mm and turned by some degrees. `python tools/blender/arm_swing.py` checks the swing for clashes."""
import math

K = 554 / 1185
MC = (451.0, -207.0, 662.0)  # monitor: centre x, back plane y, centre z as drawn
J1 = (559.0, -80 - 94 * K)
L1 = 317 * K
_LA = 497 * K
_RISE = MC[2] - 31 * K - (335 + 142 * K + 404 * K)
L2 = 16 * K + _LA * math.cos(math.asin(_RISE / _LA)) + 53 * K
HOME = (MC[0], MC[1] + 105 * K)  # the pin the monitor turns on
OUT, OUT_TURN = (870.0, -285.0), 78.0  # swung out to the right, screen turned to the side


def elbow(p):
    dx, dy = p[0] - J1[0], p[1] - J1[1]
    d = math.hypot(dx, dy)
    b = math.atan2(dy, dx) + math.acos((d * d + L1 * L1 - L2 * L2) / (2 * d * L1))
    return J1[0] + L1 * math.cos(b), J1[1] + L1 * math.sin(b)


def pose(u):
    """u 0 = swung out, 1 = as drawn. For each part: (pivot as drawn, where the pivot goes, turn in radians)."""
    polar = lambda p: (math.hypot(p[0] - J1[0], p[1] - J1[1]), math.atan2(p[1] - J1[1], p[0] - J1[0]) % (2 * math.pi))
    (r0, a0), (r1, a1) = polar(OUT), polar(HOME)
    r, a = r0 + (r1 - r0) * u, a0 + (a1 - a0) * u
    p = J1[0] + r * math.cos(a), J1[1] + r * math.sin(a)
    return place(p, OUT_TURN * (1 - u))


def place(p, turn):
    """The same, for the monitor's pin at p (mm) and the screen turned by some degrees (0 faces the front, 90 the right)."""
    e, h = elbow(p), elbow(HOME)
    ang = lambda s, t: math.atan2(t[1] - s[1], t[0] - s[0])
    return {"Arm 1": (J1, J1, ang(J1, e) - ang(J1, h)), "Arm 2": (h, e, ang(e, p) - ang(h, HOME)), "Arm 3": (HOME, p, math.radians(turn))}


def reach(out, turn):
    """The monitor pulled straight forward by `out` mm from its place in front, and turned on its own joint."""
    return place((HOME[0], HOME[1] - out), turn)


if __name__ == "__main__":
    # corner points as drawn: monitor and keyboard, with the clearance to the enclosure front (y -100, e-stop to -113) and its right side (x 610)
    head = [(x, y) for x in (268, 634) for y in (-207, -245)] + [(x, y) for x in (278, 624) for y in (-240, -350)] + [(x, -160) for x in (437, 465)]
    far = HOME[1] - (J1[1] - math.sqrt((L1 + L2) ** 2 - (HOME[0] - J1[0]) ** 2))
    print("it can come forward %.0f mm at most" % far)
    import cad_moves_clip
    moves = {"swing": [pose(i / 100) for i in range(101)], "clip": [cad_moves_clip.arm(i / 24) for i in range(round(24 * 8.6))]}
    for name, poses in moves.items():
        worst, slip = 1e9, []
        for q in poses:
            (q, t, r), e = q["Arm 3"], q["Arm 2"][1]
            for x, y in head:
                dx, dy = x - q[0], y - q[1]
                X, Y = t[0] + dx * math.cos(r) - dy * math.sin(r), t[1] + dx * math.sin(r) + dy * math.cos(r)
                worst = min(worst, max(-113 - Y, X - 612))
            slip.append(math.hypot(t[0] - e[0], t[1] - e[1]) - L2)
        print("%s: closest the monitor or keyboard comes to the enclosure %.0f mm; arm length error %.1e mm" % (name, worst, max(map(abs, slip))))
