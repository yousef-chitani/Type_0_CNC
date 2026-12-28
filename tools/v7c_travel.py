"""v7C, CAD task 9: does anything touch over the full travel? Boxes first (outside Fusion), then the few suspects on the real solids.

    python -X utf8 tools/v7c_travel.py            # reads the open Type_0_v7C (about a minute), changes nothing
    python -X utf8 tools/v7c_travel.py BOXES.json # boxes exported before (tools/fusion/v7c_boxes.py); solids still come from Fusion

Drawn: gantry at the back, X far left, Z up. Travel from there: X +452, Y -452 (2 more than the 450 asked for), Z -220.5
(the nose runs 35 to 255 above the plate; drawn it stands at 255.5, half a millimetre over its top limit, D-562). The rack stays
parked (its stroke: v7c_rack.py). Hoses and the hanging loop are not in the model; the bellows fold with the gantry (bellows()). Stops with FAIL (exit 1) if solids
meet, unless both are v6.1's own and meet there too. The whole work area must be free down to the lowest nose, also beside the rack (AREA)."""
import json, pathlib, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "tools/fusion"))
from v7c_lib import COMMON, TT, Fusion
import v7c_boxes
TX, TY, TZ = 452, -452, -220.5
AREA = (-200, 200, 55, 305)                                                              # work area 400 x 250 of the spindle's axis: X, Y (60 to 310 until D-561)
REAR = (290, 3.)                                                                        # behind this Y of the spindle the nose stays 3 higher, 38 above the plate and not 35: nose and coolant ring would touch the four front M3 heads of the rack cover (Z 202). For LinuxCNC's limits (D-562)
GROWN = {"Rack cylinder mount left front": (2.6, 4.7), "Rack cylinder mount right front": (2.6, 4.7)}   # this much bigger than v6.1's in X and Y (D-561)
RIDE = {"fixed": (0, 0, 0), "Y": (0, 1, 0), "X": (1, 1, 0), "Z": (1, 1, 1)}
STILL = ("Y HGR20 Rail", "Y 1610 Ballscrew", "Y BF12", "Y1 ", "Y2 ")                   # beside the gantry, but on the Y tubes
COVER = ("Body1 (66)", "Body1 (67)", "Body2 (21)", "Body3 (13)", "Body4 (11)")          # cover and curtain of the rack
Z_MOTOR = ("HM10", "LiMo HM10", "D25L35", "Z_24HS34", "Z 1204")
SEALS = ("Body2 (12)", "Body2 (1) (1)")                                                # end seals of the Z blocks

def group(path, name, l):
    x0, x1, y0, y1, z0, z1 = l
    if path.startswith("Rollers"): return "X" if any(w in name for w in ("X roller", "X housing", "X nut", "X home", "X chain", "X lower", "DSG16H, X")) else "Y"
    if path.startswith("X drive") or name.startswith("White beam lip"): return "Y"
    if not path.startswith(("Machine", "Screws", "Plates", "Rails", "Cable chains")): return "fixed"
    if z0 < 204.9 or y1 < 60 or name.startswith(STILL) or "Y BF12" in name or name in ("BF12", "BF12 (2)") or name in COVER and path.startswith("Machine"): return "fixed" if not name.startswith("Body3") or y0 < 600 or z1 < 250 or abs(x0) < 400 else "Y"
    if name.startswith("Body1 (") and z0 < 190: return "fixed"                            # tool holders
    if name.startswith("ATC "): return "fixed"                                          # screws of the rack and its cover
    if name.startswith("M5x20") or "X chain" in name and "moving" not in name: return "Y"   # X rail screws, chain supports: on the beam
    if x0 > -330 and x1 < -140:
        if name.startswith(Z_MOTOR) or "Z motor mount" in name or name.startswith("X HGR20"): return "X"
        return "Z" if y1 <= 512 or y1 <= 532.6 and z0 < 589 and "Rail" not in name or name in SEALS else "X"
    return "Y"

def suspects(rows, as_=None):
    """Pairs of bodies whose boxes meet somewhere in the travel, with the shifts (dx, dy, dz) between which they do."""
    G = {k: [] for k in RIDE}
    for k, q in enumerate(rows): G[as_[k] if as_ else group(q[0], q[1], q[3:9])].append(q)
    out = []
    for a, b in (("fixed", "Y"), ("fixed", "X"), ("fixed", "Z"), ("Y", "X"), ("Y", "Z"), ("X", "Z")):
        t = [(q - p) * s for p, q, s in zip(RIDE[a], RIDE[b], (TX, TY, TZ))]
        for p in G[a]:
            for q in G[b]:
                w = []
                for k in range(3):                                              # shifts of q along k at which the two boxes meet
                    lo, hi = p[3+2*k] - q[4+2*k] + .05, p[4+2*k] - q[3+2*k] - .05; lo, hi = max(lo, min(t[k], 0)), min(hi, max(t[k], 0))
                    if lo > hi: break
                    w.append((lo, hi))
                else: out.append((a, p, b, q, w))
    return G, out

