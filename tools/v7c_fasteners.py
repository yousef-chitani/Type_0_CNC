"""v7C, CAD task 8: does every screw in Type_0_v7C sit in a hole, reach a thread or nut and have a seat; is any joint without its screw?

    python -X utf8 tools/v7c_fasteners.py                 # reads the open model in Fusion (about 40 s), changes nothing
    python -X utf8 tools/v7c_fasteners.py EXPORT.json.gz  # an export made before (tools/twin/fusion_export.py)

Same judge as v6.1's register (tools/twin/fastener_check.py, hole_check.py). What it finds is let pass only with a reason from KNOWN.
Stops with FAIL (exit 1) on anything else. """
import collections, pathlib, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[1]; sys.path[:0] = [str(ROOT / "tools/twin"), str(ROOT / "tools/fusion")]
from v7c_lib import TT
from fasteners import load
import fastener_check as fc, hole_check as hc

MINE = ("Machine", "Screws", "Cable chains", "Plates (v7C)", "Rails and screws (v7C)", "Tool rack (v7C)", "Bed (v7C)", "Bench (v7C)", "Enclosure (v7C)", "Rollers (v7C)", "Coolant ring (v7C)")
near = lambda q, *ps: any(max(abs(a - b) for a, b in zip(q["bear"], p)) < 1.2 for p in ps)
S2 = (-1, 1)
KNOWN = [       # (reason, kinds of finding it covers, which screws)
    ("a standard nut is 0.8 d high: full strength", {"short"}, lambda q: q["hold"] >= .8 * q["d"] - .05 and any("Nut M" in x["body"] for x in q["stack"])),
    ("bought hinge, drawn as one block with its pin", {"no hole"}, lambda q: any("hinge" in x["body"].lower() for x in q["stack"])),
    ("M5 in the 4 mm wall of the rack riser: 5 turns in steel", {"short"}, lambda q: "Screw M5x60" in q["b"]["name"] and q["hold"] >= 3.9),
    ("M4 in a rail carriage, whose threads are short: 3.8 mm in", {"short"}, lambda q: "Screw M4x10" in q["b"]["name"] and q["hold"] >= 3.7),
    ("bought carriage model is solid where the rail runs", {"head"}, lambda q: "Rack rail" in q["b"]["name"]),
    ("bought cylinder slider is drawn without its M3 threads: look at the real one", {"no hole", "nothing holds it"}, lambda q: q["b"]["name"].startswith("ATC CY3B10 Sliders")),
    ("LiMo draws the housing with cut M5 threads, which this judge cannot read; in line: v7c_rollers.py", {"no hole", "nothing holds it", "clash"}, lambda q: q["b"]["name"].startswith("Screw M5") and any(w in q["b"]["name"] for w in (" housing", " nut ")) and "Rollers" in q["b"]["path"]),
    ("M6 through 5 or 6 mm of steel, 5 turns: more than the 0.8 d of a standard nut", {"short"}, lambda q: q["hold"] >= 4.8 and q["b"]["name"].startswith("Screw M6x20") and "Rollers" in q["b"]["path"]),
    ("sensor bracket, no load: M6 in the 4 mm tube wall, 4 turns", {"short"}, lambda q: near(q, *[(s*409, 641.5, z) for s in S2 for z in (247.5, 262.5)])),
    ("tram screw: pushes with its tip, no seat wanted", {"no seat"}, lambda q: near(q, *[(x, 499.5 - TT, 603.6) for x in (-287, -183)])),
    ("belt slot: the head sits on two strips of the printed cover, no room for a washer beside the belt, as in v6.1", {"no seat"}, lambda q: "belt plate" in q["b"]["name"]),
    ("X motor screws drawn 1 mm high in v6.1", {"drawn high"}, lambda q: "X Motor to HM12-60" in q["b"]["name"]),
    ("spindle clamp's own screws, drawn 2 mm too deep in v6.1 (must-verify 4.3)", {"bottoms", "drawn high", "no seat"}, lambda q: near(q, *[(-280.9, y + 12 - TT, z + 6.5) for y in (410.5, 415.5) for z in (502.3, 527.3, 552.3)])),
]
def main():
    tmp = pathlib.Path(tempfile.mkdtemp()); f = sys.argv[1] if len(sys.argv) > 1 else str(tmp / "faces.json.gz")
    if len(sys.argv) < 2: print(subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "tools/twin/fusion_export.py"), f, "Type_0_v7C"], capture_output=True, text=True, encoding="utf-8", check=True).stdout.strip())
    d, F = load(f); ids = {q["b"]["i"] for q in F}
    if not str(d.get("doc", "")).startswith("Type_0_v7C"): sys.exit("FAIL: this is not Type_0_v7C but %s" % d.get("doc"))
    S = [q for q in F if q["b"]["vis"] and q["kind"] not in ("washer", "nut") and q["b"]["path"].startswith(MINE)]
    fc.judge(d, S, fc.probe(d, S, tmp / "probe.json")); known, bad = collections.Counter(), []
    for q in S:
        for kind, text in dict(q["bad"]).items():
            why = next((w for w, ks, f_ in KNOWN if kind in ks and f_(q)), None)
            if why: known[why] += 1
            else: bad.append("%s at %s: %s" % (q["b"]["name"][:60], " ".join("%.1f" % v for v in q["bear"]), text))
    B = [b for b in d["bodies"] if b["vis"] and b["i"] not in ids]; H = [h for b in B if b["path"].startswith(MINE) for h in hc.holes(b)[0]]
    screws = [q for q in F if q["b"]["vis"] and q["kind"] not in ("washer", "nut")]; E, _ = hc.fill(H, screws, B); left = {id(h) for h in E}
    for c in hc.sort_kinds(E, H, {h for h in H if id(h) not in left}):
        bad.append("joint with no screw at %s: %s" % ("%.0f %.0f %.0f" % c[0].at, " > ".join(h.b["name"][:40] for h in c)))
    taps = collections.Counter((h.b["name"][:44], round(h.d, 1)) for h in E if h.kind == "tapped" and h.b["path"].startswith(MINE[3:]))
    print("%d screws and pins, %d holes; %d fit outright" % (len(S), len(H), sum(not q["bad"] for q in S)))
    for w, n in known.most_common(): print("  known, %d: %s" % (n, w))
    for (n, dia), k in taps.items(): print("  empty tapped holes in v7C's own parts: %d of %.1f in %s" % (k, dia, n))
    for b in bad[:60]: print("  BAD:", b)
    print("FAIL, %d" % len(bad) if bad else "PASS"); sys.exit(bool(bad))
if __name__ == "__main__": main()
