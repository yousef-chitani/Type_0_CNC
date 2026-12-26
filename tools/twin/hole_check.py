"""Digital twin part 2: every hole with no screw in it (docs/must-verify.md 4.10).

    python -X utf8 tools/twin/hole_check.py [FACES.json.gz] [--all] [--csv OUT.csv] [--screws]

FACES comes from fusion_export.py; the newest cad/v6/v61_round_faces_*.json.gz if not given. Looks at the machine and the
cable chains; --all adds the bench, enclosure, console and electronics, where no screws are drawn at all.
A hole is one run of full round faces in one body (steps of a counterbore are one hole, the two walls of a tube are two).
It is left out if a screw, stud or any other round part runs in it. The rest is sorted by its shape only:
  joint      empty holes of two or more parts in line, one of them a clearance hole: a screw is missing
  tapped     drill size of a thread             clearance  clearance size, or counterbored or countersunk
  dowel      exact size, in a part whose threads are drawn at drill size
  far side   a screw on the same axis starts or ends elsewhere: drilled through, or access for the key
  bore       12 or more across and deep         opening    12 or more across in thin material: cable or drain
  doubtful   everything else, with the reason
Slots and part-round faces are counted, not listed. --screws lists the screws against docs/fasteners.csv as a check."""
import collections, csv, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from fasteners import add, columns, dot, load, norm, off_axis, sub

TAP = {1.6: "M2", 2.05: "M2.5", 2.5: "M3", 3.3: "M4", 4.2: "M5", 5.0: "M6", 6.8: "M8", 8.5: "M10", 10.2: "M12"}      # drill for the thread
CLEAR = ((2.2, 2.45, "M2"), (3.15, 3.7, "M3"), (4.3, 4.85, "M4"), (5.25, 5.85, "M5"), (6.35, 7.05, "M6"), (8.35, 9.05, "M8"), (10.4, 11.05, "M10"))
# Readable names of bodies called "Body1 (26)", and which parts are bought. Only for the printout: no kind depends on it.
PARTS = {"Body1": "bracket on the lower X blocks", "Body1 (4)": "Y1 BF12 riser", "Body1 (6)": "Y2 BF12 riser", "Body1 (5)": "X BF12 riser", "Body1 (18)": "X home sensor target", "Body1 (20)": "Y1 home sensor target",
         "Body1 (22)": "Y2 home sensor target", "Body1 (24)": "tram block 1", "Body2 (13)": "tram block 2", "Body1 (25)": "Z moving plate", "Body1 (26)": "Z fixed plate", "Body1 (63)": "rack tool plate", "Body1 (65)": "rack way cover",
         "Body2 (20)": "rack way cover 2", "Body1 (66)": "rack top cover", "Body1 (47)": "rack end block 1", "Body2 (17)": "rack end block 2", "Body3 (11)": "rack end block 3", "Body4 (9)": "rack end block 4"}
MADE = tuple(PARTS) + tuple(f"Body1 ({n})" for n in (17, 19, 21, 23, *range(71, 81)))
NAMED = ("Fixture Plate", "Bottom Plate", "XGantry", "YFrame", "EG Mono", "End_", "Floor", "Front_", "Back_", "X chain", "Y chain", "X HM12-60 Riser", "Y1 ", "Y2 ", "KSS", "Left Y", "Right Y", "ISO20 Modular", "Cable entry", "Mini PC", "mini PC")
made = lambda b: b["name"] in MADE or (b["name"].startswith(NAMED) and "24HS" not in b["name"])
label = lambda b: b["name"] + (f" = {PARTS[b['name']]}" if b["name"] in PARTS else "")
BIG, ORDER = 12.0, ("joint", "tapped", "clearance", "dowel", "far side", "bore", "opening", "doubtful")


class Hole:
    def __init__(self, b, o, a, segs, cones):
        self.b, self.o, self.a = b, o, a; self.t0, self.t1 = min(s[1] for s in segs), max(s[2] for s in segs)
        self.d = 2 * min(s[0] for s in segs); self.top = 2 * max(s[0] for s in segs); self.at = add(o, a, (self.t0 + self.t1) / 2)
        self.csk = any(35 < abs(c[4]) < 61 and c[2] - c[1] > 0.15 * self.d for c in cones if c[1] < self.t1 + 0.5 and c[2] > self.t0 - 0.5)
        k = max(range(3), key=lambda i: abs(a[i])); self.wall = b["box"][3 + k] - b["box"][k]; self.through = self.t1 - self.t0 > self.wall - 0.5
        self.depth = self.t1 - self.t0; self.kind = self.why = ""; self.mate = None

    def span(self, o, a, t0, t1):
        """t0..t1 along another axis, in this hole's own measure"""
        s = 1 if dot(a, self.a) > 0 else -1; sh = dot(sub(o, self.o), self.a); return sorted((sh + s * t0, sh + s * t1))


