#!/usr/bin/env python3
"""Render app-icon concepts + a comparison sheet (scratch tool; not used by the app).

Usage: python3 tools/icon_concepts.py  ->  concepts/*.png, concepts/sheet.png
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
from make_icons import draw_heart_on_island as draw_current, heart_points  # noqa: E402

S = 1024
INK = (42, 31, 45)
TEAL = (140, 224, 232)
SEA = (94, 196, 214)
SEA_D = (70, 170, 196)
FOAM = (255, 255, 255)
SAND = (242, 223, 168)
DAMP = (216, 188, 122)
GRASS_D = (62, 142, 62)
GRASS_L = (92, 184, 75)
HEART = (236, 84, 118)
HEART_SHADE = (196, 58, 92)
PINK_BG = (255, 214, 226)
PINK_SOFT = (255, 160, 186)
SHINE = (255, 236, 242)
TAN = (196, 140, 84)
BLACK_FUR = (40, 32, 36)


def vgrad(top, bot):
    img = Image.new("RGB", (S, S))
    d = ImageDraw.Draw(img)
    for y in range(S):
        t = y / S
        d.line([(0, y), (S, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(top, bot)))
    return img


def heart(d, cx, cy, size, fill, outline=INK, w=0):
    p = heart_points(cx, cy, size)
    d.polygon(p, fill=fill)
    if w:
        d.line(p + [p[0]], fill=outline, width=w, joint="curve")
    return p


def concept_heart_island():
    """Top-down: the island itself is a heart, floating in the teal sea."""
    img = vgrad((150, 230, 238), (80, 186, 208))
    d = ImageDraw.Draw(img)
    # gentle wave dashes
    for y in range(90, S, 150):
        for x in range(-60 + (y // 150 % 2) * 110, S, 220):
            d.arc([x, y, x + 120, y + 50], 200, 340, fill=(210, 245, 248), width=10)
    cx, cy = S / 2, S / 2 + 20
    heart(d, cx, cy, 860, FOAM)
    heart(d, cx, cy - 8, 800, DAMP)
    heart(d, cx, cy - 14, 760, SAND)
    heart(d, cx, cy - 34, 620, GRASS_D)
    heart(d, cx, cy - 44, 590, GRASS_L)
    # stepping-stone path to a little heart at the center
    for i, (x, y) in enumerate(((-150, 170), (-100, 120), (-55, 80))):
        d.ellipse([cx + x - 26, cy + y - 18, cx + x + 26, cy + y + 18], fill=(227, 221, 210), outline=(151, 157, 135), width=5)
    # two round cel trees
    for tx, ty, r in ((-170, -150, 70), (175, -120, 60)):
        d.ellipse([cx + tx - r, cy + ty - r + 20, cx + tx + r, cy + ty + r + 20], fill=(45, 106, 46))
        d.ellipse([cx + tx - r, cy + ty - r, cx + tx + r, cy + ty + r], fill=(62, 142, 62), outline=INK, width=8)
        d.ellipse([cx + tx - r * .55, cy + ty - r * .7, cx + tx + r * .15, cy + ty - r * .05], fill=(114, 201, 87))
    heart(d, cx + 8, cy - 22, 190, HEART_SHADE)
    heart(d, cx, cy - 30, 190, HEART, w=10)
    d.ellipse([cx - 58, cy - 92, cx - 28, cy - 62], fill=SHINE)
    return img


def concept_polaroid():
    """A tilted instant photo of the island with a heart, on blush pink: 'memories'."""
    img = vgrad((255, 226, 234), (255, 190, 208))
    d = ImageDraw.Draw(img)
    for x, y, s in ((140, 150, 90), (880, 210, 70), (160, 880, 70), (860, 860, 100)):
        heart(d, x, y, s, (255, 244, 247))
    card = Image.new("RGBA", (640, 760), (0, 0, 0, 0))
    cd = ImageDraw.Draw(card)
    cd.rounded_rectangle([0, 0, 639, 759], radius=26, fill=(255, 253, 248), outline=INK, width=14)
    # photo window: mini island scene
    px0, py0, px1, py1 = 50, 50, 590, 590
    photo = vgrad((255, 214, 226), TEAL).resize((px1 - px0, py1 - py0))
    pd = ImageDraw.Draw(photo)
    w, h = photo.size
    pd.rectangle([0, h * .62, w, h], fill=SEA)
    pd.ellipse([w * .08, h * .55, w * .92, h * .86], fill=FOAM)
    pd.ellipse([w * .12, h * .54, w * .88, h * .82], fill=SAND)
    pd.ellipse([w * .22, h * .48, w * .78, h * .72], fill=GRASS_L)
    pts = heart_points(w / 2, h * .36, w * .48)
    pd.polygon(pts, fill=HEART)
    pd.line(pts + [pts[0]], fill=INK, width=10, joint="curve")
    pd.ellipse([w * .33, h * .2, w * .4, h * .26], fill=SHINE)
    card.paste(photo, (px0, py0))
    cd.rectangle([px0, py0, px1, py1], outline=INK, width=10)
    # washi tape
    tape = Image.new("RGBA", (220, 70), (255, 160, 186, 200))
    card.alpha_composite(tape.rotate(-8, expand=True), (210, -18))
    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    rc = card.rotate(-8, expand=True, resample=Image.BICUBIC)
    ox, oy = (S - rc.width) // 2, (S - rc.height) // 2 + 10
    sd.bitmap((ox + 18, oy + 26), rc.split()[3], fill=(120, 40, 70, 90))
    shadow = shadow.filter(ImageFilter.GaussianBlur(16))
    img = img.convert("RGBA")
    img.alpha_composite(shadow)
    img.alpha_composite(rc, (ox, oy))
    return img.convert("RGB")


def concept_rex():
    """Rex the black-and-tan Chihuahua, big head + pointy ears, holding a heart."""
    img = vgrad((255, 214, 226), TEAL)
    d = ImageDraw.Draw(img)
    cx, cy = S / 2, S / 2 - 10
    o = 16
    # ears
    for sgn in (-1, 1):
        ear = [(cx + sgn * 150, cy - 120), (cx + sgn * 330, cy - 370), (cx + sgn * 330, cy - 40)]
        d.polygon(ear, fill=BLACK_FUR)
        d.line(ear + [ear[0]], fill=INK, width=o, joint="curve")
        inner = [(cx + sgn * 190, cy - 120), (cx + sgn * 305, cy - 310), (cx + sgn * 315, cy - 90)]
        d.polygon(inner, fill=(236, 150, 160))
    # head
    d.ellipse([cx - 300, cy - 250, cx + 300, cy + 260], fill=BLACK_FUR, outline=INK, width=o)
    # tan muzzle + brow dots + cheeks
    d.ellipse([cx - 175, cy + 20, cx + 175, cy + 250], fill=TAN)
    for sgn in (-1, 1):
        d.ellipse([cx + sgn * 120 - 34, cy - 140, cx + sgn * 120 + 34, cy - 92], fill=TAN)
        d.ellipse([cx + sgn * 230 - 50, cy + 40, cx + sgn * 230 + 50, cy + 140], fill=TAN)
        # big glossy eyes
        ex = cx + sgn * 125
        d.ellipse([ex - 70, cy - 80, ex + 70, cy + 60], fill=(20, 14, 18), outline=(250, 240, 230), width=6)
        d.ellipse([ex - 38, cy - 58, ex - 2, cy - 22], fill=(255, 255, 255))
        d.ellipse([ex + 18, cy + 8, ex + 36, cy + 26], fill=(255, 255, 255))
    # nose + mouth
    d.ellipse([cx - 52, cy + 50, cx + 52, cy + 112], fill=(20, 14, 18))
    d.ellipse([cx - 24, cy + 60, cx - 2, cy + 76], fill=(120, 110, 120))
    d.arc([cx - 70, cy + 100, cx, cy + 170], 20, 160, fill=INK, width=10)
    d.arc([cx, cy + 100, cx + 70, cy + 170], 20, 160, fill=INK, width=10)
    # red collar with gold tag
    d.rounded_rectangle([cx - 230, cy + 255, cx + 230, cy + 315], radius=30, fill=(214, 52, 60), outline=INK, width=12)
    # heart held below (overlapping collar)
    heart(d, cx + 10, cy + 370, 300, HEART_SHADE)
    heart(d, cx, cy + 362, 300, HEART, w=14)
    d.ellipse([cx - 82, cy + 290, cx - 44, cy + 328], fill=SHINE)
    return img


CONCEPTS = [
    ("A_current", "A · Heart on Island", "Previous icon", lambda: draw_current(1.0)),
    ("B_heart_island", "B · Heart-Shaped Island", "The island IS the heart", concept_heart_island),
    ("C_polaroid", "C · Memory Polaroid", "Leans into 'memories'", concept_polaroid),
    ("D_rex", "D · Rex With a Heart", "Most personal", concept_rex),
]


def ios_mask(img, size):
    im = img.resize((size, size), Image.LANCZOS)
    m = Image.new("L", (size, size), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, size - 1, size - 1], radius=int(size * .2237), fill=255)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(im, (0, 0), m)
    return out


def font(sz, bold=False):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",):
        try:
            return ImageFont.truetype(f, sz)
        except OSError:
            pass
    return ImageFont.load_default()


def main():
    out = Path("concepts")
    out.mkdir(exist_ok=True)
    rendered = []
    for key, title, sub, fn in CONCEPTS:
        im = fn()
        im.save(out / f"{key}.png")
        rendered.append((title, sub, im))
    # sheet: big icon + actual home-screen size (60pt @3x = 180px) per concept
    col, W = 520, 520 * len(rendered)
    sheet = Image.new("RGB", (W, 760), (28, 28, 34))
    d = ImageDraw.Draw(sheet)
    for i, (title, sub, im) in enumerate(rendered):
        x = i * col
        big = ios_mask(im, 400)
        sheet.paste(big, (x + 60, 40), big)
        small = ios_mask(im, 180)
        sheet.paste(small, (x + 60, 490), small)
        d.text((x + 260, 530), "actual\nHome Screen\nsize", fill=(150, 150, 160), font=font(22))
        d.text((x + 60, 450), title, fill=(255, 255, 255), font=font(30, True))
        d.text((x + 60, 690), sub, fill=(190, 190, 200), font=font(24))
    sheet.save(out / "sheet.png")
    print("wrote", out / "sheet.png")


if __name__ == "__main__":
    main()
