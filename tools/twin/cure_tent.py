"""Curing tent: heat loss, warm-up, lag and self-heating of the V6.1 casting (docs/must-verify.md 3.7).
Run: python -X utf8 tools/twin/cure_tent.py      Note: docs/superpowers/specs/2026-12-26-cure-tent.md
ASSUMED values are marked; low / middle / high cases are run, not one guess. Needs numpy."""
import numpy as np
from math import log

# ---------- Inputs ----------
SHED, FIRST, POST, HOLD_H, RAMP = 5.0, 20.0, 50.0, 16.0, 10.0   # must-verify 3.7; D-124; Ampreg 30 data sheet p.3
HEATER = (460.0, 500.0)           # W. BOM F23: 500 W. 460 = the same radiator if rated at 240 V and given 230 (ASSUMED)
VOL = 0.01966                     # m3, BOM F01, requirements.md:13
A_CAST = 0.650 * 0.710            # m2, cad/v6/v61_boxes_2026-12-25.json: X -325..325, Y 0..710, Z 80..140
T_THICK, T_FLOOR = 0.060, 0.030   # m: box above (Z 80..140) and D-393 (30 floor)
A_THICK = (VOL - A_CAST * T_FLOOR) / (T_THICK - T_FLOOR)        # area of the 60 part, from the volume
A_PLATE = 0.810 * 0.710           # m2, 6 mm plate, same json
STEEL = A_PLATE * 0.006 * 7850    # kg, as knowledge/07 section 7
C_STEEL, K_WOOD, C_WOOD = 490.0, 0.13, 2000.0                   # Engineering Toolbox (steel, plywood, oak)
RHO_WOOD = 650.0                                                # ASSUMED, chipboard
WOOD = 1.28 * 0.018 + 1.220 * 0.607 * 0.012                     # m3 of mould board bought, BOM F10
SIG = 5.67e-8

# Films: ISO 6946 as quoted by u-value.com (0.13 wall, 0.17 floor, 0.04 to wind); emissivity foil 0.04, paper 0.93 (Engineering Toolbox)
R_IN, R_FL, R_WIND = 0.13, 0.17, 0.04
HC = 1 / R_IN - 0.93 * 4 * SIG * 293 ** 3                       # the still-air part of 0.13
R_FOIL = 1 / (HC + 0.04 * 4 * SIG * 300 ** 3)                   # the same face covered in bright foil
AIR = 1.2 * 1005 / 3600                                         # W/K per m3/h
PLY = 0.036 / K_WOOD                                            # bench top 2 x 18 ply (same json)
PIR = 0.023                                                     # W/mK, Wikipedia "Polyisocyanurate"

SMALL, LARGE = (1.0, 0.9, 0.5), (1.5, 1.0, 0.8)                 # knowledge/05-decisions.md:23; curing-heat.md "The tent and heater"

# Card thickness m, card W/mK (0.049 to 0.069, bioresources.cnr.ncsu.edu), inner film, outer film, air changes per hour
#   thickness and air changes are ASSUMED; high = draughty shed and the tent straight on a 5 C slab, else on the bench top
CASE = {"low": (0.007, 0.050, R_FOIL, R_IN, 0.5), "mid": (0.005, 0.060, R_IN, R_IN, 1.0), "high": (0.003, 0.069, R_IN, R_WIND, 3.0)}


def ua(size, case, layers=1, wall_pir=0.0, floor_pir=0.0):
    """Tent loss in W/K: walls and roof, floor, air leaks."""
    x, y, z = size
    d, k, ri, ro, ach = CASE[case]
    card = d / k
    joints = {"low": 1.0, "mid": 1.15, "high": 1.3}[case] if wall_pir else 1.0      # board joints, 30 % as in cure_heat.py
    r = ri + ro + card * layers + 0.18 * (layers - 1) + wall_pir / PIR              # 0.18 = 25 mm still air gap (u-value.com)
    rf = R_FL + card + floor_pir / PIR + (0.0 if case == "high" else PLY + R_FL)
    return joints * ((x * y + 2 * (x + y) * z) / r + x * y / rf) + AIR * ach * x * y * z


