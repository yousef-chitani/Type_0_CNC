"""v7C: can a hand with its tool reach every service point (enclosure spec, section 6), with only the named panels open? On the solids; changes nothing.

    python -X utf8 tools/v7c_access.py       # Fusion must be open with Type_0_v7C; under a minute

Each row of SERVICE: job, what is open, where the machine is parked (shift X, Y, Z from the drawing), and ways to try. A way is the point to reach, the
direction the tool lies in from that point, the tool (section, length), then corners the hand passes on its way out. The hand is 100 x 60, either way up,
and swept along the whole way. PASS when one way of each job meets nothing; what blocks the others is printed. Also: each panel that comes off moves 100
straight out without touching anything. ASSUMED tools (none is on the budget's list): grease coupler 16 across on a hose, 120 straight; brush 20 x 150; keys 10 to 12.
Not looked at: an arm longer than the way drawn, eyes, force."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "tools/fusion"))
from v7c_lib import COMMON, Fusion
import v7c_boxes, v7c_travel, tempfile

FRONT = ("French Door", "Door Handle Right", "Hinge 38x30, between", "Hinge 2020"); LEFT = ("White left side",); RIGHT = ("White right door,", "Right Door Handle", "Hinge 38x30, right door")
REAR = ("White rear panel",); ROOF = ("White roof",)
GUN, BRUSH, KEY = (16, 120), (20, 150), (12, 100)
OUT = dict(front=lambda p: (p[0], -260, p[2]), left=lambda p: (-560, p[1], p[2]), right=lambda p: (760, p[1], p[2]), rear=lambda p: (p[0], 960, p[2]), top=lambda p: (p[0], p[1], 1050), bottom=lambda p: (p[0], p[1], -50))
D = {"front": (0, -1, 0), "left": (-1, 0, 0), "right": (1, 0, 0), "rear": (0, 1, 0), "top": (0, 0, 1), "bottom": (0, 0, -1)}
BACK, AWAY = (0, 0, 0), (0, -250, 0)
way = lambda p, d, tool, *via: (p, d, tool, via)            # via: after the tool, (side, how far) is the hose or the long arm of the key, 16 or 6 thick, if it follows the tool at once; further ones and the last, a side of the machine, are the hand
RACKCOVER = ("Body1 (66)", "Body1 (67)", "Body2 (21)", "Body3 (13)", "Body4 (11)", "ATC Top Cover")
HOSE = (16, 45)              # coupler pushed straight on, then the hose turns away
SERVICE = [
    *[("Clamp work, set the vise, X %d" % x, FRONT, BACK, [way((x, 200, 200), "top", KEY, "front")]) for x in (-190, 0, 190)],
    *[("Clean the tub floor, X %d" % x, FRONT, BACK, [way((x, 28, 90), "top", BRUSH, "front")]) for x in (-270, 0, 270)],
    ("Clean the drain strainer, rack cover off", FRONT + REAR + RACKCOVER, (0, -400, 0), [way((0, 660, 91), "top", (20, 220), "rear")]),
    *[("%s Y, %s" % (s.capitalize(), what), LEFT if s == "left" else RIGHT, park, [way((sx*x, y, z), d or s, tool, *v, s) for v in vias]) for s, sx in (("left", -1), ("right", 1)) for what, park, x, y, z, d, tool, vias in (
        ("grease front block", BACK, 365, 503, 227, "front", HOSE, [((s, 100),)]), ("grease rear block", AWAY, 365, 673-250, 227, "rear", HOSE, [((s, 100),)]), ("brush the screw", BACK, 374, 300, 255, None, BRUSH, [()]),
        ("brush the rail", BACK, 376, 300, 210, None, BRUSH, [()]), ("home sensor", BACK, 421, 626, 218, None, KEY, [()]), ("rear bearing BF12", BACK, 396, 698, 250, None, KEY, [()]))],
    ("Left Y, belt cover", LEFT, BACK, [way((-365, -23, 284), "top", (12, 40), "left")]),
    ("Left Y, motor screws, belt cover off", LEFT + ("Y1 Belt Cover", "Y1 belt cover"), BACK, [way((-390, -15, 180), "front", (6, 20), ("left", 90), "left")]),
    ("Right Y, belt cover", RIGHT, BACK, [way((365, -23, 284), "top", (12, 40), ("rear", 100), "right"), way((365, 10, 284), "top", (12, 40), "right")]),
    ("Right Y, motor screws, belt cover off", RIGHT + ("Y2 Belt Cover", "Y2 belt cover"), BACK, [way((390, -15, 180), "front", (6, 20), ("top", 150), ("rear", 110), "right")]),
    ("X motor screws, belt cover off", RIGHT + ("X belt cover lid",), BACK, [way((465.5, 739.6, 442.7), "right", (6, 100), "right")]),
    ("X belt cover", RIGHT, BACK, [way((494, 640, 475), "right", KEY, "right")]),
    *[("Y cable loop at X %d, clamp" % x, RIGHT, BACK, [way((x+17, 665, 415), "right", KEY, "right")]) for x in (442, 482)],
    ("Rack cover: lift it off", REAR, (0, -300, 0), [way((0, 706, 262), "rear", KEY, "rear")]),
    ("Tools in the rack, cover off", REAR + RACKCOVER, (0, -300, 0), [way((0, 578, 262), "top", KEY, "rear")]),
    ("X rails, brush the upper one", FRONT + REAR, BACK, [way((60, 627.5, 441), "rear", BRUSH, "rear"), way((60, 605, 441), "front", BRUSH, "front")]),
    ("X rails, brush the lower one", FRONT + REAR, (0, -300, 0), [way((60, 616-300, 291), "bottom", BRUSH, "front"), way((60, 327.5, 300), "rear", BRUSH, "rear")]),
    ("X screw, brush", FRONT, BACK, [way((60, 616, 494), "top", BRUSH, "front"), way((60, 606, 485), "front", BRUSH, "front")]),
    *[("X %s blocks, grease %s" % (n, s), FRONT + REAR, (226, -200, 0), [way((x+226, 416, z), e, HOSE, (d, 100), d) for d in ("rear", "front")]) for n, z in (("upper", 457), ("lower", 283)) for s, x, e in (("left end", -319, "left"), ("right end", -146, "right"))],
    ("Z axis, brush the rails", FRONT, (226, -200, -100), [way((226-235-60, 316, 345), "left", BRUSH, "front")]),
    ("Z screw, brush", FRONT, (226, -200, 0), [way((-17, 304, 400), "left", BRUSH, "front")]),
    ("Spindle hoses", FRONT, (226, -300, -150), [way((-60, 135, 600), "front", KEY, "front")]),
    ("Z motor, from the front", FRONT, (226, -300, 0), [way((-9, 185, 795), "front", KEY, "front")]),
    ("Z motor, top", ROOF, (300, -300, 0), [way((65, 223, 826), "top", KEY, "top")]),
]
OFF = [("left cover", LEFT, (-1, 0, 0)), ("rear panel", REAR, (0, 1, 0)), ("roof", ROOF, (0, 0, 1)), ("front strip left", ("White front strip left",), (0, -1, 0)),
       ("back of the bench", ("Back of the bench",), (0, 1, 0)), ("left side of the bench", ("Left side of the bench", "Grille over the air outlet"), (-1, 0, 0))]
OUTWARD = [("rear strip right, door off its hinges", ("White rear strip right",), RIGHT, (1, 0, 0), 100), ("front panel right, monitor arm swung aside", ("White front panel right",), ("monTEK",), (0, -1, 0), 25), ("X belt cover", ("X belt cover lid",), RIGHT, (1, 0, 0), 60), ("X motor on its plate, belt off", ("X motor",), RIGHT + ("X belt", "Belt HTD 5M-300 x 15, X", "Pulley", "Set screw", "HTD", "Screw M", "Washer M"), (1, 0, 0), 200),
           *[("%s belt cover, up" % y, (y + " belt cover lid",), side, (0, 0, 1), 170) for y, side in (("Y1", LEFT), ("Y2", RIGHT))],
           *[("%s motor, forward, belt cover off" % y, (y + "_24HS40",), side + (y + " ", "Y1-Y2 Motors", "Screw M6x16 button, belt plate"), (0, -1, 0), 150) for y, side in (("Y1", LEFT), ("Y2", RIGHT))]]
KNOWN = {"motor, forward, belt cover off": "a Y motor (122 long, inside its tube) only comes out forward, and the front post stands 59 in front of it: that post has to come off first, so it is screwed, not glued"}


def boxes(p, d, tool, via, flat):
    """Tool, then the hand's way out, as boxes. flat: the hand lies 100 wide (X or Y) and 60 high; else the other way."""
    w, n = tool; v = D[d]; out = []; a = [c + e*.5 for c, e in zip(p, v)]; b = [c + e*n for c, e in zip(p, v)]
    span = lambda a, b, half: [q for k in range(3) for q in (min(a[k], b[k]) - half[k], max(a[k], b[k]) + half[k])]
    out.append(span(a, b, [0 if v[k] else w/2 for k in range(3)])); at = b
    if not isinstance(via[0], str):
        u, far = via[0]; to = [c + e*far for c, e in zip(at, D[u])]; out.append(span(at, to, [w/2]*3)); at, d, via = to, u, via[1:]
    for side in via:
        side, far = (side, None) if isinstance(side, str) else side; u = D[side]; half = {0: (0, 50, 30) if flat else (0, 30, 50), 1: (50, 0, 30) if flat else (30, 0, 50), 2: (50, 30, 0) if flat else (30, 50, 0)}[next(k for k in range(3) if u[k])]
        if side != d: at = [c + e*30 for c, e in zip(at, D[d])]
        to = [c + e*far for c, e in zip(at, u)] if far else OUT[side](at)
        start = [c - e*(15 if side != d else 0) for c, e in zip(at, u)]          # the hand closes 15 past the key; out.append(span(start, to, half)); at, d = to, side
    return out


