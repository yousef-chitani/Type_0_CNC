"""Draw animated text callouts (and captions) on rendered clip frames, then encode. Plain Python + Pillow + ffmpeg.

    python tools/blender/callouts.py CUES.json FRAMES_DIR OUT.mp4 [--check] [--frame N out.png]
                                     [--voice voice.m4a] [--captions captions.srt] [--end SECONDS]

FRAMES_DIR holds f####.png and tracks.json, both from render_clip.py. The frames stay clean: change words,
timing or captions here without a new render. The checks always run first and stop the job if they fail.

Cue file (tools/blender/cues/<clip>.json), picture 1080 x 1350 (4:5):
  keep_clear  pattern of the parts no box may cover
  cues        id; title (the words, one plain line), sub (optional second line); part (pattern of the part's name, then its parents' names joined by
              " | "); at (mm in the modelled pose: the nearest surface point of the part is followed);
              box (top left corner, px); in, out (s); source (BOM row or decision the words come from)
  intro       optional split screen: until, expand (s), title, sub, main (label), cams: [{dir, label}] with the
              same frames from other cameras in FRAMES_DIR/<dir>/ (render_clip.py motion_feed:feed_top ...)
Look: early-2000s desktop windows (muted orange, bevelled, cream accent; no real program's name or logo).
The box stands still and only the leader follows the part, so the text is steady to read.
"""
import argparse
import json
import os
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor

from PIL import Image, ImageDraw, ImageFont

SS = 2  # the overlay is drawn at twice the size, then scaled down: smooth edges
MARGIN = 54  # px, nothing closer to the edge
CAPTION_TOP = 1180  # px: from here down is for captions only
FACE, WELL, LIGHT, DARK = (190, 112, 62), (102, 58, 36), (232, 170, 124), (66, 37, 22)  # face, sunken field, bevels
ACCENT, INK, SOFT, DESK = (250, 214, 160), (255, 255, 255), (244, 228, 214), (26, 20, 16)
PLAIN, BOLD = "C:/Windows/Fonts/tahoma.ttf", "C:/Windows/Fonts/tahomabd.ttf"
TAB, TITLE, SUB, CAPTION = 24, 54, 34, 42  # px
PAD_X, PAD_Y, GAP, BAR, EDGE = 22, 16, 8, 44, 10


def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else PLAIN, size)


def ease(u):
    u = min(max(u, 0.0), 1.0)
    return 1 - (1 - u) ** 3


def box_size(c):
    w = max(font(TITLE, True).getlength(c["title"]), font(SUB).getlength(c.get("sub", "")))
    return round(w + 2 * (PAD_X + EDGE)), BAR + TITLE + (GAP + SUB if c.get("sub") else 0) + 2 * PAD_Y + EDGE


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


def bevel(d, box, fill, sunk=False, width=2):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=fill)
    a, b = (DARK, LIGHT) if sunk else (LIGHT, DARK)
    w = width * SS
    d.rectangle((x0, y0, x1, y0 + w - 1), fill=a), d.rectangle((x0, y0, x0 + w - 1, y1), fill=a)
    d.rectangle((x0, y1 - w + 1, x1, y1), fill=b), d.rectangle((x1 - w + 1, y0, x1, y1), fill=b)


