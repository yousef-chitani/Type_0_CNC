"""Digital twin part 2: does every screw in Type_0_v6.1 fit its holes? (docs/must-verify.md 4.3 and 4.10)

    python -X utf8 tools/twin/fastener_check.py FACES.json.gz PROBE.json [-v] [--plant] [--register docs/fasteners.csv] [--with OTHER.json.gz]

--plant moves good screws to wrong places and checks that this is noticed.
--register writes one row per screw with its number (F07-03 = joint 7, screw 3; its holes are H07-03a, b, ... from the head
down). A screw of the same thread found again within 1 mm keeps its number, also when its length changed;
so does one that moved further but kept its body name.

--with tests the screws of another export (such as Type_0_v6's) against the parts in FACES.

1. Finds the screws by shape (fasteners.py).
2. Asks Fusion's own solids, read-only, which bodies hold metal along each shank, just inside the thread,
   round the head and under the head (kept in PROBE.json; delete it to ask again).
3. Compares with the holes and prints pass or fail per screw. Exit 0 = every screw fits."""
import collections, csv, json, math, pathlib, re, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from fasteners import add, columns, dot, load, norm, off_axis, sub
from fusion_export import DOC, Fusion

STEP, RING = 1.0, 8
SUPPLIER = (((-235, 516, 594), "inside the supplier's motor mount HM10-60"), ((-235, 438, 730), "inside the supplier's part under the Z motor"), ((-249, 438, 733), "inside the supplier's part under the Z motor"), ((396, 607, 478), "clamp screw of the supplier's coupler"))
OTHER = "Type_0_v6"       # where the bodies of --with come from
GAPS = (0.15, 0.4, 0.7, 1.1, 1.5, 1.9, 2.4, 3.0, 4.0, 5.0)   # how far under the head to look for a seat, mm
PROBE = r'''
import adsk.core, adsk.fusion, json, time
def run(_context):
    app = adsk.core.Application.get()
    doc = next(d for d in app.documents if d.name.split(" v")[0] == %(doc)r); lists = []
    for d in (doc, next((d for d in app.documents if d.name.split(" v")[0] == %(other)r), doc)):
        root = adsk.fusion.Design.cast(d.products.itemByProductType("DesignProductType")).rootComponent
        items = [b for b in root.bRepBodies]
        for o in root.allOccurrences:
            for b in o.bRepBodies: items.append(b)
        lists.append(items)
    jobs = json.load(open(%(inp)r, encoding="utf-8")); out = []; t0 = time.time(); n = %(start)d
    P = adsk.core.Point3D.create; IN = adsk.fusion.PointContainment.PointInsidePointContainment
    while n < len(jobs):
        i, name, pts = jobs[n]; b = lists[i >= 100000][i %% 100000]
        if b.name != name: raise RuntimeError("the model changed since the export: " + b.name + " is not " + name)
        out.append("".join("1" if b.pointContainment(P(x/10, y/10, z/10)) == IN else "0" for x, y, z in pts)); n += 1
        if time.time() - t0 > 4.0: break
    json.dump(out, open(%(tmp)r, "w"))
    print(json.dumps({"next": n, "modified": doc.isModified}))
'''


def frame(a):
    u = (1, 0, 0) if abs(a[0]) < 0.9 else (0, 1, 0); u = sub(u, tuple(dot(u, a) * x for x in a)); n = norm(u); u = tuple(x / n for x in u)
    return u, (a[1] * u[2] - a[2] * u[1], a[2] * u[0] - a[0] * u[2], a[0] * u[1] - a[1] * u[0])


def points(q):
    """Axis and ring points down the shank, a ring round the middle of the head, a ring under it."""
    a = q["dir"]; u, v = frame(a); R = lambda r, t: [add(add(add(q["bear"], a, t), u, r * math.cos(k * 2 * math.pi / RING)), v, r * math.sin(k * 2 * math.pi / RING)) for k in range(RING)]
    n = max(1, int((q["L"] - 0.4) / STEP)); ts = [0.3 + i * (q["L"] - 0.6) / n for i in range(n + 1)]; p = []
    for t in ts: p += [add(q["bear"], a, t)] + R(q["d"] / 2 - 0.08, t)
    if q["k"]: p += R(q["dk"] / 2 - 0.08, -q["k"] / 2) + [x for g in GAPS for x in R((q["dk"] / 2 + q["d"] * 0.58) / 2, g)]
    return ts, p


