"""The tour clip (Type_0_v6.1), one shot that loops: the doors open, a line wipes the enclosure away, the gantry and the
base light up, the axes run over the plate, one front-row tool change, and the line wipes the enclosure back on.

    python tools/blender/one_blender.py -b cad/v6/render/cad-tour.blend -P tools/blender/cad_tour_clip.py -- <frames dir> [every nth frame] [size %]
    python tools/blender/cad_tour_clip.py <frames dir> <out.mp4> [voice file] [take]

cad-tour.blend comes from cad_tour_scene.py. The monitor's pictures are <frames dir>/screen/s0000.png and on.
The monitor stays swung out to the right: in front it would stop the right door. All times are seconds of the clip."""
import math
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import arm_swing  # noqa: E402
import cad_tour_moves as moves  # noqa: E402
from cad_moves_clip import keyed  # noqa: E402
from cad_update_clip import HOLD, ease, monitor, turn_arm  # noqa: E402

FPS, BEATS = 24, 36
SECONDS = BEATS * moves.BEAT  # 9 bars


def beat(n):
    return 0.02 + n * moves.BEAT


HOME = (45, 35.26, (185, 340, -10), 2130)  # the first clip's view
BARE = (45, 35.26, (40, 340, 190), 1560)
PLATE = (38, 30, (20, 330, 250), 1180)
RACK = (30, 28, (15, 375, 275), 800)
CAMERA = [(beat(n), v) for n, v in ((5, HOME), (8, BARE), (13.5, BARE), (16, PLATE), (17, PLATE), (19, RACK), (28, RACK), (31, HOME))]
LINE = [(beat(n), (x,)) for n, x in ((6, 1), (7, 0), (31, 0), (32, 1))]  # the enclosure is left of the line
DOORS = beat(4), beat(6)
LIGHT = [("beam", beat(8), beat(10.5)), ("base", beat(11), beat(13.5))]  # part, on, off
CHANGE = beat(18)
RUN = [(beat(a), beat(b), k, to) for a, b, k, to in [  # the axes over the plate, then in front of the first pocket
    (13.5, 15, "X", 140), (13.5, 15, "Y", -330), (14, 15, "Z", -150), (15, 16, "X", 330), (16, 17, "Y", -210),
    (17, 18, "X", moves.READY["X"]), (17, 18, "Y", moves.READY["Y"]), (17, 18, "Z", 0)]]
BACK = beat(29), beat(31)
# take 3, word by word in seconds of the clip (faster-whisper on the raw take, moved with voice_join.py's pieces)
LINES = {
    "shed": [(0.25, "This"), (0.40, "is"), (0.52, "the"), (0.64, "CNC"), (0.96, "mill"), (1.28, "/I\u2019m"), (1.44, "going"), (1.52, "to"), (1.58, "build"), (1.76, "in"), (1.86, "my"), (2.00, "shed.")],
    "steel": [(5.00, "The"), (5.08, "gantry\u2019s"), (5.46, "steel"), (5.68, "extrusion,")],
    "base": [(6.90, "the"), (6.96, "base"), (7.20, "is"), (7.32, "cast"), (7.52, "/from"), (7.68, "epoxy"), (7.98, "granite,")],
    "parts": [(8.95, "and"), (9.02, "it\u2019s"), (9.14, "designed"), (9.42, "to"), (9.56, "make"), (9.72, "/small"), (9.96, "parts")],
    "metals": [(10.38, "in"), (10.50, "aluminium,"), (11.06, "/brass"), (11.20, "and"), (11.34, "steel.")],
    "tools": [(12.46, "And"), (12.60, "it"), (12.70, "has"), (12.86, "an"), (12.96, "/automatic"), (13.40, "tool"), (13.72, "changer.")],  # take 4, the last try
    "order": [(19.60, "I\u2019ll"), (19.69, "start"), (19.83, "ordering"), (20.15, "/the"), (20.27, "parts"), (20.47, "in"), (20.59, "January,")],
    "plan": [(21.22, "and,"), (21.67, "if"), (21.85, "it"), (21.91, "all"), (22.01, "goes"), (22.19, "to"), (22.29, "plan,")],
}
HOLLOW = [(4.98, "The"), (5.08, "gantry\u2019s"), (5.52, "steel"), (5.66, "hollow"), (5.88, "section,")]  # take 2's sentence