OPTIONS = [("As bought: one layer of card", SMALL, {}),
           ("As bought, larger tent", LARGE, {}),
           ("Two layers of card, 25 mm gap", SMALL, dict(layers=2)),
           ("Two layers + 50 mm PIR floor", SMALL, dict(layers=2, floor_pir=.05)),
           ("Card + 25 mm PIR all round", SMALL, dict(wall_pir=.025, floor_pir=.025)),
           ("Card + 50 mm PIR all round", SMALL, dict(wall_pir=.05, floor_pir=.05)),
           ("Card + 50 mm PIR, larger tent", LARGE, dict(wall_pir=.05, floor_pir=.05))]

# EG density, W/mK, J/kgK, binder share, J per kg of binder
#   SCHQ30 sheet: 3 W/mK, 900 J/kgK (ours may conduct less: 1.5 ASSUMED). Density, binder 10 to 13 %: eg-mix-test-plan.md
#   310 to 509 kJ/kg: other amine-cured epoxies, PMC6432347 and PMC7023560. Gurit gives no figure for Ampreg
MAT = {"low": (2320, 3.0, 950, .10, 310e3), "mid": (2290, 2.2, 900, .11, 400e3), "high": (2240, 1.5, 850, .13, 509e3)}
EA_SHEET = 8.314 * log(48 / 16) / (1 / 291.15 - 1 / 298.15)     # demould 48 h at 18 C, 16 h at 25 C (data sheet p.3, p.6)
EA_LOW = 55e3                                                   # J/mol, ASSUMED
# Speed at 25 C from the sheet's pot life (4 h) or demould time (16 h); the conversion reached by then is ASSUMED
KIN = {"low": ("first", 16.0, .80, EA_LOW), "mid": ("first", 4.0, .58, EA_LOW), "high": ("auto", 4.0, .58, EA_SHEET)}
A0 = 0.03


def rate(kin, T, a, cap):
    kind, h, conv, ea = kin
    arr = np.exp(-ea / 8.314 * (1 / (T + 273.15) - 1 / 298.15)) / 3600
    if kind == "first":
        r = -log(1 - conv) / h * arr * (1 - a)
    else:
        r = log((A0 + conv) / (A0 * (1 - conv))) / (1 + A0) / h * arr * (A0 + a) * (1 - a)
    if cap:                                                     # cure stops short while cool: 75 % up to 30 C, all from 50 C (ASSUMED)
        r = np.where(a < np.clip(.75 + .25 * (T - 30) / 20, .75, 1), r, 0)
    return r


