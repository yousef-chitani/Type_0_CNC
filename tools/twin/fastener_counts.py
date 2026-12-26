"""Digital twin part 2: screws, nuts and washers needed against the parts list (docs/must-verify.md 4.10).

    python -X utf8 tools/twin/fastener_counts.py [FACES.json.gz] [-v]

Needed: docs/fasteners.csv, one row per screw, by thread, length, head and material. Nuts, washers, head heights and screws
that are not in the register come from FACES (fusion_export.py), the newest cad/v6/v61_round_faces_*.json.gz if not given.
Named: the counts in the specification text of the lines in LINES. Bought: the pieces in the same line's order text (pack
sizes and spares included), or the line's own quantity if it is one size. Prices are never printed.
Every row and every size is either counted or printed as not read. Counts are given as drawn and with the length changes in
CHANGES. -v lists the joints behind each line. Exit 1 = something is short or was not read."""
import collections, csv, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from fasteners import load, norm, sub

LINES = {"X18": "A2", "X20": "steel", "X21": "steel", "X25": "steel"}
WET = re.compile(r"ATC|Y Splash|KSS")                                # joints of X18: stainless
CHANGES = {"rack carriages": (("F15", "F16", "F17", "F18"), 8), "tool forks": (tuple(f"F{n}" for n in range(43, 50)), 16), "Z ballscrew nut": (("F115",), 16)}
NOT_FIXINGS = {"M8 x 55": "home sensor body (E10)", "M10 x 9": "threaded end of the rack cylinder (supplier's)"}
num = lambda s: float(s.replace(",", "."))


def bought():
    """-> pieces per (thread, length, head, material): named in the text, really bought, reused; the lines; what was not read"""
    text, buy, reused, odd, src = collections.Counter(), collections.Counter(), collections.Counter(), [], collections.defaultdict(set)
    rows = {r["id"]: r for r in csv.DictReader(open(ROOT / "docs/bom.csv", encoding="utf-8-sig"))}; X = r"\s?[×x]\s?"; SIZE = rf"M(\d+){X}(\d+)"
    head = lambda s: "countersunk" if re.search("CSK|countersunk", s) else "low" if re.search("low-head", s, re.I) else "socket"
    other = {"washer": "washer", "nyloc": "lock nut"}
    for i, mat in LINES.items():
        r = rows[i]; t, p = r["specification"], r["price_listed"]; T, P, U = collections.Counter(), collections.Counter(), collections.Counter()
        if r["unit"] == "pcs":                                      # one size: the line's quantity is what is bought
            d, L = re.search(SIZE, r["item"] + " " + t).groups(); k = (int(d), num(L), "countersunk" if "ountersunk" in t else "socket", mat)
            n = re.search(rf"= (\d+) × M{d} × {L}\b", t); T[k] = int(n[1]) if n else int(re.search(r"\((\d+) needed", r["item"])[1]); P[k] = int(r["qty"]); note = "one size"
        else:
            for m in re.finditer(rf"(\d+){X}{SIZE}([^,.:+]*)", t): T[(int(m[2]), num(m[3]), head(m[4]), mat)] += int(m[1])
            for m in re.finditer(rf"(\d+){X}M(\d+) (washer|nyloc)", t): T[(int(m[2]), 0, other[m[3]], mat)] += int(m[1])
            a = len(re.findall(rf"\d+{X}{SIZE}", t))
            for m in re.finditer(r"the (\d+) \S+ M(\d+)[×x](\d+) are PrintNC's", t): U[(int(m[2]), num(m[3]), "socket", mat)] += int(m[1]); a += 1
            q = re.sub("£[0-9.]+", "", p); c = 0
            for m in re.finditer(rf"{SIZE}([^,=×]*)×(\d+)", q): P[(int(m[1]), num(m[2]), head(m[3]), mat)] += int(m[4]); c += 1
            for m in re.finditer(r"M(\d+) (washer|nyloc) ×(\d+)", q): P[(int(m[1]), 0, other[m[2]], mat)] += int(m[3])
            said, saidp = len(re.findall(SIZE, t)), len(re.findall(SIZE, q)); note = f"text {a} of {said} sizes read, order {c} of {saidp}"
            if a != said or c != saidp: odd.append(f"{i}: {note}")
            for k in set(T) ^ set(P): odd.append(f"{i}: {k} is only in the {'text' if k in T else 'order'}")
        for A, C in ((text, T), (buy, P), (reused, U)): A.update(C)
        for k in T | P: src[k].add(i)
        print(f"  {i}: {note}; {sum(T.values())} pieces named, {sum(P.values())} bought")
    return text, buy, reused, src, odd


