"""Draw animated text callouts (and captions) on rendered clip frames, then encode. Plain Python + Pillow + ffmpeg.

    python tools/blender/callouts.py CUES.json FRAMES_DIR OUT.mp4 [--check] [--frame N out.png]
                                     [--voice voice.m4a] [--captions captions.srt] [--end SECONDS]
                                     [--sound]

--sound adds Windows sounds on everything that moves (sound.py). They dip while the voice speaks.

FRAMES_DIR holds f####.png and tracks.json, both from render_clip.py. The frames stay clean: change words,
timing or captions here without a new render. The checks always run first and stop the job if they fail.

Cue file (tools/blender/cues/<clip>.json), picture 1080 x 1350 (4:5):
  keep_clear  pattern of the parts no box may cover
  cues        id; title (the words, one plain line), sub (optional second line); part (pattern of the part's name, then its parents' names joined by
              " | "); at (mm in the modelled pose: the nearest surface point of the part is followed);
              box (top left corner, px); in, out (s); source (BOM row or decision the words come from)
  type        optional [[character, s], ...]: the intro title appears as it is typed, with a key sound each
  intro       optional split screen: until, expand (s), title, sub (optional), cams: [{dir}] with the
              same frames from other cameras in FRAMES_DIR/<dir>/ (render_clip.py motion_feed:feed_top ...)
Look: early-2000s desktop windows (muted orange, bevelled, cream accent; no real program's name or logo).
The box stands still and only the leader follows the part, so the text is steady to read.
"""
import argparse
import json
import os
import re
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor

from PIL import Image, ImageDraw, ImageFont

import sound

SS = 2  # the overlay is drawn at twice the size, then scaled down: smooth edges
MARGIN = 54  # px, nothing closer to the edge
CAPTION_TOP = 1180  # px: from here down is for captions only
FACE, WELL, LIGHT, DARK = (190, 112, 62), (102, 58, 36), (232, 170, 124), (66, 37, 22)  # face, sunken field, bevels
ACTIVE = (226, 132, 66)  # title bar of the window that has the focus
ACCENT, INK, SOFT, DESK = (250, 214, 160), (255, 255, 255), (244, 228, 214), (26, 20, 16)
PLAIN, BOLD = "C:/Windows/Fonts/tahoma.ttf", "C:/Windows/Fonts/tahomabd.ttf"
TAB, TITLE, SUB, CAPTION = 24, 54, 34, 42  # px
TABS, TAB_STEP = 1.3, 0.26  # s: the focus starts to move this long before the first camera opens
PX = 3  # px: one hard pixel of the lines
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
    """From the box edge nearest to the part to the part, level and upright runs only."""
    x0, y0, x1, y1 = rect(c)
    if y0 <= tip[1] <= y1:  # box beside the part
        return [(x1 if tip[0] > x1 else x0, tip[1]), tip]
    cx = min(max(tip[0], x0 + 60), x1 - 60)
    return [(cx, y1 if tip[1] > y1 else y0), (cx, tip[1]), tip]