def run(UA, pmax, mat="mid", kin=None, raised=True, h_air=1 / R_IN, t_first=48.0, vent=False, dt=60.0, dx=0.005,
        adiabatic=False, cap=False, max_h=160.0):
    """1D columns (60 and 30 mm casting, steel above, mould board below) in one lump of tent air with a thermostat.
    First cure at 20 C, then +10 C/h to 50 C; ends 16 h after the middle of the 60 mm part passes 48 C."""
    rho, k, c, w, H = MAT[mat]
    Cn, links, eg, mid = [4000.0], [], [], {}                   # node 0: tent air and liner, 4 kJ/K (small)
    under = {T_THICK: .018, T_FLOOR: .048}                      # board below: 18, and 18 + 30 former (ASSUMED)
    for L, area in ((T_THICK, A_THICK), (T_FLOOR, A_CAST - A_THICK)):
        n, share = round(L / dx), area / A_CAST
        top = len(Cn); Cn.append(STEEL * share * C_STEEL)
        links.append((0, top, 0 if adiabatic else h_air * A_PLATE * share))
        for i in range(n):
            links.append((top + i, top + i + 1, k * area / (dx / 2 if i == 0 else dx)))
            Cn.append(rho * c * area * dx); eg.append((top + i + 1, area * dx))
        mid[L] = top + 1 + n // 2
        m = round(under[L] / .009); db = under[L] / m
        for i in range(m):
            g = area / (dx / 2 / k + db / 2 / K_WOOD) if i == 0 else K_WOOD * area / db
            links.append((len(Cn) - 1, len(Cn), g)); Cn.append(RHO_WOOD * C_WOOD * area * db)
        if raised and not adiabatic:
            links.append((len(Cn) - 1, 0, area / (1 / h_air + db / 2 / K_WOOD)))
    side = WOOD - A_THICK * .018 - (A_CAST - A_THICK) * .048    # rest of the boards, both faces in tent air
    links.append((len(Cn), 0, 0 if adiabatic else 2 * side / .018 * h_air)); Cn.append(RHO_WOOD * C_WOOD * side)
    N = len(Cn); Cn = np.array(Cn); K = np.zeros((N, N))
    for i, j, g in links:
        K[i, i] += g; K[j, j] += g; K[i, j] -= g; K[j, i] -= g
    K[0, 0] += UA
    free = np.linalg.inv(np.diag(Cn / dt) + K)                  # heater power given
    M = np.diag(Cn / dt) + K; M[0] = 0; M[0, 0] = 1
    held = np.linalg.inv(M)                                     # air temperature given
    idx = np.array([i for i, _ in eg]); vol = np.array([v for _, v in eg])
    T = np.full(N, FIRST); a = np.zeros(len(eg)); q = np.zeros(N); start = T.copy()
    E = dict(heater=0.0, cure=0.0, loss=0.0, vent=0.0)
    rows, t, reach, t_air, m60 = [], 0.0, None, None, mid[T_THICK]
    while t < max_h:
        t += dt / 3600
        post = t > t_first
        sp = min(POST, FIRST + RAMP * (t - t_first)) if post else FIRST
        if kin:
            da = np.minimum(rate(kin, T[idx], a, cap) * dt, 1 - a); a = a + da
            q[idx] = da * rho * vol * w * H / dt
        b = Cn / dt * T + q; b[0] += UA * SHED
        P = 0.0
        if adiabatic:
            Tn = free @ b
        else:
            b2 = b.copy(); b2[0] = sp; Tn = held @ b2
            P = Cn[0] / dt * (Tn[0] - T[0]) + K[0] @ Tn - UA * SHED
            if P > pmax or (P < 0 and not (vent and not post)):
                P = min(max(P, 0), pmax); b[0] += P; Tn = free @ b
        T = Tn
        E["heater"] += max(P, 0) * dt; E["vent"] += max(-P, 0) * dt; E["cure"] += q.sum() * dt; E["loss"] += UA * (T[0] - SHED) * dt
        rows.append((t, T[0], T[m60], T[idx].max()))
        if post and T[0] > POST - .5 and t_air is None: t_air = t - t_first
        if post and T[m60] >= POST - 2 and reach is None: reach = t - t_first
        if reach is not None and t - t_first > reach + HOLD_H: break
    E["stored"] = float((Cn * (T - start)).sum())
    E["error"] = (E["heater"] + E["cure"] - E["loss"] - E["vent"] - E["stored"]) / max(E["heater"] + E["cure"], 1)
    L = np.array(rows); one = L[:, 0] <= t_first
    peak = lambda s: float(L[s, 3].max()) if s.any() else None
    return dict(E=E, reach=reach, t_air=t_air, C=Cn.sum(), top1=peak(one), top2=peak(~one), mid=T[m60], kwh=E["heater"] / 3.6e6, hours=t,
                lag=float((L[:, 1] - L[:, 2]).max()))


