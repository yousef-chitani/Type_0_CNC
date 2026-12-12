"""Render the task-36 clips (or single check frames) in a headless Blender, no MCP and no UI:

    "C:/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b --factory-startup \
        cad/v6/render/Type_0_v6_render.blend --python-exit-code 1 --python tools/blender/render_clip.py -- \
        motion|tool|film OUT_DIR SAMPLES PERCENT [FRAME ...]

The .blend is only read, never saved. Frames already in OUT_DIR are kept, so a stopped run can go on
(empty the folder after a change). Final quality: SAMPLES 48, PERCENT 100, about 3 to 4 s a frame. Two runs at
once are no faster (tried). Safer than the MCP: rebuilding the scene under a live Cycles viewport hung Blender
on 12 Dec 2026. PNGs: f####.png, then
ffmpeg -framerate 24 -i f%04d.png -c:v libx264 -crf 18 -pix_fmt yuv420p out.mp4
"""
import os
import sys
import time

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
for _f in ("render_setup.py", "animate.py"):
    exec(open(os.path.join(HERE, _f), encoding="utf-8").read())

clip, out_dir, samples, percent, *frames = sys.argv[sys.argv.index("--") + 1:]
out_dir = os.path.abspath(out_dir)
os.makedirs(out_dir, exist_ok=True)
sc = bpy.context.scene
clear_clip()
sc.frame_set(1)
reset_pose()
bpy.context.view_layer.update()
res = run()
print("CLIP checks", res["check"])
info = {"motion": motion_clip, "tool": tool_change_clip, "film": film_clip}[clip]()
print("CLIP", clip, info)
set_view("clip_" + clip)
sc.cycles.samples = int(samples)
# Clips only, the stills keep run()'s settings. Path tracing is 90 % of a frame: 48 samples with these limits take
# 4 s instead of 9 s (128 samples), with nearly the same flicker between frames (measured, RTX 3080, 1080p).
sc.cycles.adaptive_threshold = 0.02
sc.cycles.max_bounces, sc.cycles.transmission_bounces, sc.cycles.glossy_bounces = 6, 6, 4
sc.render.resolution_percentage = int(percent)
sc.render.use_persistent_data = False  # True left parts unlit on some frames (5.3.1, with motion blur)
for f in [int(x) for x in frames] or range(sc.frame_start, sc.frame_end + 1):
    path = os.path.join(out_dir, "f%04d.png" % f)
    if os.path.exists(path):
        continue
    sc.frame_set(f)
    sc.render.filepath = path
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    if f % 20 == 1 or 0 < len(frames) <= 20:
        print("CLIP frame", f, round(time.time() - t0, 1), "s", flush=True)
print("CLIP done", flush=True)
