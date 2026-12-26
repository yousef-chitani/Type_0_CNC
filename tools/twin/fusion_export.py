"""Digital twin part 2: exports every round face of the open Type_0_v6.1 from Fusion (read-only).

    python -X utf8 tools/twin/fusion_export.py OUT.json.gz [document [group,group...]]

One record per body: name, where it sits, visible or not, box, volume, and its cylinder and cone faces
(a point on the axis, the axis, radius, start and end along the axis, hole or shaft, how much of the full
turn it covers). Millimetres. Works in slices of a few seconds so that Fusion stays usable. Finds Fusion's
own port by itself (the MathWorks service often holds the usual one, 27182)."""
import gzip, json, pathlib, re, subprocess, sys, tempfile, time, urllib.request

DOC = "Type_0_v6.1"
SCRIPT = r'''
import adsk.core, adsk.fusion, json, time, math
def run(_context):
    app = adsk.core.Application.get()
    doc = next(d for d in app.documents if d.name.split(" v")[0] == %(doc)r)
    root = adsk.fusion.Design.cast(doc.products.itemByProductType("DesignProductType")).rootComponent; only = %(only)r
    items = [("", b) for b in root.bRepBodies]
    for o in root.allOccurrences:
        for b in o.bRepBodies: items.append((o.fullPathName, b))
    CY, CO = adsk.core.SurfaceTypes.CylinderSurfaceType, adsk.core.SurfaceTypes.ConeSurfaceType
    t0 = time.time(); out = []; i = %(start)d; k = %(face)d; faces = 0
    r = lambda v: round(v * 10, 4)
    while i < len(items):
        path, b = items[i]
        if only and not path.startswith(tuple(only)): i += 1; continue
        bb = b.boundingBox; fs = b.faces; n = fs.count
        rec = {"i": i, "path": path, "name": b.name, "vis": b.isVisible, "solid": b.isSolid, "faces": n, "part": k,
               "box": [r(v) for p in (bb.minPoint, bb.maxPoint) for v in (p.x, p.y, p.z)], "f": []}
        if k == 0: rec["vol"] = round(b.volume * 1000, 2)
        while k < n:
            f = fs.item(k); k += 1; faces += 1; g = f.geometry; st = g.surfaceType
            if st in (CY, CO):
                o, a = g.origin, g.axis; rad = g.radius
                L = math.sqrt(a.x*a.x + a.y*a.y + a.z*a.z); ax = (a.x/L, a.y/L, a.z/L); ts = []
                for e in f.edges:
                    for p in (e.startVertex.geometry if e.startVertex else None, e.endVertex.geometry if e.endVertex else None, e.pointOnEdge):
                        if p: ts.append((p.x-o.x)*ax[0] + (p.y-o.y)*ax[1] + (p.z-o.z)*ax[2])
                p = f.pointOnFace; ok, nv = f.evaluator.getNormalAtPoint(p)
                t = (p.x-o.x)*ax[0] + (p.y-o.y)*ax[1] + (p.z-o.z)*ax[2]
                out_ = (p.x-o.x-t*ax[0])*nv.x + (p.y-o.y-t*ax[1])*nv.y + (p.z-o.z-t*ax[2])*nv.z
                if not ts: ts = [t]
                rec["f"].append(["c" if st == CY else "k", r(o.x), r(o.y), r(o.z)] + [round(v, 6) for v in ax] +
                    [r(rad), r(min(ts)), r(max(ts)), 1 if out_ < 0 else 0, round(f.area * 100, 3), round(getattr(g, "halfAngle", 0.0) * 57.29578, 2)])
            if time.time() - t0 > %(secs)f: break
        out.append(rec)
        if k >= n: i += 1; k = 0
        if time.time() - t0 > %(secs)f: break
    open(%(tmp)r, "w", encoding="utf-8").write(json.dumps(out))
    print(json.dumps({"next": i, "face": k, "total": len(items), "faces": faces, "modified": doc.isModified}))
'''

