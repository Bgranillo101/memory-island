# Memory Island: content checklist

All text lives in the `CONTENT` object near the top of the main script in `index.html` (search for `var CONTENT`).
Every memory already has a title, a subtitle (`date`) and a note from the prototype. **Read them and make them yours:** they were written as placeholders.

## 1. Memories: review the `date` (subtitle) and `note` for each
| id (photo folder) | Memory |
|---|---|
| `ca_coast` | CA Coast Camping (SD → Big Sur) |
| `mogollon` | Mogollon Rim Camping, AZ |
| `moriarty` | Family Trip to Moriarty, NM |
| `halloween_25` | 2025 Halloweekend |
| `halloween_26` | 2026 Halloweekend |
| `christmas` | 2025 Christmas / New Years |
| `swimming` | Swimming in the Summer |
| `concert` | Young Thug Concert |
| `tubing` | Salt River Tubing |
| `reggae` | Reggae Fest |
| `valentines` | Our First Valentine's Day |
| `flagstaff` | Flagstaff w/ Charlie |

## 2. Photos (as many per memory as you like; she swipes through them)
1. Put photos in `assets/photos-src/<id>/`, e.g. `assets/photos-src/tubing/`. They're shown in filename order.
2. Run `python3 tools/optimize_photos.py` (shrinks them, strips location data, writes `assets/photos/photos.json`).
3. Commit + push. No code edits needed.

HEIC from iPhone: Photos app → select → Share → Options → "Most Compatible", or AirDrop/email them to get JPEGs.

## 3. Year Wrapped (`CONTENT.wrapped`, 4 cards)
Each card: `emoji`, `stat` (big text), `label`, `sub`. Current ones are generic ("12+ adventures", "100% Rex approval", "∞ road trip miles", "#1 favorite person"); swap in real numbers if you have them.

## 4. Love letter (`CONTENT.finale`)
`title` is "I Love You! 💖". `letter` is a placeholder written for the prototype. Rewrite it in your own words; `\n\n` starts a new paragraph.
