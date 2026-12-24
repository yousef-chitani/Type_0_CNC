"""The CAD-look update clip: old layout, new layout, the monitor arm swinging in, the simulator running on its screen.

    blender -b cad/v6/render/cad-new-arm.blend -P tools/blender/cad_update_clip.py -- <frames dir> new [every nth frame] [shots] [screen dir]
    blender -b cad/v6/render/cad-old.blend -P tools/blender/cad_update_clip.py -- <frames dir> old [every nth frame] [shots]
    python tools/blender/cad_update_clip.py <frames dir> <out.mp4> [voice file]

The scenes come from cad_look.py (the new one from split_arm.py's model). [shots] is letters, e.g. "ef".
[screen dir] holds one picture per clip frame, s0000.png on: what the monitor shows (linuxcnc/type0/sim/film.sh).
Change SHOTS and WORDS to retime it to a voiceover."""
import math
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
FPS = 24
KEYS, SCREEN = (0, 28, (452, -290, 425), 470), (0, 8, (452, -240, 552), 690)
# name, scene, seconds, from, to (azimuth, elevation, point looked at in mm, width in mm)
SHOTS = [
    ("a", "new", 2.55, (-44, 11, (93, 355, 5), 1960), (-26, 13, (93, 355, 5), 1920)),
    ("b", "new", 2.85, (-26, 13, (93, 355, 5), 1920), (-8, 15, (93, 355, 5), 1880)),
    ("c", "old", 1.55, (46, 33, (185, 330, -20), 2260), (43.7, 33, (185, 330, -20), 2260)),
    ("d", "new", 2.5, (46, 33, (93, 355, -20), 2260), (42.3, 33, (93, 355, -20), 2260)),
    ("e", "new", 3.45, (8, 20, (520, -150, 500), 1350), KEYS),
    ("f", "new", 2.3, KEYS, SCREEN),
    ("g", "new", 2.8, SCREEN, (0, 8, (452, -240, 558), 672)),
]
EASED = {"e": 0.32, "f": 0}  # these start and stop softly, after this part of the shot
SWING = "e", 0.1, 2.1  # the arm swings in during this shot, from and to (seconds)
VOICE_FROM = 0.74  # seconds of the take to skip; the shots are timed to take 1 from there
# take 1, word by word (seconds in the take); see subtitles.py for the marks
WORDS = [
    [(0.86, "This"), (1.34, "is"), (1.46, "the"), (1.58, "/CNC"), (1.92, "mill"), (2.30, "I\u2019m"), (2.46, "designing.")],
    [(3.28, "This"), (3.76, "week,"), (4.20, "I"), (4.34, "made"), (4.48, "/everything"), (4.72, "around"), (4.98, "it"), (5.14, "smaller.")],
    [(6.16, "That\u2019s"), (6.64, "the"), (6.72, "old"), (6.86, "one.")],
    [(7.72, "And"), (8.06, "that\u2019s"), (8.20, "the"), (8.30, "new"), (8.44, "one.")],
    [(10.22, "The"), (10.64, "screen\u2019s"), (10.94, "on"), (11.02, "an"), (11.16, "arm"), (11.34, "now,")],
    [(11.72, "and"), (11.92, "it\u2019s"), (12.04, "getting"), (12.18, "/its"), (12.36, "own"), (12.52, "keyboard.")],
    [(13.74, "Still"), (14.22, "all"), (14.40, "CAD.")],
    [(15.94, "I\u2019ll"), (16.42, "start"), (16.54, "building"), (16.84, "in"), (17.02, "January.")],
]
HOLD = 1.0  # seconds a line stays after its last word, unless the next line or a cut comes first


def ease(u):
    u = min(1, max(0, u))
    return u * u * u * (u * (6 * u - 15) + 10)


def at(shot, u):
    name, _, _, p, q = shot
    if name in EASED:
        u = ease((u - EASED[name]) / (1 - EASED[name]))
    w = p[3] * (q[3] / p[3]) ** u
    k = (p[3] - w) / (p[3] - q[3]) if p[3] != q[3] else u  # the point moves with the zoom, so nothing swings out of frame
    mix = lambda a, b, t: a + (b - a) * t
    return mix(p[0], q[0], u), mix(p[1], q[1], u), [mix(a, b, k) for a, b in zip(p[2], q[2])], w


def starts():
    """Clip frame each shot starts on."""
    n, out = 0, {}
    for s in SHOTS:
        out[s[0]] = n
        n += round(s[2] * FPS)
    return out


def swing(u):
    import arm_swing
    turn_arm(arm_swing.pose(u))


