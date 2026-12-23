"""Draw animated text callouts (and captions) on rendered clip frames, then encode. Plain Python + Pillow + ffmpeg.

    python tools/blender/callouts.py CUES.json FRAMES_DIR OUT.mp4 [--check] [--frame N out.png]
                                     [--voice voice.m4a] [--captions captions.srt] [--end SECONDS]

FRAMES_DIR holds f####.png and tracks.json, both from render_clip.py. The frames stay clean: change words,
timing or captions here without a new render. The checks always run first and stop the job if they fail.

Cue file (tools/blender/cues/<clip>.json), picture 1080 x 1350 (4:5):
  keep_clear  pattern of the parts no box may cover
  cues        id; title, sub (the words); part (pattern of the part's name, then its parents' names joined by
              " | "); at (mm in the modelled pose: the nearest surface point of the part is followed);
              box (top left corner, px); in, out (s); source (BOM row or decision the words come from)
  intro       optional split screen: until, expand (s), title, sub, main (label), cams: [{dir, label}] with the
              same frames from other cameras in FRAMES_DIR/<dir>/ (render_clip.py motion_feed:feed_top ...)
Look: a small terminal window that switches on, types its words and blinks; brackets lock on to the part.
The box stands still and only the leader follows the part, so the text is steady to read.
"""
import argparse
import json
import os
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

SS = 2  # the overlay is drawn at twice the size, then scaled down: smooth edges
MARGIN = 54  # px, nothing closer to the edge
CAPTION_TOP = 1180  # px: from here down is for captions only
GREEN, INK, SOFT, PANEL = (94, 255, 176), (236, 255, 245), (150, 214, 184), (4, 12, 10)
MONO, MONO_B, UI = "C:/Windows/Fonts/consola.ttf", "C:/Windows/Fonts/consolab.ttf", "C:/Windows/Fonts/bahnschrift.ttf"
TAB, TITLE, SUB, CAPTION = 24, 48, 34, 44  # px
PAD_X, PAD_Y, GAP, BAR = 24, 18, 12, 42


def font(size, bold=False):
    return ImageFont.truetype(MONO_B if bold else MONO, size)


def ease(u):
    u = min(max(u, 0.0), 1.0)
    return 1 - (1 - u) ** 3


def box_size(c):
    w = max(font(TITLE, True).getlength("> " + c["title"]), font(SUB).getlength(c["sub"] + "_"))
    return round(w + 2 * PAD_X), BAR + TITLE + GAP + SUB + 2 * PAD_Y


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
    if "intro" in cues and cues["cues"][0]["in"] < cues["intro"]["until"] + cues["intro"]["expand"]:
        bad.append("the first callout starts during the split screen")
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


