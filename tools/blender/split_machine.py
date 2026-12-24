"""The machine of Type_0_v6.1 as one mesh per thing that moves: split_machine.py <in.step> <out.npz>

Per group: v (n x 3 points, mm), t (triangles) and c (each triangle's colour, 0 to 1 as in the STEP). The bodies are
picked by their place in the STEP's order, because most are called Body1, Body2...; CHECK stops a new export whose order
has changed. The tool that came with the spindle's own STEP is left out: the clip puts one of the rack's holders there."""
import sys

import numpy as np

import pick_parts

MACHINE = 514  # the first bodies are the component "Machine (unchanged)"
CHECK = {0: "YFrame Tubing", 1: "XGantry Tubing", 3: "YFrame Tubing (1)", 82: "HGH15CA", 160: "80mm 3 Hole Spindle Clamp", 183: "Fixture Plate", 184: "EG Monolithic Base", 233: "ISO20 Modular Fork Pair 1",
         310: "KSS 80mm Coolant Ring", 419: "Floor", 476: "LiMo HM10-60 mount", 514: "Front Drip Lip"}
OWN_TOOL = 171


def span(*r):
    return {i for a in r for i in (range(a[0], a[1] + 1) if isinstance(a, tuple) else (a,))}


GROUPS = {
    "Z": span((82, 96), (112, 156), (158, 170), (172, 182), 310),
    "X": span(2, (19, 23), (31, 37), (51, 53), 57, 58, 69, 73, 80, 81, (97, 111), 157, (419, 423), (476, 513)),
    "beam": span(1, 78, 79),  # the gantry's tube with its ends; rides on Y
    "Y": span(5, 6, (9, 18), (24, 30), 39, 40, (42, 46), (48, 50), 55, (59, 64), 70, 71, 75, (276, 309), (311, 418)),
    "frame": span(0, 3),  # the two Y tubes; they stand still, but light up with the gantry
    "base": span(184), "plate": span(183), "curtain": span((258, 261)),
    "rack": span(208, 214, (219, 254)),
}
HOLDERS = range(219, 226)  # the front row, from -X; the rear 7 cannot be changed as modelled


def main(step, out):
    bodies = pick_parts.solids(step)
    for i, n in CHECK.items():
        if not bodies[i][0].startswith(n):
            raise SystemExit("body %d is %s, not %s: this export has another order" % (i, bodies[i][0], n))
    groups = dict(GROUPS, **{"tool%d" % k: {i} for k, i in enumerate(HOLDERS)})
    groups["rack"] = groups["rack"] - set(HOLDERS)
    used = [i for g in groups.values() for i in g]
    if len(used) != len(set(used)):
        raise SystemExit("in two groups: %s" % sorted({i for i in used if used.count(i) > 1}))
    groups["fixed"] = set(range(MACHINE)) - set(used) - {OWN_TOOL}
    keep = {}
    for k, g in groups.items():
        V, T, C = [], [], []
        for i in sorted(g):
            C += [bodies[i][1]] * pick_parts.mesh(bodies[i][2], V, T)
        v = np.concatenate(V).astype("f4")
        print("%s: %d bodies, %d triangles, %s to %s" % (k, len(g), len(T), v.min(0).round(), v.max(0).round()))
        keep |= {k + "_v": v, k + "_t": np.array(T, "i4"), k + "_c": np.array(C, "f4")}
    np.savez_compressed(out, **keep)


if __name__ == "__main__":
    main(*sys.argv[1:3])