def probe(d, F, cache):
    if cache.exists(): return json.loads(cache.read_text())
    mine = {q["b"]["i"] for q in F}; jobs = []; key = []
    for n, q in enumerate(F):
        lo = [q["b"]["box"][i] - 0.3 for i in range(3)]; hi = [q["b"]["box"][3 + i] + 0.3 for i in range(3)]; _, p = points(q)
        for b in d["bodies"]:
            if b["i"] == q["b"]["i"] or not b["vis"] or not b["solid"]: continue
            if all(b["box"][i] < hi[i] and b["box"][3 + i] > lo[i] for i in range(3)): jobs.append([b["i"], b["name"], [[round(x, 4) for x in y] for y in p]]); key.append([n, b["i"]])
    inp, tmp = cache.with_suffix(".in"), cache.with_suffix(".slice"); inp.write_text(json.dumps(jobs), encoding="utf-8")
    fu = Fusion(); i = 0; out = []; t = time.time()
    while i < len(jobs):
        a = json.loads(fu.script(PROBE % {"doc": d.get("doc", DOC), "other": OTHER, "inp": str(inp), "tmp": str(tmp), "start": i})); out += json.loads(tmp.read_text()); i = a["next"]; time.sleep(0.2)
    print(f"asked Fusion about {len(jobs)} screw and body pairs, {sum(len(j[2]) for j in jobs)} points, {time.time() - t:.0f} s; document modified: {a['modified']}")
    inp.unlink(); tmp.unlink(); r = [k + [s] for k, s in zip(key, out)]; cache.write_text(json.dumps(r)); return r


def judge(d, F, P):
    B = {b["i"]: b for b in d["bodies"]}; per = collections.defaultdict(list); holes = {}
    for n, i, s in P: per[n].append((i, s))
    for n, q in enumerate(F):
        ts, pts = points(q); a = q["dir"]; r = q["d"] / 2; q["stack"] = []; q["bad"] = []; q["seat"] = 99; m = 1 + RING; step = q["L"] / len(ts)
        for i, s in per[n]:
            if i not in holes: holes[i] = columns(B[i], True)
            axis = [ts[k] for k in range(len(ts)) if s[k * m] == "1"]; ring = [s[k * m + 1:k * m + m].count("1") for k in range(len(ts))]
            h = s[len(ts) * m:]; head = h[:RING].count("1"); seat = next((g for n_, g in enumerate(GAPS) if h[RING * (n_ + 1):RING * (n_ + 2)].count("1") >= 3), 99) if q["k"] else 99
            best = None
            for o, ha, seg, cones in holes[i]:
                if abs(dot(ha, a)) < 0.9998: continue
                off = off_axis(q["bear"], o, ha)
                if off > 0.75 * q["d"]: continue
                sg = 1 if dot(ha, a) > 0 else -1; sh = dot(sub(o, q["bear"]), a)
                for hr, t0, t1, cov in seg:
                    lo, hi = sorted((sh + sg * t0, sh + sg * t1)); over = min(hi, q["L"]) - max(lo, 0)
                    if over < 0.3 or cov < 0.3 or hr > 1.5 * q["d"]: continue
                    c = (hr, off, lo, hi, over, cov)
                    if best is None or hr < best[0] - 0.05 or (abs(hr - best[0]) < 0.05 and over > best[4]): best = c
            rec = dict(body=B[i]["name"], i=i, axis=round(len(axis) * step, 1), ring=round(sum(1 for x in ring if x == RING) * step, 1), part=round(sum(1 for x in ring if 0 < x < RING) * step, 1), head=head, seat=seat, hole=best,
                       at=min([t for t, x in zip(ts, ring) if x] + axis + ([max(best[2], 0)] if best else []) or [99]))
            if best or axis or any(ring) or head: q["stack"].append(rec)
            q["seat"] = min(q["seat"], seat)
        q["stack"].sort(key=lambda x: x["at"]); hold = 0.0
        for x in q["stack"]:
            h = x["hole"]
            if h is None:
                if x["axis"] >= 0.8: q["bad"].append(("no hole", f"no hole in {x['body']}, {x['axis']:.0f} mm of solid"))
                elif x["ring"] + x["part"] >= 0.8: q["bad"].append(("clash", f"shank cuts into {x['body']} over {x['ring'] + x['part']:.0f} mm"))
            else:
                hr, off, lo, hi, over, cov = h; free = not (x["axis"] or x["ring"] or x["part"])
                last = x is q["stack"][-1] or B[x["i"]]["name"].upper().find("NUT") >= 0
                if hr <= 1.01 * r and (hr < 0.97 * r or last):
                    x["use"] = "thread"; hold = max(hold, over)
                    if off > 0.05: q["bad"].append(("off centre", f"thread in {x['body']} is {off:.2f} mm off"))
                else:
                    x["use"] = "clearance"
                    if hr <= 1.01 * r: hr = r + 0.25 * (q["d"] >= 5) + 0.15          # drawn at the thread size: allow a normal clearance hole
                    if cov < 0.75 and free: x["use"] = "slot"
                    elif off > hr - r + 0.02: q["bad"].append(("off centre", f"hole in {x['body']} is {off:.2f} mm off, {hr - r:.2f} allowed"))
                if x["axis"] >= 0.8: q["bad"].append(("bottoms", f"tip is {x['axis']:.1f} mm past the bottom of the hole in {x['body']}"))
            if x["head"]: q["bad"].append(("head", f"head sits in {x['body']} ({x['head']} of {RING} points)"))
        q["hold"] = hold
        if q["kind"] in ("screw", "countersunk"):
            if not hold: q["bad"].append(("nothing holds it", "no thread or nut anywhere on it"))
            elif hold < 0.99 * q["d"]: q["bad"].append(("short", f"only {hold:.1f} mm of thread for M{q['d']:g}"))
            if q["k"] and q["seat"] == 99: q["bad"].append(("no seat", "nothing under the head"))
            elif q["k"] and q["seat"] > 0.4: q["bad"].append(("drawn high", f"head drawn {GAPS[GAPS.index(q['seat']) - 1]:.1f} to {q['seat']:.1f} mm above its seat"))
        q["own"] = next((why for p, why in SUPPLIER if norm(sub(p, q["bear"])) < 42 and q["b"]["path"].startswith("Machine") and q["d"] <= 4 and "x" not in q["b"]["name"]), "")
        if q["own"]: q["bad"] = []


