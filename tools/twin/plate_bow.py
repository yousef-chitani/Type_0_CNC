"""How far the steel base plate bows once the casting is bonded to it (docs/must-verify.md 3.6).
Run: python -X utf8 tools/twin/plate_bow.py      stdlib only. ASSUMED values are marked; ranges are run, not one guess.

Model: plate, casting and the two Y frame tubes as layers that stay flat in section and share one curvature each way
(Timoshenko's two-strip bending, made two-way). mm, N, MPa, strain. + bow = ends up, middle low (the casting is on top and shrinks more).
Sizes: Type_0_v6.1 boxes, cad/v6/v61_boxes_2026-12-25.json (plate, base, YFrame, Y HGR20 rail).
"""
from math import cosh, sqrt

L_PLATE, W_PLATE, T_PLATE = 710.0, 810.0, 6.0        # G17: under the casting
W_EG, T_FLOOR = 650.0, 35.0                          # floor 30 to 40, sloped (tools/v6_sump_sketch.py:222); 35 taken
T_PLINTH = 60.0                                      # plate top to plinth top, Z 80 to 140
PLINTHS = [(450.0, 280.0), (2 * 65.0, 355.0)]        # width x length: fixture plate; rack rails (v6_sump_sketch.py:94, 100)
TUBE_W, TUBE_H, TUBE_T = 80.0, 120.0, 6.0            # G16, one each side, along Y, standing on the plate
L_RAIL, X_RAIL = 625.0, 365.0                        # Y rail length; rail centre from the middle
H_RAIL = 126.0                                       # rail foot above the middle of the plate, Z 200 - 77 = 123, plus 3 seat
E_ST, NU_ST, A_ST = 205e3, 0.29, 12e-6               # knowledge/07 section 4; nu ASSUMED (handbook); beam-assessment.md
NU_EG = 0.29                                         # RAMPF EPUMENT 140: 0.28 to 0.29

# s: free shrinkage after gel; a: casting expansion per K; e: its E, MPa; phi: creep number (E falls to e/(1+phi)), ASSUMED;
# k: share of the tube pulled lengthwise through its 20 screws (they slip, see slip()); dt: K from locking to 20 C, ASSUMED 10 to 30.
# s: 0.3 industrial sheet 542 400 056; 0.40-0.55 and 1.25-1.50 measured on 13 % epoxy, silica (Appl. Sci. 2020, 10, 1336);
#    0.7 = Ampreg's 1.64 % (Gurit sheet, 16 h at 50 C) through levin() times the share after gel (gel_share()).
# a: 14 Schneeberger flyer; 15 to 19.5 RAMPF EPUMENT; 18.1 to 22.1 and 24.3 to 27.4 the same paper. e: 25 to 27 the paper, 30 to 35 RAMPF 140/5.
CASES = {
    "low":  dict(s=0.3e-3, a=14e-6, e=25e3, phi=3.0, k=0.20, dt=10.0),
    "mid":  dict(s=0.7e-3, a=18e-6, e=25e3, phi=1.0, k=0.05, dt=20.0),
    "high": dict(s=1.5e-3, a=22e-6, e=35e3, phi=0.3, k=0.00, dt=30.0),
}
DT_ROOM = 10.0                                       # shed swing after the seats and the bed are finished, ASSUMED
E_AL, NU_AL, A_AL = 70e3, 0.33, 23e-6                # M11 fixture plate, 450 x 280 x 25 (E, nu ASSUMED; a beam-assessment.md)
SCREWS, GRIP = 10, 12e3 * 0.15                       # M6 per tube; N each before it slips: about 12 kN pull x 0.15, both ASSUMED