def glow(img, lay, size=7, strength=0.8):
    """Put a drawn layer on the picture with a soft shine round its bright lines."""
    small = lay.resize((img.width // 2, img.height // 2), Image.BILINEAR)
    halo = Image.new("RGB", small.size)
    halo.paste(small.convert("RGB"), mask=small.getchannel("A"))
    halo = ImageEnhance.Brightness(halo.filter(ImageFilter.GaussianBlur(size / 2))).enhance(strength)
    img.alpha_composite(lay.resize(img.size, Image.LANCZOS))
    img.paste(ImageChops.add(img.convert("RGB"), halo.resize(img.size, Image.BILINEAR)))


def brackets(d, box, arm, width, fill):
    """The four corners of a frame."""
    x0, y0, x1, y1 = box
    for x, y, sx, sy in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        d.line([(x + sx * arm, y), (x, y), (x, y + sy * arm)], fill=fill, width=width)


def terminal(d, box, tab, title, sub, t, left, prompt="> "):
    """Window in overlay pixels (times SS): opens like an old screen, then types at a steady pace."""
    x0, y0, x1, y1 = (v * SS for v in box)
    open_ = ease(t / 0.22) * ease(left / 0.16)
    if open_ <= 0:
        return
    mid = (y0 + y1) / 2
    y0o, y1o = mid - (mid - y0) * open_, mid + (y1 - mid) * open_
    d.rectangle((x0, y0o, x1, y1o), fill=(*PANEL, 232), outline=(*GREEN, 190), width=2 * SS)
    if open_ < 0.97:
        return
    d.rectangle((x0, y0, x1, y0 + BAR * SS), fill=(12, 48, 36, 236), outline=(*GREEN, 190), width=2 * SS)
    for yy in range(int(y0 + (BAR + 4) * SS), int(y1), 4 * SS):  # scan lines
        d.line((x0 + 2 * SS, yy, x1 - 2 * SS, yy), fill=(0, 0, 0, 232), width=SS)
    d.text((x0 + PAD_X * SS, y0 + BAR * SS / 2), tab, font=font(TAB * SS), fill=(*GREEN, 255), anchor="lm")
    for i in range(3):  # window buttons
        bx, by = x1 - (22 + 22 * i) * SS, y0 + BAR * SS / 2
        d.rectangle((bx - 5 * SS, by - 5 * SS, bx + 5 * SS, by + 5 * SS), outline=(*GREEN, 200), width=SS)
    n = int(max(t - 0.25, 0) * 42)  # letters so far
    a, b = title[:n], sub[:max(n - len(title), 0)]
    x, y, y2 = x0 + PAD_X * SS, y0 + (BAR + PAD_Y - 2) * SS, y0 + (BAR + PAD_Y + TITLE + GAP) * SS
    f1, f2 = font(TITLE * SS, True), font(SUB * SS)
    d.text((x, y), prompt, font=f1, fill=(*GREEN, 255))
    d.text((x + f1.getlength(prompt), y), a, font=f1, fill=(*INK, 255))
    d.text((x, y2), b, font=f2, fill=(*SOFT, 255))
    typing = n < len(title) + len(sub)
    if typing or t % 0.8 < 0.45:
        f, cx, cy, h = (f1, x + f1.getlength(prompt + a), y, TITLE) if n <= len(title) else (f2, x + f2.getlength(b), y2, SUB)
        d.rectangle((cx + 4 * SS, cy + 3 * SS, cx + 4 * SS + f.getlength("0") * 0.8, cy + h * SS * 0.95), fill=(*GREEN, 255))


def draw_callout(img, c, tip, t):
    """t: s since the cue began. Brackets lock on, line up to the box, window opens and types; then all off."""
    left = c["out"] - c["in"] - t
    lock, line = ease(t / 0.35), ease((t - 0.2) / 0.3) * ease((left - 0.08) / 0.2)
    lay = Image.new("RGBA", (img.width * SS, img.height * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    x, y = (v * SS for v in tip)
    r = (26 + 70 * (1 - lock)) * SS
    if left > 0.12 or int(left * 24) % 2:
        for w, col in ((7, (0, 0, 0, 150)), (3, (*GREEN, round(255 * lock)))):  # dark edge: readable on bright metal
            brackets(d, (x - r, y - r, x + r, y + r), 12 * SS, w * SS, col)
            q = (6 if w == 7 else 4) * SS
            d.rectangle((x - q, y - q, x + q, y + q), fill=col)
    if line > 0:
        pts = leader(c, tip)
        a, b = pts[-2], pts[-1]  # stop at the brackets
        n = max(((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5, 1)
        pts[-1] = (b[0] + (a[0] - b[0]) * 28 / n, b[1] + (a[1] - b[1]) * 28 / n)
        path = [(px * SS, py * SS) for px, py in along(pts[::-1], line)]
        d.line(path, fill=(0, 0, 0, 150), width=7 * SS, joint="curve")
        d.line(path, fill=(*GREEN, 255), width=3 * SS, joint="curve")
    terminal(d, rect(c), "type0:/" + c["id"], c["title"], c["sub"], t - 0.4, left)
    glow(img, lay)


def panels(k):
    """Split screen: the four panels, main camera first (top left)."""
    w, h, g = k[0] // 2, k[1] // 2, 4
    return [(x * w + g * x, y * h + g * y, (x + 1) * w - g * (1 - x), (y + 1) * h - g * (1 - y)) for y in (0, 1) for x in (0, 1)]


def draw_intro(img, it, k, t, frames_dir, f):
    """The same moment from four cameras; then the first one grows to the full picture."""
    grow = min(max((t - it["until"]) / it["expand"], 0), 1)
    grow = grow * grow * (3 - 2 * grow)
    out = Image.new("RGBA", tuple(k), (2, 5, 4, 255))
    lay = Image.new("RGBA", (k[0] * SS, k[1] * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    cams = [{"label": it["main"]}] + it["cams"]
    for i in (3, 2, 1, 0):  # the main camera last: it grows over the others
        on = t - 0.1 * i
        if on < 0:
            continue
        box = panels(k)[i]
        if i == 0:
            box = tuple(round(b + (e - b) * grow) for b, e in zip(box, (0, 0, *k)))
            pic = img
        else:
            pic = Image.open(os.path.join(frames_dir, cams[i]["dir"], "f%04d.png" % f)).convert("RGBA")
        w, h = box[2] - box[0], box[3] - box[1]
        pic = pic.resize((w, h), Image.LANCZOS)
        if on < 0.17:  # switches on: two bright flickers
            pic = ImageEnhance.Brightness(pic).enhance((2.2, 0.4, 1.8, 0.7)[min(int(on * 24), 3)])
        out.paste(pic, box[:2])
        if i and grow > 0:
            continue
        a = round(255 * (1 - grow))
        x0, y0, x1, y1 = (v * SS for v in box)
        brackets(d, (x0 + 16 * SS, y0 + 16 * SS, x1 - 16 * SS, y1 - 16 * SS), 26 * SS, 3 * SS, (*GREEN, a))
        tag, tx, ty = "CAM %02d %s" % (i + 1, cams[i]["label"]), x0 + 34 * SS, y0 + 32 * SS if i < 2 else y1 - 62 * SS
        tf = font(28 * SS, True)
        d.rectangle((tx - 8 * SS, ty - 5 * SS, tx + tf.getlength(tag) + 8 * SS, ty + 33 * SS), fill=(*PANEL, a * 200 // 255))
        d.text((tx, ty), tag, font=tf, fill=(*GREEN, a))
    w, h = box_size(it)
    x, y = (k[0] - w) // 2, (k[1] - h) // 2
    terminal(d, (x, y, x + w, y + h), "type0:/", it["title"], it["sub"], t - 0.35, it["until"] - t)
    glow(out, lay)
    return out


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
    f, d = ImageFont.truetype(UI, CAPTION), ImageDraw.Draw(img, "RGBA")
    f.set_variation_by_name("SemiBold")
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
    it = cues.get("intro")
    if it and t < it["until"] + it["expand"]:
        img = draw_intro(img, it, k, t, frames_dir, f)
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
    ap.add_argument("--end", type=float, help="stop after this many seconds (previews)")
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
    if a.end:
        tr["frames"] = min(tr["frames"], round(a.end * tr["fps"]))
    have = sum(os.path.exists(os.path.join(a.frames, "f%04d.png" % f)) for f in range(1, tr["frames"] + 1))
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
    with ThreadPoolExecutor(6) as pool:  # Pillow lets go of the lock while it scales and blurs
        for lo in range(1, tr["frames"] + 1, 24):
            for img in pool.map(lambda f: frame(cues, tr, a.frames, f, caps), range(lo, min(lo + 24, tr["frames"] + 1))):
                p.stdin.write(img.tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit("ffmpeg failed")
    print("wrote", a.out)


if __name__ == "__main__":
    main()
