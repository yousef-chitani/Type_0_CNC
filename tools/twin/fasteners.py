"""Digital twin part 2: finds every screw, stud, nut and washer in Type_0_v6.1 by its shape (D-513).

    python -X utf8 tools/twin/fasteners.py FACES.json.gz        list what was found

FACES comes from fusion_export.py. Names are never used to decide, only to compare at the end."""
import collections, gzip, json, math, re, sys

HEADS = {  # nominal size -> head diameters: socket cap, button, countersunk, hex, low head (ISO 4762, 7380, 10642, 4017)
    2: (3.8, 3.5), 2.5: (4.5, 4.7, 5.0), 3: (5.5, 5.7, 6.0, 6.72), 4: (7.0, 7.6, 8.0, 8.96), 5: (8.5, 9.5, 10.0, 11.2), 6: (10.0, 10.5, 12.0, 13.44),
    8: (13.0, 14.0, 16.0, 17.92), 10: (16.0, 17.5, 20.0), 12: (18.0, 21.0, 24.0)}
sub = lambda a, b: (a[0] - b[0], a[1] - b[1], a[2] - b[2])
add = lambda a, b, k=1.0: (a[0] + k * b[0], a[1] + k * b[1], a[2] + k * b[2])
dot = lambda a, b: a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
norm = lambda a: math.sqrt(dot(a, a))


def off_axis(p, o, a):
    d = sub(p, o); return norm(add(d, a, -dot(d, a)))


class Cyl:
    """One full or partial round surface; coaxial pieces of the same radius are joined by columns()."""
    __slots__ = ("kind", "o", "a", "r", "t0", "t1", "hole", "area", "half")
    def __init__(self, f):
        self.kind = f[0]; self.o = tuple(f[1:4]); self.a = tuple(f[4:7]); self.r, self.t0, self.t1 = f[7:10]; self.hole = bool(f[10]); self.area = f[11]; self.half = f[12]


def columns(b, hole, tol=0.02):
    """Round faces of a body grouped by axis -> [(o, a, [(r, t0, t1, cover)], cones)]"""
    cols = []
    for f in b["f"]:
        c = Cyl(f)
        if c.hole != hole or c.r > 60: continue
        for col in cols:
            if abs(dot(col[1], c.a)) > 0.99999 and off_axis(c.o, col[0], col[1]) < tol: break
        else:
            col = (c.o, c.a, [], []); cols.append(col)
        s = 1 if dot(col[1], c.a) > 0 else -1; sh = dot(sub(c.o, col[0]), col[1])
        t = sorted((sh + s * c.t0, sh + s * c.t1))
        (col[2] if c.kind == "c" else col[3]).append([c.r, t[0], t[1], c.area, c.half])
    out = []
    for o, a, cy, co in cols:
        seg = []
        for r, t0, t1, ar, _ in sorted(cy, key=lambda s: (round(s[0], 2), s[1])):
            if seg and abs(seg[-1][0] - r) < 0.02 and t0 < seg[-1][2] + 0.02:
                seg[-1][1] = min(seg[-1][1], t0); seg[-1][2] = max(seg[-1][2], t1); seg[-1][3] += ar
            else: seg.append([r, t0, t1, ar])
        out.append((o, a, [(r, t0, t1, min(1.0, ar / max(1e-6, 2 * math.pi * r * (t1 - t0)))) for r, t0, t1, ar in seg], co))
    return out


def nominal(d):
    for n in HEADS:
        if 0.93 * n <= d <= 1.01 * n: return n
    return None


