"""Type_0_v7C, final v7 (D-559): the printed coolant ring 61.5 tall, not 72, in "Coolant ring (v7C)".

    python -X utf8 tools/fusion/v7c_ring.py check     # changes nothing; stops with FAIL if the ring is not right
    python -X utf8 tools/fusion/v7c_ring.py build     # draws it again from zero, moves its clamp screw, hides the v6.1 ring

The clamp sits 10.5 lower on the spindle, so the ring between it and the nose loses 10.5. It comes out of the plain middle (Z 445 to 455.5 of v6.1's
ring, where the section does not change): six nozzles below and band, trough and hose end above stay as they were. Run after v7c_plates.py build."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from v7c_lib import COMMON, TT, Fusion, say

OLD, OUT = 310, {"coolant ring: 10.5 shorter, drawn again": [310]}
MOVED = {"coolant ring clamp screw": [(0, 12 - TT, 6.5), [1746, 1747]]}
DATA = COMMON + "F = %r\n" % (12 - TT) + r'''
NAME, RING = "Coolant ring (v7C)", "KSS 80mm Coolant Ring"; A, B2 = 445, 455.5          # the slice that goes
def piece(b, z0, z1): c = T.copy(b); assert T.booleanOperation(c, box(-400, 0, 300, 600, z0, z1), B.IntersectionBooleanType); return c
'''
BUILD = DATA + r'''
def run(_context):
    doc, D = design(); doc.activate(); root = D.rootComponent; M = comps_of(root)["Machine (unchanged)"].bRepBodies; o = M.itemByName(RING); C = fresh(root, NAME)
    n = C.bRepBodies.add(join(away(piece(o, 400, A), 0, F, 17), away(piece(o, B2, 500), 0, F, 6.5))); n.name = "Coolant ring 80 mm, 61.5 tall (printed)"; n.appearance = o.appearance
    print(json.dumps(dict(cm3=round(n.volume, 1), lumps=n.lumps.count)))
'''
CHECK = DATA + r'''
def run(_context):
    t0 = time.time(); doc, D = design(); comps = comps_of(D.rootComponent); M = comps["Machine (unchanged)"].bRepBodies; bad = []
    if NAME not in comps or comps[NAME].bRepBodies.count != 1: print(json.dumps(dict(result="FAIL", bad=["no ring drawn"]))); return
    r = comps[NAME].bRepBodies.item(0); o = M.itemByName(RING); l = lim(r); want = lambda what, a, b, tol=.02: bad.append("%s: %.2f, wanted %.2f" % (what, a, b)) if abs(a-b) > tol else None
    clamp, spin = lim(M.itemByName("80mm 3 Hole Spindle Clamp")), lim(M.itemByName("Body1 (27)"))
    want("height", l[5]-l[4], 61.5); want("top against the clamp", l[5], clamp[4]); want("nozzles above the nose", l[4]-spin[4], 2); want("clamp above the nose", clamp[4]-spin[4], 63.5)
    if r.lumps.count != 1: bad.append("in pieces")
    a, b = T.copy(o), 0; want("section at both ends of the slice, mm2", piece(o, A, A+.1).volume*1e4, piece(o, B2-.1, B2).volume*1e4, .5)
    want("nozzle part, as it was, cm3", piece(r, 400, A+17).volume, piece(o, 400, A).volume); want("band part, as it was, cm3", piece(r, A+17, 520).volume, piece(o, B2, 500).volume)
    near_ = lambda z: common(away(piece(o, z, z+.5), 0, F, 17 if z < A else 6.5), r) / (piece(o, z, z+.5).volume*1000)
    for z in (416, 422.5, 430, 474, 480, 486): want("same shape at v6.1's Z %d" % z, near_(z), 1, .001)
    b2, passed, same = overlaps(comps, NAME, {"Coolant ring": RING}, lambda n, o: None); bad += b2
    print(json.dumps(dict(result="FAIL" if bad else "PASS", bad=bad[:40], passed=passed, same_as_v61=same, cm3=round(r.volume, 1), secs=round(time.time()-t0))))
'''

if __name__ == "__main__":
    if sys.argv[1:] == ["build"]:
        from v7c_hide import hide
        from v7c_move import move
        print(move(MOVED), "v6.1 bodies moved;", Fusion().script(BUILD, read_only=False).strip()); print(hide(OUT), "v6.1 bodies hidden")
    sys.exit(0 if say(Fusion().script(CHECK)) else 1)
