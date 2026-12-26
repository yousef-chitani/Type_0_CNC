"""Hanging cable loop for the Y axis instead of a cable chain (D-546): shape, tightest bend and clearance over 460 travel.

Each bundle is a 2D rod with weight and bending stiffness, clamped pointing straight down at both ends (fixed clamp at the rear of
the right bay, moving clamp on the gantry in front of the X motor). Gaps are to the bounding boxes of version 9 of Type_0_v6.1
(cad/v6/v61_boxes_2026-12-25.json), plus the hood and trunking of D-507 and D-510 by hand. Needs numpy, scipy; --sketch: matplotlib.
ASSUMED, not measured: bundle diameter, weight and stiffness, 460 of travel. Not covered: the clamps' brackets, the way from the
moving clamp to the X chain, lines sliding inside a bundle, wear.
"""
import json, os, sys
import numpy as np
from scipy.optimize import minimize
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
N, TRAVEL = 40, 460.0
YF, YM, ZC, X0 = 690.0, 540.0, 430.0, 510.0   # fixed clamp Y, moving clamp Y (gantry at the back), both Z, X of the loop


def shape(gap, L, EI, kg_m=1.3, guess=None):
    """Loop between two clamps at equal height: ok, x, z, tightest radius, angles. EI in N mm2."""
    h, w, a0, a1 = L / N, kg_m * 9.81 / 1000, -np.pi / 2, np.pi / 2
    k, arm = EI / h, N - np.arange(N) - 0.5
    def f(t):
        d = np.diff(np.r_[a0, t, a1])
        return (0.5 * k * np.sum(d**2) + w * h * h * np.sum(np.sin(t) * arm)) / 1000, (-k * d[1:] + k * d[:-1] + w * h * h * np.cos(t) * arm) / 1000
    c = {'type': 'eq', 'fun': lambda t: np.array([h * np.sum(np.cos(t)) - gap, h * np.sum(np.sin(t))]) / 10,
         'jac': lambda t: np.array([-h * np.sin(t), h * np.cos(t)]) / 10}
    r = minimize(f, np.linspace(a0, a1, N) if guess is None else guess, jac=True, constraints=[c], method='SLSQP', options={'maxiter': 600, 'ftol': 1e-9})
    t = r.x
    return r.success, np.r_[0, h * np.cumsum(np.cos(t))], np.r_[0, h * np.cumsum(np.sin(t))], h / np.abs(np.diff(np.r_[a0, t, a1])).max(), t


def boxes():
    """Fixed and moving (with the gantry) boxes near the bay; the chain supports and the old entry box are left out."""
    old = {'Body1 (12)', 'Body1 (13)', 'Body1 (14)', 'Body1 (15)', 'Body1 (16)', 'Body18'}
    st, mv = [], []
    for d in json.load(open(os.path.join(ROOT, 'cad', 'v6', 'v61_boxes_2026-12-25.json'), encoding='utf-8')):
        q, m = d[3:], d[0].startswith('Machine')
        if d[0].startswith('Motor cable entry') or (m and d[1] in old and q[1] > 420) or q[1] < 400 or q[0] > 612 or q[4] > 560 or q[5] < 60:
            continue
        (mv if m and q[3] > 510 and q[4] > 205 else st).append((d[1], q))
    st += [('hood D-507', [484, 576, 2, 158, 74, 112]), ('trunking 4', [433.5, 456.5, 285, 690, 74, 109.5]), ('trunking 5', [579, 602, 170, 670, 74, 122]), ('bench top', [300, 700, -300, 900, 0, 74])]
    return [([n for n, _ in l], np.array([q for _, q in l], float)) for l in (st, mv)]


def nearest(X, Y, Z, names, Q):
    dx = np.maximum(np.maximum(Q[:, 0] - X, X - Q[:, 1]), 0)[:, None]
    dy = np.maximum(np.maximum(Q[:, 2][:, None] - Y, Y - Q[:, 3][:, None]), 0)
    dz = np.maximum(np.maximum(Q[:, 4][:, None] - Z, Z - Q[:, 5][:, None]), 0)
    g = np.sqrt(dx**2 + dy**2 + dz**2).min(1)
    return g.min(), names[g.argmin()]


