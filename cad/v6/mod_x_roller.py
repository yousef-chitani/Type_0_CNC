"""V6 Mod X-Roller (task 35; D-429, D-430): plates, holes and fasteners as plain data.

A 5-plate 6061-T6 open-top box replaces PrintNC's XRollers RHS, shim and nut/fill plates.
World coordinates = Type_0_v6, mm. No dependencies: Fusion execs this file
(tools/fusion/v6_mod_x_roller_build.py, v6_mod_x_roller_check.py) and the edge jigs can reuse it.

Holes: axis 'X'|'Y'|'Z', sign = drill direction (+1/-1), at = entry point on the face,
d = diameter, depth None = through, cb_d/cb_depth = counterbore at the entry, edge = drilled by
the owner through a jig (not by JLCCNC), thread = size tapped by the owner, engage = designed
thread engagement of its screw. Tap drills: M6 5.0, M5 4.2, M4 3.3.

Run: python cad/v6/mod_x_roller.py --check   (rules below + stiffness report; exit 1 on failure)
Plan: docs/superpowers/plans/2026-12-10-mod-x-roller.md
"""
import math
import sys

ENVELOPE = (-317.5, -152.5, 548.5, 676.5, 460.0, 540.0)
OLD_X_EXTREMES = (-322.5, -137.5)      # old tie rods / nuts: nothing new may go past them
AX = {'X': 0, 'Y': 1, 'Z': 2}
TAP = {'M6': 5.0, 'M5': 4.2, 'M4': 3.3}
HEAD = {'M6': (10.0, 6.0), 'M5': (8.5, 5.0), 'M4': (7.0, 4.0)}   # SHCS head dia, height
NOMINAL = {'M6': 6.0, 'M5': 5.0, 'M4': 4.0}


def H(name, axis, sign, at, d, depth=None, cb_d=None, cb_depth=None, edge=False, thread=None,
      engage=None):
    return dict(name=name, axis=axis, sign=sign, at=at, d=d, depth=depth, cb_d=cb_d,
                cb_depth=cb_depth, edge=edge, thread=thread, engage=engage)


XM, XP = -307.5, -162.5          # inner faces of the -X and +X end plates
END_Y_M5 = (570.0, 660.0)        # end plate -> floor, Z 467.5
END_M4 = [(553.5, 490.0), (553.5, 525.0), (671.5, 490.0), (671.5, 525.0)]   # end plate -> walls (Y, Z)
FLANGE = [(597.5, 485.0), (603.1, 471.6), (603.1, 498.4), (629.9, 471.6), (629.9, 498.4), (635.5, 485.0)]
BLOCK = [(x, y) for x in (-297.5, -257.5, -212.5, -172.5) for y in (590.0, 643.0)]
ZPLATE = [(x, z) for x in (-267.0, -203.0) for z in (477.0, 501.0, 525.0)]
SENSOR = [(x, z) for x in (-285.0, -185.0) for z in (477.5, 492.5)]
BACK_M4 = (-260.0, -220.0)       # back wall -> floor, Z 467.5


def _end_plate(x_out, sign, bore):
    hs = [H('bore', 'X', sign, (x_out, 616.5, 485.0), bore)]
    hs += [H('M5 Y%g' % y, 'X', sign, (x_out, y, 467.5), 5.5, cb_d=9.5, cb_depth=5.5) for y in END_Y_M5]
    hs += [H('M4 Y%g Z%g' % yz, 'X', sign, (x_out, yz[0], yz[1]), 4.5, cb_d=8.0, cb_depth=4.5) for yz in END_M4]
    return hs


