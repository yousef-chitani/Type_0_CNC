"""Animate the Type_0_v6 axes (task 36): a short demo pass over the fixture plate.

Run inside Blender 5.3 via the MCP, after render_setup.py:

    exec(open(r"D:/Repos/Type_0_CNC/tools/blender/render_setup.py").read())
    exec(open(r"D:/Repos/Type_0_CNC/tools/blender/animate.py").read())
    result = animate()

Parts are sorted into axes by their names from Type_0_v6 (glTF node chain); Z rides on X,
X rides on Y. Offsets are in mm from the modelled pose (gantry at the rear, carriage at the
left end, Z at the top). Travel stays inside the modelled rails: Y carriages 507..676 on
rails 49..674, X carriages -320..-150 on rails -320..305, Z carriages 497..622 on rails 274..624.
"""
import bpy
import mathutils

Z_FIXED_ON_X = ("2Z 350mm ZPlate", "2Z HGR15", "M4x16 HGR15 Rails", "M6x12 Bottom Roller")
Z_KEYS = ("Zaxis Dual Carriage HGH15CA", "V6 KSS 80mm Coolant Ring", "KSS Coolant Ring Clamp")
X_KEYS = ("ZAxis Hardware", "ZAxis Fasteners", "Z Sensor Mount", "HM10 Toolhead Adapter",
          "Mod X-Roller", "XRoller Fasteners", "X HGW20CC", "X DFU1605 Nut",
          "M12_XRoller_Bottom", "X M8 NPN-NC", "XRoller Sensor Mount", "XAxis Chain Travel End",
          "M6-1.0 90 Grease Fitting (2)")  # X nut grease point
Y_KEYS = ("XGantry", "XAxis Hardware", "XAxis Printed-Milled", "V6 X Motor & HM12-60",
          "X HM12-60", "X Motor to HM12-60", "Y HGW20CC", "Y2 HGW20CC", "Y1 DFU1605 Nut",
          "Y2 DFU1605 Nut", "Mod Y-Roller", "Y M8 NPN-NC", "Y2 M8 NPN-NC", "YRoller Sensor Mount",
          "Y2Roller Sensor Mount", "XAxis Chain Fixed End", "XAxis Chain Support",
          "YAxis Cable Chain Trav")
Y_FASTENERS = ("M6x12 (5)", "M6x20 (4)")  # Y roller, under YAxisFasteners; M5x20 (9) is the fixed chain end

# (frame, X mm, Y mm, Z mm): rapid in, plunge, cut a rectangle, retract, home. 24 fps.
PATH = [
    (1, 0, 0, 0),
    (30, 330, -200, 0),
    (44, 330, -200, -170),
    (74, 130, -200, -170),
    (104, 130, -380, -170),
    (134, 330, -380, -170),
    (148, 330, -380, 0),
    (180, 0, 0, 0),
]


def _chain(o):
    names = []
    while o is not None:
        names.append(o.name)
        o = o.parent
    return " | ".join(names)


def axis_of(o):
    ch = _chain(o)
    if any(k in ch for k in Z_KEYS):
        return "X" if any(o.name.startswith(k) for k in Z_FIXED_ON_X) else "Z"
    if any(k in ch for k in X_KEYS):
        return "X"
    if any(k in ch for k in Y_KEYS):
        return "Y"
    if "YAxisFasteners" in ch and any(o.name.startswith(k) for k in Y_FASTENERS):
        return "Y"
    return None


def groups():
    g = {"X": [], "Y": [], "Z": []}
    for o in list(bpy.data.collections["Type_0_v6"].all_objects):
        if o.type != "MESH":
            continue
        a = axis_of(o)
        if a:
            g[a].append(o)
    return g


def animate(path=PATH) -> dict:
    sc = bpy.context.scene
    g = groups()
    moved = {o.name for v in g.values() for o in v}
    for v in g.values():  # a mesh under a moved mesh would move twice
        for o in v:
            p = o.parent
            while p is not None:
                if p.name in moved:
                    raise RuntimeError("%s is under moved %s" % (o.name, p.name))
                p = p.parent
    for o in list(bpy.data.collections["Type_0_v6"].all_objects):  # keys left by an older grouping
        if "base_matrix" in o and o.name not in moved:
            o.animation_data_clear()
            o.matrix_world = mathutils.Matrix([o["base_matrix"][i * 4:i * 4 + 4] for i in range(4)])
            del o["base_matrix"]
    sc.frame_start, sc.frame_end = path[0][0], path[-1][0]
    sc.render.fps = 24
    for v in g.values():
        for o in v:
            o.animation_data_clear()
            if "base_matrix" not in o:
                o["base_matrix"] = [x for row in o.matrix_world for x in row]
    for f, x, y, z in path:
        off = {"Y": (0, y, 0), "X": (x, y, 0), "Z": (x, y, z)}
        for a, objs in g.items():
            d = mathutils.Matrix.Translation(mathutils.Vector(off[a]) * 0.001)
            for o in objs:
                base = mathutils.Matrix([o["base_matrix"][i * 4:i * 4 + 4] for i in range(4)])
                o.matrix_world = d @ base
                o.keyframe_insert("location", frame=f)
    sc.frame_set(path[0][0])
    return {a: len(v) for a, v in g.items()} | {"frames": [sc.frame_start, sc.frame_end]}


def reset_pose() -> None:
    for o in list(bpy.data.collections["Type_0_v6"].all_objects):
        if "base_matrix" in o:
            o.animation_data_clear()
            o.matrix_world = mathutils.Matrix([o["base_matrix"][i * 4:i * 4 + 4] for i in range(4)])
