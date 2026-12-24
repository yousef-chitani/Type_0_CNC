"""Every version of the machine, v1 to v6.1, in one camera move, with the spindle running through all of them.

    blender -b --factory-startup -P tools/blender/cad_versions_clip.py -- <frames dir> v1,v2,v3,v4 [every nth frame] [size %]
    blender -b cad/v6/render/versions/cad-old.blend -P tools/blender/cad_versions_clip.py -- <frames dir> v6 ... (the same)
    blender -b cad/v6/render/versions/cad-v6.1.blend -P tools/blender/cad_versions_clip.py -- <frames dir> v6.1 ...
    python tools/blender/cad_versions_clip.py <frames dir> <out.mp4>
    python tools/blender/add_music.py <out.mp4> <track> <with music.mp4> 22.5882 -14 28.235

The clip is 32 beats (8 bars) of an 85 a minute track, so picture and music loop together. The camera and the spindle
nose each follow one path that ignores the cuts: at a cut only the machine around the nose changes. A machine with a
moving table moves its table in Y instead of the nose.
v5 is left out (owner, 24 Dec 2026): it was never finished, with no Z axis or spindle.
Run one Blender at a time. Models (local, cad/v6/render/versions/, made with tools/step_to_gltf.py):
v1 cad/out/type0.step; v2 cad/v2/out/assembly/type0_assembly.step on the bench of cad/v2/out/type0_v2_on_bench.step;
v3 and v4 exported from the Fusion documents Type_0_v3 (version 42) and Type_0_v4 (6) on 24 Dec 2026.

Everything is in v6's coordinates, mm: bench top Z 74, floor Z -711 (785 below, as in v2). Times are in beats."""
import math
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from cad_update_clip import ease  # noqa: E402

FPS, BEAT = 24, 60 / 85
CLIP = [("v1", 4), ("v2", 4), ("v3", 4), ("v4", 4), ("v6", 6), ("v6.1", 10)]  # version, beats
BEATS = sum(b for _, b in CLIP)
DIR = "cad/v6/render/versions/"
CAMERA = [  # beat, (azimuth, elevation, point looked at, width); smooth through every key, and from the last to the first
    (0, (15, 28, (80, 300, 60), 2080)), (2, (38, 33, (40, 290, 0), 1850)), (4, (22, 24, (20, 270, 120), 1500)), (8, (-26, 24, (0, 270, 240), 1250)),
    (12, (34, 30, (20, 270, 210), 1300)), (16, (4, 15, (150, 270, 290), 2000)), (19, (-16, 11, (180, 270, 290), 2080)),
    (22, (-22, 13, (130, 270, 290), 2050)), (26, (10, 13, (100, 290, 250), 2050)), (29.5, (12, 21, (100, 300, 170), 2120))]  # no further round: the monitor would hide the spindle

# v2's bench file also has a simpler copy of the machine, the MDF enclosure and boxes for the equipment: left out
BENCH_ONLY = ("equip_", "encl_", "base", "portal", "y_rail", "x_rail", "table", "saddle", "z_plate", "spindle", "atc_wheel")
MODELS = {  # file, parts left out, move in mm; the nose is over the same point of the bench in all of them
    "v1": [("v1.glb", (), (0, 225, 179))],  # its stand is drawn 860 below the base top, 890 with the feet (cad/out/dimensions.md)
    "v2": [("v2asm.glb", (), (0, 290, 184)), ("v2bench.glb", BENCH_ONLY, (-391, -266, -711))],
    "v3": [("v3.glb", ("Joint screws added",), (0, 47, 89))],  # one body with screws of several axes: cannot move
    "v4": [("v4.glb", (), (0, 225, 245))],
}
CAST, STEEL, PLATE = (0.30, 0.30, 0.285), (0.16, 0.165, 0.175), (0.55, 0.55, 0.56)
# v1's file has no colours, and v3's tub comes out pure black: plain greys, first match counts
GREYS = {"v1": (("stand", STEEL), ("rack", STEEL), ("base", CAST), ("gantry", CAST), ("", PLATE)), "v3": (("EG Tub", CAST),)}

