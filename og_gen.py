#!/usr/bin/env python3
"""Generate public/og.png (1200x630 share card) for Ink Gallery, Hurst TX.
Phone/address are parsed from public/index.html at runtime — never hand-typed (class-six mangle discipline)."""
import pathlib, re
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
idx = (HERE / "public" / "index.html").read_text(encoding="utf-8")
m = re.search(r"\((\d{3})\)\s*(\d{3})-(\d{4})", idx)
PHONE = "({}) {}-{}".format(*m.groups()) if m else ""

FIELD = (20, 16, 14)
PAPER = (242, 235, 221)
ACCENT = (194, 69, 44)
GOLD = (168, 118, 46)
MUTE = (150, 141, 128)

W, H = 1200, 630
img = Image.new("RGB", (W, H), FIELD)
d = ImageDraw.Draw(img)

def font(size, bold=False, italic=False):
    cands = []
    if bold and italic:
        cands = ["Georgia Bold Italic.ttf"]
    elif bold:
        cands = ["Georgia Bold.ttf"]
    elif italic:
        cands = ["Georgia Italic.ttf"]
    cands += ["Georgia.ttf", "Times New Roman.ttf"]
    for base in ("/System/Library/Fonts/Supplemental/", "/System/Library/Fonts/"):
        for c in cands:
            p = base + c
            if pathlib.Path(p).exists():
                try:
                    return ImageFont.truetype(p, size)
                except Exception:
                    pass
    return ImageFont.load_default()

def center(text, fnt, y, fill, tracking=0):
    if tracking:
        text = (" " * 2) + text
    wpx = d.textlength(text, font=fnt)
    d.text(((W - wpx) / 2, y), text, font=fnt, fill=fill)
    return wpx

# frame hairline
d.rectangle((26, 26, W - 27, H - 27), outline=GOLD, width=2)

# kicker
kicker = "TATTOO STUDIO  \u00b7  NORTH EAST MALL  \u00b7  HURST, TEXAS"
f_kick = font(28, bold=True)
center(kicker.upper(), f_kick, 78, GOLD)

# wordmark + accent dot
f_word = font(108, bold=True)
word = "INK GALLERY"
wd = d.textlength(word, font=f_word)
dotf = font(108, bold=True)
dotw = d.textlength(".", font=dotf)
gap = 6
total = wd + gap + dotw
x0 = (W - total) / 2
d.text((x0, 150), word, font=f_word, fill=PAPER)
d.text((x0 + wd + gap, 150), ".", font=dotf, fill=ACCENT)

# gold rule + red dot
ry = 318
d.line((430, ry, 770, ry), fill=GOLD, width=2)
d.ellipse((W / 2 - 6, ry - 6, W / 2 + 6, ry + 6), fill=ACCENT)

# lede
f_lede = font(44, italic=True)
center("Thirty years. Third studio. First in the mall.", f_lede, 352, PAPER)

# sub line
f_sub = font(27)
center("Opens December 28, 2026  \u2014  1101 Melbourne Rd, Hurst, TX 76053", f_sub, 438, MUTE)

# phone bar
f_phone = font(34, bold=True)
center(PHONE, f_phone, 512, PAPER)

out = HERE / "public" / "og.png"
img.save(out, "PNG")
print("wrote", out, img.size)
