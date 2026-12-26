"""Checks the names and nets of hm2.hal and the other real HAL files without a board.

Checks 1 and 2 of docs/superpowers/specs/2026-12-26-hm2-hal-check.md. Names copied from the LinuxCNC 2.9
source (VERSION 2.9.10, read 26 Dec 2026); file and line stand beside each.

    python -X utf8 tools/twin/hm2_names.py [--list] [folder with the HAL files]
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = "hm2_7i76e.0."             # hm2_eth.c:1171-1174 (7I76EU -> "7i76e"), 1487
F = B + "7i76.0.0."            # sserial.c:996-1001 (board . remote . port . channel)

# name -> (kind, type, direction, source, confirmed)
HM2 = {
    B + "read": ("funct", "", "", "hostmot2.c:1694", 1),
    B + "write": ("funct", "", "", "hostmot2.c:1702", 1),
    B + "watchdog.has_bit": ("pin", "bit", "io", "watchdog.c:140", 1),
    B + "watchdog.timeout_ns": ("param", "u32", "rw", "watchdog.c:154", 1),
    B + "packet-error-exceeded": ("pin", "bit", "out", "hm2_eth.c:1575", 1),
    B + "sserial.port-0.fault-count": ("pin", "u32", "out", "sserial.c:883", 1),
    # only there if the board's firmware has a DPLL module
    B + "dpll.01.timer-us": ("pin", "float", "in", "dpll.c:75", 0),
    B + "stepgen.timer-number": ("pin", "s32", "in", "stepgen.c:859", 0),
    # the last word of these two comes from the card's own firmware, not from LinuxCNC
    F + "source": ("param", "u32", "rw", "sserial.c:422", 0),
    F + "sink": ("param", "u32", "rw", "sserial.c:422", 0),
}
for i in range(4):              # num_stepgens=4 -> 00..03, stepgen.c:754, 868
    s = f"{B}stepgen.{i:02d}."
    for n, t, d, line in (("position-cmd", "float", "in", 883), ("position-fb", "float", "out", 907),
                          ("enable", "bit", "in", 923), ("control-type", "bit", "in", 931)):
        HM2[s + n] = ("pin", t, d, f"stepgen.c:{line}", 1)
    for n, t, line in (("position-scale", "float", 1042), ("maxvel", "float", 1050), ("maxaccel", "float", 1058),
                       ("steplen", "u32", 1066), ("stepspace", "u32", 1074), ("dirsetup", "u32", 1082),
                       ("dirhold", "u32", 1090), ("step_type", "u32", 1098)):
        HM2[s + n] = ("param", t, "rw", f"stepgen.c:{line}", 1)
for i in range(32):             # man sserial.9:215, 217
    HM2[f"{F}input-{i:02d}"] = ("pin", "bit", "out", "sserial.c:1166", 1)
    HM2[f"{F}input-{i:02d}-not"] = ("pin", "bit", "out", "sserial.c:1179", 1)
for i in range(16):             # man sserial.9:213, 230
    HM2[f"{F}output-{i:02d}"] = ("pin", "bit", "in", "sserial.c:1166", 1)
    HM2[f"{F}output-{i:02d}-invert"] = ("param", "bit", "rw", "sserial.c:1193", 1)

# the other end of the nets: motion.c, homing.c, halui.cc, ioControl.cc, hal_manualtoolchange.py, hy_vfd.c
OTHER = {}
for t, d, names in (
        ("float", "out", "joint.N.motor-pos-cmd spindle.0.speed-out-abs vfd.spindle-speed-fb vfd.OutA"),
        ("float", "in", "joint.N.motor-pos-fb spindle.0.speed-in vfd.speed-command vfd.spindle-at-speed-tolerance"),
        ("bit", "out", "joint.N.amp-enable-out joint.N.homed joint.N.homing motion.motion-enabled spindle.0.on spindle.0.forward "
         "spindle.0.reverse iocontrol.0.user-request-enable iocontrol.0.tool-change iocontrol.0.tool-prepare "
         "hal_manualtoolchange.changed vfd.spindle-at-speed vfd.hycomm-ok"),
        ("bit", "in", "joint.N.home-sw-in halui.joint.N.unhome motion.enable motion.feed-inhibit spindle.0.at-speed "
         "iocontrol.0.emc-enable-in iocontrol.0.tool-changed iocontrol.0.tool-prepared hal_manualtoolchange.change "
         "vfd.enable vfd.spindle-forward vfd.spindle-reverse vfd.spindle-on"),
        ("s32", "out", "iocontrol.0.tool-prep-number"), ("s32", "in", "hal_manualtoolchange.number")):
    for n in names.split():
        for i in range(4 if ".N." in n else 1):
            OTHER[n.replace(".N.", f".{i}.")] = (t, d)

# realtime parts, src/hal/components/*.comp: pin -> (type, direction)
b, f_ = "bit", "float"
COMP = {
    "estop_latch": {"ok-in": (b, "in"), "fault-in": (b, "in"), "reset": (b, "in"), "ok-out": (b, "out"), "fault-out": (b, "out")},
    "timedelay": {"in": (b, "in"), "out": (b, "out"), "on-delay": (f_, "in"), "off-delay": (f_, "in")},
    "not": {"in": (b, "in"), "out": (b, "out")},
    "oneshot": {"in": (b, "in"), "reset": (b, "in"), "out": (b, "out"), "width": (f_, "in")},
    "sum2": {"in0": (f_, "in"), "in1": (f_, "in"), "out": (f_, "out"), "gain0": (f_, "in"), "gain1": (f_, "in")},
    "wcomp": {"in": (f_, "in"), "min": (f_, "in"), "max": (f_, "in"), "out": (b, "out")},
    "scale": {"in": (f_, "in"), "gain": (f_, "in"), "offset": (f_, "in"), "out": (f_, "out")},
}
for k in ("and2", "or2", "xor2"):
    COMP[k] = {"in0": (b, "in"), "in1": (b, "in"), "out": (b, "out")}

WORDS = re.compile(r"[0-9A-Za-z._-]*")     # halcmd.c:729: the dot counts as part of an INI name


def read_ini(path):
    d, sec, files = {}, "", []
    for l in path.read_text(encoding="utf-8").splitlines():
        l = l.strip()
        if l.startswith("["):
            sec = l.strip("[]")
        elif "=" in l and not l.startswith("#"):
            k, v = (x.strip() for x in l.split("=", 1))
            d[sec, k] = v
            if k in ("HALFILE", "POSTGUI_HALFILE", "SHUTDOWN"):
                files.append(v)
    return d, files


def replace_vars(l, ini):
    """Same rule as halcmd.c:721-815. -> (line as meant, [names halcmd cannot find])"""
    out, bad, i = "", [], 0
    while (j := l.find("[", i)) >= 0:
        out += l[i:j]
        k = l.index("]", j)
        sec, i = l[j + 1:k], k + 1
        if l[i:i + 1] == "(":
            e = l.index(")", i)
            var, i = l[i + 1:e], e + 1
        else:
            var = WORDS.match(l, i).group()
            i += len(var)
        if (sec, var) in ini:
            out += ini[sec, var]
        else:
            bad.append(f"[{sec}]{var}")
            head, dot, rest = var.partition(".")
            out += ini.get((sec, head), f"[{sec}]{head}") + dot + rest    # what was meant
    return out + l[i:], bad


def main(cfg, show):
    ini, files = read_ini(cfg / "type0.ini")
    problems, notes, used, loaded, parts, functs, sigs, linked, bad_sub = [], [], {}, {}, {}, {}, {}, {}, {}
    for tag, name in re.findall(r"<(led|number)><halpin>\"([\w-]+)\"", (cfg / "panel.xml").read_text(encoding="utf-8")):
        OTHER["pyvcp." + name] = ("bit" if tag == "led" else "float", "in")

    def find(name):
        if name in HM2:
            used[name] = HM2[name]
            return HM2[name][:3]
        if name in OTHER:
            return ("pin",) + OTHER[name]
        inst, _, pin = name.rpartition(".")
        if inst in parts:
            kind, pers = parts[inst]
            if kind == "logic":
                if m := re.fullmatch(r"in-(\d\d)", pin):
                    return ("pin", "bit", "in") if int(m[1]) < (pers & 0xff) else None
                return ("pin", "bit", "out") if pers & {"and": 0x100, "or": 0x200, "xor": 0x400}.get(pin, 0) else None
            if pin in COMP[kind]:
                return ("pin",) + COMP[kind][pin]
        return None

    for fn in files:
        for no, raw in enumerate((cfg / fn).read_text(encoding="utf-8").splitlines(), 1):
            l, at = raw.split("#", 1)[0].strip(), f"{fn}:{no}"
            if not l:
                continue
            l, bad = replace_vars(l, ini)
            if bad:
                bad_sub.setdefault(fn, []).append((no, bad[0]))
            w = l.split()
            if w[0] == "loadrt":
                if w[1] in loaded:
                    problems.append(f"{at} {w[1]} is loaded twice (first {loaded[w[1]]})")
                loaded[w[1]] = at
                kv = dict(x.split("=", 1) for x in w[2:] if "=" in x)
                if w[1] in COMP or w[1] == "logic":
                    names = kv["names"].split(",") if "names" in kv else [w[1].replace("_", "-") + ".0"]
                    pers = [int(x, 0) for x in kv.get("personality", "0").split(",")]
                    for i, n in enumerate(names):
                        parts[n] = (w[1], pers[min(i, len(pers) - 1)])
            elif w[0] == "addf":
                if not (w[1] in parts or w[1] in ("motion-command-handler", "motion-controller")
                        or (find(w[1]) or ("",))[0] == "funct"):
                    problems.append(f"{at} no function {w[1]}")
                if w[1] in functs:
                    problems.append(f"{at} {w[1]} is added twice (first {functs[w[1]]})")
                functs[w[1]] = at
            elif w[0] == "setp":
                if not (p := find(w[1])) or p[0] == "funct" or p[2] == "out":
                    problems.append(f"{at} setp: no pin or parameter to set: {w[1]}")
                elif p[1] in ("u32", "s32", "bit") and not re.fullmatch(r"-?\d+", w[2]):
                    problems.append(f"{at} {w[1]} is {p[1]}, {w[2]!r} is not a whole number")
            elif w[0] == "net":
                s = sigs.setdefault(w[1], {"type": None, "w": [], "r": [], "at": at})
                for n in (x for x in w[2:] if x not in ("=>", "<=", "<=>")):
                    if not (p := find(n)) or p[0] != "pin":
                        problems.append(f"{at} net {w[1]}: no pin {n}")
                        continue
                    if linked.setdefault(n, w[1]) != w[1]:
                        problems.append(f"{at} {n} is already on signal {linked[n]}")
                    if s["type"] and s["type"] != p[1]:
                        problems.append(f"{at} {w[1]} is {s['type']} but {n} is {p[1]}")
                    s["type"] = s["type"] or p[1]
                    (s["r"] if p[2] == "in" else s["w"]).append(n)
    for n, s in sigs.items():
        if len(s["w"]) != 1:
            problems.append(f"signal {n} ({s['at']}) has {len(s['w'])} writers: {s['w']}")
        elif not s["r"]:
            notes.append(f"signal {n} ({s['at']}) is written but nothing reads it")
    problems += [f"{n} is loaded but not in the thread" for n in parts if n not in functs]
    for fn, x in bad_sub.items():
        problems.append(f"{fn}: halcmd cannot fill in the INI name on {len(x)} lines, first line {x[0][0]}: {x[0][1]}"
                        " (write it with round brackets: [HOSTMOT2](BOARD).0.)")
    no = [n for n, v in used.items() if not v[4]]
    print(f"{len(used)} hostmot2 names used: {len(used) - len(no)} confirmed, {len(no)} not confirmed {no}")
    print(f"{len(sigs)} signals; {len(functs)} functions in the thread: {', '.join(functs)}")
    if show:
        for n, v in used.items():
            print(f"  {'ok' if v[4] else '??'} {v[0]:5} {v[1]:5} {v[2]:3} {n}  {v[3]}")
    print(*["note: " + x for x in notes] + ["PROBLEM: " + x for x in problems], f"{len(problems)} problems", sep="\n")
    return bool(problems)


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "--list"]
    sys.exit(main(Path(a[0]) if a else ROOT / "linuxcnc" / "type0", "--list" in sys.argv))
