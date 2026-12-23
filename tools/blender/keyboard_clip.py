"""The keyboard clip (task 36), in a headless Blender with an empty scene:

    python tools/step_to_gltf.py keyboard.step keyboard.glb --bodies       # the Fusion export, one node per body
    "C:/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b --factory-startup --python-exit-code 1 \
        --python tools/blender/keyboard_clip.py -- keyboard.glb main|close|side|top OUT_DIR SAMPLES PERCENT [FRAME ...]

Same moves from four cameras; what moves and when is in cues/keyboard.json ("type", "wave"), so picture,
words and sound share one set of times. main also writes tracks.json for callouts.py. SAMPLES 0: tracks only.
The keyboard is laid flat (it is tilted 30 degrees in the machine); the arm bracket, upright and adapter are left out.
"""
import json
import math
import os
import re
import sys
import time

import bpy
import mathutils
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
for _f in ("render_setup.py", "animate.py", "callout_tracks.py"):  # materials, world, light and tracking helpers
    exec(open(os.path.join(HERE, _f), encoding="utf-8").read())

glb, view, out_dir, samples, percent, *frames = sys.argv[sys.argv.index("--") + 1:]
frames = [f for x in frames for f in range(int(x.split("-")[0]), int(x.split("-")[-1]) + 1)]
os.makedirs(out_dir, exist_ok=True)
CUES = json.load(open(os.path.join(HERE, "cues", "keyboard.json"), encoding="utf-8"))
FPS, TRAVEL = 24, 0.0035  # m, a little less than the 4 mm of an MX switch
OUT = ("Upright", "Adapter", "Bracket", "Pico", "Encoder nut")
sc = bpy.context.scene

for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
coll = bpy.data.collections.new(COLL)
sc.collection.children.link(coll)
bpy.context.view_layer.active_layer_collection = bpy.context.view_layer.layer_collection.children[COLL]
bpy.ops.import_scene.gltf(filepath=os.path.abspath(glb), merge_vertices=True)

# lay it flat: mesh data into the world, turned about X, base on the floor, centred
turn = mathutils.Matrix.Rotation(math.radians(-30), 4, "X")
meshes = [o for o in coll.all_objects if o.type == "MESH"]
for o in meshes:
    o.data = o.data.copy()
    o.data.transform(turn @ o.matrix_world)
    o.parent = None
    o.matrix_world = mathutils.Matrix()
for o in [o for o in coll.all_objects if o.type != "MESH"]:
    bpy.data.objects.remove(o)
for o in [o for o in meshes if o.name.startswith(OUT)]:
    meshes.remove(o)
    bpy.data.objects.remove(o)


def span(o):
    co = np.empty(len(o.data.vertices) * 3)
    o.data.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    return co.min(0), co.max(0)


ends = [span(o) for o in meshes]
lo, hi = np.min([a for a, _ in ends], 0), np.max([b for _, b in ends], 0)
shift = mathutils.Matrix.Translation((-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2]))
for o in meshes:  # origin at the part's own centre, so it can be moved and turned
    o.data.transform(shift)
    a, b = span(o)
    c = mathutils.Vector(((a + b) / 2).tolist())
    o.data.transform(mathutils.Matrix.Translation(-c))
    o.location = c
size = hi - lo
bpy.context.view_layer.update()  # matrix_world follows the new locations
print("KB size mm", np.round(size * 1000, 1))

caps = [o for o in meshes if o.name.startswith("XDA key")]
assert len(caps) == 60, len(caps)

# the legends are one body: cut it up, each piece rides on the cap below it
leg = next(o for o in meshes if o.name.startswith("Key legends"))
co = np.array([leg.matrix_world @ v.co for v in leg.data.vertices])
at = np.array([c.location[:2] for c in caps])
owner = {}
for p in leg.data.polygons:
    m = co[list(p.vertices)].mean(0)
    d = np.linalg.norm(at - m[:2], axis=1)
    assert d.min() < 0.012, "a legend is not on a cap"
    owner.setdefault(int(d.argmin()), []).append(list(p.vertices))