def window(d, box, name, pressed=False):
    """Frame and title bar, in overlay pixels (box times SS). Buttons: minimise, maximise, close."""
    x0, y0, x1, y1 = (v * SS for v in box)
    bevel(d, (x0, y0, x1, y1), FACE)
    cy = y0 + BAR * SS / 2
    d.rectangle((x0 + 14 * SS, cy - 9 * SS, x0 + 32 * SS, cy + 9 * SS), outline=ACCENT, width=3 * SS)  # own little icon:
    d.rectangle((x0 + 21 * SS, cy - 2 * SS, x0 + 25 * SS, cy + 2 * SS), fill=ACCENT)  # a plate with a hole
    d.text((x0 + 44 * SS, cy), name, font=font(TAB * SS), fill=SOFT, anchor="lm")
    for i, kind in enumerate("x+-"):
        bx = x1 - (26 + 32 * i) * SS
        bevel(d, (bx - 13 * SS, cy - 13 * SS, bx + 13 * SS, cy + 13 * SS), FACE, sunk=pressed and kind == "+", width=1)
        r = 5 * SS
        if kind == "x":
            d.line((bx - r, cy - r, bx + r, cy + r), fill=SOFT, width=2 * SS)
            d.line((bx - r, cy + r, bx + r, cy - r), fill=SOFT, width=2 * SS)
        elif kind == "+":
            d.rectangle((bx - r, cy - r, bx + r, cy + r), outline=SOFT, width=2 * SS)
        else:
            d.line((bx - r, cy + r, bx + r, cy + r), fill=SOFT, width=2 * SS)


def maximise_at(box):
    return box[2] - 58, box[1] + BAR / 2


def dialog(d, box, name, title, sub):
    """A window with the two lines of text in a sunken field."""
    window(d, box, name)
    x0, y0, x1, y1 = (v * SS for v in box)
    bevel(d, (x0 + EDGE * SS, y0 + BAR * SS, x1 - EDGE * SS, y1 - EDGE * SS), WELL, sunk=True)
    x, y = x0 + (EDGE + PAD_X) * SS, y0 + (BAR + PAD_Y) * SS
    d.text((x, y + TITLE * SS * 0.5), title, font=font(TITLE * SS, True), fill=INK, anchor="lm")
    d.text((x, y + (TITLE + GAP + SUB * 0.5) * SS), sub, font=font(SUB * SS), fill=SOFT, anchor="lm")


def zoom(d, a, b, u):
    """The old opening effect: outlines that jump from a to b."""
    for k in range(3):
        v = u - 0.16 * k
        if 0 <= v <= 1:
            d.rectangle([(p + (q - p) * v) * SS for p, q in zip(a, b)], outline=LIGHT if k else SOFT, width=2 * SS)


