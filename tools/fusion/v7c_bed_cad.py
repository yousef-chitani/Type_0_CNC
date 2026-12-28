"""Type_0_v7C, CAD task 3: the bolted steel bed (design section 3.1), drawn in the component "Bed (v7C)".

    python -X utf8 tools/fusion/v7c_bed_cad.py check     # changes nothing; stops with FAIL if the bed is not right
    python -X utf8 tools/fusion/v7c_bed_cad.py build     # draws it; if it is there already, draws it again from zero

Millimetres, machine coordinates of Type_0_v6.1. Tube corners: EN 10219 (cold formed, K I Metals' page): 2t outside, t inside.
Thread holes are drawn at the tap drill size, like the rest of the model, so a screw overlaps the metal it bites into.
Joints are steel on steel: the floor sheet has an opening round each riser, so no plastic is clamped and every v6.1 height stays."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from v7c_lib import COMMON as LIB, TT, Fusion

COMMON = LIB + "STOP, MY = (339, 331) if %d == 12 else (336, 329.5)\n" % TT + r'''
CROSS = [85, 285, 385, 590]              # Y centres of the cross tubes
TAPS = [(350, 40.65), (380, 40.65), (365, 15.6)]; SHIELD = [160, 330, 500, 670]      # M6 in the Y tubes: (X, Y) of the BK12 risers in the top, Y of the splash shield screws in the inner wall at Z 160 (task 8, D-520)
YB = [345, 385]                          # X of the bolts into a Y tube, both sides; 20 each side of the cross tube centre in Y
PR = [125, 200]                          # X of the bolts of a plate riser, both sides; 14 each side of its centre in Y
RX, RY0, RY1 = 210, 323, 686             # rack risers: X centre, ends in Y (3 longer in front than v6.1, D-561)
PF, PE = 47, 322                         # front and rear edge of the fixture plate: 275 long, 2 off v6.1's front and 3 off its rear (D-562)
LEAD = [35, 145]                         # Y of the motor lead holes in the Y tubes (145 was 112: over cross tube 1)
# STOP: Y of the rack's front stop, a recess in the front cylinder mounts; 3 further forward for the 15 mm tram plate (stroke 158.3). The fixture plate is 3 shorter, so the
# mounts start at Y 323: 3.75 of plastic on each side of the M5 at MY; above the plate a lip goes on to Y 321.4 and in to X 186.5, so that 3 stay
# round the screw heads (D-561). No further: a 30 wide tool holder comes down in front of them (v7c_travel.py, AREA)
MOUNT = [(x, y) for x in (195, 228) for y in (MY, 655)]     # M5 of the printed rack cylinder mounts, both sides (v6.1: X 231.5 on the riser's round corner, Y 335 too near the recess)
HOLD = [-356, 270]                       # X of the M8 threads in the floor of each cross tube: the bench is bolted on from below (task 7)
BED = "Bed (v7C)"
'''

CHECK = COMMON + r'''
FROM = [("Y tube left", "YFrame Tubing"), ("Y tube right", "YFrame Tubing (1)"), ("Tub wall left", "Left Y Splash Shield 5mm PVC"), ("Tub wall right", "Right Y Splash Shield 5mm PVC"),
        ("Rack cylinder mount left front", "Body1 (47)"), ("Rack cylinder mount left rear", "Body2 (17)"), ("Rack cylinder mount right front", "Body3 (11)"), ("Rack cylinder mount right rear", "Body4 (9)"), ("Fixture plate", "Fixture Plate 6082 450x280x25")]
def run(_context):
    t0 = time.time(); doc, D = design(); root = D.rootComponent; bad, known, same = [], {}, 0
    comps = {o.component.name: o.component for o in root.occurrences}
    M = comps["Machine (unchanged)"].bRepBodies
    def z(b, a, c):
        l = lim(b)
        if abs(l[4]-a) > .01 or abs(l[5]-c) > .01: bad.append("height of %s: %.2f to %.2f" % (b.name, l[4], l[5]))
    for n in ("Body1 (45)", "Body2 (15)"): z(M.itemByName(n), 140, 155)
    if BED not in comps: print(json.dumps(dict(result="FAIL", bad=bad + ["no bed drawn"]))); return
    bed = {b.name: b for b in comps[BED].bRepBodies}; L = {n: lim(b) for n, b in bed.items()}
    # 1. what must be there, and what carries what
    for stem, n in (("Cross tube", 4), ("Plate riser", 2), ("Rack riser", 2), ("Y tube", 2), ("Floor", 1), ("Cap", 16), ("Bolt M8x16", 32), ("Washer M8", 32),
                    ("Screw M8x20", 24), ("Nut M8", 32), ("Tub", 4), ("Rack cylinder mount", 4), ("Screw M5x60", 8), ("Nut holder", 12), ("Sand plug", 8), ("Fixture plate", 1)):
        k = sum(x.startswith(stem) for x in bed)
        if k != n: bad.append("%s: %d drawn, %d wanted" % (stem, k, n))
    for n, l in L.items():
        if n.startswith("Cross tube") and (abs(l[4]) > .01 or abs(l[5]-80) > .01): bad.append("height of " + n)
        if "riser" in n and n.startswith(("Plate", "Rack")) and (abs(l[4]-80) > .01 or abs(l[5]-140) > .01): bad.append("height of " + n)
        if not bed[n].isSolid: bad.append("not solid: " + n)
    p = next((b for n, b in bed.items() if n.startswith("Fixture plate")), None)
    if p:
        z(p, 140, 165); l = lim(p)
        if abs(l[2]-PF) > .01 or abs(l[3]-PE) > .01 or abs(common(p, M.itemByName("Fixture Plate 6082 450x280x25")) - p.volume*1000) > 1: bad.append("fixture plate: %s" % l)
        if wall(p, "Z", (0, 310), 141, 164, 3.4, 8) < 8: bad.append("fixture plate: rear row of holes less than 8 from the edge")
        if common(p, box(-226, 226, PF, PF+8, 141, 164)) < 450*8*23 - 1: bad.append("fixture plate: a hole less than 8 from the front edge")
    # 2. overlaps: bed against bed, and against everything v7C keeps (hidden enclosure and doors too)
    names = sorted(bed); pairs = 0
    screw = lambda n: n.startswith(("Bolt M8x16", "Screw M8x20"))
    for i, a in enumerate(names):
        for b in names[i+1:]:
            if near(L[a], L[b]):
                pairs += 1; v = common(bed[a], bed[b])
                if v > 1 and {a.split()[0], b.split()[0]} == {"Bolt", "Y"}: continue                    # thread in the Y tube
                if v > 1 and "Nut M8" in (a[:6], b[:6]) and (screw(a) or screw(b)): continue            # thread in the nut
                if v > 1 and a.startswith("Rack riser") and b.startswith("Screw M5x60"): continue       # thread in the riser's top wall
                if v > 1: bad.append("overlap %s / %s: %.0f mm3" % (a, b, v))
    big = [min(l[0] for l in L.values()), max(l[1] for l in L.values()), min(l[2] for l in L.values()), max(l[3] for l in L.values()), min(l[4] for l in L.values()), max(l[5] for l in L.values())]
    for cn, c in comps.items():
        if cn == BED: continue
        for b in c.bRepBodies:
            if b.attributes.itemByName("v7C", "dropped") or not b.isLightBulbOn: continue
            l = lim(b)
            if not near(l, big): continue
            for n in names:
                if near(l, L[n]):
                    pairs += 1; v = common(bed[n], b)
                    if v <= 1: continue
                    was = next((o for s, o in FROM if n.startswith(s)), None)                        # drawn again from a v6.1 body:
                    if was and v <= common(M.itemByName(was), b) + 1: same += 1; continue               # the same overlap was there before
                    if b.name.startswith("Bolt M8x30, bench") and n.startswith("Cross tube"): continue    # thread in the cross tube
                    if b.name.startswith("Screw M4x20, Rack rail") and n.startswith("Rack riser"): continue    # thread in the riser
                    line = "%s: %s / %s: %.0f mm3" % (cn[:14], b.name[:52], n, v)
                    bad.append(line)
    for s in S2:
        for x, y in MOUNT:
            for n, z0, z1, d in (("Rack riser " + ("left" if s < 0 else "right") + ", 60x60x4, 363 long", 136, 140, 4.2), ("Rack cylinder mount %s %s, flat at Z 140" % ("left" if s < 0 else "right", "front" if y < 400 else "rear"), 193.6, 196.9, 10.2), ("Rack cylinder mount %s %s, flat at Z 140" % ("left" if s < 0 else "right", "front" if y < 400 else "rear"), 141, 180, 5.5)):
                w = wall(bed[n], "Z", (s*x, y), z0, z1, d/2)
                if y > 400 and d == 10.2: continue                                              # the rear mounts are v6.1's
                if w < 3 or common(bed[n], rod(s*x, y, z0 if d < 10 else 196.2, z1, d-.1)) > .5: bad.append("M5 hole at X %d Y %.1f in %s: wall %.2f" % (s*x, y, n, w))
    side = lambda x0, x1, y, z, d: T.createCylinderOrCone(P(x0/10, y/10, z/10), d/20, P(x1/10, y/10, z/10), d/20)
    for s, n in ((-1, "Y tube left"), (1, "Y tube right")):
        b = next(b for m, b in bed.items() if m.startswith(n))
        for x, y in TAPS:
            if common(b, rod(s*x, y, 193, 201, 5)) > .5 or common(b, rod(s*x, y, 194, 200, 5.6)) < 15: bad.append("no M6 hole at (%d, %.2f) in the top of the %s" % (s*x, y, n))
        for y in SHIELD:
            if common(b, side(s*324, s*332, y, 160, 5)) > .5 or common(b, side(s*325.5, s*331, y, 160, 5.6)) < 15: bad.append("no M6 hole at Y %d in the inner wall of the %s" % (y, n))
        for y in (41.5, 341.5):
            if s > 0 and common(b, side(399, 405, y, 157.5, 4)) < 70: bad.append("hole of the Y chain at Y %.1f still there" % y)
    for i, yc in enumerate(CROSS, 1):
        b = next(b for n, b in bed.items() if n.startswith("Cross tube %d," % i))
        for x in HOLD:
            w = wall(b, "Z", (x, yc), 0, 4, 3.4, 8)
            if w < 8 or common(b, rod(x, yc, 0, 4, 6.7)) > .5: bad.append("M8 hold-down hole at X %d in cross tube %d: wall %.2f" % (x, i, w))
    # 3. tools: a 6 mm key straight down on every riser screw; nothing of the bed in the way (fixture plate and rail not on yet)
    for n in names:
        if n.startswith("Screw M8x20"):
            l = L[n]; x, y = (l[0]+l[1])/2, (l[2]+l[3])/2; path = rod(x, y, 92.05, 300, 13)
            for m in names:
                if m != n and not m.startswith("Fixture plate") and near(lim(path), L[m]) and common(path, bed[m]) > .5: bad.append("key on %s hits %s" % (n, m))
    # 4. a 13 mm spanner on every Y tube bolt, from the end of the cross tube; the bolts nearer the end go in later
    swing = []
    for n in names:
        if n.startswith("Bolt M8x16"):
            l = L[n]; x, y = abs(l[0]+l[1])/2, (l[2]+l[3])/2; yc = min(CROSS, key=lambda c: abs(c-y)); d, o = 405-x, abs(y-yc)
            if o + 10 > 36: bad.append("no room for the ring of the spanner: " + n)                      # ring 20 outside, tube 72 inside
            swing.append(math.degrees(math.atan2(36-o-5, d) + math.atan2(36+o-5, d)))                    # handle 10 wide
    if swing and min(swing) < 30: bad.append("spanner swings only %.0f degrees" % min(swing))
    print(json.dumps(dict(result="FAIL" if bad else "PASS", bad=bad[:60], known={k: [len(v), v[0]] for k, v in known.items()}, same_as_v61=same, pairs=pairs, swing_min=round(min(swing or [0])), bodies=len(bed), secs=round(time.time()-t0))))
'''


def show(message):
    d = json.loads(message)
    for k, (n, first) in d.pop("known", {}).items(): print(f"  known, {k}: {n}, such as {first}")
    for line in d.pop("bad", []): print("  BAD:", line)
    print(d); return d["result"] == "PASS"


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "check"
    if what == "build":
        from v7c_bed_build import BUILD, REPLACED
        from v7c_hide import hide
        print(Fusion().script(COMMON + BUILD, read_only=False))
        print(hide(REPLACED), "v6.1 bodies hidden: drawn again in the bed")
    sys.exit(0 if show(Fusion().script(CHECK)) else 1)
