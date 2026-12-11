"""Blender 5.3 scene setup for renders of Type_0_v6 (task 36). Runs inside Blender via the MCP:

    exec(open(r"D:/Repos/Type_0_CNC/tools/blender/render_setup.py").read()); result = run()

Expects cad/v6/render/Type_0_v6.glb already imported into a collection "Type_0_v6"
(tools/step_to_gltf.py). Sets Cycles on the GPU (OptiX), DLSS as the rendered-viewport
denoiser (picked from the enum Blender offers, never hard-coded), OptiX denoiser for F12
finals, materials by part name (decisions D-397, D-404, D-407: only the French front doors
are clear PC; all other panels white ACP), studio lights, floor and one camera per view.
"""
import math
import re

import bpy
import mathutils

COLL = "Type_0_v6"
ROOT = "Type_0_v6"
FLOOR_Z = -0.711  # bench feet (m)
VIEWS = {
    # name: (direction from target to camera, look-at target (m), fit-to group, margin, lens mm)
    "hero_open":   ((-0.85, -1.25, 0.62), None, "all", 1.06, 50),
    "hero_closed": ((-0.85, -1.25, 0.62), None, "all", 1.06, 50),
    "rear":        ((1.0, 1.25, 0.55), None, "all", 1.06, 50),
    "machine":     ((-0.9, -1.2, 0.9), None, "machine", 1.35, 50),
    "closeup":     ((0.55, -1.0, 0.6), None, "closeup", 1.12, 50),
}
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
    sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = "PNG"
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.exposure = -0.4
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
def _mat(name, color, metallic=0.0, rough=0.5, transmission=0.0, ior=1.45, aniso=0.0, spec=0.5):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*color, 1.0)
    b.inputs["Metallic"].default_value = metallic
    b.inputs["Roughness"].default_value = rough
    b.inputs["Transmission Weight"].default_value = transmission
    b.inputs["IOR"].default_value = ior
    b.inputs["Anisotropic"].default_value = aniso
    b.inputs["Specular IOR Level"].default_value = spec
    return m