PLATES = {
    'Floor': dict(
        box=(XM, XP, 548.5, 666.5, 460.0, 475.0),
        cuts=[dict(kind='rebate', box=(XM, XP, 548.5, 558.5, 465.0, 475.0)),
              dict(kind='trough', box=(-247.5, XP, 600.5, 632.5, 470.0, 475.0), r=4.0, closed_end='-X')],
        holes=[H('block X%g Y%g' % b, 'Z', -1, (b[0], b[1], 475.0), 6.5) for b in BLOCK]
        + [H('edge -X M5 Y%g' % y, 'X', +1, (XM, y, 467.5), TAP['M5'], 16.5, edge=True, thread='M5', engage=13.5)
           for y in END_Y_M5]
        + [H('edge +X M5 Y%g' % y, 'X', -1, (XP, y, 467.5), TAP['M5'], 16.5, edge=True, thread='M5', engage=13.5)
           for y in END_Y_M5]
        + [H('edge back M4 X%g' % x, 'Y', -1, (x, 666.5, 467.5), TAP['M4'], 13.5, edge=True, thread='M4', engage=10.5)
           for x in BACK_M4]),
    'Front_Wall': dict(
        box=(XM, XP, 548.5, 558.5, 465.0, 540.0), cuts=[],
        holes=[H('zplate X%g Z%g' % xz, 'Y', +1, (xz[0], 548.5, xz[1]), TAP['M6'], thread='M6', engage=8.7)
               for xz in ZPLATE]
        + [H('edge %s M4 Z%g' % (s, z), 'X', sg, (x, 553.5, z), TAP['M4'], 13.5, edge=True, thread='M4', engage=10.5)
           for s, sg, x in (('-X', +1, XM), ('+X', -1, XP)) for z in (490.0, 525.0)]),
    'Back_Wall': dict(
        box=(XM, XP, 666.5, 676.5, 460.0, 540.0), cuts=[],
        holes=[H('sensor/chain X%g Z%g' % xz, 'Y', -1, (xz[0], 676.5, xz[1]), TAP['M6'], thread='M6', engage=7.0)
               for xz in SENSOR]
        + [H('floor M4 X%g' % x, 'Y', -1, (x, 676.5, 467.5), 4.5, cb_d=8.0, cb_depth=4.5) for x in BACK_M4]
        + [H('edge %s M4 Z%g' % (s, z), 'X', sg, (x, 671.5, z), TAP['M4'], 13.5, edge=True, thread='M4', engage=10.5)
           for s, sg, x in (('-X', +1, XM), ('+X', -1, XP)) for z in (490.0, 525.0)]),
    'End_Minus_X': dict(box=(-317.5, XM, 548.5, 676.5, 460.0, 540.0), cuts=[],
                        holes=_end_plate(-317.5, +1, 24.0)),
    'End_Plus_X': dict(box=(XP, -152.5, 548.5, 676.5, 460.0, 540.0), cuts=[],
                       holes=_end_plate(-152.5, -1, 29.0)
                       + [H('flange M5 Y%g Z%g' % yz, 'X', -1, (-152.5, yz[0], yz[1]), TAP['M5'], thread='M5', engage=8.0)
                          for yz in FLANGE]),
}


def F(group, size, length, axis, sign, seat, into):
    return dict(group=group, size=size, length=length, axis=axis, sign=sign, seat=seat, into=into)


FASTENERS = (
    [F('8x M6x25 (Floor->HGW20CC)', 'M6', 25, 'Z', -1, (x, y, 475.0), 'HGW20CC') for x, y in BLOCK]
    + [F('6x M6x16 (ZPlate->Front_Wall)', 'M6', 16, 'Y', +1, (x, 541.2, z), 'Front_Wall') for x, z in ZPLATE]
    + [F('4x M5x18 (End->Floor)', 'M5', 18, 'X', sg, (xs, y, 467.5), 'Floor')
       for sg, xs in ((+1, -312.0), (-1, -158.0)) for y in END_Y_M5]
    + [F('8x M4x16 (End->Walls)', 'M4', 16, 'X', sg, (xs, y, z), 'Front_Wall' if y < 600 else 'Back_Wall')
       for sg, xs in ((+1, -313.0), (-1, -157.0)) for y, z in END_M4]
    + [F('2x M4x16 (Back_Wall->Floor)', 'M4', 16, 'Y', -1, (x, 672.0, 467.5), 'Floor') for x in BACK_M4]
    + [F('6x M5x18 (DFU1605->End_Plus_X)', 'M5', 18, 'X', -1, (-142.5, y, z), 'End_Plus_X') for y, z in FLANGE]
)
# old M6x12 (11) bodies shown again: sensor mount and chain end into the back wall
REUSED = [F('4x M6x12 (sensor/chain->Back_Wall, reused)', 'M6', 12, 'Y', -1, (x, 681.5, z), 'Back_Wall')
          for x, z in SENSOR]


