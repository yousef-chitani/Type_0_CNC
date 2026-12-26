"""How far the tool moves under load and where it may ring (docs/must-verify.md, line 4.7).

    python -X utf8 tools/twin/tool_deflection.py

Every part between tool tip and frame is a spring or a bending part with a SOFT and a STIFF value; each axis is
the sum. The same springs join four rigid masses (shaft, spindle head, X carriage, gantry), 6 directions each, for
the natural frequencies. mm, N, kg. X from the spindle centre, Y and Z as Type_0_v6.1. Beam at mid-span.
Sources: comments here and docs/superpowers/specs/2026-12-26-tool-deflection.md. ASSUMED = no source.
"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from v5_beam import section                                              # noqa: E402

ES, EA, EC, G = 205e3, 68.9e3, 600e3, 79e3   # steel, 6061 (v6_z_stiffness.py ALU), carbide (cnchub page), steel shear
AX, NOSE = 438.47, 381.8       # spindle axis (D-457, 15 mm steel plate); ER nut face at top of travel (v6_z_stiffness.py)
BY, BZ, SPAN = 616.5, 370.0, 730.0           # beam centre and span (v6_error_budget.py)
STICK, DTOOL = 25.0, 6.0       # 6 mm carbide mill (docs/tooling-list.md C1), 25 out of the nut: ASSUMED
X, Y, Z = np.eye(3)
# Z plate, rails, X roller, bracket: tools/v6_z_stiffness.py Model(STEEL, 15, joint, step=14), run 26 Dec 2026.
# um at 200 N in X, Y, Z at top, middle, bottom of travel; soft = held at the screws only, stiff = glued.
PLATE = {25.0: (((14.16, 24.66, 7.83), (11.94, 15.60, 4.12), (11.49, 9.03, 6.00)),
                ((4.01, 13.35, 3.24), (4.07, 8.90, 1.26), (4.50, 2.88, 2.73))),
         50.0: (((15.14, 32.67, 7.83), (13.10, 18.89, 4.12), (13.08, 11.84, 6.00)),
                ((4.67, 18.31, 3.24), (4.76, 10.98, 1.26), (5.14, 3.79, 2.73)))}


def bolt(d, As, grip, soft):
    """Soft: the screw alone. Stiff: plus the clamped cone (Shigley's 30 degree formula, 6061)."""
    kb = ES * As / grip
    t = 0.5774
    return kb if soft else kb + t * math.pi * EA * d / (2 * math.log(5 * (t * grip + .5 * d) / (t * grip + 2.5 * d)))


def comp(p, tr, ro):
    """6 x 6 compliance at the origin of a part at p with own movement tr (mm/N) and turn ro (rad/N mm)."""
    x, y, z = p
    A = np.eye(6); A[3:, :3] = -np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    return A.T @ np.diag(list(tr) + list(ro)) @ A


class Set:
    """Springs side by side. items: (point, direction, [(name, N/mm), ...in series])."""
    def __init__(s, items, lock=False):
        s.it, s.K = [], np.zeros((6, 6))
        for p, d, ser in items:
            j, k = np.hstack([d, np.cross(np.array(p, float), d)]), 1 / sum(1 / q for _, q in ser)
            s.it.append((j, k, ser)); s.K += k * np.outer(j, j)
        if lock: s.K[5, 5] += 1e13            # shaft spin is the motor's business
        s.C = np.linalg.inv(s.K)

    def parts(s, w):
        u, out = s.C @ w, {}
        for j, k, ser in s.it:
            f = k * (j @ u)
            for n, q in ser: out[n] = out.get(n, 0) + f * f / q
        return out


def chain(soft, i, stick=STICK, rigid=1.0, lift=0.0):
    """Layers tip -> frame. rigid > 1 stiffens all but the screws (used by the hand check). lift: the head rides that much higher."""
    drop = (0.0, 110.0, 220.0)[i] - lift
    nose = NOSE - drop; tip = nose - stick
    pick = lambda a, b: (a if soft else b)
    r = rigid
    # tool: bending at 80 % core (cnchub page, 3 flutes) or full diameter
    I = math.pi * (DTOOL * pick(.8, 1)) ** 4 / 64; A = math.pi * (DTOOL * pick(.8, 1)) ** 2 / 4
    k = 3 * EC * I / stick ** 3
    tool = [('tool, 6 mm carbide', comp((0, AX, tip), (1 / k, 1 / k, stick / EC / A), (0, 0, 0))),
            ('collet, holder, taper (ASSUMED)', comp((0, AX, tip), [1 / pick(20e3, 100e3)] * 2 + [1 / pick(50e3, 200e3)], (0, 0, 0)))]
    # spindle: 2 x 7006 + 1 x 7004 (Jianken drawing); NSK 7006C pair axial 30 to 109, 7004C 25 (half a pair) to 87 N/um.
    # radial = axial x cot2(contact angle)/2: 7.0 at 15 deg, 4.5 at 18.4 deg. Bearing places and shaft size ASSUMED.
    zf, zr, sh = nose + 67, nose + 207, pick(30, 38)
    EI = ES * math.pi * (sh ** 4 - 12 ** 4) / 64
    ka, kr = pick(30e3, 109e3), pick(4.5 * 30e3, 7 * 109e3)
    k2 = pick(4.5 * 24e3, 7 * 87e3) / 2
    b = 'spindle bearings'
    spin = [('', Set([((0, AX, zf), d, [(b, kr * r)]) for d in (X, Y)] + [((0, AX, zr), d, [(b, k2 * r)]) for d in (X, Y)]
                     + [((0, AX, zf), Z, [(b, ka * r)])], lock=True)),
            ('spindle shaft', (comp((0, AX, zf), (0, 0, 0), (140 / 3 / EI, 140 / 3 / EI, 0))
                               + comp((0, AX, nose + 33), (0, 0, 0), (67 / EI, 67 / EI, 0))) / r)]
    # clamp: 4 x M6, X +-62.5, Z 495.3 and 559.3 (tram plate STEP), foot 13 thick (clamp drawing)
    m6, m4 = bolt(6, 20.1, 13, soft) * r, bolt(4, 8.78, 8, soft) * r
    cl = Set([((x, 493.5, z - drop), d, [('clamp screws, 4 M6', m6 * (1 if d is Y else .4))]) for x in (-62.5, 62.5)
              for z in (495.3, 559.3) for d in (X, Y, Z)])
    tb = Set([((x, 505.5, z - drop), d, [('tram plate to blocks, 16 M4', m4 * (1 if d is Y else .4))])
              for x in (-65, -39, 39, 65) for z in (514.3, 540.3, 578.3, 604.3) for d in (X, Y, Z)])
    # tram plate 145 x 12 bending between the clamp's screw rows and the blocks' rows. Unit couple M/64 at the clamp rows gives
    # these bending arms; integral of arm^2 over 64^2. Stiff: the clamp's foot (Z 487.8 to 566.8) holds the plate flat behind it.
    zz = np.linspace(495.3, 604.3, 2181)
    arm_ = np.interp(zz, (495.3, 514.3, 540.3, 559.3, 578.3, 604.3), (0, 19, 32, 32, 13, 0)) ** 2 * (1 if soft else zz > 566.8)
    tram = comp((0, 499.5, 527.3 - drop), (0, 0, 0), (arm_.mean() * 109 / 64 ** 2 / EA / (145 * 12 ** 3 / 12), 0, 0)) / r
    # guides: HIWIN stiffness table (HG15C, HG20C): soft Z0 196 / 232, stiff ZA 365 / 460
    h15, h20 = pick(196e3, 365e3) * r, pick(232e3, 460e3) * r
    # nuts: OBC/TBI table 1204-4 26 kgf/um, 1605-4 32; soft by THK's rule (x 0.8, cube root of load). Bearings: NSK 7000A, 7001A pair
    s = lambda n, root, L, nut, brg: [(n + ' screw', ES * math.pi * root ** 2 / 4 / L), (n + ' nut', nut), (n + ' screw bearing', brg)]
    zs = s('Z', 9.9, 34 + drop, pick(86e3, 255e3), pick(44e3, 94e3))
    zb = Set([((x, 517.0, z - drop), d, [('Z blocks', h15)]) for x in (-52, 52) for z in (527.3, 591.3) for d in (X, Y)]
             + [((0, 516.2, 560 - drop), Z, zs)])
    # solid model of the plate and roller, as turns about the middle of the Z blocks
    P, piv = [v * 1e-3 / 200 for v in PLATE[stick][0 if soft else 1][i]], 559.3 - drop
    d2, arm = (piv - tip) ** 2, 541 - AX
    pl = comp((0, 541, piv), (0, 0, max(P[2] - P[1] / d2 * arm ** 2, 0)), (P[1] / d2, P[0] / d2, 0)) / r
    head = [('', cl), ('', tb), ('tram plate bending', tram), ('', zb), ('Z plate, rails, X roller', pl)]
    xs = s('X', 12.8, pick(520, 271), pick(157e3, 628e3), pick(48e3, 104e3))
    xb = Set([((x, BY, z), d, [('X blocks', h20)]) for x in (-42.5, 42.5) for z in (292.5, 447.5) for d in (Y, Z)]
             + [((70, BY, 485), X, xs)])
    # beam 120 x 120 x 8: v5_beam.py formulas
    _, ih, iv, J = section(120, 120, 8)
    bend = SPAN ** 3 / 48 / ES / iv + SPAN / (4 * G * 2 * 8 * 120)
    beam = comp((0, BY, BZ), (0, bend, bend), (SPAN / 4 / G / J, SPAN / 12 / ES / ih, SPAN / 12 / ES / iv)) / r
    kj = pick(1e9, 1e10)                    # ASSUMED, as v6_error_budget.py
    jo = comp((0, BY, BZ), (0, 0, 0), [1 / 2 / kj] * 3) / r
    # Y roller: closed box, two 8 x 170 and two 10 x 64 walls, 80 high (D-425); soft = / 3.2, the worst screws/glued ratio of PLATE
    q = pick(3.2, 1); bx = 3 * EA * (2 * 8 * 170 * 36 ** 2 + 2 * 10 * 64 ** 3 / 12) / 80 ** 3; by = 26e3 * 2 * 8 * 170 / 80
    box = comp((0, BY, BZ), (q / 2 / bx, q / 2 / by, 0), (0, 0, 0)) / r
    # Y tube 120 x 80 x 6 racking sideways: frame of 6 mm walls, foot held, over 615 (soft: 400) of its length
    kt = 24 * ES * 18 / 114 ** 3 * (6 * 114 / 74 + 1) / (6 * 114 / 74 + 4) * pick(400, 615)
    tube = comp((0, BY, 200), (1 / 2 / kt, 0, 0), (0, 0, 0)) / r
    ys = s('Y', 12.8, pick(565, 340), pick(157e3, 628e3), pick(48e3, 104e3))
    yb = Set([((x, y, 217.5), d, [('Y blocks', h20)]) for x in (-365, 365) for y in (549, 634) for d in (X, Z)]
             + [((x, 580, 255), Y, ys) for x in (-365, 365)])
    gantry = [('beam', beam), ('beam to Y roller joints (ASSUMED)', jo), ('Y roller boxes', box), ('', yb), ('Y tube racking', tube)]
    return tip, tool, [spin, head, [('', xb)], gantry]


def static(soft, i, stick=STICK):
    """{part: um per N in X, Y, Z} at the tool tip."""
    tip, tool, lay = chain(soft, i, stick)
    out = {}
    for a, e in enumerate((X, Y, Z)):
        w = np.hstack([e, np.cross([0, AX, tip], e)])
        for n, c in tool + sum(lay, []):
            for m, v in (c.parts(w).items() if isinstance(c, Set) else [(n, w @ c @ w)]):
                out.setdefault(m, np.zeros(3))[a] += v * 1000
    return out


# Masses: (kg, box X0 X1 Y0 Y1 Z0 Z1 at top of travel). Boxes: cad/v6/v61_boxes_2026-12-25.json
SHAFT = [(2.2, -15, 15, 423, 453, 382, 618)]                                   # ASSUMED part of the spindle's 7.8 kg + holder
HEAD = [(5.8, -40, 40, 398, 478, 414, 733), (1.2, -74, 74, 392, 493, 488, 567),   # spindle 7.8 (drawing) - 2.0; clamp by volume
        (0.6, -72, 72, 493, 505, 487, 612), (0.9, -69, 69, 502, 532, 499, 619)]   # tram plate; 4 blocks 0.18 + nut
CARR = [(4.9, -62, 62, 533, 548, 274, 624), (1.0, -60, 60, 518, 533, 274, 624), (1.9, -82, 82, 548, 676, 460, 540),   # D-457; rails; M18
        (0.6, -75, 75, 548, 673, 277, 324), (2.5, -30, 30, 486, 560, 595, 785), (0.8, -30, 30, 486, 546, 595, 679),   # bracket; Z motor; mount
        (1.6, -82, 82, 585, 648, 280, 460)]                                    # X blocks, 0.4 each: estimate, like all small parts here
GANT = [(22.1, -405, 405, 556, 676, 310, 430), (2.8, -312, 312, 606, 626, 292, 448), (3.0, 300, 470, 586, 646, 455, 515),   # beam; rails; X motor
        (1.7, -350, 370, 608, 624, 477, 493), (2.5, -405, -325, 515, 685, 230, 415), (2.5, 325, 405, 515, 685, 230, 415),   # X screw; Y rollers
        (0.8, -396, -333, 510, 673, 205, 230), (0.8, 333, 396, 510, 673, 205, 230), (0.8, -395, 395, 560, 600, 240, 270)]


def mass(items, drop=0.0):
    M = np.zeros((6, 6))
    for m, *b in items:
        c = np.array([b[0] + b[1], b[2] + b[3], b[4] + b[5]]) / 2 - [0, 0, drop]; l = np.array([b[1] - b[0], b[3] - b[2], b[5] - b[4]])
        S = np.array([[0, c[2], -c[1]], [-c[2], 0, c[0]], [c[1], -c[0], 0]])     # movement of c for a turn about the origin
        T = np.hstack([np.eye(3), S])
        M += m * T.T @ T; M[3:, 3:] += np.diag([l[1] ** 2 + l[2] ** 2, l[0] ** 2 + l[2] ** 2, l[0] ** 2 + l[1] ** 2]) * m / 12
    return M / 1000                     # N s2/mm


def modes(soft, i, rigid=1.0):
    """[(Hz, share of the holder nose's give in X, Y, Z)], and that give summed over modes and directly (um/N)."""
    drop = (0.0, 110.0, 220.0)[i]
    _, _, lay = chain(soft, i, rigid=rigid)
    M, K = np.zeros((24, 24)), np.zeros((24, 24))
    for n, (it, d) in enumerate(((SHAFT, drop), (HEAD, drop), (CARR, 0), (GANT, 0))): M[6 * n:6 * n + 6, 6 * n:6 * n + 6] = mass(it, d)
    for n, l in enumerate(lay):
        k = np.linalg.inv(sum(c.C if isinstance(c, Set) else c for _, c in l)); a = slice(6 * n, 6 * n + 6); K[a, a] += k
        if n < 3:
            b = slice(6 * n + 6, 6 * n + 12); K[b, b] += k; K[a, b] -= k; K[b, a] -= k
    Li = np.linalg.inv(np.linalg.cholesky(M)); W = Li @ K @ Li.T
    lam, V = np.linalg.eigh((W + W.T) / 2); V = Li.T @ V
    p = [0, AX, NOSE - drop]
    R = np.array([np.hstack([e, np.cross(p, e)]) for e in (X, Y, Z)])
    c = (R @ V[:6]) ** 2 / lam
    direct = np.array([r @ np.linalg.inv(K)[:6, :6] @ r for r in R])
    return [(math.sqrt(q) / 2 / math.pi, c[:, n] / direct) for n, q in enumerate(lam)], c.sum(1) * 1000, direct * 1000


SRC = {'tool, 6': 'cnchub page; stick-out ASSUMED', 'collet': 'ASSUMED', 'spindle b': 'Jianken drawing, NSK e1254; preload ASSUMED',
       'spindle s': 'own sum; size ASSUMED', 'clamp': 'screw formula, tram STEP, clamp drawing', 'tram plate b': 'own sum, tram STEP',
       'tram plate t': 'screw formula, tram STEP', 'Z b': 'HIWIN HG15C', 'X b': 'HIWIN HG20C', 'Y b': 'HIWIN HG20C', 'Z plate': 'v6_z_stiffness.py',
       'beam to': 'ASSUMED, as v6_error_budget.py', 'beam': 'v5_beam.py', 'Y roller': 'own sum, D-425', 'Y tube': 'own sum, D-393'}


def source(n):
    if n.endswith('bearing') and n[1:7] == ' screw': return 'NSK 7000A, 7001A; type ASSUMED'
    if n.endswith(' nut'): return 'OBC table, THK rule' + ('' if n[0] == 'Z' else '; preload ASSUMED')
    if n.endswith(' screw'): return 'E A / L, root of v6_error_budget.py' + (' (ASSUMED)' if n[0] == 'Z' else '')
    return next(v for k, v in SRC.items() if n.startswith(k))


if __name__ == '__main__':
    f3 = lambda v: ' '.join('%6.1f' % q for q in v)
    pos = ('top', 'middle', 'bottom')
    print('A. Movement at the tool tip, um, stiff to soft (6 mm tool, 25 out)')
    for i, p in enumerate(pos):
        hi, lo = static(True, i), static(False, i)
        bare = lambda d: sum(v for n, v in d.items() if not n.startswith('tool,'))
        for F in (20, 50, 200):
            print('  %-7s %3d N   X, Y, Z: %s  to %s   without the tool itself: %s  to %s' % (
                p, F, f3(sum(lo.values()) * F), f3(sum(hi.values()) * F), f3(bare(lo) * F), f3(bare(hi) * F)))
    print('\nB. Parts, um at 200 N (stiff to soft), middle of the range as share of the total; mean of the three heights')
    S = [[static(s, i) for i in range(3)] for s in (True, False)]
    m = {n: [sum(S[s][i][n] for i in range(3)) / 3 * 200 for s in (1, 0)] for n in S[0][0]}
    tot = sum((a + b) / 2 for a, b in m.values())
    for n, (a, b) in sorted(m.items(), key=lambda q: -sum((q[1][0] + q[1][1]) / tot)):
        k = ' '.join('%5.0f-%-5.0f' % (200 / v, 200 / u) if v > .05 else '     -     ' for u, v in zip(a, b))
        print('  %-36s X %5.1f to %5.1f  Y %5.1f to %5.1f  Z %5.1f to %5.1f   share %s %%   N/um at the tool %s  %s' % (
            n, *(abs(q) for q in (a[0], b[0], a[1], b[1], a[2], b[2])), ' '.join('%3.0f' % abs(q) for q in (a + b) / 2 / tot * 100), k, source(n)))
    print('\nC. Natural frequencies that carry 8 % or more of the holder nose\'s give')
    for i, p in enumerate(pos):
        for soft in (True, False):
            md, a, b = modes(soft, i); assert np.allclose(a, b, rtol=1e-3)
            print('  %-6s %-5s ' % (p, 'soft' if soft else 'stiff') + ' | '.join('%.0f Hz X%.0f Y%.0f Z%.0f' % (f, *(c * 100)) for f, c in md if max(c) >= .08))
    print('\nD. Spindle speeds (6,000 to 24,000 rpm) where turning (1x) or 1 to 4 cutting edges meet these frequencies, soft to stiff')
    groups = {'gantry on its drives, 1st to 3rd': (0, 3), 'spindle head swinging in X': None}
    for g, r_ in groups.items():
        fs = []
        for i in range(3):
            for soft in (True, False):
                md = modes(soft, i)[0]
                fs += [f for f, _ in md[:3]] if r_ else [max((q for q in md if q[0] > 180), key=lambda q: q[1][0])[0]]
        lo, hi = min(fs), max(fs)
        s_ = ['%s %.0f to %.0f' % (n, max(6000, 60 * lo / k), min(24000, 60 * hi / k)) if 60 * hi / k > 6000 and 60 * lo / k < 24000 else n + ' none'
              for n, k in (('1x and 1 edge', 1), ('2 edges', 2), ('3 edges', 3), ('4 edges', 4))]
        print('  %-34s %.0f to %.0f Hz: %s' % (g, lo, hi, '; '.join(s_)))
    print('  Damping 1 to 2 % of critical (measured on a gantry mill, Turin thesis 34328): 25 to 50 times the still movement, for that mode alone, exactly on speed. Not a chatter limit.')
    print('\nChecks')
    tip50 = np.array([0, 441.47, 331.8]); d = chain(True, 0, 50.0)[2][3][0][1]
    bm = [np.hstack([e, np.cross(tip50, e)]) for e in (X, Y, Z)]
    print('  beam at 200 N, tip 50 below the nut, old axis: %s   (docs/v6-part-a-checks.md A6: 0.3, 1.5, 2.6)' % f3([w @ d @ w * 2e5 for w in bm]))
    for soft in (True, False):
        k = 2 / (1 / (ES * math.pi * 12.8 ** 2 / 4 / (565 if soft else 340)) + 1 / (157e3 if soft else 628e3) + 1 / (48e3 if soft else 104e3))
        M = sum(q[0] for q in SHAFT + HEAD + CARR + GANT)
        near = min((f for f, c in modes(soft, 0, 1e5)[0]), key=lambda f: abs(f - math.sqrt(k * 1000 / M) / 2 / math.pi))
        print('  Y on its two screws only, %.1f kg on %.0f N/um: hand %.1f Hz, model with all else rigid %.1f Hz' % (M, k / 1e3, math.sqrt(k * 1000 / M) / 2 / math.pi, near))
