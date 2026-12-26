"""Tram plate (BOM M12) as a bending plate: how far it lets the tool tip move, by thickness.

    python -X utf8 tools/twin/tram_plate.py

Mindlin plate, four-corner MITC4 elements. mm, N. x across, z up from the plate's lower left corner; world X = x - 72.5,
Z = z + 487.3 at the top of travel. w = movement along Y (+ is towards the beam). Clamp body and Z blocks are rigid; screws are springs.
Note with sources: docs/superpowers/specs/2026-12-26-tram-plate.md. ASSUMED = no source.
"""
import math, os, sys
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu as _splu
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tool_deflection as td                                             # noqa: E402

splu = lambda K: _splu(K, permc_spec='MMD_AT_PLUS_A', diag_pivot_thresh=0.0, options=dict(SymmetricMode=True))

# ---- shape: cad/v6/jlc-step/mill-6061/M12_2Z_Tram_Plate_145x125x12_6061.step (its volume, 175.1 cm3, is checked below)
W, H = 145.0, 125.0
NOTCH = (41.5, 103.5, 91.0, 125.0)          # open slot at the top, right through
POCKET, PDEEP = (41.5, 103.5, 53.0, 91.0), 3.0      # pocket in the back (ball nut), 3 deep
M4 = [(x, z) for x in (7.5, 33.5, 111.5, 137.5) for z in (27, 53, 91, 117)]     # to the blocks: 4.5 hole, 8 counterbore, 7.5 left
M6 = [(x, z) for x in (10, 135) for z in (8, 72)]   # clamp screws, tapped, 5.036 hole
TAPS = M6 + [(7.5, 104), (33.5, 104), (111.5, 104), (137.5, 104), (72.5, 40)]
M5 = [(x, z) for x in (55, 90) for z in (60, 84)]   # nut block: 5.5 hole, 9 counterbore 5.25 deep
LAND = 7.5                                  # metal left under the M4 heads: kept, so a thicker plate gets a deeper counterbore
FOOT = (0.0, 145.0, 0.5, 79.5)              # clamp foot, Z 487.8 to 566.8 as modelled (tool_deflection.py line 90)
BLOCK = [(cx - 17, cx + 17, cz - 19.7, cz + 19.7) for cx in (20.5, 124.5) for cz in (40, 104)]  # HGH15CA steel body 34 x 39.4 (HIWIN table 3.6)
ZC, TIP = 40.0, 381.8 - 25.0 - 487.3        # clamp middle; tool tip 25 below the nut, in plate z
LEVER = 493.5 - 438.47                      # clamp face to spindle axis (D-457)


def smear(x, z, t):
    """Thickness at points; 0 = no metal."""
    T = np.full(x.shape, float(t)); ins = lambda b: (x > b[0]) & (x < b[1]) & (z > b[2]) & (z < b[3])
    T[ins(POCKET)] -= PDEEP
    def hole(c, r, left):
        m = (x - c[0]) ** 2 + (z - c[1]) ** 2 < r * r; T[m] = np.minimum(T[m], left)
    for c in M4: hole(c, 4, LAND); hole(c, 2.25, 0)
    for c in M5: hole(c, 4.5, max(t - PDEEP - 5.25, 0)); hole(c, 2.75, 0)
    for c in TAPS: hole(c, 2.518, 0)
    T[ins(NOTCH)] = 0
    return T