# ---------------------------------------------------------------- geometry helpers
def hole_segment(plate, h):
    """Axis-aligned segment (lo, hi) per coordinate for the hole's drilled length."""
    box = PLATES[plate]['box']
    i = AX[h['axis']]
    a = h['at'][i]
    if h['depth'] is None:
        b = box[2 * i + 1] if h['sign'] > 0 else box[2 * i]
    else:
        b = a + h['sign'] * h['depth']
    seg = [(c, c) for c in h['at']]
    seg[i] = (min(a, b), max(a, b))
    return seg


def _ov(A, B):
    v = 1.0
    for k in range(3):
        v *= max(0.0, min(A[2 * k + 1], B[2 * k + 1]) - max(A[2 * k], B[2 * k]))
    return v


def seg_gap(s1, s2):
    return math.sqrt(sum(max(0.0, max(a[0], b[0]) - min(a[1], b[1])) ** 2 for a, b in zip(s1, s2)))


def box_seg(box):
    return [(box[0], box[1]), (box[2], box[3]), (box[4], box[5])]


def fastener_segment(f):
    i = AX[f['axis']]
    a = f['seat'][i]
    b = a + f['sign'] * f['length']
    seg = [(c, c) for c in f['seat']]
    seg[i] = (min(a, b), max(a, b))
    return seg, b


