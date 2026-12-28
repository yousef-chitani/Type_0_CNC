"""One stiffness model for v6.1, v7C, v7G and the mix: same assumptions for all, only sizes differ.

    python -X utf8 tools/twin/v7_stiffness.py solid   # solid model of Z plate + X roller, about 1 min; writes v7_plate.json
    python -X utf8 tools/twin/v7_stiffness.py         # movement at the tool, from that file

Built on tools/twin/tool_deflection.py (chain) and tools/v6_z_stiffness.py (solid model). um at 200 N, 6 mm tool 25 out.
Soft = held at the screws only; stiff = every touching face glued. Nothing here is measured.
Tram plate: solid model of 26 Dec 2026 (docs/superpowers/specs/2026-12-26-tram-plate.md), scaled to other block places by beam theory.
End plates on a tube are held by rods through the bore: soft = a tenth of the ideal, ASSUMED. v6.1's casting is taken as rigid.
"""
import json, math, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parent)]
import tool_deflection as td                                             # noqa: E402
import v7c_bed as vb                                                     # noqa: E402
OUT, F = HERE / 'v7_plate.json', 200.0
LOW, MID, UP = (527.3, 591.3), (509.3, 609.3), (527.3, 627.3)            # Z blocks at the top of travel: 64 apart; 100, same middle; 100, raised
# name: X roller tube (x0, x1), ends closed, brace behind the Z plate, bottom piece thickness, Z blocks, rail, how much higher the head rides (v7_final.py)
SOLID = {'v7C': ((-83, 88), 0, 0, 6, LOW, (274., 624.)), 'v7C + brace': ((-83, 88), 0, 1, 6, LOW, (274., 624.)),
         'open, 100 up': ((-83, 88), 0, 0, 6, UP, (274., 674.)), 'closed, 100 up': ((-83, 88), 1, 0, 6, UP, (274., 674.)),
         'mix': ((-83, 88), 1, 1, 6, UP, (274., 674.)), 'mix, centred': ((-83, 88), 1, 1, 6, MID, (254., 654.)), 'v7G': ((-85, 85), 1, 0, 3, MID, (254., 654.))}


def solid():
    import v6_z_stiffness as vz
    vz.STICKOUT = 25.0; B, ST = 548.5, vz.STEEL; old = vz.parts, vz.joints, vz.mx.BLOCK
    res = {}
    def go(n, lift=0.):
        for j in ('bonded', 'bolts'):
            m = vz.Model(ST, 15, j, step=14); res.setdefault(n, []).append([[m.tool(d)[a] for a in 'XYZ'] for d in (0 - lift, 110 - lift, 220 - lift)])
            print('%-15s %-7s' % (n, j), ' | '.join(' '.join('%5.1f' % v for v in r) for r in res[n][-1]), flush=True)
    go('v6.1')
    for n, ((x0, x1), closed, brace, tb, blocks, rail, *lift) in SOLID.items():
        vz.BLOCKS_TOP, vz.RAIL_Z = blocks, rail
        vz.mx.BLOCK = [(x + vz.X0, y) for x in ((-63.5, -23.5, 28.5, 68.5) if tb == 6 else (-66, -26, 26, 66)) for y in (590, 643)]
        def parts(mat, t, lid, up=None):
            o = {'Z': ([(-62.5, 62.5, B - t, B) + rail], [], mat), 'Floor': ([(x0, x1, B, 668.5, 460, 540)], [(x0 - 1, x1 + 1, 553.5, 663.5, 465, 535)], ST),
                 'Bracket': ([(-75, 75, B, 648.5, 280 - tb, 280), (-75, 75, B, B + tb, 280, 324)], [], ST)}
            for s, q in ((-1, 'RailL'), (1, 'RailR')):
                o[q] = ([(s * 52 - 7.5, s * 52 + 7.5, B - t - 15, B - t) + rail], [], vz.RAIL)
                if brace: o['Br' + q] = ([tuple(sorted((s * 22, s * 82))) + (B, B + 6, 540, 620), tuple(sorted((s * 22, s * 82))) + (B, 608.5, 540, 546)], [], ST)
            if closed: o['E0'], o['E1'] = ([(x0 - 6, x0, B, 668.5, 460, 540)], [], ST), ([(x1, x1 + 6, B, 668.5, 460, 540)], [], ST)
            return o
        def joints(t, up=None):
            j = [('Z', 'Floor', 1, B, [(x, z) for x in (-32, 32) for z in (477, 501, 525)], 8), ('Z', 'Bracket', 1, B, vz.BRACKET_M6, 8)]
            for s, q in ((-1, 'RailL'), (1, 'RailR')):
                j += [('Z', q, 1, B - t, [(s * 52, z) for z in np.arange(rail[0] + 25, rail[1], 60)], 7.5), ('Z', 'Br' + q, 1, B, [(s * 32, z) for z in (556, 580, 605)], 8),
                      ('Floor', 'Br' + q, 2, 540., [(s * x, 585) for x in (36, 66)], 8)]
            return j + [('Floor', e, 0, x, [(y, z) for y in (554, 663) for z in (465, 535)], 8) for e, x in (('E0', x0), ('E1', x1))]
        vz.parts, vz.joints = parts, joints; go(n, *lift)
    OUT.write_text(json.dumps(res, indent=1))


