"""Run Blender in the background without freezing the PC: one_blender.py <blender arguments...>

Waits until no other blender.exe runs (one at a time on this PC, whoever started it), runs at low priority, and stops
its own Blender if free memory falls under 3 GB. Three at once froze the PC on 24 Dec 2026."""
import ctypes
import subprocess
import sys
import time

BLENDER = r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"


class Memory(ctypes.Structure):
    _fields_ = [("size", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [(n, ctypes.c_ulonglong) for n in ("total", "free", "a", "b", "c", "d", "e")]


def free_gb():
    m = Memory()
    m.size = ctypes.sizeof(m)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    return m.free / 2 ** 30


def busy():
    r = subprocess.run(["tasklist", "/fi", "imagename eq blender.exe", "/fo", "csv", "/nh"], capture_output=True, text=True)
    return "blender.exe" in r.stdout


if __name__ == "__main__":
    t = time.time()
    while busy():
        time.sleep(3)
    print("waited %.0f s, %.1f GB free" % (time.time() - t, free_gb()), flush=True)
    t = time.time()
    p = subprocess.Popen([BLENDER, "--python-exit-code", "1", *sys.argv[1:]], creationflags=subprocess.BELOW_NORMAL_PRIORITY_CLASS)
    while p.poll() is None:
        if free_gb() < 3:
            p.kill()
            raise SystemExit("stopped: under 3 GB of memory free")
        time.sleep(0.5)
    print("blender ended with %d after %.0f s" % (p.returncode, time.time() - t))
    sys.exit(p.returncode)
