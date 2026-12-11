# Memory Island — Claude Code Handoff

> **Update 2026-12-10: renamed from "Birthday Island" to "Memory Island", with a heart/love theme.**
> It's no longer tied to a birthday. When `index.html` arrives, carry the theme into the app:
> - Retitle all UI text (welcome card, `<title>`, `apple-mobile-web-app-title`) to "Memory Island".
> - Finale: swap the Birthday Cake + confetti for a heart-themed reveal (e.g. a big glowing heart + heart confetti). The 5 Golden Bones hunt stays.
> - The "Birthday Letter" becomes a love letter.
> - Pink/heart accents in the HUD and modals are fine, but the locked 3D world specs in section 4 still apply, and the sky stays `#8CE0E8`.
> **Update 2026-12-10 (user request):** the 8 straight radial walkways were replaced by 12 gently curved paths, one ending at each memory (`PATH_TUNING` in `index.html`). Stones and pebbles are now 2 InstancedMeshes. The deepest meadow valleys were raised slightly and a duplicate sea plane removed, so the animated sea no longer shows through the grass.
> **Update (user request):** her avatar's hair is now one uniform dark brown (`#2B1B14`), and her outfit is a dark red tank top (`#3A0D13`, bare arms) with dark blue jeans (`#0D1424`); skin tone darkened to `#7C5236`, replacing the lavender sweater and denim skirt. Shoes are small black sneakers; jeans are flared. Jewelry: gold bracelet (left wrist), gold rings, thin gold necklace, small gold hoops, diamond stud (right nostril) and thin gold nose hoop (left nostril).
> The sections below are the original handoff and still say "Birthday"; the note above overrides them.

## 1. Project Overview
**Birthday Island** is an interactive 3D Animal Crossing–style relationship "Wrapped" and memory-exploration web app built as a birthday gift for a non-technical user.

