"""v7C, CAD task 9: every check of Type_0_v7C in one go. Changes nothing. Fusion must be open with the document loaded.

    python -X utf8 tools/v7c_check.py                 # all of them, one after the other (Fusion takes one script at a time), about 2 minutes
    python -X utf8 tools/v7c_check.py whole travel    # only these: whole bed plates rack bench enclosure screws fasteners travel nest budget map

"whole" is done here: every v6.1 body is still in its place, or moved, or hidden with a reason (cad/v7c/before_boxes.json, moved.json,
dropped.json), and v6.1 parts that were moved do not run into each other or into those that stayed. New parts: their own checks."""
import collections, json, pathlib, subprocess, sys, tempfile, time
ROOT = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "tools/fusion"))
SCRIPTS = {**{n: "tools/fusion/v7c_%s.py check" % f for n, f in (("bed", "bed_cad"), ("plates", "plates"), ("rack", "rack"), ("bench", "bench"), ("enclosure", "enclosure"), ("screws", "screws"))},
           "fasteners": "tools/v7c_fasteners.py", "travel": "tools/v7c_travel.py", "nest": "tools/v7c_nest.py", "budget": "tools/v7c_budget.py", "map": "tools/codemap.py --check"}

def whole():
    from v7c_lib import COMMON, Fusion
    import v7c_boxes
    J = lambda n: json.load(open(ROOT / "cad/v7c" / n, encoding="utf-8")); before = [q for q in J("before_boxes.json") if q[2]]
    now = {(q[0], q[1]): q for q in v7c_boxes.export(str(pathlib.Path(tempfile.mkdtemp()) / "now.json"))[1]}; reason = {n: w for w, ns in J("dropped.json").items() for n in ns}
    listed = {tuple(d) for d, _ in J("moved.json").values()} | {(0, 0, 0)}; bad, stay, hidden = [], [], 0
    for q in before:
        u = now.get((q[0], q[1]))
        if u is None: bad.append("gone from the model: %s | %s" % (q[0], q[1])); continue
        if not u[2]:
            hidden += 1
            if q[1] not in reason: bad.append("hidden without a reason: %s | %s" % (q[0], q[1]))
            continue
        d = [round(a - b, 2) for a, b in zip(u[3:9], q[3:9])]
        if any(abs(d[k] - d[k+1]) > .02 for k in (0, 2, 4)): bad.append("other size: %s | %s" % (q[0], q[1])); continue
        d = (d[0], d[2], d[4])
        if not any(max(abs(a - b) for a, b in zip(d, t)) < .03 for t in listed): bad.append("moved by %s, not in the list: %s" % (d, q[1]))
        stay.append((q[0], q[1], u[3:9], d))
    stay.sort(key=lambda r: r[2][0]); ask = []
    for i, (p, n, l, d) in enumerate(stay):
        for r, m, k, e in stay[i+1:]:
            if k[0] > l[1]: break
            if max(abs(a - b) for a, b in zip(d, e)) > .03 and l[2] < k[3] and k[2] < l[3] and l[4] < k[5] and k[4] < l[5]: ask.append([[p, n], [r, m]])
    PRESS = {"24HS40_Motor": "Y motor shaft 10 in a pulley model bored 6, as in v6.1 (586 mm3 there too)"}
    hits = json.loads(Fusion().script(COMMON + r'''
def run(_context):
    doc, D = design(); B = {}
    for o in D.rootComponent.allOccurrences:
        for b in o.component.bRepBodies: B[o.fullPathName, b.name] = b
    print(json.dumps([[i, round(v, 1)] for i, (p, q) in enumerate(json.loads(ASKED)) for v in [common(B[tuple(p)], B[tuple(q)])] if v > 1]))
'''.replace("ASKED", repr(json.dumps(ask)))))
    for i, v in list(hits):
        w = next((w for k, w in PRESS.items() if k in ask[i][0][1] + ask[i][1][1] and v < 587), None)
        if w: print("  known: " + w); hits.remove([i, v])
    bad += ["moved into each other: %s | %s, %.0f mm3" % (ask[i][0][1][:44], ask[i][1][1][:44], v) for i, v in hits]
    shifts = collections.Counter(r[3] != (0, 0, 0) for r in stay)
    print("%d v6.1 bodies shown there: %d where they were, %d moved, %d hidden with a reason; %d pairs looked at on the solids" % (len(before), shifts[False], shifts[True], hidden, len(ask)))
    for b in bad[:40]: print("  BAD:", b)
    return not bad

if __name__ == "__main__":
    out = {}
    for n in sys.argv[1:] or ["whole", *SCRIPTS]:
        t = time.time(); print("==", n, flush=True)
        if n == "whole": out[n] = whole()
        else:
            r = subprocess.run([sys.executable, "-X", "utf8", *SCRIPTS[n].split()], cwd=ROOT, capture_output=True, text=True, encoding="utf-8"); L = (r.stdout + r.stderr).strip().split("\n")
            print("\n".join(l[:400] for l in ([l for l in L if "BAD" in l or "FAIL" in l][:20] if r.returncode else []) + L[-1:])); out[n] = r.returncode == 0
        print("   %s, %.0f s" % ("PASS" if out[n] else "FAIL", time.time() - t), flush=True)
    print("ALL PASS: " + ", ".join(out) if all(out.values()) else "FAIL: " + ", ".join(n for n, ok in out.items() if not ok)); sys.exit(not all(out.values()))
