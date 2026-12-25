"""Checks docs/v6-wire-list.csv, one row per core (docs/must-verify.md 2.5). Run: python -X utf8 tools/twin/wires.py
state: ok | check (read on the part) | fix B (waits for the owner's yes) | gap (something is missing) | later (not in the first build)"""
import csv, re
from collections import Counter, defaultdict
import hal_sim, safety_circuit as SC
ROOT = hal_sim.ROOT
STRIPS = {"0V", "N", "L-AUX", "24V-S", "24V-I", "PE", "PSU48", "BRK", "Y FRAME", "BACKPLATE"}      # bridged terminals, supply screws, earth stud
# highest continuous current, A. 1.5 mm2: BS 7671 table 4D1A, 17.5 A in trunking at 30 C, x 0.87 for a 40 C bay = 15.2. Flex E35: 16 A.
# These and the small sizes are from memory, not opened: check them before wiring.
LIMIT = {.13: 1, .25: 3, .5: 6, .75: 6, .82: 8, 1.5: 15.2, 4: 28}
ok_all = True


def say(ok, text, bad=()):
    global ok_all
    ok_all &= bool(ok)
    print(f"   {'PASS' if ok else 'FAIL'} {text}")
    for b in bad: print(f"        {b}")


def groups(pairs, ends):
    """nets as a set of groups of the contact ends that touch each other"""
    up = {}
    def top(x):
        while up.setdefault(x, x) != x: x = up[x]
        return x
    for a, b in pairs: up[top(a)] = top(b)
    g = defaultdict(set)
    for e in ends: g[top(ends[e])].add(e)
    return {frozenset(v) for v in g.values()}


