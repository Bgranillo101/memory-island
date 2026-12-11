#!/usr/bin/env python3
"""Resize + compress memory photos for the phone, and strip metadata (GPS etc.).

Drop originals into assets/photos-src/<memory-id>/ (e.g. assets/photos-src/ca_coast/IMG_1234.jpg)
Memory ids: ca_coast mogollon moriarty halloween_25 halloween_26 christmas
            asu_football concert tubing reggae valentines flagstaff
then run:  python3 tools/optimize_photos.py
Output:    assets/photos/<memory-id>/01.jpg, 02.jpg, ... (max 1080px wide, quality 80)
           assets/photos/photos.json  (the game reads this; no code edits needed)

Accepts JPEG/PNG/WebP. For iPhone HEIC files, export as JPEG first
(Photos app > Share > Options > "Most Compatible", or AirDrop to a Mac).
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageOps

SRC = Path("assets/photos-src")
OUT = Path("assets/photos")
MAX_W = 1080
MAX_H = 1440
QUALITY = 80
EXTS = {".jpg", ".jpeg", ".png", ".webp"}
IDS = {"ca_coast", "mogollon", "moriarty", "halloween_25", "halloween_26", "christmas",
       "asu_football", "concert", "tubing", "reggae", "valentines", "flagstaff"}


def main():
    if not SRC.is_dir():
        sys.exit(f"missing {SRC}/ — run from the project root")
    manifest = {}
    skipped = []
    for folder in sorted(p for p in SRC.iterdir() if p.is_dir()):
        if folder.name not in IDS:
            print(f"WARNING: {folder.name}/ is not a memory id, skipped (use one of: {' '.join(sorted(IDS))})")
            continue
        files = sorted(f for f in folder.iterdir() if f.is_file())
        dest = OUT / folder.name
        dest.mkdir(parents=True, exist_ok=True)
        paths = []
        n = 0
        for f in files:
            if f.suffix.lower() not in EXTS:
                skipped.append(str(f))
                continue
            n += 1
            im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
            im.thumbnail((MAX_W, MAX_H), Image.LANCZOS)
            out = dest / f"{n:02d}.jpg"
            im.save(out, "JPEG", quality=QUALITY, optimize=True, progressive=True)  # no exif= → metadata stripped
            paths.append(out.as_posix())
            print(f"{f} -> {out} {im.size[0]}x{im.size[1]} {out.stat().st_size // 1024}KB")
        manifest[folder.name] = paths
    if skipped:
        print("\nSkipped (unsupported, e.g. HEIC):", *skipped, sep="\n  ")
    (OUT / "photos.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"\nwrote {OUT / 'photos.json'}:")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
