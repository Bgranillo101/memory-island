# Memory Island 💖

A cozy, cel-shaded 3D island of our memories, built as a gift. Walk around with Rex, open the 12 memory spots to see photos, flip through Our Relationship Wrapped at the signpost, and find all 5 Golden Bones to unlock a love letter.

**Play it:** https://bgranillo101.github.io/memory-island/

## Add it to an iPhone Home Screen
1. Open the link above in **Safari**.
2. Tap **Share** → **Add to Home Screen**.
3. Open it from the new icon. It runs full screen and works offline after the first load.

## Controls
- **Phone:** thumbstick to walk, tap the pink button to open things.
- **Desktop:** WASD / arrow keys to walk, Space / E to interact.

## Updating it
- **Text** (memories, Wrapped, love letter): edit the `CONTENT` object near the top of the main script in `index.html`.
- **Photos:** put originals in `assets/photos-src/<memory-id>/`, run `python3 tools/optimize_photos.py` (resizes and strips location data), then commit and push. Memory ids are listed in `CONTENT-INTAKE.md`.
- Pushing to `main` redeploys GitHub Pages. To see an update, fully close the Home Screen app and open it again.

## What's inside
| Path | What it is |
|---|---|
| `index.html` | The whole game: Three.js r128, vanilla JS/CSS, no build step |
| `vendor/three.r128.min.js` | Local copy of Three.js (CDNs are fallbacks) |
| `manifest.json`, `sw.js`, `icons/` | Home Screen app setup and offline caching |
| `assets/photos/` | Optimized memory photos + `photos.json` |
| `assets/wrapped/` | Artist photos and game logos ([credits](assets/wrapped/CREDITS.md)) |
| `tools/` | Photo optimizer and icon generator |

Add `?debug` to the URL to expose test hooks (`window.__mi`).
