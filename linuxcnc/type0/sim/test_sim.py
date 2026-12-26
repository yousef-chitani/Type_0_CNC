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


def home(joint=-1, timeout=120):
    """Ask for homing (-1 = all) and wait until all are homed or the time is up."""
    c.mode(linuxcnc.MODE_MANUAL); c.wait_complete()
    c.teleop_enable(0); c.wait_complete()
    c.home(joint)
    wait(lambda: not all(s.homed[:4]), 1)   # if they were homed already, wait until it starts
    return wait(lambda: all(s.homed[:4]), timeout)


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
time.sleep(1)
check("PC alive output on with the power off, so reset can start the machine", sig("pc-alive") is True)
hal("sets in17-wrong 1")
time.sleep(0.8)
check("welded contactor (power off, but not both dropped out): PC alive off", sig("pc-alive") is False)
hal("sets in17-wrong 0")
time.sleep(1.2)
hal("sets machine-power-ok 1")
check("machine turns on when power is OK", machine_on())
time.sleep(1.2)
check("PC alive output on (contactors agree)", sig("pc-alive") is True)

# 2. Drive enable and brake timing
check("drive-enable-out on", sig("drive-enable-out") is True)
time.sleep(0.5)
check("Z brake released after the delay", sig("z-brake-release") is True)
check("pump and fans on with the machine", sig("pump-on") is True)

# 3. Homing: Z first, then X, then Y1 and Y2 together.
# First an e-stop while X is homing. LinuxCNC then skips VOLATILE_HOME for ALL joints ("Cannot unhome
# while homing"), so Z would still count as homed.
c.mode(linuxcnc.MODE_MANUAL); c.wait_complete(); c.teleop_enable(0); c.wait_complete(); c.home(-1)
reached = wait(lambda: s.homed[2] and hal("getp joint.0.homing") == "TRUE", 20)
hal("sets machine-power-ok 0"); time.sleep(0.5)
hal("sets machine-power-ok 1")
on = machine_on(); time.sleep(0.5); s.poll()
check(f"e-stop while X is homing: no axis counts as homed when switched on again (X Y1 Z Y2: {s.homed[:4]})",
      reached and on and not any(s.homed[:4]))
check("all axes homed", home())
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
gap = float(sig("y2-pos-cmd")) - float(sig("y-pos-cmd"))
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

# 5. Spindle with coolant interlock (near the home switches, so that homing again is quick)
mdi("G53 G0 X540 Y235 Z-20")
mdi("M3 S12000")
time.sleep(1.5)
check("spindle allowed to run with flow", sig("spindle-run") is True)
check("spindle at speed", sig("spindle-at-speed") is True)
t0 = time.time()
mdi("G53 G1 X555 F600")
s.poll()
check("feed move runs with flow", abs(s.actual_position[0] - 555) < 0.01)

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
check("homed again after the e-stops", home())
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

# 9. E-stop during a move: the position is no longer trusted (VOLATILE_HOME, D-517)
check("homed again before the e-stop test", home())
mdi("G53 G0 X540 Y230 Z-20")
c.mode(linuxcnc.MODE_MDI); c.wait_complete()
c.mdi("G53 G0 X200")
moving = wait(lambda: s.current_vel > 20, 3)
hal("sets machine-power-ok 0")
ok = wait(lambda: s.task_state == linuxcnc.STATE_ESTOP, 3)
time.sleep(0.5); s.poll()
x_stop = s.actual_position[0]
check(f"e-stop pressed during a move: stops on the way (at X{x_stop:.1f} of X200)", moving and ok and 201 < x_stop < 540)
check("no axis counts as homed after the e-stop", not any(s.homed[:4]))
check("PC alive stays on through an e-stop, so reset can work", sig("pc-alive") is True)
hal("sets machine-power-ok 1")
ok = machine_on()


def motors():
    return [float(hal(f"getp joint.{j}.motor-pos-cmd")) for j in range(4)]


before = motors()
mdi("G53 G0 X500")
check("G0 refused until homed again", ok and motors() == before)

# 10. The tool goes up first, or nothing moves (D-517). Z is at -20 here, as if in the work.
before = motors()
c.mode(linuxcnc.MODE_MANUAL); c.wait_complete(); c.teleop_enable(0); c.wait_complete(); c.home(-1)
low = 0.0; side_first = False
end = time.time() + 60
while time.time() < end:
    s.poll(); now = motors()
    low = min(low, now[2] - before[2])
    side_first |= not s.homed[2] and max(abs(now[j] - before[j]) for j in (0, 1, 3)) > 0.01
    if all(s.homed[:4]): break
    time.sleep(0.02)
check(f"homing after an e-stop: Z never below where it was (lowest {low:.3f} mm)", all(s.homed[:4]) and low > -0.01)
check("homing after an e-stop: X and Y wait until Z is home", all(s.homed[:4]) and not side_first)
mdi("G53 G0 X550 Y235 Z-20")
s.poll()
check("G0 runs again after homing", abs(s.actual_position[0] - 550) < 0.01 and abs(s.actual_position[1] - 235) < 0.01)

hal("sets machine-power-ok 0"); time.sleep(0.5)      # not homed any more, Z low
hal("sets machine-power-ok 1"); time.sleep(0.2)
hal("sets stuck-on-z 1"); time.sleep(0.2)            # Z sensor reads "on target" for good: broken wire
on = machine_on(); before = motors()
check("the Z sensor fault is really set", on and sig("home-z") is True and not any(s.homed[:4]))
home(timeout=8)
moved = [abs(a - b) for a, b in zip(motors(), before)]
check(f"broken Z sensor: nothing moves when homing all (X Y1 Z Y2 moved {' '.join(f'{m:.3f}' for m in moved)} mm)",
      on and max(moved) < 0.1)
hal("sets stuck-on-z 0"); time.sleep(0.2)


def check_on(label, on, ok):
    """A check that means nothing while the machine is off: then it fails, marked NOT RUN."""
    check(label + ("" if on else " [NOT RUN: the machine does not switch on]"), on and ok)


check("machine switches on again after homing was refused", machine_on())
for j, name in ((0, "X"), (1, "Y1 and Y2")):
    on = machine_on(); before = motors()
    if on: home(j, timeout=3)
    moved = max(abs(a - b) for a, b in zip(motors(), before))
    check_on(f"{name} alone: no homing while Z is not home (moved {moved:.3f} mm)", on, moved < 0.1 and not s.homed[j])

# 11. A stuck Y sensor must not rack the gantry (D-516). Last: LinuxCNC has to be restarted after it.
on = machine_on() and home(timeout=60)
hal("sets stuck-on-y2 1"); time.sleep(0.2)
gap0 = motors()[3] - motors()[1]
if on: home(timeout=20)
time.sleep(0.5); s.poll()
gap = motors()[3] - motors()[1]
check_on(f"stuck Y2 sensor: e-stop, Y1 and Y2 at most 8 mm apart (got {abs(gap):.1f}, before {gap0:.1f})", on,
         s.task_state == linuxcnc.STATE_ESTOP and 5 < abs(gap) < 8)
hal("sets stuck-on-y2 0")
check_on("and it cannot be reset before the gantry is squared", on, not machine_on())

print(f"\n{fails} failure(s)")
sys.exit(1 if fails else 0)
