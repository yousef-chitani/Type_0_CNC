"""Record a voiceover and clean it up: level meter, record, play it raw and filtered. Needs ffmpeg and scipy.

    python tools/blender/voice_recorder.py                          the window (the mic is open only while it is)
    python tools/blender/voice_recorder.py --clean <in> <out.wav>   only the filter, on any recording

Takes go to cad/v6/render/voice/ (not in git): take-01.wav as recorded, take-01-clean.wav filtered."""
import json
import re
import subprocess
import sys
import threading
import time
import wave
from pathlib import Path

import numpy as np
from scipy.ndimage import gaussian_filter1d, maximum_filter1d, median_filter, uniform_filter1d
from scipy.signal import butter, fftconvolve, istft, sosfiltfilt, stft

RATE, HIDE = 48000, getattr(subprocess, "CREATE_NO_WINDOW", 0)
OUT = Path(__file__).resolve().parents[2] / "cad/v6/render/voice"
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


def band(x, lo, hi):
    return sosfiltfilt(butter(4, [lo, hi], "band", fs=RATE, output="sos"), x)


def level(x, ms):
    """Smoothed level in dB, one value per sample."""
    return 10 * np.log10(uniform_filter1d(x * x, max(1, int(RATE * ms / 1000))) + 1e-12)


def declick(x):
    """Mouth clicks: ticks under about 10 ms, either alone in a gap or on top of a steady vowel. Only the part of the
    sound above 1.8 kHz is turned down, and only for the tick. The start of a T, K or P is left alone: it has speech
    on one side only."""
    hi, step = band(x, 1800, 14000), RATE // 1000
    h = level(hi, 1.5)[::step]
    body = level(band(x, 120, 1000), 12)[::step]
    speech = np.percentile(body, 88)
    around = np.maximum(median_filter(h, 61), -75)
    before, after = np.roll(body, 14), np.roll(body, -14)
    vowel = (np.minimum(before, after) > speech - 14) & (np.abs(before - after) < 7)
    near = maximum_filter1d(body, 161)
    gap = near < speech - 20
    side = maximum_filter1d(h, 23)  # the loudest moment 5 to 27 ms away on either side: the voice's own pulses
    alone = h - np.maximum(np.roll(side, 16), np.roll(side, -16))
    hit = ((alone > 5) & vowel) | ((alone > 4) & (h > around + 7) & gap)
    edge = np.flatnonzero(np.diff(np.r_[0, hit.astype("i1"), 0]))
    cut, n = np.zeros(len(h)), 0
    for a, b in zip(edge[::2], edge[1::2]):
        if b - a <= 12:
            a, b = max(0, a - 2), min(len(h), b + 2)
            cut[a:b] = np.maximum(cut[a:b], np.minimum(h[a:b].max() - around[a:b], 30))
            n += 1
    g = np.interp(np.arange(len(x)), np.arange(len(h)) * step, uniform_filter1d(cut, 3))
    return x - hi * (1 - 10 ** (-g / 20)), n


def dewhistle(x):
    """Whistled S sounds: a pitched tone from the teeth, riding on the hiss of an S (about 4.6 kHz in take 1). While an S
    sounds, any narrow peak between 3 and 11 kHz is brought down to just above the hiss around it; vowels are untouched."""
    f, _, z = stft(x, RATE, nperseg=1024, noverlap=768)
    d = 20 * np.log10(np.abs(z) + 1e-9)
    high, low = (f >= 3000) & (f <= 11000), (f >= 150) & (f <= 1500)
    power = lambda b: 10 * np.log10((np.abs(z[b]) ** 2).sum(0) + 1e-12)
    ess = uniform_filter1d(((power(high) > power(low) - 3) & (power(high) > np.percentile(power(low), 88) - 30)).astype(float), 3)
    cut = np.clip(d - median_filter(d, (31, 1)) - 4, 0, 18) * high[:, None] * ess
    cut = np.maximum(maximum_filter1d(cut, 3, axis=0), maximum_filter1d(cut, 3, axis=1))
    y = istft(z * 10 ** (-cut / 20), RATE, nperseg=1024, noverlap=768)[1]
    return np.pad(y, (0, max(0, len(x) - len(y))))[: len(x)], float(cut.max())


