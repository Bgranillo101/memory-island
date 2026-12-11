#!/usr/bin/env python3
"""Draw the Memory Island home-screen icon and export all sizes.

Usage: python3 tools/make_icons.py   (run from the project root)
iOS ignores transparency on apple-touch-icon (fills black), so every icon is full-bleed.
"""
import math

from PIL import Image, ImageDraw, ImageFilter

S = 1024  # master canvas size
SKY_TOP = (255, 214, 226)   # blush pink
SKY_BOT = (140, 224, 232)   # app sky teal (#8CE0E8)
SEA = (94, 196, 214)
FOAM = (255, 255, 255)
SAND = (242, 223, 168)
DAMP = (216, 188, 122)
GRASS_D = (62, 142, 62)
GRASS_L = (92, 184, 75)
INK = (42, 31, 45)
HEART = (236, 84, 118)
HEART_SHADE = (196, 58, 92)
SHINE = (255, 236, 242)
PINK_SOFT = (255, 160, 186)


def heart_points(cx, cy, size, n=200):
    """Classic parametric heart, centered on (cx, cy), roughly `size` wide."""
    pts = []
    k = size / 34.0
    for i in range(n):
        t = 2 * math.pi * i / n
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((cx + x * k, cy - y * k))
    return pts


def draw_heart_on_island(scale_inner=1.0):
    """Concept A (previous icon). scale_inner < 1 shrinks the art toward the center (maskable safe zone)."""
    img = Image.new("RGB", (S, S))
    d = ImageDraw.Draw(img)
    for y in range(S):  # pink-to-teal sky
        t = y / S
        d.line([(0, y), (S, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(SKY_TOP, SKY_BOT)))

    cx, cy = S / 2, S / 2 + 40 * scale_inner

    def sc(v):
        return v * scale_inner

    def box(x0, y0, x1, y1):
        return [cx + sc(x0), cy + sc(y0), cx + sc(x1), cy + sc(y1)]

    # sea + island
    d.rectangle([0, cy + sc(40), S, S], fill=SEA)
    d.ellipse(box(-440, -40, 440, 250), fill=FOAM)
    d.ellipse(box(-410, -50, 410, 225), fill=DAMP)
    d.ellipse(box(-390, -70, 390, 200), fill=SAND)
    d.ellipse(box(-320, -110, 320, 140), fill=GRASS_D)
    d.ellipse(box(-300, -125, 300, 115), fill=GRASS_L)

    # soft glow behind the heart
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(glow).polygon(heart_points(cx, cy + sc(-230), sc(560)), fill=(255, 255, 255, 120))
    glow = glow.filter(ImageFilter.GaussianBlur(sc(30)))
    img.paste(glow, (0, 0), glow)

    # big heart: shadow side, body, ink outline, highlight
    hx, hy, hs = cx, cy + sc(-230), sc(480)
    d.polygon(heart_points(hx + sc(14), hy + sc(10), hs), fill=HEART_SHADE)
    body = heart_points(hx, hy, hs)
    d.polygon(body, fill=HEART)
    d.line(body + [body[0]], fill=INK, width=max(2, int(sc(16))), joint="curve")
    d.ellipse(box(-140, -365, -75, -305), fill=SHINE)
    d.ellipse(box(-65, -380, -40, -355), fill=SHINE)

    # little floating hearts
    for x, y, s in ((-330, -380, 110), (320, -300, 90), (260, -470, 60)):
        p = heart_points(cx + sc(x), cy + sc(y), sc(s))
        d.polygon(p, fill=PINK_SOFT)
        d.line(p + [p[0]], fill=INK, width=max(2, int(sc(9))), joint="curve")
    return img


def _vgrad(top, bot, w=S, h=S):
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / h
        d.line([(0, y), (w, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(top, bot)))
    return img


def _polaroid_card():
    """The instant photo (RGBA, unrotated): island + heart inside, heart doodle on the strip."""
    W, H = 700, 820
    card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(card)
    cd.rounded_rectangle([0, 0, W - 1, H - 1], radius=28, fill=(255, 253, 248), outline=INK, width=16)

    px0, py0, px1, py1 = 52, 52, W - 52, W - 52  # square photo window
    w, h = px1 - px0, py1 - py0
    photo = _vgrad(SKY_TOP, SKY_BOT, w, h)
    pd = ImageDraw.Draw(photo)
    pd.rectangle([0, h * .63, w, h], fill=SEA)
    pd.ellipse([w * .02, h * .56, w * .98, h * .92], fill=FOAM)
    pd.ellipse([w * .06, h * .55, w * .94, h * .88], fill=DAMP)
    pd.ellipse([w * .09, h * .54, w * .91, h * .85], fill=SAND)
    pd.ellipse([w * .19, h * .48, w * .81, h * .74], fill=GRASS_D)
    pd.ellipse([w * .21, h * .46, w * .79, h * .71], fill=GRASS_L)
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(glow).polygon(heart_points(w / 2, h * .34, w * .66), fill=(255, 255, 255, 130))
    glow = glow.filter(ImageFilter.GaussianBlur(22))
    photo.paste(glow, (0, 0), glow)
    pd.polygon(heart_points(w / 2 + 10, h * .34 + 8, w * .56), fill=HEART_SHADE)
    body = heart_points(w / 2, h * .34, w * .56)
    pd.polygon(body, fill=HEART)
    pd.line(body + [body[0]], fill=INK, width=12, joint="curve")
    pd.ellipse([w * .31, h * .17, w * .39, h * .25], fill=SHINE)
    pd.ellipse([w * .41, h * .15, w * .44, h * .18], fill=SHINE)
    card.paste(photo, (px0, py0))
    cd.rectangle([px0, py0, px1, py1], outline=INK, width=10)

    # little hand-drawn heart on the caption strip
    hp = heart_points(W / 2, py1 + (H - py1) / 2 + 4, 96)
    cd.polygon(hp, fill=HEART)
    cd.line(hp + [hp[0]], fill=INK, width=9, joint="curve")

    # washi tape centered across the top edge
    tape = Image.new("RGBA", (260, 78), (255, 150, 180, 215))
    td = ImageDraw.Draw(tape)
    for x in range(-80, 260, 40):
        td.line([(x, 78), (x + 78, 0)], fill=(255, 196, 214, 215), width=12)
    tape = tape.rotate(5, expand=True, resample=Image.BICUBIC)
    card.alpha_composite(tape, ((W - tape.width) // 2, -10))
    return card


def draw(scale_inner=1.0):
    """Memory Polaroid icon. scale_inner < 1 shrinks the art toward the center (maskable safe zone)."""
    img = _vgrad((255, 228, 236), (255, 186, 206)).convert("RGBA")
    d = ImageDraw.Draw(img)
    for x, y, s in ((150, 140, 110), (885, 200, 80), (130, 870, 80), (880, 880, 120), (520, 975, 50)):
        d.polygon(heart_points(x, y, s), fill=(255, 245, 248))

    card = _polaroid_card().rotate(-7, expand=True, resample=Image.BICUBIC)
    k = 0.88 * scale_inner * S / max(card.size)
    card = card.resize((int(card.width * k), int(card.height * k)), Image.LANCZOS)
    ox, oy = (S - card.width) // 2, (S - card.height) // 2

    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).bitmap((ox + 16, oy + 24), card.split()[3], fill=(130, 40, 75, 95))
    img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(18)))
    img.alpha_composite(card, (ox, oy))
    return img.convert("RGB")


def main():
    full = draw(1.0)
    masked = draw(0.72)  # keep art inside the 80% maskable safe circle
    outputs = {
        "icons/apple-touch-icon.png": (full, 180),
        "icons/icon-192.png": (full, 192),
        "icons/icon-512.png": (full, 512),
        "icons/icon-maskable-512.png": (masked, 512),
    }
    for path, (src, size) in outputs.items():
        src.resize((size, size), Image.LANCZOS).save(path, optimize=True)
        print("wrote", path)


if __name__ == "__main__":
    main()
