"""V6 Z plate and X roller stiffness (A5, A6): how far the tool moves at 200 N.

Solid model (8-node bricks with incompatible modes) of the Z plate, its two HGR15 rails, the
5-plate Mod X-Roller and the 3 mm lower bracket, each with its own nodes. Sizes are read from
Type_0_v6 (docs/v6-night-check-2026-12-14.md, 14 Dec 2026) and cad/v6/mod_x_roller.py.
Joints are bounded two ways: "bolts" ties parts only at patches round the screws and fixes the
blocks at their screws; "bonded" ties every touching face. The real machine is between the two.
Rigid here: Z blocks, tram plate, clamp, spindle, X rails, beam. Holes are left out.
X = Fusion X + 235. Run: python tools/v6_z_stiffness.py [mesh]          plates as they are
                         python tools/v6_z_stiffness.py [mesh] --up    Z plate held higher up
(needs numpy, scipy; a few minutes)
"""
import os
import sys
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'cad', 'v6'))
import mod_x_roller as mx                                            # noqa: E402
from z_plate_stiffness import grid                                   # noqa: E402

FORCE = 200.0                      # N at the tool, as docs/beam-assessment.md
X0 = -235.0
BACK = 548.5                       # plate back face = roller front face; thicker plates grow forward
NUT_TOP, TRAVEL = 381.8, 220.0     # ER nut face at the top of travel; blocks then end 2 below the rail end
BLOCKS_TOP = (527.3, 591.3)        # Z block centres at the top of travel
BLOCK_LEN, RAIL_X, RAIL_Z = 56.0, 52.0, (274.0, 624.0)
STICKOUT = 50.0                    # tool tip below the nut face (assumed, as tools/z_plate_stiffness.py)
ARM = 95.0 - 7.5                   # spindle axis to rail middle; does not change with plate thickness
BRACKET_M6 = [(-32, 286.5), (0, 286.5), (32, 286.5), (-32, 310.5), (32, 310.5)]
ALU, STEEL, SS = (68.9e3, 0.33), (205e3, 0.30), (193e3, 0.29)
# Taller support (14 Dec 2026): the roller's front wall goes up to the plate top, with a window for
# the Z sensor (its mount is X +-19.5, Z 575.8 to 590.2). New screws miss the rails (+-52), the nut
# block (+-25) and the motor mount foot; the top four are the mount's own M6, made longer.
WINDOW = (-22, 22, 572, 594)
UP_M6 = [(-32, 549), (32, 549), (-32, 573), (32, 573), (-23, 605), (23, 605), (-23, 618), (23, 618)]
UP_END_M4 = (560, 605)             # extra raised-end to wall screws, Y 553.5
RAIL = (0.75 * 205e3, 0.30)        # 25 % off a solid bar for grooves and holes (estimate)


def brick(a, b, c, E, nu):
    G = E / (2 * (1 + nu))
    L = E * nu / ((1 + nu) * (1 - 2 * nu))
    D = np.zeros((6, 6))
    D[:3, :3] = L
    D[range(3), range(3)] += 2 * G
    D[range(3, 6), range(3, 6)] = G
    s = np.array([[x, y, z] for z in (-1, 1) for y in (-1, 1) for x in (-1, 1)], float)
    h = np.array([a, b, c]) / 2
    K = np.zeros((33, 33))
    for p in np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]) / np.sqrt(3):
        t = 1 + s * p
        d = np.array([s[:, 0] * t[:, 1] * t[:, 2], s[:, 1] * t[:, 0] * t[:, 2], s[:, 2] * t[:, 0] * t[:, 1]]) / 8
        d = np.hstack([d, -2 * np.diag(p)]) / h[:, None]
        B = np.zeros((6, 33))
        for n in range(11):
            x, y, z = d[:, n]
            B[:, 3 * n:3 * n + 3] = [[x, 0, 0], [0, y, 0], [0, 0, z], [y, x, 0], [0, z, y], [z, 0, x]]
        K += B.T @ D @ B * h.prod()
    return K[:24, :24] - K[:24, 24:] @ np.linalg.solve(K[24:, 24:], K[24:, :24])