WRAP = r'''
_inner = run
def run(_context):
    import contextlib, io, sys
    s = io.StringIO()
    try:
        with contextlib.redirect_stdout(s): _inner(_context)
    finally:                                     # Fusion wraps both streams once more for every script and never takes that off: after some 500 its print is lost, then scripts fail
        for k in ("stdout", "stderr"):
            o = getattr(sys, k)
            while type(o).__name__ == "_NsSanitizedWriter": o = next((v for v in object.__getattribute__(o, "__dict__").values() if hasattr(type(v), "write")), None)
            if o is not None: setattr(sys, k, o)
    with open(%r, "w", encoding="utf-8") as f: f.write(s.getvalue())
'''


class Fusion:
    def __init__(self):
        pids = set(re.findall(r'"Fusion360\.exe","(\d+)"', subprocess.run(["tasklist", "/fo", "csv", "/nh"], capture_output=True, text=True, errors="replace").stdout))
        ports = {int(m[1]) for m in re.finditer(r"TCP\s+127\.0\.0\.1:(\d+)\s+\S+\s+LISTENING\s+(\d+)", subprocess.run(["netstat", "-ano"], capture_output=True, text=True, errors="replace").stdout) if m[2] in pids}
        for port in sorted(ports):
            self.url, self.sid = f"http://127.0.0.1:{port}/mcp", None
            try:
                self.post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "local", "version": "1"}}}, 5)
                self.post({"jsonrpc": "2.0", "method": "notifications/initialized"}, 5)
                return
            except Exception: continue
        raise SystemExit("Fusion is not running, or its connection is off")

    def post(self, m, timeout=100):
        h = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
        if self.sid: h["Mcp-Session-Id"] = self.sid
        with urllib.request.urlopen(urllib.request.Request(self.url, json.dumps(m).encode(), h), timeout=timeout) as r:
            self.sid = r.headers.get("Mcp-Session-Id") or self.sid; b = r.read().decode("utf-8", "replace")
        for l in b.splitlines():
            if l.startswith("data:"): b = l[5:]
        return json.loads(b) if b.strip() else None

    def script(self, text, read_only=True):
        """Runs text (it defines run) and gives what it printed. Through a file: Fusion's own capture of print can break until it is restarted."""
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp) / "out.txt"
            text += WRAP % str(out); self.send(text, read_only)
            return out.read_text(encoding="utf-8")

    def send(self, text, read_only):
        r = self.post({"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "fusion_mcp_execute", "arguments": {"featureType": "script", "object": {"script": text, "readOnly": read_only}}}})
        a = json.loads(r["result"]["content"][0]["text"])
        if not a.get("success"): raise SystemExit(f"Fusion: {a}")


def main():
    dst = pathlib.Path(sys.argv[1]).resolve(); tmp = dst.with_suffix(".slice"); fu = Fusion(); bodies = {}; i = k = 0; t = time.time()
    name = sys.argv[2] if len(sys.argv) > 2 else DOC; only = sys.argv[3].split(",") if len(sys.argv) > 3 else []
    while True:
        a = json.loads(fu.script(SCRIPT % {"doc": name, "only": only, "start": i, "face": k, "secs": 4.0, "tmp": str(tmp)}))
        for rec in json.loads(tmp.read_text(encoding="utf-8")):
            if rec["i"] in bodies: bodies[rec["i"]]["f"] += rec["f"]
            else: bodies[rec["i"]] = rec
        i, k = a["next"], a["face"]
        print(f"{time.time() - t:5.0f} s  body {i} of {a['total']}, {a['faces']} faces", flush=True)
        if i >= a["total"]: break
        time.sleep(0.3)
    tmp.unlink()
    with gzip.open(dst, "wt", encoding="utf-8") as f: json.dump({"doc": name, "date": time.strftime("%Y-%m-%d"), "bodies": list(bodies.values())}, f)
    print(len(bodies), "bodies,", sum(len(b["f"]) for b in bodies.values()), "round faces; document modified:", a["modified"])


if __name__ == "__main__":
    main()
