"""Sound for the callout clips: interface clicks and a soft ambient bed, all made here with numpy.

No samples and no downloaded music, so nothing to license or credit. callouts.py --sound calls make(); the times
come from the same cue file as the picture, so moving a callout moves its sound.
"""
import wave

import numpy as np

RATE = 48000
rng = np.random.default_rng


def hz(note):  # MIDI note number
    return 440 * 2 ** ((note - 69) / 12)


def ramp(n, attack, release):
    """0..1 gain: fade in and out over so many seconds."""
    t = np.arange(n) / RATE
    return np.clip(t / attack, 0, 1) * np.clip((n / RATE - t) / release, 0, 1)


def band(x, lo, hi):
    """Keep lo..hi Hz, soft edges."""
    n = len(x) + RATE // 4  # room for the filter to ring out, or it wraps round to the other end
    f = np.fft.rfftfreq(n, 1 / RATE)
    g = 1 / (1 + (f / hi) ** 6) * (1 - 1 / (1 + (f / lo) ** 4))
    return np.fft.irfft(np.fft.rfft(x, n) * g, n)[:len(x)]


def crush(x):
    """The grain of an old sound card: 22 kHz, 8 bit."""
    x = band(x, 60, 8000)
    x = np.repeat(x[::2], 2)[:len(x)]
    return np.round(x / max(abs(x).max(), 1e-9) * 127) / 127


def click(freq, length=0.03, seed=0):
    t = np.arange(int(RATE * 0.12)) / RATE
    noise = rng(seed).normal(size=len(t)) * np.exp(-t / 0.0015)
    return crush(0.5 * noise + np.sin(2 * np.pi * freq * t) * np.exp(-t / (length / 3)))


def chime(notes, step=0.07, decay=0.3):
    """Two-operator FM bell, like a sound card's MIDI synth."""
    out = np.zeros(int(RATE * (step * len(notes) + decay * 4)))
    for i, n in enumerate(notes):
        a = int(RATE * step * i)
        t = np.arange(len(out) - a) / RATE
        w = 2 * np.pi * hz(n) * t
        out[a:] += np.sin(w + 1.6 * np.exp(-t / 0.08) * np.sin(2 * w)) * np.exp(-t / decay) * np.clip(t / 0.002, 0, 1)
    return crush(out * ramp(len(out), 0.001, 0.05))


def sweep(f0, f1, length):
    t = np.arange(int(RATE * length)) / RATE
    f = f0 * (f1 / f0) ** (t / length)
    return crush(np.sin(2 * np.pi * np.cumsum(f) / RATE) * np.sin(np.pi * t / length) ** 2)


def events(cues, tabs, step) -> list:
    """(second, sound, gain) for everything that moves on screen."""
    out, it = [], cues.get("intro")
    if it:
        out += [(0.12 * i + 0.1, click(900 + 90 * i, seed=i), 0.30) for i in range(4)]
        out += [(0.65, chime([74, 81, 86]), 0.34), (it["until"] - tabs - 0.1, click(500), 0.22)]
        out += [(it["until"] - tabs + step * i, click(1500, 0.02, seed=9), 0.36) for i in range(4)]
        out += [(it["until"], click(700, 0.05), 0.42), (it["until"], sweep(180, 720, it["expand"]), 0.16)]
    for c in cues["cues"]:
        out += [(c["in"], click(1200, 0.02), 0.26), (c["in"] + 0.38, chime([78, 81], 0.06, 0.2), 0.26),
                (c["out"] - 0.2, click(500), 0.20)]
    return out


CHORDS = [(38, 57, 62, 66, 69, 76), (35, 54, 62, 66, 69, 73), (43, 55, 59, 62, 66, 69), (45, 57, 59, 64, 69, 71)]
MELODY = [81, 78, 76, 74, 73, 76, 78, 74, 71, 74, 78, 69, 76, 71, 73, 69]
BAR = 5.2  # s a chord


def ambient(seconds):
    """Slow detuned pad on four chords, a few quiet bell notes, a long reverb. Stereo, (n, 2)."""
    n = int(RATE * seconds)
    dry = np.zeros((n + RATE, 2))
    for b in range(int(seconds / BAR) + 1):
        a = int(max(b * BAR - 0.8, 0) * RATE)
        m = min(int(RATE * (BAR + 1.6)), len(dry) - a)
        if m <= 0:
            break
        t, env = np.arange(m) / RATE, ramp(m, 1.6 if b else 0.8, 1.6)
        for i, note in enumerate(CHORDS[b % 4]):
            for side in (0, 1):
                for det in (-3.5, 3.5):  # cents
                    f = hz(note + (det + side * 1.7) / 100)
                    ph = rng(note * 8 + side * 2 + (det > 0)).uniform(0, 6.28, 5)
                    for h in range(1, 6):
                        drift = 1 + 0.35 * np.sin(2 * np.pi * (0.07 + 0.03 * i) * t + ph[h - 1])
                        dry[a:a + m, side] += env * drift * np.sin(2 * np.pi * f * h * t + ph[h - 1]) / h ** 2.2 * (
                            0.7 if i == 0 else 0.5)
        for j in range(4):  # bells between the beats
            at = int((b * BAR + 0.65 + j * BAR / 4) * RATE)
            if at + RATE // 4 < n:
                t = np.arange(min(int(RATE * 2.5), len(dry) - at)) / RATE
                w = 2 * np.pi * hz(MELODY[(4 * b + j) % 16]) * t
                bell = np.sin(w + 0.5 * np.exp(-t / 0.2) * np.sin(3 * w)) * np.exp(-t / 0.7) * np.clip(t / 0.01, 0, 1)
                pan = 0.35 + 0.3 * (j % 2)
                dry[at:at + len(t)] += 0.55 * bell[:, None] * (1 - pan, pan)
    k = int(RATE * 2.8)
    room = rng(5).normal(size=(k, 2)) * np.exp(-np.arange(k) / RATE / 0.75)[:, None]
    room /= np.sqrt((room ** 2).sum(0))
    size = len(dry) + k
    wet = np.fft.irfft(np.fft.rfft(dry, size, 0) * np.fft.rfft(room, size, 0), size, 0)
    out = np.stack([band((dry + 0.6 * wet[:len(dry)])[:, s], 45, 3500) for s in (0, 1)], 1)[:n]
    return out / np.sqrt((out ** 2).mean()) * ramp(n, 0.4, 1.8)[:, None]


def make(cues, seconds, path, tabs, step, music=True, effects=True):
    n = int(RATE * seconds)
    out = ambient(seconds) * 10 ** (-25 / 20) if music else np.zeros((n, 2))
    for at, snd, gain in events(cues, tabs, step) if effects else ():
        a = int(at * RATE)
        m = min(len(snd), n - a)
        if m > 0:
            out[a:a + m] += (snd[:m] * gain)[:, None]
    peak = abs(out).max()
    if peak > 0.84:  # -1.5 dB
        out *= 0.84 / peak
    with wave.open(path, "wb") as w:
        w.setnchannels(2), w.setsampwidth(2), w.setframerate(RATE)
        w.writeframes((out * 32767).astype("<i2").tobytes())