assert len(owner) == 60, "%d caps have a legend" % len(owner)
mats = {
    "legend": _mat("K_legend", (0.012, 0.012, 0.013), rough=0.6, finish="none"),
    "housing": _mat("K_housing", (0.80, 0.80, 0.77), rough=0.5, spec=0.35, finish="powder"),
    "ply": _mat("K_ply", (0.47, 0.31, 0.19), rough=0.5),
    "black": _mat("K_black", (0.016, 0.016, 0.017), rough=0.5, finish="powder"),
    "knob": _mat("K_knob", (0.66, 0.67, 0.68), metallic=1.0, rough=0.28),
    "switch": _mat("K_switch", (0.62, 0.56, 0.42), rough=0.4),
}
for i, polys in owner.items():
    used = sorted({v for p in polys for v in p})
    new = {v: k for k, v in enumerate(used)}
    me = bpy.data.meshes.new("legend")
    me.from_pydata([tuple(co[v] - np.array(caps[i].location)) for v in used], [], [[new[v] for v in p] for p in polys])
    me.materials.append(mats["legend"])
    o = bpy.data.objects.new("Legend " + caps[i].name, me)
    coll.objects.link(o)
    o.parent = caps[i]
bpy.data.objects.remove(leg)
meshes.remove(leg)

for o in meshes:
    n = o.name
    key = ("housing" if "ousing (" in n and "MX" not in n else "ply" if n.startswith("Base") else "knob" if "ROUGH knob" in n
           or n.startswith("Encoder") else "switch" if n.startswith("MX") else "black" if n.startswith("PERI") else None)
    if key:
        o.data.materials.clear()
        o.data.materials.append(mats[key])
    elif o in caps:  # its own colour (9009 set), as matt PBT plastic
        col = o.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value[:3]
        tag = "K_cap_%02d%02d%02d" % tuple(round(c * 99) for c in col)
        o.data.materials[0] = _mat(tag, tuple(col), rough=0.55, spec=0.4, finish="powder")

# ---------- moves ----------
sc.render.fps, sc.frame_start, sc.frame_end = FPS, 1, round(CUES["seconds"] * FPS)


def press(cap, t, hold=0.05):
    z = cap.location.z
    for dt, dz in ((-0.05, 0.0), (0.0, -TRAVEL), (hold, -TRAVEL), (hold + 0.08, 0.0)):
        cap.location.z = z + dz
        cap.keyframe_insert("location", index=2, frame=1 + (t + dt) * FPS)


by = {re.sub(r"^XDA key ", "", c.name): c for c in caps}
ty, wv = CUES["type"], CUES["wave"]
for ch, t in ty:
    press(by[ch.upper()], t)
x0, x1 = min(c.location.x for c in caps), max(c.location.x for c in caps)
y0, y1 = min(c.location.y for c in caps), max(c.location.y for c in caps)
for c in caps:  # a ripple from the bottom left corner
    u = ((c.location.x - x0) + (c.location.y - y0)) / ((x1 - x0) + (y1 - y0))
    press(c, wv["at"] + u * wv["for"], 0.04)

