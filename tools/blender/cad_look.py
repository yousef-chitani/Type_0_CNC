"""Draw a CAD export in Blender the way Fusion's viewport shows it: flat shading, black edges, dark blue background.

    blender -b --factory-startup -P tools/blender/cad_look.py -- build <model.glb> <out.blend> [skip,these,parts]
    blender -b <out.blend> -P tools/blender/cad_look.py -- dress new|old    (once: puts Fusion's appearances back)
    blender -b <out.blend> -P tools/blender/cad_look.py -- still <out.png> <azimuth> <elevation> <x,y,z mm> <width mm>

The .glb comes from tools/step_to_gltf.py, which keeps every CAD face apart, so the open edges of the mesh are the
CAD edges. They become thin tubes whose radius follows the zoom, so lines keep one width on screen."""
import math
import sys

import bpy
import numpy as np
from mathutils import Euler, Vector

BG = (0.0273, 0.0331, 0.0497)  # Fusion's dark theme, linear (sRGB 46, 51, 64)
LINE_PX, W, H = 1.7, 1080, 1350


def shade(m, rgb, alpha=1.0, wood=False):
    """Light that does not depend on lamps: brightness from the face's direction only."""
    m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    n.clear()
    out, em = n.new("ShaderNodeOutputMaterial"), n.new("ShaderNodeEmission")
    geo, dot = n.new("ShaderNodeNewGeometry"), n.new("ShaderNodeVectorMath")
    dot.operation, dot.inputs[1].default_value = "DOT_PRODUCT", Vector((-0.35, -0.55, 0.76)).normalized()
    l.new(geo.outputs["Normal"], dot.inputs[0])
    ramp = n.new("ShaderNodeMapRange")
    ramp.inputs["From Min"].default_value, ramp.inputs["To Min"].default_value, ramp.inputs["To Max"].default_value = -1, 0.42, 1.0
    l.new(dot.outputs["Value"], ramp.inputs["Value"])
    mul = n.new("ShaderNodeVectorMath")
    mul.operation, mul.inputs[0].default_value = "SCALE", rgb
    l.new(ramp.outputs["Result"], mul.inputs["Scale"])
    l.new(mul.outputs[0], em.inputs["Color"])
    if alpha < 1:
        tr, mix = n.new("ShaderNodeBsdfTransparent"), n.new("ShaderNodeMixShader")
        mix.inputs[0].default_value = alpha
        l.new(tr.outputs[0], mix.inputs[1]), l.new(em.outputs[0], mix.inputs[2]), l.new(mix.outputs[0], out.inputs[0])
        m.surface_render_method = "BLENDED"
    else:
        l.new(em.outputs[0], out.inputs[0])


def cad_edges(o):
    """Open edges of the mesh in world space, each once: (n, 2, 3)."""
    me = o.data
    le = np.empty(len(me.loops), "i4")
    me.loops.foreach_get("edge_index", le)
    ev = np.empty(len(me.edges) * 2, "i4")
    me.edges.foreach_get("vertices", ev)
    co = np.empty(len(me.vertices) * 3, "f4")
    me.vertices.foreach_get("co", co)
    mw = np.array(o.matrix_world)
    co = co.reshape(-1, 3) @ mw[:3, :3].T + mw[:3, 3]
    e = co[ev.reshape(-1, 2)[np.bincount(le, minlength=len(me.edges)) == 1]]
    k = np.round(e * 1e5).astype("i8")
    swap = (k[:, 0] > k[:, 1])[:, 0] | ((k[:, 0] == k[:, 1])[:, 0] & (k[:, 0, 1] > k[:, 1, 1]))
    k[swap] = k[swap][:, ::-1]
    _, i = np.unique(k.reshape(-1, 6), axis=0, return_index=True)
    e = e[i]
    return e[np.linalg.norm(e[:, 1] - e[:, 0], axis=1) > 1e-5]


