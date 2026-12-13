# ASSET INVENTORY — Clipster extraction

**Total files: 441 · Total size: 83.9 MB** (mirror root: `site/`)

| Extension | Count | Size |
|---|---:|---:|
| .jpg | 131 | 6.3 MB |
| .mp4 | 94 | 31.4 MB |
| .js | 58 | 4.9 MB |
| .png | 54 | 27.1 MB |
| .html | 53 | 12.5 MB |
| .svg | 29 | 123.1 KB |
| .webp | 16 | 1.1 MB |
| .css | 2 | 387.6 KB |
| .ttf | 2 | 116.9 KB |
| (none) | 1 | 67.0 B |
| .woff2 | 1 | 68.0 KB |

## Directory map

| Path | Contents |
|---|---|
| `site/_next/` | 59 files, 5.3 MB |
| `site/about/` | 1 files, 574.0 KB |
| `site/api/` | 1 files, 67.0 B |
| `site/apple-icon.png` | file, 2.9 KB |
| `site/blog/` | 28 files, 7.1 MB |
| `site/brand-tou/` | 1 files, 193.6 KB |
| `site/brands/` | 1 files, 570.7 KB |
| `site/cdn-cgi/` | 1 files, 1.2 KB |
| `site/contact-us/` | 1 files, 117.3 KB |
| `site/creator-tou/` | 1 files, 218.4 KB |
| `site/discover/` | 1 files, 140.3 KB |
| `site/do-not-sell/` | 1 files, 130.0 KB |
| `site/fonts/` | 3 files, 184.9 KB |
| `site/gaming/` | 1 files, 598.9 KB |
| `site/general-campaign-rules/` | 1 files, 128.6 KB |
| `site/general-tou/` | 1 files, 192.1 KB |
| `site/gta6/` | 1 files, 581.0 KB |
| `site/help/` | 1 files, 174.6 KB |
| `site/help-centre/` | 27 files, 3.6 MB |
| `site/index.html` | file, 792.5 KB |
| `site/landing/` | 299 files, 59.7 MB |
| `site/movies/` | 1 files, 535.2 KB |
| `site/music/` | 1 files, 777.0 KB |
| `site/privacy-policy/` | 1 files, 247.7 KB |
| `site/reviews/` | 1 files, 312.7 KB |
| `site/streamers/` | 1 files, 585.0 KB |
| `site/terms-policies/` | 1 files, 146.8 KB |
| `site/vs/` | 3 files, 1.2 MB |

## Key files

- `site/_next/static/chunks/2t4gc303vgkkb.css` — 387.5 KB
- `site/fonts/Geist-Variable.woff2` — 68.0 KB
- `site/fonts/GeistMono-Regular.ttf` — 68.3 KB
- `site/fonts/DMMono-Regular.ttf` — 48.6 KB
- `site/api/runtime/env` — 67.0 B
- `site/music/index.html` — 777.0 KB
- `site/index.html` — 792.5 KB
- `site/landing/footer-wordmark.svg` — 5.7 KB
- `site/landing/clipster-icon.svg` — 793.0 B

## Category notes

- **Videos:** `site/landing/hero-videos/*.mp4` (hero wall) + poster JPGs `post-*.jpg`.
- **Images:** `site/landing/**` (music case studies, anti-fraud avatars/trust cards, brand logos, how-it-works mockups, spotify chart markers) + `/blog/**` images for blog routes + `/about` etc.
- **JS:** 58 chunks under `site/_next/static/chunks/` — full Turbopack graph incl. on-demand route chunks (recursively crawled from chunk-loader references).
- **Fonts:** exactly the 3 faces referenced by the CSS `@font-face` rules.
- **HTML:** 53 route documents, byte-exact responses from www.clipster.com (no rewriting).
- **`site/cdn-cgi/`:** Cloudflare email-decode script referenced by the original HTML; inert offline.

All asset URLs in HTML/JS/CSS resolve locally with **zero 404s** (verified via Playwright request interception during full page passes).
---

## ADDENDUM (live-experience pass 2)

- **15 previously-missing assets recovered** from the original (referenced by shared JS chunks, caused runtime 404s):
  `/landing/anti-fraud/trust/shield.svg`, `/gift.png`, `/referral-coin.svg`, `/accounts-unlinked.png`,
  `/clipster-onboarding.png`, `/clipster-onboarding-black-white.png`, `/my-balance-preview.png`,
  `/submit-content.png`, `/how-clipster-works-thumbnail.jpg`, `/onboarding/clipster-mark.svg`,
  `/onboarding/instagram-glyph.svg`, `/onboarding/instagram-tile.png`, `/onboarding/tiktok-glyph.svg`,
  `/onboarding/x-glyph.svg`, `/onboarding/youtube-glyph.svg`
- Static sweep of **311 unique asset references** (all 53 HTML + CSS + JS): **0 missing** → `verification/missing_assets.json`
- `site/` totals updated: **456 files** (441 + 15)