def main():
    ok = lambda b: "PASS" if b else "FAIL"
    print(f"Casting {VOL*1000:.2f} L: {A_THICK:.3f} m2 at 60 mm, {A_CAST-A_THICK:.3f} m2 at 30 mm; "
          f"{VOL*2240:.0f} to {VOL*2320:.0f} kg. Steel plate {STEEL:.1f} kg. Mould board {WOOD*RHO_WOOD:.0f} kg")
    print(f"\n(a) Steady loss in a {SHED:.0f} C shed, W (low / middle / high). Pass: the high case is under {HEATER[0]:.0f} W. Ramp: 276 W more (99 kJ/K, Checks)")
    for name, tent, kw in OPTIONS:
        u = [ua(tent, c, **kw) for c in CASE]
        l20, l50 = [x * (FIRST - SHED) for x in u], [x * (POST - SHED) for x in u]
        print(f"  {name:32s} 20 C: {l20[0]:4.0f} /{l20[1]:4.0f} /{l20[2]:4.0f} {ok(l20[2] < HEATER[0])}   50 C: {l50[0]:4.0f} /{l50[1]:4.0f} /{l50[2]:4.0f} "
              f"{ok(l50[2] < HEATER[0])}   heater needed for the 10 C/h ramp {l50[1] + 276:.0f} / {l50[2] + 276:.0f}   500 W stuck on: air {SHED + 500 / u[1]:.0f} C")
    print("\n(b) Post-cure from 20 C, thermostat +10 C/h to 50 C, no curing heat counted. Ends 16 h after the middle passes 48 C (max 160 h)")
    for name, tent, kw in OPTIONS:
        for c, p, raised, h in (("mid", 500, True, 1 / R_IN), ("high", 460, False, 5.0)):      # high: mould flat on the floor, film 5 (ASSUMED)
            r = run(ua(tent, c, **kw), p, raised=raised, h_air=h, t_first=0.0, mat=c)
            s = f"air 50 C after {r['t_air']:.1f} h, " if r["t_air"] else "air never at 50 C, "
            s += f"middle 48 C after {r['reach']:.1f} h, total {r['hours']:.0f} h, {r['kwh']:.1f} kWh" if r["reach"] else f"middle ends at {r['mid']:.0f} C"
            print(f"  {name:32s} {c:4s} {ok(r['reach'])}  {s}; largest air-to-middle gap {r['lag']:.0f} C; energy error {r['E']['error']:.0e}")
    print("\n(c) Self-heating, hottest point, C (low / middle / high). First cure 48 h, then post-cure. curing-heat.md: 40 = open the tent, 60 = too hot")
    pir = dict(wall_pir=.05, floor_pir=.05)
    for label, kw, vent in (("Card, closed", {}, False), ("50 mm PIR, closed", pir, False), ("50 mm PIR, opened: air held at 20 C", pir, True)):
        out = []
        for c, uc, raised, h in (("low", "high", True, 1 / R_IN), ("mid", "mid", True, 1 / R_IN), ("high", "low", False, 5.0)):
            r, r2 = (run(ua(SMALL, uc, **kw), 500, mat=c, kin=KIN[c], raised=raised, h_air=h, vent=vent, cap=x) for x in (False, True))
            out.append((r["top1"], max(r["top2"], r2["top2"]), abs(r["E"]["error"])))
        print(f"  {label:36s} first cure {' / '.join(f'{o[0]:.0f}' for o in out)} {ok(out[2][0] < 60)}   post-cure {' / '.join(f'{o[1]:.0f}' for o in out)}"
              f"   energy error {max(o[2] for o in out):.0e}")
    print("  High case with the PIR tent opened, one thing changed at a time (first cure, hottest point):")
    lo = (2240, 1.5, 850, .10, 509e3)
    for label, m, kin, raised, h in (("all high", MAT["high"], KIN["high"], False, 5.0), ("on battens, film 0.13", MAT["high"], KIN["high"], True, 1 / R_IN),
                                     ("10 % binder", lo, KIN["high"], False, 5.0), ("400 kJ/kg", MAT["high"][:4] + (400e3,), KIN["high"], False, 5.0),
                                     ("speed-up with heat 55 kJ/mol", MAT["high"], KIN["high"][:3] + (EA_LOW,), False, 5.0),
                                     ("battens and 55 kJ/mol", MAT["high"], KIN["high"][:3] + (EA_LOW,), True, 1 / R_IN),
                                     ("battens, 55 kJ/mol, 10 % binder", lo, KIN["high"][:3] + (EA_LOW,), True, 1 / R_IN)):
        MAT["try"] = m
        print(f"    {label:34s} {run(ua(SMALL, 'low', **pir), 500, mat='try', kin=kin, raised=raised, h_air=h, vent=True)['top1']:.0f} C")
    print("\nChecks")
    rho, k, c, w, H = MAT["high"]
    print(f"  No heat loss, casting alone, by hand: {w} x {H/1000:.0f} / {c/1000} = {w*H/c:.0f} C rise")
    r = run(0, 0, mat="high", kin=KIN["high"], adiabatic=True, t_first=1e9)
    print(f"  Curing heat {r['E']['cure']/1e6:.3f} MJ (by hand {VOL*rho:.1f} kg x {w} x {H/1e6} = {VOL*rho*w*H/1e6:.3f}), stored {r['E']['stored']/1e6:.3f} MJ")
    u = ua(SMALL, "mid", **pir)
    a, b = run(u, 500, t_first=0.0), run(u, 500, t_first=0.0, dt=20.0, dx=0.0025)
    print(f"  Finer steps (20 s, 2.5 mm) move the time to 48 C from {a['reach']:.2f} to {b['reach']:.2f} h")
    print(f"  Heat capacity in the tent {a['C']/1000:.0f} kJ/K: {a['C']*RAMP/3600:.0f} W for 10 C/h. Ea from the sheet {EA_SHEET/1000:.0f} kJ/mol. Foil film {R_FOIL:.2f} m2K/W")


if __name__ == "__main__":
    main()
