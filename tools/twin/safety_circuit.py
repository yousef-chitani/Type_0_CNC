"""Safety circuit of docs/electrical.md section 2 in every fault state (docs/must-verify.md 1.1, 1.2).

The circuit is a list of named wires, contacts and loads, solved as a resistor network each
millisecond, so back-feeding through a broken 0 V wire shows up. The logic is the real machine.hal
and hm2.hal (hal_sim.py). Design: docs/superpowers/specs/2026-12-25-digital-twin-part1-electronics-design.md
Run: python -X utf8 tools/twin/safety_circuit.py [-v]     exit code 0 = the recommended circuit passes
"""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from hal_sim import CFG, Hal, board_pins, read_ini

# Schneider LC1D09BD sheet (farnell.com/datasheets/3449660.pdf): coil 5.4 W at 24 V, closing 53.55 to 72.45 ms,
# opening 16 to 24 ms, drop-out 0.1 to 0.25 Uc, 1 NO + 1 NC mechanically linked, NC is a mirror contact.
R_COIL, T_CLOSE, T_OPEN = 24**2 / 5.4, (0.0536, 0.0725), 0.024
PULL, DROP = 0.7 * 24, 0.1 * 24        # pull-in 0.7 Uc: usual for this range, ASSUMED
R_BRAKE = 24 / 0.19                    # 0.19 A, electrical.md
R_IN, IN_ON, IN_OFF = 10e3, 14.4, 9.6  # 7I76EU manual p. 19
OUT_MAX = 0.5                          # A per output, 7I76EU manual p. 85
R_RELAY = 24 / 0.009                   # small interface relay, about 9 mA: ASSUMED
R_ENA = 2400.0                         # ASSUMED, only its on or off matters
LINK_LOST = 0.005                      # 5 lost packets in a row: hm2_eth.c:871-885, limit 10, step 2 (1532, 1540)
TASK_LAG = 0.110                       # LinuxCNC [EMCIO] CYCLE_TIME 0.100 + [TASK] 0.010: slowest reaction
DRIVE_BOOT = 1.0                       # s from 48 V to "healthy": ASSUMED
BRAKE_HOLDS = 0.2 * 24                 # below this the brake is taken as gripping: ASSUMED
DT = 0.001
AXES = {"x": 4, "y": 5, "z": 6, "y2": 16}

BEST = "as it is now: fix B, alarms that read healthy = on, enable inverted (D-515)"
T0 = -1.0                              # LinuxCNC starts here; reset is first pressed at 0.5
VARIANTS = {  # name: options
    "before D-515": dict(),
    "A: OUT3 feeds channel 1": dict(out3="ch1", weld=True, ena_inv=True),
    "B: OUT3 and a relay feed both channels": dict(out3="relay", weld=True, ena_inv=True),
    "B, enable output not inverted": dict(out3="relay", weld=True),
    BEST: dict(out3="relay", weld=True, alm_safe=True, ena_inv=True),
    # wrong on purpose: the check must catch these
    "wrong: one e-stop contact": dict(out3="relay", weld=True, alm_safe=True, ena_inv=True, one_es=True),
    "wrong: brake straight from OUT1": dict(out3="relay", weld=True, alm_safe=True, ena_inv=True, bare_brake=True),
    "wrong: OUT3 follows e-stop OK": dict(out3="relay", weld=True, alm_safe=True, ena_inv=True, lock=True),
    "wrong: NC contacts in the reset wires": dict(out3="relay", weld=True, alm_safe=True, ena_inv=True, cross=True),
    "wrong: lost link not wired to the fault": dict(out3="relay", weld=True, alm_safe=True, ena_inv=True, no_link=True),
}


def hal_texts(o):
    """The real files, which hold fix B since D-515; the other variants have parts of it taken out again."""
    m = (CFG / "machine.hal").read_text(encoding="utf-8")
    b = (CFG / "hm2.hal").read_text(encoding="utf-8")
    p = "hm2_[HOSTMOT2](BOARD).0.7i76.0.0."
    def rep(t, a, c):
        assert t.count(a) == 1, (t.count(a), a)
        return t.replace(a, c)
    if o.get("no_link"):
        m = rep(m, "net link-lost        => fault-or.in-08", "")
    if not o.get("weld"):
        b = rep(rep(b, f"net both-dropped-out <= {p}input-17", ""), f"net pc-alive         => {p}output-03", "")
    if o.get("lock"):
        b = rep(b, f"net pc-alive         => {p}output-03", f"net estop-ok => {p}output-03")
    if not o.get("alm_safe"):
        for n in AXES.values():
            b = rep(b, f"input-{n:02d}-not\n", f"input-{n:02d}\n")
    if not o.get("ena_inv"):
        b = rep(b, "output-00-invert 1", "output-00-invert 0")
    return m, b


