"""Mould walls, formers and joints while the casting is tamped (docs/must-verify.md 3.4).
Run: python -X utf8 tools/twin/mould_pressure.py      ASSUMED values are marked. Sources and result:
docs/superpowers/specs/2026-12-26-mould-pressure.md. There is no V6 mould drawing: this gives the rules it must meet."""
from math import pi
import numpy as np

G = 9.81
# ---------- the casting, upside down in the mould (cad/v6/v61_round_faces_2026-12-26.json.gz, bodies 184 and 188) ----------
W, D, H = .650, .710, .060             # box X, Y, Z; H is the depth of mix
V = 19.671e-3                          # m3
FORMER = (.020, .030)                  # height of the boards round the plinths: casting floor at Z 120 to 110, plinths at Z 140
DRAIN = .050                           # drain hole
PLATE = 3429878.68e-9 * 7850           # kg, 6 mm steel plate laid on the open face
STUDS = 12 * 1608.5e-9                 # m3 pushed into the mix
RHO = 2320                             # kg/m3, void-free mix at 10 % epoxy, the heaviest (eg-mix-test-plan.md:35)
# ---------- tamping ----------
F_USUAL, F_MAX = 290, 675              # N: hand push down at elbow height; the most a braced person develops (ccohs.ca push1)
TAMP = .050                            # m, side of the square tamper, ASSUMED
K_SIDE = 1.0                           # share of the tamping pressure that reaches the wall; 1 = like a fluid, the upper bound
# ---------- 18 mm melamine-faced chipboard (F10) and screws (T11) ----------
T = .018
E_B, S_B, RHO_B = 2.8e9, 15e6, 600     # lowest of 2.8 to 4.1 GPa, 15 to 24 MPa, 600 to 800 kg/m3 (engineeringtoolbox d_1789)
NU = .3                                # ASSUMED
SF = 3                                 # on breaking loads, ASSUMED
LIMIT = .5e-3                          # m, most bulge at a wall, ASSUMED: half of a mould made 1 mm smaller per side
K_FACE, K_EDGE, K_LAT = 41.1, 31.8, 23.17  # FPL-GTR-190 ch. 8, eq. 8-12 (pull-out), eq. 8-13 and table 8-4, lowest (sideways)
# ---------- leak ----------
RESIN, MU, LIQUID = 1100, .25, 260 * 60    # kg/m3 (eg-mix-test-plan.md:14); Pa s, lowest, and 4 h 20 (epoxy-options.md:13-14)
LOSS = .01                             # share of the resin that may be lost, ASSUMED

fails = []
def check(name, ok, text):
    print(f"  {'PASS' if ok else 'FAIL'}  {name}: {text}")
    if not ok: fails.append(name)

def pull(d, l, k):                     # N, breaking load of one screw; d and l in mm
    return k * d ** .5 * (l - d / 3) ** 1.25 * (RHO_B / 1000) ** 2
def side(d, l):                        # N, proportional limit, slip 0.18 to 0.25 mm; cut in proportion below 7 d (the handbook: ultimate falls about so)
    return K_LAT * d ** 2 * min(1, l / (7 * d))

def bay(s, h, load, bottom=True, q=0.0, nx=41, nz=41, modes=61, terms=8):
    """Wall between two uprights s apart, height h, top free, bottom edge held by the floor screws (hinged).
    load = (N, z of its centre, height, width) at mid-bay; q = even pressure. Returns bulge (m) and stress (Pa)."""
    d = E_B * T ** 3 / 12 / (1 - NU ** 2)
    z, wz = np.polynomial.legendre.leggauss(16); z = (z + 1) / 2 * h; wz = wz / 2 * h
    p0 = 1 if bottom else 0
    ex = np.arange(p0, p0 + terms)
    f = lambda y: np.array([(y / h) ** m for m in ex])
    f1 = lambda y: np.array([m * (y / h) ** max(m - 1, 0) / h for m in ex])
    f2 = lambda y: np.array([m * (m - 1) * (y / h) ** max(m - 2, 0) / h ** 2 for m in ex])
    a, a1, a2 = f(z), f1(z), f2(z)
    P, zc, lh, lw = load
    zl, wl = np.polynomial.legendre.leggauss(12); zl = zc + zl * lh / 2; wl = wl / 2 * lh
    lz = f(zl) @ wl * P / (lh * lw); lq = a @ wz * q
    gx, gz = np.linspace(0, s, nx), np.linspace(0, h, nz)
    g, g2 = f(gz), f2(gz)
    w = np.zeros((nx, nz)); mx = np.zeros_like(w); mz = np.zeros_like(w)
    for n in range(1, modes + 1, 2):
        k = n * pi / s
        c = a2 - k * k * a
        K = d * s / 2 * ((c * wz) @ c.T + (1 - NU) * k * k * ((a * wz) @ a2.T + (a2 * wz) @ a.T) + 2 * (1 - NU) * k * k * (a1 * wz) @ a1.T)
        sx = 2 / k * np.sin(n * pi / 2) * np.sin(k * lw / 2)
        u = np.linalg.solve(K, lz * sx + lq * 2 / k)
        X = np.sin(k * gx)[:, None]
        w += X * (u @ g); mx += -d * X * (u @ g2 * NU - k * k * (u @ g)); mz += -d * X * (u @ g2 - NU * k * k * (u @ g))
    return abs(w).max(), 6 * max(abs(mx).max(), abs(mz).max()) / T ** 2

