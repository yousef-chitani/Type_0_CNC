"""Lay pieces of raw takes on one timeline, with the room's own sound between them; clean the result afterwards in one go.

    python tools/blender/voice_join.py <pieces.txt> <out.wav>

pieces.txt: "length <s>", "room <take.wav> <from> <to>" (a silent stretch), then "<take.wav> <from> <to> <at> [gain in dB]" per piece."""
import sys
import wave
from pathlib import Path

import numpy as np

RATE = 48000


def read(path):
    with wave.open(str(path)) as w:
        assert w.getframerate() == RATE and w.getnchannels() == 1
        return np.frombuffer(w.readframes(w.getnframes()), "<i2").astype("f4")


def main(table, out):
    rows, here = [r.split() for r in Path(table).read_text("utf-8").splitlines() if r.strip()], Path(table).parent
    n = round(float(rows[0][1]) * RATE)
    _, name, a, b = rows[1]
    room = read(here / name)[int(float(a) * RATE):int(float(b) * RATE)]
    k = RATE // 20
    r = np.linspace(0, 1, k)
    loop = room[:-k].copy()
    loop[:k] = room[:k] * np.sqrt(r) + room[-k:] * np.sqrt(1 - r)
    y, end = np.tile(loop, n // len(loop) + 1)[:n], 0
    for name, a, b, at, *gain in rows[2:]:
        x, i = read(here / name)[int(float(a) * RATE):int(float(b) * RATE)] * 10 ** (float(*gain or [0]) / 20), round(float(at) * RATE)
        assert i >= end - k and i + len(x) <= n, "pieces overlap or run over at %s" % at
        g = np.ones(len(x))
        g[: k // 2], g[-(k // 2):] = np.linspace(0, 1, k // 2), np.linspace(1, 0, k // 2)
        y[i:i + len(x)] = x * np.sqrt(g) + y[i:i + len(x)] * np.sqrt(1 - g)
        end = i + len(x)
    with wave.open(str(out), "wb") as w:
        w.setnchannels(1), w.setsampwidth(2), w.setframerate(RATE), w.writeframes(y.clip(-32768, 32767).astype("<i2").tobytes())


if __name__ == "__main__":
    main(*sys.argv[1:3])
