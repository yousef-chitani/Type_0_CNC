"""Follow machine parts through a clip, for the text callouts (task 36). Runs inside Blender, from render_clip.py.

The callouts are drawn afterwards on the finished frames by callouts.py, so words and timing can change
without a new render. Here each cue's point is pinned to the surface of its part and projected per frame.
Cue file: see the docstring of callouts.py.
"""
import re

import bpy
import mathutils
from bpy_extras.object_utils import world_to_camera_view


def _parts(pattern):
    """Meshes whose name or a parent's name matches (names: Type_0_v6)."""
    out = [o for o in list(bpy.data.collections["Type_0_v6"].all_objects)
           if o.type == "MESH" and re.search(pattern, _chain(o))]  # _chain: animate.py
    if not out:
        raise RuntimeError("no part matches %r" % pattern)
    return out


def bind_anchors(cues) -> dict:
    """cue id -> (object name, local point): the surface point of the part nearest to `at` (mm, modelled pose)."""
    res = {}
    for c in cues["cues"]:
        want, best = mathutils.Vector(c["at"]) * 0.001, None
        for o in _parts(c["part"]):
            ok, p, _n, _i = o.closest_point_on_mesh(o.matrix_world.inverted() @ want)
            d = (o.matrix_world @ p - want).length if ok else 9e9
            if best is None or d < best[0]:
                best = (d, o.name, p.copy())
        print("CUE", c["id"], "->", best[1], "%.1f mm from the asked point" % (best[0] * 1000))
        if best[0] > 0.03:
            raise RuntimeError("cue %s: nearest surface is %.0f mm away" % (c["id"], best[0] * 1000))
        o, p = bpy.data.objects[best[1]], best[2]
        if o.name in SPINS:  # a turning screw: a point on its axis, or the callout would circle with it
            w, mid = o.matrix_world @ p, _centre(o)  # animate.py
            i = "XYZ".index(SPINS[o.name][2])
            mid[i] = w[i]
            p = o.matrix_world.inverted() @ mid
        res[c["id"]] = (o.name, p)
    return res


def track(anchors, cues) -> dict:
    """Per frame and cue: x, y (0..1, from the top left) and whether the camera sees the part there; plus the
    outlines (projected bounding boxes) of the parts no box may cover."""
    sc, dg = bpy.context.scene, bpy.context.evaluated_depsgraph_get()
    keep = _parts(cues["keep_clear"])
    out = {"fps": sc.render.fps, "size": [sc.render.resolution_x, sc.render.resolution_y],
           "frames": sc.frame_end, "cues": {k: [] for k in anchors}, "keep": []}
    same = {c["id"]: c["part"] for c in cues["cues"]}

    def flat(p):
        v = world_to_camera_view(sc, sc.camera, p)
        return round(v.x, 5), round(1 - v.y, 5)

    for f in range(1, sc.frame_end + 1):
        sc.frame_set(f)
        dg.update()
        eye = sc.camera.evaluated_get(dg).matrix_world.translation
        for cid, (name, local) in anchors.items():
            p = bpy.data.objects[name].evaluated_get(dg).matrix_world @ local
            ray = p - eye
            hit, at, _n, _i, o, _m = sc.ray_cast(dg, eye, ray.normalized(), distance=ray.length + 0.01)
            seen = bool(hit and re.search(same[cid], _chain(o.original)) and (at - p).length < 0.02)
            out["cues"][cid].append([*flat(p), seen, "" if seen or not hit else o.name])
        if f % 4 == 1:  # every sixth of a second is enough for the overlap check
            out["keep"].append([f, [[flat(o.evaluated_get(dg).matrix_world @ mathutils.Vector(c)) for c in o.bound_box]
                                    for o in keep if not o.hide_render]])
    sc.frame_set(1)
    return out
