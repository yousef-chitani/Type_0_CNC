"""Every version of the machine, v1 to v6.1, at one scale and angle, standing on one floor.

    blender -b --factory-startup -P tools/blender/cad_versions_clip.py -- <pictures dir> v1 v2 v3 v4 v5
    blender -b cad/v6/render/versions/cad-old.blend -P tools/blender/cad_versions_clip.py -- <pictures dir> v6
    blender -b cad/v6/render/versions/cad-v6.1.blend -P tools/blender/cad_versions_clip.py -- <pictures dir> v6.1
    python tools/blender/cad_versions_clip.py <pictures dir> <out.mp4>
    python tools/blender/add_music.py <out.mp4> <track> <with music.mp4> 11.2941 -14 28.235

The clip is 16 beats (4 bars) of an 85 a minute track, so picture and music loop together: hard cuts, one still each.
v5 is left out (owner, 24 Dec 2026): it was never finished, with no Z axis or spindle.
Run one Blender at a time. Models (local, cad/v6/render/versions/, made with tools/step_to_gltf.py):
v1 cad/out/type0.step; v2 cad/v2/out/assembly/type0_assembly.step on the bench of cad/v2/out/type0_v2_on_bench.step;
v3, v4, v5 exported from the Fusion documents Type_0_v3 (version 42), Type_0_v4 (6), Type_0_v5 (8) on 24 Dec 2026.

Everything is put in v6's coordinates: bench top Z 74, floor Z -711 (785 below, as in v2), machine centred on X 0, Y 355."""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
VIEW = (45, 35.26, (90, 340, 60), 2130)  # Fusion's home view, as in cad_moves_clip.py
FPS, BEAT = 24, 60 / 85
CLIP = [("v1", 2), ("v2", 2), ("v3", 2), ("v4", 2), ("v6", 2), ("v6.1", 6)]  # version, beats
DIR = "cad/v6/render/versions/"
# v2's bench file also has a simpler copy of the machine, the MDF enclosure and boxes for the equipment: left out
BENCH_ONLY = ("equip_", "encl_", "base", "portal", "y_rail", "x_rail", "table", "saddle", "z_plate", "spindle", "atc_wheel")
MODELS = {  # file, parts left out, move in mm
    "v1": [("v1.glb", (), (0, 350, 179))],  # its stand is drawn 860 below the base top, 890 with the feet (cad/out/dimensions.md)
    "v2": [("v2asm.glb", (), (-109, 411, 184)), ("v2bench.glb", BENCH_ONLY, (-500, -145, -711))],
    "v3": [("v3.glb", (), (0, 47, 89))],
    "v4": [("v4.glb", (), (0, 355, 245))],
    "v5": [("v5.glb", ("Guide", "Cutting Area", "Radius Tool"), (0, -45, 74))],  # without PrintNC's jigs and its cutting-area marker
}
CAST, STEEL, PLATE = (0.30, 0.30, 0.285), (0.16, 0.165, 0.175), (0.55, 0.55, 0.56)
# v1's file has no colours, and these parts of v3 and v5 come out pure black: plain greys, first match counts
GREYS = {"v1": (("stand", STEEL), ("rack", STEEL), ("base", CAST), ("gantry", CAST), ("", PLATE)),
         "v3": (("EG Tub", CAST),), "v5": (("Wasteboard", (0.085, 0.085, 0.085)),)}


def greys(name):
    import bpy
    import cad_look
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


def main(folder, names):
    import bpy
    import cad_look
    for name in names:
        if name in MODELS:
            bpy.ops.wm.read_factory_settings(use_empty=True)
            for file, skip, move in MODELS[name]:
                cad_look.load(DIR + file, skip, move)
            cad_look.draw()
            cad_look.soften()
            greys(name)
        elif name == "v6.1":  # hidden in Fusion when the STEP was exported, as in cad_moves_clip.py
            cad_look.panel("ACP bay side door 854x442", (606, -66, 76), (610, 788, 518), cad_look.WHITE)
        cad_look.view(*VIEW)
        bpy.context.scene.render.filepath = str(Path(folder).resolve() / (name + ".png"))
        bpy.ops.render.render(write_still=True)


def cut(folder, out):
    """Each still for its beats, with its version number. The sound is silent, for add_music.py to fill."""
    from PIL import Image, ImageDraw
    import subtitles
    edges = [0]
    for _, beats in CLIP:
        edges.append(edges[-1] + beats)
    frames = [round(e * BEAT * FPS) for e in edges]
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1350", "-r", str(FPS), "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                          "-t", "%.4f" % (frames[-1] / FPS), "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    font = subtitles.ImageFont.truetype(subtitles.SANS, 76)
    for (name, _), a, b in zip(CLIP, frames, frames[1:]):
        im = Image.open("%s/%s.png" % (folder, name)).convert("RGB")
        ImageDraw.Draw(im).text((80, 140), name, font=font, anchor="ls", fill=(244, 245, 248))
        p.stdin.write(im.tobytes() * (b - a))
    p.stdin.close()
    if p.wait():
        raise SystemExit("ffmpeg failed")
    print("%s: %d frames, %.3f s, cuts at frames %s" % (out, frames[-1], frames[-1] / FPS, frames[1:-1]))


if __name__ == "__main__":
    if "--" in sys.argv:
        a = sys.argv[sys.argv.index("--") + 1:]
        main(a[0], a[1:])
    else:
        cut(*sys.argv[1:3])
