"""Animate the Type_0_v6 axes (task 36): a short demo pass over the fixture plate.

Run inside Blender 5.3 via the MCP, after render_setup.py:

    exec(open(r"D:/Repos/Type_0_CNC/tools/blender/render_setup.py").read())
    exec(open(r"D:/Repos/Type_0_CNC/tools/blender/animate.py").read())
    result = animate()

Parts are sorted into axes by their names from Type_0_v6 (glTF node chain); Z rides on X,
X rides on Y. Offsets are in mm from the modelled pose (gantry at the rear, carriage at the
left end, Z at the top). animate() is the pose source of the stills (frame 62). The clips use a rig
instead (empties plus Child Of constraints, nothing re-parented), removed again by clear_clip():

    run(); result = motion_clip()        # then render_animation("clip_motion", ...)
    run(); result = tool_change_clip()   # then render_animation("clip_tool", ...)
    animate(); run()                     # back to the stills

Travel stays inside the modelled rails: Y carriages 507..676 on
rails 49..674, X carriages -320..-150 on rails -320..305, Z carriages 497..622 on rails 274..624.
"""
import math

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
    clear_clip()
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


# ---------- clips ----------
FPS = 24
LEAD = {"X": 5.0, "Y": 5.0, "Z": 4.0}  # mm per turn, D-414
# spinning part: (empty, which carrier it rides on, axis letter, screw of this machine axis or None)
SPINS = {
    "X 1610 Ballscrew": ("X_screw", "Y", "X"), "X D30L40 8-10mm Coupler": ("X_screw", "Y", "X"),
    "Y 1610 Ballscrew": ("Y1_screw", "", "Y"), "Y2 1610 Ballscrew": ("Y2_screw", "", "Y"),
    "Z 1204 Ballscrew": ("Z_screw", "X", "Z"), "Z D25L30 8-8mm Coupler": ("Z_screw", "X", "Z"),
}
# The spindle STEP comes with its own ISO20 holder and nut (Z 381.8..413.8; the name is garbled Chinese ending in
# this). It is a tool, not the shaft: the bare nose is the housing face, NOSE_Z. The clips hide it (no_own_tool).
OWN_TOOL = " iso  10"
NOSE_Z, FORK_Z = 413.8, 213.15  # mm, modelled pose: spindle nose face; top of the rack forks
RACK_OUT = -150.0  # mm in Y; the stops are at 150.3
# mm, spindle on a racked holder: the nose 0.25 clear of the forks, so 1.2 above the flange face (Z 212.2). Flange on
# the nose, as in the spindle STEP, would put the nose 0.95 into the forks.
Z_ENGAGED = FORK_Z + 0.25 - NOSE_Z
SPIN_PER_FRAME = 2.1  # spindle turns per frame in the clip: enough for a full blur, not the real speed


def _centre(o):
    pts = [o.matrix_world @ mathutils.Vector(c) for c in o.bound_box]
    return (mathutils.Vector(map(min, zip(*pts))) + mathutils.Vector(map(max, zip(*pts)))) / 2


def clear_clip() -> None:
    """Remove the clip rig; every part is back in the modelled pose."""
    for o in list(bpy.data.collections["Type_0_v6"].all_objects):
        for c in [c for c in o.constraints if c.name == "clip"]:
            o.constraints.remove(c)
    coll = bpy.data.collections.get("R_clip")
    if coll is not None:
        for e in list(coll.objects):
            bpy.data.objects.remove(e)
        bpy.data.collections.remove(coll)
    bpy.context.view_layer.update()


def _empty(name, at=(0, 0, 0)):
    coll = bpy.data.collections.get("R_clip")
    if coll is None:
        coll = bpy.data.collections.new("R_clip")
        bpy.context.scene.collection.children.link(coll)
    e = bpy.data.objects.new("CLIP_" + name, None)
    e.empty_display_size = 0.01
    e.location = at
    e["base"] = list(at)
    coll.objects.link(e)
    return e