def _granite():
    m = _mat("R_EG_granite", (0.03, 0.03, 0.032), rough=0.55)
    nt = m.node_tree
    if "speckle" not in nt.nodes:
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.name = "speckle"
        n.inputs["Scale"].default_value = 900.0
        n.inputs["Detail"].default_value = 2.0
        ramp = nt.nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].position = 0.55
        ramp.color_ramp.elements[0].color = (0.02, 0.02, 0.022, 1)
        ramp.color_ramp.elements[1].position = 0.62
        ramp.color_ramp.elements[1].color = (0.12, 0.12, 0.12, 1)
        nt.links.new(n.outputs["Fac"], ramp.inputs["Fac"])
        nt.links.new(ramp.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
    return m


def materials() -> dict:
    return {
        "pc_clear": _mat("R_PC_clear", (0.95, 0.97, 1.0), rough=0.02, transmission=1.0, ior=1.585),
        "granite": _granite(),
        "petg_black": _mat("R_PETG_black", (0.02, 0.02, 0.02), rough=0.45),
        "rubber": _mat("R_rubber", (0.015, 0.015, 0.015), rough=0.8),
        "black_oxide": _mat("R_black_oxide", (0.03, 0.03, 0.03), metallic=0.9, rough=0.35),
        "stainless": _mat("R_stainless", (0.6, 0.6, 0.6), metallic=1.0, rough=0.28, aniso=0.5),
        "alu": _mat("R_alu_machined", (0.8, 0.81, 0.82), metallic=1.0, rough=0.25, aniso=0.3),
        "paint_7016": _mat("R_paint_RAL7016", (0.039, 0.048, 0.054), rough=0.55, spec=0.3),
        "screen": _mat("R_screen", (0.005, 0.006, 0.008), rough=0.08),
        "plywood": _mat("R_plywood", (0.55, 0.38, 0.22), rough=0.6),
        "steel": _mat("R_steel", (0.55, 0.55, 0.56), metallic=1.0, rough=0.3),
        "steel_bright": _mat("R_steel_bright", (0.85, 0.85, 0.86), metallic=1.0, rough=0.15),
        "acp_white": _mat("R_ACP_white", (0.85, 0.86, 0.87), rough=0.35),
    }


FASTENER = re.compile(r"\bM\d+x\d+|SHCS|Fasteners|Washer|Grub Screw", re.I)
# (test on object name + parent names, only these source materials or None = all, target key)
RULES = [
    (lambda n: "French PC" in n, {"mat_16"}, "pc_clear"),
    (lambda n: "HMI Console" in n, {"mat_13"}, "screen"),
    (lambda n: "EG Base" in n, None, "granite"),
    (lambda n: "PETG" in n, None, "petg_black"),
    (lambda n: "Curtain" in n, None, "rubber"),
    (lambda n: bool(FASTENER.search(n)), {"mat_0"}, "black_oxide"),
    (lambda n: any(k in n for k in ("304SS", "Way Covers", "Bent Rack", "Belt Plates")), {"mat_0"}, "stainless"),
    (lambda n: any(k in n for k in ("6061", "Fixture Plate (450", "Alu", "Riser")), {"mat_0"}, "alu"),
    (lambda n: any(k in n for k in ("PrintNC Structure", "Steel Bottom Plate", "YFrame", "XGantry")), {"mat_0"}, "paint_7016"),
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
    counts, unmatched = {}, 0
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
                    b = slot.material.node_tree.nodes.get("Principled BSDF")
                    if b:
                        b.inputs["Roughness"].default_value = 0.45
                unmatched += 1
                continue
            m = mats[tgt]
            if slot.link != "OBJECT":
                slot.link = "OBJECT"
            slot.material = m
            counts[tgt] = counts.get(tgt, 0) + 1
    return {"assigned": counts, "kept_source_colour": unmatched}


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
def add_lights() -> None:
    w = bpy.context.scene.world or bpy.data.worlds.new("World")
    bpy.context.scene.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (0.55, 0.58, 0.62, 1)
    bg.inputs["Strength"].default_value = 0.35
    lc = bpy.data.collections.get("R_lights") or bpy.data.collections.new("R_lights")
    if lc.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(lc)
    target = mathutils.Vector((0.19, 0.33, 0.1))
    for name, loc, energy, size, col in [
        ("R_key", (-2.6, -2.8, 3.2), 2200, 2.0, (1.0, 0.96, 0.9)),
        ("R_fill", (3.0, -2.2, 1.4), 700, 3.0, (0.9, 0.95, 1.0)),
        ("R_rim", (1.2, 3.6, 3.0), 1500, 1.5, (1.0, 1.0, 1.0)),
        ("R_top", (0.2, 0.3, 4.0), 900, 3.0, (1.0, 1.0, 1.0)),
    ]:
        o = bpy.data.objects.get(name)
        if o is None:
            o = bpy.data.objects.new(name, bpy.data.lights.new(name, "AREA"))
            lc.objects.link(o)
        o.data.energy, o.data.size, o.data.color = energy, size, col
        o.location = loc
        o.rotation_euler = (target - o.location).to_track_quat("-Z", "Y").to_euler()
    fl = bpy.data.objects.get("R_floor")
    if fl is None:
        me = bpy.data.meshes.new("R_floor")
        s = 15.0
        me.from_pydata([(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], [], [(0, 1, 2, 3)])
        fl = bpy.data.objects.new("R_floor", me)
        lc.objects.link(fl)
        fl.data.materials.append(_mat("R_floor", (0.35, 0.35, 0.36), rough=0.7))
    fl.location = (0, 0, FLOOR_Z)


# ---------- views ----------
def _bbox_points(objs):
    pts = []
    for o in objs:
        if o.type == "MESH" and not o.hide_render:
            pts += [o.matrix_world @ mathutils.Vector(c) for c in o.bound_box]
    return pts


def _group(name):
    allm = [o for o in list(bpy.data.collections[COLL].all_objects) if o.type == "MESH"]
    if name == "all":
        return allm
    if name == "machine":
        return [o for o in allm if "V6 Enclosure & HMI" not in _chain(o) and "V6 Bench" not in _chain(o)
                and "Pneumatic Panel" not in _chain(o) and "Backplate" not in _chain(o)
                and "Bulkhead" not in _chain(o)]
    if name == "closeup":
        lo, hi = mathutils.Vector((-0.33, 0.28, 0.10)), mathutils.Vector((0.33, 0.72, 0.76))
        return [o for o in allm if all(lo[i] <= v[i] <= hi[i] for v in [o.matrix_world @ mathutils.Vector(c) for c in o.bound_box] for i in range(3))]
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


def set_view(view: str) -> None:
    """Doors and visibility for one view; also makes its camera active."""
    set_doors(view in ("hero_open", "machine", "closeup"))
    hide_enc = view in ("machine", "closeup")
    for o in list(bpy.data.collections[COLL].all_objects):
        ch = _chain(o)
        hide = hide_enc and any(k in ch for k in ("V6 Enclosure & HMI", "Pneumatic Panel", "Backplate", "Bulkhead"))
        o.hide_render = hide
        o.hide_viewport = hide
    bpy.context.view_layer.update()
    bpy.context.scene.camera = bpy.data.objects["CAM_" + view]


def add_cameras(views: dict = VIEWS) -> list:
    sc = bpy.context.scene
    cc = bpy.data.collections.get("R_cameras") or bpy.data.collections.new("R_cameras")
    if cc.name not in sc.collection.children:
        sc.collection.children.link(cc)
    names = []
    for view, (d, _target, group, margin, lens) in views.items():
        name = "CAM_" + view
        cam = bpy.data.objects.get(name)
        if cam is None:
            cam = bpy.data.objects.new(name, bpy.data.cameras.new(name))
            cc.objects.link(cam)
        sc.camera = cam
        set_view(view)
        cam.data.lens = lens
        cam.data.clip_start, cam.data.clip_end = 0.01, 100.0
        dvec = mathutils.Vector(d).normalized()
        cam.rotation_euler = (-dvec).to_track_quat("-Z", "Y").to_euler()
        bpy.context.view_layer.update()
        pts = _bbox_points(_group(group))
        flat = [c for p in pts for c in p]
        loc, _scale = cam.camera_fit_coords(bpy.context.evaluated_depsgraph_get(), flat)
        centre = sum(pts, mathutils.Vector()) / len(pts)
        cam.location = centre + (mathutils.Vector(loc) - centre) * margin
        names.append(name)
    set_view("hero_open")
    return names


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
        "cameras": len(cams) == len(VIEWS),
    }
    return {"ok": all(check.values()), "imported": imported, "check": check, "cycles": cyc, "materials": mats, "cameras": cams}
