"""Split the monitor arm of the new layout at its joints, so it can swing: split_arm.py <in.step> <in.glb> <out.glb>

The .glb has one lump per Fusion component. Its CAD faces are in the STEP's order, but a few faces have no mesh, so each
face is matched by its own corner points. New parts: 'Arm 1' (lower link), 'Arm 2' (elbow and spring arm),
'Arm 3' (everything that turns with the monitor, keyboard included)."""
import json
import re
import struct
import sys

import numpy as np

LINK1 = ("monTEK arm lower link",)
LINK2 = ("monTEK arm elbow head", "monTEK arm spring cover", "monTEK arm lower cover", "monTEK arm end block", "monTEK arm pivot pin")
UNIT = 1000  # the .glb is in metres
HEAD = ("monTEK arm swivel", "monTEK arm tilt", "monTEK arm VESA", "monTEK arm plate thumbscrew", "27in", "Bezel", "XDA key", "Key legends")
KEYBOARD_Y = -240  # mm: anything of the console further forward than this sits on the keyboard (knobs)


def bodies(step):
    """Per component: [(body name, face's low corner, high corner)], one entry per CAD face, in file order."""
    text = open(step, encoding="utf-8", errors="replace").read()
    ent = dict(re.findall(r"^#(\d+)=(.*?);\s*$", text, re.M | re.S))
    ref = lambda i: re.findall(r"#(\d+)", ent[i])
    for v in ent.values():
        if not v.startswith("ADVANCED_BREP_SHAPE_REPRESENTATION"):
            continue
        out = []
        for b in re.findall(r"#(\d+)", v):
            if not ent[b].startswith("MANIFOLD_SOLID_BREP"):
                continue
            name = re.match(r"MANIFOLD_SOLID_BREP\(\s*'([^']*)'", ent[b])[1]
            for face in ref(ref(b)[0]):
                pts, seen, todo = [], set(), [face]
                while todo:
                    i = todo.pop()
                    if i in seen:
                        continue
                    seen.add(i)
                    if ent[i].startswith("VERTEX_POINT"):
                        pts.append([float(c) for c in re.search(r"\(([^()]*)\)\s*\)$", ent[ref(i)[0]])[1].split(",")])
                    elif not ent[i].startswith("CARTESIAN_POINT"):
                        todo += ref(i)
                p = np.array(pts) if pts else np.full((1, 3), np.nan)
                out.append((name, p.min(0), p.max(0)))
        yield out