class Plate:
    def __init__(s, xs, zs, E, nu, thick):
        s.xs, s.zs = xs, zs; nx, nz = len(xs), len(zs); s.nx = nx
        i, j = [a.ravel() for a in np.meshgrid(np.arange(nx - 1), np.arange(nz - 1), indexing='ij')]
        a, b = np.diff(xs)[i] / 2, np.diff(zs)[j] / 2
        q = (np.arange(12) + .5) / 12
        px = xs[i][:, None, None] + 2 * a[:, None, None] * q[None, :, None]; pz = zs[j][:, None, None] + 2 * b[:, None, None] * q[None, None, :]
        T = thick(*np.broadcast_arrays(px, pz)); s.vol = (T.mean((1, 2)) * 4 * a * b).sum()
        t3, t1 = (T ** 3).mean((1, 2)), T.mean((1, 2))
        ok = t1 > .02 * t1.max(); i, j, a, b, t3, t1 = [v[ok] for v in (i, j, a, b, t3, t1)]
        n = np.stack([i + nx * j, i + 1 + nx * j, i + 1 + nx * (j + 1), i + nx * (j + 1)], 1)
        dof = (3 * n[:, :, None] + np.arange(3)).reshape(len(n), 12)
        Db = E / 12 / (1 - nu ** 2) * np.array([[1, nu, 0], [nu, 1, 0], [0, 0, (1 - nu) / 2]]); Gs = 5 / 6 * E / 2 / (1 + nu)
        sx, sz = np.array([-1, 1, 1, -1.]), np.array([-1, -1, 1, 1.]); K = np.zeros((len(n), 12, 12)); g = 1 / math.sqrt(3)
        def shx(e):                                                     # w,x + bx on the element's middle line at height e
            B = np.zeros((len(n), 12)); N = (1 + sz * e) / 4
            B[:, 0::3] = sx * N / a[:, None]; B[:, 1::3] = N; return B
        def shz(e):
            B = np.zeros((len(n), 12)); N = (1 + sx * e) / 4
            B[:, 0::3] = sz * N / b[:, None]; B[:, 2::3] = N; return B
        for r in (-g, g):
            for u in (-g, g):
                Nx, Nz = sx * (1 + sz * u) / 4 / a[:, None], sz * (1 + sx * r) / 4 / b[:, None]
                B = np.zeros((len(n), 3, 12)); B[:, 0, 1::3] = Nx; B[:, 1, 2::3] = Nz; B[:, 2, 1::3] = Nz; B[:, 2, 2::3] = Nx
                S = np.stack([(1 - u) / 2 * shx(-1) + (1 + u) / 2 * shx(1), (1 - r) / 2 * shz(-1) + (1 + r) / 2 * shz(1)], 1)
                K += (np.einsum('eki,kl,elj->eij', B, Db, B) * t3[:, None, None] + Gs * np.einsum('eki,ekj->eij', S, S) * t1[:, None, None]) * (a * b)[:, None, None]
        s.N = 3 * nx * nz
        s.K = sp.csr_matrix((K.ravel(), (np.repeat(dof, 12, 1).ravel(), np.tile(dof, (1, 12)).ravel())), (s.N, s.N))
        s.used = np.unique(dof); s.area = np.bincount(n.ravel(), np.repeat(a * b, 4), nx * nz)
        s.X, s.Z = np.tile(xs, nz), np.repeat(zs, nx)

    def at(s, x, z):
        """Row that reads w at a point."""
        i = min(max(np.searchsorted(s.xs, x) - 1, 0), s.nx - 2); j = min(max(np.searchsorted(s.zs, z) - 1, 0), len(s.zs) - 2)
        p, q = (x - s.xs[i]) / (s.xs[i + 1] - s.xs[i]), (z - s.zs[j]) / (s.zs[j + 1] - s.zs[j])
        return [(3 * (i + di + s.nx * (j + dj)), (p if di else 1 - p) * (q if dj else 1 - q)) for di in (0, 1) for dj in (0, 1)]


def lines(h):
    """Mesh lines on every edge and screw centre, at most h apart."""
    def fill(k):
        k = sorted(set(k)); return np.unique(np.concatenate([np.linspace(p, q, max(1, math.ceil((q - p) / h - 1e-9)) + 1) for p, q in zip(k, k[1:])]).round(9))
    return fill([0, 7.5, 20.5, 33.5, 41.5, 55, 72.5, 90, 103.5, 111.5, 124.5, 137.5, W]), fill([0, 8, 27, 40, 53, 72, 79.5, 91, 104, 117, H])


def disc(c, r0, r1):
    k = [(r, f) for r in np.linspace(r0, r1, 4) for f in np.arange(16) * math.pi / 8]
    return [(c[0] + r * math.cos(f), c[1] + r * math.sin(f), r) for r, f in k]