def tubes(e):
    n = len(e)
    d = e[:, 1] - e[:, 0]
    d /= np.linalg.norm(d, axis=1)[:, None]
    a = np.where(np.abs(d[:, 2:]) < 0.9, [[0, 0, 1.0]], [[1.0, 0, 0]])
    u = np.cross(d, a)
    u /= np.linalg.norm(u, axis=1)[:, None]
    v = np.cross(d, u)
    off = np.stack([math.cos(t) * u + math.sin(t) * v for t in (0, 2.0944, 4.18879)], 1)
    base = np.stack([e[:, 0]] * 3 + [e[:, 1]] * 3, 1).reshape(-1, 3).astype("f4")
    off = np.concatenate([off, off], 1).reshape(-1, 3).astype("f4")
    q = (np.arange(n)[:, None, None] * 6 + np.array([[0, 1, 4, 3], [1, 2, 5, 4], [2, 0, 3, 5]])).reshape(-1)
    me = bpy.data.meshes.new("CAD edges")
    me.vertices.add(n * 6), me.loops.add(n * 12), me.polygons.add(n * 3)
    me.vertices.foreach_set("co", base.reshape(-1))
    me.loops.foreach_set("vertex_index", q.astype("i4"))
    me.polygons.foreach_set("loop_start", np.arange(n * 3, dtype="i4") * 4)
    me.update(calc_edges=True)
    at = me.attributes.new("off", "FLOAT_VECTOR", "POINT")
    at.data.foreach_set("vector", off.reshape(-1))
    o = bpy.data.objects.new("CAD edges", me)
    bpy.context.scene.collection.objects.link(o)
    m = bpy.data.materials.new("line")
    m.use_nodes = True
    m.node_tree.nodes.clear()
    em, out = m.node_tree.nodes.new("ShaderNodeEmission"), m.node_tree.nodes.new("ShaderNodeOutputMaterial")
    em.inputs[0].default_value = (0.002, 0.002, 0.003, 1)
    m.node_tree.links.new(em.outputs[0], out.inputs[0])
    me.materials.append(m)
    # radius on the graphics side: position + off * radius (one node group for every set of lines)
    if "line width" in bpy.data.node_groups:
        o.modifiers.new("line width", "NODES").node_group = bpy.data.node_groups["line width"]
        return o
    g = bpy.data.node_groups.new("line width", "GeometryNodeTree")
    g.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    g.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    i, z, sp, na, sc = (g.nodes.new(t) for t in ("NodeGroupInput", "NodeGroupOutput", "GeometryNodeSetPosition", "GeometryNodeInputNamedAttribute", "ShaderNodeVectorMath"))
    na.data_type, na.inputs["Name"].default_value, sc.operation = "FLOAT_VECTOR", "off", "SCALE"
    g.links.new(i.outputs[0], sp.inputs["Geometry"]), g.links.new(na.outputs["Attribute"], sc.inputs[0])
    r = g.nodes.new("ShaderNodeValue")
    r.name = "radius"
    g.links.new(r.outputs[0], sc.inputs["Scale"]), g.links.new(sc.outputs[0], sp.inputs["Offset"])
    g.links.new(sp.outputs[0], z.inputs[0])
    o.modifiers.new("line width", "NODES").node_group = g
    return o