def main():
    rows = list(csv.DictReader(open(ROOT / "docs/v6-wire-list.csv", encoding="utf-8")))
    now = [r for r in rows if r["state"] != "later"]
    end = lambda r: (f"{r['from']}:{r['from_pin']}", f"{r['to']}:{r['to_pin']}")
    name = lambda r: f"{r['run']} {end(r)[0]} to {end(r)[1]}"
    runs = set(re.findall(r"^\| (C\d\d)\b", (ROOT / "docs/v6-cable-schedule.md").read_text(encoding="utf-8"), re.M)) | {"C51", "C52", "C53"}
    print(f"{len(now)} wires and cores for the first build, {len(rows) - len(now)} runs for later. States: {dict(Counter(r['state'] for r in rows))}")
    miss = sorted(runs ^ {r["run"] for r in rows})
    say(not miss, "every run of the cable schedule is in the list", miss)
    bad = [name(r) for r in now if any(r[k] in ("", "?") for k in r if k not in ("note", "cable")) or not re.fullmatch(r"\d+(\.\d+)?", r["length_m"])]
    say(not bad, "two ends, a pin, a size, a length and a part on every wire", bad)
    full = Counter(e for r in now for e in end(r))
    bad = [f"{e}: {n} wires" for e, n in full.items() if n > 2 and e.split(":")[0] not in STRIPS]
    say(not bad, "no terminal with more than two wires", bad)
    bad = [f"{name(r)}: {r['amps']} A on {r['mm2']} mm2" for r in now if r["mm2"] not in ("own", "?") and float(r["amps"]) > LIMIT[float(r["mm2"])]]
    say(not bad, "every wire is thick enough for its fuse or load", bad)

    # Mesa pins against the LinuxCNC files
    text = (hal_sim.CFG / "hm2.hal").read_text(encoding="utf-8")
    ins, outs = hal_sim.board_pins(text)
    pin = {f"TB6-{n + 1}" if n < 16 else f"TB5-{n - 15}": s for n, (s, _) in ins.items()} | {f"TB6-{n + 17}": s for n, (s, _) in outs.items()}
    used = {}
    for r in now:
        for a, b in (end(r), end(r)[::-1]):
            if a.startswith("MESA:TB6") or a.startswith("MESA:TB5"): used[a[5:]] = (b, r)
    want = {"home-x": "X HOME", "home-y": "Y1 HOME", "home-y2": "Y2 HOME", "home-z": "Z HOME", "machine-power-ok": "K2:64", "alarm-x": "DRV X:ALM-", "alarm-y": "DRV Y1:ALM-",
            "alarm-y2": "DRV Y2:ALM-", "alarm-z": "DRV Z:ALM-", "coolant-flow-ok": "FLOW", "drive-enable-out": "ENA+", "z-brake-release": "K1:53", "pump-on": "PUMP RLY:A1"}
    bad = [f"{p}: LinuxCNC has {s}, the list has {used.get(p, ('nothing',))[0]}" for p, s in pin.items() if want[s] not in used.get(p, ("",))[0]]
    bad += [f"{p}: wired to {b}, not in LinuxCNC" for p, (b, r) in used.items() if p not in pin and r["state"] != "fix B"]
    joint = {"X": 0, "Y1": 1, "Z": 2, "Y2": 3}
    bad += [f"drive {d}: joint {j} is not on step channel {j}" for d, j in joint.items() if not re.search(rf"joint\.{j}\.motor-pos-cmd\s+=>.*stepgen\.0{j}\.position-cmd", text)]
    for r in now:
        if r["run"] == "C54" and "SCREEN" not in r["to"]:
            d = r["to"][4:]; right = 6 * joint[d] + ("PUL-", "PUL+", "DIR-", "DIR+").index(r["to_pin"]) + 2
            if r["from_pin"] != f"TB2-{right}": bad.append(name(r))
    say(not bad, f"{len(pin)} inputs and outputs and 4 step channels go where LinuxCNC expects them", bad)

    # the safety chain, wire for wire, against the circuit that passed in safety_circuit.py
    con = {"K3": ("K3", 11, 14), "estop a": ("E-STOP", 11, 12), "estop b": ("E-STOP", 21, 22), "reset a": ("RESET", 13, 14), "reset b": ("RESET", 23, 24)}
    for k in ("K1", "K2"): con |= {k + " hold": (k, 13, 14), k + " block 1": (k, 53, 54), k + " block 2": (k, 63, 64), k + " NC": (k, 21, 22)}
    for a, d in (("x", "X"), ("y", "Y1"), ("z", "Z"), ("y2", "Y2")): con["alarm " + a] = ("DRV " + d, "ALM+", "ALM-")
    load = {"K1": ("K1", "A1", "A2"), "K2": ("K2", "A1", "A2"), "K3": ("K3", "A1", "A2"), "brake": ("Z BRAKE", "red", "black"), "ENA": ("DRV X", "ENA+", "ENA-")}
    fixed = {"V24": "HDR:+V", "GND": "HDR:-V", "OUT0": "MESA:TB6-17", "OUT1": "MESA:TB6-18", "OUT3": "MESA:TB6-20", "IN3": "MESA:TB6-4", "IN17": "MESA:TB5-2",
             "IN4": "MESA:TB6-5", "IN5": "MESA:TB6-6", "IN6": "MESA:TB6-7", "IN16": "MESA:TB5-1"}
    sim, real = {k: k for k in fixed}, dict(fixed)
    circ = SC.circuit(SC.VARIANTS[SC.BEST])
    for n, a, b, _ in circ:
        kind, nm = n.split(":", 1); t = (con if kind == "c" else load if kind == "L" else {}).get(nm)
        if t:
            for i, x in ((1, a), (2, b)): sim[n + str(i)] = x; real[n + str(i)] = f"{t[0]}:{t[i]}"
        elif kind != "w" and not nm.startswith("in"): print("        not compared:", n)
    same = {"MESA:TB1-1": "V24", "MESA:TB3-21": "V24", "MESA:TB1-6": "GND", "MESA:TB3-23": "GND", "TVS E25:1": "brake1", "TVS E25:2": "brake2"}   # points the
    for d in ("Y1", "Y2", "Z"): same |= {f"DRV {d}:ENA+": "ENA1", f"DRV {d}:ENA-": "ENA2"}      # simulation has only once
    for p, k in same.items():
        k = next(x for x in sim if x == k or x.endswith(":" + k)); sim[p] = sim[k]; real[p] = p
    def compare(rs):
        net = lambda e: e.split(":")[0] if e.split(":")[0] in STRIPS - {"PSU48", "BRK"} else e
        wires = [tuple(map(net, end(r))) for r in rs] + [(f"FUSE:F{i} in", f"FUSE:F{i} out") for i in range(1, 5)]
        return groups([(a, b) for n, a, b, _ in circ if n.startswith("w:")], sim) ^ groups(wires, real)
    diff = compare(now)
    say(not diff, f"the safety chain is the circuit that passed the 1,059 runs ({len(sim)} points compared)", [" + ".join(sorted(g)) for g in diff])
    chain = [r for r in now if r["run"] in ("C20", "C21", "C30", "C55") and "RED" not in r["from"]]
    seen = [r for r in chain if compare([x for x in now if x is not r])]
    swaps = [(a, b) for i, a in enumerate(chain) for b in chain[i + 1:] if a["to"] != b["to"] or a["to_pin"] != b["to_pin"]]
    missed = 0
    for a, b in swaps:      # the far ends of two wires changed over
        x, y = dict(a, to=b["to"], to_pin=b["to_pin"]), dict(b, to=a["to"], to_pin=a["to_pin"])
        missed += not compare([r for r in now if r is not a and r is not b] + [x, y])
    print(f"        (test of the test: with one wire taken out it notices {len(seen)} of {len(chain)}. Not noticed: the coolant pump relay's own two:)")
    print(f"        (with two wires changed over it notices {len(swaps) - missed} of {len(swaps)}; the others carry the same signal, or are the pump relay's)")
    for r in chain:
        if r not in seen: print("          ", name(r))

    # what to buy
    print("   Wire needed, each cable counted once:")
    need, done = defaultdict(float), set()
    for r in now:
        k = r["cable"] or id(r)
        if k not in done: done.add(k); need[r["part"], r["colour"] if r["part"].startswith("E13 1.5") else ""] += float(r["length_m"]) if r["length_m"] != "?" else 0
    for (p, c), v in sorted(need.items()): print(f"        {v:5.1f} m  {p} {c}")
    # E13 1.5 mm2: a 10 m reel, plus 2 m of the E35 flex stripped into brown, blue and green-yellow
    have = {"E13 18 AWG": 10, "E13 1.5 mm2": 10 + 6, "E35 flex": 5, "S04": 5, "E38": 5, "E35 4 mm2": 6}
    tot = defaultdict(float)
    for (p, _), v in need.items(): tot[p] += v
    bad = [f"{p}: needs {tot[p]:.1f} m, bought {h} m" for p, h in have.items() if tot[p] > h] + [f"{p[12:]}: {v:.1f} m needed" for p, v in tot.items() if p.startswith("NOT")]
    say(not bad, "all the wire is in the parts list", bad)
    blocks = {s: -(-sum(1 for r in now for e in (r["from"], r["to"]) if e == s) // 2) for s in ("0V", "N", "L-AUX", "24V-S", "24V-I")}
    print(f"        terminal blocks: {blocks}, {sum(blocks.values())} in all")
    for st in ("gap", "check"):
        got = Counter((r["run"], r["note"]) for r in now if r["state"] == st)
        print(f"   {'Something missing' if st == 'gap' else 'To read on the part or to draw'}:")
        for (run, note), n in got.items(): print(f"        {run} ({n}): {note}")
    return 0 if ok_all else 1


if __name__ == "__main__":
    raise SystemExit(main())
