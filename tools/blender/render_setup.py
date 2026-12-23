"""Blender 5.3 scene setup for renders of Type_0_v6 (task 36). Runs inside Blender via the MCP:

    exec(open(r"D:/Repos/Type_0_CNC/tools/blender/render_setup.py").read()); result = run()

Expects cad/v6/render/Type_0_v6.glb already imported into a collection "Type_0_v6"
(tools/step_to_gltf.py). Sets Cycles on the GPU (OptiX), DLSS as the rendered-viewport
denoiser (picked from the enum Blender offers, never hard-coded), OptiX denoiser for F12
finals, materials by part name (decisions D-397, D-404, D-407: only the French front doors
are clear PC; all other panels white ACP), rendered edge bevels and grain, a dark set lit by
soft side lights and a bundled HDRI, and one camera per view. Run animate.py's animate() first:
the working views use its frame 62.
"""
import math
import re

import bpy
import mathutils
import numpy as np

COLL = "Type_0_v6"
ROOT = "Type_0_v6"
FLOOR_Z = -0.711  # bench feet (m)
TALL, WIDE = (1440, 1800), (1920, 1080)
FEED = (1080, 1350)  # 4:5, LinkedIn clips with callouts (callouts.py)
# Gantry pose of the "working" views: frame 62 of tools/blender/animate.py (spindle over the plate).
WORK = 62
VIEWS = {
    # dir: target -> camera; fit: group name or box (x0, y0, z0, x1, y1, z1) in m; focus: point in m
    "hero_low":    dict(dir=(-0.36, -1.25, 0.12), fit="all", margin=1.04, lens=75, res=TALL, frame=WORK,
                        fstop=2.8, focus=(-0.2, -0.1, 0.4), doors=True),
    "front_open":  dict(dir=(0.0, -1.0, 0.07), fit=(-0.43, -0.13, 0.0, 0.80, -0.10, 0.90), margin=1.03, lens=85,
                        res=WIDE, frame=WORK, fstop=2.0, focus=(0.0, 0.15, 0.3), doors=True),
    "hero_closed": dict(dir=(0.95, -1.25, 0.22), fit="all", margin=1.04, lens=75, res=TALL, frame=WORK,
                        fstop=2.8, focus=(0.5, -0.1, 0.4), doors=False),
    "rear":        dict(dir=(1.0, 1.25, 0.24), fit="all", margin=1.04, lens=75, res=TALL, frame=1,
                        fstop=2.8, focus=(0.5, 0.8, 0.4), doors=False),
    "machine":     dict(dir=(-0.85, -1.2, 0.42), fit="machine", margin=1.06, lens=75, res=WIDE, frame=WORK,
                        fstop=2.8, focus=(-0.1, 0.15, 0.35), bare=True),
    "gantry_side": dict(dir=(-1.0, -0.22, 0.12), fit="machine", margin=1.05, lens=85, res=WIDE, frame=WORK,
                        fstop=2.8, focus=(-0.4, 0.35, 0.3), bare=True),
    "spindle":     dict(dir=(0.62, -1.0, 0.22), fit=(-0.15, 0.10, 0.165, 0.11, 0.28, 0.42), margin=1.0, lens=85,
                        res=WIDE, frame=WORK, fstop=5.6, focus=(-0.02, 0.20, 0.26), bare=True),
    "gantry_rear": dict(dir=(1.0, 0.75, 0.42), fit=(0.10, 0.10, 0.10, 0.60, 0.80, 0.56), margin=1.0, lens=85,
                        res=WIDE, frame=WORK, fstop=4.0, focus=(0.40, 0.42, 0.30), bare=True),
    "atc_rack":    dict(dir=(0.35, -1.0, 0.62), fit=(-0.26, 0.33, 0.13, 0.26, 0.50, 0.29), margin=1.05, lens=85,
                        res=WIDE, frame=1, fstop=5.6, focus=(0.0, 0.37, 0.24), bare=True, rack=-0.150),
    "top":         dict(dir=(0.0, -0.001, 1.0), fit="machine", margin=1.05, lens=85, res=WIDE, frame=WORK,
                        fstop=8.0, focus=(0.0, 0.3, 0.3), bare=True),
}
EXTRA_VIEWS = {  # cameras that are not among the 10 final stills
    "bench": dict(dir=(-0.95, -1.15, 0.50), fit=(-0.43, -0.17, -0.52, 0.60, 0.60, 0.09), margin=0.92, lens=75, res=WIDE,
                  frame=WORK, fstop=8.0, focus=(-0.42, -0.17, 0.05), bare=True),
    # clips: animate.py's motion_clip() and tool_change_clip() move these cameras
    "clip_motion": dict(dir=(-0.85, -1.2, 0.42), fit="machine", margin=1.10, lens=75, res=WIDE, frame=1,
                        fstop=5.6, focus=(-0.1, 0.15, 0.35), bare=True, blur=True, no_own_tool=True),
    "clip_tool":   dict(dir=(0.45, -1.0, 0.50), fit=(-0.27, 0.22, 0.14, 0.27, 0.50, 0.42), margin=1.0, lens=85, res=WIDE,
                        frame=1, fstop=8.0, focus=(0.0, 0.36, 0.23), bare=True, blur=True, no_curtain=True,
                        no_own_tool=True),
    # the same in 4:5 for LinkedIn, with room above and below for callouts and captions
    "clip_motion_feed": dict(dir=(-0.85, -1.2, 0.42), fit="machine", margin=1.20, lens=75, res=FEED, frame=1,
                             fstop=5.6, focus=(0.0, 0.33, 0.35), bare=True, blur=True, no_own_tool=True),
    # its other cameras, for the split-screen opening (callouts.py); follow: rides with that clip empty
    "feed_spindle": dict(dir=(0.62, -1.0, 0.10), fit=(-0.31, 0.39, 0.36, -0.16, 0.50, 0.58), margin=1.0, lens=85, res=FEED,
                         frame=1, fstop=8.0, focus=(-0.235, 0.41, 0.42), bare=True, blur=True, no_own_tool=True, follow="Z"),
    "feed_side":    dict(dir=(-1.0, -0.22, 0.12), fit="machine", margin=1.05, lens=85, res=FEED, frame=1, fstop=5.6,
                         focus=(-0.4, 0.35, 0.3), bare=True, blur=True, no_own_tool=True),
    "feed_top":     dict(dir=(0.0, -0.001, 1.0), fit="machine", margin=1.05, lens=85, res=FEED, frame=1, fstop=8.0,
                         focus=(0.0, 0.3, 0.3), bare=True, blur=True, no_own_tool=True),
    # one-shot film (animate.py film_clip()): clip_film moves through its own framing and the three film_* ones
    "clip_film":   dict(dir=(0.95, -1.25, 0.22), fit="all", margin=1.04, lens=75, res=WIDE, frame=1, fstop=2.8,
                        focus=(0.5, -0.1, 0.4), blur=True, no_curtain=True, no_own_tool=True),
    "film_open":   dict(dir=(-0.36, -1.25, 0.12), fit="all", margin=1.04, lens=75, res=WIDE, frame=1, fstop=2.8,
                        focus=(-0.2, -0.1, 0.4), doors=True),
    "film_front":  dict(dir=(0.0, -1.0, 0.07), fit=(-0.43, -0.13, 0.0, 0.80, -0.10, 0.90), margin=1.03, lens=75, res=WIDE,
                        frame=1, fstop=2.8, focus=(0.0, 0.15, 0.3), doors=True),
    "film_tool":   dict(dir=(0.06, -1.0, 0.46), fit=(-0.25, 0.22, 0.14, 0.25, 0.50, 0.42), margin=1.0, lens=75, res=WIDE,
                        frame=1, fstop=8.0, focus=(0.0, 0.36, 0.23), doors=True),
}
# ATC rack travel: 150.3 mm to the front stops, measured (task 36 log, 11 Dec 2026).
RACK_FASTENERS = ("ATC HGH15CA Carriages (16x", "ATC CY3B10 Sliders (8x", "ATC Fork Pairs (14x")
DOORS = {  # name: (hinge X m, hinge Y m, opening angle deg about +Z)
    "Door - Front Left (French PC)": (-0.325, -0.128, -105.0),
    "Door - Front Right (French PC)": (0.325, -0.128, 105.0),
}


