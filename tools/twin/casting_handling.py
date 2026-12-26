"""Casting: air under the steel plate (3.5), lifting and turning (3.8), coolant to the drain and the seam (3.9) of docs/must-verify.md.
Run: python -X utf8 tools/twin/casting_handling.py     ASSUMED values are marked. Sources and result:
docs/superpowers/specs/2026-12-26-casting-handling.md. Machine axes: X across, Y front to back, Z up; mm in the tables, SI in the sums."""
from math import pi, sqrt, radians, tan, atan, degrees, hypot
G = 9.81
fails = []
def check(name, ok, text):
    print(f"  {'PASS' if ok else 'FAIL'}  {name}: {text}")
    if not ok: fails.append(name)

# ---------- geometry, cad/v6/v61_round_faces_2026-12-26.json.gz (bodies 0, 3, 184 to 202, 1141, 1142) ----------
W, D = 650, 710                                  # casting X +-325, Y 0 to 710, Z 80 to 140
V_EG, V_PLATE, V_TUBES = 19671333e-9, 3429879e-9, (1649241 + 1648739) * 1e-9     # m3
RHO, STEEL = 2320, 7850                          # eg-mix-test-plan.md:35, void free (the heaviest); steel
DRAIN = (0, 660, 25)
STUDS = [(x, 120) for x in (-180, 180)] + [(x, 80) for x in (-60, 60)] + [(x, 260) for x in (-180, -60, 60, 180)] + \
        [(x, y) for x in (-200, 200) for y in (480, 620)]          # 1 and 4 moved to Y 120 (must-verify 3.1)
RACK = [(s * x, y) for s in (-1, 1) for x in (195, 231.5) for y in (335, 655)]   # 5.5 holes through plate and casting (cylinder mounts)
Z_FRONT, Z_LOW, Y_LOW = 122, 110, 660            # floor; hole edges at X 231.5 end at Z 115.96 (Y 335) and 110.14 (Y 655)
SLOPE = (Z_FRONT - Z_LOW) / Y_LOW
floor = lambda y: max(Z_LOW, Z_FRONT - SLOPE * y)

def air():
    print("3.5  air under the plate (cast upside down, plate laid last on the open face: D-383, D-204)")
    area = W * D - pi * DRAIN[2] ** 2
    inside = lambda pts: [(x, y) for x, y in pts if abs(x) < W / 2]
    grid = [(x, y) for x in range(-320, 321, 5) for y in range(5, 706, 5)]
    far = lambda v: max(min(hypot(x - a, y - b) for a, b in v) for x, y in grid)
    have = inside(RACK)
    print(f"  holes over the mix now: {len(have)} of 5.5 mm, all at Y 335 and 655, and the 50 drain (filled by its former). The 20 screw and 4 cable holes are outside X 325")
    vents = [(x, y) for x in (-244, -81, 81, 244) for y in (71, 213, 355, 497, 639)]
    r0, r1 = far(have), far(vents)
    near = min(min(hypot(x - a, y - b) for a, b in STUDS + RACK) for x, y in vents)
    p = V_PLATE * STEEL * G / (W * D * 1e-6)
    t = lambda r, h, mu: 6 * mu * (r / 1000) ** 2 / (h ** 2 * p) / 60     # min; slurry moving r through a gap h under the plate's weight
    print(f"  plate weight {p:.0f} Pa. Minutes to push air out through a 0.5 mm wet layer: neat resin 0.25 Pa s / filled 25 Pa s (100 times, ASSUMED)")
    for n, r in (("as drawn", r0), ("20 vents", r1)):
        print(f"    {n:9s} farthest point {r:3.0f} mm from a hole: {t(r,.5e-3,.25):6.1f} / {t(r,.5e-3,25):6.0f} min")
    check("as drawn, air out within the 260 min the resin is liquid", t(r0, .5e-3, 25) <= 260, f"{t(r0,.5e-3,25):.0f} min")
    check("20 vents of 8 mm, 4 x 5 grid, 163 x 142 apart", t(r1, .5e-3, 25) <= 260, f"{t(r1,.5e-3,25):.0f} min; nearest stud or mount hole {near:.0f} mm centre to centre")
    print(f"  bond area {area/100:.0f} cm2. One bubble 100 across costs {pi*50**2/area*100:.1f} %; one whole vent cell {W*D/20/area*100:.1f} %; the front {(335-0)*W/area*100:.0f} % has no hole now; the 20 vents cost {20*pi*16/area*100:.2f} %")
    print(f"  resin under the full plate weight could rise {p/(1100*G)*1000:.0f} mm, more than the 6 plate: it will show in the holes, and can overflow\n")

