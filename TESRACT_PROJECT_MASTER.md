# TESRACT — MASTER PROJECT DOCUMENTATION & VISUAL BRAND GUIDELINES

**Document:** `TESRACT_PROJECT_MASTER.md`
**Status:** Authoritative single-source reference — replaces all previous Markdown documentation
**Branch:** `arena/b78b5e21-tesseract1`
**Verified against commit:** `58e5f0f` — *feat(brand): complete TESRACT favicon and social metadata*
**Method:** Live Chromium inspection at 3 viewports + direct source, asset, hash and Git inspection
**Generated:** 2026-12-12

> ### How to read this document
>
> Every claim carries an explicit evidence marker. Nothing here is assumed.
>
> | Marker | Meaning |
> |---|---|
> | ✅ **Verified** | Observed in the live browser **and** confirmed in source |
> | 🟡 **Partial** | Works, but with a documented limitation |
> | 🔴 **Not implemented** | Does not exist |
> | ⚠️ **Defect / issue** | Works as built, but is wrong or limited |
> | 📐 **Proposed** | A recommendation — **not** an approved brand rule |
>
> **Brand decisions are separated into three tiers (§3.1):** approved decisions, currently implemented styles, and proposals needing sign-off. A proposal is never presented as an approved rule.
>
> All image paths are repository-relative so they render on GitHub.

---

## TABLE OF CONTENTS

