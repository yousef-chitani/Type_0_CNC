#!/bin/bash
# Film the AXIS screen while the simulator cuts test_part.ngc: film.sh <out.mp4> [seconds]
# Needs linuxcnc, xvfb, ffmpeg. Screen is portrait like the machine's monitor.
set -u
OUT=$(realpath -m "$1"); SECS=${2:-150}; W=720; H=1280
cd "$(dirname "$0")/.."
python3 sim/make_test_part.py
sed -e 's/^INTRO_TIME.*/INTRO_TIME = 0/' -e '/^INTRO_GRAPHIC/d' -e '/^PYVCP/d' -e '/^POSTGUI/d' type0_sim.ini > film.ini
cat > ~/.axisrc <<R
root_window.wm_geometry("${W}x${H}+0+0")
# for the camera: only the toolpath and the G-code, zoomed in on the part once the program runs
def film_layout():
    tk = root_window.tk
    for w in tk.splitlist(tk.call("grid", "slaves", ".pane.top", "-column", 0)):
        tk.call("grid", "remove", w)
def film_zoom(done=[]):
    if s.interp_state != linuxcnc.INTERP_IDLE and s.task_mode == linuxcnc.MODE_AUTO and not done:
        done.append(1)
        commands.set_view_p()
        for i in range(5):
            commands.zoomin()
    if not done:
        root_window.after(200, film_zoom)
root_window.after(1500, film_layout)
root_window.after(2000, film_zoom)
R
Xvfb :7 -screen 0 ${W}x${H}x24 +extension GLX >/tmp/xvfb.log 2>&1 &
export DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1
sleep 2
linuxcnc film.ini >/tmp/lcnc.log 2>&1 &
python3 - "$OUT" "$SECS" <<'P'
import subprocess, sys, time
import linuxcnc
for _ in range(60):  # the status channel only works once the task controller runs
    if subprocess.run(["pgrep", "milltask"], capture_output=True).returncode == 0:
        break
    time.sleep(1)
else:
    sys.exit("LinuxCNC did not start")
time.sleep(4)
for _ in range(60):
    try:
        s, c = linuxcnc.stat(), linuxcnc.command(); s.poll(); break
    except Exception:  # not started yet
        time.sleep(1)
time.sleep(8)
def wait(f, t):
    end = time.time() + t
    while time.time() < end:
        s.poll()
        if f(): return True
        time.sleep(.05)
    print("timed out"); return False
c.state(linuxcnc.STATE_ESTOP_RESET); wait(lambda: s.task_state == linuxcnc.STATE_ESTOP_RESET, 5)
c.state(linuxcnc.STATE_ON); wait(lambda: s.task_state == linuxcnc.STATE_ON, 5)
c.mode(linuxcnc.MODE_MANUAL); c.wait_complete(); c.teleop_enable(0); c.wait_complete(); c.home(-1)
print("homed", wait(lambda: all(s.homed[:3]), 120))
c.mode(linuxcnc.MODE_MDI); c.wait_complete()
for m in ("M61 Q1", "G10 L2 P1 X285 Y125 Z-80", "G54 G43 H1", "G0 X0 Y0 Z20"):
    c.mdi(m); print(m, c.wait_complete(60))
subprocess.run(["axis-remote", "sim/test_part.ngc"]); time.sleep(4)
subprocess.run(["axis-remote", "--clear"]); time.sleep(1)
c.mode(linuxcnc.MODE_AUTO); c.wait_complete()
f = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "x11grab", "-draw_mouse", "0", "-framerate", "12", "-video_size", "720x1280", "-t", sys.argv[2],
                      "-i", ":7", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", sys.argv[1]])
c.auto(linuxcnc.AUTO_RUN, 0); t = time.time()
time.sleep(2); wait(lambda: s.interp_state == linuxcnc.INTERP_IDLE, float(sys.argv[2]))
print("program took %.0f s" % (time.time() - t)); f.wait()
P
R=$?; ffmpeg -y -v error -f x11grab -video_size ${W}x${H} -i :7 -frames:v 1 /tmp/screen.png
ps axo pid,args | tail -30 > /tmp/ps.log
# without a terminal LinuxCNC writes its messages here
for f in ~/linuxcnc_print.txt ~/linuxcnc_debug.txt /tmp/linuxcnc.debug.* /tmp/linuxcnc.print.*; do echo "== $f"; tail -60 $f; done | tee /tmp/messages.log
exit $R