NOSE = {"v1": (0, 225, 439), "v2": (0, 225, 419), "v3": (-222.5, 344, 259), "v4": (0, 225, 345), "v6": (-235, 441, 382), "v6.1": (-235, 441, 382)}  # as modelled
TABLE = ("v1", "v2", "v4")  # these move the table in Y
WORK_Y, LOW, HIGH = 225, 292, 340  # the nose: its Y in the world, and its lowest and highest Z
# which parts ride on which axis (names from the root down): Z rides on X, X on Y; T is a moving table. First match counts
AXES = {
    "v1": (("T", ("table",)), ("Z", ("z_plate", "spindle")), ("X", ("saddle",))),
    "v2": (("T", ("table", "Y_block", "Y_nut")), ("Z", ("Z_plate", "Z_block", "Z_nut", "spindle")),
           ("X", ("saddle", "X_block", "X_nut", "X_housing_spacer", "Z_", "home_sensor_Z"))),
    "v3": (("Z", ("Z Moving Parts",)),
           ("X", ("Z Fixed", "XRoller", "X 1610 Roller Plates", "X M8 NPN", "XAxis Chain Travel End", "M5x8 X top", "M5x10 X bottom")),
           ("Y", ("XGantry", "YRoller", "Y Roller", "Y2 Roller", "Y2Roller", "XAxis Hardware", "XAxis Printed", "Y 1610 Roller Plates",
                  "Y2 1610 Roller Plates", "M5x8 Y", "Y M8 NPN", "Y2 M8 NPN", "XAxis Chain", "YAxis Cable Chain Travel", "Y Sensor Spacer",
                  "Y2 Sensor Spacer", "Y Chain Travel End Spacer"))),
}
V4_T = [((-223, -90, -51), (-177, 90, -24)), ((177, -90, -51), (223, 90, -24)), ((-27, -31, -71), (27, 71, -24))]  # blocks; nut, housing, spacer
V4_X = [((-90, 139, 137), (90, 166, 303)), ((-51, 223, 304), (71, 277, 351)), ((-76, 139, 349), (76, 286, 371))]  # blocks; nut; nut bracket
V4_Z = [((-73, 74, 180), (-27, 101, 350)), ((27, 74, 180), (73, 101, 350)), ((-27, 74, 234), (27, 116, 336))]  # blocks; nut, housing
V4_STILL = [((-331, 151, 149), (521, 171, 171)), ((-331, 151, 269), (521, 171, 291)), ((-61, 86, 98), (-39, 106, 450)), ((39, 86, 98), (61, 106, 450)),
            ((-9, 86, 113), (9, 104, 523)), ((-211, -251, -56), (-189, 251, -36)), ((189, -251, -56), (211, 251, -36))]  # rails and screw inside those
NOT_MACHINE = ("Enclosure & HMI", "HMI Console", "Backplate Electronics", "Bulkhead", "Pneumatic Panel", "V6 Bench")  # of v6

# text, its place (px), the point it shows (mm, machine as modelled), the axis that carries the point, beats after the cut: from, to
NOTES = {
    "v1": [("Huge cast base", (80, 250), (-150, -255, 100), "", 0.5, 9), ("Moving table", (660, 250), (120, 160, 239), "T", 1.25, 9)],
    "v2": [("Smaller castings", (80, 250), (-300, 400, 540), "", 0.5, 9), ("Tool wheel", (790, 200), (370, 225, 270), "", 1.25, 9)],
    "v3": [("Moving gantry", (80, 250), (-300, 492, 354), "Y", 0.5, 9), ("One cast tub", (80, 1190), (-345, 10, 130), "", 1.25, 9)],
    "v4": [("Moving table again", (80, 1190), (-150, 60, 245), "T", 0.5, 9), ("Aluminium base", (660, 1190), (100, -110, 125), "", 1.25, 9)],
    "v6": [("Moving gantry again", (80, 225), (220, 565, 340), "Y", 0.5, 9), ("Full enclosure", (720, 225), (600, -100, 884), "", 1.5, 9),
           ("Built-in monitor", (690, 1310), (560, -140, 330), "", 2.5, 9)],
    "v6.1": [("Smaller enclosure", (80, 225), (-250, -100, 884), "", 0.5, 7.5), ("Monitor on an arm", (640, 225), (452, -345, 960), "", 1.5, 7.5),
             ("Electronics under the bench", (80, 1310), (-100, -100, -300), "", 2.75, 7.5)],
}