def parts(mat, t, lid, up=None):
    """name -> (boxes added, boxes cut, material)"""
    sh = lambda b: (b[0] - X0, b[1] - X0) + tuple(b[2:])
    out = {'Z': ([(-62.5, 62.5, BACK - t, BACK, 274, 624)], [], mat),
           'Bracket': ([(-75, 75, BACK, BACK + 3, 277, 324), (-75, 75, BACK, 673.5, 277, 280)], [], SS)}
    for s, n in ((-1, 'RailL'), (1, 'RailR')):
        out[n] = ([(s * RAIL_X - 7.5, s * RAIL_X + 7.5, BACK - t - 15, BACK - t) + RAIL_Z], [], RAIL)
    for n, p in mx.PLATES.items():
        out[n] = ([sh(p['box'])], [sh(c['box']) for c in p['cuts']], ALU)
    if up:                         # dict(wall=top Z, ends=depth in Y of the raised ends, screws=bool)
        add, cut, m = out['Front_Wall']
        b = add[0]
        x0, x1, z0, z1 = WINDOW
        out['Front_Wall'] = ([b[:5] + (up['wall'],)], cut + [(x0, x1, b[2], b[3], z0, z1)], m)
        for n in ('End_Minus_X', 'End_Plus_X') if up.get('ends') else ():
            b = out[n][0][0]
            out[n][0].append(b[:2] + (b[2], b[2] + up['ends'], 540.0, up['wall']))
    if lid:                        # sixth plate, 10 thick, on top of the box, closing it
        out['Lid'] = ([(-82.5, 82.5, 548.5, 676.5, 540, 550)], [], ALU)
    return out


def joints(t, up=None):
    """(part, part, plane axis, plane value, screw centres in the other two axes, half patch)"""
    f, back = BACK - t, 671.5
    more = UP_M6 if up and up.get('screws') else []
    ends = UP_END_M4 if up and up.get('ends') else ()
    j = [('Z', 'Front_Wall', 1, BACK, [(x - X0, z) for x, z in mx.ZPLATE] + more, 8),
         ('Z', 'Bracket', 1, BACK, BRACKET_M6, 8),
         ('Front_Wall', 'Floor', 1, 558.5, [], 0), ('Front_Wall', 'Floor', 2, 465.0, [], 0),
         ('Back_Wall', 'Floor', 1, 666.5, [(x - X0, 467.5) for x in mx.BACK_M4], 5)]
    rail = [299 + 60 * i for i in range(6)]
    j += [('Z', n, 1, f, [(s * RAIL_X, z) for z in rail], 7.5) for s, n in ((-1, 'RailL'), (1, 'RailR'))]
    for n, x in (('End_Minus_X', -72.5), ('End_Plus_X', 72.5)):
        j += [(n, 'Front_Wall', 0, x, [(553.5, z) for z in (490, 525) + tuple(ends)], 5),
              (n, 'Back_Wall', 0, x, [(back, z) for z in (490, 525)], 5),
              (n, 'Floor', 0, x, [(y, 467.5) for y in mx.END_Y_M5], 7.5)]
    return j + [('Lid', n, 2, 540.0, 'all', 0) for n in ('Front_Wall', 'Back_Wall', 'End_Minus_X', 'End_Plus_X')]