# ---------- Cycles + DLSS ----------
def _enum_items(owner, prop):
    try:
        setattr(owner, prop, "__none__")
    except TypeError as e:
        return re.findall(r"'([A-Z_]+)'", str(e).split("not found in", 1)[1])
    raise RuntimeError("enum probe accepted a bad value")


def pick_dlss() -> str:
    items = _enum_items(bpy.context.scene.cycles, "preview_denoiser")
    for i in items:
        if "DLSS" in i.upper():
            return i
    raise RuntimeError("no DLSS viewport denoiser offered: %s" % items)


def setup_cycles(samples: int = 256) -> dict:
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "OPTIX"
    prefs.get_devices()
    for d in prefs.devices:
        d.use = d.type == "OPTIX"
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    c = sc.cycles
    c.device = "GPU"
    c.samples = samples
    c.use_adaptive_sampling = True
    c.adaptive_threshold = 0.01
    c.use_denoising = True
    c.denoiser = "OPTIX"
    c.use_preview_denoising = True
    c.preview_denoiser = pick_dlss()
    c.preview_samples = 64
    c.max_bounces = 16
    c.transmission_bounces = 12
    c.glossy_bounces = 6
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = "PNG"
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.exposure = 0.0
    try:
        sc.view_settings.look = "AgX - Medium High Contrast"
    except TypeError:
        pass
    for scr in bpy.data.screens:
        for area in scr.areas:
            if area.type == "VIEW_3D":
                for sp in area.spaces:
                    if sp.type == "VIEW_3D":
                        sp.shading.type = "RENDERED"
                        sp.clip_end = 100.0
    return {"device": c.device, "preview_denoiser": c.preview_denoiser, "denoiser": c.denoiser}


# ---------- materials ----------
BEVEL = 0.0004  # m, rendered edge radius (Cycles Bevel node; the mesh is untouched)


def _node(nt, name, kind, **inputs):
    """Get or make a node by name, so a second run() does not stack copies."""
    n = nt.nodes.get(name)
    if n is None:
        n = nt.nodes.new(kind)
        n.name = name
    for k, v in inputs.items():
        n.inputs[k.replace("_", " ")].default_value = v
    return n


def _grain(nt, name, stretch, scale, detail=3.0):
    """Noise on object coordinates (metres; the glb has no UVs), stretched per axis."""
    tc = _node(nt, "coord", "ShaderNodeTexCoord")
    mp = _node(nt, name + "_map", "ShaderNodeMapping", Scale=stretch)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    n = _node(nt, name, "ShaderNodeTexNoise", Scale=scale, Detail=detail)
    nt.links.new(mp.outputs["Vector"], n.inputs["Vector"])
    return n