* **Target Device:** iPhone 15 Safari, installed as a full-screen Home Screen PWA (portrait orientation primary, desktop keyboard fallback for local testing).
* **Core Loop:** Explore a cel-shaded 3D rolling island via an on-screen virtual thumbstick with her dog **Rex** following beside her, visit **12 custom hill-conforming memory mini-biomes**, view a swipeable **Year Wrapped** stat deck at the central signpost, and find **5 Golden Bones** (with Rex's bone-radar) to unlock a **Birthday Cake + confetti** finale and personal letter.
* **Current State:** Complete, visually approved single-file 3D prototype (`index.html` / `birthday-island.html`). Core 3D world, terrain, beach/waves, trees, walkways, characters, HUD, modals, and gameplay loops are working. Remaining work is content/photo integration, PWA packaging, performance verification, and HTTPS deployment.

---

## 2. Repository & File Structure

### Current
```text
.
├── index.html          # Self-contained HTML/CSS/JS + Three.js r128 UMD prototype
└── HANDOFF.md          # This file
```

### Target (Next Phase)
```text
.
├── index.html          # Main app (keep single-file OR modularize cleanly only if requested)
├── manifest.json       # Web App Manifest for iPhone Home Screen PWA
├── sw.js               # Optional lightweight service worker for offline shell caching
├── icons/
│   ├── apple-touch-icon.png  # 180x180 PNG (required for iOS Home Screen)
│   ├── icon-192.png
│   └── icon-512.png
└── assets/
    └── photos/         # Optimized WebP/JPEG memory photos (max ~1080px wide, lazy-loaded)
```

---

## 3. Tech Stack & Runtime Constraints
* **Rendering:** Three.js **r128 UMD** (`three.min.js`) loaded via chained CDN fallbacks (`cdnjs` → `jsDelivr` → `unpkg`).
* **Styling & UI:** 100% vanilla CSS and vanilla JS (no build step required unless explicitly migrated).
* **Audio:** Procedural Web Audio API (`sfx`), unlocked safely inside `try/catch` on first user tap, toggled via the top-left HUD button.
* **iOS Safari Hardening (Do Not Regress):**
  * `renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2))` and `1024×1024` shadow maps to prevent iOS WebGL context loss.
  * WebGL1/WebGL2-safe shaders (`RGBAFormat` for toon gradient `DataTexture`, no WebGL2-only GLSL syntax).
  * Sky-teal (`#8CE0E8`) locked on `html`, `body`, `#canvas-container`, `scene.background`, and `renderer.setClearColor` to prevent black-screen flashes.
  * Standalone inline `window.__dismissWelcome` handler bound **before** Three.js initializes so the welcome overlay always dismisses on tap.
  * Global `window.onerror` + `#error-toast` banner, plus isolated `try/catch` around the `InstancedMesh` grass field.

---

## 4. Locked Visual & World Specifications
> **IMPORTANT FOR CLAUDE CODE:** The user has explicitly approved and locked the following visuals. **Do not alter** the walkways, terrain conformation, character proportions, Rex's build, grass masking, beach/waves, or tree style unless the user explicitly asks.

### Camera & Atmosphere
* 3/4 overhead follow camera: `FOV = 39`, offset `(y: 18.5, z: 16.5)`, fog `(52, 120)`, far plane `220`.
* Soft cel-shaded 3D toon style (`MeshToonMaterial` + 4-step `DataTexture` gradient, warm-ink `#2A1F2D` inverted-hull outlines on characters and key props, drifting cel-shaded toon clouds).

### Terrain, Beach & Waves
* Rolling hills driven by `getTerrainHeight(x, z)` and `getTerrainNormal(x, z)`.
* Flattened central knoll across `r <= 4.6`.
* Green meadow extends to `r ~ 29`, expanding outward to `r = 39.5` with a walkable sloping sandy beach (`#F2DFA8` dry sand → `#D8BC7A` damp shoreline sand; playable `ISLAND_RADIUS = 33.5`).
* Single-draw-call WebGL1/WebGL2-safe animated surf shader with 3 staggered frothy white wave cycles, translucent turquoise wash, and wet-sand shimmer.

### Walkways & Courtyard (STRICTLY LOCKED)
* Soft, painterly warm limestone & mossy-mortar flagstones (`#E3DDD2` / `#D9D2C5` / `#CEC6B8`, `#979D87` mortar, `LinearFilter`—**no** harsh pixel-art grids or dark outlines).
* Raised beveled central courtyard (`+0.075` above flattened knoll) completely free of grass/terrain bleed-through.
* 8 radiating organic alternating stepping-stone paths with companion pebbles extending to `r = 22.0`, tilted dynamically to hug hill slopes.

### Wind-Swept Meadow Grass
* Single `InstancedMesh` (~4,200 multi-blade curved tufts) with rolling dark-green troughs and sunlit golden-olive wave crests.
* `isMaskedForGrass()` strictly clears grass around:
  * Central courtyard (`r < 4.85`)
  * All 8 walkways (`1.05` clearance)
  * All 12 memory landmarks (`3.55` radius)
  * Year Wrapped signpost (`2.2` radius)

### Trees
* Curved two-segment warm-bark trunks (`#6B4423` / `#5A381C`) with flared roots anchored into the hills.
* 3–4 visible primary wooden branches with forked secondary limbs.
* Layered 3-tone cel-shaded green leaf clusters (`#2D6A2E` / `#3E8E3E` / `#5CB84B`–`#72C957`) with lightweight breeze sway.

### Characters
* **Player Avatar (Chibi):** Animal Crossing proportions (head ~52% of total height, petite body). Medium-light African American complexion (`#A86E48`), terracotta-rose blush (`#C86D5B`), solid `#231712` hair cap beneath dense overlapping dark-brown/espresso curls (zero scalp gap from overhead camera), lavender knit sweater, denim skirt, short sneakers.
* **Rex (Chihuahua Companion):** Black-and-tan Chihuahua with a **lean/skinny torso, dainty legs, and slender tail**, paired with his **full oversized head and pointy ears**, red collar with gold tag, floating **"Rex"** name tag, and **`!`** bone-radar badge.

---

## 5. Codebase Map (`index.html`)
Key symbols and DOM elements to preserve when editing:

* **DOM / UI Elements:**
  * `#canvas-container` — Three.js WebGL canvas mount.
  * `#welcome-overlay` & `#start-btn` — Initial frosted-glass card dismissed via `window.__dismissWelcome`.
  * Top HUD — Audio toggle (`🔊`), memory counter (`📸 X/12`), bone counter (`🦴 X/5`) with iOS safe-area padding.
  * Bottom HUD — `#joystick-zone` (virtual thumbstick) + context-aware Interact pill. Desktop hint (`WASD/Arrows`, `Space/E`) hidden on touch devices.
  * Modals (must stay `display: none` until opened): `#memory-modal`, `#wrapped-modal`, `#finale-modal`.
  * `#error-toast` — Dismissible runtime error banner.
* **Core JS Functions & Data (inside `initWorld()`):**
  * `CONTENT` — Single source of truth for the 12 memories, Wrapped stat slides, 5 Golden Bone coordinates, and birthday letter.
  * `getTerrainHeight(x, z)` / `getTerrainNormal(x, z)` — Heightfield and slope math used by terrain, grass, paths, landmarks, Rex, and player.
  * `isMaskedForGrass(x, z)` — Grass exclusion mask.
  * `createConformingPad()`, `createConformingRing()`, `placeOnSlope()` — Hill-conforming landmark placement helpers (including embedded foundation skirts for structures on slopes).
  * `createPlayer()` / `createRex()` — Character builders.

---

## 6. The 12 Memory Mini-Biomes
Arranged in an inner ring (`r ~ 13`) and outer ring (`r ~ 22.5`) with ~10–15 units between neighbors:
1. **CA Coast Camping** (Big Sur)
2. **Mogollon Rim**
3. **Moriarty, NM**
4. **2025 Halloweekend**
5. **2026 Halloweekend**
6. **2025 Christmas / New Years**
7. **Summer Swimming**
8. **Young Thug Concert**
9. **Salt River Tubing**
10. **Reggae Fest**
11. **First Valentine's Day**
12. **Flagstaff w/ Charlie**

---

## 7. Next Steps / Engineering Backlog
Work through these in order with the user:

1. **Content Population (`CONTENT` object):**
   * Replace placeholder titles, dates, captions, and personal notes for all 12 memories.
   * Populate the **Year Wrapped** stat cards with real relationship stats.
   * Insert the final **Birthday Letter** text in the 5-bone finale modal.
2. **Photo Integration:**
   * Add photo support (single photo or swipeable gallery per memory) inside `#memory-modal`.
   * Optimize all user-provided photos to WebP/JPEG (`max-width: 1080px`, ~80% quality) in `assets/photos/`.
   * Use `loading="lazy"` and only load images when a memory modal opens so initial 3D boot stays fast on cellular.
3. **iPhone 15 PWA Packaging:**
   * Add `manifest.json` (`display: "standalone"`, `orientation: "portrait"`, `theme_color: "#8CE0E8"`, `background_color: "#8CE0E8"`).
   * Add iOS meta tags in `<head>`:
     * `<meta name="apple-mobile-web-app-capable" content="yes">`
     * `<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">`
     * `<meta name="apple-mobile-web-app-title" content="Birthday Island">`
     * `<link rel="apple-touch-icon" sizes="180x180" href="icons/apple-touch-icon.png">`
   * Ensure `viewport-fit=cover`, `user-scalable=no`, `touch-action: none` on the canvas/joystick, and `-webkit-user-select: none` so iOS Safari never rubber-bands, zooms, or selects text while walking.
4. **Deployment & QA:**
   * Deploy over HTTPS (Vercel, Netlify, or GitHub Pages).
   * Test on a physical iPhone 15 installed via Safari → Share → **Add to Home Screen**.

---

## 8. Guardrails & Verification Checklist
* **Do NOT** switch Three.js to bare ES module CDN imports unless migrating to a bundler (e.g., Vite). Keep UMD r128 for zero-build reliability.
* **Always syntax-check** JS and CSS after edits—previous bugs were caused by an unclosed CSS rule (which makes Safari drop all subsequent styles), a missing `});` in `createRex()`, an orphaned `var nonGrassMasks = [` fragment, and accidentally dropping `#joystick-zone`.
* **Keep draw calls low:** Grass must remain a single `InstancedMesh`, surf must remain a single shader pass, and avoid heavy post-processing passes that tank mobile FPS.
* **Before committing any change, verify:**
  * [ ] Zero console errors or `#error-toast` alerts on load.
  * [ ] Welcome overlay dismisses on first tap and unlocks audio cleanly.
  * [ ] Virtual thumbstick moves avatar + Rex smoothly across hills and onto the sandy beach.
  * [ ] All 12 memories, Year Wrapped signpost, and 5 Golden Bones trigger their modals/finale properly.
  * [ ] Central flagstone courtyard and all 12 memory pads have zero grass poking through.