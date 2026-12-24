"""The second update clip, one shot without cuts: the electronics move and a line wipes left to the new layout, wipes
right back, the pneumatics move and it wipes left again; both layouts side by side from above; then the monitor arm.
Uses the scenes and helpers of cad_update_clip.py.

    blender -b cad/v6/render/cad-old.blend -P tools/blender/cad_moves_clip.py -- <frames dir> old [every nth frame] [screen dir] [size %]
    blender -b cad/v6/render/cad-v6.1.blend -P tools/blender/cad_moves_clip.py -- <frames dir> new ... (the same)
    python tools/blender/cad_moves_clip.py <frames dir> <out.mp4> [voice file]

Run one Blender at a time: three together filled the memory and froze the PC (24 Dec 2026).

The old layout is always left of the line and the new one right of it. A panel on the move is in the same place in both,
so it passes through the wipe. All times are seconds of the clip."""
import math
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import arm_swing  # noqa: E402
from cad_update_clip import FPS, HOLD, ease, monitor, turn_arm  # noqa: E402

HOME = (45, 35.26, (185, 340, -10), 2130)  # Fusion's home view: front, right and top
SIDE = (62, 16, (240, 300, 40), 2250)
ABOVE = {"old": (0, 90, (900, 300, 300), 2860), "new": (0, 90, (-622, 300, 300), 2860)}  # each in the middle of its half
SECONDS = 30.5


def beat(n):
    """The clip is 48 beats of the music (add_music.py), beat 0 a downbeat, 4 to a bar. Every move starts and lands on one."""
    return 0.02 + n * SECONDS / 48


ARM = beat(22)  # when the arm part starts
# the ending: out to the front, the decision log over the blurred machine, five decisions on the machine, back to the first frame
FRONT, BLUR, LOG, SHARP, BACK, WIPE = (beat(n) for n in (34, 34, 35, 38, 40, 46))
PARTS = [beat(n) - 0.04 for n in (40, 41, 42, 43, 44, 45.5)]  # each decision lights up, then the last one goes out
FACE = (0, 8, (93, 350, 110), 1900)
DECISIONS = [  # number, words, part (pick_parts.py), its label's place from the part's middle (px)
    ("D-39", "The spindle", "spindle", (-345, -105)), ("D-383", "A cast base", "base", (-330, 170)), ("D-385", "The fixture plate", "plate", (-330, -190)),
    ("D-479", "A custom keyboard", "keyboard", (-380, -160)), ("D-484", "A hatchback tool locker", "locker", (60, -235))]
FIRST_SCREEN = beat(10)  # the monitor's pictures start when the new layout first shows
LINE = [(beat(n), (x,)) for n, x in ((10, 1), (11, 0), (12, 0), (13, 1), (14, 1), (15, 0), (18, 0), (19, 0.5), (20.5, 0.5), (21.5, 0), (46, 0), (47, 1))]
MOVE = {"b": (beat(9), beat(12)), "c": (beat(13), beat(16))}  # when each panel travels
# how much of each picture: "full", "open" (no doors) and "bare" (no doors, no bench)
LOOK = {"old": [(beat(6), (1, 0, 0)), (beat(7), (0, 1, 0)), (beat(15) + 0.1, (0, 1, 0)), (beat(15) + 0.2, (1, 0, 0))],
        "new": [(beat(13) + 0.1, (0, 1, 0)), (beat(13) + 0.2, (0, 0.3, 0.7)), (beat(17), (0, 0.3, 0.7)), (beat(18), (1, 0, 0))]}
CAMERA = [(beat(n), v) for n, v in [
    (3, HOME), (7, SIDE), (17, SIDE), (19, "above"), (20.5, "above"), (22, (80, 9, (560, -60, 560), 1500)), (25, (80, 8, (700, -200, 570), 1250)),
    (26, (79, 7, (870, -285, 590), 720)), (27, (79, 7, (870, -285, 590), 720)), (29, (72, 10, (480, -260, 560), 1350)),
    (31, (68, 10, (480, -280, 560), 1300)), (34, FACE), (38, FACE), (40, HOME)]]