def sweep(L, EI, dia, X=X0, kg_m=1.3, sway=0.0):
    (sn, sq), (mn, mq) = boxes()
    best, R, low, g, ok = (1e9, ''), 1e9, 1e9, None, True
    for t in np.linspace(0, TRAVEL, 24):
        o, x, z, r, g = shape(YF - YM + t, L, EI, kg_m, g)
        ok, R, low = ok and o, min(R, r), min(low, ZC + z.min() - dia / 2)
        M = mq.copy(); M[:, 2:4] -= t
        for s in ((-sway, sway) if sway else (0,)):
            Y = YF - x + s * z / z.min()
            best = min(best, nearest(X, Y, ZC + z, sn, sq), nearest(X, Y, ZC + z, mn, M))
    return f'gap {best[0] - dia / 2:5.1f} ({best[1]}), tightest radius {R:3.0f}, lowest Z {low:4.0f}{"" if ok else "  NOT CONVERGED"}'


def sketch(path):
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    fig, ax = plt.subplots(figsize=(11, 6.2), dpi=130)
    def box(y0, y1, z0, z1, c, **k): ax.add_patch(Rectangle((y0, z0), y1 - y0, z1 - z0, fc=c, ec='#444', lw=.7, **k))
    box(-80, 790, 528, 532, '#bbb'); box(798, 802, 74, 520, '#bbb'); box(-100, 820, 62, 74, '#d9b98a'); box(0, 710, 80, 200, '#e4e7ea', zorder=0); box(285, 690, 74, 109.5, '#cfe0cf', zorder=1)
    for y, z, s in ((300, 84, 'signal trunking (beside the loop)'), (20, 180, 'Y frame tube (behind)'), (120, 40, 'bench top'), (200, 540, 'bay roof')): ax.text(y, z, s, fontsize=8)
    for t, c, n in ((0, '#1f77b4', 'gantry at the back'), (230, '#6baed6', 'middle'), (460, '#b5d3ea', 'gantry at the front')):
        _, x, z, _, _ = shape(YF - YM + t, 730, 0.1e6)
        Y, Z = YF - x, ZC + z; dy, dz = np.gradient(Y), np.gradient(Z); m = np.hypot(dy, dz); a, b = -dz / m * 22.5, dy / m * 22.5
        ax.fill(np.r_[Y + a, (Y - a)[::-1]], np.r_[Z + b, (Z - b)[::-1]], fc=c, ec='#234', lw=.8, alpha=.9, label=n, zorder=5 - t / 460)
        box(586 - t, 647 - t, 444, 516, c, zorder=4); ax.text(616 - t, 480, 'X motor', ha='center', va='center', fontsize=7.5, zorder=9); box(YM - t - 30, YM - t + 30, 424, 436, '#e8a33d', zorder=8)
    box(660, 720, 424, 436, '#e8a33d', zorder=8)
    ax.annotate('fixed clamp,\nrear of the bay', (700, 436), (672, 480), fontsize=9, arrowprops=dict(arrowstyle='->'))
    ax.annotate('moving clamp,\non the gantry', (65, 424), (-85, 330), fontsize=9, arrowprops=dict(arrowstyle='->'))
    ax.set(xlim=(-110, 830), ylim=(30, 560), aspect='equal', xlabel='Y, mm (front of the machine on the left)', ylabel='Z, mm')
    ax.set_title('Y axis: hanging loop instead of a chain, seen from the right (45 mm bundle, 730 mm free)', fontsize=10.5)
    ax.legend(loc='upper center', bbox_to_anchor=(.5, -.13), ncol=3, fontsize=8.5, frameon=False); plt.tight_layout(); plt.savefig(path)


if __name__ == '__main__':
    print('Y axis, one bundle of 45 (stiffness is a guess, so a range):')
    for EI in (0.01e6, 0.05e6, 0.1e6, 0.3e6):
        for L in (700, 720, 740, 760): print(f'  EI {EI / 1e6:.2f} N m2, free length {L}: {sweep(L, EI, 45)}')
    print('  60 thick, 740:        ', sweep(740, 0.1e6, 60)); print('  swinging 15, 740:     ', sweep(740, 0.1e6, 45, sway=15))
    print('Power and signal in two bundles of 32, side by side, half the weight and a third of the stiffness each:')
    for X in (490, 545): print(f'  X {X}, 730: {sweep(730, 0.033e6, 32, X=X, kg_m=0.65)}')
    print(f'X axis, by arithmetic: travel 460 + twice the 75 bend radius + one bundle of 45 = {460 + 150 + 45}; between the rear bellows {310 + 310}.')
    if '--sketch' in sys.argv: sketch(os.path.join(ROOT, 'docs', 'sketches', 'v6-y-hanging-loop.png'))