def deess(x, most=9.0):
    """Turns down only the 3.6-12 kHz part, and only while it is loud beside the voice's own body."""
    s = band(x, 3600, 12000)
    body = np.percentile(level(band(x, 150, 3000), 20)[::480], 88)
    over = level(s, 6) - (body - 14)
    cut = np.clip(over * 0.75, 0, most)
    cut = uniform_filter1d(maximum_filter1d(cut, RATE // 200), RATE // 125)
    return x - s * (1 - 10 ** (-cut / 20)), float(cut.max())


def ride(x, ms, strength, most=9.0):
    """A hand on the fader: brings every word towards the same loudness. Gaps are never
    turned up, so breaths and the room stay down."""
    step = RATE // 200
    ear = band(x, 150, 9000) + 0.58 * band(x, 1500, 9000)  # roughly how loudness is heard: more weight above 1.5 kHz
    e = uniform_filter1d(ear ** 2, RATE // 16)[::step]
    d = 10 * np.log10(e + 1e-12)
    talk = (d > np.percentile(d, 90) - 20).astype(float)
    w = ms / 5 / 2.5
    near = gaussian_filter1d(talk, w)
    loud = gaussian_filter1d(d * talk, w) / np.maximum(near, 1e-9)
    sure = near > 0.05
    g = np.clip((np.median(loud[talk > 0]) - loud) * strength, -most, most)
    g = np.interp(np.arange(len(g)), np.flatnonzero(sure), g[sure])
    g = np.where(g > 0, g * np.clip(gaussian_filter1d(talk, 8) * 2.5, 0, 1), g)
    return x * 10 ** (np.interp(np.arange(len(x)), np.arange(len(g)) * step, uniform_filter1d(g, 9)) / 20)


def voiced(x):
    return float(np.percentile(level(x, 50)[::480], 86))


def room(x, wet=-13.0):
    """Puts the voice about a metre away in a small furnished room: a few early reflections, then a short soft tail.
    `wet` is the room's level beside the voice, in dB."""
    rng = np.random.default_rng(4)
    n = int(RATE * 0.32)
    t = np.arange(n) / RATE
    h = rng.standard_normal(n) * 10 ** (-3 * t / 0.28) * np.clip((t - 0.012) / 0.02, 0, 1) * 0.10
    for ms, a in ((6.1, 0.62), (9.7, -0.50), (13.9, 0.44), (19.3, 0.34), (24.1, -0.28), (31.7, 0.22), (38.9, 0.16)):
        h[int(ms * RATE / 1000)] += a
    h = sosfiltfilt(butter(2, [220, 4500], "band", fs=RATE, output="sos"), np.pad(h, 2000))[2000:]
    y = fftconvolve(x, h)[: len(x)]
    return x + y * np.sqrt(np.mean(x ** 2) / (np.mean(y ** 2) + 1e-15)) * 10 ** (wet / 20)


def run(src, chain, x=None):
    """Filter a file, or sound already in memory, and give it back as numbers."""
    given = ["-f", "f32le", "-ar", str(RATE), "-ac", "1", "-i", "-"] if x is not None else ["-i", str(src)]
    r = subprocess.run(["ffmpeg", "-v", "error", *given, "-af", chain, "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"],
                       input=None if x is None else x.astype("f4").tobytes(), capture_output=True, check=True, creationflags=HIDE)
    return np.frombuffer(r.stdout, "f4").astype("f8")


def clean(src, dst):
    quiet, voice = levels(src)
    gain = max(-20.0, min(40.0, -20 - voice))  # same working level however loud the take was
    quiet = max(-80.0, min(-25.0, quiet + gain))
    x = run(src, ",".join([
        "highpass=f=80", "highpass=f=80",                 # mains hum, desk bumps and rumble
        "volume=%.1fdB" % gain,
        "afftdn=nr=6:nf=%.1f:tn=1" % quiet]))             # steady hiss and fans; more than this leaves chirps
    x, clicks = declick(x)
    x = run(None, ",".join([
        "agate=threshold=%.1fdB:ratio=2:range=-16dB:attack=6:release=220:knee=6:detection=rms" % min(quiet + 9, -32.0),  # dips the room between phrases
        "lowshelf=f=230:t=q:w=0.6:g=-7.5",                # the boom of a mouth close to the mic
        "equalizer=f=330:t=q:w=0.9:g=-4.5",
        "equalizer=f=2700:t=q:w=0.9:g=2.5",               # clearer consonants, below the S sounds
        "highshelf=f=9000:g=-2.5"]), x)                   # a softer top end
    x = ride(ride(x, 600, 0.9), 90, 0.75)                 # even words; gentler on mouth detail than a compressor
    x, tone = dewhistle(x)
    x = run(None, "acompressor=threshold=-21dB:ratio=3.5:attack=12:release=110:knee=4:detection=rms,alimiter=limit=-9dB:attack=4:release=80:level=false", x * 10 ** ((-20 - voiced(x)) / 20))  # the loudest syllables, then stray peaks
    x, cut = deess(x)                                     # after the levelling, which brings S sounds up
    x = room(x)
    norm, pipe = "loudnorm=I=-16:TP=-1.5:LRA=11", ["-f", "f32le", "-ar", str(RATE), "-ac", "1", "-i", "-"]
    raw = x.astype("f4").tobytes()
    r = subprocess.run(["ffmpeg", "-hide_banner", *pipe, "-af", norm + ":print_format=json", "-f", "null", "-"], input=raw, capture_output=True, creationflags=HIDE)
    m = json.loads(re.findall(r"\{[^{}]+\}", r.stderr.decode("utf-8", "replace"))[-1])
    norm += ":linear=true:measured_I=%(input_i)s:measured_TP=%(input_tp)s:measured_LRA=%(input_lra)s:measured_thresh=%(input_thresh)s:offset=%(target_offset)s" % m
    subprocess.run(["ffmpeg", "-y", "-v", "error", *pipe, "-af", norm, "-ar", str(RATE), "-c:a", "pcm_s16le", str(dst)], input=raw, check=True, creationflags=HIDE)
    return "room %.0f dB, %d mouth clicks softened, S whistle down by up to %.0f dB, S sounds by up to %.0f dB" % (quiet - gain, clicks, tone, cut)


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
    try:
        from cad_update_clip import SHOTS
        lines = [t.replace("\n", " ") for s in SHOTS for t in ([s[5]] if isinstance(s[5], str) else [x[1] for x in s[5]])]
    except ImportError:
        lines = []
    OUT.mkdir(parents=True, exist_ok=True)
    w = tk.Tk()
    w.title("Voiceover")
    w.configure(bg=SLATE, padx=26, pady=20)
    w.resizable(False, False)
    names = ["test"] if test_input else mics()
    if not names:
        raise SystemExit("No microphone found.")
    pick = ttk.Combobox(w, values=names, state="readonly", width=48)
    pick.set(names[0])
    pick.pack(anchor="w")
    tk.Label(w, text="\n\n".join(lines), bg=SLATE, fg=INK, font=("Tahoma", 17), justify="left", wraplength=620).pack(anchor="w", pady=20)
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
        rec["text"], rec["state"], pick["state"] = "Record", "disabled", "readonly"
        n = 1 + max([int(p.stem[5:7]) for p in OUT.glob("take-[0-9][0-9].wav")] or [0])
        take = OUT / ("take-%02d.wav" % n)
        with wave.open(str(take), "wb") as f:
            f.setnchannels(1), f.setsampwidth(2), f.setframerate(RATE), f.writeframes(b"".join(m.kept))
        st["take"], st["busy"], say["text"] = take, True, "Cleaning up..."

        def work():
            try:
                clean(take, take.with_name(take.stem + "-clean.wav"))
                st["done"] = "Saved %s.%s" % (take.stem, "  It clipped: turn the gain down a little and go again." if st["clip"] else "")
            except Exception as e:
                st["done"] = "Kept the raw take, but could not clean it: %s" % e
        threading.Thread(target=work, daemon=True).start()

    def play(tail):
        winsound.PlaySound(str(st["take"].with_name(st["take"].stem + tail + ".wav")), winsound.SND_FILENAME | winsound.SND_ASYNC)

    rec, raw, nice = button("Record", record), button("Play raw", lambda: play("")), button("Play cleaned", lambda: play("-clean"))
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
            rec["state"] = raw["state"] = "normal"
            nice["state"] = "normal" if st["take"].with_name(st["take"].stem + "-clean.wav").exists() else "disabled"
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
    if test_input:  # presses its own buttons: record 6 s, wait for the filter, close
        w.after(1500, record), w.after(7500, record), w.after(17000, bye)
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
