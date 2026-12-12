# RESPONSIVE LAYOUT DOCUMENTATION — Clipster /music

Measured on 2026-12-11 with headless Chromium against the live original and the local mirror (full-page screenshots + DOM measurements).

## 1. Breakpoints

| Token / query | Width | Effect on /music |
|---|---|---|
| `max-md:` / `md:` | **768px** | Primary switch: header variant, hero layout, section grids, heading `md:` sizes |
| `sm:` | 640px (40rem) | Card aspect ratios (`sm:aspect-[5/4]`) |
| `lg:` | 1024px | `#different` two-column grid `grid-cols-[minmax(0,440px)_minmax(0,1fr)]`; dialog left panel visible (`max-lg:hidden`) |
| `xl:` | 1280px | Container refinements |
| app `x-view-mode` | **768px** | Cookie + `.mobile` class (never applied on landing pages — see INTERACTIONS §15) |

Page container: `max-w-[1200px]` centered; gutters `px-xl` (mobile) → `md:px-lg`.

## 2. Desktop — 1440×900 (reference)

- **Document height: 9,986 px — identical to original (exact).**
- Header: fixed floating pill, `max-w-1200`, `px-2xl py-lg`, blur + border + `0 2px 15px` shadow; desktop nav visible, hamburger hidden.
- Hero: `md:h-[820px]`; text column left (H1 76px, subtitle max-w 600px), video wall right (absolute `left-[640px] w-[620px]`, 4 vertical marquee columns of 120×213 cards, gradient mask at edges).
- Sections: `#different` and `#how` use side-by-side grids; cases/spotify/start/FAQ single-column centered at 1200px.
- FAQ + footer: 5-column footer link grid.
- Section heights (local = orig): hero 820, brands 116, numbers 495, different 899, how 757, edit-campaigns 542, fraud 1324, cases 717, spotify 899, start 836, FAQ 1326.

## 3. Tablet — 834×1112

- **Document height: 11,109 px — identical to original (exact).**
- Layout still desktop (`md:` active ≥768): desktop pill header, two-column sections, 76px H1.
- **Horizontal overflow: document scrollWidth = 925 px (> 834 viewport).** Sources: header action cluster (right edge ≈908px — the For creators / Launch a campaign / Book a call group exceeds the pill width at this size) and hero visual pinned at `left-[640px]` +620px width. **The original produces the same 925px scrollWidth** (both original and local full-page screenshots are 925px wide) — this is faithful original behavior, not a mirror defect. (`section` has `overflow-hidden`, so the hero visual is clipped visually; the header cluster causes the scrollable area.)
- Screenshot: `screenshots/local-music-tablet.png` / `screenshots/original-music-tablet.png` (both 925×11109).

## 4. Mobile — 390×844

- **Document height: 13,763 px local vs 13,764 px original (1 px — animation timing).**
- Header: compact pill (logo + flex spacer + ☰), desktop bar `max-md:hidden`.
- Hero: text centered (`text-center`), H1 40/42px, buttons stacked full-width (`max-md:w-full`), video wall becomes **horizontal marquee tracks** (`style height:474px`, 56 cards, `translate3d` scroll, edge mask `linear-gradient` 48px); chips/badges scale `0.68`.
- Sections stack single-column; `#different` accordion uses collapsible panels (visual panel hidden `lg:` only → visible stacked under each step at mobile with `aspect-[1/1.12]` cards).
- Cases: jump buttons row scrolls horizontally; case cards full-width.
- FAQ: tabs + accordion full-width; footer switches to 3×2-column grid (`grid-cols-2` groups), socials above copyright, wordmark 330px wide.
- `x-view-mode=mobile` cookie set; `.mobile` class **not** applied (landing page) → heading tokens remain 24/32 for h4 etc.
- Known variance: full-page height differs by 1px from original (both measured after full scroll pass); section heights matched exactly in spot checks (hero 1484=1484, numbers 442=442, edit 948=948, footer 1072=1072).

## 5. Screenshot matrix

| Breakpoint | Local | Original | Dimensions match |
|---|---|---|---|
| Desktop 1440 | `screenshots/local-music-desktop.png` | `screenshots/original-music-desktop.png` | 1440×9986 = 1440×9986 ✅ |
| Tablet 834 | `screenshots/local-music-tablet.png` | `screenshots/original-music-tablet.png` | 925×11109 = 925×11109 ✅ |
| Mobile 390 | `screenshots/local-music-mobile.png` | `screenshots/original-music-mobile.png` | 390×13763 vs 390×13764 ✅ (1px) |
| Section details | `screenshots/sections/local-*.png` | `screenshots/sections/orig-*.png` | 11 pairs, identical sizes ✅ |

Pixel diff (local vs original, desktop): 10/11 sections mean Δ 0.00–0.77 (≈pixel-perfect); hero mean Δ 25.3 explained entirely by live video frames at different playback positions (layout/badges/text overlays verified identical).

## 6. Other routes

All 52 remaining routes captured at desktop 1440 (`screenshots/routes/*.png`). Titles and heights: `docs/ROUTE_INVENTORY.md`. `/about` (10,301 px) required slice-stitched capture because its backdrop-blur layers stall full-page screenshots (same page characteristic would apply to the original).
