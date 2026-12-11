#!/usr/bin/env python3
"""Draw the Birthday Island home-screen icon and export all sizes.

Usage: python3 tools/make_icons.py   (run from the project root)
iOS ignores transparency on apple-touch-icon (fills black), so every icon is full-bleed.
"""
from PIL import Image, ImageDraw, ImageFilter

S = 1024  # master canvas size
SKY = (140, 224, 232)
SEA = (94, 196, 214)
FOAM = (255, 255, 255)
SAND = (242, 223, 168)
DAMP = (216, 188, 122)
GRASS_D = (62, 142, 62)
GRASS_L = (92, 184, 75)
INK = (42, 31, 45)
CAKE = (255, 214, 226)
FROST = (255, 250, 245)
BERRY = (232, 92, 120)
FLAME = (255, 196, 64)


def draw(scale_inner=1.0):
    """scale_inner < 1 shrinks the art toward the center (maskable safe zone)."""
    img = Image.new("RGB", (S, S), SKY)
    d = ImageDraw.Draw(img)
    cx, cy = S / 2, S / 2 + 40 * scale_inner

    def sc(v):
        return v * scale_inner

    def box(x0, y0, x1, y1):
        return [cx + sc(x0), cy + sc(y0), cx + sc(x1), cy + sc(y1)]

    # sea band
    d.rectangle([0, cy + sc(40), S, S], fill=SEA)
    # foam ring + island
    d.ellipse(box(-440, -40, 440, 250), fill=FOAM)
    d.ellipse(box(-410, -50, 410, 225), fill=DAMP)
    d.ellipse(box(-390, -70, 390, 200), fill=SAND)
    d.ellipse(box(-320, -110, 320, 140), fill=GRASS_D)
    d.ellipse(box(-300, -125, 300, 115), fill=GRASS_L)

    # cake: two tiers with outline
    def tier(x0, y0, x1, y1, r):
        d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r), fill=CAKE, outline=INK, width=max(2, int(sc(14))))

    tier(-200, -160, 200, 40, 40)
    tier(-130, -320, 130, -150, 36)
    # frosting drips
    for i, x in enumerate(range(-180, 181, 72)):
        d.ellipse(box(x - 34, -170, x + 34, -110 + (18 if i % 2 else 0)), fill=FROST)
    for i, x in enumerate(range(-110, 111, 55)):
        d.ellipse(box(x - 28, -330, x + 28, -282 + (14 if i % 2 else 0)), fill=FROST)
    # berries
    for x in (-140, -45, 45, 140):
        d.ellipse(box(x - 22, -70, x + 22, -26), fill=BERRY, outline=INK, width=max(2, int(sc(8))))
    # candle
    d.rounded_rectangle(box(-18, -450, 18, -320), radius=sc(10), fill=(170, 150, 230), outline=INK, width=max(2, int(sc(10))))
    flame = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    fd = ImageDraw.Draw(flame)
    fd.ellipse(box(-60, -560, 60, -430), fill=FLAME + (110,))
    flame = flame.filter(ImageFilter.GaussianBlur(sc(18)))
    img.paste(flame, (0, 0), flame)
    d.ellipse(box(-26, -530, 26, -450), fill=FLAME, outline=INK, width=max(2, int(sc(8))))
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