def solve(a, b):
    """Gauss elimination for the small balance equations."""
    n = len(b); m = [r[:] + [v] for r, v in zip(a, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(m[r][i])); m[i], m[p] = m[p], m[i]
        for r in range(n):
            if r != i:
                f = m[r][i] / m[i][i]
                m[r] = [x - f * y for x, y in zip(m[r], m[i])]
    return [m[i][n] / m[i][i] for i in range(n)]


def curvature(layers, beams=()):
    """layers: (E, nu, area share, z bottom, z top, free strain), free to bend both ways.
    beams: along Y only: (E*A, E*I own, z centre, free strain), per mm of width. -> [ex, ey, kx, ky], k + = top shorter."""
    A = [[0.0] * 4 for _ in range(4)]; F = [0.0] * 4        # unknowns: ex, ey, kx, ky; strain = e - z k
    for E, nu, share, z0, z1, eps in layers:
        q = E * share / (1 - nu * nu)
        h, s, i = z1 - z0, (z1**2 - z0**2) / 2, (z1**3 - z0**3) / 3
        for d in (0, 1):
            for o, c in ((d, q), (1 - d, q * nu)):
                A[d][o] += c * h; A[d][2 + o] -= c * s
                A[2 + d][o] -= c * s; A[2 + d][2 + o] += c * i
            F[d] += q * (1 + nu) * eps * h; F[2 + d] -= q * (1 + nu) * eps * s
    for EA, EI, z, eps in beams:
        A[1][1] += EA; A[1][3] -= EA * z; A[3][1] -= EA * z; A[3][3] += EA * z * z + EI
        F[1] += EA * eps; F[3] -= EA * z * eps
    return solve(A, F)


def tube():
    a = TUBE_W * TUBE_H - (TUBE_W - 2 * TUBE_T) * (TUBE_H - 2 * TUBE_T)
    i = (TUBE_W * TUBE_H**3 - (TUBE_W - 2 * TUBE_T) * (TUBE_H - 2 * TUBE_T)**3) / 12
    return a, i


def bow(strain, e, k=0.15, tp=T_PLATE, plinth=True, tubes=True):
    """Whole base; the casting would be `strain` shorter than the steel if it were free. tubes=False: not screwed on. -> mm"""
    share = W_EG / W_PLATE
    top = sum(w * l for w, l in PLINTHS) / (W_PLATE * L_PLATE) if plinth else 0.0
    layers = [(E_ST, NU_ST, 1.0, 0, tp, 0.0), (e, NU_EG, share, tp, tp + T_FLOOR, -strain),
              (e, NU_EG, top, tp + T_FLOOR, tp + T_PLINTH, -strain)]
    a, i = tube(); z = tp + TUBE_H / 2
    beams = [(2 * E_ST * a * k / W_PLATE, 2 * E_ST * i / W_PLATE, z, 0.0)] if tubes else []
    ex, ey, kx, ky = curvature(layers, beams)
    pull = max(e / (1 - NU_EG) * (ex - y * kx + strain) for y in (tp, tp + T_FLOOR))      # rough: x direction taken as both
    return dict(rail=ky * L_RAIL**2 / 8, across=kx * W_EG**2 / 8, bed=kx * 450.0**2 / 8, lean=kx * W_EG / 2 * 1000,
                pull=pull, tube_force=E_ST * a * (ey - z * ky))


def strip(E1, t1, E2, t2, strain, L):
    """Timoshenko 1925, two strips, one-way. The textbook check."""
    m, n, h = t1 / t2, E1 / E2, t1 + t2
    kap = 6 * strain * (1 + m)**2 / (h * (3 * (1 + m)**2 + (1 + m * n) * (m * m + 1 / (m * n))))
    return kap * L * L / 8


def parts(c, **kw):
    """-> bows from (shrinkage, cooling from the cure, their sum, room swing after finishing, creep doubling later)"""
    e = c["e"] / (1 + c["phi"]); m = c["a"] - A_ST
    sh, co = bow(c["s"], e, c["k"], **kw), bow(m * c["dt"], e, c["k"], **kw)
    later = bow(c["s"] + m * c["dt"], c["e"] / (1 + 2 * c["phi"]), c["k"], **kw)
    both = {q: sh[q] + co[q] for q in sh}
    return sh, co, both, bow(m * DT_ROOM, c["e"], c["k"], **kw), {q: later[q] - both[q] for q in both}


def slip(c):
    """Share of the tube the screws can pull lengthwise before they slip: half the screws work each way from the middle."""
    return SCREWS / 2 * GRIP / abs(bow(c["s"], c["e"] / (1 + c["phi"]), 0.0)["tube_force"])


def bed(c, bolted):
    """Middle of the base with the 60 deep plinth, room swing only, fixture plate gripped or not. -> bow over 450, + = middle high"""
    lay = [(E_ST, NU_ST, 1, 0, 6, A_ST * DT_ROOM), (c["e"], NU_EG, 1, 6, 66, c["a"] * DT_ROOM)]
    if bolted: lay.append((E_AL, NU_AL, 1, 66, 91, A_AL * DT_ROOM))
    return -curvature(lay)[2] * 450**2 / 8


def rigid(c):
    """Bending stiffness of plate and floor: (separate, as one piece), per mm. Plinths left out."""
    e, t1, t2 = c["e"] / (1 + c["phi"]), T_PLATE, T_FLOOR; A1, A2 = E_ST * t1, e * t2
    own = (E_ST * t1**3 + e * t2**3) / 12
    return own, own + A1 * A2 / (A1 + A2) * ((t1 + t2) / 2)**2


def soft(c, g, tb):
    """Share of the bow across left with a soft layer (shear stiffness g MPa, tb thick) and no studs. Shear lag, one-way."""
    A1, A2, d = E_ST * T_PLATE, c["e"] / (1 + c["phi"]) * T_FLOOR, (T_PLATE + T_FLOOR) / 2 + tb
    th = sqrt(g / tb * (1 / A1 + 1 / A2 + d * d / rigid(c)[0])) * W_EG / 2
    return 1 - 2 * (1 - 1 / cosh(th)) / th**2


def gel_share(f_resin=2, f_hardener=4):
    """Share of the reaction left after gel, Flory-Stockmayer, equal parts: 1 - 1/sqrt((f-1)(g-1))."""
    return 1 - 1 / sqrt((f_resin - 1) * (f_hardener - 1))


def levin(prop_resin, prop_stone, e_mix, e_resin=3.4e3, nu_r=0.35, k_stone=37e3):
    """Two-phase mix: free strain from the resin's and the stone's, through the bulk moduli (Levin). nu_r, k_stone ASSUMED."""
    kr, kc = e_resin / 3 / (1 - 2 * nu_r), e_mix / 3 / (1 - 2 * NU_EG)
    r = (1 / kc - 1 / k_stone) / (1 / kr - 1 / k_stone)
    return prop_stone + r * (prop_resin - prop_stone), r


def show(name, b):
    print(f"   {name:<42}{b['rail']:9.3f}{b['across']:9.3f}{b['bed']:9.3f}{b['lean']:9.1f}")


HEAD = "   " + " " * 42 + " rail 625 across650  bed 450 lean,mrad"


def main():
    print("1. CHECK against the closed form (no tubes, casting over the whole plate)")
    b0 = curvature([(200e3, 0, 1, 0, 10, 0), (200e3, 0, 1, 10, 20, -1e-4)])[3]
    print(f"   equal E, equal thickness 10 + 10, strain 1e-4: 1.5 x strain / h = {1.5e-4 / 20:.4e} per mm; this script {b0:.4e}")
    k1 = curvature([(E_ST, 0, 1, 0, 6, 0), (25e3, 0, 1, 6, 36, -.3e-3)])[3]
    print(f"   6 steel + 30 casting, 0.3 mm/m, 710 long (knowledge/07 says 0.75): Timoshenko {strip(25e3, 30, E_ST, 6, .3e-3, 710):.3f}; this script {k1 * 710**2 / 8:.3f}")
    assert abs(b0 / 7.5e-6 - 1) < 1e-6 and abs(k1 * 710**2 / 8 / strip(25e3, 30, E_ST, 6, .3e-3, 710) - 1) < 1e-6

    print("\n2. FREE MOVEMENT of the mix, worked out from the resin's")
    for e in (25e3, 35e3):
        s, r = levin(1.64e-2, 0, e); a = [levin(x, 11e-6, e)[0] * 1e6 for x in (45e-6, 65e-6)]
        print(f"   {e / 1e3:.0f} GPa: {r:.3f} of the resin's: shrinks {s * 1e3:.2f} mm/m in all, {s * gel_share() * 1e3:.2f} after gel ({gel_share():.2f}); expands {a[0]:.1f} to {a[1]:.1f} e-6")

    print("\n3. BOW, mm. + = ends up, middle low\n" + HEAD)
    for n, c in CASES.items():
        sh, co, both, room, later = parts(c)
        show(f"{n}: (b) cure shrinkage", sh); show(f"{n}: (a) cooling {c['dt']:.0f} K from the cure", co); show(f"{n}: BOTH, before finishing", both)
        show(f"{n}: after finishing, {DT_ROOM:.0f} K swing", room); show(f"{n}: after finishing, creep doubles", later)
        print(f"      pull in the casting about {both['pull']:.0f} MPa; tube screws can carry k = {slip(c):.2f}, taken {c['k']:.2f}")

    m = CASES["mid"]; base = parts(m)[2]
    print("\n4. WHAT MOVES IT: one input at a time from mid, before finishing")
    rows = []
    for q, lo, hi, name in (("s", .3e-3, 1.5e-3, "shrinkage after gel 0.3 to 1.5 mm/m"), ("a", 14e-6, 22e-6, "casting expansion 14 to 22e-6"),
                            ("dt", 0, 30, "cooling from locking 0 to 30 K"), ("e", 14e3, 40e3, "casting E 14 to 40 GPa"),
                            ("phi", .3, 10, "creep number 0.3 to 10"), ("k", 0, 1, "tube pulled lengthwise 0 to 1")):
        rows.append((name, *(parts(dict(m, **{q: x}))[2] for x in (lo, hi))))
    rows.append(("plinths counted, not counted", base, parts(m, plinth=False)[2]))
    rows.append(("tubes screwed on for the pour, or not", base, parts(m, tubes=False)[2]))
    for name, u, v in sorted(rows, key=lambda r: -abs(r[2]["across"] - r[1]["across"])):
        print(f"   {name:<42} rail {u['rail']:6.3f} to {v['rail']:6.3f}   across {u['across']:5.2f} to {v['across']:5.2f}")

    print("\n5. WHAT EACH CHANGE DOES (mid, before finishing)\n" + HEAD)
    show("as designed", base)
    show("locks at 20 C (cool first cure)", parts(dict(m, dt=0))[2]); show("locks at 50 C", parts(dict(m, dt=30))[2])
    for t in (10, 12, 20): show(f"plate {t} thick", parts(m, tp=t)[2])
    for g, tb in ((1000, .5), (10, 3), (1, 3)):
        print(f"   bond layer {tb} thick, shear {g} MPa (ASSUMED), no studs: {soft(m, g, tb):.2f} of the bow across is left")
    print("   seats poured and bed skimmed after the cure: only the 'after finishing' rows are left")

    print("\n6. BED ONCE SKIMMED, 10 K warmer (bow over 450, middle high)")
    for n, c in CASES.items():
        u, v = bed(c, False), bed(c, True)
        print(f"   {n}: fixture plate loose {u:.3f}, gripped {v:.3f}; 0.01 is used up by {.1 / u:.1f} K, {.1 / v:.1f} K")

    print("\n7. TEST STRIP 300 long, 6 steel + 35 casting")
    for n, c in CASES.items():
        f = strip(c["e"] / (1 + c["phi"]), 35, E_ST, 6, c["s"] + (c["a"] - A_ST) * c["dt"], 300)
        w = strip(c["e"], 35, E_ST, 6, (c["a"] - A_ST) * 20, 300)
        print(f"   {n}: bow {f:.2f}; real bow across = {parts(c)[2]['across'] / f:.1f} x that; from 20 to 40 C it changes {w:.3f}")
    edge = (12.6 + 71 / 2) * 9.81                        # one tube, half of what moves in Y (motors.py, 71 kg)
    print(f"\n8. Weight on the edges flattens only {edge * X_RAIL / (rigid(m)[1] * L_PLATE) * W_EG**2 / 8:.3f} across: it does not lie down flat")


if __name__ == "__main__":
    main()
