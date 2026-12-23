"""The CAD-look update clip: old layout, new layout, keyboard, G-code typed on the machine's screen.

    blender -b cad/v6/render/cad-new.blend -P tools/blender/cad_update_clip.py -- <frames dir> new [every nth frame]
    blender -b cad/v6/render/cad-old.blend -P tools/blender/cad_update_clip.py -- <frames dir> old [every nth frame]
    python tools/blender/cad_update_clip.py <frames dir> <out.mp4> [voice file]

The scenes come from cad_look.py. Change SHOTS to retime it to a voiceover."""
import math
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
FPS = 24
KEYS = (0, 30, (452, -290, 425), 465)
# name, scene, seconds, from, to (azimuth, elevation, point looked at in mm, width in mm), caption or [(from second, caption)]
SHOTS = [
    ("a", "new", 2.55, (-44, 11, (93, 355, 5), 1960), (-26, 13, (93, 355, 5), 1920), "This is the CNC mill I'm designing."),
    ("b", "new", 2.85, (-26, 13, (93, 355, 5), 1920), (-8, 15, (93, 355, 5), 1880), "This week, I made everything\naround it smaller."),
    ("c", "old", 1.55, (46, 33, (185, 330, -20), 2260), (43.7, 33, (185, 330, -20), 2260), "That's the old one."),
    ("d", "new", 2.5, (46, 33, (93, 355, -20), 2260), (42.3, 33, (93, 355, -20), 2260), "And that's the new one."),
    ("e", "new", 3.45, (24, 22, (93, 355, 5), 2000), KEYS, "The screen's on an arm now,\nand it's getting its own keyboard."),
    ("f", "new", 5.1, KEYS, (0, 30, (452, -290, 425), 440), [(0, "Still all CAD."), (2.45, "I'll start building\nin January.")]),
]
EASED = {"e"}
VOICE_FROM = 0.74  # seconds of the take to skip; the shots are timed to take 1 from there
CAPTION_BOX = (59, 68, 83), (104, 116, 134)  # the slate of Fusion's own panels
GCODE, FIRST_KEY, KEY, LINE_PAUSE = ["G0 X0 Y0", "M30"], 0.9, 0.14, 0.35


def at(shot, u):
    name, _, _, p, q, _ = shot
    if name in EASED:
        u = u * u * u * (u * (6 * u - 15) + 10)
    w = p[3] * (q[3] / p[3]) ** u
    k = (p[3] - w) / (p[3] - q[3]) if p[3] != q[3] else u  # the point moves with the zoom, so nothing swings out of frame
    mix = lambda a, b, t: a + (b - a) * t
    return mix(p[0], q[0], u), mix(p[1], q[1], u), [mix(a, b, k) for a, b in zip(p[2], q[2])], w


def typed(t):
    """Lines typed after t seconds, and whether the block cursor is showing."""
    n, out, now = 0, [], FIRST_KEY
    for line in GCODE:
        k = 0
        for _ in line:
            k += now <= t
            now += KEY
        out.append(line[:k])
        now += LINE_PAUSE
    row = max([i for i, x in enumerate(out) if x] or [0])
    return out, row, t % 0.9 < 0.5 or FIRST_KEY < t < now


def render(folder, scene, step):
    import bpy
    import cad_look
    sc = bpy.context.scene
    lines = []
    if scene == "new":
        ink = cad_look.flat("ink", (0.75, 0.8, 0.9))
        ink.node_tree.nodes["Emission"].inputs[0].default_value = (0.75, 0.8, 0.9, 1)
        for x in list(ink.node_tree.nodes["Emission"].inputs[0].links):
            ink.node_tree.links.remove(x)
        font = bpy.data.fonts.load("C:/Windows/Fonts/consola.ttf")
        for i in range(len(GCODE)):
            c = bpy.data.curves.new("gcode", "FONT")
            c.font, c.size = font, 0.050
            c.materials.append(ink)
            o = bpy.data.objects.new("gcode", c)
            o.location, o.rotation_euler = (0.310, -0.2436, 0.560 - 0.062 * i), (math.pi / 2, 0, 0)
            sc.collection.objects.link(o)
            lines.append(c)
    for s in [s for s in SHOTS if s[1] == scene]:
        n = round(s[2] * FPS)
        for i in range(0, n, step):
            cad_look.view(*at(s, i / (n - 1)))
            text, row, cur = typed(i / FPS) if s[0] == "f" else ([""] * len(GCODE), 0, False)
            for j, c in enumerate(lines):
                c.body = text[j] + ("\u2588" if cur and j == row else "")
            sc.render.filepath = "%s/%s%04d.png" % (folder, s[0], i)
            bpy.ops.render.render(write_still=True)


def cut(folder, out, voice=None):
    from PIL import Image
    import callouts
    seconds = sum(round(s[2] * FPS) for s in SHOTS) / FPS
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1350", "-r", str(FPS), "-i", "-"]
    cmd += ["-ss", str(VOICE_FROM), "-i", voice, "-af", "afade=t=in:d=0.15,afade=t=out:st=%.2f:d=0.4,apad" % (seconds - 0.4), "-t", "%.3f" % seconds, "-c:a", "aac", "-b:a", "192k"] if voice else []
    p = subprocess.Popen(cmd + ["-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for s in SHOTS:
        for i in range(round(s[2] * FPS)):
            im = Image.open("%s/%s%04d.png" % (folder, s[0], i)).convert("RGBA")
            text = s[5] if isinstance(s[5], str) else [x for t, x in s[5] if t <= i / FPS][-1]
            callouts.draw_caption(im, text, *CAPTION_BOX)
            p.stdin.write(im.convert("RGB").tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit("ffmpeg failed")
    print("%s: %.1f s" % (out, seconds))


if __name__ == "__main__":
    if "--" in sys.argv:
        a = sys.argv[sys.argv.index("--") + 1:]
        render(a[0], a[1], int(a[2]) if len(a) > 2 else 1)
    else:
        cut(*sys.argv[1:4])
