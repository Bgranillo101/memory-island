# Memory Island: build plan

Goal: a playable Memory Island at an HTTPS link that opens full-screen from an iPhone Home Screen icon, as fast as possible, then fill it with real content.

## Decision 0: start from the prototype, or rebuild it?

| | A. Use the existing `index.html` (recommended) | B. Rebuild from `HANDOFF.md` |
|---|---|---|
| Speed | Fastest: about 1 working session to reach "on her phone" | About 2–3 sessions before it's comparable |
| Look | Exactly what you already approved | Built to the spec, but will look different from the prototype you signed off on |
| Needs | You find the file (wherever the earlier chat or tool saved it) | Nothing; I can start immediately |

If the file can't be found, B is fine. The handoff is detailed enough to rebuild from, and the rebuild would come out cleaner and easier to edit.

## Milestone 1: on your phone, playable (first session)
1. Put the game in `index.html` (A: drop it in; B: build the core world, below).
2. Rename to Memory Island everywhere (title, welcome card, Home Screen name).
3. Make it installable on iPhone: link `manifest.json` + icons, iOS full-screen tags, `viewport-fit=cover`, no zoom/rubber-band/text-select, register `sw.js`, load `vendor/three.r128.min.js` first (CDNs as backup).
4. Automated smoke test in headless WebKit (Safari's engine) at iPhone 15 size: loads with zero errors, welcome dismisses, joystick moves the player, each modal opens. Screenshots for you to eyeball.
5. Deploy to GitHub Pages: new repo `memory-island` under your account, `https://bgranillo101.github.io/memory-island/`.
6. **You:** open the link in Safari → Share → Add to Home Screen → play-test on your own phone.

## Milestone 2: love theme (same or next session)
- Finale: big glowing heart + heart-shaped confetti instead of the birthday cake; letter becomes the love letter.
- Pink/heart accents on the HUD, counters, and modals. The 3D world's locked look (section 4 of the handoff) stays as-is.

## Milestone 3: real content (as soon as you send it)
- **You:** fill in `CONTENT-INTAKE.md` and drop photos into `assets/photos-src/<memory>/`.
- Me: run `tools/optimize_photos.py` (shrinks photos, strips location data), wire everything into `CONTENT`, and add a swipeable photo gallery to the memory popup. Photos only load when a memory opens.
- Redeploy; your installed icon picks up the update on next launch.

## Milestone 4: polish + hand-off
- Frame-rate check under iPhone-like conditions; trim grass density or shadows only if needed.
- Final pass against the handoff checklist, then a test on a real phone with airplane mode on after the first load, to confirm it works offline.
- **You:** install it on her phone (or send her the link with "Share → Add to Home Screen" instructions).

## Plan B: rebuild order (only if the prototype is lost)
Each step leaves something playable:
1. Renderer, toon materials, sky/fog, camera, terrain + beach + surf shader
2. Player + Rex + joystick/keyboard movement on the hills
3. Courtyard, 8 stepping-stone paths, instanced grass with masks, trees, clouds
4. 12 memory landmarks (simple themed props on hill-conforming pads) + memory popup
5. HUD, Year Wrapped signpost + swipe deck, 5 Golden Bones + Rex's radar, heart finale + letter

## Things to know
- **Privacy:** any free static host, GitHub Pages included, means anyone with the link can open the site and see the photos and letter. The link isn't listed anywhere, but it isn't password-protected either. If that's a problem, say so and I'll put a simple passphrase screen in front of it. (A passphrase screen keeps casual visitors out; it isn't real security.)
- iPhone requires HTTPS for Home Screen apps; GitHub Pages provides it.
- Updates: after you install it, pushing a fix updates the app the next time it's opened (sometimes one extra relaunch).

## What I need from you
1. A or B (and the `index.html` if A).
2. OK to create a GitHub repo `memory-island` and publish it on GitHub Pages (public link, see Privacy).
3. Your target date for giving it to her.
4. The content sheet + photos whenever they're ready (not blocking Milestones 1–2).