LOG_FILE = "cad/v6/render/decisions.md"  # a copy of the newest docs/decisions.md
# takes 20 and 23 joined (voice_join.py), word by word in seconds of the clip; see subtitles.py for the marks
WORDS = [
    [(0.24, "I\u2019ve"), (0.40, "been"), (0.50, "working"), (0.80, "on"), (0.94, "/the"), (1.04, "design"), (1.30, "of"), (1.44, "my"), (1.60, "CNC"), (1.92, "mill.")],
    [(3.02, "This"), (3.18, "week"), (3.44, "I\u2019ve"), (3.76, "made"), (3.88, "/the"), (4.00, "footprint"), (4.30, "smaller")],
    [(4.80, "by"), (5.04, "moving"), (5.28, "the"), (5.44, "electronics"), (5.86, "panel"), (6.24, "/from"), (6.52, "the"), (6.64, "side"), (6.98, "to"), (7.22, "the"), (7.32, "front,")],
    [(8.02, "and"), (8.12, "the"), (8.22, "pneumatic"), (8.58, "panel"), (8.92, "/from"), (9.30, "the"), (9.40, "side"), (9.78, "to"), (10.12, "the"), (10.22, "rear.")],
    [(13.96, "I\u2019ve"), (14.36, "also"), (14.56, "mounted"), (14.88, "/the"), (15.06, "monitor"), (15.34, "on"), (15.54, "an"), (15.66, "arm")],
    [(15.96, "and"), (16.18, "put"), (16.32, "the"), (16.42, "HMI"), (16.84, "under"), (17.06, "it,")],
    [(17.66, "giving"), (17.80, "me"), (17.94, "the"), (18.02, "freedom"), (18.28, "/to"), (18.44, "move"), (18.64, "it"), (18.72, "around.")],
    [(19.74, "These"), (19.84, "are"), (19.92, "just"), (20.02, "some"), (20.26, "of"), (20.34, "the"), (20.44, "/refinements"), (20.86, "I\u2019ve"), (21.04, "made"), (21.18, "recently.")],
    [(22.38, "I"), (22.46, "have"), (22.58, "a"), (22.66, "log"), (22.82, "of"), (22.96, "over"), (23.10, "400"), (23.50, "/decisions"), (24.06, "I\u2019ve"), (24.32, "made.")],
    [(26.38, "I"), (26.48, "want"), (26.62, "to"), (26.74, "get"), (26.88, "it"), (27.02, "right"), (27.20, "/before"), (27.44, "I"), (27.58, "actually"), (27.80, "build"), (28.08, "the"), (28.22, "machine,")],
    [(29.60, "and"), (29.74, "that\u2019s"), (29.96, "why...")],
]
# each panel: the middle of its old place, two handles for the curve, the middle of its new place (mm), and its turn
PATHS = {
    "b": ((430.5, 360, 707), (1900, 360, 707), (92, -1450, -225), (92, 62.5, -225), 90),
    "c": ((590, 752, 360), (1750, 752, 360), (1550, 752, -220), (350, 752, -220), 0),
}


def keyed(keys, t):
    """Eased from one key to the next; keys are (seconds, numbers)."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (a, p), (b, q) in zip(keys, keys[1:]):
        if t < b:
            u = ease((t - a) / (b - a))
            return [x + (y - x) * u for x, y in zip(p, q)]
    return keys[-1][1]


def camera(scene, t):
    views = [(s, ABOVE[scene] if v == "above" else v) for s, v in CAMERA]
    az, el, x, y, z, w = keyed([(s, (az, el, *at, math.log(w))) for s, (az, el, at, w) in views], t)
    return az, el, (x, y, z), math.exp(w)


def frame(scene, i):
    """The picture used for frame i: where nothing moves, one is enough."""
    t = i / FPS
    if t <= CAMERA[0][0] or (scene == "old" and t > BACK):
        return 0
    for a, b in ((FRONT, SHARP), (BACK, SECONDS + 1)):
        if a < t <= b:
            return math.ceil(a * FPS)
    return i


def line(t):
    """Where the line is, 0 = left edge, 1 = right edge."""
    return keyed(LINE, t)[0]


def look(scene, t):
    return [(k, n) for k, n in zip(keyed(LOOK[scene], t), ("full", "open", "bare")) if k > 0.002]


def panel(k, scene, t):
    """How far a panel is on its way, 0 to 1. Outside its own move it is where this layout has it."""
    a, b = MOVE[k]
    return ease((t - a) / (b - a)) if a - 0.1 < t < b + 0.05 else float(scene == "new")


def arm(t):
    """The monitor arm, t seconds into its part: from the front out to the side, back in, then forward and aft while the screen turns."""
    b = lambda n: beat(n) - ARM
    if t < b(29):
        return arm_swing.pose(keyed([(b(22), (1,)), (b(25), (0,)), (b(27), (0,)), (b(29), (1,))], t)[0])
    return arm_swing.reach(*keyed([(b(29), (0, 0)), (b(30), (290, 26)), (b(31), (20, -10)), (b(32), (0, 0))], t))

def path(shot, u):
    """The panel's middle (mm) and turn (degrees) at u, 0 in the old layout and 1 in the new."""
    a, b, c, d, turn = PATHS[shot]
    v = 1 - u
    return [v ** 3 * p + 3 * v * v * u * q + 3 * v * u * u * r + u ** 3 * s for p, q, r, s in zip(a, b, c, d)], turn * (1 - ease((u - 0.15) / 0.7))


