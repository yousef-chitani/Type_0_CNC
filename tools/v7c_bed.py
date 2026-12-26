"""v7C bolted steel bed: how far the fixture plate moves under a cutting force, against the v6.1 machine.

Hand calculation (beam theory), nothing measured. Two 80 x 80 cross tubes carry the fixture plate, each with
a 450 long 60 x 60 riser tube bolted on top: 60 tall keeps every v6.1 height. Two more cross tubes stand
behind them (rack and rear) and are left out here. Real joints lie between the two end cases and
between "riser slips" and "riser acts as one with the tube". Run: python -X utf8 tools/v7c_bed.py
"""
E = 210_000.0        # N/mm2, steel
SPAN = 730.0         # mm, centre to centre of the Y tubes (inner gap 650 + 80)
RISER = 450.0        # mm, riser length, same as the fixture plate in X
SPACING = 200.0      # mm, cross tube centres in Y (plate is 280 deep, tubes 80 wide)
ARM = 185.0          # mm, tool tip above the cross tube centre: 40 + 60 + 25 plate + 60 work
F = (20.0, 50.0, 200.0)
# v6.1 totals in Y at 20, 50, 200 N: docs/superpowers/specs/2026-12-26-tool-deflection.md and its correction
V61_Y = {20.0: (6, 20), 50.0: (16, 43), 200.0: (64, 173)}


def tube(w, h, t):
    """Area, and second moment for bending up and down, of a w wide, h tall tube (sharp corners)."""
    return w * h - (w - 2 * t) * (h - 2 * t), (w * h ** 3 - (w - 2 * t) * (h - 2 * t) ** 3) / 12


def centre_deflection(p, i_end, i_mid, fixed):
    """Centre load on a beam with a stiffer middle part; unit-load integration, fixed or pinned ends."""
    n = 4000
    dx = SPAN / n
    xs = [(k + 0.5) * dx for k in range(n)]
    ei = [E * (i_mid if abs(x - SPAN / 2) < RISER / 2 else i_end) for x in xs]
    m = [p * min(x, SPAN - x) / 2 for x in xs]
    if fixed:                                   # end moment that keeps the end slope at zero
        m0 = sum(a / b for a, b in zip(m, ei)) / sum(1 / b for b in ei)
        m = [a - m0 for a in m]
    u = [min(x, SPAN - x) / 2 for x in xs]
    return sum(a * c / b for a, b, c in zip(m, ei, u)) * dx


def bed(t):
    a1, i1 = tube(80, 80, t)                    # cross tube, the same both ways
    a2, i2 = tube(60, 60, 4)                    # riser, up and down
    i2s = tube(60, 60, 4)[1]                    # riser, sideways
    c = 70 * a2 / (a1 + a2)                     # centres are 40 + 30 = 70 apart
    joined = i1 + i2 + a1 * c ** 2 + a2 * (70 - c) ** 2     # tube and riser acting as one
    out = {}
    for name, mid, fixed in (("stiff", joined, True), ("soft", i1 + i2, False)):
        up = centre_deflection(1.0, i1, mid, fixed)         # mm per N on one tube
        side = centre_deflection(1.0, i1, i1 + i2s, fixed)
        tilt = 2 * up * (ARM / SPACING) ** 2                # a Y force at the tool tips the pair
        out[name] = (up / 2 * 1000, (side / 2 + tilt) * 1000, up * 1000)  # last: all on one tube
    return out


def main():
    # check against the textbook: plain pinned beam PL^3/48EI
    _, i = tube(80, 80, 4)
    assert abs(centre_deflection(200, i, i, False) / (200 * SPAN ** 3 / (48 * E * i)) - 1) < 1e-3
    assert abs(centre_deflection(200, i, i, True) / (200 * SPAN ** 3 / (192 * E * i)) - 1) < 1e-3
    for t in (4.0, 6.0):
        b = bed(t)
        print(f"80 x 80 x {t:g}: movement of the bed at the tool, micrometres, stiff to soft joints")
        for f in F:
            z = [b[k][0] * f for k in ("stiff", "soft")]
            y = [b[k][1] * f for k in ("stiff", "soft")]
            lo, hi = V61_Y[f]
            print(f"  {f:5.0f} N: Z {z[0]:.2f} to {z[1]:.2f}, Y {y[0]:.2f} to {y[1]:.2f}"
                  f"   (rest of the machine in Y: {lo} to {hi}); Z over the front tube"
                  f" {b['stiff'][2] * f:.2f} to {b['soft'][2] * f:.2f}")
    m = (3.24 * tube(80, 80, 4)[0] + 1.62 * tube(60, 60, 4)[0]) * 7.85e-3
    sand = (3.24 * 72 * 72 + 1.62 * 52 * 52) / 1e3 * 1.6
    print(f"mass: bed tubes {m:.0f} kg, dry sand in them {sand:.0f} kg; v6.1 casting and plate about 73 kg")


if __name__ == "__main__":
    main()