def solve(t, E, nu, held, foot, h=2.5, tip=TIP, lever=LEVER, footz=None):
    """um at the tip for 1 N: (push +Y, pull -Y, X). held: 'screws' or 'contact'; foot: 'four' or 'flat'."""
    P = Plate(*lines(h), E, nu, lambda x, z: smear(x, z, t)); n = P.N + 3                       # + clamp: w, dw/dz, dw/dx
    rows, soft = [], held == 'screws'
    rig = lambda x, z: [(P.N, -1), (P.N + 1, -(z - ZC)), (P.N + 2, -(x - W / 2))]
    def spring(c, k, r0, r1, clamp):
        d = disc(c, r0, r1); s = sum(q[2] for q in d)
        for x, z, r in d:
            if 0 <= x <= W and 0 <= z <= H: rows.append((P.at(x, z) + (rig(x, z) if clamp else []), k * r / s))
    # screw stiffness: tool_deflection.py bolt(), soft = screw alone, stiff = with the clamped cone; ring = head, or 30 degree cone
    for c in M4: spring(c, td.bolt(4, 8.78, LAND, soft), 2.25, 3.5 if soft else 3.5 + LAND * .577, False)
    for c in M6: spring(c, td.bolt(6, 20.1, 13, foot == 'four'), 2.52, 5.0 if foot == 'four' else 5 + 13 * .577, True)
    def add(rw):
        R, C, V = [], [], []
        for m, (it, k) in enumerate(rw):
            for c, v in it: R.append(m); C.append(c); V.append(v * math.sqrt(k))
        B = sp.csr_matrix((V, (R, C)), (len(rw), n)); return B.T @ B
    K0 = sp.block_diag([P.K, sp.csr_matrix((3, 3))]).tocsr() + add(rows)
    # touching faces: push only; E/t of the plate per mm2 (ASSUMED)
    kc, pads = E / t, []
    ins = lambda b: np.where((P.X >= b[0]) & (P.X <= b[1]) & (P.Z >= b[2]) & (P.Z <= b[3]) & (P.area > 0))[0]
    if not soft:
        for b in BLOCK: pads += [([(3 * q, 1)], kc * P.area[q], 1) for q in ins(b)]
    if foot == 'flat':
        pads += [([(3 * q, 1)] + rig(P.X[q], P.Z[q]), kc * P.area[q], -1) for q in ins(footz or FOOT)]
    use, out = np.append(P.used, [P.N, P.N + 1, P.N + 2]), []
    for load in ((1, tip - ZC, 0), (-1, ZC - tip, 0), (0, 0, lever + t / 2)):
        f = np.zeros(n); f[-3:] = load; on = np.ones(len(pads), bool)
        for _ in range(40):
            K = K0 + add([(p[0], p[1]) for p, o in zip(pads, on) if o]) if on.any() else K0
            u = np.zeros(n); u[use] = splu(K[use][:, use].tocsc()).solve(f[use])
            new = np.array([p[2] * sum(u[c] * v for c, v in p[0]) > 0 for p in pads], bool)
            if (new == on).all(): break
            on = new
        else: print('  contact did not settle:', t, held, foot, int((new != on).sum()), 'points left')
        out.append(1e3 * f @ u)
    return np.array(out), P.vol


def validate():
    print('1. CHECKS\nSquare plate 100 x 100 x 1, even load, movement in the middle (E 70000, nu 0.3)')
    E, nu, a, q = 7e4, .3, 100., 1e-3; D = E / 12 / (1 - nu ** 2)
    odd = np.arange(1, 200, 2); m, k = np.meshgrid(odd, odd)
    navier = 16 * q / math.pi ** 6 / D * (np.sin(m * math.pi / 2) * np.sin(k * math.pi / 2) / (m * k * (m ** 2 + k ** 2) ** 2)).sum() * a ** 4
    for name, ref in (('edges resting (Navier series)', navier), ('edges clamped (Timoshenko 0.00126 q a4/D)', .00126 * q * a ** 4 / D)):
        for ne in (10, 20, 40):
            g = np.linspace(0, a, ne + 1); P = Plate(g, g, E, nu, lambda x, z: np.ones(x.shape))
            e = np.where((P.X == 0) | (P.X == a) | (P.Z == 0) | (P.Z == a))[0]; fix = [3 * e]
            if 'clamped' in name: fix += [3 * e + 1, 3 * e + 2]
            else:                                                       # hard support: no turn along the edge
                fix += [3 * np.where((P.Z == 0) | (P.Z == a))[0] + 1, 3 * np.where((P.X == 0) | (P.X == a))[0] + 2]
            fr = np.setdiff1d(np.arange(P.N), np.concatenate(fix)); f = np.zeros(P.N); f[0::3] = q * P.area
            u = np.zeros(P.N); u[fr] = splu(P.K[fr][:, fr].tocsc()).solve(f[fr]); w = u[0::3].max()
            print(f'  {name:43} {ne:3} x {ne:<3} {w:.5f} mm, formula {ref:.5f}, error {100 * (w / ref - 1):+.2f} %')
    L, b, t = 100., 20., 5.
    P = Plate(np.linspace(0, L, 41), np.linspace(0, b, 9), E, 0, lambda x, z: np.full(x.shape, t)); fr = np.where(np.repeat(P.X, 3) > 0)[0]
    e = P.X == L; f = np.zeros(P.N); f[0::3][e] = P.area[e] / P.area[e].sum(); u = np.zeros(P.N); u[fr] = splu(P.K[fr][:, fr].tocsc()).solve(f[fr])
    I = b * t ** 3 / 12; ref = L ** 3 / 3 / E / I + L / (5 / 6 * E / 2 * b * t); w = u[0::3][e].mean()
    print(f'  Strip 100 x 20 x 5 held at one end, 1 N: {w:.6f} mm, beam formula with shear {ref:.6f}, error {100 * (w / ref - 1):+.2f} %')