def _ride(o, empty, shift=(0, 0, 0)):
    """Let o follow the empty, keeping its modelled pose plus shift (m) when the empty is at its base."""
    c = o.constraints.new("CHILD_OF")
    c.name = "clip"
    c.target = empty
    c.inverse_matrix = mathutils.Matrix.Translation(mathutils.Vector(shift) - mathutils.Vector(empty["base"]))


def _rig() -> dict:
    """Empties: Y, X (on Y), Z (on X) and one per screw, plus the spindle axis (the STEP's own holder marks it)."""
    clear_clip()
    reset_pose()
    set_rack(0.0)  # from render_setup.py
    bpy.context.view_layer.update()
    e = {a: _empty(a) for a in "YXZ"}
    every = {o.name: o for o in list(bpy.data.collections["Type_0_v6"].all_objects) if o.type == "MESH"}
    spin = {every[n]: v for n, v in SPINS.items()}
    own = next(o for n, o in every.items() if n.endswith(OWN_TOOL))
    spin[own] = ("spindle", "Z", None)
    for o, (name, _on, _axis) in spin.items():
        if name not in e:
            e[name] = _empty(name, _centre(o))
        off = _centre(o) - _centre_of(e[name])
        axis = {"X": 0, "Y": 1, "Z": 2, None: 2}[_axis]
        if max(abs(off[i]) for i in range(3) if i != axis) > 0.0005:  # not round its own axis
            raise RuntimeError("%s is %s off the axis of %s" % (o.name, off, name))
        _ride(o, e[name])
        o.cycles.use_motion_blur, o.cycles.motion_steps = True, 3
    for a, objs in groups().items():
        for o in objs:
            if o not in spin:
                _ride(o, e[a])
    e["holders"] = sorted((o for n, o in every.items() if n.startswith("ISO20-ER16 Holder")),
                          key=lambda o: (round(_centre(o).y, 3), _centre(o).x))  # 0..6 = front row, -X first
    e["axis_at"] = _centre(own)
    e["spin"] = {name: (on, axis) for name, on, axis in spin.values()}
    return e


def _centre_of(empty):
    return mathutils.Vector(empty["base"])


def _bake(idb, path, index, values):
    """One linear key per frame from frame 1, written in one go (keyframe_insert takes minutes here)."""
    ad = idb.animation_data_create()
    if ad.action is None:
        ad.action = bpy.data.actions.new("CLIP_" + idb.name)
    fc = ad.action.fcurve_ensure_for_datablock(idb, path, index=index)
    fc.keyframe_points.clear()
    fc.keyframe_points.add(len(values))
    fc.keyframe_points.foreach_set("co", [v for f, y in enumerate(values, 1) for v in (f, y)])
    for k in fc.keyframe_points:
        k.interpolation = "LINEAR"
    fc.update()


def _key_offsets(empty, offs):
    """Base + offset in mm, per frame."""
    for i in range(3):
        _bake(empty, "location", i, [empty["base"][i] + o[i] * 0.001 for o in offs])


def _key_machine(e, pos, turns):
    """pos: spindle offset (x, y, z) in mm per frame. Screws turn by travel / lead (right-hand thread)."""
    ride = {"Y": [(0, p[1], 0) for p in pos], "X": [(p[0], p[1], 0) for p in pos], "Z": pos, "": [(0, 0, 0)] * len(pos)}
    for a in "YXZ":
        _key_offsets(e[a], ride[a])
    for name, (on, axis) in e["spin"].items():
        i = 2 if axis is None else "XYZ".index(axis)
        _bake(e[name], "rotation_euler", i, [2 * math.pi * (t if axis is None else -p[i] / LEAD[axis])
                                             for p, t in zip(pos, turns)])
        _key_offsets(e[name], ride[on])
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = 1, len(pos)
    sc.render.fps = FPS
    sc.render.motion_blur_shutter = 0.5