def needed(F):
    """-> one record per register row: (number, key or None, why not counted), head height taken from the export"""
    rows = list(csv.DictReader(open(ROOT / "docs/fasteners.csv", encoding="utf-8"))); out = []; used = set()
    for r in rows:
        m = re.fullmatch(r"M(\d+) x ([\d.]+)", r["size"]); at = tuple(float(r[k]) for k in "xyz")
        q = next((q for q in F if q["b"]["i"] not in used and q["b"]["name"] == r["body"] and norm(sub(q["bear"], at)) < 0.05), None)
        if q: used.add(q["b"]["i"])
        if not m: out.append((r, None, "SIZE NOT READ")); continue
        d, L = int(m[1]), float(m[2]); mat = "A2" if WET.search(r["joint"]) else "steel"
        if r["kind"] == "countersunk": head = "countersunk"
        elif r["kind"] == "stud or pin": head = "grub" if L <= d else "stud"
        else: head = "low" if (q and q["k"] < 0.8 * d) else "socket"
        why = "supplier's own" if r["result"] == "supplier" else NOT_FIXINGS.get(r["size"], "") if r["kind"] == "stud or pin" else ""
        out.append((r, (d, L, head, mat), why if q or why else "NOT IN THE EXPORT"))
    return rows, out, used


def unregistered(d, F, used):
    """Screws of the machine drawn in the export that have no row: by name, only to report them. The two halves of a cut screw count once."""
    ids = {q["b"]["i"] for q in F}; out = collections.defaultdict(list)
    for b in d["bodies"]:
        if not b["vis"] or b["i"] in ids or not re.search(r"\bM\d+ ?x ?\d|coupling screw|thumbscrew", b["name"]): continue
        mid = tuple((b["box"][k] + b["box"][3 + k]) / 2 for k in range(3)); name = re.sub(r"( \(\d+\))+$", "", b["name"].split(" | ")[-1]); name = re.sub(r" \d+$", "", name)
        if not any(norm(sub(mid, o)) < 20 and sum(abs(mid[k] - o[k]) < 0.2 for k in range(3)) >= 2 for o in out[name]): out[name].append(mid)
    return out


def table(N0, N1, T, P, U, src, joints, verbose):
    def res(n, k):
        have = P[k] + U[k]
        return "-" if not n and not have else "NOT IN LIST" if not have else f"SHORT {n - have}" if n > have else "not used" if not n else f"spare {have - n}" if have > n else "exact"
    print(f"\n  {'size':27s} {'drawn':>6s} {'changed':>8s} {'named':>6s} {'bought':>7s}  {'as drawn':12s} {'with changes':12s} line")
    for k in sorted(set(N0) | set(N1) | set(P) | set(T), key=lambda k: (k[2] in ("washer", "lock nut"), k)):
        name = f"M{k[0]}" + (f" x {k[1]:g}" if k[1] else "") + f" {k[2]} {k[3]}"
        print(f"  {name:27s} {N0[k]:6d} {N1[k]:8d} {T[k]:6d} {P[k]:7d}  {res(N0[k], k):12s} {res(N1[k], k):12s} {', '.join(sorted(src[k])) if k in src else ''}" + (f" + {U[k]} reused" if U[k] else ""))
        if verbose: print("       ", ", ".join(f"{j} {c}" for j, c in collections.Counter(joints[k]).items()))
    miss = lambda N: sum(max(0, N[k] - P[k] - U[k]) for k in N)
    print(f"  pieces missing: {miss(N0)} as drawn, {miss(N1)} with the changes"); return miss(N0) + miss(N1)


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("-")]; faces = a[0] if a else str(max((ROOT / "cad/v6").glob("v61_round_faces_*.json.gz")))
    d, F = load(faces); F = [q for q in F if q["b"]["vis"] and q["b"]["path"].startswith(("Machine", "Screws"))]
    print("Parts list:"); T, P, U, src, odd = bought()
    rows, N, used = needed([q for q in F if q["kind"] not in ("washer", "nut")]); extra = unregistered(d, F, used)
    left = collections.Counter(w for _, _, w in N if w)
    print(f"Register: {len(rows)} rows in the file, {len(N)} read: {sum(not w for _, _, w in N)} counted, {sum(left.values())} left out: {dict(left)}")
    base = [(r["number"].split("-")[0], k) for r, k, w in N if not w]
    cut = [("cut in two, no number", (6, 12.0, "socket", "steel"))] * len(extra.get("M6x12", []))
    for q in F:                                                       # nuts and washers have no rows; M8 nuts belong to the sensors
        if q["kind"] == "washer": base.append(("washer", (q["d"], 0, "washer", "A2" if WET.search(q["b"]["name"]) else "steel")))
        elif q["kind"] == "nut" and q["d"] != 8: base.append(("nut", (q["d"], 0, "lock nut", "A2")))
    print("Drawn in the model without a number:", ", ".join(f"{len(v)} x {n}" for n, v in extra.items()))
    print("Changes:", "; ".join(f"{k} ({len([1 for j, _ in base if j in v[0]])} screws) to {v[1]} long" for k, v in CHANGES.items()))
    new = {j: float(L) for js, L in CHANGES.values() for j in js}; N0, N1, joints = collections.Counter(), collections.Counter(), collections.defaultdict(list)
    for j, k in base + cut: N0[k] += 1; joints[k].append(j); N1[(k[0], new.get(j, k[1]), k[2], k[3])] += 1
    s = table(N0, N1, T, P, U, src, joints, "-v" in sys.argv)
    for o in odd: print("NOT READ:", o)
    bad = [r["number"] for r, _, w in N if w.isupper()]
    if bad: print("NOT COUNTED:", ", ".join(bad))
    return 1 if s or odd or bad else 0


if __name__ == "__main__": raise SystemExit(main())