def camera(t):
    az, el, x, y, z, w = keyed([(s, (az, el, *at, math.log(w))) for s, (az, el, at, w) in CAMERA], t)
    return az, el, (x, y, z), math.exp(w)


def pose(t):
    """Where the groups are at t: spindle, rack, the two tools."""
    if t < CHANGE:
        v = moves.follow(RUN, dict.fromkeys("XYZ", 0.0), t)
        s = v["X"], v["Y"], v["Z"]
        return s, (0, 0, 0), tuple(p - q + r for p, q, r in zip(s, moves.seat(moves.DROP), (0, moves.RACK_OUT, 0))), (0, 0, 0)
    s, rack, one, two = moves.change(t - CHANGE)
    if t > BACK[0]:  # home again, the new tool with it; it hangs where the first one did at the start
        k = 1 - ease((t - BACK[0]) / (BACK[1] - BACK[0]))
        home = tuple(p * k for p in s)
        two = tuple(p + a - b for p, a, b in zip(two, home, s))
        s = home
    return s, rack, one, two


def door(t):
    """0 shut, 1 open. Shut again behind the wipe."""
    return ease((t - DOORS[0]) / (DOORS[1] - DOORS[0])) if t < beat(20) else 0.0


def left(t):
    return keyed(LINE, t)[0]


def shows(t):
    u = left(t)
    return [n for n, on in (("full", u > 0), ("bare", u < 1)) if on]


def frame(i):
    """The picture used for frame i: while the enclosure is gone and nothing moves, one is enough."""
    a, b = math.ceil(beat(8) * FPS), math.floor(beat(13.5) * FPS)
    return a if a <= i <= b else i


def render(folder, step="1", size="100"):
    import bpy
    from mathutils import Matrix
    import cad_look
    folder = Path(folder).resolve().as_posix()  # Blender loads no picture from a relative path
    sc, ob = bpy.context.scene, bpy.data.objects
    sc.render.resolution_percentage = int(size)
    top = lambda o: top(o.parent) if o.parent and o.parent.name.startswith(("hub", "Arm")) else o
    keep = {"hub " + k for k in ("Z", "X", "Y", "beam", "base", "plate", "rack", "fixed", "bench")} | {"hub tool%d" % k for k in range(7)}
    screen = "%s/screen" % folder
    image = monitor(screen + "/s0000.png")  # before the arm turns: it hangs on the monitor as drawn
    turn_arm(arm_swing.pose(0))
    n = round(SECONDS * FPS)
    drawn = [o for o in ob if o.type == "MESH"]
    gone = [o for o in drawn if top(o).name not in keep]  # the enclosure, the monitor, the PC behind it, the curtain
    print("stays:", sorted({top(o).name for o in drawn if o not in gone}))
    pivot = {"L": Matrix.Translation((-0.325, -0.1045, 0)), "R": Matrix.Translation((0.325, -0.1045, 0))}

    def still(path):
        sc.render.filepath = path
        if not Path(path).exists():  # carry on after a stop
            bpy.ops.render.render(write_still=True)
            time.sleep(0.15)  # leaves the graphics card free for the desktop

    def place(t):
        s, rack, one, two = pose(t)
        at = {"Z": s, "X": (s[0], s[1], 0), "Y": (0, s[1], 0), "beam": (0, s[1], 0), "rack": rack}
        at |= {"tool%d" % k: one if k == moves.DROP else two if k == moves.TAKE else rack for k in range(7)}
        for k, v in at.items():
            ob["hub " + k].location = [x / 1000 for x in v]
        for k, turn in (("L", -105), ("R", 105)):
            ob["hub door " + k].matrix_world = pivot[k] @ Matrix.Rotation(math.radians(turn * door(t)), 4, "Z") @ pivot[k].inverted()

    for i in sorted({frame(i) for i in range(0, n, int(step))}):
        t = i / FPS
        place(t)
        cad_look.view(*camera(t))
        for name in shows(t):
            for o in gone:
                o.hide_render = name == "bare" or top(o).name == "hub curtain" and door(t) > 0
            if name == "full":  # runs on through the loop
                image.filepath = "%s/s%04d.png" % (screen, i + 200 if t < beat(20) else i - n + 200)
                image.reload()
            still("%s/%s-%04d.png" % (folder, name, i))
    # the two parts that light up, alone on a clear background
    place(beat(9)), cad_look.view(*BARE)
    sc.render.film_transparent = True
    for part, _, _ in LIGHT:
        for o in drawn:
            o.hide_render = top(o).name != "hub " + part
        still("%s/part-%s.png" % (folder, part))


