"""Bolted joints of the final v7 with the bolts as drawn: bed, beam to Y rollers, printed end caps with their rods.

    python -X utf8 tools/twin/v7_joints.py       # a few seconds; um at 200 N at the tool, then slip and gap checks

Two limits for every joint. Soft: load passes at the bolts only, so the bolt stretches and both tube walls bend between their webs (FD plate, edges hinged).
Stiff: faces stay pressed together, load passes where the webs cross (walls held, v7_final.py's old figures). A tightened joint lies between.
New against v7_final.py: the bed's joints were hinge or weld without own give, X of the bed was left out, risers did not rack, beam to roller was ASSUMED 1e9.
Not in it: sand in the tubes, the fixture plate bending. Calculated, nothing measured.
"""
import json, math, pathlib, sys
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import tool_deflection as td, v7_stiffness as v, v7_final as f, v7c_bed as vb   # noqa: E402,E401
E, G, F = 205e3, 79e3, 200.


def wall(b, t, pts, d, held=False, h=2.):
    """Compliance matrix (mm/N) of a tube wall between webs b apart, pushed square to it at pts (across, along) over a patch d wide."""
    L = 3*b; nx, ny = round(b/h)-1, round(L/h)-1; D = E*t**3/12/(1-.09)
    def lap(n): return sp.diags([1., -2., 1.], [-1, 0, 1], (n, n))/h**2
    A = sp.kron(lap(nx), sp.eye(ny)) + sp.kron(sp.eye(nx), lap(ny)); K = (A@A).tolil()
    if held:                                                    # no turning at the webs: mirror points
        for i in (0, nx-1):
            for j in range(ny): K[i*ny+j, i*ny+j] += 2/h**4
    x, y = np.meshgrid((np.arange(nx)+1)*h - b/2, (np.arange(ny)+1)*h - L/2, indexing="ij")
    q = np.array([((x-u)**2 + (y-w)**2 <= (d/2)**2).ravel()/max(1, ((x-u)**2 + (y-w)**2 <= (d/2)**2).sum()) for u, w in pts]).T
    return q.T @ sl.splu((K*D*h*h).tocsc()).solve(q)


def joint(pts, w1, w2, d, As, grip, head):
    """Soft stiffness of a bolted pair of walls. pts (x, y); w = (web distance, thickness, axis across the webs)."""
    C = np.eye(len(pts))*grip/(E*As)
    for b, t, ax in (w1, w2): C = C + wall(b, t, [(p[ax], p[1-ax]) for p in pts], head)
    K = np.linalg.inv(C); x, y = np.array(pts, float).T; o = np.ones(len(pts))
    return dict(z=o@K@o, rx=y@K@y, ry=x@K@x, K=K, pts=np.array(pts, float))


def frame(soft, J, arm=165+60, at=184.5):
    """Movement (mm/N, 3 x 3) of a point on the work, 60 above the fixture plate, against the Y tubes. Cross tubes 1 and 2, risers, joints; plate rigid."""
    xs = np.array([-365, -225, -175, -75, 0, 75, 175, 225, 365.]); n = len(xs); N = 2*n+1; K = np.zeros((6*N, 6*N))
    a1, i1 = vb.tube(80, 80, 4); a2, i2 = vb.tube(60, 60, 4); c = 70*a2/(a1+a2); both = i1+i2+a1*c**2+a2*(70-c)**2
    def add(i, j, k): ix = np.r_[6*i:6*i+6, 6*j:6*j+6]; K[np.ix_(ix, ix)] += k
    def spring(i, pi, j, pj, p, k):                              # k: 6 stiffnesses at p; j None = ground
        def T(q): r = np.array(p, float)-q; m = np.eye(6); m[:3, 3:] = [[0, r[2], -r[1]], [-r[2], 0, r[0]], [r[1], -r[0], 0]]; return m
        A = T(np.array(pi, float)); D = np.diag(k)
        if j is None: K[6*i:6*i+6, 6*i:6*i+6] += A.T@D@A; return
        B = np.hstack([A, -T(np.array(pj, float))]); add(i, j, B.T@D@B)
    plate = 2*n; P = (0, at, 152.5); e = J["end"]; big = 1e8
    rack = v.sway(60, 60, 4, 450)[0 if soft else 1]/4
    for m, yc in enumerate((85, 285)):
        for a in range(n-1):
            L = xs[a+1]-xs[a]; mid = abs(xs[a]+L/2) < 225; iy = (i1+i2 if soft else both) if mid else i1; iz = i1+i2 if mid else i1; A = a1; Jt = 4*76**4/(4*76/4)
            k = np.zeros((12, 12))
            for u, s in ((0, E*A/L), (3, G*Jt/L)): k[np.ix_([u, u+6], [u, u+6])] += s*np.array([[1, -1], [-1, 1]])
            for u, r, I, s in ((1, 5, iz, 1), (2, 4, iy, -1)):
                ph = 12*E*I/(G*2*4*76*L*L); q = E*I/(L**3*(1+ph)); ix = [u, r, u+6, r+6]
                k[np.ix_(ix, ix)] += q*np.array([[12, 6*L*s, -12, 6*L*s], [6*L*s, (4+ph)*L*L, -6*L*s, (2-ph)*L*L], [-12, -6*L*s, 12, -6*L*s], [6*L*s, (2-ph)*L*L, -6*L*s, (4+ph)*L*L]])
            add(m*n+a, m*n+a+1, k)
        for a in (0, n-1): spring(m*n+a, (xs[a], yc, 40), None, None, (xs[a], yc, 80), [big, big, e["z"], e["rx"], e["ry"], 1e10] if soft else [big]*3+[1e10]*3)
        for a in (2, 3, 5, 6):
            kz = 1/(1/J["riser"]["z"]+1/J["plate"]["z"]) if soft else big
            spring(m*n+a, (xs[a], yc, 40), plate, P, (xs[a], yc, 140), [big, rack, kz, 0, 0, 0])
    r = np.array([0, at, arm])-P; R = np.zeros((6*N, 3)); R[6*plate:6*plate+3] = np.eye(3); R[6*plate+3:] = np.array([[0, r[2], -r[1]], [-r[2], 0, r[0]], [r[1], -r[0], 0]]).T
    return R.T @ np.linalg.solve(K, R)


