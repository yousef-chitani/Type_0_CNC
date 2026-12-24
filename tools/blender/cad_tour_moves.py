"""Where every moving part of the tour clip is: the tool change, the doors and the machine's own poses (all mm, from the modelled pose).

    python tools/blender/cad_tour_moves.py          checks the change: the two tools and the rack, step by step

Same order and offsets as animate.py's _tool_change(), front row only: the rear 7 cannot be changed as modelled."""
RACK_OUT = -150.0  # the front stops, as in the export
AXIS = (-235.0, 438.0)  # the spindle's axis as modelled
FRONT_Y, PITCH = 513.0, 56.0  # the front row's axis, rack parked; holders are 56 apart, the fourth at X 0
Z_ENGAGED = 213.15 + 0.25 - 413.8  # nose face just clear of the forks
DROP, TAKE = 2, 4  # pocket the tool goes back to, pocket of the next tool (0 to 6 from the left)
BEAT = 30.5 / 48  # seconds: the music of the first clip, so both run at the same pace
LENGTH = 11 * BEAT  # seconds of the change


def ease(u):
    u = min(1, max(0, u))
    return u * u * u * (u * (6 * u - 15) + 10)


def seat(k):
    """The spindle's place on holder k with the rack out."""
    return (k - 3) * PITCH - AXIS[0], FRONT_Y + RACK_OUT - AXIS[1], Z_ENGAGED


def follow(moves, start, t):
    """moves: (from s, to s, axis, target)."""
    v = dict(start)
    for a, b, k, to in moves:
        v[k] += (to - v[k]) * ease((t - a) / (b - a))
    return v


(X1, Y1, Z1), (X2, Y2, Z2) = seat(DROP), seat(TAKE)
READY = {"X": X1, "Y": Y1 - 50, "Z": 0.0, "R": 0.0}  # over the plate in front of the first pocket, tool up
CHANGE = [(a * BEAT, b * BEAT, k, to) for a, b, k, to in [  # in beats
    (0, 1.5, "R", RACK_OUT), (1, 2, "Z", Z1), (2, 3, "Y", Y1), (3.5, 4.5, "Z", Z1 + 80), (4.5, 5.5, "X", X2), (5.5, 6.5, "Z", Z2),
    (7, 8, "Y", Y2 - 50), (8, 9.5, "Z", 0.0), (9.5, 11, "R", 0.0)]]
RELEASED, GRIPPED = 3.25 * BEAT, 6.75 * BEAT


def change(t):
    """Offsets t seconds into the change: the spindle, the rack and the two tools."""
    v = follow(CHANGE, READY, t)
    s, rack = (v["X"], v["Y"], v["Z"]), (0.0, v["R"], 0.0)
    held = lambda at: tuple(p - q + r for p, q, r in zip(s, at, (0, RACK_OUT, 0)))
    return s, rack, held(seat(DROP)) if t < RELEASED else rack, held(seat(TAKE)) if t > GRIPPED else rack


if __name__ == "__main__":
    last = None
    for i in range(round(LENGTH * 240) + 1):
        now = change(i / 240)
        if last:
            for n, a, b in zip(("spindle", "rack", "tool 1", "tool 2"), last, now):
                jump = max(abs(p - q) for p, q in zip(a, b))
                assert jump < 4, "%s jumps %.1f mm at %.2f s" % (n, jump, i / 240)
        last = now
        s, rack, one, two = now
        # a held tool may be in its pocket's height only with the rack out, and must leave or enter the fork along Y
        for tool, k in ((one, DROP), (two, TAKE)):
            if tool[2] < 79 and tool != rack:
                assert abs(rack[1] - RACK_OUT) < 1 or tool[2] > 79 or tool[1] < RACK_OUT - 40, "tool low while the rack moves, %.2f s" % (i / 240)
                assert abs(tool[0]) < 0.01 or tool[1] < RACK_OUT - 40, "sideways in the fork at %.2f s" % (i / 240)
    assert change(LENGTH)[1] == (0, 0, 0)
    print("ok: seats", seat(DROP), seat(TAKE))