def tree(o):
    n = o.name
    while o.parent:
        o = o.parent
        n = o.name + " > " + n
    return n


def lift(obs, name):
    """Take the CAD lines of these objects out of the big set of lines and hang both on one empty, to move or hide them."""
    import bpy
    import numpy as np
    import cad_look
    big = bpy.data.objects["CAD edges"]
    co = np.empty(len(big.data.vertices) * 3, "f4")
    big.data.vertices.foreach_get("co", co)
    e = co.reshape(-1, 6, 3)[:, [0, 3]]
    mine = np.concatenate([cad_look.cad_edges(o) for o in obs]).astype("f4")
    key = lambda x: [k.tobytes() for k in np.round(x * 1e5).astype("i4").reshape(-1, 6)]
    own = set(key(mine))
    keep = np.array([k not in own for k in key(e)])
    bpy.data.objects.remove(big)
    rest = cad_look.tubes(e[keep])
    rest.name = "CAD edges"
    hub = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(hub)
    lines = cad_look.tubes(mine)
    lines.name = "lines " + name
    for o in obs + [lines]:
        m = o.matrix_world.copy()
        o.parent = hub
        o.matrix_world = m
    print("%s: %d lines, %d left" % (name, len(mine), keep.sum()))
    return hub


def split_high(o, z):
    """The part of a mesh above z (metres) as its own object: the box behind the monitor is one body with the electronics."""
    import bmesh
    import bpy
    p = o.copy()
    p.data = o.data.copy()
    p.name = o.name + ", high"
    bpy.context.scene.collection.objects.link(p)
    for ob, above in ((o, False), (p, True)):
        b = bmesh.new()
        b.from_mesh(ob.data)
        bmesh.ops.delete(b, geom=[v for v in b.verts if ((ob.matrix_world @ v.co).z > z) != above], context="VERTS")
        b.to_mesh(ob.data)
        b.free()


def show(hub, on):
    for o in hub.children_recursive if hasattr(hub, "children_recursive") else [hub]:
        o.hide_render = not on


def setup(scene):
    import bpy
    import cad_look
    bpy.context.view_layer.update()
    mesh = [o for o in bpy.data.objects if o.type == "MESH" and not o.name.startswith("CAD edges")]
    pick = lambda *s: [o for o in mesh if any(x in tree(o) for x in s)]
    if scene == "new":
        cad_look.panel("ACP bay side door 854x442", (606, -66, 76), (610, 788, 518), cad_look.WHITE)
        split_high(pick("Electronics")[0], 0.2)
        return {"b": lift(pick("Electronics"), "electronics"), "c": lift(pick("Pneumatics"), "pneumatics"),
                "doors": lift(pick("Doors (hide"), "doors"), "shell": pick("Bench (1035") + pick("Coolant and sump")}
    return {"b": lift(pick("Backplate Electronics"), "electronics"), "c": lift(pick("Pneumatic Panel"), "pneumatics"),
            "doors": lift(pick("Bay (Right)"), "doors")}


def place(hub, shot, scene, u):
    from mathutils import Matrix, Vector
    p, turn = path(shot, u)
    home, back = path(shot, 1 if scene == "new" else 0)
    T = lambda v, k: Matrix.Translation(Vector(v) * k / 1000)
    hub.matrix_world = T(p, 1) @ Matrix.Rotation(math.radians(turn - back), 4, "Z") @ T(home, -1)


