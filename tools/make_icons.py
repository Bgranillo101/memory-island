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


def draw(scale_inner=1.0):
    """scale_inner < 1 shrinks the art toward the center (maskable safe zone)."""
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
