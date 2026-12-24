"""Record a voiceover: level meter, record, play; cleaning only when asked. Needs ffmpeg, DeepFilterNet (NET below) and mouth_clean.py.

    python tools/blender/voice_recorder.py                          the window (the mic is open only while it is)
    python tools/blender/voice_recorder.py --clean <in> <out.wav>   only the filter, on any recording

--mic "IN 2" opens it on the first input whose name starts so.

The words to read come from script.txt in cad/v6/render/voice/, and takes go there (not in git): take-01.wav as recorded, take-01-clean.wav filtered."""
import re
import subprocess
import sys
import tempfile
import threading
import time
import wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import mouth_clean  # noqa: E402

RATE, HIDE = 48000, getattr(subprocess, "CREATE_NO_WINDOW", 0)
OUT = Path(__file__).resolve().parents[2] / "cad/v6/render/voice"
NET = Path(__file__).resolve().parents[2] / "cad/v6/render/tools/deepfilternet/deep-filter.exe"  # github.com/Rikorose/DeepFilterNet, release 0.5.6
SLATE, PANEL, INK, SOFT = "#2e3340", "#3b4453", "#ffffff", "#aab4c3"


def mics():
    r = subprocess.run(["ffmpeg", "-hide_banner", "-list_devices", "true", "-f", "dshow", "-i", "x"], capture_output=True, creationflags=HIDE)
    names = re.findall(r'"([^"@]+)" \(audio\)', r.stderr.decode("utf-8", "replace"))
    return sorted(names, key=lambda n: (not n.startswith("IN 1 "), not n.startswith("IN "), "VoiceMeeter" in n or "Steam" in n))