def render(folder, scene, step="1", screen=None, size="100"):
    import bpy
    import cad_look
    sc = bpy.context.scene
    sc.render.resolution_percentage = int(size)
    hub = setup(scene)
    image = monitor("%s/s0000.png" % screen) if screen and scene == "new" else None
    n = round(SECONDS * FPS)
    last = len(list(Path(screen).glob("s*.png"))) - 1 if image else 0
    if scene == "new":
        parts(folder, hub)
    shown = [i for i in range(0, n, int(step)) if (line(i / FPS) > 0 if scene == "old" else line(i / FPS) < 1)]
    for i in sorted({frame(scene, i) for i in shown}):
        t = i / FPS
        cad_look.view(*camera(scene, t))
        for k in "bc":
            place(hub[k], k, scene, panel(k, scene, t))
        if scene == "new":
            turn_arm(arm(max(0, t - ARM)))
        if image:
            image.filepath = "%s/s%04d.png" % (screen, min(last, max(0, i - round(FIRST_SCREEN * FPS))))
            image.reload()
        for _, name in look(scene, t):
            show(hub["doors"], name == "full")
            for o in hub.get("shell", []):
                o.hide_render = name == "bare"
            sc.render.filepath = "%s/%s-%s-%04d.png" % (folder, scene, name, i)
            if Path(sc.render.filepath).exists():  # carry on after a stop
                continue
            bpy.ops.render.render(write_still=True)
            time.sleep(0.2)  # leaves the graphics card free for the desktop


def parts(folder, hub):
    """Each decision's part alone on a clear background, from the home view."""
    import bpy
    import numpy as np
    import cad_look
    sc, was = bpy.context.scene, {o: o.hide_render for o in bpy.data.objects}
    data = np.load("cad/v6/render/type0-v6.1-parts.npz")
    for o in was:
        o.hide_render = True
    sc.render.film_transparent = True
    cad_look.view(*HOME)
    for _, _, name, _ in DECISIONS:
        sc.render.filepath = "%s/part-%s.png" % (folder, name)
        if Path(sc.render.filepath).exists():
            continue
        me = bpy.data.meshes.new(name)
        me.from_pydata((data[name + "_v"] / 1000).tolist(), [], data[name + "_t"].tolist())
        colours, which = np.unique(data[name + "_c"].round(3), axis=0, return_inverse=True)
        for c in colours:
            me.materials.append(cad_look.flat(name, [float(x) ** 2.2 for x in c]))
        me.polygons.foreach_set("material_index", which.reshape(-1).astype("i4"))
        o = bpy.data.objects.new(name, me)
        sc.collection.objects.link(o)
        bpy.context.view_layer.update()
        lines = cad_look.tubes(cad_look.cad_edges(o))
        bpy.ops.render.render(write_still=True)
        time.sleep(0.4)
        bpy.data.objects.remove(o), bpy.data.objects.remove(lines)
    sc.render.film_transparent = False
    for o, h in was.items():
        o.hide_render = h


def log_over(im, t):
    """The machine out of focus with the decision log running over it, faster and faster."""
    import numpy as np
    from PIL import Image, ImageFilter
    import decision_log
    k = min(ease((t - BLUR) / (LOG - BLUR)), 1 - ease((t - SHARP + 0.3) / 0.6))
    if k <= 0:
        return im
    im = Image.blend(im.filter(ImageFilter.GaussianBlur(26 * k * im.width / 1080)), Image.new("RGBA", im.size, (24, 27, 36, 255)), 0.5 * k)
    if not hasattr(log_over, "strip"):
        a = np.asarray(decision_log.strip(LOG_FILE)).astype("f4") / 255
        a[..., :3] *= a[..., 3:]
        log_over.strip = np.concatenate([a, a[:1600]])
    s, long = log_over.strip, len(log_over.strip) - 1600
    top, high = 130, 900
    where = lambda x: 40 * x + 5200 * (max(0, x - 0.7) / (SHARP - LOG - 0.7)) ** 3.2
    x = max(0, t - LOG + 0.3)
    steps = np.linspace(where(max(0, x - 0.6 / FPS)), where(x), 24 if where(x) - where(max(0, x - 1 / FPS)) > 3 else 1)
    got = np.mean([s[int(y) % long:int(y) % long + high] for y in steps], 0)
    edge = np.clip(np.minimum(np.arange(high), high - 1 - np.arange(high)) / 170, 0, 1)
    got = got * (edge * edge * (3 - 2 * edge) * k)[:, None, None]
    out = np.asarray(im.resize((1080, 1350)).convert("RGB")).astype("f4") / 255
    out[top:top + high] = out[top:top + high] * (1 - got[..., 3:]) + got[..., :3]
    return Image.fromarray((out.clip(0, 1) * 255 + 0.5).astype("u1")).convert("RGBA")