def lift():
    print("3.8  weight, centre of gravity, people")
    # casting from blocks: floor, fixture plinth, two rack plinths, less the drain (v6_sump_sketch.py:94, 100)
    blocks = []
    for i in range(710):
        y = i + .5; z = floor(y)
        w = [(650, 80, z)]
        if 45 < y < 325: w.append((450, z, 140))
        if 325 < y < 680: w.append((130, z, 140))
        blocks += [(a * (b2 - b1) * 1e-9, y, (b1 + b2) / 2) for a, b1, b2 in w]
    blocks.append((-pi * 25 ** 2 * 30e-9, 660, 95))
    v = sum(b[0] for b in blocks)
    cy, cz = (sum(b[0] * b[k] for b in blocks) / v for k in (1, 2))
    m, mp, mt = V_EG * RHO, V_PLATE * STEEL, V_TUBES * STEEL
    lo, hi = 1.28 * .018 * 600, 1.28 * .018 * 800 + 1.220 * .607 * .012 * 800      # F10 boards; hi adds the whole MDF sheet, 800 kg/m3
    print(f"  block model {v*1e3:.2f} L against {V_EG*1e3:.2f} L in Fusion ({(v/V_EG-1)*100:+.1f} %): centre of gravity good to a few mm")
    st = [("casting alone", [(m, cy, cz)])]
    st.append(("with the plate (they come out as one)", st[0][1] + [(mp, 355, 77)]))
    st.append(("with the plate and Y tubes", st[1][1] + [(mt, 355, 140)]))
    tot = {}
    for n, parts in st:
        M = sum(p[0] for p in parts); tot[n] = M
        print(f"  {n:38s} {M:5.1f} kg at X 0, Y {sum(p[0]*p[1] for p in parts)/M:.0f}, Z {sum(p[0]*p[2] for p in parts)/M:.0f}")
    M = m + mp
    print(f"  {'in the mould, with the plate':38s} {M+lo:.0f} to {M+hi:.0f} kg (boards {lo:.0f} to {hi:.0f} kg)")
    team = lambda n, kg: .85 * n * kg                                   # HSE L23 para 148
    print("  HSE figures, load close to the body: knuckle height 25 kg (men) 16 (women); near the floor 10 and 7; men 20 just above mid lower leg. Team: 85 % of the sum")
    for n in (2, 4):
        print(f"    {n} people: {team(n,25):.1f} / {team(n,16):.1f} kg at knuckle height, {team(n,10):.1f} / {team(n,7):.1f} near the floor")
    check("two people lift casting + plate", M <= team(2, 25), f"{M:.1f} kg against {team(2,25):.1f}")
    check("four men carry casting + plate at knuckle height", M <= team(4, 25), f"{M:.1f} kg against {team(4,25):.0f}")
    check("four people carry it with the tubes on", M + mt <= team(4, 25), f"{M+mt:.1f} kg against {team(4,25):.0f}")

    print("\n  Fixings. M6 screw 20.1 mm2, 580 MPa proof (8.8); wood 2.2 MPa across the grain (C16); neither page opened")
    bolt = 20.1 * 580
    wood = lambda d: pi / 4 * (d ** 2 - 6.6 ** 2) * 2.2
    N = M * G
    lever = 400; f = N * 405 / (810 + lever)                             # tilt about the plate's long edge, X -405
    check("way 1: two people tilt it over the plate's long edge, levers 400 long", f / G <= team(2, 25), f"{f:.0f} N = {f/G:.1f} kg in all at the start, {N/2/G:.1f} kg with no levers; two women {team(2,16):.1f}")
    check("way 1 started on the floor", f / G <= team(2, 10), f"{f/G:.1f} kg against {team(2,10):.1f}; needs levers {N*405/(team(2,10)*G)-810:.0f} long, or start above mid lower leg, where two men may lift {team(2,20):.0f}")
    s1 = f / 2 * (1 + (lever + 40) / 770)                                # batten: hand at 805, screw at 365, bears at -405
    two = N / 2
    for n, s in (("way 1, screw nearest the hands", s1), ("way 2, four carry by 2 battens, 4 screws, only 2 bearing", two)):
        check(f"{n}, 12 mm washer", wood(12) / s >= 2, f"{s:.0f} N; steel factor {bolt/s:.0f}, wood {wood(12)/s:.2f}")
        check(f"{n}, 25 mm washer", wood(25) / s >= 2, f"wood {wood(25)/s:.1f}")
    b = two * 1.11 / 8 / (63 * 38 ** 2 / 6 * 1e-9) / 1e6
    check("way 2, batten 38 x 63 flat, 1,110 between hands", 16 / b >= 2, f"{b:.1f} MPa of 16, factor {16/b:.1f}, plate stiffness left out")
    hang = m * G
    print(f"  casting hanging under the plate: {hang:.0f} N, {hang/12:.0f} N per stud, or {hang/(W*D*1e-6)/1000:.1f} kPa on the bond")
    strip = .5 * pi * 5.35 * 6 * .58 * 235
    print(f"  hoist on the tubes: plate and casting hang on 20 M6 x 12 (X25): {N/20:.0f} N each, {N/4:.0f} N if only 4 bear; thread in the 6 mm wall {strip/1000:.1f} kN, factor {strip/(N/4):.0f}\n")
    return M