def _range(nt, name, src, lo, hi):
    r = _node(nt, name, "ShaderNodeMapRange", From_Min=0.3, From_Max=0.7, To_Min=lo, To_Max=hi)
    nt.links.new(src, r.inputs["Value"])
    return r


def _ramp(nt, name, src, stops):
    r = _node(nt, name, "ShaderNodeValToRGB")
    for e, (pos, col) in zip(r.color_ramp.elements, stops):
        e.position, e.color = pos, (*col, 1)
    nt.links.new(src, r.inputs["Fac"])
    return r


def _finish(m, bump=None, height=0.0):
    """Rounded edges, with an optional fine bump (height in m) under them."""
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    bv = _node(nt, "edge", "ShaderNodeBevel", Radius=BEVEL)
    bv.samples = 6
    if bump is None:
        nt.links.new(bv.outputs["Normal"], b.inputs["Normal"])
        return
    bp = _node(nt, "bump", "ShaderNodeBump", Strength=1.0, Distance=height)
    nt.links.new(bump, bp.inputs["Height"])
    nt.links.new(bv.outputs["Normal"], bp.inputs["Normal"])
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])


def _mat(name, color, metallic=0.0, rough=0.5, transmission=0.0, ior=1.45, spec=0.5, finish=""):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        if n.type not in ("BSDF_PRINCIPLED", "OUTPUT_MATERIAL"):
            nt.nodes.remove(n)
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1.0)
    b.inputs["Metallic"].default_value = metallic
    b.inputs["Roughness"].default_value = rough
    b.inputs["Transmission Weight"].default_value = transmission
    b.inputs["IOR"].default_value = ior
    b.inputs["Anisotropic"].default_value = 0.0
    b.inputs["Specular IOR Level"].default_value = spec
    if finish == "brushed":  # fine lines along object X
        g = _grain(nt, "lines", (8.0, 2200.0, 2200.0), 1.0, 3.0)
        nt.links.new(_range(nt, "rough", g.outputs["Fac"], rough - 0.04, rough + 0.07).outputs["Result"], b.inputs["Roughness"])
        _finish(m, g.outputs["Fac"], 0.000003)
    elif finish == "milled":  # faint cutter rows 6 mm apart plus fine lines
        g = _grain(nt, "lines", (40.0, 2600.0, 2600.0), 1.0, 2.0)
        tc = nt.nodes["coord"]
        w = _node(nt, "rows", "ShaderNodeTexWave", Scale=0.314 / 0.006, Distortion=0.0)
        w.bands_direction = "Y"
        nt.links.new(tc.outputs["Object"], w.inputs["Vector"])
        mx = _node(nt, "mix", "ShaderNodeMath")
        mx.operation = "MULTIPLY_ADD"
        mx.inputs[1].default_value = 0.12
        nt.links.new(w.outputs["Fac"], mx.inputs[0])
        nt.links.new(g.outputs["Fac"], mx.inputs[2])
        nt.links.new(_range(nt, "rough", mx.outputs["Value"], rough - 0.03, rough + 0.06).outputs["Result"], b.inputs["Roughness"])
        _finish(m, g.outputs["Fac"], 0.0000025)
    elif finish == "powder":
        _finish(m, _grain(nt, "peel", (1, 1, 1), 900.0, 1.0).outputs["Fac"], 0.00004)
    elif finish == "none":
        pass
    else:
        _finish(m)
    return m


