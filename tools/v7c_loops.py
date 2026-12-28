"""v7C: the two hanging cable loops of the Y axis (D-547) inside the narrower right cover (D-565): room and tightest bend over the whole Y travel.

    python -X utf8 tools/v7c_loops.py            # reads the boxes of the open Type_0_v7C, changes nothing; about half a minute
    python -X utf8 tools/v7c_loops.py BOXES.json # boxes exported before (tools/fusion/v7c_boxes.py)

Two bundles of 32, X 442 (signal) and 482 (power, hoses), hung between a fixed clamp at Y 665 and one on the gantry
at Y 515 (gantry at the back), both at Z 420. D-547 had 690, 540 and 430: there the loop met the signal cables going up behind it, and the belt cover.
Shape and sums of tools/v6_hanging_loop.py. Stops with FAIL if anything is nearer than 5 (also above the clamps), or a bend is under 72 (the hose maker's figure).
ASSUMED: bundle size, weight and stiffness (0.01 to 0.05 N m2 is tried); the hose test of D-547 still decides. NOT covered: the clamps' brackets, and how the
lines get from their holes in the bench (Y 722 to 748) up and over into the fixed clamp."""
import json, pathlib, sys, tempfile
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parents[1]; sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "tools/fusion")]
import v6_hanging_loop as H, v7c_travel as V
YF, YM, ZC, TRAVEL, DIA, KG, LENGTHS, EIS = 665., 515., 420., 452., 32., .65, (735, 740, 750, 760), (.01e6, .033e6, .05e6)

def main(f=None, quiet=False):
    if not f:
        import v7c_boxes; f = str(pathlib.Path(tempfile.mkdtemp()) / "now.json"); v7c_boxes.export(f)
    over = min([q[7] for q in json.load(open(f, encoding="utf-8")) if q[2] and q[7] >= ZC and q[3] < 498 and q[4] > 426 and q[5] < YF+16 and q[6] > YM-16-TRAVEL] or [999]) - ZC
    rows = V.pieces([q for q in json.load(open(f, encoding="utf-8")) if q[2]]); st, mv = [], []
    for q in rows:
        l = q[3:9]
        if l[1] < 380 or l[0] > 530 or l[5] < -1 or l[4] >= ZC: continue          # what is above the clamps is measured straight up (over): the bundles leave them downwards
        if q[1].startswith("Cable ") and l[4] > 350: continue          # the last piece, where the bundles go over into the clamp
        (mv if V.group(q[0], q[1], l) == "Y" else st).append((q[1], l))
    S, M = [([n for n, _ in L], np.array([l for _, l in L], float)) for L in (st, mv)]; ok = False; T = np.linspace(0, TRAVEL, 15); shapes = {}
    for L in LENGTHS:
        for EI in EIS:
            g = None
            for t in T:
                o, x, z, r, g = H.shape(YF-YM+t, L, EI, KG, g); shapes[L, EI, t] = (o, x, z, r)
    for L in LENGTHS:
        line = []; good = True
        for X in (442., 482.):
            gap, R, low, conv = (1e9, ""), 1e9, 1e9, True
            for EI in EIS:
                for t in T:
                    o, x, z, r = shapes[L, EI, t]; conv &= bool(o); R = min(R, r); low = min(low, ZC+z.min()-DIA/2); Q = M[1].copy(); Q[:, 2:4] -= t
                    gap = min(gap, H.nearest(X, YF-x, ZC+z, *S), H.nearest(X, YF-x, ZC+z, M[0], Q))
            line.append("X %d: room %.1f (%s), bend %.0f, lowest Z %.0f%s" % (X, gap[0]-DIA/2, gap[1][:34], R, low, "" if conv else ", not converged")); good &= gap[0]-DIA/2 >= 5 and over >= 5 and R >= 72 and conv
        if not quiet: print("  %d free: %s   %s" % (L, "good" if good else "no", " | ".join(line))); ok |= good
    if quiet: return ok, over
    print("  above the clamps: %.0f free" % over); print("PASS: a free length fits" if ok else "FAIL: no free length fits"); return ok

if __name__ == "__main__": sys.exit(0 if main(*sys.argv[1:2]) else 1)