def circuit(o):
    e = []   # (name, node, node, ohms): "w" wires, "c" contacts, "L" loads
    w = lambda n, a, b: e.append(("w:" + n, a, b, 0.02))
    c = lambda n, a, b: e.append(("c:" + n, a, b, 0.05))
    L = lambda n, a, b, r: e.append(("L:" + n, a, b, r))
    relay = o.get("out3") == "relay"
    if relay:
        w("relay coil +", "OUT3", "r1"); L("K3", "r1", "r2", R_RELAY); w("relay coil 0V", "r2", "GND")
        w("relay feed", "V24", "r3"); c("K3", "r3", "r4"); w("relay out", "r4", "P")
    for k, other, s in (("K1", "K2", "a"), ("K2", "K1", "b")):
        src = "P" if relay else ("OUT3" if k == "K1" else "V24")
        if o.get("one_es") and k == "K2":
            w("K2 estop feed", "Ka2", "Kb2")
        else:
            w(k + " estop feed", src, f"K{s}1"); c("estop " + s, f"K{s}1", f"K{s}2")
        start = f"K{s}2"
        if o.get("cross"):
            c(other + " NCx", f"K{s}2", f"K{s}x"); start = f"K{s}x"
        c("reset " + s, start, f"K{s}3"); w(k + " reset to coil", f"K{s}3", f"K{s}A1")
        w(k + " hold feed", f"K{s}2", f"K{s}13"); c(k + " hold", f"K{s}13", f"K{s}14"); w(k + " hold to coil", f"K{s}14", f"K{s}A1")
        L(k, f"K{s}A1", f"K{s}A2", R_COIL); w(k + " coil 0V", f"K{s}A2", "GND")
    if o.get("bare_brake"):
        w("brake feed", "OUT1", "b5")
    else:
        w("brake feed", "OUT1", "b1"); c("K1 block 1", "b1", "b2"); w("brake K1-K2", "b2", "b3"); c("K2 block 1", "b3", "b4"); w("brake +", "b4", "b5")
    L("brake", "b5", "b6", R_BRAKE); w("brake 0V", "b6", "GND")
    w("power OK feed", "V24", "p1"); c("K1 block 2", "p1", "p2"); w("power OK K1-K2", "p2", "p3"); c("K2 block 2", "p3", "p4"); w("IN3", "p4", "IN3")
    w("weld feed", "V24", "q1"); c("K1 NC", "q1", "q2"); w("weld K1-K2", "q2", "q3"); c("K2 NC", "q3", "q4"); w("IN17", "q4", "IN17")
    for a, n in AXES.items():
        w(f"alarm {a} feed", "V24", f"al{a}1"); c(f"alarm {a}", f"al{a}1", f"al{a}2"); w(f"alarm {a} IN{n}", f"al{a}2", f"IN{n}")
    w("enable", "OUT0", "e1"); L("ENA", "e1", "e2", R_ENA); w("enable 0V", "e2", "GND")
    for n in (3, 17, *AXES.values()):
        L(f"in{n}", f"IN{n}", "GND", R_IN)
    return e


class Net:
    def __init__(self, el):
        self.el, self.memo = el, {}
        nodes = sorted({n for x in el for n in x[1:3]} - {"GND", "V24"} | {"OUT0", "OUT1", "OUT3"})
        self.ix = {n: i for i, n in enumerate(nodes)}

    def solve(self, open_, live, outs):
        """open_: frozenset of element names that do not conduct. -> {node: V}"""
        key = (open_, live, outs)
        if key not in self.memo:
            n = len(self.ix); G = np.eye(n) * 1e-9; I = np.zeros(n); vs = 24.0 if live else 0.0
            el = [x for x in self.el if x[0] not in open_]
            el += [("o", "V24", f"OUT{k}", 0.1) for k, on in zip((0, 1, 3), outs) if on and live]
            for _, a, b, r in el:
                g = 1 / r
                for p, q in ((a, b), (b, a)):
                    if p in self.ix:
                        i = self.ix[p]; G[i, i] += g
                        if q in self.ix: G[i, self.ix[q]] -= g
                        elif q == "V24": I[i] += g * vs
            v = np.linalg.solve(G, I)
            d = {k: float(v[i]) for k, i in self.ix.items()}; d["GND"], d["V24"] = 0.0, vs
            self.memo[key] = d
        return self.memo[key]