def register(F, path):
    """Joint = same size, same parts, same direction. Old numbers are kept by position."""
    old = list(csv.DictReader(open(path, encoding="utf-8"))) if path.exists() else []
    where = lambda r: tuple(float(r[k]) for k in ("x", "y", "z"))
    size = lambda q: f"M{q['d']:g} x {q['L']:g}"
    points_to = lambda q: "+-"[min(q["dir"]) < -0.5] + "XYZ"[max(range(3), key=lambda i: abs(q["dir"][i]))]
    part = lambda x: x["body"].split(" | ")[-1] if " | " in x["body"] else x["body"]
    joints = collections.defaultdict(list); used = {int(r["number"][1:].split("-")[0]) for r in old}
    for q in F:
        lab = q["b"]["name"].split(" | ")[0] if " | " in q["b"]["name"] else ""
        joints[(q["kind"], size(q), lab, tuple(sorted({x["i"] for x in q["stack"] if (x["hole"] or x["axis"] >= 0.8) and (not re.search("washer|nut|nyloc|spacer|stud", part(x), re.I) or "Ballscrew" in part(x))})), tuple(round(v) for v in q["dir"]))].append(q)
    here = lambda r: any(r["size"].split(" x ")[0] == f"M{q['d']:g}" and r["points to"] == points_to(q) and norm(sub(where(r), q["bear"])) < 1.0 for q in F)
    names = collections.Counter(q["b"]["name"] for q in F); moved = {r["body"]: r["number"] for r in old if names[r["body"]] == 1 and not here(r)}   # same body, new place: keeps its number
    rows = []
    for key, qs in sorted(joints.items(), key=lambda j: (min(q["bear"][2] for q in j[1]) // 50, j[0][2], min(q["bear"] for q in j[1]))):
        qs.sort(key=lambda q: tuple(round(v, 1) for v in q["bear"])); keep = {}
        for q in qs:
            for r in old:
                if r["size"].split(" x ")[0] == f"M{q['d']:g}" and r["points to"] == points_to(q) and norm(sub(where(r), q["bear"])) < 1.0: keep[id(q)] = r["number"]; break   # a new length keeps the number
            if id(q) not in keep and q["b"]["name"] in moved: keep[id(q)] = moved[q["b"]["name"]]
        nums = [int(n[1:].split("-")[0]) for n in keep.values()]
        g = collections.Counter(nums).most_common(1)[0][0] if nums else next(n for n in range(1, 9999) if n not in used); used.add(g)
        taken = {int(n.split("-")[1]) for n in keep.values() if int(n[1:].split("-")[0]) == g}
        for q in qs:
            n = keep.get(id(q))
            if not n: k = next(k for k in range(1, 999) if k not in taken); taken.add(k); n = f"F{g:02d}-{k:02d}"
            holes = "; ".join(f"{'abcdefgh'[min(i, 7)]} {part(x)}: " + (f"{2 * x['hole'][0]:.1f} {x.get('use', '')}" if x["hole"] else "NO HOLE" if x["axis"] >= 0.8 else "touches") for i, x in enumerate(q["stack"]))
            rows.append({"number": n, "joint": key[2], "kind": q["kind"], "size": size(q), "head": q["dk"] or "", "x": round(q["bear"][0], 2), "y": round(q["bear"][1], 2), "z": round(q["bear"][2], 2),
                         "points to": points_to(q), "holes from the head down (diameter, use)": holes, "held by mm": round(q["hold"], 1),
                         "result": "FAIL" if q["bad"] else "supplier" if q["own"] else "ok", "why": "; ".join(dict.fromkeys(t for _, t in q["bad"])) or q["own"], "body": q["b"]["name"]})
    rows.sort(key=lambda r: [int(v) for v in r["number"][1:].split("-")])
    with open(path, "w", encoding="utf-8", newline="") as f: w = csv.DictWriter(f, list(rows[0])); w.writeheader(); w.writerows(rows)
    print(f"{path}: {len(rows)} screws in {len({r['number'].split('-')[0] for r in rows})} joints, {len(old)} rows before")


def plant(d, F):
    """Moves screws that fit into places where they cannot, asks Fusion again, and counts how many are noticed."""
    good = [q for q in F if not q["bad"] and q["k"] and q["hold"]]; ok = True
    for what, dr, dl, up in (("1 mm to the side", 1.0, 0, 0), ("7 mm to the side (no hole there)", 7.0, 0, 0), ("drawn 3 mm high", 0, 0, 3.0), ("so short that it holds by 2 mm", 0, -1, 0)):
        G = []
        for q in good:
            u, v = frame(q["dir"]); g = dict(q, bear=add(add(q["bear"], u, dr * 0.8), v, dr * 0.6)); g["bear"] = add(g["bear"], g["dir"], -up)
            if dl: g["L"] = round(max(x["hole"][2] for x in q["stack"] if x.get("use") == "thread") + 2.0, 2)
            G.append(g)
        judge(d, G, probe(d, G, pathlib.Path(sys.argv[2]).with_suffix(".plant"))); pathlib.Path(sys.argv[2]).with_suffix(".plant").unlink()
        miss = [g for g in G if not g["bad"]]; ok &= len(miss) <= 0.02 * len(G)
        print(f"planted: {what}: noticed {len(G) - len(miss)} of {len(G)}", "; missed " + ", ".join(sorted({f"M{g['d']:g}x{g['L']:g} {g['b']['name'][:20]}" for g in miss})[:5]) if miss else "")
    print("PASS" if ok else "FAIL", "the check notices planted faults"); return 0 if ok else 1


def main():
    d, F = load(sys.argv[1])
    if "--with" in sys.argv:
        _, F = load(sys.argv[sys.argv.index("--with") + 1])
        for q in F: q["b"] = dict(q["b"], i=q["b"]["i"] + 100000)
        d["bodies"] += [dict(b, i=b["i"] + 100000) for b in _["bodies"] if b["vis"]]
    else: F = [q for q in F if q["b"]["path"].startswith(("Machine", "Screws", "Tool rack (v7C)", "Bed (v7C)", "Bench (v7C)", "Rails and screws (v7C)"))]
    F = [q for q in F if True and q["b"]["vis"] and q["kind"] not in ("washer", "nut")]
    judge(d, F, probe(d, F, pathlib.Path(sys.argv[2])))
    if "--plant" in sys.argv: return plant(d, F)
    if "--register" in sys.argv: register(F, pathlib.Path(sys.argv[sys.argv.index("--register") + 1]))
    groups = collections.defaultdict(list)
    for q in F:
        g = (q["kind"], f"M{q['d']:g}x{q['L']:g}", " > ".join(re.sub(r"( \(\d+\))+$", "", x["body"])[:44] for x in q["stack"]))
        groups[g].append(q)
    bad = 0
    for (kind, size, st), qs in sorted(groups.items(), key=lambda g: (not any(q["bad"] for q in g[1]), g[0])):
        w = [q for q in qs if q["bad"]]; bad += len(w); why = collections.Counter(t for q in w for _, t in q["bad"])
        src = collections.Counter(q["b"]["path"].split("+")[-1][:50] for q in qs)
        print(f"{'FAIL' if w else 'ok  '} {len(w) if w else len(qs)} of {len(qs)}  {kind} {size}  [{st}]  thread {min(q['hold'] for q in qs):.1f}" )
        for t, c in why.most_common(6): print(f"        {c} x {t}")
        if w or "-v" in sys.argv: print("        at", "; ".join("%.1f %.1f %.1f" % q["bear"] for q in (w or qs)[:8]), "| body", qs[0]["b"]["name"][:40], "|", dict(src))
    kinds = collections.Counter(k for q in F for k in {k for k, _ in q["bad"]})
    print(f"\n{len(F)} screws and studs, {len(F) - bad} fit, {bad} do not: {dict(kinds)}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