ASK = COMMON + r"""
def run(_context):
    t0 = time.time(); doc, D = design(); A = {}
    for n, c in comps_of(D.rootComponent).items():
        for b in c.bRepBodies:
            if b.isLightBulbOn and not b.attributes.itemByName("v7C", "dropped"): A[n, b.name] = b
    J = json.load(open(ASKED, encoding="utf-8")); out = []
    for i, bx, comp, name, back in J["reach"]:
        v = common(box(*bx), away(A[comp, name], *back)); out.append([i, round(v)]) if v > 1 else None
    off = []
    for i, comp, name, step, c2, n2 in J["off"]:
        v = common(away(A[comp, name], *step), A[c2, n2]); off.append([i, round(v)]) if v > 1 else None
    print(json.dumps(dict(reach=out, off=off, secs=round(time.time()-t0))))
"""


ALL = [(w, p, (), d, 100) for w, p, d in OFF] + OUTWARD


def main():
    tmp = pathlib.Path(tempfile.mkdtemp()); rows = [q for q in v7c_boxes.export(str(tmp / "now.json"))[1] if q[2]]; comp = lambda q: q[0].rsplit(":", 1)[0]
    ride = [v7c_travel.group(q[0], q[1], q[3:9]) for q in rows]; meet = lambda a, b: all(a[2*k] < b[2*k+1] - .05 and b[2*k] < a[2*k+1] - .05 for k in range(3)); bad = 0
    reach, tag, off, otag = [], [], [], []
    names = [q[1] for q in rows]
    for j, (job, opened, park, ways) in enumerate(SERVICE):
        for o in opened:
            if not any(n.startswith(o) for n in names) and not any(o in n for n in names): sys.exit("FAIL: no body called " + o)
        for w, (p, d, tool, via) in enumerate(ways):
            for flat in (True, False):
                for bx in boxes(p, d, tool, via, flat):
                    for q, g in zip(rows, ride):
                        if q[1].startswith(opened) or "ATC Top Cover" in opened and "ATC Top Cover" in q[1]: continue
                        s = [a*b for a, b in zip(park, v7c_travel.RIDE[g])]; l = [v + s[k//2] for k, v in enumerate(q[3:9])]
                        if q[1].startswith("Accordion Bellows") and park[1]:                      # folds or stretches with the beam
                            l[3 if l[2] < 0 else 2] += park[1]
                            if meet(bx, l): tag.append((j, w, flat, q[1])); reach.append(None)
                        elif meet(bx, l): tag.append((j, w, flat, q[1])); reach.append([len(tag)-1, bx, comp(q), q[1], s])
    for k, (what, parts, opened, d, far) in enumerate(ALL):
        P = [q for q in rows if q[1].startswith(parts)]
        if not P: sys.exit("FAIL: no panel " + what)
        for q in P:
            for t in (1, far*.15, far*.3, far*.5, far*.75, far):
                s = [e*t for e in d]; l = [v + s[i//2] for i, v in enumerate(q[3:9])]
                for r in rows:
                    if r in P or r[1].startswith(opened) and opened or not meet(l, r[3:9]) or any(o in r[1] for o in opened if o.startswith("Y1-Y2")): continue
                    otag.append((k, t, r[1])); off.append([len(otag)-1, comp(q), q[1], s, comp(r), r[1]])
    f = tmp / "ask.json"; f.write_text(json.dumps(dict(reach=[r for r in reach if r], off=off)), encoding="utf-8")
    got = json.loads(Fusion().script(ASK.replace("ASKED", repr(str(f))))); hit = {}
    for i, v in got["reach"] + [[i, 0] for i, r in enumerate(reach) if r is None]: j, w, flat, n = tag[i]; hit.setdefault((j, w, flat), set()).add(n)
    for j, (job, opened, park, ways) in enumerate(SERVICE):
        T = [(w, flat) for w in range(len(ways)) for flat in (True, False)]; free = [t for t in T if (j, *t) not in hit]
        if free: print("  ok   %s (from the %s)" % (job, ways[free[0][0]][3][-1]))
        else: bad += 1; print("  NO   %s: " % job + " | ".join("%s: %s" % (ways[w][1], ", ".join(sorted(hit[j, w, fl])[:5])) for w, fl in T))
    for k, (what, *_) in enumerate(ALL):
        h = sorted({otag[i][2] for i, v in got["off"] if otag[i][0] == k}); why = next((v for n, v in KNOWN.items() if n in what), None) if h else None; bad += bool(h) and not why; print("  %s   %s: comes off%s" % ("KNOWN" if why else "NO" if h else "ok", what, ", no: " + why if why else ", no: meets " + ", ".join(h) if h else ""))
    print("FAIL, %d not reached" % bad if bad else "PASS: %d jobs, %d panels" % (len(SERVICE), len(ALL)), "(%d pairs on the solids, %d s in Fusion)" % (len(got and [r for r in reach if r]) + len(off), got["secs"])); return not bad


if __name__ == "__main__": sys.exit(0 if main() else 1)