**Part I — Brand**
1. [Brand Identity — Quick Reference](#1-brand-identity--quick-reference)
2. [Logo System — Visual Reference](#2-logo-system--visual-reference)
3. [Logo Usage Rules](#3-logo-usage-rules)
4. [Colour System](#4-colour-system)
5. [Typography](#5-typography)

**Part II — Design System**
6. [Spacing System](#6-spacing-system)
7. [Radius System](#7-radius-system)
8. [Borders, Shadows and Effects](#8-borders-shadows-and-effects)
9. [Components](#9-components)
10. [Iconography](#10-iconography)
11. [Image and Video Treatment](#11-image-and-video-treatment)
12. [Animation and Motion](#12-animation-and-motion)
13. [Brand Voice and Content Tone](#13-brand-voice-and-content-tone)
14. [Brand Usage — Correct and Incorrect](#14-brand-usage--correct-and-incorrect)

**Part III — Project**
15. [Executive Summary](#15-executive-summary)
16. [Repository Structure](#16-repository-structure)
17. [Technology Stack](#17-technology-stack)
18. [Routes and Page Structure](#18-routes-and-page-structure)
19. [Components and Responsibilities](#19-components-and-responsibilities)
20. [Interaction Matrix](#20-interaction-matrix)
21. [Responsive Behaviour](#21-responsive-behaviour)
22. [Accessibility](#22-accessibility)
23. [SEO and Social Metadata](#23-seo-and-social-metadata)
24. [Build and QA Results](#24-build-and-qa-results)
25. [Git History and Release State](#25-git-history-and-release-state)
26. [Implementation Status Register](#26-implementation-status-register)
27. [Known Issues and Pending Work](#27-known-issues-and-pending-work)
28. [Development and Verification Commands](#28-development-and-verification-commands)

---
---

# PART I — BRAND

## 1. BRAND IDENTITY — QUICK REFERENCE

### 1.1 Official name and spelling

| Property | Value | Evidence |
|---|---|---|
| **Brand name** | **TESRACT** | ✅ 16 rendered occurrences (desktop/tablet), 15 (mobile) |
| **Required casing** | Always **ALL CAPS**, always 7 letters | ✅ Source convention |
| Spelling errors present in UI | **0** | ✅ Zero `TESSARACT`, zero `Tesract` in rendered text |
| Page title | `TESRACT \| Clipping Campaign Platform` | ✅ `<title>` |
| `applicationName` | `TESRACT` | ✅ `layout.tsx` |
| Copyright line | `© 2026 TESRACT. All rights reserved.` | ✅ `Footer.tsx` |
| Description | *“Launch clipping, music and UGC campaigns. Track every post. Only pay for verified views. All in one place.”* | ✅ `layout.tsx` + meta |

⚠️ **Path names are not brand marks.** The repository is `tesseract1` and the container folder is `tesseract-main`. Both are historical filesystem names. The rendered brand is **TESRACT** and must never be written `TESSARACT` in anything user-facing.

### 1.2 The three-tier status model

This is the most important table in the document. It separates what is **approved**, what is **built**, and what is merely **proposed** — three different things that are easy to conflate.

| # | Item | Tier |
|---|---|---|
| 1 | Brand name `TESRACT`, always uppercase | ✅ **Approved** |
| 2 | Logo artwork preserved unmodified, always 1:1 | ✅ **Approved** |
| 3 | Primary accent `#00A3FF` | ✅ **Approved** |
| 4 | Secondary blue `#0055AA` | ✅ **Approved** |
| 5 | Navy `#003E80` | ✅ **Approved** |
| 6 | Prohibited: orange, coral, pink, peach, magenta, gold | ✅ **Approved** |
| 7 | **Mona Sans** as primary typeface | ✅ **Approved** — 🔴 **not available, not implemented** |
| 8 | **Asen Pro** as secondary typeface | ✅ **Approved** — 🔴 **not available, not implemented** |
| 9 | Geist as interim working font | ✅ **Approved interim** |
| 10 | Light-theme-only presentation | 🟡 **Implemented** — not an owner decision |
| 11 | `#967141` muted bronze for below-threshold scores | 🟡 **Implemented** — substituted for prohibited amber |
| 12 | Nav lockup: 38px icon, 8px radius, 20px/800 wordmark, 10px gap | 🟡 **Implemented** |
| 13 | Spacing scale, radius overrides, shadow values | 🟡 **Implemented** |
| 14 | Minimum logo sizes | 📐 **Proposed** |
| 15 | Clear-space rule | 📐 **Proposed** |
| 16 | Logo usage on dark backgrounds | 📐 **Proposed** |
| 17 | Typographic scale for future phases | 📐 **Proposed** |

---

## 2. LOGO SYSTEM — VISUAL REFERENCE

### 2.1 The primary mark — “Glowing Glass Diamond”

The TESRACT logo is a **white rounded-line diamond outline** enclosing a **triangular fold**, sitting on a **blue-to-indigo gradient squircle**. It reads as a folded sheet or a play-triangle viewed through a cut gem — a clipping frame. It is rendered entirely from the original supplied artwork; **it has never been redrawn, traced, recoloured or regenerated.**

| Property | Value |
|---|---|
| Internal artwork | White rounded diamond stroke (~92% of canvas width) + triangular fold + glass highlight on the left facet |
| Plate | Blue→indigo→violet multi-point gradient (measured samples below) |
| Stroke colour | Near-white, sampled `#F4F4FD` — a very slightly cool white, not pure `#FFFFFF` |
| Corner radius (baked) | **19.2%** of edge (measured 394 px at 2048 px) |

**Measured gradient samples** (5×5 grid, `tesract-icon-square.png`):

| Position | Sample | Position | Sample |
|---|---|---|---|
| Top-left | `#3573FC` | Top-right | `#16099F` |
| Bottom-left | `#201FC3` | Bottom-right | `#3316D9` |
| Centre | `#1C21C1` | Mean saturated | `#2629C9` |

Saturated artwork range: **R 10–144, G 0–139, B 146–255** — a distinctly **indigo/violet** field, deeper and more purple than the `#0055AA` brand token.

> ⚠️ **Important accuracy note.** The logo's internal gradient is **not** built from the three brand blue tokens. It is an independent indigo/violet gradient (`#2629C9` mean). The brand blues govern the **website UI**; the logo artwork carries its own palette. Do **not** claim the logo is “made from `#00A3FF`/`#0055AA`/`#003E80`” — it is not, and the artwork must not be altered to make it so.

---

### 2.2 Primary logo — full-bleed, square corners

![TESRACT primary logo — full-bleed artwork with square corners](tesseract-main/PHASE-01/public/landing/tesract-logo.png)

| Attribute | Value |
|---|---|
| **Filename** | `tesract-logo.png` |
| **Repository path** | `tesseract-main/PHASE-01/public/landing/tesract-logo.png` |
| **Served URL** | `/landing/tesract-logo.png` |
| **Dimensions** | **635 × 635** |
| **Aspect ratio** | 1:1 |
| **Format** | PNG, 8-bit RGBA |
| **Bytes** | 398,243 |
| **SHA-256** | `9a39dca6dbbd5b94b8877f640a523863508add1213cdf8f53aff30bc43b14d85` |
| **Opacity** | Fully opaque — alpha min/max both **255** (no transparency) |

**Correct usage:** the centre-hero hub, where CSS supplies the corner radius so it can stay concentric with its surrounding white tile. Rendered at **92 × 92 with `border-radius: 18px`** on desktop, **58 × 58 / 13px** on mobile.

**Background compatibility:** opaque, so it composites correctly on any background. On the site it sits on `#F6F6F7` canvas. Because the artwork has hard square corners, it **must** be given a CSS radius wherever it is shown — unrounded, it reads as a rectangle, not a badge.

---

### 2.3 Square icon — rounded corners baked in

![TESRACT square icon — rounded corners baked into the artwork](tesseract-main/PHASE-01/public/landing/tesract-icon-square.png)

| Attribute | Value |
|---|---|
| **Filename** | `tesract-icon-square.png` |
| **Repository path** | `tesseract-main/PHASE-01/public/landing/tesract-icon-square.png` |
| **Served URL** | `/landing/tesract-icon-square.png` |
| **Dimensions** | **2048 × 2048** |
| **Aspect ratio** | 1:1 |
| **Format** | PNG, 8-bit RGBA |
| **Bytes** | 2,792,105 |
| **SHA-256** | `3fb9d227be5d1febdfbfa987714fc365f9c25b8a1f0dc3aaa3cf8061b1a5f1db` |
| **Corner radius** | **19.2%** baked in; areas outside the squircle are **transparent** (alpha = 0 at the corners) |

**Correct usage:** the nav lockup, the footer mark, and small badge contexts where a pre-rounded silhouette is wanted. Rendered in the live site at **38 × 38** (nav), **80 × 80** (footer, `md:` breakpoint), and smaller inline sizes.

**Background compatibility:** transparent outside the squircle, so it works on any surface without a halo. In practice it is used on white and `#F6F6F7`.

**Provenance:** upscaled from the 635² artwork by Lanczos with a 20% corner radius applied. Documented in `TesractLogo.tsx` as the supplied “Glowing Glass Diamond” artwork.

---

### 2.4 Wordmark

**The live wordmark is HTML text, not an image.** It is rendered as live type, which keeps it selectable, searchable and crisp at any zoom.

![TESRACT wordmark as rendered in the site footer](docs-assets/site-footer.png)

*Caption: the footer lockup — 80px icon above the `TESRACT` wordmark at 36px / weight 800 / letter-spacing −1.26px, then four link columns.*

| Attribute | Value |
|---|---|
| **Rendered as** | Live HTML `<span>` text |
| **Font** | Geist, weight **800** |
| **Nav size** | **20px**, letter-spacing **−0.7px** (−0.035em), colour `#0E0E11` |
| **Footer size** | **36px** desktop / **28px** mobile, weight 800 |
| **Lockup gap** | **10px** between icon and wordmark |
| **Defined in** | `src/components/landing/TesractLogo.tsx` → `TesractWordmark` |

**SVG variant — available but unused:**

| Attribute | Value |
|---|---|
| **Filename** | `tesract-wordmark.svg` |
| **Repository path** | `tesseract-main/PHASE-01/public/landing/tesract-wordmark.svg` |
| **Dimensions** | 700 × 231 (viewBox), ratio **3.03:1** |
| **Format** | SVG containing a single `<text>` element |
| **Bytes** | 325 |
| **SHA-256** | `18d60b96aca6b4b308ddc938507af73169b9e9a2b36f0dd14df63a4eea7b4b66` |

```svg
<svg width="700" height="231" viewBox="0 0 700 231" fill="none" xmlns="http://www.w3.org/2000/svg">
  <text x="350" y="180" text-anchor="middle" fill="#000000"
        font-family="'Geist', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
        font-weight="800" font-size="152" letter-spacing="-6">TESRACT</text>
</svg>
```

⚠️ **Referenced by no component.** It is a `<text>`-based SVG that depends on Geist being installed on the viewer's machine, and its fill is hard-coded `#000000`. It would not render reliably as an external image. **Use the live HTML text lockup instead.** The file is preserved in the repository but should not be treated as the production wordmark.

---

### 2.5 Favicon

![TESRACT favicon — all four embedded frames at 16, 32, 48 and 64 px](tesseract-main/PHASE-01/src/app/favicon.ico)

| Attribute | Value |
|---|---|
| **Filename** | `favicon.ico` |
| **Repository path** | `tesseract-main/PHASE-01/src/app/favicon.ico` |
| **Served URL** | `/favicon.ico` — ✅ **HTTP 200** |
| **Dimensions** | Multi-resolution: **16, 32, 48, 64 px** |
| **Format** | ICO, RGBA — **all four frames embedded and verified** |
| **Bytes** | 16,491 |
| **SHA-256** | `4d3896cacd1385a2921e6bb6...` |

**Correct usage:** browser tabs, bookmarks, history. Emitted as `<link rel="icon" type="image/x-icon" sizes="16x16">`.

**Background compatibility:** transparent outside the squircle. **Verified legible at 16px** — the diamond silhouette survives the downsample because the white stroke is thick relative to the canvas.

**Provenance:** Lanczos-downscaled from `tesract-icon-square.png` at each native frame size. **No redraw, no recolour, no distortion.**

---

### 2.6 Application icon

![TESRACT application icon at 512 × 512](tesseract-main/PHASE-01/src/app/icon.png)

| Attribute | Value |
|---|---|
| **Filename** | `icon.png` |
| **Repository path** | `tesseract-main/PHASE-01/src/app/icon.png` |
| **Served URL** | `/icon.png` — ✅ **HTTP 200** |
| **Dimensions** | **512 × 512** |
| **Format** | PNG, RGBA |
| **Bytes** | 263,046 |
| **SHA-256** | `972cf034530c8ef85ad37f84...` |

**Correct usage:** modern browsers, bookmarks, PWA/OS icon contexts. Emitted as `<link rel="icon" type="image/png" sizes="512x512">`.

**Background compatibility:** transparent outside the squircle; renders cleanly on both light and dark browser chrome.

---

### 2.7 Apple touch icon

![TESRACT Apple touch icon at 180 × 180](tesseract-main/PHASE-01/src/app/apple-icon.png)

| Attribute | Value |
|---|---|
| **Filename** | `apple-icon.png` |
| **Repository path** | `tesseract-main/PHASE-01/src/app/apple-icon.png` |
| **Served URL** | `/apple-icon.png` — ✅ **HTTP 200** |
| **Dimensions** | **180 × 180** |
| **Format** | PNG, RGBA |
| **Bytes** | 39,380 |
| **SHA-256** | `db7f55a03585b6dfcef4d7a4...` |

**Correct usage:** iOS home-screen bookmarks, Safari favourites. Emitted as `<link rel="apple-touch-icon" type="image/png" sizes="180x180">`.

**Background compatibility:** ⚠️ **iOS composites Apple touch icons against an opaque background and does not honour transparency** — it will substitute black where the source is transparent. Because this artwork has its own opaque squircle and only the four small outer corners are transparent, the result is visually acceptable. 📐 **Proposed:** a future version could ship an opaque, pre-composited 180² variant to eliminate any corner artefact entirely.

---

### 2.8 Open Graph / social sharing image

![TESRACT Open Graph social sharing card at 1200 × 630](tesseract-main/PHASE-01/public/landing/og-tesract.png)

| Attribute | Value |
|---|---|
| **Filename** | `og-tesract.png` |
| **Repository path** | `tesseract-main/PHASE-01/public/landing/og-tesract.png` |
| **Served URL** | `/landing/og-tesract.png` — ✅ **HTTP 200**, `image/png` |
| **Dimensions** | **1200 × 630** — exact OG standard, verified from served bytes |
| **Format** | PNG, RGB (no alpha) |
| **Bytes** | 116,387 |
| **SHA-256** | `aca6b55365100becaf03d2bf...` |

**Composition:** `#0E0E11`→`#07090D` vertical gradient · 4px `#00A3FF` accent rule along the top · soft radial `#00A3FF` glow behind the mark · logo on a white rounded plate at native 1:1 proportions · `TESRACT` wordmark at 96px/800 tracked −0.035em · `CLIPPING CAMPAIGN PLATFORM` eyebrow in `#00A3FF` · two sublines in `#A8B0BE` · three-stat row (`$10M+ paid to creators` · `165B+ views delivered` · `460K+ creators`).

**Palette compliance:** uses only `#00A3FF`, `#07090D`, `#0E0E11`, `#FFFFFF` plus neutral text greys. **No orange, coral, pink, peach, magenta or gold.** The logo is placed undistorted at native ratio — the artwork itself is untouched.

**Correct usage:** Open Graph and Twitter card previews on all share targets.

⚠️ **Release blocker:** the absolute URL is resolved from `metadataBase`, which falls back to `http://localhost:3000` until `NEXT_PUBLIC_APP_URL` is set. **Deployed pages will emit a localhost `og:image` and show no social image until this is configured.**

---

### 2.9 Asset inventory summary

| Asset | Path | Dimensions | Format | Bytes | Verified |
|---|---|---|---|---|---|
| Primary logo | `public/landing/tesract-logo.png` | 635² | PNG RGBA | 398,243 | ✅ hash |
| Square icon | `public/landing/tesract-icon-square.png` | 2048² | PNG RGBA | 2,792,105 | ✅ hash |
| Wordmark SVG | `public/landing/tesract-wordmark.svg` | 700×231 | SVG text | 325 | ✅ hash, ⚠️ unused |
| Stat badge | `public/landing/stat-badge.svg` | 24×24 | SVG | 210 | ✅ |
| Open Graph card | `public/landing/og-tesract.png` | 1200×630 | PNG RGB | 116,387 | ✅ served |
| Favicon | `src/app/favicon.ico` | 16/32/48/64 | ICO RGBA | 16,491 | ✅ 4 frames |
| App icon | `src/app/icon.png` | 512² | PNG RGBA | 263,046 | ✅ |
| Apple touch | `src/app/apple-icon.png` | 180² | PNG RGBA | 39,380 | ✅ |

---

## 3. LOGO USAGE RULES

### 3.1 Approved rules — verified in the implementation

These are binding and are already honoured by the live site.

| # | Rule | Status |
|---|---|---|
| 1 | **Never** redraw, re-trace, recolour, regenerate, distort or substitute the artwork | ✅ Enforced — hashes unchanged |
| 2 | Always **1:1** aspect ratio | ✅ Both assets square, rendered square |
| 3 | Wordmark is **live text**, never a rasterised image | ✅ `TesractWordmark` is HTML |
| 4 | Decorative marks carry `alt=""` + `aria-hidden="true"` | ✅ Present on all icon instances |
| 5 | Use the 2048² asset only where a **baked** radius is wanted; use the 635² asset + CSS radius elsewhere | ✅ Documented in `TesractLogo.tsx` |
| 6 | Logo is never the `<h1>`; the headline text is | ✅ Exactly 1 `<h1>`, contains no logo |

### 3.2 Measured placements — the verified lockup system

![TESRACT navigation bar as rendered](docs-assets/site-desktop-hero.png)

*Caption: desktop hero at 1440px — floating nav with the 38px mark and 20px wordmark, typewriter headline, and the reel-card network around the hero hub.*

| Location | Asset | Rendered size | CSS radius | Notes |
|---|---|---|---|---|
| **Nav bar** | `tesract-icon-square.png` | **38 × 38** | **8px** | + 10px gap + 20px/800 wordmark |
| **Nav wordmark** | live text | 20px / 800 | — | `#0E0E11`, ls −0.7px |
| **Hero hub (desktop)** | `tesract-logo.png` | **92 × 92** | **18px** | Concentric with surrounding white tile |
| **Hero hub (mobile)** | `tesract-logo.png` | **58 × 58** | **13px** | Scales down proportionally |
| **Footer** | `tesract-icon-square.png` | **80 × 80** (`md:`) | **20px** | Centred above the 36px wordmark |
| **Inline/UI marks** | `tesract-icon-square.png` | 30–32 px | 0–8px | Small contextual uses |

**Radius ratio holds consistently at ≈21–25% of the rendered edge** across all placements (8/38 = 21%, 18/92 = 20%, 20/80 = 25%, 13/58 = 22%). This is the de-facto lockup rule.

### 3.3 Minimum sizes — 📐 PROPOSED, not approved

> **These are recommendations derived from observing where the current artwork still reads. They are not owner-approved brand rules.**

| Context | 📐 Proposed minimum | Rationale |
|---|---|---|
| Icon with baked radius | **38 × 38** | Smallest size shipped in the nav; sillhouette still legible |
| Icon without radius (CSS-applied) | **58 × 58** | Smallest shipped hero size |
| Favicon | 16 × 16 | ✅ **Already verified legible** |
| Wordmark + icon lockup | 38px icon + 20px type | As shipped |

Below ~32px the internal triangular fold begins to merge with the diamond stroke.

### 3.4 Clear space — 📐 PROPOSED, not approved

> **No clear-space rule exists in the codebase or any approved document.** The following is a recommendation only.

📐 **Proposed:** maintain clear space equal to **25% of the mark's rendered width** on all sides, measured from the squircle edge. The current nav lockup respects roughly this (nav bar has ~20px vertical padding around a 38px mark ≈ 26%).

### 3.5 Dark-background usage — 📐 PROPOSED, not approved

> **The live site is light-theme only.** No dark-surface logo treatment has been approved.

The artwork's indigo plate carries sufficient contrast against `#07090D`/`#0E0E11` **only where the white diamond stroke is the focal element**. 📐 **Proposed:** on dark surfaces, always use the full squircle plate at full opacity — never key out or recolour the gradient, and never use a bare white-outline variant, which does not exist and would need to be drawn (which rule 1 forbids).

The OG image is the one dark-surface context that exists today, and it uses the plate on a **white rounded container** — a safe precedent.

---

## 4. COLOUR SYSTEM

### 4.1 Approved brand palette — ✅ verified rendered

![TESRACT colour palette — brand, surface, semantic and state colours with hex values](docs-assets/palette-swatches.png)

*Caption: the full rendered palette. Brand row — `#00A3FF`, `#0055AA`, `#003E80`. Surface row — `#07090D`, `#F6F6F7`, `#FFFFFF`, `#EAEAEB`. Semantic row — `#967141`, `#10B981`, `#B81D1F`.*

| Swatch reference | Role | HEX | RGB | Token | Rendered elements |
|---|---|---|---|---|---|
| 1st in row 1 | **Primary accent** | `#00A3FF` | `rgb(0, 163, 255)` | `--color-brand-accent` | **53** |
| 2nd in row 1 | **Secondary blue** | `#0055AA` | `rgb(0, 85, 170)` | `--color-brand-deep` | **39** |
| 3rd in row 1 | **Navy** | `#003E80` | `rgb(0, 62, 128)` | `--color-brand-navy` | **4** |

Defined in `src/app/globals.css` under the comment `/* TESRACT Brand Palette */`.

> **Note on swatches.** GitHub sanitises inline CSS, so colour blocks cannot be built with HTML `style` attributes. The board above is a **committed PNG generated from the exact HEX values** (`docs-assets/palette-swatches.png`), so it renders identically everywhere and needs no external service. The **HEX values in the tables remain the authoritative reference.**

```text
#00A3FF  ████  Primary accent   rgb(0, 163, 255)    Electric blue — CTAs, links, focus rings
#0055AA  ████  Secondary blue   rgb(0, 85, 170)     Deep blue — primary buttons, brand text
#003E80  ████  Navy             rgb(0, 62, 128)     Hover/pressed depth, rare accents
```

### 4.2 Light-surface tokens — ✅ active

The site is **light-theme only**, hard-locked by `className="light …"` on `<html>`.

| Role | HEX | Verified rendered value |
|---|---|---|
| Page canvas | `#F6F6F7` | ✅ `rgb(246, 246, 247)` |
| Surface default | `#FFFFFF` | ✅ `rgb(255, 255, 255)` |
| Surface raised | `#FFFFFF` | ✅ |
| Surface sunken | `#EAEAEB` | ✅ |
| Outline default | `#EAEAEB` | ✅ `rgb(234, 234, 235)` |
| Outline strong | `#C9CDD4` | ✅ |
| Interactive secondary outline | `#D2D5DB` | ✅ `rgb(210, 213, 219)` |
| Text default | `#0E0E11` | ✅ `rgb(14, 14, 17)` |
| Text subtle | `#4D5562` | ✅ |
| Text ghost | `#6E7684` | ✅ |
| Text brand | `#0055AA` | ✅ |
| Text positive | `#007A45` | ✅ |
| Text negative | `#B81D1F` | ✅ |
| **Text warning (active)** | **`#967141`** | ✅ 4 elements |
| Interactive primary default | `#0055AA` | ✅ |
| Interactive primary hover | `#003E80` | ✅ |
| Interactive primary pressed | `#002D5E` | ✅ |

### 4.3 Dark-surface tokens — 🔴 inactive

| Token | Value in `:root` | Status |
|---|---|---|
| `--text-warning` | **`#FABD6D`** (`globals.css:136`) | 🔴 **Inactive** — overridden by `.light` |
| Dark surface values | Present on `:root` | 🔴 **Inactive** — always overridden |

⚠️ **This distinction matters.** `--text-warning` has **two different values**:

- `:root` (line 136) → `#FABD6D` — a warm amber
- `.light` (line 178) → `#967141` — a muted bronze

Because the site is light-locked, **`#967141` is the only value that ever renders.** The amber value is dormant code. Any future dark theme would surface the **prohibited amber** — a latent brand conflict worth noting before dark mode is attempted.

### 4.4 Prohibited colours — ✅ audit clean

| Family | Active occurrences | Status |
|---|---|---|
| `#F59E0B` amber | **0** | ✅ Removed |
| Orange | 0 | ✅ |
| Coral | 0 | ✅ |
| Pink | 0 | ✅ |
| Peach | 0 | ✅ |
| Magenta | 0 | ✅ |
| Gold | 0 | ✅ |

**History:** `#F59E0B` previously appeared at two sites in `AntiFraudTrustSection.tsx` (lines 545 and 574) as a sub-90 score indicator. It was replaced with `#967141`, the light-theme `--text-warning` token value, deliberately preserving the below-threshold vs. success distinction rather than flattening it to neutral.

**The below-threshold signal is conveyed by two channels** — the bronze hue *and* the numeric score (“84%” against “98 / 97 / 96%”). This means the meaning survives for colour-blind users and in greyscale. Score bars at or above 90 remain `#10B981` green.

### 4.5 Two-button treatment — ✅ both approved

| Context | Resting fill | Radius | Size |
|---|---|---|---|
| Nav **Book a call** | `#00A3FF` | 12px | 14px / 500, height 36 |
| Hero **Launch a campaign** | `#0055AA` | 16px | 16px / 500, height 48, padding 12×24 |
| Outline **Contact us** | `#FFFFFF` on `#D2D5DB` border | 16px | 16px |

Both accent treatments coexist by design: `#00A3FF` for the persistent nav action, `#0055AA` for the in-page primary CTA.

---

## 5. TYPOGRAPHY

### 5.1 Font availability — verified from the live browser

| Font | Approved role | File present? | Registered in `document.fonts`? | Loaded? | Rendered? |
|---|---|---|---|---|---|
| **Geist** | Interim working font | ✅ via `next/font/google` | ✅ `100 900` | ✅ **`status: loaded`** | ✅ **Exclusively** |
| Geist Mono | Mono | ✅ | ✅ `100 900` | 🟡 `unloaded` | ❌ none |
| DM Mono | Mono | ✅ 400, 500 | ✅ | 🟡 `unloaded` | ❌ none |
| **Mona Sans** | Primary (approved) | ❌ **none** | ❌ **absent** | ❌ | ❌ |
| **Asen Pro** | Secondary (approved) | ❌ **none** | ❌ **absent** | ❌ | ❌ |

### 5.2 Mona Sans and Asen Pro — definitive status

**Both are unavailable and unimplemented.** This is not a nuance; it is a confirmed absence backed by five independent tests.

| Test | Mona Sans | Asen Pro |
|---|---|---|
| Font file anywhere in repository | ❌ none | ❌ none |
| `@font-face` rule in built CSS | ❌ **0** | ❌ **0** |
| Present in `document.fonts` | ❌ absent | ❌ absent |
| Network request issued | ❌ none | ❌ none |
| **Width-canary at 80px** | **1312.00 px** | **1312.00 px** |
| *Baseline — deliberately nonexistent font* | *1312.00 px* | — |
| Geist (control) | **1179.00 px** | — |

*The width-canary renders an identical test string in each candidate stack. A font that does not exist falls back to the same generic, producing **identical** width. Mona Sans and Asen Pro both measure exactly 1312.00 px — indistinguishable from a font name that does not exist. Geist measures 133 px narrower, proving it is genuinely installed.*

**Why they are missing:**

- **Asen Pro** — a paid commercial typeface (Creative Fabrica, by *asenbayu*). No licensed copy exists in the project. It cannot be obtained legitimately from inside this repository.
- **Mona Sans** — open-source under OFL-1.1 at `github/mona-sans`. **Obtainable, but deliberately not added**, because introducing it would silently change the site's rendered typography — itself a design change requiring owner sign-off.

**Decision in force:** keep Geist until licensed files are supplied. **Never invent font files and never silently substitute.**

### 5.3 Font stacks as configured

```css
--font-sans: var(--font-geist), -apple-system, BlinkMacSystemFont, "Segoe UI",
             Roboto, "Helvetica Neue", "Noto Sans", Arial, sans-serif;

--font-mono: var(--font-geist-mono), var(--font-dm-mono), ui-monospace,
             SFMono-Regular, Menlo, Monaco, Consolas, monospace;
```

**Computed on every element category** — H1, H2, paragraphs, buttons, nav, footer — at all three viewports, identical:

```css
Geist, "Geist Fallback", -apple-system, BlinkMacSystemFont, "Segoe UI",
Roboto, "Helvetica Neue", "Noto Sans", Arial, sans-serif
```

Geist is first in the stack **and** is the face that actually paints. There is no fallback degradation in practice.

### 5.4 Type hierarchy — measured

| Level | Desktop 1440 | Tablet 768 | Mobile 390 |
|---|---|---|---|
| **H1** | **68px** / 700 / lh 72.08 / ls −2.38px | **58px** / 700 / lh 61.48 / ls −2.03px | **39.78px** / 700 / lh 43.76 / ls −1.39px |
| **H2** | **48px** / 700 / ls −1.44px | 48px / 700 | **32px** / 700 / ls −0.96px |
| **H3** | 20 / 18 / 16px | same | same |
| **H3 (footer wordmark)** | 36px / 800 / ls −1.26px | 36px / 800 | 28px / 800 / ls −0.98px |
| **Body `<p>`** | 16px / 400 / `#0E0E11` | 16px | 16px |
| **Buttons (nav)** | 14px / 500 | 14px / 500 | 14px / 500 |
| **Buttons (hero)** | 16px / 500 | 16px | 16px |
| **Nav wordmark** | 20px / 800 / ls −0.7px | same | same |

**Weights observed in use:** 400, 500, 600, 700, 800.
**Letter-spacing principle:** display type tightens (−0.03 to −0.035em); micro-labels open (+0.04 to +0.06em).

### 5.5 Type scale tokens

| Token | Size / Line-height | Weight |
|---|---|---|
| `text-heading-h1` | 36 / 48 | 700 |
| `text-heading-h2` | 30 / 42 | 700 |
| `text-heading-h3` | 24 / 36 | 700 |
| `text-heading-h4` | 20 / 28 | 700 |
| `text-heading-h5` | 18 / 26 | 700 |
| `text-heading-h6` | 16 / 24 | 700 |
| `text-copy-body-regular` | 16 / 24 | 400 |
| `text-copy-body-strong` | 16 / 24 | 500 |
| `text-copy-body-sm-regular` | 14 / 20 | 400 |
| `text-copy-body-sm-strong` | 14 / 20 | 500 |
| `text-copy-caption` | 12 / 16 | 400 |
| `text-copy-label` | 12 / 16 | 500 |

⚠️ **Tokens are design intent, not the hero reality.** The rendered H1 is **68px** via responsive utilities, not the 36/48 token. Both statements are true: the tokens exist, and the hero overrides them.

### 5.6 Font adoption procedure — for when files arrive

1. Place licensed `.woff2` files in the repository (e.g. `src/fonts/`).
2. Switch `layout.tsx` to `next/font/local` with `variable: "--font-mona-sans"` / `"--font-asen-pro"`.
3. Repoint `--font-sans` to `var(--font-mona-sans)`.
4. Set `display: "swap"` and verify the fallback metrics still match.
5. Re-run browser verification and update §5.1 from 🔴 to ✅.
6. Only then may any documentation describe the fonts as implemented.

---
---

# PART II — DESIGN SYSTEM

## 6. SPACING SYSTEM

**A custom named scale — it does not follow Tailwind's numeric spacing.**

| Token | Value | Token | Value |
|---|---|---|---|
| `xxs` | 1px | `lg` | **16px** |
| `xs` | 2px | `xl` | **20px** |
| `s` | 4px | `2xl` | 24px |
| `sm` | 6px | `3xl` | 32px |
| **`md`** | **8px** | `4xl` | 40px |
| `mml` | 10px | `5xl` | 48px |
| `ml` | 12px | `6xl` | 56px |
| | | `7xl` | 64px |

⚠️ **These shadow Tailwind's numeric scale and will silently mislead.** `gap-md` = **8px** (not 16px). `gap-lg` = **16px** (not 24px). `px-xl` = **20px**. Anyone extending this project **must** recreate the named scale exactly or spacing will drift.

### Section rhythm

```
px-xl md:px-lg  →  horizontal padding 20px → 16px
py-5xl md:py-7xl →  vertical padding   48px → 64px
```

Linked sections carry `scroll-mt-[96px]` to clear the fixed 72px nav bar plus breathing room.

### Containers

| Container | Max-width |
|---|---|
| Primary content | **1200px** |
| Section text column | 780px |
| Wide text column | 809px |
| FAQ column | 960px |
| Hero sub-copy | 580px |
| Notice modal | 440px |
| Booking modal | 1120 × 760px |

---

## 7. RADIUS SYSTEM

Radius tokens **override Tailwind defaults** — verified in compiled CSS and `globals.css:48`.

| Utility | Value | Tailwind default | Delta |
|---|---|---|---|
| `rounded-xs` | **8px** | 2px | +6 |
| `rounded-sm` | **12px** | 4px | +8 |
| `rounded-md` | **16px** | 6px | +10 |
| `rounded-lg` | **20px** (`--radius-lg: 20px`) | 8px | +12 |
| `rounded-xl` | 12px | 12px | — |
| `rounded-2xl` | 16px | 16px | — |
| `rounded-full` | 9999px | 9999px | — |

⚠️ Note the non-monotonic scale: `sm` 12px is **smaller** than `xs` 8px? No — `xs`=8, `sm`=12, `md`=16, `lg`=20 is monotonic, but `xl`=12 and `2xl`=16 *step back down*. This is intentional (they match Tailwind) but visually surprising. **`rounded-lg` at 20px is larger than `rounded-xl` at 12px.**

**Measured in the live DOM:** cards 16px · nav bar 16px · nav buttons 12px · hero buttons 16px · logo marks 8 / 13 / 18 / 20px.

---

## 8. BORDERS, SHADOWS AND EFFECTS

| Element | Specification | Verified |
|---|---|---|
| **Nav bar** | `rgba(255,255,255,0.8)` + `backdrop-filter: blur(12px)` · border `1px #EAEAEB` · shadow `0 2px 15px rgba(7,9,13,0.12)` | ✅ |
| **Card** | `#FFFFFF` · border `1px #EAEAEB` · shadow `0 4px 12px rgba(7,9,13,0.08)` | ✅ |
| **Buttons (outline)** | border `1px #D2D5DB` → hover `#C9CDD4` | ✅ |
| **Primary CTA** | shadow `0 8px 24px rgba(0,85,170,0.22)` → hover `0 12px 28px rgba(0,163,255,0.28)` | ✅ |
| **Accent button** | shadow `0 1px 2px rgba(0,163,255,0.22)` → hover `0 4px 20px rgba(0,163,255,0.38)` | ✅ |
| **Focus ring** | `2px solid #00A3FF` with `2px` offset | ✅ |
| **Press feedback** | `active:scale-[0.98]` | ✅ |
| **Hover lift** | `hover:-translate-y-0.5` | ✅ |
| **Modal scrim** | `rgba(7,9,13,0.55)` + `backdrop-blur-sm` | ✅ |
| **Inputs** | rest `#FAFAFB` on `#EAEAEB`; focus `#FFFFFF` on `#00A3FF` + `ring rgba(0,163,255,0.15)`; error `#B81D1F` | ✅ |
| **Input height** | **50px**, radius 12px | ✅ |

---

## 9. COMPONENTS

### 9.1 Navigation

![Desktop navigation bar](docs-assets/site-desktop-hero.png)

| Property | Value |
|---|---|
| Position | `fixed inset-x-0 top-0`, `z-index: 40` |
| Surface | Floating pill: `max-width 1200px`, radius **16px**, `rgba(255,255,255,0.8)` + `blur(12px)`, border `#EAEAEB` |
| Height | 72px |
| Left | Logo lockup (38px mark + 10px gap + 20px wordmark) · **Industries** dropdown |
| Right | **For creators** · divider · **Launch a campaign** (outline) · **Book a call** (`#00A3FF`) |
| Mobile | Replaced by a hamburger → full-height panel |

⚠️ **The `<nav>` element is a static wrapper.** The floating pill is a sibling `<div>`. Do not target `nav` for radius or blur.

### 9.2 Buttons

| Variant | Fill | Border | Radius | Type | Height |
|---|---|---|---|---|---|
| Primary | `#0055AA` → hover `#003E80` | none | 16px (hero) / 12px | 16px / 500 | 48 |
| Accent | `#00A3FF` → hover `#008CE0` → active `#0055AA` | none | 12px | 14px / 500 | 36 |
| Outline | `#FFFFFF` | `1px #D2D5DB` | 12–16px | 14–16px / 500 | 36–50 |

All variants share `inline-flex`, `cursor-pointer`, `transition`, focus ring `2px #00A3FF`, `active:scale-[0.98]`.

### 9.3 Cards

`#FFFFFF` surface · `1px #EAEAEB` border · **16px** radius · **20px** padding · shadow `0 4px 12px rgba(7,9,13,0.08)`.

### 9.4 Inputs

Height **50px** · radius **12px** · rest `#FAFAFB` on `#EAEAEB` · focus `#FFFFFF` on `#00A3FF` + `ring rgba(0,163,255,0.15)` · error `#B81D1F` · labels `sr-only` with `aria-invalid` on failure. **Verified:** submitting the empty booking form marks **5 fields** `aria-invalid` with messages.

### 9.5 Sidebar

🔴 **Does not exist** in the shipped website. No `<aside>`, no nav rail. The only sidebar-like surface is the *simulated* dashboard mockup inside the product preview — it is decorative imagery, not a real navigation element.

---

## 10. ICONOGRAPHY

| Property | Value |
|---|---|
| Library | `lucide-react` **^0.511.0** |
| Style | Outline / stroke |
| Default stroke width | 1.5 |
| Dominant size | **16px** |
| Rendered on homepage | **84** lucide SVGs (of 133 total `<svg>`) |
| Distinct icons in use | ~30 |
| Icon well | `size-8 rounded-xs bg-interface-surface-raised text-text-brand` |
| Decorative convention | `aria-hidden="true"` — **255** such elements |

**Social marks** are custom components in `SocialIcons.tsx`: TikTok, Instagram, X, Discord — rendered at 16×16 with `aria-label` on the button.

**Brand icon:** the only non-lucide brand glyph is the TESRACT mark itself, which is a raster PNG, not a vector icon.

---

## 11. IMAGE AND VIDEO TREATMENT

### 11.1 Images

| Property | Value |
|---|---|
| Count on homepage | **117** `<img>` elements |
| Broken | ✅ **0** |
| Missing `alt` attribute | ✅ **0** |
| Decorative (`alt=""`) | **110** — correctly paired with `aria-hidden` |
| With meaningful alt | 7 |
| Optimisation | 🔴 **Disabled** — `images.unoptimized = true` |
| Format | Predominantly `.jpg` (53 of 85 public assets) |
| Treatment | Rounded corners via CSS; `object-cover` for stills inside phone frames |

**Rationale for unoptimised images:** the app is a fully static export with no server runtime, so `next/image` optimisation would have no effect. Plain `<img>` is deliberate; the resulting 20 ESLint warnings are architectural, not defects.

### 11.2 Video

| Property | Value |
|---|---|
| Count | **39** `<video>` elements |
| Source files | 9 `.mp4` |
| Concurrently playing | 13–17 on desktop, 15 tablet, 17 mobile |
| Attributes | `loop` ✅ · `muted` ✅ · `playsInline` ✅ · `poster` ✅ on every element |
| Failed requests | ✅ **0** |

**Treatment:** vertical 9:16 reels presented as floating cards inside phone-shaped frames with rounded corners and drop shadows, reinforcing the short-form clipping context. Videos autoplay muted on loop as ambient motion.

⚠️ Videos continue to play under `prefers-reduced-motion: reduce`. This is arguably correct — video is content, not decorative motion — but it is a deliberate omission worth recording rather than a bug.

---

## 12. ANIMATION AND MOTION

### 12.1 Keyframes — 13 defined in `globals.css`

| Keyframe | Duration | Purpose |
|---|---|---|
| `hero-enter` | 620ms | Staggered entrance of hero elements |
| `modal-pop` | 280ms | Modal open |
| `modal-close` | — | Modal close |
| `float-gentle` | 5.5s | Floating reel cards |
| `ambient-breathe` | 9s | Ambient background pulse |
| `marquee-scroll` | 26s | Horizontal marquee |
| `hub-ripple-wave` | 2.6s | Ripple from the hero hub |
| `trust-progress` | 7s | Anti-fraud carousel progress bar |
| `chart-draw` | — | Line chart stroke reveal |
| `chart-clip-reveal` | — | Area fill clip reveal |
| `chart-dot-pop` | — | Data point appearance |
| `dash-bar-fill` | — | Dashboard bar growth |
| `dash-row-enter` | — | Dashboard row stagger |

**Primary easing:** `cubic-bezier(0.22, 1, 0.36, 1)` — a decisive decelerate.

**Observed running live:** 24–29 concurrent animations per viewport.

### 12.2 Motion principles — derived from the implementation

1. **Entrance is staggered, never simultaneous.** Hero elements use incremental `animationDelay` (280ms, 320ms …).
2. **Ambient motion is slow and low-amplitude.** 5.5–9s cycles; nothing jitters.
3. **Performance is engineered, not incidental.** The connector-trail animation mutates DOM directly inside `requestAnimationFrame` to avoid React re-renders at 60fps.
4. **Interaction feedback is rapid and subtle.** 150–200ms transitions, `scale-[0.98]` on press, `-translate-y-0.5` on hover.
5. **Reduced motion is respected by default.** A global block disables 15 animation classes.

### 12.3 `prefers-reduced-motion` — 🟡 largely honoured

Disabling block at `globals.css:360` covers: `animate-marquee`, `animate-ambient-breathe`, `animate-float-gentle`, `animate-modal-pop`, `animate-modal-close`, `animate-trust-progress`, `animate-chart-draw`, `animate-chart-clip-reveal`, `animate-chart-dot-pop`, `animate-dash-row-enter`, `animate-dash-bar-fill`, `animate-hero-enter`, `animate-hub-ripple`, `dash-screen-active`, `dash-screen-inactive`.

**Verified under reduced motion:** animation count drops **29 → 7**, the typewriter stops cycling, the carousel stops auto-advancing, charts render in final state.

⚠️ **Residual:** 7 `animate-pulse` dots still animate (`.animate-pulse` is not in the disable list). Two are guarded with `motion-safe:`, the remainder in `DashboardPreview.tsx` and `BookCallModal.tsx` are not.

---

## 13. BRAND VOICE AND CONTENT TONE

> Derived entirely from the copy already shipped on the site. This is **observation**, not invention.

### 13.1 Voice characteristics

| Trait | Evidence from the live copy |
|---|---|
| **Direct and declarative** | “Every view is checked. Only real ones get paid.” — short sentences, full stops, no hedging |
| **Outcome-first** | Headline leads with the benefit: “Thousands of creators, posting your music.” |
| **Concrete over abstract** | Specific numbers everywhere: `165B+ views`, `21.6M`, `42 checked, 41 of 42 posts clean` |
| **Anti-fraud centred** | The product's core differentiator is verification, expressed as “Only pay for verified views” |
| **Confident, not boastful** | No superlatives like “world's best”; claims are numeric and checkable |
| **Plain English** | “How do you prevent bots and fake views?” — questions phrased as a customer would ask |

### 13.2 Structural conventions

- **Headlines** are sentence-case or title-case, end in a full stop when they are two-sentence statements (“Every view is checked. Only real ones get paid.”)
- **H2s** pose or answer a question: “How it works”, “What creators are saying”, “Questions before you launch?”
- **Body copy** runs 1–2 sentences; 14–16px; `#4D5562` or `#0E0E11`
- **Numbers** always carry units and use `+` for scale claims (`165B+`, `460K+`)
- **Eyebrow labels** are uppercase and tracked: `RECENT POSTS`, `REAL VIEWS`, `TRACK RECORD`

### 13.3 Honesty conventions — an important brand behaviour

The site is unusually careful about not passing mockups off as real results, and this is a brand asset worth preserving:

- The booking modal states plainly: **“Demo Preview · Calendar Coming Soon”** — *“No real appointment was scheduled and no data was sent to a server.”*
- The dashboard mockup carries a **`Demo preview mode`** sidebar label
- The reviews section is prefixed **“Reference creator feedback showcase from across the network.”**
- Out-of-scope links open a modal saying the destination is outside Phase 1/Phase 2 scope rather than pretending to navigate

✅ **Rule to preserve:** never present illustrative figures as real TESRACT results. All dashboard, carousel and hero-card numbers are demonstration content.

⚠️ **Gap worth noting:** the hero reel cards display `870K views`, `$450 earned`, `1.2M views` **without a visible demo label**. They are driven by an internal `demoMetric` prop, so the intent is honest, but a visitor sees unqualified figures. This is the one place the honesty convention is not surfaced to the viewer.

### 13.4 Terminology

| Term | Usage |
|---|---|
| **Clipping** / **clips** | The core product unit — short-form video edits of brand content |
| **Creators** | The supply side (never “clippers” in user-facing UI) |
| **Brands** | The demand side |
| **Verified views** | The billing unit — the central concept |
| **Track record** | A creator's history of clean posts |
| **Campaign** | A budget + brief + rate per verified view |

---

## 14. BRAND USAGE — CORRECT AND INCORRECT

### ✅ Correct

| Practice | Reason |
|---|---|
| Write `TESRACT` in all caps, always | The brand is a 7-letter all-caps mark |
| Preserve the logo exactly as supplied | Rule 1 — no redraw, recolour, distort |
| Apply a CSS radius to `tesract-logo.png` | The 635² asset has hard square corners |
| Use the baked-radius 2048² asset at small sizes | Pre-rounded silhouette reads correctly |
| Use the live HTML wordmark | Crisp, selectable, accessible |
| Keep icon at 1:1 | Both assets are square |
| Pair the icon with `alt=""` + `aria-hidden` when decorative | Accessibility |
| Use `#967141` for below-threshold, `#10B981` for healthy | Preserves the semantic distinction |
| Label mockups as demos | Honesty convention (§13.3) |

### ❌ Incorrect

| Practice | Why it is wrong |
|---|---|
| Writing `TESSARACT`, `Tesract` or `tesract` in UI | Wrong brand spelling |
| Recolouring the logo to match `#00A3FF` | Violates approved rule 1; the artwork has its own gradient |
| Cropping the logo to a non-square ratio | Breaks 1:1 |
| Showing `tesract-logo.png` with square corners | Reads as a rectangle, not a badge |
| Using `tesract-wordmark.svg` as a production wordmark | Depends on a locally-installed font; fill is hard-coded black |
| Introducing orange / coral / pink / peach / magenta / gold | Prohibited colour families |
| Using `#F59E0B` for warnings | Was prohibited; replaced by `#967141` |
| Presenting dashboard or hero numbers as real results | Violates the honesty convention |
| Reintroducing a Music page | Rejected and rolled back — needs a new decision |
| Claiming Mona Sans or Asen Pro are implemented | They are absent (§5.2) |

---
---

# PART III — PROJECT

## 15. EXECUTIVE SUMMARY

TESRACT is a **clipping-campaign platform**. The thesis, stated on the page: brands launch campaigns, thousands of creators post clips, every view is verified, and the brand **only pays for verified views**.

What exists today is a **single-page public marketing site** with a working contact/booking modal and interactive product mockups. It is a **presentation layer only** — there is no backend, no authentication, no database, no payment processing, and no campaign-creation flow. Every product visual is a **simulated mockup**.

**Labelling of mockups is partial and should not be overstated.** The dashboard carries a `Demo preview mode` sidebar label; the booking modal carries an unambiguous “Demo Preview · Calendar Coming Soon” banner; the reviews section is prefixed “Reference creator feedback showcase…”. The **hero reel cards do not** visibly carry a demo label — their metrics exist only as internal `demoMetric` props.

| Dimension | State |
|---|---|
| Pages | **1** — `/`, plus a generated `/_not-found` |
| Backend / API | 🔴 **None** — fully static export |
| Authentication | 🔴 **None** |
| Data persistence | 🔴 **None** — browser `sessionStorage` for one modal draft |
| Form submission | 🔴 **None** — the booking modal is an explicit demo |
| Real navigation | 🔴 **None** — one anchor (`#top`); everything else opens a modal |
| Responsive | ✅ Verified at 1440 / 768 / 390, no overflow |
| Console errors | ✅ **0** across all viewports |
| Broken images / failed requests | ✅ 0 of 117 · 0 failed |
| Motion | ✅ 13 keyframes; reduced motion largely honoured |
| Brand fonts | 🟡 Geist in use; Mona Sans and Asen Pro **absent** |

**One-line summary:** a polished, fully responsive static marketing page whose every call-to-action resolves to a modal — because the product it advertises does not yet exist.

---

## 16. REPOSITORY STRUCTURE

```
tesseract1/                              ← Git repository root
├── TESRACT_PROJECT_MASTER.md            ← this document (the only project MD)
├── docs-assets/                         ← screenshots embedded in this document
│   ├── site-desktop-hero.png
│   ├── site-section-*.png  (6)
│   ├── site-footer.png
│   ├── site-booking-modal.png
│   ├── site-mobile-hero.png
│   └── site-mobile-menu.png
└── tesseract-main/                       ← monorepo container
    ├── AGENTS.md                         ← Next.js-generated agent rules (NOT documentation; retained)
    ├── .github/workflows/
    │   └── ci-public-view.yml            ← CI definition — ⚠️ never triggers (§24)
    ├── .gitignore
    ├── PHASE-01/                         ← THE APPLICATION (only code in the repo)
    │   ├── src/
    │   │   ├── app/
    │   │   │   ├── layout.tsx            ← root layout, fonts, metadata
    │   │   │   ├── page.tsx              ← the entire homepage
    │   │   │   ├── globals.css           ← tokens + keyframes (386 lines)
    │   │   │   ├── favicon.ico    (16/32/48/64)
    │   │   │   ├── icon.png       (512²)
    │   │   │   └── apple-icon.png (180²)
    │   │   └── components/landing/       ← 15 components
    │   ├── public/landing/               ← 85 assets (53 jpg, 9 mp4, 13 png, 10 svg)
    │   ├── .env.example
    │   ├── next.config.ts
    │   ├── tsconfig.json
    │   ├── eslint.config.mjs
    │   └── package.json
    ├── PHASE-02/                         ← empty; not started
    └── TESSERACT/
        ├── local-fonts/                  ← Geist / Geist Mono / DM Mono + mock harness
        └── preview-screenshots/          ← gitignored QA captures
```

**Phase governance.** Numbered phases with a lock policy. PHASE-01 (this site) is released and frozen (tag `public-website-v1-locked`). PHASE-02 onward — Brand Dashboard, Creator Dashboard, Auth, Campaigns API, Verification, Payments, Admin, Integrations — are **not started** and contain no code.

---

## 17. TECHNOLOGY STACK

| Layer | Technology | Version | Notes |
|---|---|---|---|
| Framework | Next.js | 16.x (`^16.0.0` → 16.5.0) | App Router |
| UI | React | `^19.1.0` | Server + client components |
| Styling | Tailwind CSS | `^4.1.0` | v4 CSS-first `@theme` |
| Icons | lucide-react | `^0.511.0` | 84 SVGs on the homepage |
| Language | TypeScript | `^5.8.0` | `strict: true` |
| Lint | ESLint 9 + eslint-config-next | `^9.39.5` / `^16.5.0` | Flat config |
| Fonts | `next/font/google` | — | Geist, Geist Mono, DM Mono |

**Configuration:**

- `next.config.ts` → `images.unoptimized = true` (all images raw)
- `tsconfig.json` → `@/*` → `./src/*`; excludes `node_modules`, `TESSERACT`
- Fully static: every route prerenders; no API routes, no middleware, no server logic

---

## 18. ROUTES AND PAGE STRUCTURE

| Route | Status | Notes |
|---|---|---|
| `/` | ✅ **200** | The entire website — 300,722 B of HTML |
| `/_not-found` | ✅ **404** | Auto-generated |
| `/icon.png` | ✅ **200** | Generated static route |
| `/apple-icon.png` | ✅ **200** | Generated static route |
| `/favicon.ico` | ✅ **200** | Static asset |
| `/music` | ✅ **404** | **Not built** — rejected and rolled back |
| `/discover` | ✅ **404** | **Not built** — referenced as Phase 2 |
| anything else | ✅ **404** | No catch-all |

**There is exactly one page.** Privacy Policy, Careers, Blog, Help Centre, Creator Terms and Discover are **not routes** — those words are buttons that open scope-notice modals (§20).

### Page anatomy — 6 sections + footer

| # | Section | Height (1440) | Heading |
|---|---|---|---|
| 1 | Hero (`id="top"`) | 888px | `<h1>` “Thousands of creators, posting your **[word]**.” |
| 2 | How it works | 735px | “How it works” |
| 3 | Anti-fraud / trust | **1658px** | “Every view is checked. Only real ones get paid.” |
| 4 | Dashboard preview | 1131px | “Launch and manage your campaigns” |
| 5 | Reviews | 583px | “What creators are saying” |
| 6 | FAQ | 1168px | “Questions before you launch?” |
| — | Footer | — | Logo + 4 columns + social + copyright |

**Page totals:** desktop 7,044px · tablet 7,216px · mobile 8,534px.

---

## 19. COMPONENTS AND RESPONSIBILITIES

15 components in `src/components/landing/`.

| Component | Responsibility | Verified |
|---|---|---|
| `LandingNav.tsx` | Floating nav, industries dropdown, mobile menu, logo lockup | ✅ menu + dropdown work; ⚠️ one inert button |
| `HeroSection.tsx` | `<h1>`, typewriter, CTAs, reel-card network, connector trails | ✅ typewriter cycles 5 words |
| `HowItWorksSection.tsx` | 3 cards with live mockups (editable rate/budget inputs) | ✅ inputs accept typing |
| `AntiFraudSection.tsx` | Submitted → Checked → Decided pipeline | ✅ animated |
| `AntiFraudTrustSection.tsx` | Trust carousel (3 steps), track-record panels, score bars | 🟡 carousel step/panel mismatch |
| `DashboardPreview.tsx` | Simulated product dashboard with tabbed views | ✅ tabs switch |
| `ReviewsSection.tsx` | 4 review cards + expand toggle | 🟡 toggle reveals nothing |
| `FaqSection.tsx` | Brands/Creators tabs + 10-question accordion | ✅ |
| `Footer.tsx` | Brand lockup, 4 link columns, social, copyright | ✅ |
| `LandingModals.tsx` | Modal orchestrator: `contact` \| `notice` | ✅ |
| `BookCallModal.tsx` | 2-step booking form, validation, `sessionStorage` draft | ✅ |
| `TesractLogo.tsx` | `TesractIcon` + `TesractWordmark` | ✅ |
| `MotionPrimitives.tsx` | `ScrollReveal`, `AnimatedCounter`, reduced-motion hook | ✅ |
| `SocialIcons.tsx` | TikTok / Instagram / X / Discord marks | ✅ |
| `globals.css` | 386 lines of tokens, keyframes, reduced-motion block | ✅ |

### Modal type system

```ts
type ActiveModalType =
  | null
  | { type: "contact"; initialTab?: "form" | "call" }
  | { type: "notice"; title: string; message: string; badge?: string };
```

Two surfaces only: a **contact** modal (the booking form) and a **notice** modal (scope/coming-soon explanations).

---

## 20. INTERACTION MATRIX

| Feature | Trigger | Verified behaviour | Status |
|---|---|---|---|
| Booking modal | `Book a call` (nav, mobile, footer Support) | Opens dialog, locks scroll | ✅ |
| └ Step 1 fields | — | `fullName`, `email`, `phone`, `company`, `website` + country (`IN +91` default) | ✅ |
| └ Empty validation | Submit empty | **5** fields `aria-invalid` with messages | ✅ |
| └ Step 2 | Valid submit | Preserved details, `+91 5551234567` normalised, 4 demo slots, `Back` / `Close Demo Preview` | ✅ |
| └ Honest label | Step 2 | “Demo Preview · Calendar Coming Soon … no data was sent to a server” | ✅ |
| └ Draft persistence | Close & reopen | `sessionStorage` key `tesseract_book_call_draft_v1` | ✅ |
| └ Dismissal | Esc / backdrop / X | All close; scroll restored | ✅ |
| Contact form | `Contact us` (hero, footer) | Same modal, **form** tab | ✅ |
| Coming Soon notice | Hero `Launch a campaign` | Badge “Coming Soon” | ✅ |
| Industries dropdown | `Industries` | 300px menu, 5 items, `aria-expanded="true"` | ✅ |
| Industry select | Any item | `TESRACT for {label}` notice | ✅ |
| /discover notice | `For creators`, footer `Browse campaigns` | Badge “Phase 2 Route (/discover)” | ✅ |
| Scope notice | Any footer column link | Badge “Public View Scope” | ✅ |
| Mobile menu | Hamburger ≤767px | Full panel, `aria-expanded="true"`, scroll locked | ✅ |
| FAQ accordion | Any question | `aria-expanded` toggles | ✅ |
| FAQ tabs | Brands / Creators | Switches question set | ✅ |
| Dashboard tabs | Launch/Track/Verify, Dashboard/Campaigns/Analytics | View switches, selected state updates | ✅ |
| Anti-fraud carousel | Prev/Next, auto-advance | 7s timer, arrows work | 🟡 |
| Reviews toggle | `See more reviews` | Label → `Show less` | 🟡 no new content |
| Budget/rate inputs | Typing | Editable | ✅ |
| Video | 39 elements | Autoplay muted loop, 13–17 concurrent | ✅ |
| **Nav `Launch a campaign`** | Nav bar, mobile menu | ⚠️ **Nothing happens — no handler** | ⚠️ **Defect** |

### ⚠️ Defect: nav “Launch a campaign” is inert

`LandingNav.tsx:203–208` (desktop) and `:326–332` (mobile) have **no `onClick`**. The adjacent `Book a call` wires `handleBookCall`; this button wires nothing. Clicking produces no modal, no navigation, no scroll, no state change — while the **identically labelled hero button works** (opens the Coming Soon notice).

**This is the clearest functional defect in the site:** a primary conversion button is dead and visually indistinguishable from the working one. Fix: wire it to the same “Coming Soon” notice handler.

### ⚠️ Only one real link exists

Exactly **one `href` in the entire document**: `#top` (used twice, on the desktop and mobile logo). Every other navigational element is a `<button>` with no `href`.

This is a **deliberate Phase-1 scope decision** — the notice modals state it explicitly — and it is better than shipping `href="#"` dead links. But it means:

- **There is no crawlable internal link graph.** SEO value must come from the single page.
- A reader seeking a Privacy Policy gets a modal saying it is out of scope.
- Screen-reader users expecting navigation get dialogs.

---

## 21. RESPONSIVE BEHAVIOUR

![Mobile layout at 390px](docs-assets/site-mobile-hero.png)

*Caption: mobile hero at 390×844 — stacked headline at 39.78px, full-width CTAs, and a reduced 4-card reel network.*

| Metric | Desktop 1440×900 | Tablet 768×1024 | Mobile 390×844 |
|---|---|---|---|
| HTTP / bytes | 200 / 300,722 | 200 | 200 |
| Document height | 7,044 px | 7,216 px | 8,534 px |
| **Horizontal overflow** | ✅ **none** | ✅ **none** | ✅ **none** |
| Console errors | ✅ 0 | ✅ 0 | ✅ 0 |
| Failed requests | ✅ 0 | ✅ 0 | ✅ 0 |
| Images / broken | 117 / **0** | 117 / **0** | 117 / **0** |
| Videos playing | 13–17 | 15 | 17 |
| Sections | 6 | 6 | 6 |
| `<h1>` | 68px | 58px | 39.78px |
| `<h2>` | 48px | 48px | 32px |
| Nav pattern | Floating bar | Floating bar | Hamburger panel |
| Hero reel cards | 8 | 8 | 4 |
| Lucide SVGs | 84 | 84 | 84 |

**Breakpoints** — Tailwind defaults, no overrides: `sm` 640 · **`md` 768 (primary pivot)** · `lg` 1024 · `xl` 1280 · `2xl` 1536.

**Usage distribution:** `md:` 136 · `lg:` 25 · `sm:` 10 · `xl:` 1 · `2xl:` 0 — the design is overwhelmingly driven by the `md` pivot.

### Note on full-page screenshots

`fullPage: true` captures of this site show **large blank regions**. This is a **capture artefact, not a bug** — scroll-reveal animations leave off-screen content at `opacity: 0`, and a synthetic full-page capture does not trigger the scroll observer as real scrolling does. Verified working by scrolling to each section and screenshotting the viewport. **Do not judge whether content exists from a full-page capture.**

---

## 22. ACCESSIBILITY

| Check | Result |
|---|---|
| `lang` attribute | ✅ `en` |
| Landmarks | ✅ 1 `<main>`, 1 `<footer>`, 4 `<header>`, 3 `<nav>` |
| `<h1>` count | ✅ **exactly 1** |
| Heading order | ✅ H1 → H2 ×5 → H3 ×12, no skips |
| Buttons without accessible name | ✅ **0** |
| `aria-expanded` | ✅ 12 elements |
| `aria-hidden` | ✅ 255 elements |
| Decorative images | ✅ `alt=""` on 110 |
| Focus ring | ✅ `2px #00A3FF`, 2px offset |
| Modal semantics | ✅ `role="dialog"`, `aria-modal`, `aria-labelledby` |
| Keyboard dismissal | ✅ `Escape` |
| Scroll lock | ✅ while modal open |
| Form validation | ✅ `aria-invalid` on 5 fields |
| Reduced motion | 🟡 15 classes disabled; 7 pulses + video remain |

### Gaps

⚠️ **Focus is not trapped in modals.** After opening, `document.activeElement` was observed as `H1`/`BODY` rather than the first field, and Tab was not confirmed to cycle within the dialog. **Focus trapping and initial focus placement should be added.**

⚠️ **Multiple `<header>` and `<nav>` elements** are unlabelled, creating screen-reader landmark noise. Consider `aria-label` on each.

⚠️ **No skip-to-content link**, despite a long scrollable page and 255 `aria-hidden` elements.

---

## 23. SEO AND SOCIAL METADATA

### Icons — ✅ complete

```html
<link rel="icon" href="/favicon.ico?..." type="image/x-icon" sizes="16x16"/>
<link rel="icon" href="/icon.png?..." type="image/png" sizes="512x512"/>
<link rel="apple-touch-icon" href="/apple-icon.png?..." type="image/png" sizes="180x180"/>
```

All three URLs return **200**. Visuals in §2.5–2.7.

### Open Graph + Twitter — ✅ complete

**9 `og:` + 4 `twitter:` tags** verified in rendered HTML:

| Tag | Value |
|---|---|
| `og:type` | `website` |
| `og:title` | `TESRACT \| Clipping Campaign Platform` |
| `og:description` | *“Launch clipping, music and UGC campaigns. Track every post. Only pay for verified views. All in one place.”* |
| `og:site_name` | `TESRACT` |
| `og:image` | `{metadataBase}/landing/og-tesract.png` |
| `og:image:type` | `image/png` |
| `og:image:width` / `:height` | `1200` / `630` |
| `og:image:alt` | `TESRACT — Clipping Campaign Platform` |
| `twitter:card` | `summary_large_image` |
| `twitter:title` / `:description` / `:image` | mirrors OG |

Visual in §2.8.

### `metadataBase` — ✅ configured, 🟡 production pending

```ts
const siteOrigin = process.env.NEXT_PUBLIC_APP_URL || "http://localhost:3000";
metadataBase: new URL(siteOrigin),
```

| Environment | Origin |
|---|---|
| Local / preview | `http://localhost:3000` |
| Production | 🔴 **PENDING** — no domain configured |

⚠️ **Release blocker.** Social crawlers require **absolute** image URLs. Until `NEXT_PUBLIC_APP_URL` is set, deployed pages emit a localhost `og:image` and show **no social image**. One environment variable; no code change.

### Missing SEO surface

🔴 **Absent:** canonical URL, `robots` directives, `sitemap.xml`, `robots.txt`, JSON-LD structured data, PWA manifest.

---

## 24. BUILD AND QA RESULTS

Re-run at commit `58e5f0f`.

| Gate | Command | Result |
|---|---|---|
| TypeScript | `npx tsc --noEmit` | ✅ **PASS** (`exit 0`, 0 errors, `strict: true`) |
| ESLint | `npm run lint` | ✅ **PASS** — 0 errors, 20 warnings |
| Production build | `next build --webpack` | ✅ **PASS** — 6/6 static pages |
| Console errors | 3 viewports | ✅ **0** |
| Failed requests | 3 viewports | ✅ **0** |
| Broken images | 3 viewports | ✅ **0 / 117** |

**Build output:**

```
┌ ○ /
├ ○ /_not-found
├ ○ /apple-icon.png
└ ○ /icon.png
```

**The 20 ESLint warnings** are all `@next/next/no-img-element`. Expected and non-blocking: `images.unoptimized = true` is deliberate, so `next/image` would add complexity with no optimisation benefit.

⚠️ **CI never runs.** `.github/workflows/ci-public-view.yml` declares `paths: PHASE-01/**` and `working-directory: PHASE-01`, but the app lives at `tesseract-main/PHASE-01/**` and Actions evaluates from the repository root. It also triggers only on `release/public-view-v1`, a branch that does not exist. **No automated gate has ever run** — every result above is from local manual execution.

---

## 25. GIT HISTORY AND RELEASE STATE

| Item | Value |
|---|---|
| Branch | `arena/b78b5e21-tesseract1` |
| HEAD | `58e5f0f` |
| Tags | `public-website-v1-locked` |
| `main` | `f18a936d88389f6a7de3e102c7f014423614c1e6` |

| Commit | Message | Significance |
|---|---|---|
| `58e5f0f` | feat(brand): complete TESRACT favicon and social metadata | Favicon, icons, OG image, metadata block, amber→bronze |
| `29e3399` | docs: correct repository status in verification report | Superseded — docs removed |
| `291c506` | docs: remove outdated TESSARACT brand identity document | Stale doc deleted |
| `a5b7196` | docs: add approved TESRACT brand identity and report | Superseded — removed |
| `d5b7752` | Add complete brand identity documentation | Baseline for brand work |
| `acb57f3` | Release: TESSARACT Public Website v1 — Final Approved Version | **The site release** |
| `38e3612` | Upload complete TESSARACT project | Initial import |

**Governance:** `PLAN → IMPLEMENT → TEST → SECURITY REVIEW → QA REPORT → OWNER REVIEW → APPROVAL → VERSION TAG → LOCK`.

**PHASE-01 is released and locked.** Changes to `src/`, `public/` and build configs require explicit owner authorisation. Work happens on `arena/*` branches; merging to `main` is owner-only.

**Music feature:** previously built, **rejected and fully rolled back**. No trace remains — `/music` returns 404, no component references it, no orphaned assets. Do not reintroduce without a new explicit decision.

---

## 26. IMPLEMENTATION STATUS REGISTER

### ✅ Implemented and verified

Single-page site · `TESRACT` spelling (0 errors) · logo artwork + 5 placements · three brand blues (53/39/4 elements) · light palette · type hierarchy · Geist typography · favicon + 512 icon + 180 apple icon (3× 200) · OG + Twitter (9+4 tags) · 1200×630 OG image served · `metadataBase` with localhost fallback · booking modal full 2-step flow · empty-form validation (5 fields) · industries dropdown (5 items) · mobile menu · FAQ accordion (10 questions) · FAQ audience tabs · dashboard tabs (6) · notice modals (4 variants) · hero typewriter (5 words) · 39 videos playing · 13 keyframes · 3-viewport responsive with 0 overflow · accessibility baseline (1 H1, 0 unlabelled buttons, focus rings, dialog roles).

### 🟡 Partial

Anti-fraud carousel (3 steps / 2 panels) · reviews “See more” (label only) · reduced-motion coverage (7 pulses + video) · dashboard filter chips (presentational) · modal focus management (not trapped) · `metadataBase` (works locally, prod unset).

### 🔴 Not implemented

**Mona Sans** · **Asen Pro** · backend/API · authentication · database · payments · campaign creation · real booking/calendar · `/discover` · `/music` · legal pages · company pages · real internal navigation · `robots.txt` · `sitemap.xml` · JSON-LD · canonical tag · PWA manifest · working CI · PHASE-02+ (no code).

### ⚠️ Known defects

| # | Issue | Severity |
|---|---|---|
| 1 | **Nav “Launch a campaign” inert** — no `onClick` | **High** |
| 2 | **`NEXT_PUBLIC_APP_URL` unset** — no social image in prod | **High (release blocker)** |
| 3 | **CI never triggers** — wrong paths/branch | Medium |
| 4 | Carousel 3 steps vs 2 panels | Medium |
| 5 | Reviews “See more” reveals nothing | Medium |
| 6 | Modal focus not trapped | Medium |
| 7 | 7 pulses ignore reduced motion | Low |
| 8 | No skip-to-content link | Low |
| 9 | 4 headers / 3 navs unlabelled | Low |
| 10 | Mona Sans / Asen Pro absent | Medium |
| 11 | Footer/nav “links” are buttons | Low (by design) |
| 12 | Full-page screenshots show blanks | Low (artefact) |
| 13 | Hero reel metrics lack visible demo label | Low |

---

## 27. KNOWN ISSUES AND PENDING WORK

### Priority 1 — before public launch

1. **Wire the nav “Launch a campaign” button** to the Coming Soon notice. Two lines; removes the most visible defect.
2. **Set `NEXT_PUBLIC_APP_URL`** to the live domain. Without it, social sharing is broken in production.

### Priority 2 — should fix

3. **Reconcile the carousel** — add the missing third panel or reduce `TRUST_STEPS` to 2.
4. **Make “See more reviews” reveal content**, or remove the button.
5. **Add modal focus trapping** and initial focus placement.
6. **Repair CI** — `paths: tesseract-main/PHASE-01/**`, correct `working-directory`, valid branch trigger.
7. **Add a visible demo label to hero reel metrics**, or remove the figures.

### Priority 3 — brand completion, blocked externally

8. **Mona Sans** — needs licensed `.woff2`, then `next/font/local` + repoint `--font-sans`. OFL-1.1 and obtainable, but deferred because adopting it changes rendered typography (a design change needing sign-off).
9. **Asen Pro** — needs the owner's licensed files. Commercial; not obtainable from inside this project.

### Priority 4 — enhancements

10. Skip link; `aria-label` on landmarks; add `animate-pulse` to the reduced-motion list; consider gating video autoplay.
11. `robots.txt`, `sitemap.xml`, canonical, JSON-LD.
12. Real pages for legal and company links.

### Out of scope / rejected

- **Music page** — rejected, rolled back. Do not reintroduce.
- **Homepage redesign** — the public site is frozen.
- **PHASE-02+** — not started; each needs a new phase authorisation.

---

## 28. DEVELOPMENT AND VERIFICATION COMMANDS

All commands run from `tesseract-main/PHASE-01/`.

```bash
cd tesseract-main/PHASE-01

npm ci                # install from lockfile
npm run lint          # ESLint — expect 0 errors, 20 img warnings
npx tsc --noEmit      # type check — expect exit 0
npm run build         # production build
npm run start         # serve production build on :3000

npm run dev           # development with hot reload
```

**Local URL:** `http://localhost:3000`

### Environment

| Variable | Default | Purpose |
|---|---|---|
| `NEXT_PUBLIC_APP_URL` | `http://localhost:3000` | Canonical origin for absolute metadata URLs. **Must be set to the live domain in production.** |

No runtime secrets required — the app is entirely static.

### Change verification checklist

1. `npx tsc --noEmit` → exit 0
2. `npm run lint` → 0 errors (20 `img` warnings expected)
3. `npm run build` → passes, 6/6 static pages
4. Load `/` at **1440**, **768**, **390** → 0 console errors, 0 failed requests, 0 broken images, no horizontal overflow
5. Confirm `TESRACT` spelling, zero `TESSARACT`
6. Exercise nav, hero CTAs, industries dropdown, mobile menu, FAQ accordion, dashboard tabs, booking modal
7. Confirm 3 icon URLs → 200 and OG/Twitter tags present
8. Confirm `og:image` resolves to an absolute URL
9. Confirm logo hashes unchanged: `9a39dca6…`, `3fb9d227…`

---

## APPENDIX — INSPECTION METHOD

| Area | Method |
|---|---|
| Rendering | Chromium headless shell at 1440×900, 768×1024, 390×844 |
| Computed styles | `getComputedStyle` per element category |
| Fonts | `document.fonts` enumeration + width-canary fallback test |
| Network | Response interception (status, content-type, size) |
| Animation | Web Animations API `document.getAnimations()` |
| Reduced motion | `emulateMediaFeatures([{name:"prefers-reduced-motion", value:"reduce"}])` |
| Interaction | Scripted clicks with settle delays; fresh page per test to avoid state contamination |
| Assets | `sha256sum`, PIL for dimensions/geometry/colour sampling, `curl` for served bytes |
| Source | Direct file reads + targeted `grep` |
| Git | `rev-parse`, `ls-remote`, `log`, `status`, `show` |

**Screenshot capture:** `/docs-assets/` (committed, referenced throughout), plus `tesseract-main/TESSERACT/preview-screenshots/` (gitignored QA archive).

---

**END OF DOCUMENT**
