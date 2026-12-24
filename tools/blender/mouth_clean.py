"""De-click and de-ess a voice recording with Paul Licameli's DeClicker and DeEsser, run in a separate portable Audacity.

    python tools/blender/mouth_clean.py <in.wav> <out.wav>

Needs cad/v6/render/tools/audacity-copy (not in git): a copy of the Audacity folder with a "Portable Settings/Plug-Ins"
folder holding DeClicker.ny and DeEsser.ny from https://forum.audacityteam.org/t/34283. The owner's own Audacity must be
closed while it runs, because both answer on the same pipe."""
import subprocess
import sys
import threading
import time
from pathlib import Path

COPY = Path(__file__).resolve().parents[2] / "cad/v6/render/tools/audacity-copy"
SETTINGS = COPY / "Portable Settings"


def settings():
    mods = sorted((COPY / "modules").glob("mod-*.dll"))
    row = lambda head, value: "[%s]\n" % head + "".join("%s=%s\n" % (m.stem, value(m)) for m in mods) + "\n"
    text = "PrefsVersion=1.1.1r1\n[GUI]\nShowSplashScreen=0\n[Update]\nDefaultUpdatesChecking=0\nUpdateNoticeShown=1\n"
    text = text.replace("UpdateNoticeShown=1\n", "UpdateNoticeShown=1\nShownNotifications=audacity-4.0-release-promo\nUpdateScheduledTime=4102444800000\n")  # no pop-ups
    text += "[SamplingRate]\nDefaultProjectSampleRate=48000\n"
    text += "[Version]\nMajor=3\nMinor=7\nMicro=8\n"  # else it counts as a first run and shows a notice that blocks everything
    text += "[Privacy]\nSendAnonymousUsageInfo=0\n[crashreports]\nSendCrashReports=0\n"
    temp = SETTINGS / "Temp"
    temp.mkdir(exist_ok=True)
    for f in temp.glob("New Project *"):  # left by the last run; they would open a crash recovery window
        f.unlink()
    text += "[Directories]\nTempDir=%s\n" % str(temp).replace("\\", "\\\\")
    text += row("Module", lambda m: 1) + row("ModulePath", lambda m: str(m).replace("\\", "\\\\"))
    text += row("ModuleDateTime", lambda m: time.strftime("%Y-%m-%dT%H:%M:%S", time.localtime(m.stat().st_mtime)))
    (SETTINGS / "audacity.cfg").write_text(text, "utf-8")


def talk(commands):
    for n in range(30):  # until the copy has started
        try:
            to = open(r"\\.\pipe\ToSrvPipe", "w")
            break
        except OSError:
            time.sleep(1)
    else:
        raise RuntimeError("The Audacity copy did not open its script pipe.")
    back = open(r"\\.\pipe\FromSrvPipe", "r")
    print("connected", flush=True)
    out = []
    for c in commands:
        to.write(c + "\r\n\0"), to.flush()
        got = []
        while True:
            line = back.readline()
            if not line or (line == "\n" and got):
                break
            got.append(line)
        out.append("".join(got))
        print(c[:60], "->", " ".join(out[-1].split())[-160:], flush=True)
    return out


def main(commands, sound=None):
    if "udacity.exe" in subprocess.run(["tasklist"], capture_output=True, text=True, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)).stdout:
        raise RuntimeError("Audacity is open: close it first.")
    settings()
    p = subprocess.Popen([str(COPY / "Audacity.exe")] + ([str(sound)] if sound else []))
    watch = threading.Timer(90, p.kill)  # a window waiting for a click would hang it for ever
    watch.start()
    try:
        time.sleep(6)
        print("connecting", flush=True)
        return talk(commands)
    finally:
        watch.cancel()
        p.terminate()
        p.wait(20)


def clean(src, dst, ess=-32, mix=0.5):
    """Mouth clicks at the plug-in's own settings, then the S sounds. `ess` suits a voice whose loud vowels are near -23 dB.
    Only `mix` of the de-essed voice is used: at 1 the hardest S sounds drop by over 10 dB and it lisps (24 Dec 2026)."""
    path = lambda f: Path(f).resolve().as_posix()  # Audacity reads \\n in a path as a new line
    plain, soft = (Path(dst).with_suffix(x) for x in (".clicks.wav", ".ess.wav"))
    export = 'Export2: Filename="%s" NumChannels=1'
    done = main(['Import2: Filename="%s"' % path(src), "SelectAll:", "De-clicker:", export % path(plain),
                 "De-esser: control-absolute-threshold=%d" % ess, export % path(soft)])
    if any("OK" not in d for d in done):
        raise RuntimeError("Audacity did not finish: %s" % done)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(plain), "-i", str(soft), "-filter_complex",
                    "[0]volume=%.2f[a];[1]volume=%.2f[b];[a][b]amix=2:normalize=0" % (1 - mix, mix), "-c:a", "pcm_s16le", str(dst)], check=True)
    plain.unlink(), soft.unlink()


if __name__ == "__main__":
    clean(*sys.argv[1:3])
