"""v7C / final v7 (D-559, design section 8): tool change with the whole machine, on the solids. Changes nothing; Fusion must be open with the document loaded.

    python -X utf8 tools/v7c_change.py            # about 15 seconds; "count" only says how much it would try

The rack is out (its stroke: tools/fusion/v7c_rack.py) and all that rides on it with it. The gantry goes to each of the 14 tools: 60 above, on the tool,
half out of the fork, out of it (14.5), and up again 30 and 60. Everything that moves (gantry, X carriage, head: as grouped in v7c_travel.py) is held
against everything that stands still, against the rack, and against the 13 other tool holders. Left out: the holder being fetched, which is in the
spindle then, and the two soft curtain sheets. Also prints the room round the tools the design names: the plate's rear edge and the rack cover."""
import json, pathlib, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[1]; sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "tools/fusion")]
from v7c_lib import COMMON, TT, Fusion
import v7c_boxes, v7c_travel
STROKE, AX, DZ = 155.3 + TT - 12, (-235.0, 450.47 - TT), -206.9
XT, ROWS = [56 * k for k in range(-3, 4)], ((513.0, -1), (577.99, 1))
STEPS = [("above", 0, 60), ("on it", 0, 0), ("half out", 7, 0), ("out", 14.5, 0), ("out, 30 up", 14.5, 30), ("out, 60 up", 14.5, 60)]
NEAR = ("Machine", "Screws", "Plates", "Rails", "Bed", "Rollers")          # what stands still near the rack; enclosure, bench and cables: v7c_travel.py
CURTAIN = ("Body1 (67)", "Body2 (21)")

def rides(q):
    """On the rack: carriages, sliders, holders, and all of v7C's own rack."""
    return q[0].startswith("Tool rack") or q[0].startswith(("Machine", "Screws")) and 494 <= q[5] and q[6] <= 637 and 140 <= q[7] and q[8] <= 260 and max(abs(q[3]), abs(q[4])) < 240

def main():
    rows = [q for q in v7c_boxes.export(str(pathlib.Path(tempfile.mkdtemp()) / "now.json"))[1] if q[2]]
    G = {"Y": [], "X": [], "Z": []}; still, rack = [], []
    for q in rows:
        if q[0].startswith("Machine") and q[1] in CURTAIN: continue
        if rides(q): rack.append(q); continue
        g = v7c_travel.group(q[0], q[1], q[3:9])
        if g != "fixed": G[g].append(q)
        elif q[0].startswith(NEAR): still.append(q)
    holders = [q for q in rack if q[0].startswith("Machine") and q[8] > 240 and q[7] < 215]
    move = lambda q, d: [q[3] + d[0], q[4] + d[0], q[5] + d[1], q[6] + d[1], q[7] + d[2], q[8] + d[2]]
    meet = lambda a, b: all(a[2*k] < b[2*k+1] - .05 and b[2*k] < a[2*k+1] - .05 for k in range(3))
    out = [(q, move(q, (0, -STROKE, 0)), (0, -STROKE, 0)) for q in rack] + [(q, q[3:9], (0, 0, 0)) for q in still]; ask, what, had = [], [], set()
    for x in XT:
        for y, w in ROWS:
            own = [q for q in holders if abs((q[3]+q[4])/2 - x) < 3 and abs((q[5]+q[6])/2 - y) < 3]
            for name, e, up in STEPS:
                d = (x - AX[0], y - STROKE - AX[1] + w*e, DZ + up)
                assert -452 <= d[1] <= 0 and -220 <= d[2] and 0 <= d[0] <= 452, ("outside the travel", x, y, name, d)
                for g, s in (("Y", (0, d[1], 0)), ("X", (d[0], d[1], 0)), ("Z", d)):
                    for q in G[g]:
                        a = move(q, s)
                        for p, b, t in out:
                            if g != "Z" and t[1] == 0 or p in own and g == "Z" or not meet(a, b): continue          # gantry and carriage against what stands still: v7c_travel.py
                            key = (q[1], p[1], p[0], s, t[1])
                            if key not in had: had.add(key); ask.append([[q[0][:9], q[1]], [p[0][:9], p[1]], s, t]); what.append((x, y, name))
    ask_file = pathlib.Path(tempfile.mkdtemp()) / "ask.json"; ask_file.write_text(json.dumps(ask), encoding="utf-8"); hits, k, fu = [], 0, Fusion()
    if "count" in sys.argv: import collections; print(len(ask), collections.Counter((w[2], a[0][0]) for a, w in zip(ask, what)).most_common(12), collections.Counter((a[0][1][:30], a[1][1][:30]) for a in ask).most_common(12)); return True
    while k < len(ask):
        k, more = json.loads(fu.script(COMMON + r"""
def run(_context):
    doc, D = design(); B = {}
    for n, c in comps_of(D.rootComponent).items():
        for b in c.bRepBodies:
            if b.isLightBulbOn and not b.attributes.itemByName("v7C", "dropped"): B[n[:9], b.name] = b
    L, i, t0, out, C = json.load(open(ASKED)), FROM, time.time(), [], {}
    def at(p, s):
        k = (*p, *s)
        if k not in C: C[k] = away(B[tuple(p)], *s) if any(s) else B[tuple(p)]
        return C[k]
    while i < len(L) and time.time() - t0 < 15:
        p, q, s, t = L[i]; v = common(at(p, s), at(q, t)); i += 1
        if v > 1: out.append([i-1, round(v, 1)])
    print(json.dumps([i, out]))
""".replace("ASKED", repr(str(ask_file))).replace("FROM", str(k)))); hits += more
    print("%d bodies ride on the gantry, %d on the rack (%d are holders), %d stand still; %d meetings of boxes tried on the solids" % (sum(map(len, G.values())), len(rack), len(holders), len(still), len(ask)))
    seen = {}
    for i, v in hits: k = (ask[i][0][1][:40], ask[i][1][1][:40]); seen.setdefault(k, []).append((v, what[i]))
    for (a, b), L in seen.items(): print("  MEET: %s / %s: up to %.0f mm3, %d places, first %s" % (a, b, max(L)[0], len(L), L[0][1]))
    plate = next(q for q in rows if q[1].startswith("Fixture Plate 6082") and q[0].startswith("Machine")); nose = min(q[7] for q in rows if q[0].startswith("Machine") and q[1] == "Body1 (27)") + DZ
    y = ROWS[0][0] - STROKE - 14.5; tools = 2 * (y - plate[6])
    print("  nose on a tool: Z %.1f, %.1f of travel left; front row out of the fork at Y %.1f: tools hanging more than %.0f below the nose at most %.0f wide (plate's edge at Y %.0f, top Z %.0f)" % (nose, 220 + DZ, y, nose - plate[8], tools, plate[6], plate[8]))
    print("  rear row out of the fork: gantry %.2f from its rear end" % (AX[1] - (ROWS[1][0] - STROKE + 14.5)))
    print("FAIL, %d" % len(seen) if seen else "PASS: 14 tools, %d positions" % (len(XT) * 2 * len(STEPS))); return not seen

if __name__ == "__main__": sys.exit(not main())