def run(variant, fault=None, when=T0, scen="estop", t1=T_CLOSE[0], t2=T_CLOSE[1], end=9.5):
    """One run. scen: estop (pressed 3.2 to 3.8) or pc / link (dead 2.6 to 3.2). Fault from `when` to 5.9."""
    o = VARIANTS[variant]
    m, b = hal_texts(o)
    ini, (ins, outs) = read_ini(), board_pins(b)
    net = Net(circuit(o)); names = [x[0] for x in net.el]; loads = {x[0][2:]: x[1:3] for x in net.el if x[0][0] == "L"}
    hal = Hal(m, ini, DT); hal.sig.update({"coolant-flow-ok": True, "vfd-comm-ok": True})
    K = {"K1": 0.0, "K2": 0.0}; tc = {"K1": t1, "K2": t2}; k3 = False
    phys = (False, False, False); rd = {n: False for n in ins}; on = False; off_t = 0.0; boot = 0.0; bite = False
    was_in = False; bad = longest = 0.0; imax = {0: 0.0, 1: 0.0, 3: 0.0}
    log, flags = {}, {"estop_window": False, "refuse_window": False, "pc_window": False}
    kind, what = (fault.split("=", 1) + [""])[:2] if fault else ("", "")
    for step in range(int((end - T0) / DT)):
        t = T0 + step * DT
        f = bool(fault) and when <= t < 5.9
        press = 0.5 <= t < 0.8 or 4.5 <= t < 4.8 or 7.3 <= t < 7.6 or (f and kind == "jam")
        es = (scen == "estop" and 3.2 <= t < 3.8) or 5.95 <= t < 6.2
        dead = 2.6 <= t < 3.2 if scen in ("pc", "link") else False
        live = not (f and kind == "24V lost")
        # contacts
        if f and kind == "weld" and K[what] >= 1: K[what] = 2.0        # held in until repaired
        elif not (f and kind == "weld") and K.get(what, 0) == 2.0: K[what] = 1.0
        closed = {"estop a": not es, "estop b": not es, "reset a": press, "reset b": press, "K3": k3}
        for k in K:
            no, nc = K[k] >= 1, K[k] < 0.6
            closed.update({k + " hold": no, k + " block 1": no, k + " block 2": no, k + " NC": nc, k + " NCx": nc})
        mains = K["K1"] >= 1 and K["K2"] >= 1
        v48 = mains and not (f and kind == "48V lost")
        boot = boot + DT if v48 else 0.0
        healthy = boot >= DRIVE_BOOT
        for a in AXES: closed["alarm " + a] = healthy if o.get("alm_safe") else False
        if f and kind == "stuck open": closed[what] = False
        if f and kind == "stuck closed": closed[what] = True
        open_ = {n for n in names if n[0] == "c" and not closed[n[2:]]}
        if f and kind == "broken wire": open_.add("w:" + what)
        ph = list(phys)
        if f and kind == "output stuck on": ph[{"OUT0": 0, "OUT1": 1, "OUT3": 2}[what]] = True
        v = net.solve(frozenset(open_), live, tuple(ph))
        u = {k: v[a] - v[c] for k, (a, c) in loads.items()}
        if live:
            for k, i in zip((0, 1, 3), ph):
                if i: imax[k] = max(imax[k], (24.0 - v[f"OUT{k}"]) / 0.1)
        for k in K:
            if K[k] == 2.0: continue
            if K[k] >= 1: K[k] = K[k] if u[k] > DROP and K[k] <= 1 else K[k] + 1 / (T_OPEN / DT)   # 1 to 2 (excl.) = opening
            else: K[k] = min(1.0, K[k] + DT / tc[k]) if u[k] >= PULL else max(0.0, K[k] - DT / 0.01)
            if 1.99 <= K[k] < 2.0 or (K[k] > 1 and K[k] + 1e-9 >= 2.0): K[k] = 0.55
        if "K3" in u: k3 = u["K3"] > (DROP if k3 else PULL)
        free = u["brake"] > BRAKE_HOLDS
        ena = v48 and healthy and not u["ENA"] > 4.5          # 24 V on ENA = drive off (CL57T manual V3.0)
        bad = bad + DT if free and not ena else 0.0
        longest = max(longest, bad)
        # LinuxCNC
        if scen == "pc" and abs(t - 3.2) < DT / 2:            # PC started again
            hal = Hal(m, ini, DT); hal.sig.update({"coolant-flow-ok": True, "vfd-comm-ok": True}); on = False
        if scen == "link" and dead:
            bite = True
            if t >= 2.6 + LINK_LOST: hal.sig["link-lost"] = True      # the driver keeps it on until LinuxCNC is restarted
        if scen == "link" and abs(t - 3.6) < DT / 2:          # link back, LinuxCNC started again to clear the watchdog
            hal = Hal(m, ini, DT); hal.sig.update({"coolant-flow-ok": True, "vfd-comm-ok": True}); on = False; bite = False
        if not (scen == "pc" and dead):
            if not dead:
                for n, (s, inv) in ins.items():
                    if f"IN{n}" in v: rd[n] = v[f"IN{n}"] > (IN_OFF if rd[n] else IN_ON)
                    if n not in (0, 1, 2, 7, 15): hal.sig[s] = rd[n] != inv
                hal.sig["board-fault"] = bite
            hal.sig["estop-reset"] = any(c <= t < c + 0.05 for c in (1.9, 5.65, 8.8))
            ok = hal.sig["estop-ok"]
            off_t = 0.0 if ok else off_t + DT
            if off_t >= TASK_LAG: on = False
            if any(abs(t - c) < DT / 2 for c in (2.0, 5.75, 8.9)) and ok: on = True
            hal.sig["x-enable"] = hal.sig["machine-is-on"] = on
            nxt = tuple((hal.sig.get(outs[n][0], False) != outs[n][1]) if n in outs else False for n in (0, 1, 3))
            hal.step()
        phys = (False, False, False) if dead or bite else nxt
        # windows and marks
        if 3.45 <= t < 4.5 and (mains or (free and t < 4.5)): flags["estop_window"] = flags["estop_window"] or (mains or free)
        if 4.5 <= t < 5.9 and mains: flags["refuse_window"] = True
        if 2.8 <= t < 4.5 and mains: flags["pc_window"] = True
        if 3.45 <= t < 3.79 and (mains or free): flags["pressed"] = True
        for mk in (2.55, 3.1, 3.7, 4.4, 5.85, 9.4):
            if abs(t - mk) < DT / 2:
                log[mk] = dict(mains=mains, on=on, free=free, ena=ena, ok=hal.sig["estop-ok"], alive=phys[2], in3=rd.get(3), in17=rd.get(17))
    good = lambda x: x["mains"] and x["on"] and x["free"] and x["ena"]
    return dict(variant=variant, fault=fault, when=when, scen=scen, start=good(log[2.55]), end=good(log[9.4]), longest=longest,
                marks=log, flags=flags, imax=imax, t=(t1, t2))


