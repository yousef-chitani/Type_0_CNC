#!/usr/bin/env python3
"""Checks the Type 0 config in the simulator. Start LinuxCNC first:
    linuxcnc type0_sim.ini &
then run:  python3 sim/test_sim.py
Each check prints PASS or FAIL. Exit code 0 = all passed."""
import subprocess, sys, time
import linuxcnc

s = linuxcnc.stat()
c = linuxcnc.command()
fails = 0


def hal(cmd):
    return subprocess.run(["halcmd"] + cmd.split(), capture_output=True, text=True).stdout.strip()


def sig(name):
    v = hal(f"gets {name}")
    return {"TRUE": True, "FALSE": False}.get(v, v)


def pin(name):
    return float(hal(f"getp {name}"))


def check(label, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + label)
    fails += 0 if ok else 1


def wait(cond, timeout=10.0):
    end = time.time() + timeout
    while time.time() < end:
        s.poll()
        if cond():
            return True
        time.sleep(0.05)
    return False


def machine_on():
    c.state(linuxcnc.STATE_ESTOP_RESET)
    wait(lambda: s.task_state == linuxcnc.STATE_ESTOP_RESET, 3)
    c.state(linuxcnc.STATE_ON)
    return wait(lambda: s.task_state == linuxcnc.STATE_ON, 3)


def mdi(cmd, timeout=60):
    c.mode(linuxcnc.MODE_MDI)
    c.wait_complete()
    c.mdi(cmd)
    return c.wait_complete(timeout)


wait(lambda: True)

# 1. E-stop chain: no power from the contactor -> cannot enable
hal("sets machine-power-ok 0")
c.state(linuxcnc.STATE_ESTOP_RESET)
time.sleep(0.5); s.poll()
check("cannot leave e-stop while machine-power-ok is false", s.task_state == linuxcnc.STATE_ESTOP)
hal("sets machine-power-ok 1")
check("machine turns on when power is OK", machine_on())

# 2. Drive enable and brake timing
check("drive-enable-out on", sig("drive-enable-out") is True)
time.sleep(0.5)
check("Z brake released after the delay", sig("z-brake-release") is True)
check("pump and fans on with the machine", sig("pump-on") is True)

# 3. Homing: Z first, then X, then Y1 and Y2 together
c.mode(linuxcnc.MODE_MANUAL); c.wait_complete()
c.teleop_enable(0); c.wait_complete()
c.home(-1)
ok = wait(lambda: all(s.homed[:4]), 120)
check("all axes homed", ok)
s.poll()
pos = s.actual_position
check(f"after homing at X565 Y245 Z-2 (got {pos[0]:.2f} {pos[1]:.2f} {pos[2]:.2f})",
      abs(pos[0] - 565) < 0.01 and abs(pos[1] - 245) < 0.01 and abs(pos[2] + 2) < 0.01)
jp = s.joint_actual_position
check(f"Y1 and Y2 joints level after homing (got {jp[1]:.3f} {jp[3]:.3f})", abs(jp[1] - jp[3]) < 0.01)
# The check above passes even if both joints used the same switch. So also compare, in motor travel
# since start-up, where each simulated switch is and where LinuxCNC says that joint found it.
# (home-pos - hysteresis is where the switch lets go: the slow HOME_LATCH_VEL pass uses that edge.)
ini = linuxcnc.ini(s.ini_filename)
zero = {}  # motor travel at joint position 0, worked out from the switch and HOME_OFFSET
for name, j, sw in (("Y1", 1, "sim-home-y"), ("Y2", 3, "sim-home-y2")):
    edge = pin(f"{sw}.home-pos") - pin(f"{sw}.hysteresis")
    home_offset = float(ini.find(f"JOINT_{j}", "HOME_OFFSET"))
    found = home_offset + pin(f"joint.{j}.motor-offset")
    zero[j] = edge - home_offset
    check(f"{name} homed on its own switch (switch at {edge:.3f}, found at {found:.3f})", abs(found - edge) < 0.01)
gap = float(sig("y2-pos")) - float(sig("y-pos"))
check(f"Y2 motor ends as far past Y1 as its switch is (got {gap:.3f} mm): gantry pulled square",
      abs(gap - (zero[3] - zero[1])) < 0.01)