def starts():
    """The beat each version starts on, and the end."""
    out = [0]
    for _, beats in CLIP:
        out.append(out[-1] + beats)
    return out


def edges():
    return [round(b * BEAT * FPS) for b in starts()]


def spline(keys, t):
    """Smooth through every key (Catmull-Rom), and round from the last to the first. keys: (beat, numbers)."""
    n = len(keys)
    k = max(i for i, (b, _) in enumerate(keys) if b <= t)
    at = lambda i: (keys[i % n][0] + BEATS * (i // n), keys[i % n][1])
    (a, p), (b, q), (c, r), (d, s) = (at(i) for i in (k - 1, k, k + 1, k + 2))
    h = c - b
    u = (t - b) / h
    out = []
    for w, x, y, z in zip(p, q, r, s):
        m0, m1 = h * (y - w) / (c - a), h * (z - x) / (d - b)
        out.append((2 * u ** 3 - 3 * u * u + 1) * x + (u ** 3 - 2 * u * u + u) * m0 + (3 * u * u - 2 * u ** 3) * y + (u ** 3 - u * u) * m1)
    return out


def camera(t):
    az, el, x, y, z, w = spline([(b, (az, el, *at, math.log(w))) for b, (az, el, at, w) in CAMERA], t)
    return az, el, (x, y, z), math.exp(w)


def nose(t):
    """Where the nose is over the work: X, Y from 0 to -80, Z. A round every 4 beats; every cut to another machine is halfway along X."""
    t = (t + 0.6) % 4 - 0.6

    def go(*keys):
        for (a, p), (b, q) in zip(keys, keys[1:]):
            if t < b:
                return p + (q - p) * ease((t - a) / (b - a))
        return keys[-1][1]
    return go((-0.6, 95), (0.6, -95), (1.3, -95), (2.6, 95)), go((0.5, 0), (1.2, -80), (2.4, -80), (3.1, 0)), go((1, LOW), (1.6, HIGH), (2.8, HIGH), (3.4, LOW))


def offsets(name, t):
    """How far each axis is from the modelled place, in mm."""
    (x, y, z), (x0, y0, z0) = nose(t), NOSE[name]
    slide = (0, 0, 0) if name in TABLE else (0, WORK_Y + y - y0, 0)
    return {"": (0, 0, 0), "T": (0, -40 - y, 0), "Y": slide, "X": (x - x0, slide[1], 0), "Z": (x - x0, slide[1], z - z0)}


BELLOWS = (-80, 547, 676, 790)  # Y of v6's side bellows as modelled: frame, front of the gantry, back of the gantry, frame


def bellows():
    """The four side bellows and their lines, taken out of the enclosure: (mesh, its points in m)."""
    import bpy
    import numpy as np
    from mathutils import Matrix
    from cad_moves_clip import lift
    o = next(o for o in bpy.data.objects if o.name.startswith(("V6 Enclosure Panels & Bellows", "Enclosure (smaller)")))
    v, face = points(o)
    lo, hi = v[face].min(1), v[face].max(1)
    a, b, c, d = BELLOWS
    inner, outer = np.abs(v[face][..., 0]).min(1), np.abs(v[face][..., 0]).max(1)
    ends = (lo[:, 1] > a - 0.5) & (hi[:, 1] < b + 0.5) | (lo[:, 1] > c - 0.5) & (hi[:, 1] < d + 0.5)
    hit = (inner > 309.5) & (inner < 324.9) & (outer < 325.5) & (lo[:, 2] > 269.5) & (hi[:, 2] < 535.5) & ends
    p, mw = take(o, "side bellows", hit), o.matrix_world.copy()
    p.data.transform(mw)
    p.parent, p.matrix_basis = None, Matrix()
    bpy.context.view_layer.update()
    hub = lift([p], "bellows")
    out = []
    for m in [q.data for q in hub.children]:
        co = np.empty(len(m.vertices) * 3, "f4")
        m.vertices.foreach_get("co", co)
        out.append((m, co.reshape(-1, 3)))
    return out


def fold(parts, move):
    """Squeezes the front bellows and stretches the rear ones to follow the gantry, moved by some mm in Y."""
    import numpy as np
    a, b, c, d = (y / 1000 for y in BELLOWS)
    for m, home in parts:
        co, y = home.copy(), home[:, 1]
        co[:, 1] = np.where(y < (b + c) / 2, a + (y - a) * (b + move / 1000 - a) / (b - a), d - (d - y) * (d - c - move / 1000) / (d - c))
        m.vertices.foreach_set("co", co.reshape(-1))
        m.update()


def tree(o):
    n = o.name
    while o.parent:
        o = o.parent
        n = o.name + " > " + n
    return n


def greys(name):
    import cad_look
    import bpy
    for o in [o for o in bpy.data.objects if o.type == "MESH" and not o.name.startswith("CAD edges")]:
        rgb = next((c for n, c in GREYS.get(name, ()) if n in o.name), None)
        if rgb:
            m = cad_look.flat("grey", rgb)
            if name == "v1":
                o.data.materials.clear()
                o.data.materials.append(m)
            for i, s in enumerate(o.data.materials):
                if s and "cad" in s and max(s["cad"]) < 0.001:
                    o.data.materials[i] = m


def cut_off(o, name, inside):
    """The faces of a mesh for which inside(low corners, high corners) holds, in v4's own mm, as an object of their own."""
    import numpy as np
    v, face = points(o)
    v = v - np.array(MODELS["v4"][0][2])
    return take(o, name, inside(v[face].min(1), v[face].max(1)))


def points(o):
    """A mesh's points in world mm, and the points of each face (the glTF import is all triangles)."""
    import numpy as np
    me, mw = o.data, np.array(o.matrix_world)
    v, f = np.empty(len(me.vertices) * 3, "f4"), np.empty(len(me.loops), "i4")
    me.vertices.foreach_get("co", v)
    me.loops.foreach_get("vertex_index", f)
    return (v.reshape(-1, 3) @ mw[:3, :3].T + mw[:3, 3]) * 1000, f.reshape(-1, 3)


def take(o, name, hit):
    """Moves the faces marked in hit to a new object."""
    import bmesh
    import bpy
    import numpy as np
    p = o.copy()
    p.data, p.name = o.data.copy(), name
    bpy.context.scene.collection.objects.link(p)
    for ob, away in ((o, hit), (p, ~hit)):
        b = bmesh.new()
        b.from_mesh(ob.data)
        b.faces.ensure_lookup_table()
        bmesh.ops.delete(b, geom=[b.faces[i] for i in np.nonzero(away)[0]], context="FACES")
        b.to_mesh(ob.data)
        b.free()
    print("%s: %d of %d faces of %s" % (name, hit.sum(), len(hit), o.name))
    return p


def split_v61(o):
    """v6.1's machine is one body. Each of its CAD faces goes to the axis of the nearest part of v6, whose parts have names."""
    import animate
    import bpy
    import numpy as np
    from mathutils.kdtree import KDTree
    with bpy.data.libraries.load(str(Path(DIR + "cad-old.blend").resolve())) as (src, dst):
        dst.objects = [n for n in src.objects if not n.startswith(("CAD edges", "cam"))]
    old = list(dst.objects)
    for q in old:
        bpy.context.scene.collection.objects.link(q)
    bpy.context.view_layer.update()
    near, which = [], []
    for q in old:
        if q.type == "MESH" and not any(k in tree(q) for k in NOT_MACHINE):
            p = np.unique(points(q)[0].round(1), axis=0)
            near.append(p)
            which += ["TYXZ".index(animate.axis_of(q) or "T")] * len(p)  # T: stands still
    near, which = np.concatenate(near), np.array(which)
    kd = KDTree(len(near))
    for i, p in enumerate(near.tolist()):
        kd.insert(p, i)
    kd.balance()
    for q in old:
        bpy.data.objects.remove(q)
    v, face = points(o)
    lab = np.arange(len(v))  # CAD faces are apart in the mesh: every point gets the lowest number of its CAD face
    a, b = face[:, [0, 1]].reshape(-1), face[:, [1, 2]].reshape(-1)
    while True:
        was, m = lab.copy(), np.minimum(lab[a], lab[b])
        np.minimum.at(lab, lab[a], m), np.minimum.at(lab, lab[b], m)
        lab = lab[lab]
        if (lab == was).all():
            break
    order = np.argsort(lab, kind="stable")
    first = np.nonzero(np.diff(lab[order], prepend=-1))[0]
    vote = np.zeros(len(v), "i4")
    for s, e in zip(first, np.append(first[1:], len(v))):
        some = order[s:e][::max(1, (e - s) // 8)]
        vote[lab[order[s]]] = np.bincount([which[kd.find(v[i])[1]] for i in some], minlength=4).argmax()
    axis_of_face = vote[lab[face[:, 0]]]
    out = {}
    for n in (1, 2, 3):
        out["TYXZ"[n]] = [take(o, "v6.1 " + "TYXZ"[n], axis_of_face == n)]
        axis_of_face = axis_of_face[axis_of_face != n]
    return out


def split_v4(mesh):
    """v4 is ten merged parts: takes what slides out of them, by the places of its bodies in the STEP."""
    import numpy as np
    box = lambda bs, lo, hi: np.any([(lo >= a).all(1) & (hi <= b).all(1) for a, b in bs], 0)
    mine = lambda bs: lambda lo, hi: box(bs, lo, hi) & ~box(V4_STILL, lo, hi)
    part = lambda n: next(o for o in mesh if o.name.startswith(n))
    z = part("Z axis and spindle")
    front = lambda lo, hi: (hi[:, 1] < 75.5) & (lo[:, 2] < 460) | mine(V4_Z)(lo, hi)
    return {"T": [part("Table"), cut_off(part("Y rails"), "Y blocks", mine(V4_T)), cut_off(part("Y screw"), "Y nut", mine(V4_T))],
            "Z": [cut_off(z, "Z moving", front)], "X": [cut_off(part("X axis"), "X moving", mine(V4_X)), z]}


def setup(name):
    """The scene of one version; returns an empty for each axis."""
    import bpy
    import cad_look
    if name in MODELS:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        for file, skip, move in MODELS[name]:
            cad_look.load(DIR + file, skip, move)
    elif name == "v6.1":
        cad_look.panel("ACP bay side door 854x442", (606, -66, 76), (610, 788, 518), cad_look.WHITE)  # hidden in Fusion at the export
    bpy.context.view_layer.update()
    mesh = [o for o in bpy.data.objects if o.type == "MESH" and not o.name.startswith(("CAD edges", "lines"))]
    names = {o: tree(o) for o in mesh}
    axes = {}
    if name == "v4":
        axes = split_v4(mesh)
    elif name in AXES:
        for o in mesh:
            axes.setdefault(axis(name, o, names[o]), []).append(o)
        axes.pop("")
    elif name == "v6":
        import animate
        for o in mesh:
            axes.setdefault(animate.axis_of(o) or "", []).append(o)
        axes.pop("")
    else:
        axes = split_v61(next(o for o in mesh if "Machine (unchanged)" in o.name))
    bpy.context.view_layer.update()
    places = {o: o.matrix_world.copy() for o in bpy.data.objects if o.type == "MESH" and not o.name.startswith(("CAD edges", "lines", "Arm "))}
    hubs = {}
    for k, obs in axes.items():
        hubs[k] = bpy.data.objects.new("axis " + k, None)
        bpy.context.scene.collection.objects.link(hubs[k])
        print(name, k, len(obs), "parts")
    if name in MODELS:
        for o, m in places.items():
            o.parent, o.matrix_world = None, m
        bpy.context.view_layer.update()
        for k, obs in axes.items():
            for o in obs:
                o.parent, o.matrix_basis = hubs[k], places[o]
        bpy.context.view_layer.update()
        cad_look.draw({hubs[k]: obs for k, obs in axes.items()})
        cad_look.soften()
        greys(name)
        return hubs
    from cad_moves_clip import lift
    for k, obs in axes.items():
        lines = lift(obs, "lifted " + k)
        next(c for c in lines.children if c.name.startswith("lines")).parent = hubs[k]
    for o, m in places.items():
        o.parent, o.matrix_basis = None, m
    for k, obs in axes.items():
        for o in obs:
            o.parent, o.matrix_basis = hubs[k], places[o]
    bpy.context.view_layer.update()
    return hubs


def axis(name, o, names):
    """The axis a part of v1, v2 or v3 rides on. v3's blocks and nuts all share a name, so those go by their screw or place."""
    if name == "v3":
        if "Z Moving Parts" not in names and "hgh20ca" in o.name:
            return "Y" if min((o.matrix_world @ o.data.vertices[0].co).z, 1) * 1000 < 89 + 160 else "X"
        if "DFU1605 Nut" in names and "Z Moving Parts" not in names:
            return "X" if "X 1610 Ballscrew Set" in names else "Y"
        if "XGantry Trigger" in names:
            return "Y"
    if name == "v2" and any(k in o.name for k in ("insert", "ATC")):
        return ""
    test = names if name == "v3" else o.name
    return next((k for k, parts in AXES[name] if any(test.startswith(p) if name != "v3" else p in test for p in parts)), "")


def main(folder, names, step="1", size="100"):
    import bpy
    import cad_look
    Path(folder).mkdir(parents=True, exist_ok=True)
    for name in names.split(","):
        hubs = setup(name)
        folds = bellows() if name not in MODELS else []
        sc = bpy.context.scene
        sc.render.resolution_percentage = int(size)
        k = [n for n, _ in CLIP].index(name)
        for i in range(*edges()[k:k + 2]):
            sc.render.filepath = str(Path(folder).resolve() / ("%04d.png" % i))
            if i % int(step) or Path(sc.render.filepath).exists():  # carries on after a stop
                continue
            t = i / FPS / BEAT
            cad_look.view(*camera(t))
            if name not in MODELS:
                fold(folds, offsets(name, t)["Y"][1])
            for a, off in offsets(name, t).items():
                if a in hubs:
                    hubs[a].location = [v / 1000 for v in off]
            bpy.ops.render.render(write_still=True)
            time.sleep(0.05)  # leaves the graphics card free for the desktop


def picture(folder, i):
    """A frame with its version number and notes. The words stay still; their lines follow the machine."""
    from PIL import Image, ImageDraw, ImageFilter
    import subtitles
    from cad_moves_clip import on_screen
    k = max(n for n, e in enumerate(edges()[:-1]) if e <= i)
    name, t = CLIP[k][0], i / FPS / BEAT
    im = Image.open("%s/%04d.png" % (folder, i)).convert("RGBA").resize((1080, 1350))
    layer = Image.new("RGBA", im.size, (244, 245, 248, 0))
    d = ImageDraw.Draw(layer)
    big, small = (subtitles.ImageFont.truetype(subtitles.SANS, s) for s in (76, 44))
    d.text((80, 140), name, font=big, anchor="ls", fill=(244, 245, 248, 255))
    for words, (X, Y), point, a, after, until in NOTES[name]:
        u = min(ease((t - starts()[k] - after) / 0.35), 1 - ease((t - starts()[k] - until) / 0.35))
        if u <= 0:
            continue
        x, y = on_screen([p + q for p, q in zip(point, offsets(name, t)[a])], camera(t))
        ink, wide = (244, 245, 248, int(255 * u)), small.getlength(words)
        ex, ey = min(max(x, X), X + wide), Y + 14 if y > Y else Y - 48  # the rule is on the side the line comes from
        d.line([(x, y), (x + (ex - x) * u, y + (ey - y) * u)], fill=ink, width=3)
        d.line([(X, ey), (X + wide, ey)], fill=ink, width=3)
        d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=ink)
        d.text((X, Y), words, font=small, anchor="ls", fill=ink)
    glow = Image.new("RGBA", im.size, (8, 10, 15, 0))
    glow.putalpha(layer.getchannel("A").filter(ImageFilter.GaussianBlur(5)).point(lambda q: int(q * 0.8)))
    im.alpha_composite(glow)
    im.alpha_composite(layer)
    return im.convert("RGB")


def cut(folder, out):
    """The sound is silent, for add_music.py to fill."""
    n = edges()[-1]
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1350", "-r", str(FPS), "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                          "-t", "%.4f" % (n / FPS), "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(picture(folder, i).tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit("ffmpeg failed")
    print("%s: %d frames, %.3f s, cuts at frames %s" % (out, n, n / FPS, edges()[1:-1]))


if __name__ == "__main__":
    if "--" in sys.argv:
        main(*sys.argv[sys.argv.index("--") + 1:])
    else:
        cut(*sys.argv[1:3])