def picture(folder, i):
    from PIL import Image, ImageDraw
    t, load = i / FPS, lambda n: Image.open("%s/%s-%04d.png" % (folder, n, frame(i))).convert("RGBA").resize((1080, 1350))
    u = left(t)
    if u >= 1:
        return load("full")
    im = load("bare")
    if u > 0:
        x = round((im.width + 8) * u) - 4
        if x > 0:
            im.paste(load("full").crop((0, 0, x, im.height)), (0, 0))
        ImageDraw.Draw(im).rectangle((x - 2, 0, x + 1, im.height), fill=(236, 238, 242, 255))
        return im
    lit = [(p, min(ease((t - a) / 0.2), 1 - ease((t - b) / 0.2))) for p, a, b in LIGHT]
    # the light goes from one part to the next without the machine coming back up between them
    dim = min(ease((t - LIGHT[0][1]) / 0.3), 1 - ease((t - LIGHT[-1][2]) / 0.3))
    if dim > 0:
        im = Image.blend(im, Image.new("RGBA", im.size, (46, 51, 64, 255)), 0.72 * dim)
        for p, k in lit:
            if k > 0:
                part = Image.open("%s/part-%s.png" % (folder, p)).convert("RGBA").resize(im.size)
                part.putalpha(part.getchannel("A").point(lambda q, k=k: int(q * k)))
                im.alpha_composite(part)
    return im


def cut(folder, out, voice=None, words="extrusion"):
    import subtitles
    rows = dict(LINES, steel=HOLLOW) if words == "hollow" else LINES
    rows = list(rows.values())
    n = round(SECONDS * FPS)
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1350", "-r", str(FPS), "-i", "-"]
    if voice:
        cmd += ["-i", voice, "-map", "0:v", "-map", "1:a", "-af", "apad", "-t", "%.3f" % (n / FPS), "-c:a", "aac", "-b:a", "192k"]
    p = subprocess.Popen(cmd + ["-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    ends = [min(r[-1][0] + HOLD, after) for r, after in zip(rows, [r[0][0] - 0.06 for r in rows[1:]] + [SECONDS + 1])]
    for i in range(n):
        im, t = picture(folder, i), i / FPS
        now = [k for k, r in enumerate(rows) if r[0][0] - 0.06 <= t < ends[k]]
        subtitles.draw(im, rows[now[-1]] if now else [], t, ends[now[-1]] if now else 0)
        p.stdin.write(im.convert("RGB").tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit("ffmpeg failed")
    print("%s: %d frames, %.2f s" % (out, n, n / FPS))


if __name__ == "__main__":
    if "--" in sys.argv:
        render(*sys.argv[sys.argv.index("--") + 1:])
    else:
        cut(*sys.argv[1:5])