def levels(path):
    """The room (quietest tenth) and the voice (loudest seventh), in dB."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-af", "highpass=f=80", "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"],
                       capture_output=True, creationflags=HIDE)
    x = np.frombuffer(r.stdout, "f4")
    n = RATE // 20
    if len(x) < n * 10:
        raise ValueError("That take is too short.")
    rms = np.sqrt((x[: len(x) // n * n].reshape(-1, n) ** 2).mean(1))
    rms = rms[rms > 1e-6]
    if not len(rms):
        raise ValueError("That take is silent. Is the right input picked?")
    return [float(20 * np.log10(np.percentile(rms, q))) for q in (10, 86)]


def ff(src, dst, chain):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-af", chain, "-ac", "1", "-ar", str(RATE), "-c:a", "pcm_s16le", str(dst)], check=True, creationflags=HIDE)


def clean(src, dst):
    """Proven tools only, each doing one job: DeepFilterNet for the room, DeClicker and DeEsser for the mouth, then one
    slow compressor and one fixed gain. No levelling: a home-made leveller here made the volume jump (24 Dec 2026)."""
    voice, note = levels(src)[1], ""
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        ff(src, t / "a.wav", "highpass=f=50,highpass=f=50,volume=%.1fdB" % (-21 - voice))
        (t / "net").mkdir()
        subprocess.run([str(NET), "-D", "-a", "24", "-o", str(t / "net"), str(t / "a.wav")], check=True, capture_output=True, creationflags=HIDE)
        last = t / "net/a.wav"
        try:
            mouth_clean.clean(last, t / "b.wav")
            last = t / "b.wav"
        except (RuntimeError, OSError) as e:
            note = "  No de-click or de-ess: %s" % e
        squeeze = "acompressor=threshold=-26dB:ratio=2:attack=20:release=250:knee=8:detection=rms"
        r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(last), "-af", squeeze + ",ebur128", "-f", "null", "-"], capture_output=True, creationflags=HIDE)
        loud = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr.decode("utf-8", "replace"))[-1])
        ff(last, dst, squeeze + ",volume=%.1fdB,aresample=192000,alimiter=limit=-1.5dB:attack=5:release=80:level=false" % (-16.5 - loud))
    return "Cleaned." + note


class Mic:
    """Reads the input all the time for the meter; keeps the sound only between start() and stop()."""

    def __init__(self, name, test_input=None):
        src = test_input or ["-f", "dshow", "-audio_buffer_size", "50", "-i", "audio=" + name]
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", *src, "-ac", "1", "-ar", str(RATE), "-f", "s16le", "-flush_packets", "1", "-"],
                                  stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, creationflags=HIDE)
        self.peak, self.kept, self.on, self.error = 0.0, [], False, ""
        threading.Thread(target=self.read, daemon=True).start()

    def read(self):
        while True:
            b = self.p.stdout.read(RATE // 50 * 2)
            if not b:
                break
            self.peak = max(self.peak, float(np.abs(np.frombuffer(b[: len(b) // 2 * 2], "<i2").astype("i4")).max()) / 32768)
            if self.on:
                self.kept.append(b)
        self.error = self.p.stderr.read().decode("utf-8", "replace").strip()[-200:] or "The input stopped."

    def close(self):
        self.p.terminate()


def window(test_input=None):
    import tkinter as tk
    import winsound
    from tkinter import ttk
    script = OUT / "script.txt"  # what to read out, one phrase per line
    lines = script.read_text("utf-8").split("\n") if script.exists() else []
    OUT.mkdir(parents=True, exist_ok=True)
    w = tk.Tk()
    w.title("Voiceover")
    w.configure(bg=SLATE, padx=26, pady=20)
    w.resizable(False, False)
    w.attributes("-topmost", True)
    names = ["test"] if test_input else mics()
    if not names:
        raise SystemExit("No microphone found.")
    pick = ttk.Combobox(w, values=names, state="readonly", width=48)
    want = sys.argv[sys.argv.index("--mic") + 1] if "--mic" in sys.argv else ""
    pick.set(next((n for n in names if n.startswith(want)), names[0]))
    pick.pack(anchor="w")
    tk.Label(w, text="\n\n".join(lines).strip(), bg=SLATE, fg=INK, font=("Tahoma", 17), justify="left", wraplength=620).pack(anchor="w", pady=20)
    bar = tk.Canvas(w, width=620, height=16, bg=PANEL, highlightthickness=0)
    bar.pack()
    fill = bar.create_rectangle(0, 0, 0, 16, width=0)
    say = tk.Label(w, bg=SLATE, fg=SOFT, font=("Tahoma", 11), anchor="w", width=68, justify="left", wraplength=620)
    say.pack(pady=(8, 14))
    row = tk.Frame(w, bg=SLATE)
    row.pack(anchor="w")
    st = {"mic": None, "take": None, "t0": 0, "level": 0.0, "clip": False, "busy": False}

    def button(text, cmd):
        b = tk.Button(row, text=text, command=cmd, bg=PANEL, fg=INK, activebackground="#556074", activeforeground=INK, disabledforeground="#6d7788",
                      relief="flat", font=("Tahoma", 12), padx=16, pady=7)
        b.pack(side="left", padx=(0, 10))
        return b

    def open_mic(_=None):
        if st["mic"]:
            st["mic"].close()
        st["mic"] = Mic(pick.get(), test_input)
        say["text"] = "Say a line. The bar should reach the green and stay out of the red."

    def record():
        m = st["mic"]
        if not m.on:
            winsound.PlaySound(None, 0)
            m.kept, m.on, st["t0"], st["clip"] = [], True, time.time(), False
            rec["text"], pick["state"] = "Stop", "disabled"
            raw["state"] = nice["state"] = "disabled"
            return
        m.on = False
        rec["text"], pick["state"] = "Record", "readonly"
        n = 1 + max([int(p.stem[5:7]) for p in OUT.glob("take-[0-9][0-9].wav")] or [0])
        take = OUT / ("take-%02d.wav" % n)
        with wave.open(str(take), "wb") as f:
            f.setnchannels(1), f.setsampwidth(2), f.setframerate(RATE), f.writeframes(b"".join(m.kept))
        st["take"] = take
        say["text"] = "Saved %s.%s" % (take.stem, "  It clipped: turn the gain down a little and go again." if st["clip"] else "")
        rec["state"] = raw["state"] = nice["state"] = "normal"

    def tidy():
        """Only when asked: cleaning takes a while and gets in the way between takes."""
        take = st["take"]
        st["busy"], say["text"], nice["state"] = True, "Cleaning %s... you can keep recording." % take.stem, "disabled"

        def work():
            try:
                clean(take, take.with_name(take.stem + "-clean.wav"))
                st["done"] = "Cleaned %s." % take.stem
                if not st["mic"].on:
                    winsound.PlaySound(str(take.with_name(take.stem + "-clean.wav")), winsound.SND_FILENAME | winsound.SND_ASYNC)
            except Exception as e:
                st["done"] = "Kept the raw take, but could not clean it: %s" % e
        threading.Thread(target=work, daemon=True).start()

    def play():
        winsound.PlaySound(str(st["take"]), winsound.SND_FILENAME | winsound.SND_ASYNC)

    rec, raw, nice = button("Record", record), button("Play", play), button("Clean this take", tidy)
    raw["state"] = nice["state"] = "disabled"

    def tick():
        m = st["mic"]
        pk, m.peak = m.peak, 0.0
        st["clip"] |= pk > 0.985
        st["level"] = max(pk, st["level"] * 0.86)
        db = 20 * np.log10(max(st["level"], 1e-4))
        bar.coords(fill, 0, 0, 620 * max(0, (db + 60) / 60), 16)
        bar.itemconfig(fill, fill="#d2503c" if db > -3 else "#6fae6a" if db > -20 else "#7d8aa0")
        if m.on:
            say["text"] = "Recording  %.0f s" % (time.time() - st["t0"])
        elif st["busy"] and "done" in st:
            say["text"], st["busy"] = st.pop("done"), False
            nice["state"] = "normal"
        elif m.error and not st["busy"]:
            say["text"] = "Can't hear that input: " + m.error
        w.after(40, tick)

    def bye():
        st["mic"].close()
        winsound.PlaySound(None, 0)
        w.destroy()

    pick.bind("<<ComboboxSelected>>", open_mic)
    w.protocol("WM_DELETE_WINDOW", bye)
    open_mic()
    tick()
    if test_input:  # presses its own buttons: record 6 s, close
        w.after(1500, record), w.after(7500, record), w.after(9000, bye)
    w.mainloop()


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).parent))
    if "--clean" in sys.argv:
        a = sys.argv[sys.argv.index("--clean") + 1:]
        print(clean(a[0], a[1]))
    elif "--test" in sys.argv:  # a sound file in place of the microphone
        window(["-re", "-stream_loop", "-1", "-i", sys.argv[sys.argv.index("--test") + 1]])
    else:
        window()