def bellows(rows):
    """They fold: the inner end goes with the beam. So what rides must stay between them at rest, and the rear ones, drawn out, must pass what stands still.
    The front ones only get shorter than drawn, and drawn they are checked by v7c_enclosure.py."""
    B = [q for q in rows if q[1].startswith("Accordion Bellows")]; bad = [] if len(B) == 4 else ["%d bellows shown, 4 wanted" % len(B)]
    meet = lambda a, b: all(a[2*k] < b[2*k+1] - .05 and b[2*k] < a[2*k+1] - .05 for k in range(3))
    for b in B:
        for q in rows:
            if q in B: continue
            l, r, g = b[3:9], list(q[3:9]), group(q[0], q[1], q[3:9])
            if g == "fixed":
                if l[2] < 600 or meet(l, r): continue
                l = [l[0], l[1], l[2] + TY, *l[3:]]
            else:
                if g in "XZ": r[1] += TX
                if g == "Z": r[4] += TZ
            if meet(l, r): bad.append("%s / %s (%s)" % (b[1], q[1][:50], g))
    return bad

def area(G):
    """Pairs of the head and what stands still whose boxes meet with the spindle inside AREA, at any height."""
    s = next(q for q in G["Z"] if q[1] == "Body1 (33)"); ax, ay = (s[3]+s[4])/2, (s[5]+s[6])/2; R = [(AREA[0]-ax, AREA[1]-ax), (AREA[2]-ay, AREA[3]-ay), (TZ, 0)]; out = []
    for y0, y1, z in ((R[1][0], REAR[0]-ay, 0), (REAR[0]-ay, R[1][1], REAR[1])):
        Q = [R[0], (y0, y1), (TZ + z, 0)]
        for p in G["fixed"]:
            for q in G["Z"]:
                w = [(max(p[3+2*k] - q[4+2*k] + .05, Q[k][0]), min(p[4+2*k] - q[3+2*k] - .05, Q[k][1])) for k in range(3)]
                if all(lo <= hi for lo, hi in w): out.append((p, q, w))
    return out

def pieces(rows):
    """Cables as short boxes along their run, everything else as it is."""
    import v7c_bench
    out = [q for q in rows if not (q[0].startswith("Bench (v7C)") and q[1].startswith("Cable "))]
    for n, d, pts in v7c_bench.runs():
        for a, b in zip(pts, pts[1:]):
            k = max(1, int(max(abs(u-v) for u, v in zip(a, b)) / 20))
            for i in range(k):
                e, f = ([a[j] + (b[j]-a[j])*m/k for j in range(3)] for m in (i, i+1)); out.append(["Bench (v7C)", "Cable " + n, True] + [v for j in range(3) for v in (min(e[j], f[j]) - d/2, max(e[j], f[j]) + d/2)] + [0])
    return out

# v7C's body (start of its name): the v6.1 body or bodies it was drawn from. The same meeting there is not v7C's doing.
CAME = {"Tram plate": ["Body1 (25)"], "Z plate": ["Body1 (26)"], "X BK12 riser": ["X HM12-60 Riser"], "Beam": ["XGantry Tubing"], "Tub wall front": ["Front Splash Wall 5mm PVC (Z122..190)"],
        "Rack cylinder mount left front": ["Body1 (47)"], "Rack cylinder mount right front": ["Body3 (11)"], "Screw M5x60 countersunk, cylinder mount left": ["Body1 (47)", "Body2 (17)"],
        "Screw M5x60 countersunk, cylinder mount right": ["Body3 (11)", "Body4 (9)"], "Z rail left": ["2Z HGR15 Rail"], "Z rail right": ["2Z HGR15 Rail (1)"], "Screw M4x16, Z rail left": ["2Z HGR15 Rail"], "Screw M4x16, Z rail right": ["2Z HGR15 Rail (1)"]}

SOLID = COMMON + r"""
def run(_context):
    doc, D = design(); B = {}
    for n, c in comps_of(D.rootComponent).items():
        for b in c.bRepBodies:
            if b.isLightBulbOn and not b.attributes.itemByName("v7C", "dropped"): B[n[:9], b.name] = b
    out = []
    for i, (p, q, shifts) in enumerate(json.loads(ASKED)):
        a, b = B[tuple(p)], B[tuple(q)]; v = [common(a, away(b, *d)) for d in shifts]; k = max(range(len(v)), key=lambda j: v[j]); out.append([i, round(v[k], 1), shifts[k], len(v)])
    print(json.dumps(out))
"""

def grid(w, n=9):
    ax = [[lo] if hi - lo < .3 else [lo + (hi-lo)*k/(m-1) for k in range(m)] for lo, hi in w for m in [n if sum(h-l > .3 for l, h in w) < 2 else 5]]
    return [[round(x, 2), round(y, 2), round(z, 2)] for x in ax[0] for y in ax[1] for z in ax[2]]

