"""Motor torque against speed for X, Y and Z (docs/must-verify.md 1.4 and 2.1). Run: python -X utf8 tools/twin/motors.py

Torque curves: the maker's own points, read 25 Dec 2026 from the product pages on stepperonline.co.uk ("Speed-torque curve",
pull-out torque, N cm). Weights: part volumes read from Type_0_v6.1 on 25 Dec 2026 times the density of the real material.
"""
from math import pi
G = 9.81
RPM = range(100, 1600, 100)
CURVES = {  # name: (curve in N cm, share of it used, why)
    "24HS40-5004D-E1000 (X, Y1, Y2)": ([259, 225, 222, 181, 161, 139, 124, 111, 97, 90, 69, 63, 67, 57, 52], 1.0,
        "curve taken at 36 V and 4 A peak; the machine gives 43 V or more and 5 A, so the real motor has more"),
    "24HS34-5004D-E1000-B280 (Z, out of stock)": ([170, 162, 159, 146, 148, 130, 129, 107, 105, 102, 95, 85, 72, 74, 76], 0.90,
        "curve taken with the same CL57T drive at 48 V and 5 A RMS; cut to 43/48 for our voltage"),
    "24E1KBK20-30 (Z, in stock)": ([240, 205, 188, 118, 105, 92, 79, 72, 62, 55, 41, 40, 40, 30, 28], 1.0,
        "curve taken with a small DM556T drive at 24 V and 4 A peak: far below what the machine gives"),
}
AL, ST, PETG = 2.7e-3, 7.85e-3, 1.27e-3   # kg/cm3
Z = {"spindle (Jianken, about)": 8.0, "clamp": 443 * AL, "tram plate": 175 * AL, "coolant ring": 142 * PETG, "4 HGH15": 136 * ST,
     "nut and block": 39 * AL + 12 * ST, "holder and tool, ASSUMED": 0.5, "hoses and cable, ASSUMED": 1.0}
X = {"steel Z plate": 622 * ST, "2 HGR15 rails": 130 * ST, "Z screw": 40 * ST, "HM10-60": 86 * ST, "Z motor (maker)": 1.95, "BF10": 0.2,
     "X roller plates": 633 * AL, "X roller bottom": 74 * ST, "4 HGW20": 310 * ST, "X nut": 43 * ST, "chain, cables, screws, ASSUMED": 2.5}
Y = {"gantry tube": 2827 * ST, "2 X rails": 362 * ST, "X screw": 136 * ST, "X motor mount and risers": 107 * ST + 216 * AL, "X motor, ASSUMED": 2.5,
     "tube end plates": 120 * ST, "BF12, coupling": 0.45, "Y roller plates": 1142 * AL, "4 HGW20": 308 * ST, "2 Y nuts": 86 * ST,
     "chain, cables, screws, ASSUMED": 4.5}
MZ, MX, MY = sum(Z.values()), sum(Z.values()) + sum(X.values()), sum(Z.values()) + sum(X.values()) + sum(Y.values())
# worst share of one Y motor: spindle at X 225 of rails 730 apart (inside faces of the screws)
SHARE = 0.5 + 225 / 730
ACC, ETA = 0.2, 0.9                # m/s2 (type0.ini), ball screw efficiency
DRAG = 0.15                        # Nm, preloaded double nut + bearings + belt, ASSUMED high
RAIL = 0.01                        # rail friction incl. seals, share of weight, plus 20 N, ASSUMED high
J_ROT = {"XY": 1.08e-4, "Z": 0.84e-4}  # kg m2, maker's drawings
MARGIN = 2.0                       # usual stepper rule: use at most half the pull-out torque


def need(m, lead, force, j, up=0.0):
    k = lead / (2 * pi)
    return j * ACC / k + k / ETA * (m * (ACC + up * G) + RAIL * m * G + 20 + force) + DRAG


def at(name, rpm):
    c, share, _ = CURVES[name]
    p = (min(max(rpm, 100), 1500) - 100) / 100; i = min(int(p), 13)
    return (c[i] + (c[i + 1] - c[i]) * (p - i)) / 100 * share


def main():
    print(f"Moving weight: Z {MZ:.1f} kg, X {MX:.1f} kg, Y {MY:.1f} kg (older notes said 45 to 55 for Y)")
    screw = {"X": 0.5 * 136 * ST * 0.008**2, "Z": 0.5 * 40 * ST * 0.006**2}
    xy, zo, zn = CURVES
    pulleys = 2 * 1.5e-5
    axes = [("2.1", "X", xy, 0.005, MX, 300, J_ROT["XY"] + screw["X"] + 1e-5, 0),
            ("2.1", "Y, worse motor", xy, 0.005, MY * 0 + SHARE * MX + (MY - MX) / 2, 300 * SHARE, J_ROT["XY"] + screw["X"] + pulleys, 0),
            ("1.4", "Z", zo, 0.004, MZ, 500, J_ROT["Z"] + screw["Z"] + 1e-5, 1), ("1.4", "Z", zn, 0.004, MZ, 500, J_ROT["Z"] + screw["Z"] + 1e-5, 1)]
    good = True
    for line, ax, mot, lead, m, f, j, up in axes:
        print(f"\n{ax}: {mot}\n   {CURVES[mot][2]}")
        # Z never goes over 2 m/min (type0.ini). 1 m/min is 0.17 mm a turn at the spindle's lowest speed, 6,000 rpm
        cases = ((("rapid 2 m/min", 2, 0), ("drill 1 m/min", 1, 500), ("ramp 2 m/min", 2, 150)) if ax == "Z" else
                 (("rapid 2 m/min", 2, 0), ("cut 2 m/min", 2, f), ("cut 3.5 m/min", 3.5, f), ("rapid 5 m/min", 5, 0)))
        for what, v, force in cases:
            rpm = v / 60 / lead * 60; t, a = need(m, lead, force, j, up), at(mot, rpm)
            ok = a / t >= MARGIN; good &= ok
            print(f"   {'PASS' if ok else 'FAIL'} {line} {what:14} {rpm:5.0f} rpm: needs {t:.2f} Nm{f' with {force:.0f} N of cutting' if force else ''}, has {a:.2f} Nm, {a / t:.1f} times")
        for force, w in ((f, "cutting"), (0, "rapid")):
            top = max((r for r in range(100, 1501, 10) if at(mot, r) >= MARGIN * need(m, lead, force, j, up)), default=0)
            print(f"   fastest {w} with {MARGIN:.0f} times in hand: {top * lead:.1f} m/min{' (end of the curve)' if top == 1500 else ''}")
        r = 3.5 / lead; k = lead / 2 / pi
        if ax != 'Z': print(f"   most cutting force at 3.5 m/min before it slips: {(at(mot, r) - need(m, lead, 0, j, up)) * ETA / k:.0f} N")
    t = need(MZ, 0.004, 500, axes[2][6], 1); a = at(zo, 250) / 1.41
    print(f"\n   NOTE 1.4 if the drive's 5 A setting is a peak value, the out-of-stock Z motor has {a:.2f} Nm for drilling: {a / t:.1f} times what is needed, not 2")
    hold = MZ * G * 0.004 / 2 / pi
    print(f"\n   {'PASS' if hold * MARGIN < 2.0 else 'FAIL'} 1.4 Z brake: the weight turns the screw with {hold:.2f} Nm at most; brakes hold 2.8 Nm (old) and 2.0 Nm (in stock)")
    print("   NOT PROVED here: 1.4 motor holes on 50 against 49.5 in the real mount (a fit question), and 'in stock' on the day")
    return 0 if good else 1


if __name__ == "__main__":
    raise SystemExit(main())