class Model:
    def __init__(self, mat, t, joint, kblock=None, lid=False, step=9.0, up=None):
        P = parts(mat, t, lid, up)
        J = joints(t, up)
        keys = [set(), set(), set()]
        for add, cut, _ in P.values():
            for b in add + cut:
                for k in range(3):
                    keys[k] |= {b[2 * k], b[2 * k + 1]}
        for _, _, ax, _, cs, h in J:
            o = [k for k in range(3) if k != ax]
            for c in ([] if cs == 'all' else cs):
                for q, k in enumerate(o):
                    keys[k] |= {c[q] - h, c[q] + h}
        for x, y in mx.BLOCK:
            keys[0] |= {x - X0 - 7, x - X0 + 7}
            keys[1] |= {y - 7, y + 7}
        for z in self.zs(0) + self.zs(TRAVEL / 2) + self.zs(TRAVEL):
            keys[2] |= {z - BLOCK_LEN / 2, z + BLOCK_LEN / 2}
        # drop lines closer than 0.9 to a part face: they only make slivers
        self.g = [self.lines(k, step) for k in keys]
        ids, R, C, V, cache = {}, [], [], [], {}
        mids = [(g[1:] + g[:-1]) / 2 for g in self.g]
        for n, (add, cut, (E, nu)) in P.items():
            for b in add:
                for i, j, k in np.ndindex(*map(len, mids)):
                    m = (mids[0][i], mids[1][j], mids[2][k])
                    if not self.inside(m, b) or any(self.inside(m, c) for c in cut):
                        continue
                    if b is not add[0] and any(self.inside(m, c) for c in add[:1]):
                        continue
                    d = tuple(round(float(self.g[q][w + 1] - self.g[q][w]), 6) for q, w in enumerate((i, j, k)))
                    ke = cache.get((d, E, nu))
                    if ke is None:
                        ke = cache[(d, E, nu)] = brick(*d, E, nu)
                    nn = [ids.setdefault((n, i + a, j + e, k + c), len(ids))
                          for c in (0, 1) for e in (0, 1) for a in (0, 1)]
                    dof = np.array([[3 * q, 3 * q + 1, 3 * q + 2] for q in nn]).ravel()
                    R.append(np.repeat(dof, 24)), C.append(np.tile(dof, 24)), V.append(ke.ravel())
        self.ids, self.t = ids, t
        self.xyz = np.zeros((len(ids), 3))
        self.part = np.empty(len(ids), object)
        for (n, i, j, k), q in ids.items():
            self.xyz[q], self.part[q] = (self.g[0][i], self.g[1][j], self.g[2][k]), n
        root = np.arange(len(ids))
        self.ties = {}
        for a, b, ax, val, cs, h in J:
            if a not in P or b not in P:
                continue
            o = [k for k in range(3) if k != ax]
            gi = int(np.argmin(abs(self.g[ax] - val)))
            cnt = 0
            for key, q in list(ids.items()):
                if key[0] != a or key[1 + ax] != gi or (b,) + key[1:] not in ids:
                    continue
                p = self.xyz[q][o]
                if joint == 'bonded' or cs == 'all' or any(abs(p[0] - c[0]) <= h + .01 and abs(p[1] - c[1]) <= h + .01 for c in cs):
                    ra, rb = self.find(root, q), self.find(root, ids[(b,) + key[1:]])
                    root[rb] = ra
                    cnt += 1
            self.ties[(a, b, ax)] = cnt
        self.root = np.array([self.find(root, q) for q in range(len(ids))])
        mp = (3 * self.root[:, None] + np.arange(3)).ravel()
        N = 3 * len(ids)
        K = sp.csr_matrix((np.concatenate(V), (mp[np.concatenate(R)], mp[np.concatenate(C)])), shape=(N, N))
        # X blocks: upper under the roller floor (Z 460), lower over the bracket (Z 280)
        held, spring = set(), np.zeros(N)
        self.held_n = 0
        for part, z in (('Floor', 460.0), ('Bracket', 280.0)):
            for s in (-1, 1):
                sel = []
                for q in np.where((self.part == part) & (abs(self.xyz[:, 2] - z) < .01))[0]:
                    x, y = self.xyz[q, :2]
                    foot = 3.1 <= s * x <= 81.9 and 585 <= y <= 648
                    near = any(abs(x - bx + X0) <= 7.01 and abs(y - by) <= 7.01 for bx, by in mx.BLOCK)
                    if foot and (joint == 'bonded' or near):
                        sel.append(self.root[q])
                sel = sorted(set(sel))
                assert sel, (part, s)
                self.held_n += len(sel)
                for m in sel:
                    if kblock:     # X blocks slide along X, but the screw holds X: X stays rigid
                        held.add(3 * m)
                        spring[3 * m + 1] += kblock / len(sel)
                        spring[3 * m + 2] += kblock / len(sel)
                    else:
                        held |= {3 * m, 3 * m + 1, 3 * m + 2}
        K = K + sp.diags(spring)
        used = {3 * r + k for r in set(self.root) for k in range(3)}
        self.free = np.array(sorted(used - held))
        self.N, self.mp = N, mp
        self.lu = spl.splu(K[self.free][:, self.free].tocsc(), permc_spec='MMD_AT_PLUS_A',
                           options=dict(SymmetricMode=True), diag_pivot_thresh=0.0)

    @staticmethod
    def zs(drop):
        return [z - drop for z in BLOCKS_TOP]

    @staticmethod
    def lines(keys, step):
        ks = sorted(keys)
        out = [ks[0]]
        for k in ks[1:]:
            if k - out[-1] > 1e-6:
                out.append(k)
        return grid(out[0], out[-1], out, step)

    @staticmethod
    def inside(m, b):
        return all(b[2 * k] < m[k] < b[2 * k + 1] for k in range(3))

    @staticmethod
    def find(root, q):
        while root[q] != q:
            q = root[q]
        return q

    def tool(self, drop):
        """Tool movement in um at FORCE along X, Y, Z (virtual work through the Z blocks)."""
        zl, zu = self.zs(drop)
        p, d = zu - zl, zl - (NUT_TOP - drop - STICKOUT)
        lo, up, m = (1 + d / p) / 2, -d / p / 2, ARM / RAIL_X / 4
        cases = {'X': {(s, z): (f, s * m, 0) for s in (-1, 1) for z, f in ((zl, lo), (zu, up))},
                 'Y': {(s, z): (0, f, 0) for s in (-1, 1) for z, f in ((zl, lo), (zu, up))},
                 'Z': {(s, z): (0, f, 0) for s in (-1, 1) for z, f in ((zl, ARM / p / 2), (zu, -ARM / p / 2))}}
        out = {}
        for name, loads in cases.items():
            f = np.zeros(self.N)
            for (s, z), v in loads.items():
                sel = np.where((self.part == ('RailL' if s < 0 else 'RailR'))
                               & (abs(self.xyz[:, 2] - z) <= BLOCK_LEN / 2 + .01))[0]
                for k in range(3):
                    np.add.at(f, self.mp[3 * sel + k], v[k] * FORCE / len(sel))
            if name == 'Z':        # the screw's push goes into the mount on the plate face
                sel = np.where((self.part == 'Z') & (abs(self.xyz[:, 1] - (BACK - self.t)) < .01)
                               & (self.xyz[:, 2] >= 600) & (abs(self.xyz[:, 0]) <= 30))[0]
                np.add.at(f, self.mp[3 * sel + 2], FORCE / len(sel))
            u = self.lu.solve(f[self.free])
            out[name] = float(u @ f[self.free]) / FORCE * 1000
        return out