def main(step, src, dst):
    data = open(src, "rb").read()
    n = struct.unpack_from("<I", data, 12)[0]
    g, rest = json.loads(data[20:20 + n]), data[20 + n:]
    comps = list(bodies(step))
    parts = {"Arm 1": [], "Arm 2": [], "Arm 3": []}
    for node in g["nodes"]:
        if not node.get("name", "").startswith(("Console A", "Keyboard assembly")):
            continue
        prims = g["meshes"][node["mesh"]]["primitives"]
        first = "Bezel" if node["name"].startswith("Console") else "Upright"
        comp = [c for c in comps if any(f[0].startswith(first) for f in c) and abs(len(c) - len(prims)) < 60]
        if len(comp) != 1:
            raise SystemExit("%s: %d faces, components have %s" % (node["name"], len(prims), [len(c) for c in comps]))
        lo, hi = np.array([f[1] for f in comp[0]]), np.array([f[2] for f in comp[0]])
        a = [g["accessors"][p["attributes"]["POSITION"]] for p in prims]
        u, w = np.array([x["min"] for x in a]) * UNIT, np.array([x["max"] for x in a]) * UNIT
        glo, ghi = np.c_[u[:, 0], -w[:, 2], u[:, 1]], np.c_[w[:, 0], -u[:, 2], w[:, 1]]  # Y-up back to Z-up
        # in-order pairing where either side may have extra faces: cost = mesh box against the corner points' box
        n, B, GAP = len(prims), 150, 60.0
        slide = GAP * np.arange(2 * B + 1)
        best, how, frm = slide - slide[B], np.zeros((n, 2 * B + 1), bool), np.zeros((n, 2 * B + 1), int)
        best[:B] = 1e9
        for i in range(n):
            k = i + np.arange(-B, B + 1)
            ok = (k >= 0) & (k < len(lo))
            l, h = lo[k.clip(0, len(lo) - 1)], hi[k.clip(0, len(lo) - 1)]
            short = np.maximum(glo[i] - l, h - ghi[i]).max(1)  # the mesh must reach every corner point of its face
            c = np.nan_to_num((l - glo[i]).clip(0, 20).sum(1) + (ghi[i] - h).clip(0, 20).sum(1), nan=1) + np.where(np.nan_to_num(short) > 0.1, 1e6, 0)
            match, extra = best + np.where(ok, c, 1e9), np.r_[best[1:], 1e9] + GAP  # extra: mesh face i has no partner
            how[i] = match <= extra
            t = np.minimum(match, extra) - slide
            run = np.minimum.accumulate(t)
            frm[i] = np.maximum.accumulate(np.where(t == run, np.arange(2 * B + 1), 0))  # then step over CAD faces without mesh
            best = run + slide
        m, pair = int((best + GAP * np.abs(len(lo) - n + B - np.arange(2 * B + 1))).argmin()), [None] * n
        for i in range(n - 1, -1, -1):
            m = frm[i, m]
            if how[i, m]:
                pair[i] = i + m - B
            else:
                m += 1
        lost = sorted({comp[0][k][0] for k in set(range(len(lo))) - set(pair)})
        print(node["name"], n, "mesh faces,", len(lo), "CAD faces,", n - pair.count(None), "paired; incomplete:", lost)
        moving = LINK1 + LINK2 + HEAD
        if any(x.startswith(moving) for x in lost):
            raise SystemExit("a moving part is incomplete")
        pair = [k if k is not None else next((q for q in pair[i::-1] if q is not None), 0) for i, k in enumerate(pair)]
        keep, left = [], {}
        for p, k in zip(prims, pair):
            name = comp[0][k][0]
            to = "Arm 1" if name in LINK1 else "Arm 2" if name in LINK2 else "Arm 3" if name.startswith(HEAD) or node["name"].startswith("Keyboard") else None
            if not to and hi[k][1] < KEYBOARD_Y:
                to = "Arm 3"
            (parts[to] if to else keep).append(p)
            if not to:
                q = left.setdefault(name, [lo[k], hi[k]])
                left[name] = [np.fmin(q[0], lo[k]), np.fmax(q[1], hi[k])]
        for n, q in left.items():
            print("  stays:", n, q[0].round(), q[1].round())
        g["meshes"][node["mesh"]]["primitives"] = keep
        node["_empty"] = not keep
        parent = next(p for p in g["nodes"] if g["nodes"].index(node) in p.get("children", []))
        xf = {k: node[k] for k in ("matrix", "translation", "rotation", "scale") if k in node}
        if xf:
            print("  node transform", xf)
    for name, ps in parts.items():
        g["meshes"].append({"name": name, "primitives": ps})
        g["nodes"].append({"name": name, "mesh": len(g["meshes"]) - 1})
        parent["children"].append(len(g["nodes"]) - 1)
        print(name, len(ps), "faces")
    for node in g["nodes"]:
        if node.pop("_empty", False):
            g["meshes"][node.pop("mesh")]["primitives"] = parts["Arm 3"][:1]  # a mesh may not be empty; no node uses it
    j = json.dumps(g, separators=(",", ":")).encode()
    j += b" " * (-len(j) % 4)
    open(dst, "wb").write(struct.pack("<4sII", b"glTF", 2, 20 + len(j) + len(rest)) + struct.pack("<I4s", len(j), b"JSON") + j + rest)


if __name__ == "__main__":
    main(*sys.argv[1:4])