def top(j, soft, p):
    """Both beam to roller joints, turned into movement at the tool: 6 x 6. Rolling about Y is held by their distance, 730; racking in X is not."""
    if not soft: return td.comp(p, (0, 0, 0), [1/2/1e10]*3)
    return td.comp(p, (80**2/4/j["ry"]/2, 0, 1/2/j["z"]), (1/2/j["rx"], 1/(2*j["ry"]+2*j["z"]*365**2), 0))


def main():
    # the plate solver against the textbook: square-ended strip, point load in the middle, 0.01695 P b2/D hinged and 0.00722 held (Timoshenko)
    D = E*4**3/12/.91
    for held, k in ((False, .01695), (True, .00722)):
        q = wall(76, 4, [(0, 0)], 2, held)[0, 0]/(76**2/D); assert abs(q/k-1) < .05, (held, q, k)
    J = dict(end=joint([(x, y) for x in (-20, 20) for y in (-20, 20)], (76, 4, 1), (74, 6, 0), 8, 36.6, 8, 16),          # M8: cross tube roof, Y tube floor
             riser=joint([(0, -14), (0, 14)], (76, 4, 1), (56, 4, 1), 8, 36.6, 8, 13), plate=joint([(0, 0)], (56, 4, 1), (56, 40, 1), 8, 36.6, 29, 13),
             beam=joint([(-24, -37), (24, -37), (0, 0), (-24, 37), (24, 37)], (112, 8, 1), (76, 4, 0), 6, 20.1, 12, 10))        # M6: beam floor, roller roof
    # brace: angle 80x60x6 in front of the beam. Its foot, 30 out and 80 wide, bends; two M6 at Y 526 pull on the roller's roof
    toe = joint([(-24, 0), (24, 0)], (76, 4, 0), (1e3, 40, 1), 6, 20.1, 10, 10)["z"]; foot = 1/(1/toe+1/(3*E*80*6**3/12/30.5**3)); bare = J["beam"]["rx"]; J["beam"]["rx"] += foot*(616.5-526)**2
    print("brace  soft: %4.0f kN/mm at its toe; beam to roller about X %.1e without, %.1e with it" % (foot/1e3, bare, J["beam"]["rx"]))
    for n, j in J.items(): print("%-6s soft: %4.0f kN/mm up, %.1e Nmm/rad about X, %.1e about Y" % (n, j["z"]/1e3, j["rx"], j["ry"]))
    B = [np.diag(frame(s, J))*1e3*F for s in (True, False)]
    print("\nBed at the work, um at %d N, X Y Z: soft %s, stiff %s; before %s, %s (X left out)" % (F, *(b.round(1) for b in B), *(b.round(1) for b in v.bed("C"))))
    v.XLONG = 76.     # folded X motor (D-564): fixed bearing at X 431, was about 355 in the HM12-60. The belt, about 0.1 um more, is not in the sum (as on Y)
    pl = json.loads(f.OUT.read_text()); n = "printed caps (D-561)"; c1, c2, rise, slide, *_ = f.CASES[n]; c = (c1, c2); up = rise-slide
    lever = 527.3-(td.NOSE-td.STICK); q = f.bend(c, f.SLOT-up)/f.bend((527.3, 591.3), f.SLOT)/v.tram(c); tube, cap = v.sway(80, 80, 4, 150), 2*f.PETG*15; res = {}
    for hold in (1, 0):
        d = dict(v.M, z=c, lift=up, plate=n, tram=tuple(v.S12*q*(12/15)**3), rx=(tube[0]+hold*cap/10, tube[1]+hold*cap), ry=v.web(80, 4, 150)); old, new, part = [], [], []
        for a, s in enumerate((True, False)):
            for i in range(3):
                m = {k: u for k, u in v.move(d, s, i, pl).items() if not k.startswith("tool,")}; old.append(sum(m.values()))
                tip = td.chain(s, i, lift=up)[0]; C = top(J["beam"], s, (0, td.BY, 310)); w = [np.hstack([e, np.cross([0, td.AX, tip], e)]) for e in np.eye(3)]
                m["beam joints (ASSUMED)"] = np.array([x@C@x for x in w])*1e3*F; m["bed"] = B[a]; new.append(sum(m.values())); part.append(m["beam joints (ASSUMED)"])
        res[hold] = [np.array(x) for x in (old, new, part)]
    ref = 70.0
    print("\nWhole machine at the tool, um at 200 N, without the cutter: mean of six cases (range); last: mean of X and Y, against v7C's 70.0 and v6.1's 67.7")
    for hold in (1, 0):
        for t, a in zip(("as before", "joints drawn"), res[hold]):
            m = a[:, :2].mean(); print("  %-13s %-11s" % (t, "" if hold else "caps loose"), "  ".join("%s %4.1f (%2.0f to %3.0f)" % (k, a[:, j].mean(), a[:, j].min(), a[:, j].max()) for j, k in enumerate("XYZ")), "  %.1f  %+.0f %%  %+.0f %%" % (m, 100*(m/ref-1), 100*(m/67.7-1)))
    print("  of which beam to rollers, soft, top to bottom of travel:", res[1][2][:3].round(1).tolist())
    # slip and gap: the worst bolt against what holds it. mu 0.15 steel, 0.2 PETG (ASSUMED); tightened to 6 kN (M6 on thin walls), 16 kN (M8)
    print("\nSlip and gap, at 200 N and at 1000 N (a crash or a stuck cutter), tool at the lowest place")
    tip = 200-25.; ok = True
    for P in (200., 1000.):
        w = [np.hstack([e, np.cross([0, td.AX-td.BY, tip-310], e)])*P for e in np.eye(3)]; j = J["beam"]; y = j["pts"][:, 1]; worst = 0
        for q6 in w:                                              # X carriage at one end: one roller takes all
            t = j["K"]@(q6[2]/j["z"] + y*q6[3]/j["rx"]); worst = max(worst, abs(t).max())
        slip = P/(5*6000*.15); r = np.array([0, 0, 185.])
        e = J["end"]; up = P*(185/200)/2 + P/4; me = P*r[2]/4; ex, ey = e["pts"].T; tb = abs(e["K"]@(up/e["z"]*np.ones(4) + ex*me/e["ry"])).max(); sb = P/2/(4*16000*.15)
        share = cap/(tube[1]+cap); sc = P/2*share; hold = 4*800*.2
        rows = (("beam to roller, M6", worst, 6000., slip), ("cross tube to Y tube, M8", tb, 16000., sb), ("end caps on 4 rods at 800 N", 0, 1, sc/hold))
        for n_, t, pre, s in rows:
            bad = t > pre or s > 1; ok &= not (bad and P == 200.)
            print("  %4d N  %-28s %s slip force %3.0f %% of what friction holds%s" % (P, n_, "bolt load %4.0f of %5.0f N;" % (t, pre) if t else " "*28, 100*s, "  OVER" if bad else ""))
    print("  M6 rod on PETG: washer 12 across gives 79 mm2, so 800 N is 10 N/mm2 (creep limit ASSUMED); that is about 1 Nm on the nut")
    print("PASS: nothing slips or gaps at 200 N" if ok else "FAIL"); return ok


if __name__ == "__main__": sys.exit(not main())