def holes(b):
    out, part = [], 0
    for o, a, seg, cones in columns(b, True):
        full = sorted((s for s in seg if s[3] > 0.9), key=lambda s: s[1]); part += not full; run = []
        for s in full:
            if run and s[1] > max(x[2] for x in run) + 2.5: out.append(Hole(b, o, a, run, cones)); run = []
            run.append(s)
        if run: out.append(Hole(b, o, a, run, cones))
    return out, part


def fill(H, screws, B):
    """-> the empty ones. Sets .axis on holes that a screw passes by on the same axis."""
    rods = []
    for b in B:
        for o, a, seg, _ in columns(b, False):
            for r, t0, t1, cov in seg:
                if cov > 0.45 and t1 - t0 > 0.8: rods.append((b, o, a, r, t0, t1))
    empty, n = [], collections.Counter()
    for h in H:
        h.axis = h.beside = None; what = ""
        for q in screws:
            off = off_axis(q["bear"], h.o, h.a)
            if abs(dot(q["dir"], h.a)) < 0.999 or off > 9: continue
            t0, t1 = h.span(q["bear"], q["dir"], -q["k"], q["L"]); over = min(t1, h.t1) - max(t0, h.t0)
            if off < max(0.45 * q["d"], 0.5) and q["d"] < 1.3 * h.top:
                if over > 0.3: what = "screw"; break
                if h.axis is None or -over < h.axis[0]: h.axis = (-over, q)
            elif over > 0.3 and h.d > 0.75 * q["d"] and h.d < 1.5 * q["d"] and (h.beside is None or off < h.beside[0]): h.beside = (off, q)
        if not what:
            ends = [None, None]
            for b, o, a, r, t0, t1 in rods:
                if b is h.b or not 0.3 * h.d < 2 * r < 1.8 * h.top or abs(dot(a, h.a)) < 0.999 or off_axis(o, h.o, h.a) > 0.6: continue
                t0, t1 = h.span(o, a, t0, t1)
                if abs(t1 - h.t0) < 6.0: ends[0] = b
                if abs(t0 - h.t1) < 6.0: ends[1] = b
                if ends[0] and ends[1] and ends[0]["name"].split(" (")[0] == ends[1]["name"].split(" (")[0] and re.search(r"M\d+x\d", ends[0]["name"]): what = "screw drawn in two pieces"; break
                if 2 * r > 1.2 * h.top: continue
                if min(t1, h.t1) - max(t0, h.t0) > 0.8: what = "other round part"; h.by = b["name"]; break
        n[what or "empty"] += 1
        if not what: empty.append(h)
    return empty, n


def size(h):
    t = next((m for d, m in TAP.items() if abs(h.d - d) < 0.06), None)
    c = next((m for lo, hi, m in CLEAR if lo <= h.d <= hi), None); n = next((k for k in (2, 3, 4, 5, 6, 8, 10, 12) if abs(h.d - k) < 0.03), None)
    return t, c, n


def sort_kinds(E, H, screwed):
    drilled = {h.b["i"] for h in H if h in screwed and abs(h.d - 5.0) > 0.06 and size(h)[0]} | {i for i, n in collections.Counter(h.b["i"] for h in H if size(h)[0] and abs(h.d - 5.0) > 0.06).items() if n >= 4}
    for h in E:
        t, c, n = size(h); step = h.top > 1.35 * h.d or h.csk
        if h.d < 1.5: h.kind, h.why = "doubtful", "under 1.5 across: pin, vent or nozzle"
        elif h.d >= BIG:
            if h.depth <= 0.5 * h.d: h.kind = "opening"
            elif h.depth >= 0.7 * h.d or h.top > 1.1 * h.d: h.kind = "bore"
            else: h.kind, h.why = "doubtful", "bore or opening"
        elif t and not step: h.kind, h.why = "tapped", t + (" (or a 5 mm dowel, or an M5 thread drawn full size)" if n == 5 and h.b["i"] not in drilled else "")
        elif c or step: h.kind, h.why = "clearance", c or "stepped"
        elif n in (3, 4, 6, 8, 10):
            if h.b["i"] in drilled and h.depth >= n: h.kind, h.why = "dowel", f"{n} mm"
            else: h.kind, h.why = "doubtful", f"M{n} thread drawn full size, {n} mm dowel, or plain hole"
        else: h.kind, h.why = "doubtful", "no standard size"
    small = [h for h in E if BIG > h.d >= 1.5]; first = {id(h): h.kind for h in E}; J = []
    for h in small:                                                     # chains of empty holes, part after part, on one axis
        if h.mate or first[id(h)] != "clearance": continue
        chain, grow = [h], True
        while grow:
            grow = False
            for g in small:
                if g.mate or any(g is c or g.b is c.b for c in chain) or first[id(g)] not in ("clearance", "tapped", "dowel", "doubtful") or not 0.55 * h.d < g.d < 1.5 * h.d or abs(dot(g.a, h.a)) < 0.999 or off_axis(g.o, h.o, h.a) > 1.0: continue
                t0, t1 = h.span(g.o, g.a, g.t0, g.t1); ts = [h.span(c.o, c.a, c.t0, c.t1) for c in chain]
                if min(max(t0 - y, x - t1) for x, y in ts) < 3.0: chain.append(g); grow = True
        if len(chain) < 2 or not any(made(c.b) for c in chain): continue
        k = max(range(3), key=lambda i: abs(h.a[i])); chain.sort(key=lambda c: c.at[k]); J.append(chain)
        for c in chain: c.mate = chain; c.kind = "joint"
    for h in E:
        if not h.mate and h.axis and h.axis[0] < 160 and h.d < 1.6 * h.axis[1]["dk"] + 3: h.kind = "far side"; h.why = f"M{h.axis[1]['d']:g} screw on the same axis, {h.axis[0]:.0f} mm away"
        if h.beside: h.why += f"; an M{h.beside[1]['d']:g} screw is drawn {h.beside[0]:.1f} mm beside it"
    return J