# 4. Moves and soft limits
mdi("G21 G90 G53 G0 X100 Y100 Z-50")
s.poll()
check("G0 to X100 Y100 Z-50", abs(s.actual_position[0] - 100) < 0.01 and abs(s.actual_position[1] - 100) < 0.01
      and abs(s.actual_position[2] + 50) < 0.01)
c.mode(linuxcnc.MODE_MDI); c.wait_complete()
c.mdi("G53 G0 X600")
time.sleep(1); s.poll()
check("move past soft limit X570 is refused", abs(s.actual_position[0] - 100) < 0.01)
c.abort(); c.wait_complete()

# 5. Spindle with coolant interlock
mdi("M3 S12000")
time.sleep(1.5)
check("spindle allowed to run with flow", sig("spindle-run") is True)
check("spindle at speed", sig("spindle-at-speed") is True)
t0 = time.time()
mdi("G1 X120 F600")
s.poll()
check("feed move runs with flow", abs(s.actual_position[0] - 120) < 0.01)

hal("sets coolant-flow-ok 0")
time.sleep(0.6)
check("flow lost: spindle stopped", sig("spindle-run") is False)
check("flow lost: feed held", sig("flow-blocked") is True)
ok = wait(lambda: s.task_state == linuxcnc.STATE_ESTOP, 8)
check("flow lost for 5 s: e-stop", ok)
hal("sets coolant-flow-ok 1")
time.sleep(0.5)
check("Z brake engaged in e-stop", sig("z-brake-release") is False)
time.sleep(0.3)
check("drives disabled after the off delay", sig("drive-enable-out") is False)

# 6. Drive alarm -> e-stop, latched until reset
check("machine back on", machine_on())
hal("sets alarm-y 1")
ok = wait(lambda: s.task_state == linuxcnc.STATE_ESTOP, 3)
check("Y drive alarm: e-stop", ok)
hal("sets alarm-y 0")
check("reset after alarm clears", machine_on())
hal("sets alarm-y2 1")
ok = wait(lambda: s.task_state == linuxcnc.STATE_ESTOP, 3)
check("Y2 drive alarm: e-stop", ok)
hal("sets alarm-y2 0")
check("reset after Y2 alarm clears", machine_on())

# 7. VFD link lost while spindle on -> e-stop
mdi("M3 S10000")
time.sleep(1.2)
hal("sets vfd-comm-ok 0")
ok = wait(lambda: s.task_state == linuxcnc.STATE_ESTOP, 5)
check("VFD link lost with spindle on: e-stop", ok)
hal("sets vfd-comm-ok 1")

# 8. VFD link lost with spindle off -> no e-stop
check("machine back on", machine_on())
mdi("M5")
hal("sets vfd-comm-ok 0")
time.sleep(3); s.poll()
check("VFD link lost with spindle off: no e-stop", s.task_state == linuxcnc.STATE_ON)
hal("sets vfd-comm-ok 1")

# 9. E-stop pressed during a move. VOLATILE_HOME is not set in type0.ini, so LinuxCNC keeps the axes
# "homed". The three "homed" checks record that behaviour, they do not say it is safe (see
# docs/linuxcnc-sim-test-2026-12.md). If VOLATILE_HOME = 1 is added, turn them round, and home again
# before section 7: LinuxCNC refuses the M3 there while the axes are not homed.
c.mode(linuxcnc.MODE_MDI); c.wait_complete()
c.mdi("G53 G0 X400")
moving = wait(lambda: s.current_vel > 20, 3)
hal("sets machine-power-ok 0")
ok = wait(lambda: s.task_state == linuxcnc.STATE_ESTOP, 3)
time.sleep(0.5); s.poll()
x_stop = s.actual_position[0]
check(f"e-stop pressed during a move: stops on the way (at X{x_stop:.1f} of X400)", moving and ok and 120 < x_stop < 399)
check("axes still count as homed in e-stop", all(s.homed[:4]))
hal("sets machine-power-ok 1")
ok = machine_on(); s.poll()
check("axes still count as homed after reset and machine on", ok and all(s.homed[:4]))
mdi("G53 G0 X200")
s.poll()
check("G0 runs after the e-stop without homing again", abs(s.actual_position[0] - 200) < 0.01)

print(f"\n{fails} failure(s)")
sys.exit(1 if fails else 0)