def old(soft):
    """Script tool_deflection.py: total and its tram plate part, um/N in X and Y, mean and range over the 3 heights."""
    tot, tr = [], []
    for i in range(3):
        tip, tool, groups = td.chain(soft, i)
        w = [np.hstack([d, np.cross((0, td.AX, tip), d)]) for d in (td.X, td.Y)]
        ls = tool + [l for g in groups for l in g]; val = lambda c: np.array([v @ (c.C if isinstance(c, td.Set) else c) @ v for v in w]) * 1e3
        tot.append(sum(val(c) for _, c in ls)); tr.append(sum(val(c) for n, c in ls if n == 'tram plate bending'))
    return np.array(tot), np.array(tr)


if __name__ == '__main__':
    validate()
    AL, ST = (td.EA, .33), (td.ES, .29); CASES = [(a, b) for a in ('screws', 'contact') for b in ('four', 'flat')]
    print('\n2. REAL PLATE: volume', round(solve(12, *AL, 'screws', 'four')[1] / 1e3, 1), 'cm3; STEP 175.1')
    print('Mesh study, 12 mm 6061, um at 200 N (+Y, -Y, X), plate and its screws')
    for h in (5, 2.5, 1.5):
        print(f'  {h:4} mm: ' + ' | '.join(f'{a}/{b} ' + ' '.join(f'{200 * v:.2f}' for v in solve(12, *AL, a, b, h)[0]) for a, b in (CASES[0], CASES[3])))
    print('\n3. PLATE BENDING ONLY (same screws on a rigid plate taken off), um at the tool tip. Y = worse of push and pull')
    base = {c: solve(12, td.EA * 1e4, .33, *c)[0] for c in CASES}; net = {}
    print('  rigid plate, um at 200 N:', {c: [round(200 * v, 1) for v in base[c]] for c in CASES})
    for name, t, m in (('12 mm 6061', 12, AL), ('15 mm 6061', 15, AL), ('16 mm 6061', 16, AL), ('20 mm 6061', 20, AL), ('12 mm steel', 12, ST)):
        for c in CASES:
            r, vol = solve(t, *m, *c); d = r - base[c]; net[name, c] = np.array([d[2], max(d[:2])])
        rho = 2.70e-6 if m is AL else 7.85e-6
        print(f'  {name:12} {vol * rho:.2f} kg | ' + ' | '.join(f'{a}/{b}: X {200 * net[name, (a, b)][0]:5.2f} Y {200 * net[name, (a, b)][1]:5.1f} (50 N: {50 * net[name, (a, b)][1]:4.1f})' for a, b in CASES))
    print('\n4. TOTAL AT THE TOOL TIP, um, all Z heights: tool_deflection.py with its own plate part swapped for this one')
    (s, sp_), (k, kp) = old(True), old(False)
    for F in (50, 200):
        print(f'  {F} N, before: X {F * k[:, 0].min():.0f} to {F * s[:, 0].max():.0f}, Y {F * k[:, 1].min():.0f} to {F * s[:, 1].max():.0f}; its plate part Y {F * kp[:, 1].mean():.1f} to {F * sp_[:, 1].mean():.1f}')
        for name in dict.fromkeys(n for n, _ in net):
            lo, hi = np.min([net[name, c] for c in CASES], 0), np.max([net[name, c] for c in CASES], 0)
            a, b = (k - kp + lo).min(0) * F, (s - sp_ + hi).max(0) * F
            print(f'    {name:12} X {a[0]:.0f} to {b[0]:.0f}, Y {a[1]:.0f} to {b[1]:.0f}')
    print('\n5. WHAT THE REAL CLAMP COULD CHANGE, 12 mm 6061, contact/flat, um at 200 N, plate and screws')
    for n, kw in (('as modelled', {}), ('foot 60 long', {'footz': (0, 145, 10, 70)}), ('spindle 5 closer', {'lever': LEVER - 5})):
        print(f'  {n:18}', [round(200 * v, 2) for v in solve(12, *AL, 'contact', 'flat', **kw)[0]])
