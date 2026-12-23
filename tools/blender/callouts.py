"""Draw animated text callouts (and captions) on rendered clip frames, then encode. Plain Python + Pillow + ffmpeg.

    python tools/blender/callouts.py CUES.json FRAMES_DIR OUT.mp4 [--check] [--frame N out.png]
                                     [--voice voice.m4a] [--captions captions.srt]

FRAMES_DIR holds f####.png and tracks.json, both from render_clip.py. The frames stay clean: change words,
timing or captions here without a new render. The checks always run first and stop the job if they fail.

Cue file (tools/blender/cues/<clip>.json), picture 1080 x 1350 (4:5):
  keep_clear  pattern of the parts no box may cover
  cues        id; title, sub (the words); part (pattern of the part's name, then its parents' names joined by
              " | "); at (mm in the modelled pose: the nearest surface point of the part is followed);
              box (top left corner, px); in, out (s); source (BOM row or decision the words come from)
The box stands still and only the leader follows the part, so the text is steady to read.
"""
import argparse
import glob
import json
import os
import re
import subprocess

from PIL import Image, ImageDraw, ImageFont

SS = 2  # the overlay is drawn at twice the size, then scaled down: smooth edges
MARGIN = 54  # px, nothing closer to the edge
CAPTION_TOP = 1180  # px: from here down is for captions only
ACCENT, INK, SOFT, PANEL = (255, 86, 48), (255, 255, 255), (201, 208, 214), (14, 17, 20)
FONT = "C:/Windows/Fonts/bahnschrift.ttf"
TITLE, SUB, CAPTION = 50, 36, 44  # px
PAD_X, PAD_Y, GAP, BAR = 30, 22, 8, 7


def font(size, weight):
    f = ImageFont.truetype(FONT, size)
    f.set_variation_by_name(weight)
    return f


def ease(u):
    u = min(max(u, 0.0), 1.0)
    return 1 - (1 - u) ** 3


def box_size(c):
    t, s = font(TITLE, "SemiBold").getbbox(c["title"]), font(SUB, "Regular").getbbox(c["sub"])
    return round(max(t[2], s[2]) + 2 * PAD_X + BAR), TITLE + GAP + SUB + 2 * PAD_Y


def rect(c):
    (x, y), (w, h) = c["box"], box_size(c)
    return x, y, x + w, y + h


def hull(pts):
    pts = sorted(set(map(tuple, pts)))
    def half(ps):
        out = []
        for p in ps:
            while len(out) > 1 and ((out[-1][0] - out[-2][0]) * (p[1] - out[-2][1])
                                    - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0])) <= 0:
                out.pop()
            out.append(p)
        return out
    return half(pts)[:-1] + half(pts[::-1])[:-1]


def check(cues, tr) -> list:
    """Everything that would make a callout wrong or unreadable; empty when fine."""
    bad, (w, h), fps = [], tr["size"], tr["fps"]
    for c in cues["cues"]:
        x0, y0, x1, y1 = rect(c)
        if x0 < MARGIN or y0 < MARGIN or x1 > w - MARGIN or y1 > CAPTION_TOP:
            bad.append("%s: box %s leaves the safe area" % (c["id"], (x0, y0, x1, y1)))
        if c["out"] * fps > tr["frames"]:
            bad.append("%s: ends after the clip" % c["id"])
        a, b = int(c["in"] * fps), min(int(c["out"] * fps), tr["frames"])
        for f in range(a, b):
            x, y, seen, by = tr["cues"][c["id"]][f]
            if not seen:
                bad.append("%s: part hidden at %.1f s by %s" % (c["id"], f / fps, by or "nothing (off the part)"))
                break
            if not (0.02 < x < 0.98 and 0.02 < y < 0.98):
                bad.append("%s: part leaves the picture at %.1f s" % (c["id"], f / fps))
                break
        for f, parts in tr["keep"]:
            if not a <= f - 1 < b:
                continue
            m = Image.new("1", (w, h))
            d = ImageDraw.Draw(m)
            for p in parts:
                q = hull([(px * w, py * h) for px, py in p])
                if len(q) > 2:
                    d.polygon(q, fill=1)
            if m.crop((x0, y0, x1, y1)).getbbox():
                bad.append("%s: box covers a key part at %.1f s" % (c["id"], f / fps))
                break
        for o in cues["cues"]:
            r = rect(o)
            if o["id"] > c["id"] and o["in"] < c["out"] and c["in"] < o["out"] and not (
                    r[0] > x1 or r[2] < x0 or r[1] > y1 or r[3] < y0):
                bad.append("%s and %s overlap" % (c["id"], o["id"]))
    return bad