def recognise(b):
    """-> dict(kind, d, L, bear, dir, dk, k) or None. bear: point under the head; dir: from head to tip."""
    if not b["solid"] or not b["f"]: return None
    size = [b["box"][3 + i] - b["box"][i] for i in range(3)]
    if max(size) > 170: return None
    cols = [c for c in columns(b, False) if any(s[3] > 0.45 for s in c[2]) or c[3]]
    best = None
    for o, a, seg, cones in cols:
        full = [s for s in seg if s[3] > 0.45]
        for r, t0, t1, cov in full:
            d = nominal(2 * r)
            if d is None: continue
            # the shank must be the thinnest long piece, and all the body must lie round this axis
            ext = [abs(dot(size, tuple(abs(x) for x in a)))]
            heads = [s for s in full if s[0] > r * 1.2 and any(abs(2 * s[0] - h) < 0.35 for h in HEADS[d])]
            csk = [c for c in cones if 35 < abs(c[4]) < 61 and (c[2] - c[1]) > 0.15 * d]
            corner = (b["box"][3] - b["box"][0], b["box"][4] - b["box"][1], b["box"][5] - b["box"][2])
            wide = sorted(corner)[1] if max(abs(x) for x in a) > 0.999 else 0
            if heads:
                h = max(heads, key=lambda s: s[0])
                if wide > 2 * h[0] + 1.2: continue
                up = (h[1] + h[2]) / 2 > (t0 + t1) / 2
                cand = ("screw", d, h, up)
            elif csk and not [s for s in full if s[0] > 0.62 * d * 2]:
                h = csk[0]; up = (h[1] + h[2]) / 2 > (t0 + t1) / 2; cand = ("countersunk", d, h, up)
                if wide > 2.3 * d: continue
            elif wide <= 2 * r + 0.3 and wide and (t1 - t0) >= 0.8 * d:
                cand = ("stud or pin", d, None, True)
            else: continue
            if best is None or (t1 - t0) > best[1]: best = (cand, t1 - t0, o, a, t0, t1, r)
    if best:
        (kind, d, h, up), _, o, a, t0, t1, r = best
        ends = [dot(sub(b["box"][:3], o), a), dot(sub(b["box"][3:], o), a)]; lo, hi = min(ends), max(ends)
        if max(abs(x) for x in a) < 0.999: lo, hi = min(t0, h[1] if h else t0), max(t1, h[2] if h else t1)
        if kind == "stud or pin": bear, tip, k, dk = hi, lo, 0.0, 0.0
        elif kind == "countersunk": bear, tip, k, dk = (hi, lo, 0, 2 * h[0]) if up else (lo, hi, 0, 2 * h[0])
        else: bear, tip, k, dk = (h[1], lo, hi - h[1], 2 * h[0]) if up else (h[2], hi, h[2] - lo, 2 * h[0])
        s = -1 if bear > tip else 1
        return dict(kind=kind, d=d, L=round(abs(bear - tip), 2), bear=add(o, a, bear), dir=tuple(s * x for x in a), dk=round(dk, 2), k=round(k, 2), r=r)
    # washer or nut: one hole on the axis of the body
    for o, a, seg, cones in columns(b, True):
        full = [s for s in seg if s[3] > 0.9]
        if len(full) != 1 or max(abs(x) for x in a) < 0.999: continue
        r, t0, t1, _ = full[0]; ax = max(range(3), key=lambda i: abs(a[i])); th = size[ax]; w = [size[i] for i in range(3) if i != ax]
        mid = [(b["box"][i] + b["box"][3 + i]) / 2 for i in range(3)]
        if off_axis(mid, o, a) > 0.1: continue
        rings = [s for c in columns(b, False) for s in c[2] if s[3] > 0.9 and off_axis(c[0], o, a) < 0.05]
        for n in HEADS:
            if rings and 1.0 * n < 2 * r <= 1.25 * n and th <= 0.45 * n and 1.7 * n <= max(w) <= 3.3 * n:
                return dict(kind="washer", d=n, L=round(th, 2), bear=tuple(mid), dir=a, dk=round(max(w), 2), k=0, r=r)
            if b["faces"] <= 30 and 0.78 * n <= 2 * r <= 1.02 * n and 0.4 * n <= th <= 1.3 * n and 1.55 * n <= min(w) <= 2.3 * n:
                return dict(kind="nut", d=n, L=round(th, 2), bear=tuple(mid), dir=a, dk=round(max(w), 2), k=0, r=r)
    return None


def load(path):
    d = json.load(gzip.open(path, "rt", encoding="utf-8"))
    found = []
    for b in d["bodies"]:
        q = recognise(b)
        if q: q["b"] = b; found.append(q)
    return d, found


if __name__ == "__main__":
    d, F = load(sys.argv[1])
    C = collections.Counter
    print(C(q["kind"] for q in F))
    t = collections.defaultdict(C)
    for q in F: t[q["b"]["path"][:34]][q["kind"]] += 1
    for p, c in t.items(): print(f"  {p:36s}", dict(c))
    s = C((q["kind"], f"M{q['d']:g}x{q['L']:g}", q["dk"], q["k"]) for q in F)
    for k, n in sorted(s.items(), key=lambda x: (x[0][0], x[0][1])): print(f"  {n:4d} {k}")
    ids = {q["b"]["i"] for q in F}
    named = [b for b in d["bodies"] if re.search(r"\bM\d+ ?x ?\d|screw|bolt|washer|\bnut|stud|grub|SHCS", b["name"], re.I) and b["i"] not in ids]
    print("named like a fastener but not found:", len(named))
    for n, c in C(re.sub(r"( \(\d+\))+$", "", b["name"])[:70] for b in named).most_common(60): print("   ", c, n)