def _granite():
    m = _mat("R_EG_granite", (0.03, 0.03, 0.032), rough=0.55)
    nt = m.node_tree
    g = _grain(nt, "speckle", (1, 1, 1), 350.0, 3.0)
    r = _ramp(nt, "chips", g.outputs["Fac"], [(0.52, (0.022, 0.022, 0.024)), (0.64, (0.16, 0.155, 0.15))])
    nt.links.new(r.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
    return m


PLY_SHEETS = (12.0, 18.0, 36.0)  # mm: T06, T05 and the bench top of 2 x T05
PLY_CORE = 3.2  # mm, core veneer. Guess: B&Q gives 3.2 for another 18 mm hardwood ply; T05/T06 pages are blocked


def _ply_attributes(o) -> dict:
    """Sort the plywood faces of one mesh into veneer faces and cut edges (a coplanar patch that is
    exactly one sheet thick along an axis) and store per corner:
    ply_edge = (1 on a cut edge, depth into the sheet in mm, sheet thickness in mm)
    ply_face = (m along the face grain, m across it, number of the patch).
    The drain pipe is in the same body and colour as the bench: it gets its own black plastic slot."""
    me, w = o.data, np.array(o.matrix_world)
    co = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get("co", co)
    co = (co.reshape(-1, 3) @ w[:3, :3].T + w[:3, 3]) * 1000.0
    _, weld = np.unique(np.round(co * 20).astype(np.int64), axis=0, return_inverse=True)
    weld = weld.ravel()
    par = {}

    def root(a):
        par.setdefault(a, a)
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a

    polys, key = [], {}
    for p in me.polygons:
        m = o.material_slots[p.material_index].material
        if m is None or m.name != "R_plywood":
            continue
        a, b, c = (co[v] for v in p.vertices[:3])
        n = np.cross(b - a, c - a)
        n = n / max(np.linalg.norm(n), 1e-12)
        key[p.index] = (*np.round(n, 2).tolist(), round(float(n @ a), 1))
        polys.append(p)
        r = root((key[p.index], weld[p.vertices[0]]))
        for v in p.vertices[1:]:
            par[root((key[p.index], weld[v]))] = r
    patches = {}
    for p in polys:
        patches.setdefault(root((key[p.index], weld[p.vertices[0]])), []).append(p)
    edge = np.zeros((len(me.loops), 3), np.float32)
    face = np.zeros((len(me.loops), 3), np.float32)
    count = {"edges": 0, "faces": 0, "pipe": 0}
    for i, (k, ps) in enumerate(patches.items()):
        loops = [l for p in ps for l in p.loop_indices]
        pts = co[[me.loops[l].vertex_index for l in loops]]
        lo, ext = pts.min(0), np.ptp(pts, 0)
        if np.hypot(pts[:, 0] - 0.0, pts[:, 1] - 660.0).max() < 25.5:  # drain drop, dia 50 at (0, 660)
            if "R_PETG_black" not in [s.material.name for s in o.material_slots if s.material]:
                me.materials.append(bpy.data.materials["R_PETG_black"])
            for p in ps:
                p.material_index = [s.material.name for s in o.material_slots].index("R_PETG_black")
            count["pipe"] += len(ps)
            continue
        ax = next((j for j in (2, 0, 1) if min(abs(ext[j] - t) for t in PLY_SHEETS) < 0.3), None)
        nz = int(np.argmax(np.abs(k[0][:3])))
        # 1220 x 1000 tops come across the 2440 sheet: grain along Y. Upright panels: grain up.
        g = {2: 1, 0: 2, 1: 2}[nz] if ax is None else next(j for j in (0, 1, 2) if j != ax and j != nz)
        x = next(j for j in (0, 1, 2) if j != g and j != nz)
        face[loops] = np.column_stack([pts[:, g] / 1000, pts[:, x] / 1000, np.full(len(loops), i * 3.7)])
        if ax is None:
            count["faces"] += 1
        else:
            count["edges"] += 1
            edge[loops] = np.column_stack([np.ones(len(loops)), pts[:, ax] - lo[ax],
                                           np.full(len(loops), min(round(ext[ax]), 18))])
    for name, data in (("ply_edge", edge), ("ply_face", face)):
        at = me.attributes.get(name) or me.attributes.new(name, "FLOAT_VECTOR", "CORNER")
        at.data.foreach_set("vector", data.ravel())
    me.update()
    return count


def _plies(sheet):
    """Constant colour-ramp stops (0..1 through one sheet): thin face veneers, 3.2 mm cores, glue lines."""
    n = int(sheet // PLY_CORE) if sheet // PLY_CORE % 2 else int(sheet // PLY_CORE) - 1
    cuts = [0.0] + [(sheet - n * PLY_CORE) / 2 + i * PLY_CORE for i in range(n + 1)]
    long_, end = [(0.50, 0.335, 0.215), (0.47, 0.305, 0.19)], [(0.335, 0.205, 0.125), (0.365, 0.23, 0.14)]
    stops = []
    for i, c in enumerate(cuts):
        stops += [(c / sheet, (0.10, 0.055, 0.03)), ((c + 0.14) / sheet, (end if i % 2 else long_)[i // 2 % 2])]
    return stops[1:]


def _plywood():
    """B&Q hardwood plywood BB/CC (T05 18 mm, T06 12 mm) under clear gloss varnish (T13). Rotary-cut
    face veneer: broad, wandering, low-contrast figure. Plies only on cut edges (_ply_attributes).
    Colour and ply count are a guess: B&Q refuses curl (503)."""
    m = _mat("R_plywood", (0.47, 0.31, 0.19), rough=0.42)
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Coat Weight"].default_value = 1.0
    b.inputs["Coat Roughness"].default_value = 0.09

    def math_(name, op, x, y=None, z=None):
        n = _node(nt, name, "ShaderNodeMath")
        n.operation = op
        for i, v in enumerate((x, y, z)):
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            elif v is not None:
                nt.links.new(v, n.inputs[i])
        return n.outputs["Value"]

    def mix(name, fac, c1, c2, blend="MIX"):
        n = _node(nt, name, "ShaderNodeMixRGB")
        n.blend_type = blend
        for v, i in zip((fac, c1, c2), ("Fac", "Color1", "Color2")):
            if isinstance(v, float):
                n.inputs[i].default_value = v
            elif isinstance(v, tuple):
                n.inputs[i].default_value = (*v, 1)
            else:
                nt.links.new(v, n.inputs[i])
        return n.outputs["Color"]

    def noise(name, vec, stretch, detail, distortion=0.0, rough=0.5):
        mp = _node(nt, name + "_map", "ShaderNodeMapping", Scale=stretch)
        nt.links.new(vec, mp.inputs["Vector"])
        n = _node(nt, name, "ShaderNodeTexNoise", Scale=1.0, Detail=detail, Distortion=distortion, Roughness=rough)
        nt.links.new(mp.outputs["Vector"], n.inputs["Vector"])
        return n.outputs["Fac"]

    fa, ea = _node(nt, "face", "ShaderNodeAttribute"), _node(nt, "edge_attr", "ShaderNodeAttribute")
    fa.attribute_name, ea.attribute_name = "ply_face", "ply_edge"
    f = fa.outputs["Vector"]
    sep = _node(nt, "e", "ShaderNodeSeparateXYZ")
    nt.links.new(ea.outputs["Vector"], sep.inputs["Vector"])

    # veneer: growth rings cut nearly along themselves = contour lines of a slow height field
    field = noise("field", f, (0.9, 4.2, 1.0), 2.5, 0.35, 0.42)
    rings = math_("rings", "SINE", math_("rings_x", "MULTIPLY", field, 95.0))
    fade = noise("fade", f, (1.3, 5.0, 1.7), 2.0)  # the figure comes and goes
    figure = math_("figure", "MULTIPLY", rings, math_("fade_x", "SUBTRACT", fade, 0.18))
    tone = math_("tone", "MULTIPLY_ADD", noise("broad", f, (0.5, 2.6, 2.3), 3.0, 0.6), 0.9, 0.05)
    col = _ramp(nt, "c_face", math_("tone2", "MULTIPLY_ADD", figure, 0.21, tone),
                [(0.28, (0.385, 0.235, 0.14)), (0.74, (0.545, 0.37, 0.235))]).outputs["Color"]
    pores = noise("pores", f, (55.0, 1500.0, 1.0), 2.0)
    dark = _range(nt, "pore_dark", pores, 0.80, 1.06).outputs["Result"]
    grey = _node(nt, "pore_rgb", "ShaderNodeCombineColor")
    for i in range(3):
        nt.links.new(dark, grey.inputs[i])
    veneer = mix("veneer", 1.0, col, grey.outputs["Color"], "MULTIPLY")

    # cut edges: the two layers of the top repeat every 18 mm
    depth = {}
    for t in (12.0, 18.0):
        frac = math_("frac%d" % t, "FRACT", math_("in%d" % t, "DIVIDE", sep.outputs["Y"], t))
        r = _node(nt, "plies%d" % t, "ShaderNodeValToRGB")
        r.color_ramp.interpolation = "CONSTANT"
        el = r.color_ramp.elements
        while len(el) > 1:
            el.remove(el[-1])
        stops = _plies(t)
        el[0].position, el[0].color = 0.0, (*stops[0][1], 1)
        for pos, c in stops[1:]:
            el.new(pos).color = (*c, 1)
        nt.links.new(frac, r.inputs["Fac"])
        depth[t] = r.outputs["Color"]
    stack = mix("by_sheet", math_("is18", "GREATER_THAN", sep.outputs["Z"], 15.0), depth[12.0], depth[18.0])
    cv = _node(nt, "edge_vec", "ShaderNodeCombineXYZ")
    fs = _node(nt, "fs", "ShaderNodeSeparateXYZ")
    nt.links.new(f, fs.inputs["Vector"])
    nt.links.new(fs.outputs["X"], cv.inputs["X"])
    nt.links.new(sep.outputs["Y"], cv.inputs["Y"])
    sawn = _range(nt, "sawn", noise("saw", cv.outputs["Vector"], (90.0, 1.1, 1.0), 3.0), 0.80, 1.14).outputs["Result"]
    sgrey = _node(nt, "saw_rgb", "ShaderNodeCombineColor")
    for i in range(3):
        nt.links.new(sawn, sgrey.inputs[i])
    edge = mix("edge_col", 1.0, stack, sgrey.outputs["Color"], "MULTIPLY")
    nt.links.new(mix("face_or_edge", sep.outputs["X"], veneer, edge), b.inputs["Base Color"])
    _finish(m, pores, 0.000012)
    return m


def materials() -> dict:
    return {
        "pc_clear": _mat("R_PC_clear", (0.93, 0.96, 0.98), rough=0.01, transmission=1.0, ior=1.585, finish="none"),
        "granite": _granite(),
        "petg_black": _mat("R_PETG_black", (0.02, 0.02, 0.02), rough=0.45),
        "rubber": _mat("R_rubber", (0.015, 0.015, 0.015), rough=0.7),
        "black_oxide": _mat("R_black_oxide", (0.025, 0.025, 0.027), metallic=0.6, rough=0.38),
        "stainless": _mat("R_stainless", (0.50, 0.49, 0.48), metallic=1.0, rough=0.30, finish="brushed"),
        "alu": _mat("R_alu_machined", (0.66, 0.67, 0.68), metallic=1.0, rough=0.30, finish="milled"),
        "paint_7016": _mat("R_paint_RAL7016", (0.039, 0.048, 0.054), rough=0.45, spec=0.35, finish="powder"),
        "screen": _mat("R_screen", (0.005, 0.006, 0.008), rough=0.08),
        "plywood": _plywood(),
        "steel": _mat("R_steel", (0.48, 0.48, 0.49), metallic=1.0, rough=0.30, finish="brushed"),
        "steel_bright": _mat("R_steel_bright", (0.62, 0.63, 0.64), metallic=1.0, rough=0.24, finish="brushed"),
        "ground": _mat("R_ground_steel", (0.56, 0.56, 0.57), metallic=1.0, rough=0.16),
        "acp_white": _mat("R_ACP_white", (0.72, 0.73, 0.74), rough=0.38),
    }


def _source_material(m) -> None:
    """Colours kept from the CAD. glTF gives every one metallic 1: dark or strongly coloured
    ones are paint or plastic, except the brass grease fittings (mat_2)."""
    b = m.node_tree.nodes.get("Principled BSDF")
    if b is None:
        return
    c = b.inputs["Base Color"].default_value[:3]
    plastic = m.name != "mat_2" and (max(c) < 0.25 or max(c) - min(c) > 0.2 or m.name in ("mat_36", "mat_37"))
    b.inputs["Metallic"].default_value = 0.0 if plastic else 1.0
    b.inputs["Roughness"].default_value = 0.42 if plastic else 0.3
    if plastic and max(c) < 0.015:  # CAD pure black: real black laminate/plastic is about 2 %
        b.inputs["Base Color"].default_value = (0.018, 0.018, 0.019, 1)
    _finish(m)


FASTENER = re.compile(r"\bM\d+x\d+|SHCS|Fasteners|Washer|Grub Screw", re.I)
# (test on object name + parent names, only these source materials or None = all, target key)
RULES = [
    (lambda n: "French PC" in n, {"mat_16"}, "pc_clear"),
    (lambda n: "HMI Console" in n, {"mat_13"}, "screen"),
    (lambda n: "HMI Console" in n, {"mat_0"}, "acp_white"),  # flat panels round the HMI (D-407)
    (lambda n: "EG Base" in n, None, "granite"),
    (lambda n: any(k in n for k in ("PETG", "Stepped Mounts", "Modular ISO20 Fork")), None, "petg_black"),
    (lambda n: any(k in n for k in ("Ballscrew |", "HGR20", "HGR15", "ISO20-ER16 Holder")) and "SHCS" not in n
        and "Fasteners" not in n, {"mat_0", "mat_9", "mat_17"}, "ground"),
    (lambda n: "Curtain" in n, None, "rubber"),
    (lambda n: bool(FASTENER.search(n)), {"mat_0"}, "black_oxide"),
    (lambda n: any(k in n for k in ("304SS", "Way Covers", "Bent Rack", "Belt Plates")), {"mat_0"}, "stainless"),
    (lambda n: any(k in n for k in ("6061", "Fixture Plate (450", "Alu", "Riser")), {"mat_0", "mat_1"}, "alu"),
    (lambda n: any(k in n for k in ("PrintNC Structure", "Steel Bottom Plate", "YFrame", "XGantry")), {"mat_0"}, "paint_7016"),
    (lambda n: "Keyboard Tray (D-408)" in n, {"mat_0"}, "steel_bright"),  # the tray's ball-bearing slides
    (lambda n: "V6 Bench" in n, {"mat_0"}, "plywood"),
]
BY_MATERIAL = {"mat_0": "steel", "mat_16": "acp_white", "mat_1": "steel_bright"}


def _chain(o):
    names = []
    while o is not None:
        names.append(o.name)
        o = o.parent
    return " | ".join(names)


def assign_materials() -> dict:
    mats = materials()
    counts, unmatched, ply = {}, 0, {}
    for o in list(bpy.data.collections[COLL].all_objects):
        if o.type != "MESH":
            continue
        chain = _chain(o)
        for slot in o.material_slots:
            src = slot.material.get("src", slot.material.name) if slot.material else None
            tgt = None
            for test, only, key in RULES:
                if (only is None or src in only) and test(chain):
                    tgt = key
                    break
            if tgt is None:
                tgt = BY_MATERIAL.get(src)
            if tgt is None:
                if slot.material and not slot.material.name.startswith("R_"):
                    _source_material(slot.material)
                unmatched += 1
                continue
            m = mats[tgt]
            if slot.link != "OBJECT":
                slot.link = "OBJECT"
            slot.material = m
            counts[tgt] = counts.get(tgt, 0) + 1
        if "V6 Bench" in chain and any(s.material and s.material.name == "R_plywood" for s in o.material_slots):
            ply[o.name] = _ply_attributes(o)
    return {"assigned": counts, "kept_source_colour": unmatched, "ply": ply}


def _remember_sources():
    for o in list(bpy.data.collections[COLL].all_objects):
        if o.type == "MESH" and "src_mats" not in o:
            o["src_mats"] = [s.material.name if s.material else "" for s in o.material_slots]


def _restore_sources():
    for o in list(bpy.data.collections[COLL].all_objects):
        if o.type == "MESH" and "src_mats" in o:
            for slot, n in zip(o.material_slots, o["src_mats"]):
                slot.link = "OBJECT"
                slot.material = bpy.data.materials.get(n)
                if slot.material:
                    slot.material["src"] = n


# ---------- lights, floor, world ----------
BACKDROP = (0.0075, 0.008, 0.009)  # what the camera sees behind the machine (linear)
HDRI = "studio.exr"  # bundled with Blender (datafiles/studiolights/world), CC0


def _world():
    """Bundled HDRI lights and reflects; the camera (also through the clear doors) sees BACKDROP."""
    w = bpy.context.scene.world or bpy.data.worlds.new("World")
    bpy.context.scene.world = w
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    path = next(sl.path for sl in bpy.context.preferences.studio_lights if sl.type == "WORLD" and sl.name == HDRI)
    tc = _node(nt, "coord", "ShaderNodeTexCoord")
    mp = _node(nt, "rot", "ShaderNodeMapping", Rotation=(0, 0, math.radians(110)))
    env = _node(nt, "hdri", "ShaderNodeTexEnvironment")
    env.image = bpy.data.images.load(path, check_existing=True)
    lit = _node(nt, "lit", "ShaderNodeBackground", Strength=0.16)
    dark = _node(nt, "dark", "ShaderNodeBackground", Color=(*BACKDROP, 1), Strength=1.0)
    lp = _node(nt, "path", "ShaderNodeLightPath")
    mx = _node(nt, "max", "ShaderNodeMath")
    mx.operation = "MAXIMUM"
    mix = _node(nt, "mix", "ShaderNodeMixShader")
    out = _node(nt, "out", "ShaderNodeOutputWorld")
    nt.links.new(tc.outputs["Generated"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], env.inputs["Vector"])
    nt.links.new(env.outputs["Color"], lit.inputs["Color"])
    nt.links.new(lp.outputs["Is Camera Ray"], mx.inputs[0])
    nt.links.new(lp.outputs["Is Transmission Ray"], mx.inputs[1])
    nt.links.new(mx.outputs["Value"], mix.inputs["Fac"])
    nt.links.new(lit.outputs["Background"], mix.inputs[1])
    nt.links.new(dark.outputs["Background"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])


def _floor_material():
    """Dark satin concrete that fades to the backdrop with distance, so there is no horizon line."""
    m = _mat("R_floor", (0.022, 0.023, 0.025), rough=0.42, finish="none")
    nt = m.node_tree
    g = _grain(nt, "patch", (1, 1, 1), 3.0, 6.0)
    b = nt.nodes["Principled BSDF"]
    nt.links.new(_range(nt, "rough", g.outputs["Fac"], 0.34, 0.50).outputs["Result"], b.inputs["Roughness"])
    ln = _node(nt, "dist", "ShaderNodeVectorMath")
    ln.operation = "LENGTH"
    nt.links.new(nt.nodes["coord"].outputs["Object"], ln.inputs[0])
    fade = _node(nt, "fade", "ShaderNodeMapRange", From_Min=1.2, From_Max=4.5)
    fade.interpolation_type = "SMOOTHERSTEP"
    nt.links.new(ln.outputs["Value"], fade.inputs["Value"])
    em = _node(nt, "far", "ShaderNodeEmission", Color=(*BACKDROP, 1), Strength=1.0)
    mix = _node(nt, "mix", "ShaderNodeMixShader")
    nt.links.new(fade.outputs["Result"], mix.inputs["Fac"])
    nt.links.new(b.outputs["BSDF"], mix.inputs[1])
    nt.links.new(em.outputs["Emission"], mix.inputs[2])
    out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    return m


LIGHTS = [
    # name, location, look-at, W, size x, size y, colour. Big soft box from the left, thin rims behind.
    ("R_key", (-3.2, -1.6, 1.7), (0.1, 0.2, 0.1), 160, 2.6, 2.6, (1.0, 0.95, 0.88)),
    ("R_fill", (3.2, -2.6, 0.9), (0.2, 0.2, 0.1), 45, 2.5, 2.5, (0.86, 0.93, 1.0)),
    ("R_rim", (2.4, 2.8, 2.0), (0.2, 0.4, 0.2), 130, 0.5, 2.4, (0.92, 0.96, 1.0)),
    ("R_top", (-0.6, 1.6, 2.9), (0.15, 0.3, 0.3), 55, 2.4, 0.8, (1.0, 1.0, 1.0)),
    # stands in for the N03 LED bar on the roof cross-brace (D-404): light only, no drawn part
    ("R_led_bar", (0.0, 0.25, 0.83), (0.0, 0.2, 0.0), 5, 0.5, 0.03, (1.0, 0.98, 0.95)),
]


def add_lights() -> None:
    _world()
    lc = bpy.data.collections.get("R_lights") or bpy.data.collections.new("R_lights")
    if lc.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(lc)
    for name, loc, at, energy, sx, sy, col in LIGHTS:
        o = bpy.data.objects.get(name)
        if o is None:
            o = bpy.data.objects.new(name, bpy.data.lights.new(name, "AREA"))
            lc.objects.link(o)
        o.data.shape = "RECTANGLE"
        o.data.energy, o.data.size, o.data.size_y, o.data.color = energy, sx, sy, col
        o.location = loc
        o.rotation_euler = (mathutils.Vector(at) - o.location).to_track_quat("-Z", "Y").to_euler()
        o.visible_camera = False
        o.visible_transmission = False
        o.visible_glossy = name != "R_led_bar"  # no glare line on the doors
    fl = bpy.data.objects.get("R_floor")
    if fl is None:
        me = bpy.data.meshes.new("R_floor")
        s = 15.0
        me.from_pydata([(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], [], [(0, 1, 2, 3)])
        fl = bpy.data.objects.new("R_floor", me)
        lc.objects.link(fl)
        fl.data.materials.append(None)
    fl.data.materials[0] = _floor_material()
    fl.location = (0.19, 0.33, FLOOR_Z)


# ---------- views ----------
def _bbox_points(objs):
    pts = []
    for o in objs:
        if o.type == "MESH" and not o.hide_render:
            pts += [o.matrix_world @ mathutils.Vector(c) for c in o.bound_box]
    return pts


def _fit_points(fit):
    if isinstance(fit, str):
        return _bbox_points(_group(fit))
    x0, y0, z0, x1, y1, z1 = fit
    return [mathutils.Vector((x, y, z)) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]


def _group(name):
    allm = [o for o in list(bpy.data.collections[COLL].all_objects) if o.type == "MESH"]
    if name == "all":
        return allm
    if name == "machine":
        return [o for o in allm if "V6 Enclosure & HMI" not in _chain(o) and "V6 Bench" not in _chain(o)
                and "Pneumatic Panel" not in _chain(o) and "Backplate" not in _chain(o)
                and "Bulkhead" not in _chain(o)]
    raise KeyError(name)


def set_doors(open_: bool) -> None:
    for name, (hx, hy, ang) in DOORS.items():
        o = bpy.data.objects[name]
        if "closed_matrix" not in o:
            o["closed_matrix"] = [v for row in o.matrix_world for v in row]
        closed = mathutils.Matrix([o["closed_matrix"][i * 4:i * 4 + 4] for i in range(4)])
        if open_:
            h = mathutils.Matrix.Translation((hx, hy, 0))
            o.matrix_world = h @ mathutils.Matrix.Rotation(math.radians(ang), 4, "Z") @ h.inverted() @ closed
        else:
            o.matrix_world = closed


def rack_parts() -> list:
    return [o for o in list(bpy.data.collections[COLL].all_objects) if o.type == "MESH"
            and ("ATC Moving Carriage" in _chain(o) or o.name.startswith(RACK_FASTENERS))]


def set_rack(dy: float) -> None:
    """Slide the ATC rack (m, negative = out). 0 is the modelled, parked pose."""
    for o in rack_parts():
        if "rack_y" not in o:
            o["rack_y"] = o.location.y
        o.location.y = o["rack_y"] + dy


def set_view(view: str) -> None:
    """Pose, doors, rack, picture size and visibility for one view; makes its camera active."""
    v, sc = (VIEWS | EXTRA_VIEWS)[view], bpy.context.scene
    sc.frame_set(v["frame"])
    sc.render.resolution_x, sc.render.resolution_y = v["res"]
    set_doors(v.get("doors", False))
    set_rack(v.get("rack", 0.0))
    for o in list(bpy.data.collections[COLL].all_objects):
        ch = _chain(o)
        hide = v.get("bare", False) and any(k in ch for k in ("V6 Enclosure & HMI", "Pneumatic Panel", "Backplate", "Bulkhead"))
        # the soft curtain is pushed aside by the rack; a rigid one would be cut by the tools
        hide = hide or ((v.get("no_curtain") or v.get("rack", 0.0) != 0.0) and "Curtain" in o.name)
        # the holder that comes with the spindle STEP; the clips put a rack holder there instead
        hide = hide or (v.get("no_own_tool", False) and o.name.endswith(" iso  10"))
        o.hide_render = hide
        o.hide_viewport = hide
    bpy.data.objects["R_led_bar"].hide_render = v.get("bare", False)
    sc.render.use_motion_blur = v.get("blur", False)
    bpy.context.view_layer.update()
    sc.camera = bpy.data.objects["CAM_" + view]


def add_cameras(names=None) -> list:
    sc = bpy.context.scene
    cc = bpy.data.collections.get("R_cameras") or bpy.data.collections.new("R_cameras")
    if cc.name not in sc.collection.children:
        sc.collection.children.link(cc)
    for o in list(cc.objects):  # cameras of views that no longer exist
        if o.name[4:] not in VIEWS | EXTRA_VIEWS:
            bpy.data.objects.remove(o)
    done = []
    for view in names or VIEWS | EXTRA_VIEWS:
        v, name = (VIEWS | EXTRA_VIEWS)[view], "CAM_" + view
        cam = bpy.data.objects.get(name)
        if cam is None:
            cam = bpy.data.objects.new(name, bpy.data.cameras.new(name))
            cc.objects.link(cam)
        cam.animation_data_clear()
        cam.data.animation_data_clear()
        set_view(view)
        cam.data.lens = v["lens"]
        cam.data.clip_start, cam.data.clip_end = 0.01, 100.0
        dvec = mathutils.Vector(v["dir"]).normalized()
        cam.rotation_euler = (-dvec).to_track_quat("-Z", "Y").to_euler()
        bpy.context.view_layer.update()
        pts = _fit_points(v["fit"])
        loc, _scale = cam.camera_fit_coords(bpy.context.evaluated_depsgraph_get(), [c for p in pts for c in p])
        centre = sum(pts, mathutils.Vector()) / len(pts)
        cam.location = centre + (mathutils.Vector(loc) - centre) * v["margin"]
        cam.data.dof.use_dof = True
        cam.data.dof.aperture_fstop = v["fstop"]
        cam.data.dof.focus_distance = (cam.location - mathutils.Vector(v["focus"])).dot(dvec)
        done.append(name)
    set_view("hero_low")
    return done


GLB = r"D:/Repos/Type_0_CNC/cad/v6/render/Type_0_v6.glb"


def import_model() -> int:
    """Import the glb into collection COLL (once). Removes the factory cube/light/camera."""
    if COLL in bpy.data.collections and len(bpy.data.collections[COLL].all_objects):
        return 0
    for n in ("Cube", "Light", "Camera"):
        o = bpy.data.objects.get(n)
        if o is not None:
            bpy.data.objects.remove(o)
    coll = bpy.data.collections.get(COLL) or bpy.data.collections.new(COLL)
    if coll.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(coll)
    bpy.context.view_layer.active_layer_collection = bpy.context.view_layer.layer_collection.children[COLL]
    bpy.ops.import_scene.gltf(filepath=GLB, merge_vertices=False)
    return len(coll.all_objects)


def run() -> dict:
    imported = import_model()
    _remember_sources()
    _restore_sources()
    cyc = setup_cycles()
    mats = assign_materials()
    add_lights()
    cams = add_cameras()
    sc = bpy.context.scene
    areas = [sp.shading.type for scr in bpy.data.screens for a in scr.areas if a.type == "VIEW_3D"
             for sp in a.spaces if sp.type == "VIEW_3D"]
    check = {
        "engine": sc.render.engine == "CYCLES",
        "gpu": sc.cycles.device == "GPU",
        "preview_denoising": sc.cycles.use_preview_denoising is True,
        "dlss": sc.cycles.preview_denoiser == pick_dlss(),
        "viewports_rendered": bool(areas) and all(t == "RENDERED" for t in areas),
        "cameras": len(cams) == len(VIEWS | EXTRA_VIEWS),
    }
    return {"ok": all(check.values()), "imported": imported, "check": check, "cycles": cyc, "materials": mats, "cameras": cams}