def panel(name, lo, hi, rgb):
    """A flat panel from its corners in mm, with CAD edges: for a body that was switched off when the STEP was exported."""
    a, b = np.array(lo) / 1000, np.array(hi) / 1000
    v = [(x, y, z) for x in (a[0], b[0]) for y in (a[1], b[1]) for z in (a[2], b[2])]
    me = bpy.data.meshes.new(name)
    me.from_pydata(v, [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
    me.materials.append(flat(name, rgb))
    bpy.context.scene.collection.objects.link(bpy.data.objects.new(name, me))
    e = [(i, j) for i in range(8) for j in range(i + 1, 8) if bin(i ^ j).count("1") == 1]
    tubes(np.array([[v[i], v[j]] for i, j in e], "f4"))


def view(az, el, at_mm, width_mm):
    """Flat (orthographic) view, like Fusion's: azimuth 0 looks at the front, positive from the right."""
    sc = bpy.context.scene
    a, e, t = math.radians(az), math.radians(el), Vector(at_mm) / 1000
    d = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
    sc.camera.location, sc.camera.rotation_euler = t + d * 5, Euler((math.pi / 2 - e, 0, a))
    sc.camera.data.ortho_scale = width_mm / 1000 * H / W
    bpy.data.node_groups["line width"].nodes["radius"].outputs[0].default_value = width_mm / 1000 / W * LINE_PX / 2


GLASS = 0.07
WHITE, GREY, EXTRUSION, SCREEN = (0.62, 0.62, 0.60), (0.085, 0.085, 0.085), (0.012, 0.012, 0.013), (0.0165, 0.018, 0.068)


def wood_material():
    m = bpy.data.materials.new("pine")
    shade(m, (1, 1, 1))
    n, l = m.node_tree.nodes, m.node_tree.links
    mul = next(x for x in n if x.type == "VECT_MATH" and x.operation == "SCALE")
    uv = n.new("ShaderNodeUVMap")
    uv.uv_map = "grain"

    def mapped(sx, sy):
        k = n.new("ShaderNodeVectorMath")
        k.operation, k.inputs[1].default_value = "MULTIPLY", (sx, sy, 0)
        l.new(uv.outputs[0], k.inputs[0])
        return k.outputs[0]
    grain, knots, r1, r2 = n.new("ShaderNodeTexNoise"), n.new("ShaderNodeTexVoronoi"), n.new("ShaderNodeValToRGB"), n.new("ShaderNodeValToRGB")
    grain.inputs["Scale"].default_value = knots.inputs["Scale"].default_value = 1
    l.new(mapped(2.2, 70), grain.inputs["Vector"]), l.new(mapped(2.6, 7), knots.inputs["Vector"])
    a, b = r1.color_ramp.elements
    a.position, b.position, a.color, b.color = 0.3, 0.72, (0.40, 0.235, 0.105, 1), (0.52, 0.335, 0.165, 1)
    a, b = r2.color_ramp.elements
    a.position, b.position, a.color, b.color = 0.035, 0.085, (0.16, 0.055, 0.022, 1), (1, 1, 1, 1)
    mix = n.new("ShaderNodeVectorMath")
    mix.operation = "MULTIPLY"
    l.new(grain.outputs[0], r1.inputs[0]), l.new(knots.outputs["Distance"], r2.inputs[0])
    l.new(r1.outputs[0], mix.inputs[0]), l.new(r2.outputs[0], mix.inputs[1]), l.new(mix.outputs[0], mul.inputs[0])
    return m


def patches(o, i):
    """The mesh's faces with material i, grouped into CAD faces: (polygons, low corner, high corner) in mm."""
    me, mw = o.data, np.array(o.matrix_world)
    v = np.empty(len(me.vertices) * 3, "f4")
    me.vertices.foreach_get("co", v)
    v = (v.reshape(-1, 3) @ mw[:3, :3].T + mw[:3, 3]) * 1000
    par = {}

    def find(a):
        while par.setdefault(a, a) != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    polys = [p for p in me.polygons if p.material_index == i]
    for p in polys:
        r = find(p.vertices[0])
        for b in p.vertices[1:]:
            par[find(b)] = r
    groups = {}
    for p in polys:
        groups.setdefault(find(p.vertices[0]), []).append(p)
    for ps in groups.values():
        x = v[[w for p in ps for w in p.vertices]]
        yield ps, x.min(0), x.max(0), v


def paint(o, i, mat, when=lambda lo, hi: True, grain=False):
    o.data.materials.append(mat)
    k = len(o.data.materials) - 1
    uv = (o.data.uv_layers.get("grain") or o.data.uv_layers.new(name="grain")) if grain else None
    for j, (ps, lo, hi, v) in enumerate(patches(o, i)):
        if not when(lo, hi):
            continue
        order = np.argsort(lo - hi)  # longest side first: the way the grain runs
        for p in ps:
            p.material_index = k
            if grain:
                for q in p.loop_indices:
                    c = v[o.data.loops[q].vertex_index] / 1000
                    uv.data[q].uv = (c[order[0]] + j * 1.37, c[order[1]] + j * 0.61)


def flat(name, rgb, alpha=1.0):
    m = bpy.data.materials.new(name)
    shade(m, rgb, alpha)
    return m


def dress_new():
    """Fusion's own appearances, which a STEP file does not carry."""
    glass, grey, dark, screen = flat("glass", (0.5, 0.52, 0.52), GLASS), flat("grey", GREY), flat("extrusion", EXTRUSION), flat("screen", SCREEN)
    ob = bpy.data.objects
    slot = lambda o, n: o.material_slots.find(n)
    e = ob["Enclosure (smaller)"]
    paint(e, slot(e, "mat_7"), glass, lambda lo, hi: hi[1] < -90 and lo[0] > -330 and hi[0] < 330 and lo[2] > 90)
    paint(e, slot(e, "mat_3"), dark)
    for n in ("Bench (1035 wide)", "Doors (hide to see inside)"):
        paint(ob[n], slot(ob[n], "mat_0"), grey)
    paint(ob["Bench (1035 wide)"], slot(ob["Bench (1035 wide)"], "mat_24"), wood_material(), grain=True)
    for n in ("Console A (sloped)", "Arm 3"):
        if n in ob and slot(ob[n], "mat_25") >= 0:
            paint(ob[n], slot(ob[n], "mat_25"), screen)
    soften()


def dress_old():
    glass, grey, dark, screen, wood = flat("glass", (0.5, 0.52, 0.52), GLASS), flat("grey", GREY), flat("extrusion", EXTRUSION), flat("screen", SCREEN), wood_material()
    done = set()
    for o in [o for o in bpy.data.objects if o.type == "MESH" and not o.name.startswith("CAD edges")]:
        if o.data.name in done:
            continue
        done.add(o.data.name)
        chain, q = o.name, o.parent
        while q:
            chain, q = chain + " | " + q.name, q.parent
        for mat, new, test, grain in (("mat_16", glass, "French PC", False), ("mat_1", dark, "Vendor L", False), ("mat_0", grey, "V6 Bench", False),
                                      ("mat_19", wood, "V6 Bench", True), ("mat_13", screen, "HMI Console", False)):
            if test in chain and o.material_slots.find(mat) >= 0:
                paint(o, o.material_slots.find(mat), new, grain=grain)
    soften()


def soften():
    """White panels a little below full white, bare steel a little darker, as in the viewport."""
    for m in bpy.data.materials:
        if "cad" in m and tuple(round(x, 2) for x in m["cad"]) == (0.35, 0.35, 0.35):
            shade(m, (0.24, 0.24, 0.245))
        if "cad" in m and tuple(round(x, 2) for x in m["cad"]) in ((0.92, 0.92, 0.9), (0.91, 0.91, 0.92)):
            shade(m, WHITE)


def build(glb, out, skip=()):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    load(glb, skip)
    draw()
    bpy.ops.wm.save_as_mainfile(filepath=out)


def load(glb, skip=(), move_mm=(0, 0, 0)):
    """Add a model to the scene, without the parts whose name contains one of `skip`, moved by some mm."""
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=glb, merge_vertices=False)
    new = [o for o in bpy.data.objects if o not in before]
    for o in [o for o in new if o.parent is None]:
        o.location += Vector(move_mm) / 1000
    for o in [o for o in new if o.type == "MESH" and any(s in o.name for s in skip)]:
        bpy.data.objects.remove(o)
    bpy.context.view_layer.update()


def draw(groups=None):
    """Flat colours, CAD lines, camera and background for everything in the scene.
    groups: {empty: its objects}; each group keeps its own lines, which move with the empty."""
    sc = bpy.context.scene
    obs = [o for o in sc.objects if o.type == "MESH"]
    moving = [o for o in obs if o.name.startswith("Arm ")]  # split_arm.py: these keep their own lines, to move with them
    grouped = {o for g in (groups or {}).values() for o in g}
    e = np.concatenate([cad_edges(o) for o in obs if o not in moving and o not in grouped])
    print("edges", len(e))
    for m in bpy.data.materials:
        b = m.node_tree.nodes.get("Principled BSDF") if m.node_tree else None
        if b:
            m["cad"] = list(b.inputs["Base Color"].default_value)[:3]
            shade(m, m["cad"])
    tubes(e)
    for o in moving:
        t = tubes(cad_edges(o))
        t.name = "CAD edges " + o.name
        t.parent, t.matrix_parent_inverse = o, o.matrix_world.inverted()
    for hub, g in (groups or {}).items():
        t = tubes(np.concatenate([cad_edges(o) for o in g]))
        t.name, t.parent = "CAD edges " + hub.name, hub
    cam = bpy.data.cameras.new("cam")
    cam.type, cam.clip_end, cam.sensor_fit = "ORTHO", 20, "AUTO"
    sc.camera = bpy.data.objects.new("cam", cam)
    sc.collection.objects.link(sc.camera)
    sc.world = bpy.data.worlds.new("w")
    sc.world.use_nodes = True
    sc.world.node_tree.nodes["Background"].inputs[0].default_value = (*BG, 1)
    sc.render.engine, sc.eevee.taa_render_samples = "BLENDER_EEVEE", 16
    sc.render.resolution_x, sc.render.resolution_y, sc.render.fps = W, H, 24
    sc.view_settings.view_transform = "Standard"


if __name__ == "__main__" and "--" in sys.argv:
    a = sys.argv[sys.argv.index("--") + 1:]
    if a[0] == "build":
        build(a[1], a[2], a[3].split(",") if len(a) > 3 else ())
    if a[0] == "dress":
        dress_old() if a[1] == "old" else dress_new()
        bpy.ops.wm.save_mainfile()
    if a[0] == "still":
        view(float(a[2]), float(a[3]), [float(x) for x in a[4].split(",")], float(a[5]))
        bpy.context.scene.render.filepath = a[1]
        bpy.ops.render.render(write_still=True)