if __name__ == "__main__":
    f = sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(tempfile.mkdtemp()) / "now.json")
    rows = json.load(open(f, encoding="utf-8")) if len(sys.argv) > 1 else v7c_boxes.export(f)[1]
    old = json.load(open(ROOT / "cad/v7c/before_boxes.json", encoding="utf-8")); M = {q[1]: q for q in old if q[0].startswith("Machine")}; rows = pieces([q for q in rows if q[2]])
    was = {(q[1], *(round(v, 1) for v in q[3:9])) for q in old if q[2]}; same = lambda q: (q[1], *(round(v, 1) for v in q[3:9])) in was
    # moved: a v6.1 body that stands elsewhere now (the head: 6.5 up, TT - 12 forward) is held against its own old place, but only after the solids were tried
    came = lambda q, moved: [q] if same(q) else [M[o] for s, os in CAME.items() if q[1].startswith(s) for o in os] + [M[q[1]] for _ in (1,) if moved and q[0].startswith("Machine") and q[1] in M]
    def before(a, p, b, q, w, moved=False):                                                   # did what stood there in v6.1 meet the same part over (nearly) the same shifts?
        for u in came(p, moved):
            for v in came(q, moved):
                for _, _, _, _, z in [x for x in suspects([[p[0], "@" + u[1], *u[2:]], [q[0], "@" + v[1], *v[2:]]], (a, b))[1]]:
                    gx, gy = next((v for n, v in GROWN.items() if moved and p[1].startswith(n)), (0, 0))
                    if all(l0 - t <= l and h <= h0 + t for (l0, h0), (l, h), t in zip(z, w, (1 + gx, 1 + gy + moved * (TT - 12), 1))): return True
    fold = bellows(rows); rows = [q for q in rows if not q[1].startswith("Accordion Bellows")]; print("  bellows:", "4, free over the whole travel" if not fold else fold)
    G, S = suspects(rows); n = len(S); S = [x for x in S if not (same(x[1]) and same(x[3]))]; m = len(S); S = [x for x in S if not before(*x)]
    print({k: len(v) for k, v in G.items()}, "bodies and cable pieces;", n, "pairs of boxes meet somewhere;", n - len(S), "of them as in v6.1")
    ask = [[[p[0][:9], p[1]], [q[0][:9], q[1]], grid(w)] for a, p, b, q, w in S]; bad = []
    if any(p[1].startswith("Cable ") for a, p, b, q, w in S): sys.exit("FAIL: meets a cable: " + str([(p[1], q[1], w) for a, p, b, q, w in S if p[1].startswith("Cable ")]))
    clear = rail = known = 0
    for i, v, d, k in json.loads(Fusion().script(SOLID.replace("ASKED", repr(json.dumps(ask))))) if ask else []:
        if "HGR20 Rail" in ask[i][0][1] and "HGW20CC" in ask[i][1][1] and v < 177: rail += 1; continue          # a block on its own rail: the maker's model overlaps 176 mm3, the same in v6.1
        if v > 1 and before(*S[i], moved=True):                                                                 # as in v6.1: tool or ring go down onto the parked rack or the front tub wall; for LinuxCNC's limits
            if "HGH15CA" in ask[i][1][1]: rail += 1
            else: known += 1; print("  as in v6.1: %s / %s, %.0f mm3 at shift %s" % (ask[i][0][1][:44], ask[i][1][1][:24], v, d))
            continue
        clear += v <= 1; bad += [i] * (v > 1)
        if v > 1: print("  MEET: %s / %s, %d places tried, %.0f mm3 at shift %s" % (ask[i][0][1][:40], ask[i][1][1][:40], k, v, d))
    print("  tried on the solids: %d pairs clear, %d are blocks on their own rail, %d meet as they did in v6.1" % (clear, rail, known))
    A = area(G); hit = [(A[i], v, d) for i, v, d, k in (json.loads(Fusion().script(SOLID.replace("ASKED", repr(json.dumps([[[p[0][:9], p[1]], [q[0][:9], q[1]], grid(w)] for p, q, w in A]))))) if A else []) if v > 1]
    for (p, q, w), v, d in hit: print("  MEET in the work area: %s / %s, %.0f mm3 at shift %s" % (p[1][:44], q[1][:30], v, d))
    print("  work area X %d to %d, Y %d to %d:" % AREA, "%d pairs tried on the solids, %d meet; nose down to 35, behind Y %d to %d" % (len(A), len(hit), REAR[0], 35 + REAR[1]))
    n = len(bad) + len(fold) + len(hit); print("FAIL, %d" % n if n else "PASS: X %d, Y %d, Z %.1f, rack parked, doors closed" % (TX, TY, TZ)); sys.exit(bool(n))
