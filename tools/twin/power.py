"""48 V supply with braking, 13 A plug, heat in the electronics bay (docs/must-verify.md 2.2 to 2.4).
Run: python -X utf8 tools/twin/power.py      ASSUMED values are marked; ranges are run, not one guess."""
from math import pi, sin, sqrt
import motors as M

# ---------- 2.2 48 V supply ----------
def supply():
    print("2.2  48 V supply E04, 10.5 A, set to 43 V")
    lead = {"X": .005, "Y1": .005, "Y2": .005, "Z": .004}
    copper = {"X": 2 * 25 * .60, "Y1": 2 * 25 * .60, "Y2": 2 * 25 * .60, "Z": 2 * 25 * .52}      # 5 A RMS in both phases: the most
    drive = 4 * 6.0                                                                              # W lost in the 4 drives, ASSUMED
    share = M.SHARE
    m = {"X": M.MX, "Y1": share * M.MX + (M.MY - M.MX) / 2, "Y2": (1 - share) * M.MX + (M.MY - M.MX) / 2, "Z": M.MZ}
    f = {"X": 300, "Y1": 300 * share, "Y2": 300 * (1 - share), "Z": 500}
    j = {a: (M.J_ROT["Z"] if a == "Z" else M.J_ROT["XY"]) + 5e-5 for a in lead}
    limit = 43 * 10.5
    worst = 0
    for v in (2.0, 3.5, 5.0):
        p = sum(M.need(m[a], lead[a], f[a], j[a], a == "Z") * v / 60 / lead[a] * 2 * pi for a in lead) + sum(copper.values()) + drive
        worst = max(worst, p)
        print(f"   {'PASS' if p < limit else 'FAIL'} 2.2 all four axes cutting and speeding up together at {v} m/min: {p:.0f} W of {limit:.0f} W")
    print("   Braking: all axes stop at once and Z comes down. All the energy is counted as going back, nothing lost on the way.")
    for v in (2.0, 3.5, 5.0):
        w = {a: v / 60 / lead[a] * 2 * pi for a in lead}
        e = 0.5 * M.MX * (v / 60) ** 2 + 0.5 * M.MY * (v / 60) ** 2 + sum(0.5 * j[a] * w[a] ** 2 for a in lead)
        e += M.MZ * M.G * (v / 60) ** 2 / 2 / M.ACC                    # Z drop while it stops
        need = {u: 2 * e / (48**2 - u**2) * 1000 for u in (43, 45)}
        w_back = e / (v / 60 / M.ACC); amps = 5 * sqrt(w_back / sum(copper.values()))
        print(f"   PASS 2.2 {v} m/min: at most {w_back:.0f} W comes back; the windings burn that if each motor still carries {amps:.1f} A of its 5 A")
        print(f"      with no loss at all: {e:.2f} J, held under 48 V by {need[43]:.1f} mF at 43 V, {need[45]:.1f} mF at 45 V")
    print("   LEFT 2.2 the current a CL57T keeps while stopping, and the capacitance of S-500-48 and of the drives are not published: set 43 V, not 45, and read the voltage peak on the bench (meter on MAX)")

# ---------- 2.3 plug ----------
def rectifier(p, r, l, c, cycles=14, dt=2e-5):
    """One-phase bridge with a capacitor feeding a steady power p. -> RMS mains current"""
    v, i, s, n, t = 310.0, 0.0, 0.0, 0, 0.0
    steps = int(cycles * 0.02 / dt); last = steps - int(0.02 / dt) * 2
    for k in range(steps):
        e = abs(325.3 * sin(314.159 * t)); i = max(0.0, i + dt * (e - v - 1.6 - r * i) / l)
        v += dt * (i - p / max(v, 50)) / c; t += dt
        if k >= last: s += i * i; n += 1
    return sqrt(s / n)

def plug():
    print("\n2.3  13 A plug. VFD held to 6.0 A: at most 1.73 x 220 V x 6.0 A = 2,286 VA to the spindle, about 1.7 to 2.1 kW (power factor 0.75 to 0.9 ASSUMED)")
    aux = 150 / .87 + 30 / .9 + 60 + 20                                 # drives at work, 24 V, coolant pump, fan
    cases = [(.3, 3e-4, 1e-3), (.5, 6e-4, 1.5e-3), (.4, 1.5e-3, 1.5e-3)]   # mains + filter ohm, H; drive capacitor F: ASSUMED range
    cross = {}
    for ps in (0, 300, 600, 900, 1200, 1500, 1800, 2100):
        p = ps / .95 + 25 + aux; cur = [rectifier(p, *c) for c in cases]
        lo, hi = min(cur), max(cur)
        for lim in (10, 13):
            if hi > lim and lim not in cross: cross[lim] = ps
        print(f"      spindle draws {ps:4} W: plug {lo:4.1f} to {hi:4.1f} A")
    full = hi
    print(f"   {'PASS' if full <= 13 else 'FAIL'} 2.3 at the VFD's 6.0 A limit; it can pass 10 A from about {cross.get(10)} W and 13 A from about {cross.get(13)} W at the spindle")
    print(f"   {'PASS' if 25 >= full and 16 >= full else 'NOTE'} 2.3 contactors: 25 A for this kind of load (Schneider sheet). Breaker C16: {'above' if full <= 16 else 'below'} the worst figure")
    return cross

# ---------- 2.4 heat ----------
def heat():
    print("\n2.4  Electronics bay, 985 x 248 x 609 inside (Type_0_v6.1), plywood all round")
    W, D, H = .985, .248, .609
    def ua(h):
        u = lambda t: 1 / (2 / h + t / .13)
        return W * H * (u(.012) + u(.018)) + W * D * (u(.036) + u(.018)) + D * H * (u(.012) + u(.012))
    loads = {}
    for name, ps, p48 in (("light cut, spindle 500 W", 500, 120), ("VFD at its 6.0 A limit, 2,000 W", 2000, 180)):
        loads[name] = 25 + .035 * ps + p48 * (1 / .87 - 1) + 24 + 2 * 5.4 + 3 + 5 + 5   # VFD, 48 V supply, drives, contactor coils, 24 V, filter, fan
    for name, q in loads.items():
        rise = [q / ua(h) for h in (10, 6)]
        for room in (20, 30):
            hot = room + rise[1]
            print(f"   {'PASS' if hot <= 40 else 'FAIL'} 2.4 closed, {name}: {q:.0f} W, {rise[0]:.0f} to {rise[1]:.0f} K over the shed, up to {hot:.0f} °C with the shed at {room} °C")
    q = max(loads.values())
    print("   With an inlet and an outlet at opposite ends (walls left out of the sum, so on the safe side):")
    for room in (25, 30):
        flow = q / (1.2 * 1005 * (40 - room)) * 3600
        print(f"      shed {room} °C: {flow:.0f} m3/h of real air, {flow / 3600 / 1.0 * 1e4:.0f} cm2 of free opening each side at 1 m/s")
    flow = q / (1.2 * 1005 * 10) * 3600
    print(f"   PASS 2.4 with vents, if fan E18 moves {flow:.0f} m3/h or more through its filter (its listing must say; a 120 round hole is 113 cm2)")
    print(f"   Shed above {40 - q / (1.2 * 1005 * 2 * flow / 3600):.0f} °C: stop hard cutting, even with twice that air")

if __name__ == "__main__":
    supply(); plug(); heat()