def check_brick():
    """Cantilever 100 x 10 x 12, 10 bricks, nu 0: model against beam theory with shear."""
    n, L, b, h, E = 10, 100.0, 10.0, 12.0, 70e3
    ke = brick(b, L / n, h, E, 0.0)
    K = np.zeros((12 * (n + 1),) * 2)
    for e in range(n):
        nn = [4 * (e + y) + x + 2 * z for z in (0, 1) for y in (0, 1) for x in (0, 1)]
        d = np.array([[3 * q + k for k in range(3)] for q in nn]).ravel()
        K[np.ix_(d, d)] += ke
    f = np.zeros(len(K))
    f[[12 * n + 3 * q + 2 for q in range(4)]] = 25.0
    u = np.linalg.solve(K[12:, 12:], f[12:])
    return u[-1], 100 * L**3 / (3 * E * b * h**3 / 12) + 100 * L / (5 / 6 * E / 2 * b * h)


if __name__ == '__main__':
    fe, hand = check_brick()
    print('Brick check: model %.4f mm, hand %.4f mm (%+.1f %%)' % (fe, hand, 100 * (fe / hand - 1)))
    num = [a for a in sys.argv[1:] if not a.startswith('-')]
    step = float(num[0]) if num else 9.0
    fmt = lambda r: ' '.join('%5.1f' % r[a] for a in 'XYZ')
    print('um at the tool, %g N, X Y Z at top | middle | bottom of travel' % FORCE)
    if '--up' in sys.argv:
        wall = dict(wall=624.0, screws=True)
        for mn, mat, t in (('6061', ALU, 12), ('6061', ALU, 15), ('6061', ALU, 20), ('steel', STEEL, 12), ('steel', STEEL, 15)):
            for name, up in (('as it is', None), ('wall, no new screws', dict(wall=624.0)), ('wall + 8 screws', wall),
                             ('+ ends 60 deep', dict(wall, ends=60.0)), ('+ ends full depth', dict(wall, ends=128.0))):
                for joint in ('bonded', 'bolts'):
                    m = Model(mat, t, joint, step=step, up=up)
                    print('%-7s %s x %d %-20s %s' % (joint, mn, t, name, ' | '.join(
                        fmt(m.tool(d)) for d in (0, TRAVEL / 2, TRAVEL))), flush=True)
        sys.exit()
    opts = [('6061 x 12', ALU, 12), ('6061 x 15', ALU, 15), ('6061 x 20', ALU, 20), ('steel x 12', STEEL, 12),
            ('rigid plate', (1e9, 0.3), 12)]
    for joint in ('bolts', 'bonded'):
        for name, mat, t in opts:
            m = Model(mat, t, joint, step=step)
            print('%-7s %-12s %s' % (joint, name, ' | '.join(fmt(m.tool(d)) for d in (0, TRAVEL / 2, TRAVEL))), flush=True)
        m = Model(ALU, 12, joint, lid=True, step=step)
        print('%-7s %-12s %s' % (joint, '12 + lid', ' | '.join(fmt(m.tool(d)) for d in (0, TRAVEL / 2, TRAVEL))), flush=True)
    print('ties', m.ties, 'nodes', len(m.ids))