def turn_arm(pose):
    import bpy
    from mathutils import Matrix
    for name, (pivot, to, turn) in pose.items():
        o = bpy.data.objects[name]
        if "home" not in o:
            o["home"] = [x for r in o.matrix_world for x in r]
        h = Matrix([o["home"][i:i + 4] for i in range(0, 16, 4)])
        v = lambda p, k: Matrix.Translation((k * p[0] / 1000, k * p[1] / 1000, 0))
        o.matrix_world = v(to, 1) @ Matrix.Rotation(turn, 4, "Z") @ v(pivot, -1) @ h


def monitor(picture):
    """A picture just in front of the 27 in panel (336 x 598), turning with the monitor."""
    import bpy
    x, y, z, w, h = 0.451, -0.2436, 0.662, 0.168, 0.299
    me = bpy.data.meshes.new("screen picture")
    me.from_pydata([(x - w, y, z - h), (x + w, y, z - h), (x + w, y, z + h), (x - w, y, z + h)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
        uv.data[i].uv = c
    m = bpy.data.materials.new("screen picture")
    m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    n.clear()
    tex, em, out = n.new("ShaderNodeTexImage"), n.new("ShaderNodeEmission"), n.new("ShaderNodeOutputMaterial")
    tex.image, tex.extension = bpy.data.images.load(picture), "EXTEND"
    l.new(tex.outputs[0], em.inputs[0]), l.new(em.outputs[0], out.inputs[0])
    me.materials.append(m)
    o = bpy.data.objects.new("screen picture", me)
    bpy.context.scene.collection.objects.link(o)
    a = bpy.data.objects["Arm 3"]
    o.parent, o.matrix_parent_inverse = a, a.matrix_world.inverted()
    return tex.image


def render(folder, scene, step, shots="", screen=None):
    import bpy
    import cad_look
    sc = bpy.context.scene
    if scene == "new":  # hidden in Fusion when the STEP was exported; size and place from v6_small_enclosure_sketch.py and _console.py
        cad_look.panel("ACP bay side door 854x442", (606, -66, 76), (610, 788, 518), cad_look.WHITE)
    image = monitor("%s/s0000.png" % screen) if screen else None
    for s in [s for s in SHOTS if s[1] == scene and (not shots or s[0] in shots)]:
        n = round(s[2] * FPS)
        for i in range(0, n, step):
            cad_look.view(*at(s, i / (n - 1)))
            if scene == "new":
                swing(ease((i / FPS - SWING[1]) / (SWING[2] - SWING[1])) if s[0] == SWING[0] else 1)
            if image:
                image.filepath = "%s/s%04d.png" % (screen, starts()[s[0]] + i)
                image.reload()
            sc.render.filepath = "%s/%s%04d.png" % (folder, s[0], i)
            bpy.ops.render.render(write_still=True)


def cut(folder, out, voice=None):
    from PIL import Image
    import subtitles
    seconds = sum(round(s[2] * FPS) for s in SHOTS) / FPS
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1350", "-r", str(FPS), "-i", "-"]
    cmd += ["-ss", str(VOICE_FROM), "-i", voice, "-af", "afade=t=in:d=0.15,afade=t=out:st=%.2f:d=0.4,apad" % (seconds - 0.4), "-t", "%.3f" % seconds, "-c:a", "aac", "-b:a", "192k"] if voice else []
    p = subprocess.Popen(cmd + ["-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    lines = [[(t - VOICE_FROM, w) for t, w in line] for line in WORDS]
    ends = [min(line[-1][0] + HOLD, after) for line, after in zip(lines, [n[0][0] - 0.06 for n in lines[1:]] + [seconds + 1])]
    ends[-1] = seconds + 1
    for s in SHOTS:
        for i in range(round(s[2] * FPS)):
            im, t = Image.open("%s/%s%04d.png" % (folder, s[0], i)).convert("RGBA"), (starts()[s[0]] + i) / FPS
            now = [k for k, line in enumerate(lines) if line[0][0] - 0.06 <= t < ends[k]]
            subtitles.draw(im, lines[now[-1]] if now else [], t, ends[now[-1]] if now else 0)
            p.stdin.write(im.convert("RGB").tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit("ffmpeg failed")
    print("%s: %.1f s" % (out, seconds))


if __name__ == "__main__":
    if "--" in sys.argv:
        a = sys.argv[sys.argv.index("--") + 1:]
        render(a[0], a[1], int(a[2]) if len(a) > 2 else 1, *a[3:5])
    else:
        cut(*sys.argv[1:4])