# ---------- set ----------
setup_cycles()
_world()
fl = bpy.data.objects.new("R_floor", bpy.data.meshes.new("R_floor"))
fl.data.from_pydata([(-9, -9, 0), (9, -9, 0), (9, 9, 0), (-9, 9, 0)], [], [(0, 1, 2, 3)])
sc.collection.objects.link(fl)
fl.data.materials.append(_floor_material())
skin = fl.data.materials[0].node_tree.nodes["Principled BSDF"].inputs
skin["Base Color"].default_value, skin["Specular IOR Level"].default_value = (0.012, 0.0125, 0.0135, 1), 0.08  # no pool of light
fade = fl.data.materials[0].node_tree.nodes["fade"]
fade.inputs["From Min"].default_value, fade.inputs["From Max"].default_value = 0.35, 1.6
for name, loc, power, sx, sy, col in (("key", (-0.75, 0.25, 0.75), 9, 0.7, 0.7, (1.0, 0.95, 0.88)),
                                      ("fill", (0.8, -0.8, 0.5), 2.2, 0.8, 0.8, (0.86, 0.93, 1.0)),
                                      ("rim", (0.35, 0.9, 0.45), 6, 0.9, 0.15, (0.92, 0.96, 1.0))):
    o = bpy.data.objects.new("R_" + name, bpy.data.lights.new("R_" + name, "AREA"))
    sc.collection.objects.link(o)
    o.data.shape, o.data.energy, o.data.size, o.data.size_y, o.data.color = "RECTANGLE", power, sx, sy, col
    o.location = loc
    o.rotation_euler = (-o.location).to_track_quat("-Z", "Y").to_euler()
    o.visible_camera = False

# view: direction to the camera, what fills the picture (m), margin, lens, f-stop, orbit (deg from, to)
box = [mathutils.Vector((sx * size[0] / 2, sy * size[1] / 2, z)) for sx in (-1, 1) for sy in (-1, 1) for z in (0, size[2])]
mid = by["R"].location
near = [mid + mathutils.Vector((x, y, 0)) for x in (-0.045, 0.045) for y in (-0.03, 0.045)]
CAMS = {"main": ((-0.85, -1.0, 1.05), box, 1.13, 85, 11.0, (-9, 9)), "close": ((-0.55, -1.0, 0.75), near, 1.0, 100, 11.0, (0, 0)),
        "side": ((-1.0, -0.35, 0.16), box, 1.12, 85, 11.0, (0, 0)), "top": ((0, -0.001, 1.0), box, 1.12, 85, 16.0, (0, 0))}
d, pts, margin, lens, stop, orbit = CAMS[view]
sc.render.resolution_x, sc.render.resolution_y = FEED
cam = bpy.data.objects.new("CAM", bpy.data.cameras.new("CAM"))
hub = bpy.data.objects.new("HUB", None)
for o in (cam, hub):
    sc.collection.objects.link(o)
sc.camera = cam
d = mathutils.Vector(d).normalized()
cam.data.lens, cam.data.clip_start = lens, 0.01
cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
bpy.context.view_layer.update()
loc, _ = cam.camera_fit_coords(bpy.context.evaluated_depsgraph_get(), [c for p in pts for c in p])
centre = sum(pts, mathutils.Vector()) / len(pts)
cam.location = centre + (loc - centre) * margin
cam.data.dof.use_dof, cam.data.dof.aperture_fstop = True, stop
cam.data.dof.focus_distance = (cam.location - centre).dot(d)
cam.parent = hub
for a, f in zip(orbit, (1, sc.frame_end)):
    hub.rotation_euler.z = math.radians(a)
    hub.keyframe_insert("rotation_euler", index=2, frame=f)
bpy.context.view_layer.update()

SPINS.clear()
if view == "main":
    anchors = bind_anchors(CUES)
    with open(os.path.join(out_dir, "tracks.json"), "w", encoding="utf-8") as fh:
        json.dump(track(anchors, CUES), fh)
    print("KB tracks written")
sc.cycles.samples = max(int(samples), 1)
sc.cycles.adaptive_threshold, sc.cycles.max_bounces, sc.cycles.glossy_bounces = 0.02, 6, 4
sc.render.resolution_percentage = int(percent)
sc.render.use_motion_blur = True
sc.render.use_persistent_data = False
for f in (frames or range(1, sc.frame_end + 1)) if int(samples) else ():
    path = os.path.join(os.path.abspath(out_dir), "f%04d.png" % f)
    if os.path.exists(path):
        continue
    sc.frame_set(f)
    sc.render.filepath = path
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    if f % 20 == 1 or len(frames) in range(1, 20):
        print("KB frame", f, round(time.time() - t0, 1), "s", flush=True)
print("KB done", flush=True)