class Pixels:
    """Lines as an early-2000s program drew them: hard pixels (PX screen px each), no smoothing."""

    def __init__(self, size):
        self.size = size
        self.lay = Image.new("RGBA", (-(-size[0] // PX), -(-size[1] // PX)), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.lay)

    def line(self, pts):
        q = [(int(x // PX), int(y // PX)) for x, y in pts]
        self.d.line([(x + 1, y + 1) for x, y in q], fill=DARK)  # one pixel of shadow
        self.d.line(q, fill=ACCENT)

    def handle(self, x, y):
        """The square handle of a selected object."""
        x, y = int(x // PX), int(y // PX)
        self.d.rectangle((x - 3, y - 3, x + 3, y + 3), fill=INK, outline=DARK)

    def dotted(self, box):
        """The dotted rectangle of whatever has the focus; every other pixel dark, so it shows on any picture."""
        x0, y0, x1, y1 = (int(v // PX) for v in box)
        edge = [(x, y) for x in range(x0, x1 + 1) for y in (y0, y1)] + [(x, y) for y in range(y0, y1 + 1) for x in (x0, x1)]
        for x, y in edge:
            self.d.point((x, y), fill=INK if (x + y) % 2 else DARK)

    def onto(self, img):
        big = self.lay.resize((self.lay.width * PX, self.lay.height * PX), Image.NEAREST)
        img.alpha_composite(big.crop((0, 0, *self.size)))


def bevel(d, box, fill, sunk=False, width=2):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=fill)
    a, b = (DARK, LIGHT) if sunk else (LIGHT, DARK)
    w = width * SS
    d.rectangle((x0, y0, x1, y0 + w - 1), fill=a), d.rectangle((x0, y0, x0 + w - 1, y1), fill=a)
    d.rectangle((x0, y1 - w + 1, x1, y1), fill=b), d.rectangle((x1 - w + 1, y0, x1, y1), fill=b)


def window(d, box, name, pressed=False, active=False):
    """Frame and title bar, in overlay pixels (box times SS). Buttons: minimise, maximise, close."""
    x0, y0, x1, y1 = (v * SS for v in box)
    bevel(d, (x0, y0, x1, y1), FACE)
    cy = y0 + BAR * SS / 2
    if active:
        d.rectangle((x0 + 4 * SS, y0 + 4 * SS, x1 - 4 * SS, y0 + (BAR - 3) * SS), fill=ACTIVE)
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


def dialog(d, box, name, title, sub):
    """A window with the two lines of text in a sunken field."""
    window(d, box, name)
    x0, y0, x1, y1 = (v * SS for v in box)
    bevel(d, (x0 + EDGE * SS, y0 + BAR * SS, x1 - EDGE * SS, y1 - EDGE * SS), WELL, sunk=True)
    x, y = x0 + (EDGE + PAD_X) * SS, y0 + (BAR + PAD_Y) * SS
    d.text((x, y + TITLE * SS * 0.5), title, font=font(TITLE * SS, True), fill=INK, anchor="lm")
    d.text((x, y + (TITLE + GAP + SUB * 0.5) * SS), sub, font=font(SUB * SS), fill=SOFT, anchor="lm")


def zoom(px, a, b, u):
    """The outline of a window on its way from a to b, in a few steps."""
    v = min(int(u * 5) + 1, 5) / 5
    px.dotted([p + (q - p) * v for p, q in zip(a, b)])


def draw_callout(img, c, tip, t):
    """t: s since the cue began. Handle on the part, an outline goes out to the box, the window is there; at the end
    it goes back the same way."""
    left, box, px = c["out"] - c["in"] - t, rect(c), Pixels(img.size)
    if t >= 0.38 and left > 0.2:
        px.line(leader(c, tip))
    elif t >= 0.12:
        zoom(px, (tip[0] - 9, tip[1] - 9, tip[0] + 9, tip[1] + 9), box, min((t - 0.12) / 0.26, left / 0.2))
    px.handle(*tip)
    px.onto(img)
    if t >= 0.38 and left > 0.2:
        lay = Image.new("RGBA", (img.width * SS, img.height * SS), (0, 0, 0, 0))
        dialog(ImageDraw.Draw(lay), box, "", c["title"], c.get("sub", ""))
        img.alpha_composite(lay.resize(img.size, Image.LANCZOS))


def panels(k):
    """Split screen: four windows, main camera first (top left)."""
    w, h, g = k[0] // 2, k[1] // 2, 8
    return [(x * w + g, y * h + g, (x + 1) * w - g, (y + 1) * h - g) for y in (0, 1) for x in (0, 1)]


def focus(it, t):
    """Which camera window has the focus: Tab steps through 2, 3, 4 and back to 1, which then opens. None before."""
    n = int((t - (it["until"] - TABS)) // TAB_STEP)
    return None if n < 0 else (1, 2, 3, 0)[min(n, 3)]


def typed(it, t):
    """The title as far as it is typed, with a blinking text cursor; the whole title if nothing types it."""
    if "type" not in it:
        return it["title"]
    left, n = [s for _, s in it["type"]], 0
    for ch in it["title"]:  # a space comes with the character after it
        if not left or left[0] > t:
            break
        n += 1
        if ch != " ":
            left.pop(0)
    return it["title"][:n].rstrip() + ("|" if n < len(it["title"]) or t % 0.5 < 0.25 else "")


def draw_intro(img, it, k, t, frames_dir, f):
    """The same moment in four camera windows; the focus steps through them and the first one opens."""
    u = min(max((t - it["until"]) / it["expand"], 0), 1)
    grow = u * u * (3 - 2 * u)
    out = Image.new("RGBA", tuple(k), (*DESK, 255))
    cams = [None] + it["cams"]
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
            px = Pixels(out.size)
            m = ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2) * 2
            zoom(px, m, box, on / 0.12)
            px.onto(out)
            continue
        lay = Image.new("RGBA", ((box[2] - box[0]) * SS, (box[3] - box[1]) * SS), (0, 0, 0, 0))
        w, h = box[2] - box[0], box[3] - box[1]
        window(ImageDraw.Draw(lay), (0, 0, w - 0.5, h - 0.5), "Cam %d" % (i + 1),
               pressed=i == 0 and t > it["until"] - 0.12, active=i == focus(it, t))
        out.paste(lay.resize((w, h), Image.LANCZOS), box[:2])
        iw, ih = w - 2 * EDGE, h - BAR - EDGE  # picture area: fill it, cut what is over
        s = max(iw / pic.width, ih / pic.height)
        cw, ch = iw / s, ih / s
        x, y = (pic.width - cw) / 2, (pic.height - ch) / 2
        out.paste(pic.resize((iw, ih), Image.LANCZOS, box=(x, y, x + cw, y + ch)), (box[0] + EDGE, box[1] + BAR))
        if i == focus(it, t) and not grow:
            px = Pixels(out.size)
            px.dotted((box[0] + EDGE + 9, box[1] + BAR + 9, box[2] - EDGE - 10, box[3] - EDGE - 10))
            px.onto(out)
    (w, h), end = box_size(it), it["until"] - TABS - 0.1
    x, y = (k[0] - w) // 2, (k[1] - h) // 2
    if 0.65 <= t < end:
        lay = Image.new("RGBA", (k[0] * SS, k[1] * SS), (0, 0, 0, 0))
        dialog(ImageDraw.Draw(lay), (x, y, x + w, y + h), "", typed(it, t), it.get("sub", ""))
        out.alpha_composite(lay.resize(out.size, Image.LANCZOS))
    elif 0.5 <= t < 0.65:
        px = Pixels(out.size)
        zoom(px, (k[0] / 2, k[1] / 2) * 2, (x, y, x + w, y + h), (t - 0.5) / 0.15)
        px.onto(out)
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


def draw_caption(img, text, face=FACE, edge=DARK):
    f, d = font(CAPTION, True), ImageDraw.Draw(img)
    x0, y0, x1, y1 = d.multiline_textbbox((img.width / 2, 0), text, font=f, anchor="ma", align="center", spacing=10)
    if x1 - x0 > img.width - 2 * MARGIN - 40 or y1 > img.height - MARGIN - CAPTION_TOP:
        raise SystemExit("caption too long, break or split it: %r" % text)
    y = CAPTION_TOP + 14
    d.rectangle((x0 - 20, y + y0 - 12, x1 + 20, y + y1 + 14), fill=face, outline=edge, width=2)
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


def audio(a, cues, secs) -> list:
    """ffmpeg arguments for the sound: effects and voice, whichever are asked for."""
    ins, chains = [], []
    if a.sound:
        wav = os.path.join(tempfile.mkdtemp(), "sound.wav")
        sound.make(cues, secs, wav, TABS, TAB_STEP)
        ins.append(wav), chains.append("[1:a]aresample=48000,apad[%s]" % ("fx" if a.voice else "mix"))
    if a.voice:  # even loudness; padded with silence to the length of the clip
        ins.append(a.voice)
        chains.append("[%d:a]highpass=f=80,loudnorm=I=-16:TP=-1.5,aresample=48000,aformat=channel_layouts=stereo,apad[%s]"
                      % (len(ins), "vo" if a.sound else "mix"))
        if a.sound:
            chains += ["[vo]asplit[v1][v2]", "[fx][v2]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=500[low]",
                       "[low][v1]amix=2:normalize=0,alimiter=limit=0.84:level=0[mix]"]
    if not ins:
        return []
    return [x for p in ins for x in ("-i", p)] + ["-filter_complex", ";".join(chains), "-map", "0:v", "-map", "[mix]",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", "%.3f" % secs]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cues"), ap.add_argument("frames"), ap.add_argument("out")
    ap.add_argument("--check", action="store_true", help="checks only")
    ap.add_argument("--frame", type=int, help="one still instead of the clip")
    ap.add_argument("--end", type=float, help="stop after this many seconds (previews)")
    ap.add_argument("--sound", action="store_true")
    ap.add_argument("--voice"), ap.add_argument("--captions")
    a = ap.parse_args()
    cues = json.load(open(a.cues, encoding="utf-8"))
    if "type" in cues:
        cues["intro"]["type"] = cues["type"]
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
    cmd += audio(a, cues, tr["frames"] / tr["fps"])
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
