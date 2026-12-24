"""The decision log as a picture strip for the clips: python tools/blender/decision_log.py <decisions.md> <out.png>

One row per decision, newest first. Rows with prices, people, shops or anything unsettled are left out: the clip is public."""
import re
import sys

from PIL import Image, ImageDraw

W, ROW, LEFT = 1080, 74, 76
PRIVATE = re.compile(r"£|\$|€|price|order|budget|cost|vendor|suppl|student|owner|home|flat|discord|amazon|aliexpress|limo|b&q|screwfix|wickes|quote|paid|bought|claude|gemini|fable|opus|"
                     r"\bmax\b|email|address|stand-in|redo|dropped|fail|wrong|instead of|amends|supersedes|replaces|task \d|antigravity|shed|phase|dress rehearsal|type_0|\bmay\b|\b20\d\d\b|layout of|stays|study|D-\d|http|\bv[1-6]\b", re.I)


def rows(path):
    out = []
    for line in open(path, encoding="utf-8"):
        m = re.match(r"\|\s*(D-\d+)\s*\|\s*(.*?)\|", line)
        if m:
            text = re.sub(r"\[([^]]*)\]\([^)]*\)", r"\1", re.sub(r"[*`]", "", m[2])).replace("Type_0_v6 ", "").strip()
            text = re.split(r"(?<=[a-z0-9)])[.:;] |\s\(", text)[0].rstrip(".")
            if 28 < len(text) and not PRIVATE.search(text):
                out.append((int(m[1][2:]), text[0].upper() + text[1:]))
    return sorted(out, reverse=True)


def strip(path):
    import subtitles
    f = subtitles.ImageFont.truetype(subtitles.SANS, 34)
    r = rows(path)
    im = Image.new("RGBA", (W, ROW * len(r)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, (n, text) in enumerate(r):
        y = ROW * i + 48
        d.text((LEFT, y), "D-%d" % n, font=f, anchor="ls", fill=(150, 160, 178, 255))
        while f.getlength(text) > W - LEFT * 2 - 122:
            text = text.rstrip("…").rsplit(" ", 1)[0].rstrip(",") + "…"
        d.text((LEFT + 122, y), text, font=f, anchor="ls", fill=(236, 238, 242, 255))
    return im


if __name__ == "__main__":
    r = rows(sys.argv[1])
    print(len(r), "rows")
    for n, t in r:
        print("D-%d %s" % (n, t[:120]))
    if len(sys.argv) > 2:
        strip(sys.argv[1]).save(sys.argv[2])
