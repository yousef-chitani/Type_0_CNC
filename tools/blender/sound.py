"""Sound for the callout clips: the PC's own Windows sounds (C:/Windows/Media), placed on what moves on screen.

callouts.py --sound calls make(); the times come from the same cue file as the picture, so moving a callout moves its
sound. The .wav files are Microsoft's: they are read from the PC and never copied into the repo.
A cue may name the sound its box opens with: "sound": "tada" (any file name in MEDIA, without .wav).
"""
import os
import wave

import numpy as np

RATE = 44100
MEDIA = "C:/Windows/Media"
CLICK, MENU = "Windows Navigation Start", "Windows Menu Command"
OPEN, CLOSE = "Windows Restore", "Windows Minimize"


def load(name):
    """(n, 2) samples, same peak for every file, the silence at the start cut off so it lands on time."""
    with wave.open(os.path.join(MEDIA, name + ".wav")) as w:
        if (w.getframerate(), w.getsampwidth()) != (RATE, 2):
            raise SystemExit("%s.wav is not 16 bit, %d Hz: pick another" % (name, RATE))
        x = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, w.getnchannels()) / 32768
    x = np.repeat(x, 2, 1) if x.shape[1] == 1 else x
    x = x / abs(x).max()
    return x[np.argmax(abs(x).max(1) > 0.02):]


def events(cues, tabs, step) -> list:
    """(second, sound, gain) for everything that moves on screen."""
    out, it = [], cues.get("intro")
    if it:
        out += [(0.12 * i + 0.1, MENU, 0.4) for i in range(4)]
        out += [(0.65, it.get("sound", "chimes"), 0.55 if "type" not in cues else 0.3)]
        out += [(it["until"] - tabs + step * i, CLICK, 0.5) for i in range(4)]
        out += [(it["until"], OPEN, 0.55)]
    out += [(t, CLICK, 0.6) for _, t in cues.get("type", ())]
    w = cues.get("wave")
    if w:  # the ripple over the keys: a run of soft clicks
        out += [(w["at"] + w["for"] * i / 12, CLICK, 0.25) for i in range(13)]
    for c in cues["cues"]:
        out += [(c["in"], CLICK, 0.4), (c["in"] + 0.38, c.get("sound", "ding"), 0.55), (c["out"] - 0.2, CLOSE, 0.4)]
    return out


def make(cues, seconds, path, tabs, step):
    n = int(RATE * seconds)
    out = np.zeros((n, 2))
    for at, name, gain in events(cues, tabs, step):
        a, snd = int(at * RATE), load(name)
        m = min(len(snd), n - a)
        if m > 0:
            out[a:a + m] += snd[:m] * gain
    out[-RATE // 10:] *= np.linspace(1, 0, RATE // 10)[:, None]  # nothing is cut off with a click
    out *= min(1, 0.84 / abs(out).max())  # -1.5 dB
    with wave.open(path, "wb") as w:
        w.setnchannels(2), w.setsampwidth(2), w.setframerate(RATE)
        w.writeframes((out * 32767).astype("<i2").tobytes())
