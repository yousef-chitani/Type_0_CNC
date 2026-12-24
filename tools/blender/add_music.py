"""Put a music track under a finished clip: picks a stretch that loops with the clip, and dips it while the voice speaks. Needs ffmpeg.

    python tools/blender/add_music.py <clip.mp4> <track> <out.mp4> [repeat length in s] [music level, dB] [start, s]

The track is sped up or slowed by up to 3.5% so a whole number of repeats fills the clip exactly."""
import subprocess
import sys

import numpy as np

RATE = 48000


def read(path, rate=RATE, ch=2):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", str(ch), "-ar", str(rate), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, "f4").reshape(-1, ch)


def flux(x, rate, hop):
    s = np.stack([np.abs(np.fft.rfft(x[i:i + 1024] * np.hanning(1024)))[:200] for i in range(0, len(x) - 1024, hop)])
    s = np.log1p(30 * s)
    return s, np.maximum(0, np.diff(s, axis=0)).sum(1)


def best_start(path, length):
    """The beat where the music before the stretch is most like the end of the stretch, so the join is not heard."""
    rate, hop = 11025, 110
    s, on = flux(read(path, rate, 1)[:, 0], rate, hop)
    n, w = round(length * rate / hop), round(2 * rate / hop)
    loud = s.mean(1)
    s = s - s.mean(1, keepdims=True)
    s /= np.linalg.norm(s, axis=1, keepdims=True) + 1e-9
    ok = np.convolve(loud, np.ones(n) / n, "valid")
    best = []
    for i in range(w, len(on) - n - w):
        if on[i] < np.percentile(on[max(0, i - 130):i + 130], 98) or ok[i] < 0.9 * np.median(loud):
            continue
        best.append(((s[i - w:i + w] * s[i + n - w:i + n + w]).sum(1).mean(), i * hop / rate))
    best.sort(reverse=True)
    print("best joins (likeness, start s):", [(round(float(a), 3), round(b, 2)) for a, b in best[:6]])
    return best[0][1]


def main(clip, track, out, repeat=2.58, level=-27, start=None):
    repeat, level = float(repeat), float(level)
    voice = read(clip)
    n = len(voice)
    secs = n / RATE
    length = round(secs / repeat) * repeat
    assert abs(length / secs - 1) < 0.035, "no whole number of repeats fits"
    start = best_start(track, length) if start is None else float(start)
    x = read(track)
    fade = 0.03  # blends the end of the stretch into the music just before its start
    a = np.arange(n) / RATE * length / secs + start
    grid = np.arange(len(x)) / RATE
    m = np.stack([np.interp(a, grid, x[:, c]) for c in (0, 1)], 1)
    k = int(fade * RATE)
    r = np.linspace(0, 1, k)[:, None]
    before = np.stack([np.interp(a[-k:] - length, grid, x[:, c]) for c in (0, 1)], 1)
    m[-k:] = m[-k:] * np.cos(r * np.pi / 2) + before * np.sin(r * np.pi / 2)
    m *= 10 ** (level / 20) / np.sqrt((m ** 2).mean())
    hop = RATE // 100  # dip 6 dB under speech: quick down, slow back up, wrapping round the loop
    v = voice[: n // hop * hop, 0].reshape(-1, hop)
    talk = (20 * np.log10(np.sqrt((v ** 2).mean(1)) + 1e-6) > -40).astype(float)
    g, cur = np.zeros(len(talk)), 0.0
    for _ in range(2):
        for i in range(len(talk)):
            want = talk[i:i + 12].max()  # looks 0.12 s ahead
            cur += (want - cur) * (0.12 if want > cur else 0.02)
            g[i] = cur
    gain = 10 ** (-6 * np.interp(np.arange(n) / hop, np.arange(len(g)), g) / 20)
    y = voice + m * gain[:, None]
    y = y * min(1, 10 ** (-1.5 / 20) / np.abs(y).max())
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", clip, "-f", "f32le", "-ar", str(RATE), "-ac", "2", "-i", "-", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out], input=y.astype("f4").tobytes(), check=True)
    db = lambda q: 20 * np.log10(np.sqrt((q ** 2).mean()) + 1e-9)
    t = np.repeat(talk, hop) > 0
    q = len(t)
    print("%s: %.2f s from %.2f s, speed x%.4f; while speaking: voice %.1f dB, music %.1f; between lines: music %.1f" % (
        out, secs, start, length / secs, db(voice[:q][t]), db((m * gain[:, None])[:q][t]), db((m * gain[:, None])[:q][~t])))


if __name__ == "__main__":
    main(*sys.argv[1:])