def widest(h, load, q):                # widest upright spacing that meets both limits, in steps of 10 mm
    best = 0
    for s in np.arange(.08, .711, .01):
        w, st = bay(s, h, load, q=q)
        if w <= LIMIT and st <= S_B / SF: best = s
        else: break
    return best

def main():
    p_mix, p_plate = RHO * G * H, PLATE * G / (W * D)
    q = p_mix + p_plate
    p_tamp = F_MAX / TAMP ** 2 * K_SIDE
    f_wall = p_tamp * TAMP * TAMP
    load = (f_wall, H - TAMP / 2, TAMP, TAMP)            # the top layer, the worst place
    print("3.4  mould for the Type_0_v6.1 casting, 650 x 710 x 60 deep, 18 mm chipboard, melamine faced")
    print(f"  mix {p_mix:.0f} Pa at the bottom + steel plate {p_plate:.0f} Pa = {q:.0f} Pa, taken over the whole wall")
    print(f"  on the long wall that is {q * H * D:.0f} N in all; one push of the tamper gives {f_wall:.0f} N on {TAMP*1e3:.0f} x {TAMP*1e3:.0f} mm ({p_tamp/1e3:.0f} kPa)\n")

    print("Walls: bulge and stress between uprights, floor edge screwed")
    for name, P in (("weight only", 0), (f"{F_USUAL} N push", F_USUAL), (f"{F_MAX} N push", F_MAX)):
        row = []
        for s in (.71, .30, .20, .15, .10):
            w, st = bay(s, H, (P * K_SIDE,) + load[1:], q=q)
            row.append(f"{s*1e3:.0f}: {w*1e3:.2f} mm {st/1e6:.1f} MPa")
        print(f"  {name:12s} " + " | ".join(row))
    w, st = bay(.71, H, (0,) + load[1:], q=q)
    check("weight of the mix and plate, no uprights at all", w <= LIMIT and st <= S_B / SF, f"bulge {w*1e3:.2f} of {LIMIT*1e3:.1f} mm, {st/1e6:.2f} of {S_B/SF/1e6:.0f} MPa")
    w, st = bay(.71, H, load, q=q)
    check("tamping, no uprights", w <= LIMIT and st <= S_B / SF, f"bulge {w*1e3:.2f} mm, {st/1e6:.1f} MPa")
    w, st = bay(.20, H, load, q=q)
    check("tamping, uprights every 200 (rule in eg-moulds.md)", w <= LIMIT and st <= S_B / SF, f"bulge {w*1e3:.2f} mm, {st/1e6:.1f} MPa")
    s = widest(H, load, q)
    print(f"  widest spacing that passes: {s*1e3:.0f} mm at {F_MAX} N, {widest(H, (F_USUAL,) + load[1:], q)*1e3:.0f} mm at {F_USUAL} N")

    print("\nJoints (breaking load / load)")
    l = 40 - T * 1e3
    e4, f4, s4 = pull(4, l, K_EDGE), pull(4, 30 - T * 1e3, K_FACE), side(4, l)
    print(f"  one 4 x 40 screw through 18 mm into an edge: pull-out {e4:.0f} N, sideways {s4:.0f} N; 4 x 30 into a face: {f4:.0f} N")
    edge = f_wall * (1 - load[1] / H)          # the uprights push back at 60 high at most, so they take at least 35/60 of it
    check("floor screws up into the wall, one every 100", s4 >= edge, f"{edge:.0f} N at most reaches the floor edge, {s4:.0f} N each before they slip")
    e5 = pull(5, 70 - T * 1e3, K_EDGE)
    check("wall corners, 2 screws 4 x 40", 2 * e4 / f_wall >= SF, f"{2*e4:.0f} N against {f_wall:.0f} N, factor {2*e4/f_wall:.2f}")
    check("wall corners, 2 screws 5 x 70", 2 * e5 / f_wall >= SF, f"{2*e5:.0f} N against {f_wall:.0f} N, factor {2*e5/f_wall:.1f}")
    m = f_wall * load[1]; tu = m * .070 / (.070 ** 2 + .050 ** 2 + .030 ** 2)
    check("upright: offcut 60 high, 100 deep, 3 floor screws at 30, 50, 70 from its toe", e4 / tu >= SF and 3 * s4 >= f_wall, f"tips with {m:.0f} N m, {tu:.0f} N on the worst screw, factor {e4/tu:.1f}; sideways {3*s4:.0f} N against {f_wall:.0f} N")

    print("\nFormers under the mix")
    void = W * D * H - V
    up = void * RHO * G; net = up - void * RHO_B * G
    check("all formers together float", f4 / net >= SF, f"{void*1e3:.2f} L, lift {up:.0f} N less own weight = {net:.0f} N if resin gets under them; ONE 4 x 30 screw holds {f4:.0f} N, factor {f4/net:.1f}")
    fs = p_tamp * TAMP * FORMER[1]; ms = fs * FORMER[1] / 2
    s30 = side(4, 30 - T * 1e3)
    check("former pushed sideways, 3 screws 4 x 30 or more in each", 3 * s30 >= fs, f"{fs:.0f} N on a 30 high face, 3 screws hold {3*s30:.0f} N before they slip")
    b = .100
    check("former 100 wide tipped", 2 * f4 / (ms / (b / 2)) >= SF, f"{ms/(b/2):.0f} N on its middle screws, factor {2*f4/(ms/(b/2)):.1f} with 2")
    dl = pi / 4 * DRAIN ** 2 * FORMER[1] * RHO * G
    t5 = ms / (DRAIN / 2); p5 = pull(5, 70 - 18 - 30, K_FACE)
    for k in (1, 2):
        check(f"drain former, {k} screw{'s' * (k > 1)} 5 x 70 from below", p5 / (t5 + dl) >= SF and k * side(5, 22) >= fs, f"floats with {dl:.1f} N, tipped with {t5:.0f} N, one holds {p5:.0f} N, factor {p5/(t5+dl):.1f}; sideways {k*side(5,22):.0f} N against {fs:.0f} N")
    check("steel plate on its 12 studs", PLATE * G > STUDS * RHO * G, f"weighs {PLATE*G:.0f} N, studs lift {STUDS*RHO*G:.1f} N")

    print("\nLeaks: gap that loses 1 % of the resin before it sets")
    resin = V * RHO * .10 / RESIN * LOSS / (2 * (W + D))   # m3 per m of joint
    gap = (resin * 12 * MU * T / (q * LIQUID)) ** (1 / 3)
    check("bare board joint, 0.1 mm gap", gap >= 1e-4, f"most allowed {gap*1e3:.3f} mm; 0.1 mm could lose {(1e-4/gap)**3*LOSS*100:.0f} % if resin keeps reaching it")

    print("\nHow far the result depends on what is assumed (widest upright spacing, 675 N unless said)")
    for name, h, l2 in (("tamper 30 x 30", H, (F_MAX, H - .015, .03, .03)), ("tamper 80 x 60", H, (F_MAX, .030, .06, .08)),
                        ("wall 100 high", .10, load), ("half reaches the wall", H, (F_MAX / 2,) + load[1:])):
        print(f"  {name:22s} {widest(h, l2, q)*1e3:.0f} mm")
    print("\nCode check: same bay without the floor edge = a plain beam, 675 N, 600 long, 60 high")
    w, st = bay(.6, H, (675, H / 2, H, .002), bottom=False)
    i = H * T ** 3 / 12
    print(f"  script {w*1e3:.2f} mm, P L^3 / 48 E I = {675*.6**3/48/E_B/i*1e3:.2f} mm; script {st/1e6:.1f} MPa, P L / 4 Z = {675*.6/4/(H*T*T/6)/1e6:.1f} MPa")
    print("\nRESULT:", "these fail and are ruled out: " + "; ".join(fails) + ". The rest pass." if fails else "all pass")

if __name__ == "__main__":
    main()