def leader(c, tip):
    """From the box edge nearest to the part: straight out of the box, then to the part."""
    x0, y0, x1, y1 = rect(c)
    cx = min(max(tip[0], x0 + 40), x1 - 40)
    if tip[1] > y1 or tip[1] < y0:  # box above or below
        y = y1 if tip[1] > y1 else y0
        cx = x0 + 60 if tip[0] < x0 + 60 else x1 - 60 if tip[0] > x1 - 60 else cx
        return [(cx, y), (cx, y + (28 if y == y1 else -28)), tip]
    x = x1 if tip[0] > x1 else x0
    return [(x, (y0 + y1) / 2), (x + (28 if x == x1 else -28), (y0 + y1) / 2), tip]


def along(pts, u):
    """The first part (0..1 of the length) of a polyline."""
    seg = [((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5 for a, b in zip(pts, pts[1:])]
    left, out = u * sum(seg), [pts[0]]
    for a, b, s in zip(pts, pts[1:], seg):
        if left >= s:
            out.append(b)
            left -= s
            continue
        out.append((a[0] + (b[0] - a[0]) * left / s, a[1] + (b[1] - a[1]) * left / s))
        break
    return out


def draw_callout(img, c, tip, t):
    """t: s since the cue began. Dot on the part, line up to the box, box opens, words fade in; the reverse, faster."""
    left = c["out"] - c["in"] - t
    dot = ease(t / 0.25) * ease(left / 0.15)
    line = ease((t - 0.12) / 0.4) * ease((left - 0.05) / 0.25)
    wipe = ease((t - 0.4) / 0.35) * ease((left - 0.15) / 0.25)
    words = ease((t - 0.6) / 0.35) * ease((left - 0.25) / 0.2)
    lay = Image.new("RGBA", (img.width * SS, img.height * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    def s(p):
        return [(x * SS, y * SS) for x, y in p]
    if line > 0:
        path = s(along(leader(c, tip)[::-1], line))
        d.line(path, fill=(0, 0, 0, 120), width=8 * SS, joint="curve")
        d.line(path, fill=(*INK, 255), width=3 * SS, joint="curve")
    if dot > 0:
        for r, col in ((15 * dot, (0, 0, 0, 120)), (12 * dot, (*INK, 255)), (7 * dot, (*ACCENT, 255))):
            d.ellipse(s([(tip[0] - r, tip[1] - r), (tip[0] + r, tip[1] + r)]), fill=col)
    if wipe > 0:
        x0, y0, x1, y1 = rect(c)
        x1 = x0 + max(BAR, (x1 - x0) * wipe)
        d.rounded_rectangle(s([(x0, y0), (x1, y1)]), 6 * SS, fill=(*PANEL, 232), outline=(255, 255, 255, 60), width=SS)
        d.rectangle(s([(x0, y0), (x0 + BAR, y1)]), fill=(*ACCENT, 255))
        if words > 0:
            a, x = round(255 * words), x0 + BAR + PAD_X
            d.text((x * SS, (y0 + PAD_Y - 4) * SS), c["title"], font=font(TITLE * SS, "SemiBold"), fill=(*INK, a))
            d.text((x * SS, (y0 + PAD_Y + TITLE + GAP - 2) * SS), c["sub"], font=font(SUB * SS, "Regular"), fill=(*SOFT, a))
    img.alpha_composite(lay.resize(img.size, Image.LANCZOS))


def read_srt(path) -> list:
    def sec(x):
        h, m, s = x.replace(",", ".").split(":")
        return int(h) * 3600 + int(m) * 60 + float(s)
    out = []
    for block in re.split(r"\n\s*\n", open(path, encoding="utf-8-sig").read().strip()):
        rows = block.splitlines()
        i = next(i for i, r in enumerate(rows) if "-->" in r)
        a, b = rows[i].split("-->")
        out.append((sec(a.strip()), sec(b.strip()), "\n".join(rows[i + 1:])))
    return out


def draw_caption(img, text):
    f, d = font(CAPTION, "SemiBold"), ImageDraw.Draw(img, "RGBA")
    x0, y0, x1, y1 = d.multiline_textbbox((img.width / 2, 0), text, font=f, anchor="ma", align="center", spacing=10)
    if x1 - x0 > img.width - 2 * MARGIN - 40 or y1 > img.height - MARGIN - CAPTION_TOP:
        raise SystemExit("caption too long, break or split it: %r" % text)
    y = CAPTION_TOP + 14
    d.rounded_rectangle((x0 - 20, y + y0 - 12, x1 + 20, y + y1 + 14), 8, fill=(*PANEL, 215))
    d.multiline_text((img.width / 2, y), text, font=f, anchor="ma", align="center", spacing=10, fill=INK)


def frame(cues, tr, frames_dir, f, captions=()):
    img, t = Image.open(os.path.join(frames_dir, "f%04d.png" % f)).convert("RGBA"), (f - 1) / tr["fps"]
    k = tr["size"]
    if list(img.size) != k:  # low-resolution preview frames
        img = img.resize(k, Image.LANCZOS)
    for c in cues["cues"]:
        if c["in"] <= t < c["out"]:
            x, y = tr["cues"][c["id"]][f - 1][:2]
            draw_callout(img, c, (x * k[0], y * k[1]), t - c["in"])
    for a, b, text in captions:
        if a <= t < b:
            draw_caption(img, text)
    return img.convert("RGB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cues"), ap.add_argument("frames"), ap.add_argument("out")
    ap.add_argument("--check", action="store_true", help="checks only")
    ap.add_argument("--frame", type=int, help="one still instead of the clip")
    ap.add_argument("--voice"), ap.add_argument("--captions")
    a = ap.parse_args()
    cues = json.load(open(a.cues, encoding="utf-8"))
    tr = json.load(open(os.path.join(a.frames, "tracks.json"), encoding="utf-8"))
    bad = check(cues, tr)
    print("\n".join(bad) or "checks passed: %d callouts" % len(cues["cues"]))
    if bad:
        raise SystemExit(1)
    if a.check:
        return
    caps = read_srt(a.captions) if a.captions else ()
    if a.frame:
        frame(cues, tr, a.frames, a.frame, caps).save(a.out)
        return
    have = len(glob.glob(os.path.join(a.frames, "f[0-9]*.png")))
    if have != tr["frames"]:
        raise SystemExit("%d of %d frames rendered" % (have, tr["frames"]))
    w, h = tr["size"]
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (w, h),
           "-r", str(tr["fps"]), "-i", "-"]
    if a.voice:  # even loudness; padded with silence to the length of the clip
        cmd += ["-i", a.voice, "-af", "highpass=f=80,loudnorm=I=-16:TP=-1.5,apad", "-c:a", "aac", "-b:a", "192k",
                "-ar", "48000", "-t", "%.3f" % (tr["frames"] / tr["fps"])]
    cmd += ["-c:v", "libx264", "-crf", "17", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", a.out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(1, tr["frames"] + 1):
        p.stdin.write(frame(cues, tr, a.frames, f, caps).tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit("ffmpeg failed")
    print("wrote", a.out)


if __name__ == "__main__":
    main()