def faults(o):
    n = [x[0] for x in circuit(o)]
    f = ["broken wire=" + x[2:] for x in n if x[0] == "w"]
    f += [f"stuck {s}={x[2:]}" for x in n if x[0] == "c" and not x.startswith("c:alarm") for s in ("open", "closed")]
    f += ["weld=K1", "weld=K2", "output stuck on=OUT1", "output stuck on=OUT3", "24V lost=", "48V lost=", "jam=reset button"]
    return f


# Faults the recommended circuit does not cure, with the reason they are accepted. Printed, never hidden.
LIMITS = {
    "jam=reset button": "a jammed reset button brings the mains back when the e-stop is released; nothing moves until e-stop reset and machine on are clicked on screen",
    "output stuck on=OUT1": "a failed brake output frees the brake while the machine is only switched off on screen; the e-stop still grips it",
    "output stuck on=OUT3": "a failed 'PC alive' output or relay means a dead PC no longer cuts the mains; the e-stop still does",
    "stuck closed=K3": "as OUT3",
    "broken wire=enable": "a broken enable wire leaves the drives holding when the machine is off: safe, but nobody is told",
}


def limit(text):
    return next((k for k in LIMITS if k in text), None)


def job(a):
    return run(*a[:4], **a[4])


def judge(variant, rs):
    """-> {rule: [failures]}, notes"""
    base = next(r for r in rs if r["fault"] is None and r["scen"] == "estop")
    R = {k: [] for k in ("1 normal start", "2 e-stop", "3 PC or link dead", "3b the same with one other fault", "3c dead link shows on screen",
                         "4 welded contactor", "5 broken wire", "5b brake free, drives dead", "6 no lock-out")}
    notes = []
    for r in rs:
        f, tag = r["fault"], f"{r['fault']}{' from the start' if r['when'] == T0 else ''}"
        if f is None:
            tag = 'no fault'
            if not r["start"]: R["1 normal start"].append(f"{r['scen']}, contactors {r['t'][0]*1000:.0f}/{r['t'][1]*1000:.0f} ms")
        if r["scen"] == "estop":
            if r["flags"].get("pressed"): R["2 e-stop"].append(tag)
            elif r["flags"]["estop_window"]: R["2 e-stop"].append(tag + ": mains back on release, no reset pressed")
        elif base["start"]:
            if f is None and r["scen"] == "link" and (r["marks"][3.1]["ok"] or r["marks"][3.1]["on"]):
                R["3c dead link shows on screen"].append("LinuxCNC still says e-stop OK or machine on, 0.5 s after the link died")
            if r["flags"]["pc_window"]: R["3 PC or link dead" if f is None else "3b the same with one other fault"].append(f"{r['scen']} dead" + (f" + {tag}" if f else ""))
        if f and f.startswith("weld") and r["when"] > T0 and r["scen"] == "estop" and r["flags"]["refuse_window"]: R["4 welded contactor"].append(f)
        if f and f.startswith("broken wire") and base["start"] and r["scen"] == "estop":
            if all(r["marks"][k] == base["marks"][k] for k in r["marks"]): R["5 broken wire"].append(tag + ": nobody notices")
        if r["longest"] > 0.15: R["5b brake free, drives dead"].append(f"{tag} ({r['longest']*1000:.0f} ms)")
        if not r["end"]: R["6 no lock-out"].append(f"{r['scen']}, {tag}")
    if not base["start"]:
        for k in ("3 PC or link dead", "3b the same with one other fault", "3c dead link shows on screen", "4 welded contactor", "5 broken wire"): R[k] = ["not shown: the machine never starts"]
    return R, base


