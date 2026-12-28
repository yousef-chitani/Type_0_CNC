"""Do the sheet and timber parts of v7C fit what the budget pays for? Prints one layout per sheet and per bar.

    python -X utf8 tools/v7c_nest.py          # exit code 1 if something does not fit

Sizes are those drawn by tools/fusion/v7c_bench.py and v7c_enclosure.py (their checks compare). Every sheet can be cut with straight
through cuts (guillotine), as a shop saw needs; KERF is left between parts. The search is random with a fixed seed, so it always gives the same answer."""
import random, sys
KERF = 4
SHEETS = {
    "ply 18, 2440 x 1220": (1, [("bench top", 1035, 910), ("shelf", 898, 871), ("electronics plate", 820, 310), ("electronics door left", 432, 480), ("electronics door right", 432, 480), ("monitor arm plate", 262, 237)]),
    "white sheet 3, 2440 x 1220": (2, [("rear panel", 732, 881), ("roof", 910, 732), ("inner upper wall left", 844, 307), ("inner upper wall right", 844, 307), *[("lower cheek %d" % k, 270, 75) for k in range(1, 5)],
        ("left cover side", 910, 603), ("left cover top", 865, 69), ("left cap", 44, 42), ("front strip left", 580, 69), ("rear strip left", 583, 66),
        ("right door", 800, 529), ("right door packer", 583, 38), ("kerb strip front", 230, 51), ("kerb strip rear", 95, 51), ("right roof", 802, 149), ("right rear cap", 124, 38), ("rear strip right", 583, 146),
        ("console back", 580, 95), ("console cap", 219, 63), ("beam lip", 810, 45),
        ("partition", 985, 484), ("bench side", 663, 253), ("electronics plate face", 820, 310), ("sump door", 538, 498)]),
}


BARS = {"38x89": 6, "38x63": 10}      # lengths of 2.4 m that the budget pays for (T03, T04)
KEPT = [("lower rail", "38x63", n) for n in (871, 871, 720, 720)] + [("shelf ledge", "38x63", n) for n in (720, 720)]     # v6.1's own, unchanged


def timber():
    """Every CLS piece drawn: (name, section, length). "2 x" is two boards glued and screwed together."""
    import re, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "fusion"))
    import v7c_bench, v7c_enclosure; out = list(KEPT) + [("brace rear", "38x63", 997), ("brace left", "38x63", 723)]
    for n in [b[0] for b in v7c_bench.BOXES + v7c_enclosure.BOXES]:
        m = re.match(r"(.*), (2 x )?CLS (38x\d+), ([\d.]+) long", n)
        if m: out += [(m[1], m[3], float(m[4]))] * (2 if m[2] else 1)
    return out


def bars(parts, n, length=2390, tries=40000):
    rng = random.Random(3)
    for _ in range(tries):
        left = [length]*n; got = [[] for _ in range(n)]
        for p in sorted(parts, key=lambda p: -p[2]*(.75+.5*rng.random())):
            fit = [k for k in range(n) if left[k] >= p[2]]
            if not fit: break
            k = min(fit, key=lambda k: left[k]); left[k] -= p[2]+KERF; got[k].append(p)
        else: return got


def place(parts, W, H, n, rng):
    """Guillotine packing: best short side fit, free rectangles split along the shorter or longer rest."""
    free = [(k, 0, 0, W, H) for k in range(n)]; out = []
    for name, a, b in parts:
        best = None
        for i, (k, x, y, w, h) in enumerate(free):
            for p, q in ((a, b), (b, a)):
                if p <= w and q <= h:
                    s = (min(w-p, h-q) + rng.random()*30, i, p, q)
                    if best is None or s < best: best = s
        if best is None: return None
        _, i, p, q = best; k, x, y, w, h = free.pop(i); out.append((k, name, x, y, p, q)); r, t = w-p-KERF, h-q-KERF
        if (r < t) == (rng.random() < .8): new = [(k, x+p+KERF, y, r, q), (k, x, y+q+KERF, w, t)]
        else: new = [(k, x+p+KERF, y, r, h), (k, x, y+q+KERF, p, t)]
        free += [f for f in new if f[3] > 20 and f[4] > 20]
    return out


def nest(parts, W, H, n, tries=60000):
    rng = random.Random(7)
    for _ in range(tries):
        order = sorted(parts, key=lambda p: -p[1]*p[2]*(.4+1.2*rng.random())); r = place(order, W, H, n, rng)
        if r: return r


if __name__ == "__main__":
    ok = True
    for name, (n, parts) in SHEETS.items():
        r = nest(parts, 2440, 1220, n); area = sum(a*b for _, a, b in parts)/(n*2440*1220)
        print("%s: %d sheet(s), %d parts, %.0f %% used: %s" % (name, n, len(parts), 100*area, "fits" if r else "DOES NOT FIT")); ok &= bool(r)
        for k, part, x, y, p, q in sorted(r or []): print("   sheet %d  %-32s at %4d, %4d  size %4d x %4d" % (k+1, part, x, y, p, q))
    T = timber(); import v7c_bench
    drawn = [sorted((b[1]-b[0], b[3]-b[2], b[5]-b[4])) for _, b, _ in v7c_bench.BOXES]
    for part in ("electronics plate", "electronics door left", "electronics door right", "partition", "bench side", "electronics plate face", "sump door"):
        a, b, t = next((a, b, 18 if s.startswith("ply") else 3) for s, (_, L) in SHEETS.items() for n, a, b in L if n == part)
        if sorted((a, b, t)) not in drawn: print("BAD: %s is not drawn as %d x %d x %d" % (part, a, b, t)); ok = False
    for sec, n in BARS.items():
        P = [p for p in T if p[1] == sec]; r = bars(P, n); print("CLS %s: %d lengths of 2.4 m, %d pieces, %.1f m: %s" % (sec, n, len(P), sum(p[2] for p in P)/1000, "fits" if r else "DOES NOT FIT")); ok &= bool(r)
        for k, b in enumerate(r or []): print("   length %2d, %4.0f left: %s" % (k+1, 2400-sum(p[2]+KERF for p in b), "; ".join("%s %g" % (p[0], p[2]) for p in b)))
    sys.exit(0 if ok else 1)
