"""Subtitles for the update clips: no box, light sans words that arrive as they are spoken, one phrase in an italic serif.

A line is a list of (seconds, word); a word in *stars* is the italic one, "/" starts a new row.
Fonts: Helvetica Neue LT Pro (installed for this user) and Georgia Italic."""
import os
from functools import lru_cache

from PIL import Image, ImageDraw, ImageFilter, ImageFont

SANS = os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts\Helvetica Neue LT Pro 55 Roman.otf")
SERIF = "C:/Windows/Fonts/georgiai.ttf"
SIZE, ROW, SPACE, BOTTOM = 62, 80, 17, 1270  # px on a 1080 x 1350 frame; BOTTOM = baseline of the last row
INK, RISE, FADE = (250, 249, 246), 14, 0.22


@lru_cache
def fonts():
    return ImageFont.truetype(SANS, SIZE), ImageFont.truetype(SERIF, SIZE + 4)


@lru_cache
def scrim(w, h):
    """The picture darkens a little towards the bottom, so white words read on wood and white panels."""
    a = Image.new("L", (1, h))
    for y in range(h):
        k = max(0, (y - h * 0.74) / (h * 0.26))
        a.putpixel((0, y), int(205 * k * k * (3 - 2 * k)))
    im = Image.new("RGBA", (w, h), (17, 20, 28, 255))
    im.putalpha(a.resize((w, h)))
    return im


def draw(img, words, t, until):
    """Draws the line at t seconds; it fades out just before `until`."""
    img.alpha_composite(scrim(*img.size))
    rows = [[]]
    for start, w in words:
        if w.startswith("/"):
            rows.append([])
            w = w[1:]
        rows[-1].append((start, w.strip("*"), fonts()[w.startswith("*")]))
    layer = Image.new("RGBA", img.size, (*INK, 0))
    d = ImageDraw.Draw(layer)
    out = min(1, max(0, (until - t) / 0.12))
    for r, row in enumerate(rows):
        x = (img.width - sum(f.getlength(w) for _, w, f in row) - SPACE * (len(row) - 1)) / 2
        if x < 50:
            raise SystemExit("subtitle too wide: %s" % " ".join(w for _, w, _ in row))
        y = BOTTOM - ROW * (len(rows) - 1 - r)
        for start, w, f in row:
            k = min(1, max(0, (t - start + 0.06) / FADE))
            k = 1 - (1 - k) ** 3
            if k:
                d.text((x, y + RISE * (1 - k)), w, font=f, anchor="ls", fill=(*INK, int(255 * k * out)))
            x += f.getlength(w) + SPACE
    glow = Image.new("RGBA", img.size, (8, 10, 15, 0))
    glow.putalpha(layer.getchannel("A").filter(ImageFilter.GaussianBlur(9)).point(lambda a: int(a * 0.75)))
    img.alpha_composite(glow)
    img.alpha_composite(layer)