def sway(b, h, t, L):
    """Open tube pushed sideways, N/mm: soft = its floor and roof bend too, stiff = they do not."""
    k = 24 * td.ES * L * t ** 3 / 12 / (h - t) ** 3; q = (h - t) / (b - t)
    return k * (6 * q + 1) / (6 * q + 4), k


def closed(b, h, t=6): k = 2 * td.G * t * b / h; return k / 10, k
def web(h, t, L): k = td.G * 2 * t * L / h; return k / 3.2, k


def tram(blocks):
    """Bending of the tram plate between clamp rows and block rows, relative to blocks 64 apart."""
    z = np.linspace(480, 660, 7201); r = lambda c: np.clip(z - c, 0, None)
    def s(b): p = b[1] - b[0]; return ((((r(495.3) - r(559.3)) / 64) - (r(b[0] - 13) + r(b[0] + 13) - r(b[1] - 13) - r(b[1] + 13)) / 2 / p) ** 2).sum()
    return s(blocks) / s(LOW)


def bed(kind):
    """(X, Y, Z) um at 200 N, soft and stiff. X is left out for all: the bed is pushed along its tubes."""
    if kind == 'C': b = vb.bed(4.0); return [np.array([0, b[k][1], b[k][0]]) * F for k in ('soft', 'stiff')]
    if kind == 'G':                                                       # 100 tall x 60 wide x 5, 650 long, 230 apart, tool 155 above their middle
        up_, side = vb.tube(60, 100, 5)[1], vb.tube(100, 60, 5)[1]; o = []; keep = vb.SPAN; vb.SPAN = 650.
        for fx in (False, True):
            u, s = vb.centre_deflection(1., up_, up_, fx), vb.centre_deflection(1., side, side, fx); o.append(np.array([0, s / 2 + 2 * u * (155 / 230) ** 2, u / 2]) * 1000 * F)
        vb.SPAN = keep; return o
    return [np.zeros(3)] * 2


A6, S12 = (25.4, 8.0), (12.5, 4.6)                                        # tram plate, soft and stiff, um in Y at 200 N
V = {'v6.1': dict(tram=A6, z=LOW, plate='v6.1', xp=42.5, yy=(549, 634), rx=None, bed=None, zs=1204),
     'v7C': dict(tram=S12, z=LOW, plate='v7C', xp=44.5, yy=(542, 634), rx=sway(80, 80, 4, 165), ry=web(80, 4, 165), bed='C', zs=1204),
     'v7G': dict(tram=S12, z=MID, plate='v7G', xp=46.2, yy=(540, 643), rx=closed(80, 120), ry=web(120, 6, 180), bed='G', zs=1605)}
M = V['v7C']
V['C + closed Y rollers'] = dict(M, rx=closed(80, 80))
V['C + Z blocks 100'] = dict(M, z=UP, plate='open, 100 up')
V['C + brace'] = dict(M, plate='v7C + brace')
V['C + 1605 on Z'] = dict(M, zs=1605)
V['C + bed of G'] = dict(M, bed='G')
V['C + rollers + Z 100'] = dict(M, rx=closed(80, 80), z=UP, plate='open, 100 up')
V['same + X roller closed'] = dict(M, rx=closed(80, 80), z=UP, plate='closed, 100 up')
V['mix: all, bed of C'] = dict(M, rx=closed(80, 80), z=UP, plate='mix')
V['mix: all, bed of G'] = dict(M, rx=closed(80, 80), z=UP, plate='mix', bed='G')
V['mix, blocks centred, bed C'] = dict(M, rx=closed(80, 80), z=MID, plate='mix, centred')
V['mix, blocks centred, bed G'] = dict(M, rx=closed(80, 80), z=MID, plate='mix, centred', bed='G')


XLONG = 0       # X screw longer between nut and fixed bearing than with the motor in line; v7_joints.py sets it for the folded motor