# ---------------------------------------------------------------- rules
def check():
    fails = []
    if not PLATES:
        return ['no plates defined']
    E = ENVELOPE
    names = list(PLATES)
    for n in names:
        b = PLATES[n]['box']
        if not all(E[2 * k] - 1e-6 <= b[2 * k] and b[2 * k + 1] <= E[2 * k + 1] + 1e-6 for k in range(3)):
            fails.append('%s outside envelope' % n)
    for i, a in enumerate(names):
        for c in names[i + 1:]:
            A, B = PLATES[a]['box'], PLATES[c]['box']
            ov = _ov(A, B)
            for cut in PLATES[a]['cuts']:
                ov -= _ov(cut['box'], B)
            for cut in PLATES[c]['cuts']:
                ov -= _ov(cut['box'], A)
            if ov > 1e-6:
                fails.append('plates %s and %s overlap %.1f mm3' % (a, c, ov))

    for n, p in PLATES.items():
        box = p['box']
        hs = p['holes']
        for h in hs:
            i = AX[h['axis']]
            r = h['d'] / 2
            for k in range(3):
                if k == i:
                    continue
                c = h['at'][k]
                wall = min(c - box[2 * k], box[2 * k + 1] - c) - r
                if wall < 2.0 - 1e-6:
                    fails.append('%s %s: wall %.2f < 2.0 (axis %s)' % (n, h['name'], wall, 'XYZ'[k]))
                if h['cb_d']:
                    w2 = min(c - box[2 * k], box[2 * k + 1] - c) - h['cb_d'] / 2
                    if w2 < 1.0 - 1e-6:
                        fails.append('%s %s: CB wall %.2f < 1.0' % (n, h['name'], w2))
            lo, hi = hole_segment(n, h)[i]
            if lo < box[2 * i] - 1e-6 or hi > box[2 * i + 1] + 1e-6:
                fails.append('%s %s: runs out of the plate' % (n, h['name']))
            if h['depth'] is not None and h['engage'] is not None and h['depth'] - h['engage'] < 2.7 - 1e-6:
                fails.append('%s %s: blind clearance %.2f < 2.7' % (n, h['name'], h['depth'] - h['engage']))
            for cut in p['cuts']:
                g = seg_gap(hole_segment(n, h), box_seg(cut['box'])) - r
                if g < 1.5 - 1e-6:
                    fails.append('%s %s: %.2f from cut %s' % (n, h['name'], g, cut['kind']))
        for a in range(len(hs)):
            for b in range(a + 1, len(hs)):
                ha, hb = hs[a], hs[b]
                g = seg_gap(hole_segment(n, ha), hole_segment(n, hb)) - ha['d'] / 2 - hb['d'] / 2
                if ha['axis'] == hb['axis'] and ha['cb_d'] and hb['cb_d']:
                    g = seg_gap(hole_segment(n, ha), hole_segment(n, hb)) - ha['cb_d'] / 2 - hb['cb_d'] / 2
                if g < 2.0 - 1e-6:
                    fails.append('%s holes %s / %s: gap %.2f < 2.0' % (n, ha['name'], hb['name'], g))

    # fasteners: shank in a matching hole in every plate it crosses, thread ends inside its plate
    used = {}
    allf = FASTENERS + REUSED
    for f in allf:
        seg, end = fastener_segment(f)
        i = AX[f['axis']]
        for n, p in PLATES.items():
            box = p['box']
            crossing = [max(seg[k][0], box[2 * k]) < min(seg[k][1], box[2 * k + 1]) if k == i else
                        box[2 * k] < seg[k][0] < box[2 * k + 1] for k in range(3)]
            if not all(crossing):
                continue
            ok = None
            for h in p['holes']:
                if h['axis'] != f['axis'] or any(abs(h['at'][k] - f['seat'][k]) > 0.01 for k in range(3) if k != i):
                    continue
                if seg_gap(hole_segment(n, h), seg) > 1e-6:
                    continue
                ok = h
            if ok is None:
                fails.append('%s crosses %s with no hole' % (f['group'], n))
                continue
            if n == f['into']:
                if ok['thread'] != f['size']:
                    fails.append('%s: hole %s in %s is not %s tapped' % (f['group'], ok['name'], n, f['size']))
                lo, hi = hole_segment(n, ok)[i]
                if not (lo - 1e-6 <= end <= hi + 1e-6):
                    fails.append('%s: tip %.2f outside hole %s (%.1f..%.1f)' % (f['group'], end, ok['name'], lo, hi))
                eng = abs(end - ok['at'][i])
                if ok['engage'] is not None and abs(eng - ok['engage']) > 0.01:
                    fails.append('%s: engage %.2f != %.2f' % (f['group'], eng, ok['engage']))
                key = (n, ok['name'])
                used[key] = used.get(key, 0) + 1
            elif ok['d'] < NOMINAL[f['size']] + 0.3:
                fails.append('%s: clearance hole %s in %s too small' % (f['group'], ok['name'], n))
    for n, p in PLATES.items():
        for h in p['holes']:
            if h['thread'] and used.get((n, h['name']), 0) != 1:
                fails.append('%s %s: %d fasteners (want 1)' % (n, h['name'], used.get((n, h['name']), 0)))
    if len(FASTENERS) != 34:
        fails.append('fastener count %d != 34' % len(FASTENERS))
    for f in FASTENERS:
        seg, _ = fastener_segment(f)
        i = AX[f['axis']]
        if f['sign'] < 0:
            hx = (f['seat'][i], f['seat'][i] + HEAD[f['size']][1])
        else:
            hx = (f['seat'][i] - HEAD[f['size']][1], f['seat'][i])
        xs = (min(seg[0][0], hx[0]), max(seg[0][1], hx[1])) if i == 0 else seg[0]
        if xs[0] < OLD_X_EXTREMES[0] - 0.01 or xs[1] > OLD_X_EXTREMES[1] + 0.01:
            fails.append('%s past the old X extremes (%.2f..%.2f)' % (f['group'], xs[0], xs[1]))
    return fails