def _orbit(view, n, start, end, focus):
    """Turn the camera of a view slowly from start to end degrees round the point it was
    fitted on; focus: one point (m) per frame."""
    cam, v = bpy.data.objects["CAM_" + view], EXTRA_VIEWS[view]
    cam.animation_data_clear()
    look = cam.matrix_world.to_quaternion() @ mathutils.Vector((0, 0, -1))
    at = mathutils.Vector(v["focus"])
    pivot = cam.location + look * (at - cam.location).dot(look)
    rel, rot = cam.location - pivot, cam.matrix_world.to_quaternion()
    loc, eul, foc = [], [], []
    for f in range(1, n + 1):
        q = mathutils.Quaternion((0, 0, 1), math.radians(start + (end - start) * (f - 1) / (n - 1)))
        loc.append(pivot + q @ rel)
        eul.append((q @ rot).to_euler("XYZ", eul[-1] if eul else cam.rotation_euler))
        foc.append((focus[f - 1] - loc[-1]).dot(q @ look))
    for i in range(3):
        _bake(cam, "location", i, [v[i] for v in loc])
        _bake(cam, "rotation_euler", i, [v[i] for v in eul])
    _bake(cam.data, "dof.focus_distance", 0, foc)


def _ease(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * u * (u * (6 * u - 15) + 10)


def _move(a, b, speed, eased):
    """Points per frame from a to b (b included): a rapid with ramps, or a constant feed (mm/s)."""
    d = mathutils.Vector(b) - mathutils.Vector(a)
    n = max(1, round(d.length / speed * FPS))
    return [tuple(mathutils.Vector(a) + d * (_ease(i / n) if eased else i / n)) for i in range(1, n + 1)]


def _seat(e, holder):
    """Spindle offset (mm) at which it sits on this holder with the rack out."""
    c, s = _centre(holder), e["axis_at"]
    return mathutils.Vector(((c.x - s.x) * 1000, (c.y - s.y) * 1000 + RACK_OUT, Z_ENGAGED))


def motion_clip(rapid=190.0, plunge=50.0, feed=80.0, view="clip_motion", orbit=(-25.0, -9.0)) -> dict:
    """Rapid in, plunge, a rounded rectangle at constant feed, retract, home. Average rapid in mm/s.
    One holder of the rack sits in the spindle (its pocket is empty, under the top cover)."""
    e = _rig()
    h = e["holders"][2]
    _ride(h, e["spindle"], (mathutils.Vector((0, RACK_OUT, 0)) - _seat(e, h)) * 0.001)
    h.cycles.motion_steps = 3
    x0, x1, y0, y1, r, z = 150.0, 320.0, -370.0, -220.0, 25.0, -198.0
    loop = [(x1, (y0 + y1) / 2)]
    for cx, cy, a0 in ((x1 - r, y0 + r, 0), (x0 + r, y0 + r, -90), (x0 + r, y1 - r, -180), (x1 - r, y1 - r, -270)):
        loop += [(cx + r * math.cos(math.radians(a0 - i * 3)), cy + r * math.sin(math.radians(a0 - i * 3)))
                 for i in range(31)]
    loop.append(loop[0])
    length = [0.0]
    for a, b in zip(loop, loop[1:]):
        length.append(length[-1] + math.dist(a, b))
    n = round(length[-1] / feed * FPS)
    cut, j = [], 0
    for i in range(1, n + 1):
        s = length[-1] * i / n
        while j < len(length) - 2 and length[j + 1] < s:
            j += 1
        u = (s - length[j]) / max(length[j + 1] - length[j], 1e-9)
        cut.append((loop[j][0] + u * (loop[j + 1][0] - loop[j][0]), loop[j][1] + u * (loop[j + 1][1] - loop[j][1]), z))
    top, near = (*loop[0], 0.0), (*loop[0], z + 25)
    pos = [(0.0, 0.0, 0.0)] * 8
    pos += _move(pos[-1], top, rapid, True)
    pos += _move(top, near, rapid, True)
    pos += _move(near, (*loop[0], z), plunge, False)
    pos += cut
    pos += _move(cut[-1], top, rapid, True)
    pos += _move(top, (0.0, 0.0, 0.0), rapid, True)
    pos += [(0.0, 0.0, 0.0)] * 8
    _key_machine(e, pos, [i * SPIN_PER_FRAME for i in range(len(pos))])
    _orbit(view, len(pos), *orbit, [e["axis_at"] + mathutils.Vector(p) * 0.001 for p in pos])
    return {"frames": len(pos), "cut": [len(pos) - len(cut), len(cut)]}


def _tool_change(e, drop, take, n, start, t0=0.0, before=(), after=()) -> tuple:
    """Key one front-row change over n frames: the tool of pocket `drop` (0..6 from -X) starts in the spindle and
    goes back, pocket `take` is picked. Order and offsets: docs/tasks/36-blender-renders.md, Round 2 finish,
    step 5. start: function(seat 1) -> spindle offset; t0: s added to the change; before, after: more moves
    (absolute s). Returns both seats."""
    h1, h2 = e["holders"][drop], e["holders"][take]
    s1, s2 = _seat(e, h1), _seat(e, h2)
    for name, objs in (("rack", [o for o in rack_parts() if o not in (h1, h2)]), ("tool1", [h1]), ("tool2", [h2])):
        e[name] = _empty(name)
        for o in objs:
            _ride(o, e[name])
    start = start(s1)
    moves = [  # (from s, to s, axis, target mm); X, Y, Z are the spindle, R the rack
        (0.4, 2.0, "R", RACK_OUT),
        (1.2, 2.7, "X", s1.x), (1.2, 2.7, "Y", s1.y - 50),
        (2.7, 3.7, "Z", s1.z),
        (3.8, 4.5, "Y", s1.y - 15), (4.5, 5.2, "Y", s1.y),  # into the fork
        (5.6, 6.7, "Z", s1.z + 80),  # tool stays in the fork
        (6.7, 8.0, "X", s2.x),
        (8.0, 9.2, "Z", s2.z),
        (9.6, 10.3, "Y", s2.y - 15), (10.3, 10.9, "Y", s2.y - 50),  # out of the fork
        (10.9, 12.1, "Z", 0.0),
        (12.1, 13.6, "R", 0.0),
    ]
    moves = list(before(s1) if before else ()) + [(a + t0, b + t0, *m) for a, b, *m in moves] + list(after)
    released, gripped = 5.4 + t0, 9.4 + t0
    pos, rack = [], []
    for f in range(n):
        t, v = f / FPS, {"X": start[0], "Y": start[1], "Z": start[2], "R": 0.0}
        for t0, t1, a, target in moves:
            v[a] += (target - v[a]) * _ease((t - t0) / (t1 - t0))
        pos.append((v["X"], v["Y"], v["Z"]))
        rack.append((0.0, v["R"], 0.0))
    out = mathutils.Vector((0, RACK_OUT, 0))
    _key_machine(e, pos, [0.0] * n)
    _key_offsets(e["rack"], rack)
    _key_offsets(e["tool1"], [rack[f] if f / FPS > released else tuple(out + mathutils.Vector(pos[f]) - s1) for f in range(n)])
    _key_offsets(e["tool2"], [rack[f] if f / FPS < gripped else tuple(out + mathutils.Vector(pos[f]) - s2) for f in range(n)])
    return s1, s2


def _ready(s1):
    """Spindle offset in front of the rack, tool up."""
    return (s1.x + 60, s1.y - 170, -70.0)


def tool_change_clip(drop=2, take=6) -> dict:
    """One front-row change with a slow orbit, enclosure and curtain hidden."""
    n = round(14.0 * FPS)
    s1, s2 = _tool_change(_rig(), drop, take, n, _ready)
    _orbit("clip_tool", n, -5.0, 5.0, [mathutils.Vector(EXTRA_VIEWS["clip_tool"]["focus"])] * n)
    return {"frames": n, "seat1": list(s1), "seat2": list(s2)}


def _smooth_track(keys, n, window=0.9):
    """One value per frame through (s, value) keys: eased between keys, then averaged over `window` s."""
    raw = []
    for f in range(n):
        t, v = f / FPS, keys[0][1]
        for (ta, a), (tb, b) in zip(keys, keys[1:]):
            if t >= ta:
                u = min((t - ta) / (tb - ta), 1.0)
                v = a + (b - a) * u * u * (3 - 2 * u)
        raw.append(v)
    h = round(window * FPS / 2)
    w = [1 + math.cos(math.pi * i / (h + 1)) for i in range(-h, h + 1)]
    return [sum(k * raw[min(max(f + i, 0), n - 1)] for i, k in zip(range(-h, h + 1), w)) / sum(w) for f in range(n)]


def film_clip(drop=2, take=6) -> dict:
    """One continuous shot (owner's storyboard, 12 Dec 2026): hero closed, doors open on the way to hero open, front
    open, in to a tool change, back out to hero closed while the doors shut. Curtain hidden all the way."""
    e, n = _rig(), round(30.0 * FPS)
    t0 = 9.4
    _tool_change(e, drop, take, n, lambda s1: (0.0, 0.0, 0.0), t0,
                 lambda s1: [(1.8, 5.0, a, v) for a, v in zip("XYZ", _ready(s1))],
                 [(t0 + 13.3, t0 + 16.0, "X", 0.0), (t0 + 13.3, t0 + 16.0, "Y", 0.0)])
    set_doors(False)
    for i, (name, (hx, hy, ang)) in enumerate(DOORS.items()):
        h = _empty("door%d" % i, (hx, hy, 0.0))
        _ride(bpy.data.objects[name], h)
        a = [(0.0, 0.0), (1.2, 0.0), (4.6, math.radians(ang)), (t0 + 15.0, math.radians(ang)), (t0 + 18.2, 0.0)]
        _bake(h, "rotation_euler", 2, _smooth_track(a, n, 0.3))
    # camera stops: (s, view); polar round the machine so the moves between them are arcs
    stops = [(0.0, "clip_film"), (0.6, "clip_film"), (5.0, "film_open"), (5.6, "film_open"), (8.6, "film_front"),
             (9.0, "film_front"), (12.2, "film_tool"), (t0 + 12.2, "film_tool"), (t0 + 18.6, "clip_film"), (30.0, "clip_film")]
    px, py = 0.1, 0.1
    tracks = {k: [] for k in ("az", "log_r", "z", "ax", "ay", "az_aim", "stop")}
    for t, view in stops:
        cam, v = bpy.data.objects["CAM_" + view], EXTRA_VIEWS[view]
        look = cam.matrix_world.to_quaternion() @ mathutils.Vector((0, 0, -1))
        at = cam.location + look * (mathutils.Vector(v["focus"]) - cam.location).dot(look)
        dx, dy = cam.location.x - px, cam.location.y - py
        for k, val in zip(tracks, (math.atan2(dx, -dy), math.log(math.hypot(dx, dy)), cam.location.z, *at, v["fstop"])):
            tracks[k].append((t, val))
    i0 = [t for t, _v in stops].index(12.2)
    tracks["az"][i0] = (12.2, tracks["az"][i0][1] - 0.05)  # slow drift while the tool is changed
    tracks["az"][i0 + 1] = (t0 + 12.2, tracks["az"][i0 + 1][1] + 0.05)
    tr = {k: _smooth_track(v, n) for k, v in tracks.items()}
    cam = bpy.data.objects["CAM_clip_film"]
    loc, eul, foc = [], [], []
    for f in range(n):
        r = math.exp(tr["log_r"][f])
        loc.append(mathutils.Vector((px + r * math.sin(tr["az"][f]), py - r * math.cos(tr["az"][f]), tr["z"][f])))
        d = mathutils.Vector((tr["ax"][f], tr["ay"][f], tr["az_aim"][f])) - loc[-1]
        eul.append(d.to_track_quat("-Z", "Y").to_euler("XYZ", eul[-1] if eul else cam.rotation_euler))
        foc.append(d.length)
    for i in range(3):
        _bake(cam, "location", i, [v[i] for v in loc])
        _bake(cam, "rotation_euler", i, [v[i] for v in eul])
    _bake(cam.data, "dof.focus_distance", 0, foc)
    _bake(cam.data, "dof.aperture_fstop", 0, tr["stop"])
    # the enclosure shades the rack: open up 0.8 EV while the camera is in there
    _bake(bpy.context.scene, "view_settings.exposure", 0, _smooth_track(
        [(0.0, 0.0), (9.0, 0.0), (12.2, 0.8), (t0 + 12.2, 0.8), (t0 + 16.0, 0.0)], n))
    return {"frames": n}
