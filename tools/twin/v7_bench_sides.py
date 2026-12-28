"""Bench of v7: do plywood sides hold it against racking as well as the two diagonal braces they replace (D-567)? Calculated, not measured.

    python -X utf8 tools/twin/v7_bench_sides.py

Both are held by wood screws, and the screws give far more than the timber or the board. Slip of one screw: EC5, Kser = rho^1.5 d / 23.
ASSUMED: C16 timber and plywood at 370 kg/m3 (plywood is denser: safe side), braces 5 mm screws and three at each end, boards 4 mm screws every 150."""
import math, sys
K = lambda d, rho=370.: rho**1.5*d/23            # N/mm for one screw


def brace(b, h, L, n=3, d=5.):
    """N/mm at the top of the frame. b, h: width and height it spans; L: its length."""
    c = b/math.hypot(b, h); ends = n*K(d)/2; bar = 8000*38*63/L
    return c*c/(1/ends + 1/bar)


def board(b, h, t=12., s=150., d=4., G=350.):
    """N/mm. The shear per mm of edge is F/b; every screw takes s of it, along all four edges."""
    screws = 2*(1 + h/b)*s/(b*K(d)); shear = h/(G*b*t)
    return 1/(screws + shear)


if __name__ == "__main__":
    ok = True
    for n, br, bo in (("back", brace(871, 484, 996), board(1047, 663)), ("left side", brace(518, 502, 721), board(898, 663))):
        good = bo >= br; ok &= good; print("  %-10s brace %5.0f N/mm, 12 ply board %5.0f N/mm   %s" % (n, br, bo, "ok" if good else "WEAKER"))
        s = next((s for s in range(150, 39, -10) if board(*((1047, 663) if n == "back" else (898, 663)), s=s) >= br), None); print("             as stiff as the brace with a screw every %s" % s)
    print("PASS" if ok else "FAIL"); sys.exit(not ok)