def draw_callout(img, c, tip, t):
    """t: s since the cue began. Marker on the part, outlines jump out to the box, the window is there; at the end
    it goes back the same way."""
    left, box = c["out"] - c["in"] - t, rect(c)
    lay = Image.new("RGBA", (img.width * SS, img.height * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    here = (tip[0] - 9, tip[1] - 9, tip[0] + 9, tip[1] + 9)
    if t >= 0.38 and left > 0.2:
        path = [(x * SS, y * SS) for x, y in leader(c, tip)]
        d.line(path, fill=DARK, width=8 * SS, joint="curve")
        d.line(path, fill=ACCENT, width=4 * SS, joint="curve")
        dialog(d, box, c.get("name", "Type 0"), c["title"], c.get("sub", ""))
    elif t >= 0.12:
        zoom(d, here, box, min((t - 0.12) / 0.26, left / 0.2))
    x, y, r = tip[0] * SS, tip[1] * SS, 11 * SS
    d.rectangle((x - r - 2 * SS, y - r - 2 * SS, x + r + 2 * SS, y + r + 2 * SS), fill=DARK)
    d.rectangle((x - r, y - r, x + r, y + r), fill=ACCENT)
    d.rectangle((x - 4 * SS, y - 4 * SS, x + 4 * SS, y + 4 * SS), fill=DARK)
    img.alpha_composite(lay.resize(img.size, Image.LANCZOS))


def panels(k):
    """Split screen: four windows, main camera first (top left)."""
    w, h, g = k[0] // 2, k[1] // 2, 8
    return [(x * w + g, y * h + g, (x + 1) * w - g, (y + 1) * h - g) for y in (0, 1) for x in (0, 1)]


def cursor(d, x, y):
    shape = [(0, 0), (0, 17), (4, 13.4), (6.8, 19.6), (9.2, 18.5), (6.5, 12.5), (12, 12.5)]
    pts = [((x + a * 2.6) * SS, (y + b * 2.6) * SS) for a, b in shape]
    d.polygon(pts, fill=INK)
    d.line(pts + pts[:2], fill=(0, 0, 0), width=3 * SS, joint="curve")


def draw_intro(img, it, k, t, frames_dir, f):
    """The same moment in four camera windows; a cursor then maximises the first one."""
    u = min(max((t - it["until"]) / it["expand"], 0), 1)
    grow = u * u * (3 - 2 * u)
    out = Image.new("RGBA", tuple(k), (*DESK, 255))
    cams = [{"label": it["main"]}] + it["cams"]
    for i in (3, 2, 1, 0):  # the main camera last: it grows over the others
        on = t - 0.12 * i
        if on < 0:
            continue
        box = panels(k)[i]
        if i == 0:  # the frame of the window slides off the edges of the picture
            box = tuple(b + (e - b) * grow for b, e in zip(box, (-EDGE, -BAR, k[0] + EDGE, k[1] + EDGE)))
            pic = img
        else:
            pic = Image.open(os.path.join(frames_dir, cams[i]["dir"], "f%04d.png" % f)).convert("RGBA")
        box = tuple(round(b) for b in box)
        if on < 0.12:
            lay = Image.new("RGBA", (k[0] * SS, k[1] * SS), (0, 0, 0, 0))
            m = ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2) * 2
            zoom(ImageDraw.Draw(lay), m, box, on / 0.12)
            out.alpha_composite(lay.resize(out.size, Image.LANCZOS))
            continue
        lay = Image.new("RGBA", ((box[2] - box[0]) * SS, (box[3] - box[1]) * SS), (0, 0, 0, 0))
        w, h = box[2] - box[0], box[3] - box[1]
        window(ImageDraw.Draw(lay), (0, 0, w - 0.5, h - 0.5), "Cam %d - %s" % (i + 1, cams[i]["label"]),
               pressed=i == 0 and t > it["until"] - 0.12)
        out.paste(lay.resize((w, h), Image.LANCZOS), box[:2])
        iw, ih = w - 2 * EDGE, h - BAR - EDGE  # picture area: fill it, cut what is over
        s = max(iw / pic.width, ih / pic.height)
        cw, ch = iw / s, ih / s
        x, y = (pic.width - cw) / 2, (pic.height - ch) / 2
        out.paste(pic.resize((iw, ih), Image.LANCZOS, box=(x, y, x + cw, y + ch)), (box[0] + EDGE, box[1] + BAR))
    lay = Image.new("RGBA", (k[0] * SS, k[1] * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    (w, h), end = box_size(it), it["until"]
    x, y = (k[0] - w) // 2, (k[1] - h) // 2
    if 0.65 <= t < end - 0.95:
        dialog(d, (x, y, x + w, y + h), "Type 0", it["title"], it.get("sub", ""))
    elif 0.5 <= t < 0.65:
        zoom(d, (k[0] / 2, k[1] / 2) * 2, (x, y, x + w, y + h), (t - 0.5) / 0.15)
    if end - 1.1 < t < end + 0.15:  # in from the right, click, gone
        m, v = maximise_at(panels(k)[0]), min((t - end + 1.1) / 0.8, 1)
        v = v * v * (3 - 2 * v)
        cursor(d, 860 + (m[0] - 860) * v, 900 + (m[1] - 900) * v)
    out.alpha_composite(lay.resize(out.size, Image.LANCZOS))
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
    f, d = font(CAPTION, True), ImageDraw.Draw(img)
    x0, y0, x1, y1 = d.multiline_textbbox((img.width / 2, 0), text, font=f, anchor="ma", align="center", spacing=10)
    if x1 - x0 > img.width - 2 * MARGIN - 40 or y1 > img.height - MARGIN - CAPTION_TOP:
        raise SystemExit("caption too long, break or split it: %r" % text)
    y = CAPTION_TOP + 14
    d.rectangle((x0 - 20, y + y0 - 12, x1 + 20, y + y1 + 14), fill=FACE, outline=DARK, width=2)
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
