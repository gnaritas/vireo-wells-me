#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 share card for Vireo (Wells, ME).
Evergreen spruce gradient + birch cream serif + brass; songbird line art on a branch.
Shop identity only — no builder/preview markers. Hard fit assertions."""
import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")

W, H = 1200, 630
SPRUCE = (18, 38, 25)     # #122619
PINE = (27, 53, 39)       # #1b3527
DEEP = (36, 68, 50)       # #244432
CREAM = (244, 239, 226)   # #f4efe2
SAGE = (184, 204, 186)    # #b8ccba
MOSS = (127, 161, 132)    # #7fa184
BRASS = (194, 145, 60)    # #c2913c
BRASSHOT = (220, 178, 94) # #dcb25e

def SERIF(size):
    cands = [
        "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
        "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf",
        "/System/Library/Fonts/Times.ttc",
    ]
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                pass
    return ImageFont.load_default()

def SANS(size, bold=False):
    cands = ([
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ] if bold else [
        "/System/Library/Fonts/Helvetica.ttc",
    ])
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                pass
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), SPRUCE)
d = ImageDraw.Draw(img)

# diagonal-ish gradient: spruce -> pine -> deep
for y in range(H):
    t = y / H
    r = int(SPRUCE[0] + (DEEP[0] - SPRUCE[0]) * t)
    g = int(SPRUCE[1] + (DEEP[1] - SPRUCE[1]) * t)
    b = int(SPRUCE[2] + (DEEP[2] - SPRUCE[2]) * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))

def bezier(p0, p1, p2, p3, n=40):
    pts = []
    for i in range(n + 1):
        u = i / n
        x = (1-u)**3*p0[0] + 3*(1-u)**2*u*p1[0] + 3*(1-u)*u**2*p2[0] + u**3*p3[0]
        y = (1-u)**3*p0[1] + 3*(1-u)**2*u*p1[1] + 3*(1-u)*u**2*p2[1] + u**3*p3[1]
        pts.append((x, y))
    return pts

# branch across lower right + leaves
d.line(bezier((640, 470), (790, 430), (990, 445), (1152, 396)), fill=MOSS, width=4)
for leaf_root, dx in [((735, 447), 26), ((1040, 432), 26), ((1115, 404), 22)]:
    lx, ly = leaf_root
    d.line(bezier((lx, ly), (lx + 6, ly - 24), (lx + dx, ly - 30), (lx + dx + 10, ly - 24)), fill=MOSS, width=3)
    d.line(bezier((lx + dx + 10, ly - 24), (lx + dx - 2, ly - 8), (lx + dx - 12, ly - 4), (lx, ly)), fill=MOSS, width=3)

# songbird line art (brass) on the branch
bx, by = 990, 380  # body center above branch
# body arc
d.line(bezier((bx - 62, by + 12), (bx - 30, by - 34), (bx + 24, by - 42), (bx + 48, by - 24)), fill=BRASSHOT, width=4)
d.line(bezier((bx + 48, by - 24), (bx + 34, by + 4), (bx - 20, by + 10), (bx - 62, by + 12)), fill=BRASSHOT, width=4)
# head
d.ellipse([bx + 42, by - 62, bx + 78, by - 26], outline=BRASSHOT, width=4)
# beak
d.line([(bx + 76, by - 50), (bx + 104, by - 44), (bx + 74, by - 34)], fill=BRASSHOT, width=4)
# eye
d.ellipse([bx + 58, by - 49, bx + 64, by - 43], fill=CREAM)
# wing
d.line(bezier((bx - 30, by - 10), (bx - 4, by - 24), (bx + 20, by - 20), (bx + 32, by - 6)), fill=BRASSHOT, width=3)
# tail
d.line([(bx - 60, by + 12), (bx - 104, by + 38)], fill=BRASSHOT, width=4)
d.line([(bx - 54, by + 18), (bx - 96, by + 44)], fill=BRASSHOT, width=4)
# legs
d.line([(bx - 8, by + 12), (bx - 2, by + 34)], fill=BRASSHOT, width=3)
d.line([(bx + 10, by + 8), (bx + 16, by + 32)], fill=BRASSHOT, width=3)

x = 72
# eyebrow
f_eye = SANS(26, bold=True)
eye = "WELLS, MAINE  ·  DINNER TUESDAY–SATURDAY"
d.text((x, 78), eye, font=f_eye, fill=BRASS)
lens = d.textlength(eye, font=f_eye)
assert x + lens <= 1128, f"eyebrow too wide: {x + lens}"

# wordmark
f_big = SERIF(112)
wm = "Vireo"
d.text((x, 122), wm, font=f_big, fill=CREAM)
lens = d.textlength(wm, font=f_big)
assert x + lens <= 660, f"wordmark too wide: {x + lens}"

# pronunciation
f_pro = SANS(22, bold=True)
pro = "pronounced “veer-ee-o”"
d.text((x + 6, 268), pro, font=f_pro, fill=BRASSHOT)

# subline
f_sub = SERIF(40)
sub = "New American cooking and a"
sub2 = "cocktail-forward bar on Coles Hill Road."
d.text((x, 322), sub, font=f_sub, fill=SAGE)
d.text((x, 372), sub2, font=f_sub, fill=SAGE)
lens = max(d.textlength(sub, font=f_sub), d.textlength(sub2, font=f_sub))
assert x + lens <= 1128, f"subline too wide: {x + lens}"
assert x + lens < 990 - 62 - 10, f"subline runs into bird art zone: {x + lens}"

# hours + phone
f_hrs = SANS(27, bold=True)
hrs = "4:30–9:30 pm  ·  (207) 251-8059"
d.text((x, 466), hrs, font=f_hrs, fill=CREAM)
lens = d.textlength(hrs, font=f_hrs)
assert x + lens <= 1128, f"hours line too wide: {x + lens}"

f_addr = SANS(24)
addr = "557 Coles Hill Road  ·  Wells, ME 04090"
d.text((x, 508), addr, font=f_addr, fill=SAGE)
lens = d.textlength(addr, font=f_addr)
assert x + lens <= 1128, f"address line too wide: {x + lens}"

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
