"""Runs the logic of the real LinuxCNC HAL files (linuxcnc/type0/) without LinuxCNC.

Only the realtime logic parts that machine.hal uses are built in; anything else in the files is
kept as a named signal that the caller sets or reads. Part behaviour follows the LinuxCNC 2.9
manual pages. Used by safety_circuit.py (task 40, docs/must-verify.md 1.1). Self-test: run this file.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CFG = ROOT / "linuxcnc" / "type0"
OUTS = {"estop_latch": ("ok-out", "fault-out"), "logic": ("or", "and"), "timedelay": ("out",), "not": ("out",),
        "and2": ("out",), "or2": ("out",), "xor2": ("out",), "oneshot": ("out",),
        "sum2": ("out",), "wcomp": ("out", "under", "over")}


def read_ini(path=CFG / "type0.ini"):
    d, sec = {}, ""
    for l in path.read_text(encoding="utf-8").splitlines():
        l = l.strip()
        if l.startswith("["):
            sec = l.strip("[]")
        elif "=" in l and not l.startswith("#"):
            k, v = l.split("=", 1)
            d[sec, k.strip()] = v.strip()
    return d


INI_NAME = re.compile(r"\[([^\]]*)\](?:\(([^)]*)\)|([0-9A-Za-z._-]*))")


def fill_ini(l, ini):
    """[SEC]NAME and [SEC](NAME) as halcmd does it (halcmd.c:721-815): without round brackets, dots,
    dashes and underscores belong to the name. A name that is not in the INI file stops LinuxCNC."""
    def one(m):
        k = m[1], m[2] if m[2] is not None else m[3]
        if k not in ini:
            raise ValueError(f"Ini variable '[{k[0]}]{k[1]}' not found, LinuxCNC stops here: {l}")
        return ini[k]
    return INI_NAME.sub(one, l)


def parse(text, ini):
    """-> parts {name: (kind, personality)}, order [names], pin2sig, params {pin: value}"""
    parts, order, pin2sig, params = {}, [], {}, {}
    seen_kind = set()
    for raw in text.splitlines():
        l = raw.split("#", 1)[0].strip()
        if not l:
            continue
        l = fill_ini(l, ini)
        w = l.split()
        if w[0] == "loadrt" and w[1] in OUTS:
            if w[1] in seen_kind:
                raise ValueError(f"'loadrt {w[1]}' twice: LinuxCNC refuses that, add the name to the first line")
            seen_kind.add(w[1])
            a = dict(x.split("=", 1) for x in w[2:] if "=" in x)
            names = a["names"].split(",") if "names" in a else [w[1].replace("_", "-") + ".0"]
            pers = [int(p, 0) for p in a.get("personality", "0").split(",")]
            for i, n in enumerate(names):
                parts[n] = (w[1], pers[min(i, len(pers) - 1)])
        elif w[0] == "addf" and w[1] in parts:
            order.append(w[1])
        elif w[0] == "net":
            for p in w[2:]:
                if p not in ("=>", "<=", "<=>"):
                    if pin2sig.get(p, w[1]) != w[1]:
                        raise ValueError(f"pin {p} linked to two signals")
                    pin2sig[p] = w[1]
        elif w[0] == "setp":
            params[w[1]] = w[2]
    missing = set(parts) - set(order)
    if missing:
        raise ValueError(f"loaded but never run (no addf): {missing}")
    return parts, order, pin2sig, params


class Hal:
    def __init__(self, text, ini, dt=0.001):
        self.parts, self.order, self.pin2sig, par = parse(text, ini)
        self.dt, self.sig = dt, {s: False for s in self.pin2sig.values()}
        self.par = {k: float(v) for k, v in par.items() if re.fullmatch(r"-?[\d.]+", v)}
        self.st = {n: {"t": 0.0, "last": False, "on": False} for n in self.parts}
        self.ops = [(n, self.parts[n][0], self.parts[n][1], self.st[n]) for n in self.order]

    def _in(self, pin):
        s = self.pin2sig.get(pin)
        return self.sig[s] if s else bool(self.par.get(pin, 0))

    def _num(self, pin, default=0.0):
        s = self.pin2sig.get(pin)
        return float(self.sig[s]) if s else self.par.get(pin, default)

    def _out(self, pin, v):
        s = self.pin2sig.get(pin)
        if s:
            self.sig[s] = v

    def step(self):
        i, o, dt = self._in, self._out, self.dt
        for n, kind, pers, st in self.ops:
            if kind == "timedelay":
                x = i(n + ".in")
                if x == st["on"]:
                    st["t"] = 0.0
                else:
                    st["t"] += dt
                    if st["t"] >= self.par.get(n + (".on-delay" if x else ".off-delay"), 0) - 1e-9:
                        st["on"], st["t"] = x, 0.0
                o(n + ".out", st["on"])
            elif kind == "estop_latch":   # OK only on a rising reset with ok-in on and fault-in off
                ok, fault, rst = i(n + ".ok-in"), i(n + ".fault-in"), i(n + ".reset")
                if st["on"]:
                    st["on"] = ok and not fault
                elif ok and not fault and rst and not st["last"]:
                    st["on"] = True
                st["last"] = rst
                o(n + ".ok-out", st["on"]); o(n + ".fault-out", not st["on"])
            elif kind == "logic":
                v = [i(f"{n}.in-{k:02d}") for k in range(pers & 0xff)]
                if pers & 0x100: o(n + ".and", all(v))
                if pers & 0x200: o(n + ".or", any(v))
            elif kind == "not": o(n + ".out", not i(n + ".in"))
            elif kind == "and2": o(n + ".out", i(n + ".in0") and i(n + ".in1"))
            elif kind == "or2": o(n + ".out", i(n + ".in0") or i(n + ".in1"))
            elif kind == "xor2": o(n + ".out", i(n + ".in0") != i(n + ".in1"))
            elif kind == "sum2":
                o(n + ".out", self._num(n + ".in0") * self._num(n + ".gain0", 1.0) + self._num(n + ".in1") * self._num(n + ".gain1", 1.0) + self._num(n + ".offset"))
            elif kind == "wcomp":
                x, a, b = (self._num(f"{n}.{k}") for k in ("in", "min", "max"))
                o(n + ".out", a < x < b); o(n + ".under", x <= a); o(n + ".over", x >= b)
            elif kind == "oneshot":      # LinuxCNC's default: starts on the rising edge, a new edge starts it again
                was, left = getattr(self, "_shot", {}).get(n, (False, 0.0)); now = bool(self._num(n + ".in"))
                left = self._num(n + ".width") if now and not was else left - self.dt
                if not hasattr(self, "_shot"): self._shot = {}
                self._shot[n] = (now, left); o(n + ".out", left > 0)
            else: raise NotImplementedError(kind)


def board_pins(text):
    """hm2.hal -> inputs {n: (signal, inverted)}, outputs {n: (signal, inverted)}"""
    ins, outs, inv = {}, {}, {}
    for raw in text.splitlines():
        l = raw.split("#", 1)[0]
        for m in re.finditer(r"input-(\d\d)(-not)?\b", l):
            ins[int(m[1])] = (l.split()[1], bool(m[2]))
        m = re.search(r"output-(\d\d)-invert\s+(\d)", l)
        if m:
            inv[int(m[1])] = m[2] == "1"
        elif (m := re.search(r"output-(\d\d)\b", l)) and l.split()[0] == "net":
            outs[int(m[1])] = l.split()[1]
    return ins, {n: (s, inv.get(n, False)) for n, s in outs.items()}


if __name__ == "__main__":
    h = Hal("loadrt timedelay names=d\nloadrt estop_latch\naddf d t\naddf estop-latch.0 t\nsetp d.on-delay 0.003\n"
            "net a => d.in\nnet b d.out\nnet r => estop-latch.0.reset\nnet ok => estop-latch.0.ok-in\n"
            "net f => estop-latch.0.fault-in\nnet q estop-latch.0.ok-out\n", {})
    got = []
    h.sig["a"] = True
    for _ in range(4):
        h.step(); got.append(h.sig["b"])
    assert got == [False, False, True, True], got
    h.sig["r"] = True; h.step(); assert not h.sig["q"]           # reset without ok-in
    h.sig["ok"] = True; h.step(); assert not h.sig["q"]          # needs a new press
    h.sig["r"] = False; h.step(); h.sig["r"] = True; h.step(); assert h.sig["q"]
    h.sig["f"] = True; h.step(); h.sig["f"] = False; h.step(); assert not h.sig["q"]   # stays latched
    ini = read_ini()
    # INI names: the form hm2.hal had until 26 Dec 2026 must fail, as it does in halcmd
    old, new = "setp hm2_[HOSTMOT2]BOARD.0.watchdog.timeout_ns 5000000", "setp hm2_[HOSTMOT2](BOARD).0.watchdog.timeout_ns 5000000"
    try:
        parse(old, ini)
        raise SystemExit("FAIL the old line without round brackets was accepted")
    except ValueError as e:
        assert "[HOSTMOT2]BOARD.0.watchdog.timeout_ns" in str(e), e
    assert parse(new, ini)[3] == {"hm2_7i76e.0.watchdog.timeout_ns": "5000000"}
    assert fill_ini("a [A]B-C_D b=[A](B).x", {("A", "B-C_D"): "1", ("A", "B"): "2"}) == "a 1 b=2.x"
    print("PASS the old line [HOSTMOT2]BOARD.0. is refused, the new line [HOSTMOT2](BOARD).0. is accepted")
    text = {f: (CFG / f).read_text(encoding="utf-8") for f in ("hm2.hal", "machine.hal", "spindle.hal", "sim/sim_hw.hal", "sim/sim_spindle.hal")}
    real = parse("\n".join(text[f] for f in ("hm2.hal", "machine.hal", "spindle.hal")), ini)
    parse("\n".join(text[f] for f in ("sim/sim_hw.hal", "machine.hal", "sim/sim_spindle.hal")), ini)
    print("PASS every INI name in the real and the simulator HAL files is found")
    # a lost network link: e-stop within 2 ms, and it stays until the signal is gone AND reset is pressed again
    assert real[2]["hm2_7i76e.0.packet-error-exceeded"] == real[2]["fault-or.in-08"] == "link-lost"
    h = Hal(text["machine.hal"], ini)
    h.sig["machine-power-ok"] = True
    h.sig["link-lost"] = True; h.step(); h.sig["link-lost"] = False      # a false alarm at start-up, then gone
    for _ in range(3): h.step()
    assert not h.sig["any-fault"]
    h.sig["estop-reset"] = True; h.step(); assert h.sig["estop-ok"]      # does not block leaving e-stop
    h.sig["estop-reset"] = False; h.step()
    h.sig["link-lost"] = True; h.step(); h.step(); assert not h.sig["estop-ok"]
    h.sig["estop-reset"] = True; h.step(); h.step(); assert not h.sig["estop-ok"]   # reset while the link is lost
    h.sig["link-lost"] = False; h.step(); h.step(); assert not h.sig["estop-ok"]    # link back: still latched
    h.sig["estop-reset"] = False; h.step(); h.sig["estop-reset"] = True; h.step(); assert h.sig["estop-ok"]
    print("PASS lost link: e-stop in 2 cycles, latched; a short false alarm at start-up does not block reset")
    ins, outs = board_pins(text["hm2.hal"])
    homes = {n: ins.get(n) for n in (0, 1, 2, 15)}
    ok = homes == {0: ("home-x", True), 1: ("home-y", True), 2: ("home-z", True), 15: ("home-y2", True)}
    print("PASS" if ok else "FAIL", "1.3 (part): the four home inputs are inverted and on the pins of electrical.md")
    print("PASS self-test; inputs", {n: s for n, (s, _) in sorted(ins.items())}, "outputs", outs)
    raise SystemExit(0 if ok else 1)