def on_screen(p, view):
    """Where a point (mm) is in the 1080 x 1350 picture, as cad_look.view() sees it."""
    az, el, at, w = view
    a, e = math.radians(az), math.radians(el)
    x, y, z = (q - c for q, c in zip(p, at))
    right, back = x * math.cos(a) + y * math.sin(a), -x * math.sin(a) + y * math.cos(a)
    return 540 + right * 1080 / w, 675 - (z * math.cos(e) + back * math.sin(e)) * 1080 / w


def decisions(folder, im, t):
    """One part after another keeps its light while the rest of the machine dims, with its number in the log."""
    import numpy as np
    from PIL import Image, ImageDraw
    import subtitles
    dim = min(ease((t - PARTS[0]) / 0.3), 1 - ease((t - PARTS[-1]) / 0.3))
    if dim <= 0:
        return im
    im = Image.blend(im.resize((1080, 1350)), Image.new("RGBA", (1080, 1350), (46, 51, 64, 255)), 0.72 * dim)
    data = np.load("cad/v6/render/type0-v6.1-parts.npz")
    for k, (number, words, name, (dx, dy)) in enumerate(DECISIONS):
        a = min(ease((t - PARTS[k]) / 0.12), 1 - ease((t - PARTS[k + 1]) / 0.12))
        if a <= 0:
            continue
        part = Image.open("%s/part-%s.png" % (folder, name)).convert("RGBA").resize((1080, 1350))
        part.putalpha(part.getchannel("A").point(lambda q: int(q * a)))
        im.alpha_composite(part)
        v = data[name + "_v"]
        x, y = on_screen((v.min(0) + v.max(0)) / 2, HOME)
        layer = Image.new("RGBA", im.size, (236, 238, 242, 0))
        d, big, small = ImageDraw.Draw(layer), subtitles.ImageFont.truetype(subtitles.SANS, 76), subtitles.ImageFont.truetype(subtitles.SANS, 36)
        X, Y, ink = x + dx, y + dy, (244, 245, 248, int(255 * a))
        wide = max(big.getlength(number), small.getlength(words))
        X = min(max(X, 60), 1020 - wide)
        d.line([(x, y), (min(max(x, X), X + wide), Y)], fill=ink, width=3)
        d.line([(X, Y), (X + wide, Y)], fill=ink, width=3)
        d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=ink)
        d.text((X, Y - 66), number, font=big, anchor="ls", fill=ink)
        d.text((X, Y - 18), words, font=small, anchor="ls", fill=ink)
        im.alpha_composite(layer)
    return im


def picture(folder, i):
    """One frame: the old layout left of the thin line, the new one right of it."""
    from PIL import Image, ImageDraw
    t = i / FPS

    def load(scene):
        im, sofar = None, 0
        for k, name in look(scene, t):
            one, sofar = Image.open("%s/%s-%s-%04d.png" % (folder, scene, name, frame(scene, i))).convert("RGBA"), sofar + k
            im = Image.blend(im, one, k / sofar) if im else one
        return im
    u = line(t)
    if u <= 0 or u >= 1:
        im = load("new" if u <= 0 else "old")
        return decisions(folder, log_over(im, t), t) if BLUR < t < WIPE else im
    im, old = load("new"), load("old")
    x = round((im.width + 8) * u) - 4
    if x > 0:
        im.paste(old.crop((0, 0, x, im.height)), (0, 0))
    ImageDraw.Draw(im).rectangle((x - 2, 0, x + 1, im.height), fill=(236, 238, 242, 255))
    return im


def cut(folder, out, voice=None):
    import subtitles
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1350", "-r", str(FPS), "-i", "-"]
    if voice:
        cmd += ["-i", voice, "-map", "0:v", "-map", "1:a", "-af", "apad", "-t", "%.3f" % SECONDS, "-c:a", "aac", "-b:a", "192k"]
    p = subprocess.Popen(cmd + ["-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    lines = WORDS
    ends = [min(row[-1][0] + HOLD, after) for row, after in zip(lines, [n[0][0] - 0.06 for n in lines[1:]] + [SECONDS + 1])]
    for i in range(round(SECONDS * FPS)):
        im, t = picture(folder, i), i / FPS
        now = [k for k, row in enumerate(lines) if row[0][0] - 0.06 <= t < ends[k]]
        subtitles.draw(im, lines[now[-1]] if now else [], t, ends[now[-1]] if now else 0)
        p.stdin.write(im.convert("RGB").resize((1080, 1350)).tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit("ffmpeg failed")
    print("%s: %.1f s" % (out, SECONDS))


if __name__ == "__main__":
    if "--" in sys.argv:
        render(*sys.argv[sys.argv.index("--") + 1:])
    else:
        cut(*sys.argv[1:4])