def film(q, s, nu):                              # m2/s per metre of width -> depth, the larger of laminar film and Manning n 0.015 (ASSUMED)
    return max((3 * nu * q / (G * s)) ** (1 / 3), (q * .015 / sqrt(s)) ** .6)

def water():
    print("3.9  coolant")
    print(f"  floor drawn Z {Z_FRONT} to {Z_LOW} over {Y_LOW}: {SLOPE*100:.2f} % ({degrees(atan(SLOPE)):.2f} deg), then LEVEL: the drain recess rim (X +-36, Y 624 to 696) is a full circle at Z 110")
    trough, gap, run = .0918, .030, .189         # X 225 to 316.8; behind the rack plinths Y 680 to 710 (sketch v6_sump_sketch.py:100, not read from Fusion); X 225 to 36
    wall = .025                                  # the same with a 5 mm rear wall inside Y 710
    for name, lpm in (("4 L/min (D-509)", 4), ("12 L/min, three times", 12)):
        Q = lpm / 60000
        for share, w in ((.5, "half each side"), (1, "all down one side")):
            q = Q * share
            h1 = film(q / trough, SLOPE, 1e-6)
            hc = ((q / wall) ** 2 / G) ** (1 / 3)
            h, n = hc, 400                       # level reach: march upstream from critical depth at the drain recess
            for _ in range(n):
                sf = max((q / wall) ** 2 * .015 ** 2 / h ** (10 / 3), 3e-6 * (q / wall) / (G * h ** 3))
                fr = (q / wall) ** 2 / (G * h ** 3)
                h += sf / max(1 - fr, .05) * run / n
            print(f"  {name}, {w}: {h1*1e3:.1f} mm in the side trough, {h*1e3:.1f} mm in the back corner, {hc*1e3:.1f} mm at the drain edge")
            if lpm == 4 and share == 1: corner = h
        weir = (Q / (1.7 * pi * .070)) ** (2 / 3); pipe = (Q / (.6 * pi / 4 * .037 ** 2)) ** 2 / 2 / G
        holes = (Q / (.6 * 37 * pi / 4 * .004 ** 2)) ** 2 / 2 / G
        print(f"    strainer with half its holes blocked: {holes*4e3:.0f} mm")
        print(f"    drain: {weir*1e3:.1f} mm over the 70 rim, {holes*1e3:.1f} mm to pass 37 strainer holes of 4 mm, {pipe*1e3:.1f} mm for the 37 bore pipe")
    check("floor falls to the drain along the side troughs", SLOPE > .01, f"{SLOPE*100:.2f} %, D-397 asks 1 to 2 %")
    check("floor falls to the drain all the way", False, "level behind the rack plinths, 189 mm each side; and across the front of the fixture plinth, 225 mm each side")
    print(f"  tilt that cancels the slope: {SLOPE*1000:.0f} mm/m, back higher than front by {SLOPE*D:.1f} mm over {D}. Side tilt of 1 mm/m leaves {.281*1:.2f} mm in the low back corner")
    bow = 4 * .447 / 625 * 100
    print(f"  bow along the rails, worst 0.447 over 625: takes {bow:.2f} % off at the back end, {SLOPE*100-bow:.2f} % left")
    check("slope still over 1 % with the worst bow", SLOPE * 100 - bow > 1, f"{SLOPE*100-bow:.2f} %")

    print("\n  Silicone seam: 5 mm foam PVC (N02) against the casting")
    move = lambda a, L: a * 10 * L
    shear = [move(a, L) for a, L in ((54e-6 - 22e-6, 355), (110e-6 - 14e-6, 355), (110e-6 - 14e-6, 710))]
    lean = 4 * .07 * (650 / 450) ** 2 / 650 * (160 - 110)
    first = .017 * (160 - 110)
    print(f"  10 K: slides {shear[0]:.2f} to {shear[1]:.2f} mm (held in the middle), {shear[2]:.2f} if held at one end; opens {lean:.2f} mm as the base bows")
    print(f"  if sealed BEFORE the 50 C cure: the worst lean, 17 mrad, moves the shield foot {first:.2f} mm")
    total = hypot(shear[2], lean)
    for bead in (0, 1, 6):
        need = total / .25
        check(f"joint {bead} mm wide at 25 %", bead >= need, f"moves {total:.2f} mm, needs {need:.1f} mm if all of it is taken as opening")
    check("6 mm joint, sealed before the cure", 6 >= (first + total) / .25, f"needs {(first+total)/.25:.1f} mm")
    return corner

if __name__ == "__main__":
    air(); lift(); water()
    q = 4 / 60000 / .0918
    print(f"\nHand check: film (3 x 1e-6 x {q:.3e} / (9.81 x {SLOPE:.5f}))^(1/3) = {(3e-6*q/(G*SLOPE))**(1/3)*1e3:.2f} mm; Manning ({q:.3e} x 0.015 / {sqrt(SLOPE):.4f})^0.6 = {(q*.015/sqrt(SLOPE))**.6*1e3:.2f} mm")
    print(f"\n{len(fails)} fail: " + "; ".join(fails))