# ---------------------------------------------------------------- stiffness (for the record)
def _section(rects):
    """rects = [(y0, y1, z0, z1)] -> area, Iy (about horizontal Y axis), Iz (about vertical Z axis)."""
    A = sum((y1 - y0) * (z1 - z0) for y0, y1, z0, z1 in rects)
    yc = sum((y1 - y0) * (z1 - z0) * (y0 + y1) / 2 for y0, y1, z0, z1 in rects) / A
    zc = sum((y1 - y0) * (z1 - z0) * (z0 + z1) / 2 for y0, y1, z0, z1 in rects) / A
    Iy = sum((y1 - y0) * (z1 - z0) ** 3 / 12 + (y1 - y0) * (z1 - z0) * ((z0 + z1) / 2 - zc) ** 2
             for y0, y1, z0, z1 in rects)
    Iz = sum((z1 - z0) * (y1 - y0) ** 3 / 12 + (y1 - y0) * (z1 - z0) * ((y0 + y1) / 2 - yc) ** 2
             for y0, y1, z0, z1 in rects)
    return A, Iy, Iz


def stiffness_report():
    Es, Gs, Ea, Ga = 200e3, 79e3, 68.9e3, 26e3        # MPa
    # old RHS 120 (Y) x 80 (Z) x 3, Bredt
    b, h, t = 120.0, 80.0, 3.0
    Am, pm = (b - t) * (h - t), 2 * ((b - t) + (h - t))
    J_rhs = 4 * Am ** 2 * t / pm
    _, Iy_r, Iz_r = _section([(0, b, 0, t), (0, b, h - t, h), (0, t, t, h - t), (b - t, b, t, h - t)])
    # new open C: floor + both walls (cross-section in Y-Z, world mm)
    fl = PLATES['Floor']['box']
    fw = PLATES['Front_Wall']['box']
    bw = PLATES['Back_Wall']['box']
    rects = [(fl[2], 558.5, fl[4], 465.0), (558.5, fl[3], fl[4], fl[5]),
             (fw[2], fw[3], fw[4], fw[5]), (bw[2], bw[3], bw[4], bw[5])]
    _, Iy_c, Iz_c = _section(rects)
    J_c = (fl[3] - 558.5) * 15 ** 3 / 3 + (558.5 - fl[2]) * 5 ** 3 / 3 + \
        (fw[5] - fw[4]) * 10 ** 3 / 3 + (bw[5] - bw[4]) * 10 ** 3 / 3
    L = []
    L.append('Stiffness per unit length (section only, N.mm2):')
    L.append('  torsion GJ   old RHS (steel, closed) %.3g | new open C (6061) %.3g | ratio %.3f'
             % (Gs * J_rhs, Ga * J_c, Ga * J_c / (Gs * J_rhs)))
    L.append('  bending EIy  (vertical loads)        %.3g | %.3g | ratio %.2f' % (Es * Iy_r, Ea * Iy_c, Ea * Iy_c / (Es * Iy_r)))
    L.append('  bending EIz  (horizontal Y loads)    %.3g | %.3g | ratio %.2f' % (Es * Iz_r, Ea * Iz_c, Ea * Iz_c / (Es * Iz_r)))
    L.append('  Note: the box is only 165 long, closed at both ends by 10 mm end plates and bolted to the')
    L.append('  2 blocks over its whole floor, so open-section torsion overstates the loss; a 6th plate')
    L.append('  (lid) would close it; D-431 chose a printed PETG press-fit lid: a cover, not structural.')
    return '\n'.join(L)


if __name__ == '__main__':
    if '--check' in sys.argv:
        fails = check()
        for m in fails:
            print('FAIL', m)
        if fails:
            sys.exit(1)
        print('PASS: %d plates, %d holes, %d fasteners (+%d reused)' % (
            len(PLATES), sum(len(p['holes']) for p in PLATES.values()), len(FASTENERS), len(REUSED)))
        print(stiffness_report())
