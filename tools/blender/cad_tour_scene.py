"""The scene for cad_tour_clip.py: the machine in parts that move, and the two enclosure doors on their hinges.

    blender -b cad/v6/render/cad-v6.1.blend -P tools/blender/cad_tour_scene.py -- <machine.npz from split_machine.py> <out.blend>

Every group hangs on an empty of its own ("hub Y", "hub door L"...), modelled pose = empty at the origin."""
import sys
from pathlib import Path

import bpy
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import cad_look  # noqa: E402
from cad_moves_clip import lift  # noqa: E402


def hub(name, o):
    e = bpy.data.objects.new("hub " + name, None)
    bpy.context.scene.collection.objects.link(e)
    lines = cad_look.tubes(cad_look.cad_edges(o))
    lines.name = "lines " + name
    o.parent = lines.parent = e
    return e


def machine(npz):
    """The one-piece machine out, its groups in, with the same materials (found by colour)."""
    old = bpy.data.objects["Machine (unchanged)"]
    mats = [s.material for s in old.material_slots]
    cad = np.array([list(m["cad"]) for m in mats])
    h = lift([old], "old machine")
    for o in h.children_recursive:
        bpy.data.objects.remove(o)
    bpy.data.objects.remove(h)
    data = np.load(npz)
    for k in sorted(n[:-2] for n in data.files if n.endswith("_v")):
        me = bpy.data.meshes.new(k)
        v, t = data[k + "_v"] / 1000, data[k + "_t"]
        me.vertices.add(len(v)), me.loops.add(t.size), me.polygons.add(len(t))
        me.vertices.foreach_set("co", v.reshape(-1))
        me.loops.foreach_set("vertex_index", t.reshape(-1))
        me.polygons.foreach_set("loop_start", np.arange(len(t), dtype="i4") * 3)
        colours, which = np.unique(data[k + "_c"].round(3), axis=0, return_inverse=True)
        for c in colours:
            linear = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
            far = np.abs(cad - linear).max(1)
            if far.min() > 0.04:  # a body without a colour of its own (0.6 grey) counts as bare steel
                raise SystemExit("%s: no material like %s" % (k, c))
            me.materials.append(mats[int(far.argmin())])
        me.polygons.foreach_set("material_index", which.reshape(-1).astype("i4"))
        me.update(calc_edges=True)
        me.validate()
        o = bpy.data.objects.new(k, me)
        bpy.context.scene.collection.objects.link(o)
        bpy.context.view_layer.update()
        hub(k, o)


def doors():
    """The two front doors with their handles, out of the enclosure's mesh."""
    e = bpy.data.objects["Enclosure (smaller)"]
    side = {}
    for i in range(len(e.material_slots)):
        for ps, lo, hi, _ in cad_look.patches(e, i):
            if hi[1] <= -93.9 and lo[0] >= -325.1 and hi[0] <= 325.1 and lo[2] > 95.9 and hi[2] < 872.1:
                for p in ps:
                    side[p.index] = "door L" if hi[0] < 0 else "door R"
    leaves = []
    import bmesh
    for name in ("door L", "door R"):
        o = e.copy()
        o.data = e.data.copy()
        o.name = name
        bpy.context.scene.collection.objects.link(o)
        leaves.append(o)
    for ob, mine in ((e, None), (leaves[0], "door L"), (leaves[1], "door R")):
        b = bmesh.new()
        b.from_mesh(ob.data)
        b.faces.ensure_lookup_table()
        bmesh.ops.delete(b, geom=[f for f in b.faces if side.get(f.index) != mine], context="FACES")
        b.to_mesh(ob.data)
        b.free()
        print(ob.name, len(ob.data.polygons), "faces")
    bpy.context.view_layer.update()
    for o in leaves:
        lift([o], "hub " + o.name)


def bench():
    """The bench keeps its lines when the enclosure goes; everything else that is not the machine goes with it."""
    cad_look.panel("ACP bay side door 854x442", (606, -66, 76), (610, 788, 518), cad_look.WHITE)  # hidden when the STEP was exported
    lift([o for o in bpy.data.objects if o.type == "MESH" and o.name.startswith(("Bench (1035", "Doors (hide", "Coolant and sump"))], "hub bench")


if __name__ == "__main__":
    npz, out = sys.argv[sys.argv.index("--") + 1:]
    bpy.context.view_layer.update()
    machine(npz)
    doors()
    bench()
    bpy.ops.wm.save_as_mainfile(filepath=str(Path(out).resolve()))
