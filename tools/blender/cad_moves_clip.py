"""The second update clip: swipe from the old layout to the new one, the electronics and pneumatics moving to their new
places, then the monitor arm and the keys. Uses the scenes and helpers of cad_update_clip.py.

    blender -b cad/v6/render/cad-old.blend -P tools/blender/cad_moves_clip.py -- <frames dir> old [every nth frame] [shots] [screen dir] [size %]
    blender -b cad/v6/render/cad-new-arm.blend -P tools/blender/cad_moves_clip.py -- <frames dir> new ... (the same)
    python tools/blender/cad_moves_clip.py <frames dir> <out.mp4> [voice file]

In a shot with a swipe both layouts are drawn from the same camera and the picture is wiped from one to the other. A
panel on the move is in the same place in both, so it passes through the wipe. Change SHOTS and WORDS to retime it."""
import math
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from cad_update_clip import FPS, HOLD, KEYS, SCREEN, at, ease, monitor, swing  # noqa: E402

HOME = (45, 35.26, (185, 340, -10), 2130)  # Fusion's home view: front, right and top
# name, seconds, from, to (azimuth, elevation, point in mm, width in mm), swipe from and to (seconds) or the one layout shown
SHOTS = [
    ("a", 5.2, HOME, (41, 32, (150, 340, -10), 2080), (3.1, 4.3)),
    ("b", 4.2, (64, 13, (240, 200, 90), 2350), (28, 17, (120, 100, 40), 2050), (1.3, 2.5)),
    ("c", 2.8, (64, 14, (330, 480, 60), 2200), (56, 14, (230, 420, 20), 1950), (0.9, 1.8)),
    ("e", 3.45, (8, 20, (520, -150, 500), 1350), KEYS, "new"),
    ("f", 2.3, KEYS, SCREEN, "new"),
    ("g", 2.0, SCREEN, (0, 8, (452, -240, 558), 672), "new"),
]
SWING = "e", 0.1, 2.1
MOVE = {"b": (0.2, 3.7), "c": (0.1, 2.4)}  # when the panel of that shot travels
VOICE_FROM, WORDS = 0.0, []
# each panel: the middle of its old place, two handles for the curve, the middle of its new place (mm), and its turn
PATHS = {
    "b": ((430.5, 360, 707), (1900, 360, 707), (92, -1450, -225), (92, 62.5, -225), 90),
    "c": ((590, 752, 360), (1750, 752, 360), (1550, 752, -220), (350, 752, -220), 0),
}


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


def seen(shot, scene, t):
    """Is this layout in the picture at t seconds of the shot?"""
    w = shot[4]
    return w == scene if isinstance(w, str) else (t <= w[1] + 0.05 if scene == "old" else t >= w[0] - 0.05)


def render(folder, scene, step="1", shots="", screen=None, size="100"):
    import bpy
    import cad_look
    sc = bpy.context.scene
    sc.render.resolution_percentage = int(size)
    hub = setup(scene)
    image = monitor("%s/s0000.png" % screen) if screen and scene == "new" else None
    first = 0
    late = sum(round(s[1] * FPS) for s in SHOTS) - len(list(Path(screen).glob("s*.png"))) if image else 0  # the last screen picture ends the clip
    for s in SHOTS:
        n = round(s[1] * FPS)
        if not shots or s[0] in shots:
            show(hub["doors"], s[0] not in "bc")
            for i in range(0, n, int(step)):
                if not seen(s, scene, i / FPS):
                    continue
                cad_look.view(*at((s[0], None, None, s[2], s[3]), i / (n - 1)))
                for k in "bc":
                    a, b = MOVE[k]
                    place(hub[k], k, scene, ease((i / FPS - a) / (b - a)) if k == s[0] else scene == "new")
                if scene == "new":
                    swing(ease((i / FPS - SWING[1]) / (SWING[2] - SWING[1])) if s[0] == SWING[0] else 1)
                if image:
                    image.filepath = "%s/s%04d.png" % (screen, max(0, first + i - late))
                    image.reload()
                for name in [scene] + (["solid"] if s[0] == "c" and scene == "new" else []):
                    for o in hub.get("shell", []):
                        o.hide_render = s[0] == "c" and name != "solid"
                    sc.render.filepath = "%s/%s-%s%04d.png" % (folder, name, s[0], i)
                    bpy.ops.render.render(write_still=True)
        first += n


def picture(folder, s, i):
    """One frame, wiped from the old layout on the left to the new one behind a thin line moving right."""
    from PIL import Image, ImageDraw
    file = lambda name: Path("%s/%s-%s%04d.png" % (folder, name, s[0], i))

    def load(scene):
        im = Image.open(file(scene)).convert("RGBA")
        if scene == "new" and file("solid").exists():  # the bench see-through, so the panel is seen arriving inside it
            im = Image.blend(im, Image.open(file("solid")).convert("RGBA"), 0.3)
        return im
    t, w = i / FPS, s[4]
    if isinstance(w, str):
        return load(w)
    u = ease((t - w[0]) / (w[1] - w[0]))
    if u <= 0 or u >= 1:
        return load("old" if u <= 0 else "new")
    im, new = load("old"), load("new")
    x = round((im.width + 8) * u) - 4
    if x > 0:
        im.paste(new.crop((0, 0, x, im.height)), (0, 0))
    ImageDraw.Draw(im).rectangle((x - 2, 0, x + 1, im.height), fill=(236, 238, 242, 255))
    return im


def cut(folder, out, voice=None):
    import subtitles
    seconds = sum(round(s[1] * FPS) for s in SHOTS) / FPS
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1350", "-r", str(FPS), "-i", "-"]
    cmd += ["-ss", str(VOICE_FROM), "-i", voice, "-af", "afade=t=in:d=0.15,afade=t=out:st=%.2f:d=0.4,apad" % (seconds - 0.4), "-t", "%.3f" % seconds, "-c:a", "aac", "-b:a", "192k"] if voice else []
    p = subprocess.Popen(cmd + ["-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    lines = [[(t - VOICE_FROM, w) for t, w in line] for line in WORDS]
    ends = [min(line[-1][0] + HOLD, after) for line, after in zip(lines, [n[0][0] - 0.06 for n in lines[1:]] + [seconds + 1])]
    first = 0
    for s in SHOTS:
        for i in range(round(s[1] * FPS)):
            im, t = picture(folder, s, i), (first + i) / FPS
            now = [k for k, line in enumerate(lines) if line[0][0] - 0.06 <= t < ends[k]]
            if lines:
                subtitles.draw(im, lines[now[-1]] if now else [], t, ends[now[-1]] if now else 0)
            p.stdin.write(im.convert("RGB").resize((1080, 1350)).tobytes())
        first += round(s[1] * FPS)
    p.stdin.close()
    if p.wait():
        raise SystemExit("ffmpeg failed")
    print("%s: %.1f s" % (out, seconds))


if __name__ == "__main__":
    if "--" in sys.argv:
        render(*sys.argv[sys.argv.index("--") + 1:])
    else:
        cut(*sys.argv[1:4])
