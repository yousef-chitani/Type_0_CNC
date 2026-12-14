"""V6 error budget (A6, part E of docs/v6-improvements.md): tool movement at 200 N, term by term.

Linear guide blocks and screws: rigid bodies on springs, solved in 3D (6 x 6) for each axis.
Beam: hand formulas of tools/v5_beam.py. Z plate, X roller, bracket: tools/v6_z_stiffness.py.
Positions read from Type_0_v6 (14 Dec 2026); X measured from the spindle centre, beam at mid-span.
Sources and what is left out: docs/v6-part-a-checks.md. Run: python tools/v6_error_budget.py  (2 min)
"""
import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v5_beam import section                                          # noqa: E402
from v6_z_stiffness import ALU, STICKOUT, NUT_TOP, TRAVEL, Model     # noqa: E402

F, E, G = 200.0, 205e3, 79e3
HG20, HG15 = 460e3, 365e3      # N/mm per block, ZA: HIWIN catalogue (docs/knowledge/03-course.md)
ROOT_1605 = 12.8               # mm (docs/knowledge/03-course.md)
ROOT_1204 = 9.9                # mm, ASSUMED: LiMo gives no figure
AXIS_Y = 441.5                 # spindle axis
BEAM_Y, BEAM_Z, SPAN = 616.5, 370.0, 730.0
X, Y, Z = np.eye(3)


def springs(tool, items):
    """um at the tool in X, Y, Z for F; items = (point, direction, N/mm)."""
    K = np.zeros((6, 6))
    for p, d, k in items:
        j = np.hstack([d, np.cross(np.array(p, float) - tool, d)])
        K += k * np.outer(j, j)
    C = np.linalg.inv(K)
    return F * 1000 * np.diag(C)[:3]


def screw(root, length):
    return E * np.pi * root ** 2 / 4 / length


def z_axis(tool, drop):
    b = [(s * 52, 520.0, z - drop) for s in (-1, 1) for z in (527.3, 591.3)]
    it = [(p, d, HG15) for p in b for d in (X, Y)]
    return springs(tool, it + [((0, 519.2, 560 - drop), Z, screw(ROOT_1204, 593 - (559 - drop)))])


def x_axis(tool):
    b = [(x, BEAM_Y, z) for x in (-42.5, 42.5) for z in (292.5, 447.5)]
    it = [(p, d, HG20) for p in b for d in (Y, Z)]
    return springs(tool, it + [((70, BEAM_Y, 485), X, screw(ROOT_1605, 520))])       # nut at X -180, bearing at 341


def y_axis(tool):
    b = [(x, y, 217.5) for x in (-365, 365) for y in (549, 634)]
    it = [(p, d, HG20) for p in b for d in (X, Z)]
    return springs(tool, it + [((x, 580, 255), Y, screw(ROOT_1605, 565)) for x in (-365, 365)])


def beam(tool):
    _, ih, iv, J = section(120, 120, 8)
    dy, dz, tw = BEAM_Y - AXIS_Y, BEAM_Z - tool[2], 4 * G * J / SPAN
    bend = SPAN ** 3 / 48 / E / iv + SPAN / (4 * G * 2 * 8 * 120)
    x = (dy * dy / iv + dz * dz / ih) * SPAN / 12 / E
    return F * 1000 * np.array([x, bend + dz * dz / tw, bend + dy * dy / tw])


def joint(tool, k):
    """Beam ends to Y rollers: two joints, k N mm/rad each way. ASSUMED range, as v4_joint_sweep.py."""
    dy, dz = BEAM_Y - AXIS_Y, BEAM_Z - tool[2]
    return F * 1000 * np.array([dy * dy + dz * dz, dz * dz, dy * dy]) / (2 * k)


if __name__ == '__main__':
    r = lambda v: '   '.join('%5.1f' % a for a in v)
    UP = dict(wall=624.0, screws=True, ends=60.0)
    fe = {(n, j): Model(ALU, t, j, step=14.0, up=u) for n, t, u in (('12 now', 12, None), ('20 + taller roller', 20, UP))
          for j in ('bonded', 'bolts')}
    for label, drop in (('top', 0.0), ('middle', TRAVEL / 2), ('bottom', TRAVEL)):
        tool = np.array([0, AXIS_Y, NUT_TOP - drop - STICKOUT])
        print('\n%s of Z travel, tool tip Z %.0f: um at %g N in X, Y, Z' % (label, tool[2], F))
        rows = [('Z blocks and screw', z_axis(tool, drop)), ('X blocks and screw', x_axis(tool)),
                ('Y blocks and screws', y_axis(tool)), ('beam', beam(tool))]
        for n, v in rows:
            print('  %-34s %s' % (n, r(v)))
        base = sum(v for _, v in rows)
        print('  %-34s %s' % ('= without plate and roller', r(base)))
        for n in ('12 now', '20 + taller roller'):
            lo, hi = (np.array([fe[n, j].tool(drop)[a] for a in 'XYZ']) for j in ('bonded', 'bolts'))
            print('  %-34s %s  to  %s' % ('plate %s' % n, r(lo), r(hi)))
            print('  %-34s %s  to  %s' % ('= SUM', r(base + lo), r(base + hi)))
        print('  %-34s %s  to  %s' % ('beam joints, ASSUMED 1e10 to 1e9', r(joint(tool, 1e10)), r(joint(tool, 1e9))))
    # check: Y force on the four Z blocks by hand (lever rule), without the screw
    p, d = 64.0, 527.3 - (NUT_TOP - STICKOUT)
    print('\ncheck Z blocks in Y: hand %.2f' % (F * 1000 * ((1 + d / p) ** 2 + (d / p) ** 2) / (2 * HG15)))