def main():
    a = [x for i, x in enumerate(sys.argv[1:]) if not x.startswith("-") and sys.argv[i] != "--csv"]
    faces = a[0] if a else str(max((ROOT / "cad/v6").glob("v61_round_faces_*.json.gz"))); d, F = load(faces)
    ids = {q["b"]["i"] for q in F}; screws = [q for q in F if q["b"]["vis"] and q["kind"] not in ("washer", "nut")]
    B = [b for b in d["bodies"] if b["vis"] and b["i"] not in ids]
    mine = [b for b in B if "--all" in sys.argv or b["path"].startswith(("Machine", "Cable"))]
    H, part = [], 0
    for b in mine: x, p = holes(b); H += x; part += p
    E, n = fill(H, screws, B); left = {id(h) for h in E}; J = sort_kinds(E, H, {h for h in H if id(h) not in left})
    print(f"{faces}: {len(mine)} of {len(d['bodies'])} bodies, {len(H)} holes: {dict(n)}; {part} slots or part-round faces not judged")
    if "--screws" in sys.argv:
        R = list(csv.DictReader(open(ROOT / "docs/fasteners.csv", encoding="utf-8"))); hit = sum(any(norm(sub(q["bear"], [float(r[k]) for k in "xyz"])) < 0.05 for q in screws) for r in R)
        print(f"register: {hit} of {len(R)} rows are among the screws used here")
    AX = lambda h: "XYZ"[max(range(3), key=lambda i: abs(h.a[i]))]; T, G = collections.defaultdict(list), collections.defaultdict(list)
    for c in J: T[" > ".join(f"{label(h.b)} {h.d:.1f}" for h in c), AX(c[0])].append(c)
    print(f"\nJOINTS WITH NO SCREW: {len(J)}, {sum(len(c) for c in J)} holes")
    for (t, ax), cs in sorted(T.items(), key=lambda x: -len(x[1])):
        end = "into a thread" if any(size(h)[0] and h.top < 1.35 * h.d for h in cs[0]) else "no thread: needs a nut"
        print(f"  {len(cs):3d}  {t}  along {ax}, {end}, {max(sum(h.depth for h in c) for c in cs):.0f} of hole  at", "; ".join("%.0f %.0f %.0f" % c[0].at for c in cs[:4]), "..." if len(cs) > 4 else "")
    for h in E:
        if h.kind != "joint": G[(not made(h.b), ORDER.index(h.kind), label(h.b), h.b["i"], round(h.d, 1), AX(h), h.why)].append(h)
    last = None
    for (own, k, name, i, dia, ax, why), hs in sorted(G.items(), key=lambda g: g[0]):
        if (own, k) != last: print(f"\n{'BOUGHT PARTS, ' if own else ''}{ORDER[k].upper()}: {sum(h.kind == ORDER[k] and made(h.b) != own for h in E)}"); last = (own, k)
        z = sorted({f"{h.depth:.0f}" + (" through" if h.through else "") for h in hs}); print(f"  {len(hs):3d} x {dia:5.1f} {ax}  {name[:48]:48s} deep {'/'.join(z[:4])}  {why}  at", "; ".join("%.0f %.0f %.0f" % h.at for h in hs[:4]), "..." if len(hs) > 4 else "")
    print(f"\n{'kind':12s}{'made':>6s}{'bought':>8s}")
    for k in ORDER: print(f"{k:12s}{sum(h.kind == k and made(h.b) for h in E):6d}{sum(h.kind == k and not made(h.b) for h in E):8d}")
    print(f"{'all':12s}{sum(made(h.b) for h in E):6d}{sum(not made(h.b) for h in E):8d}   = {len(E)}")
    if "--csv" in sys.argv:
        with open(sys.argv[sys.argv.index("--csv") + 1], "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f); w.writerow(["kind", "body", "body number", "diameter", "widest", "depth", "through", "x", "y", "z", "why"])
            for h in sorted(E, key=lambda h: (ORDER.index(h.kind), h.b["name"], h.d)): w.writerow([h.kind, h.b["name"], h.b["i"], round(h.d, 2), round(h.top, 2), round(h.depth, 1), h.through] + [round(v, 1) for v in h.at] + [h.why])


if __name__ == "__main__": main()