def main():
    verbose = "-v" in sys.argv
    jobs = []
    for v, o in VARIANTS.items():
        for t1 in T_CLOSE:
            for t2 in T_CLOSE: jobs.append((v, None, T0, "estop", dict(t1=t1, t2=t2)))
        jobs += [(v, None, T0, s, {}) for s in ("pc", "link")]
        fs = faults(o) if not v.startswith("wrong") else ["stuck closed=estop a", "output stuck on=OUT1", "weld=K1"]
        jobs += [(v, f, w, "estop", {}) for f in fs for w in (T0, 2.3)] + [(v, f, 2.3, "pc", {}) for f in fs]
    with ProcessPoolExecutor(12) as ex:
        res = list(ex.map(job, jobs, chunksize=8))
    verdict, seen = {}, {}
    for v in VARIANTS:
        R, base = judge(v, [r for r in res if r["variant"] == v])
        seen[v] = {(k, limit(x) or x) for k, bad in R.items() for x in bad}
        lim = {limit(x) for bad in R.values() for x in bad} - {None} if v == BEST else set()
        if v == BEST: R = {k: [x for x in bad if not limit(x)] for k, bad in R.items()}
        verdict[v] = R
        if v == BEST: lims = lim
        print(f"\n=== {v}   (highest output current: OUT1 {base['imax'][1]:.2f} A, OUT3 {base['imax'][3]:.3f} A of {OUT_MAX} A allowed)")
        for k, bad in R.items():
            print(f"  {'FAIL' if bad else 'PASS'} {k}" + ("" if not bad else ": " + "; ".join(sorted(set(bad))[: None if verbose else 5]) + (f"; and {len(set(bad)) - 5} more" if len(set(bad)) > 5 and not verbose else "")))
    print("\nLimits of the recommended circuit, not cured:")
    for k in sorted(lims): print(f"  LIMIT {k}: {LIMITS[k]}")
    caught = all(seen[v] - seen[BEST] for v in VARIANTS if v.startswith("wrong"))   # an accepted limit both have does not count
    print(f"\n{'PASS' if caught else 'FAIL'} each circuit that is wrong on purpose fails in a way the recommended one does not ({len(jobs)} runs)")
    a, b, best = (list(verdict)[i] for i in (1, 2, 4))
    print("\nLines of docs/must-verify.md")
    print("  NOTE 1.1 the circuit before D-515 could not start")
    print(f"  {'PASS' if not any(verdict[best].values()) and caught else 'FAIL'} 1.1 the circuit and the LinuxCNC files as they are now (simulated, not wired)")
    print(f"  {'PASS' if 24 / R_COIL <= OUT_MAX else 'FAIL'} 1.2 one coil takes {24 / R_COIL:.3f} A of the {OUT_MAX} A a Mesa output may give; both would take {48 / R_COIL:.2f} A")
    return 0 if caught and not any(verdict[best].values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