def move(v, soft, i, plates):
    """{part: um in X, Y, Z at 200 N} at the tool tip."""
    down = (0., 110., 220.)[i]; drop = down - v.get('lift', 0); tip, tool, (spin, head, _, gan) = td.chain(soft, i, lift=v.get('lift', 0)); a = 0 if soft else 1; pick = lambda p, q: p if soft else q
    z1, z2 = v['z']; m4, h15, h20 = td.bolt(4, 8.78, 8, soft), pick(196e3, 365e3), pick(232e3, 460e3); X, Y, Z = td.X, td.Y, td.Z
    tb = td.Set([((x, 505.5, z - drop), d, [('tram plate to blocks', m4 * (1 if d is Y else .4))]) for x in (-65, -39, 39, 65) for z in (z1 - 13, z1 + 13, z2 - 13, z2 + 13) for d in (X, Y, Z)])
    tr = td.comp((0, 499.5, 527.3 - drop), (0, 0, 0), (v['tram'][a] * tram(v['z']) * 1e-3 / F / (527.3 - drop - tip) ** 2, 0, 0))
    root, nut, brg = (12.8, pick(157e3, 628e3), pick(48e3, 104e3)) if v['zs'] == 1605 else (9.9, pick(86e3, 255e3), pick(44e3, 94e3))
    zb = td.Set([((x, 517., z - drop), d, [('Z blocks', h15)]) for x in (-52, 52) for z in (z1, z2) for d in (X, Y)]
                + [((0, 516.2, 560 - down), Z, [('Z screw, nut, bearing', td.ES * math.pi * root ** 2 / 4 / (34 + down)), ('Z screw, nut, bearing', nut), ('Z screw, nut, bearing', brg)])])
    P, piv, arm = [q * 1e-3 / F for q in plates[v['plate']][1 if soft else 0][i]], (z1 + z2) / 2 - drop, 541 - td.AX; d2 = (piv - tip) ** 2
    pl = td.comp((0, 541, piv), (0, 0, max(P[2] - P[1] / d2 * arm ** 2, 0)), (P[1] / d2, P[0] / d2, 0))
    xs = [('X screw, nut, bearing', td.ES * math.pi * 12.8 ** 2 / 4 / pick(520 + XLONG, 271 + XLONG)), ('X screw, nut, bearing', pick(157e3, 628e3)), ('X screw, nut, bearing', pick(48e3, 104e3))]
    xb = td.Set([((x, td.BY, z), d, [('X blocks', h20)]) for x in (-v['xp'], v['xp']) for z in (292.5, 447.5) for d in (Y, Z)] + [((70, td.BY, 485), X, xs)])
    ys = [('Y screws, nuts, bearings', td.ES * math.pi * 12.8 ** 2 / 4 / pick(565, 340)), ('Y screws, nuts, bearings', pick(157e3, 628e3)), ('Y screws, nuts, bearings', pick(48e3, 104e3))]
    yb = td.Set([((x, y, 217.5), d, [('Y blocks', h20)]) for x in (-365, 365) for y in v['yy'] for d in (X, Z)] + [((x, 580, 255), Y, ys) for x in (-365, 365)])
    box = gan[2][1] if v['rx'] is None else td.comp((0, td.BY, td.BZ), (1 / 2 / v['rx'][a], 1 / 2 / v['ry'][a], 0), (0, 0, 0))
    lay = tool + spin + [head[0], ('', tb), ('tram plate', tr), ('', zb), ('Z plate and X roller', pl), ('', xb), gan[0], ('beam joints (ASSUMED)', gan[1][1]), ('Y rollers', box), ('', yb), gan[4]]
    out = {'bed': np.array(bed(v['bed'])[a], float)}
    for k, e in enumerate((X, Y, Z)):
        w = np.hstack([e, np.cross([0, td.AX, tip], e)])
        for n, c in lay:
            for q, u in (c.parts(w).items() if isinstance(c, td.Set) else [(n, w @ c @ w)]): out.setdefault(q, np.zeros(3))[k] += u * 1000 * F
    return out


def main():
    plates = json.loads(OUT.read_text()); base = td.static(True, 1); chk = sum(v for k, v in base.items() if 'tram plate b' not in k) * F
    mine = move(V['v6.1'], True, 1, plates); print('check, v6.1 middle, soft, without tram bending: here %s, tool_deflection.py %s' % (sum(v for k, v in mine.items() if k != 'tram plate').round(1), chk.round(1)))
    print('\nMovement at the tool, um at 200 N, without the cutter itself. Range = stiffest to softest over the three heights; mean = all six cases\n%-26s %-22s %-22s %-22s %s' % ('', 'X', 'Y', 'Z', 'mean of X and Y, against v7C'))
    T = {}
    for n, v in V.items():
        c = np.array([sum(u for k, u in move(v, s, i, plates).items() if not k.startswith('tool,')) for s in (True, False) for i in range(3)]); T[n] = c.mean(0)[:2].mean()
        print('%-27s' % n, ' '.join('%5.1f to %5.1f (%5.1f)' % (c[:, k].min(), c[:, k].max(), c[:, k].mean()) for k in range(3)), ' %5.1f' % T[n], '%+4.0f %%' % (100 * (T[n] / T.get('v7C', T[n]) - 1)))
    print('\nWhere it comes from, um at 200 N, mean of six cases, X / Y / Z')
    names = ('v6.1', 'v7C', 'v7G', 'mix, blocks centred, bed C'); D = [[move(V[n], s, i, plates) for s in (True, False) for i in range(3)] for n in names]
    print('%-32s' % '', ' '.join('%-20s' % n[:20] for n in names))
    for k in D[0][0]: print('%-32s' % k, ' '.join('%5.1f /%5.1f /%5.1f ' % tuple(np.mean([c[k] for c in d], 0)) for d in D))


if __name__ == '__main__': solid() if 'solid' in sys.argv else main()
