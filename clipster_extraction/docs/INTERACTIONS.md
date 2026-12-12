# INTERACTION DOCUMENTATION — Clipster /music

All behaviors below were **verified in Chromium (Playwright)** against both the live site and the local mirror, on 2026-12-11. States where local behavior could not be distinguished from the original are marked ✅; where the original itself could not be verified, marked ❓.

---

## 1. Global navigation

### 1.1 Desktop header (≥768px) — fixed pill
- **Logo** → `/` (aria-label “Clipster, home”, inline SVG mark + wordmark).
- **`Music`** — static label (current section indicator, `text-subtle`).
- **`Industries ▾`** — button with `aria-haspopup="menu"`; opens a Radix menu on click (also supports arrow-key navigation / Esc close):
  - Music → `/music`
  - Streamers → `/streamers`
  - Gaming → `/gaming`
  - Movies → `/movies`
  - Brands → `/brands`
  - Screenshot: `screenshots/state-industries-dropdown.png`
- **`For creators`** → `/discover` (ghost button).
- **`Launch a campaign`** → external `https://client.clipster.com/login` (outline button, `data-cta-type="launch"`).
- **`Book a call`** → opens the booking dialog (primary button, `data-cta-type="talk"`).
- Hover states: ghost buttons get `hover:bg-button-ghost-hover`; outline button ring changes; primary button darkens (rose-600 → rose-700). Focus-visible rings on all.

### 1.2 Mobile header (<768px)
- **☰ `Open menu`** (`aria-controls="landing-mobile-menu"`) → opens `<dialog id="landing-mobile-menu">`:
  - Collapsible **Industries** group (button “Hide industries”) → Music, Streamers, Gaming, Movies, Brands
  - **Get the creator app** — “Find campaigns, post clips and get paid per view.” + Google Play / App Store badges
  - **Discover** → `/discover`
  - “Launching a campaign? Talk to our team or launch it yourself.” → `Launch a campaign` (external) + `Book a call` (dialog)
  - Close button (aria-label “Close menu”); **Esc closes** ✅
  - Screenshot: `screenshots/state-mobile-menu.png`

### 1.3 Footer links
All internal links navigate locally (verified: footer “Streamers” → `http://localhost:8000/streamers`, title `Clipping Campaigns for Streamers | Clipster`). External links open in new tab (`target="_blank" rel="noreferrer"`).

---

## 2. Hero

- **Entrance choreography** (`data-hero-entrance`): nav → chip → H1 line 1 → line 2 (+260 ms) → line 3 (+340 ms) → subtitle (+460 ms) → buttons (+560 ms) → visual. Pure opacity/transform reveal.
- **Video wall**: 56 cards (`data-post`), each `<video muted loop playsinline preload="none">` with poster JPG, a “Your sound” pill (sound-tag icon), occasional “Verified views” (green) / “1.2M views” (red eye) badges, and a hover/selection outline (`data-part="outline"`). Cards run in 4 vertical marquee columns (desktop) or horizontal tracks (mobile) using `transform: translate3d`, `will-change: transform`.
- Videos start playing when in viewport (observed 9/10 in view playing, `readyState=4`). A `prefers-reduced-motion` media query exists in the CSS.
- **CTAs**: `Book a call` (dialog) · `Launch a campaign` (external).

## 3. Brand marquee (`section[aria-label="Brands on Clipster"]`)
- Label “Brands running campaigns on Clipster” + infinite horizontal scroll of logo SVGs/PNG (duplicated track for seamless loop). Pause on hover not observed.

## 4. `#numbers` — stats
- Four stat blocks with `data-num` markers: `views` (165B+), `paid` ($10M+), `posts` (11.5M+), `campaigns` (2,850+). Values count up when the section reveals (IntersectionObserver); SSR already contains final text (progressive enhancement).
- Visuals: payout rows (@animeclips $1,780 Paid, @kira.edits $820, @loopdive $2,140, @nightdrivefm $460), 34-thumbnail post grid, area chart.

## 5. `#different` — 3-step accordion + visual panel
- Three headings act as buttons (`aria-expanded`, `aria-controls` panels):
  1. “Get thousands of creators on your song within hours”
  2. “Pay only for real views on posts that fit your brief”
  3. “See every post next to your Spotify streams”
- **Single-open accordion**: clicking step 2 → `aria-expanded` = true on step 2, false on 1 & 3 ✅.
- Panel animation: `grid-template-rows` 0fr↔1fr, 500 ms `cubic-bezier(0.22,1,0.36,1)`; inactive panels `inert`.
- Step-1 underline bar animates `scale:0→1` (progress indicator).
- **Right visual panel**: SSR shell is an empty canvas div; after hydration React injects ~77 KB of mockup DOM (identical size on original and local ✅): “Launch campaign” modal (Launch now / Start at a specific time radios, Close / Launch now buttons), iPhone frame showing 9:41 with red gradient, cursor, “2.6M views” chart, results card (+18% over-delivered, 8.4M+1.2M views, 320+100 posts, Jan–Jul bars). Panels cross-fade 450 ms as steps change; each step has its own mockup.
- **“Watch how Clipster helps market your music (1 min)”** — pill button with play icon, `aria-haspopup="dialog"`, `data-cta="different" data-cta-type="video"`. ❓ Clicking it opened **no dialog, popup, or navigation in headless Chromium — and identically on the live original**; the video lightbox content could not be verified. Screenshot of attempt: `screenshots/state-watch-video.png`.

## 6. `#how` — How it works
- Three static cards (Launch your campaign / Creators join and post / See your results) with mockup UI (inputs, chart, avatars). No toggles. CTAs below: `Book a call` + `Launch a campaign`.

## 7. `#edit-campaigns` — niche picker
- “01 Niches — Pick your niches” + 16 chips (TV series … Sports) in a wrapped pill cloud with a “Book a call / Launch a campaign” pair. Chips are display-only in SSR (hover highlight via `interactive` tokens); no selection state observed.

## 8. `#fraud-check` — verification explainer
- Numbered flow Submitted → Checked → Decided → Re-checked (also present as `1 2 3 4` list for mobile).
- **Live activity feed**: rows (@animeclips “just now” … @noir_xzyy “18 min ago”) with avatars — refreshes/animates while in view.
- **AI-scan checklist card**: AI scan / Engagement / Device match / Trust score — each shows `Pass` ↔ `Checking…`↔ `Fake engagement` states cycling; Live counter (`1,284,302 views`) increments; Approved/Rejected segment; “Checked 2 min ago · Real views counted”; `refresh.svg` “Re-checked — Every live post is checked again on each refresh, 24/7.”
- Secondary cards: “Data from the platforms, not screenshots” (TikTok Connected, Views 1,284,376, Likes 96,328), “Every creator builds a track record” (@loopdive Creator since March, 1 of 1 posts clean), “Banned on one campaign, banned on yours” (3 campaign cards: Caught / Blocked / Blocked).

## 9. Case studies — “Campaigns that kept going”
- Jump-button row: **Follow Me · Yeat · King Von · Katy Perry · Make U Whole · Jane!** + two icon buttons (prev/next).
- Clicking a name **smooth-scrolls** to that case (verified: “Yeat” moved `scrollY` 5795 → 5002) ✅; no `aria-selected` state — pure scroll navigation.
- All 6 cases are stacked and visible simultaneously; each: glow SVG backdrop, 2 phone screenshots, platform icon(s), likes badge (“1.8M likes”), 3 tag pills, artist H3, story paragraph, 4 stat tiles (total views / effective CPM / total posts / overdelivery — some cases omit CPM).

## 10. Spotify chart section
- Static annotated SVG line chart with round markers (`Round 1 / Round 9 / Round 18`), launch marker + end dot SVGs, headline stats 7K → 500K+, caption “Follow Me by Rochelle Jordan · 18 rounds on Clipster · Spotify data to Nov 30”. Separate mobile/desktop chart variants (both preloaded). Line draw-in animation runs on reveal.

## 11. `#start` — final CTA
- Two cards: “Let us run it for you” → `Book a call` (dialog) · “Launch it yourself” → external login. Bullet lists inside.

## 12. FAQ (“Questions before you launch?”)
- **Tabs: Brands | Creators** — switching replaces the question set ✅ (Brands Q hidden, Creators Q shown after click).
  - Brands (10): different from influencer marketing · cost (20% fee) · bot prevention · who decides payments · speed to live · payment methods (card/bank/crypto) · unspent budget · streams/sound tracking · boosting as Spark Ads · agency accounts.
  - Creators (8): how it works · joining first campaign · submitting content · rejection reasons · payout timing (24–48 h final review; PayPal/bank/crypto/gift cards) · adding campaign sound (≥5% / ≥75% volume rules) · minimum views per video · 5% withdrawal fee.
- **Accordion**: single-open, first item expanded by default (`aria-expanded="true"` in SSR) ✅; chevron rotates; answer expands with grid-rows transition.
- Footer row: “Still have questions? **Contact us**”.

## 13. Book a call dialog
- Triggers: header, hero, section CTAs, floating widget, mobile menu (all `aria-haspopup="dialog"`).
- `<dialog>` opens full-viewport: scrim `bg-interface-surface-scrim` + `backdrop-blur`, panel 1120×760 (mobile: full-screen).
- Left (≥1024px only): logo, “Talk to a **campaign expert**”, supporting copy, decorative radial glows (#E2174A 22%, #8C80F2 18%, #FFB866 16%), chips “Plan my next campaign”, “Live post” sparkline card, “165B+ views delivered”, “Clipster campaign team” bubble.
- Right: mobile close bar, heading “Book a 30-minute call”, content area = **iframe `https://rev.clipster.com/quiz?page=<current-url>&title=…`** (external booking quiz — requires live service; not mirrored).
- Esc / close button dismisses. URL can carry `?modal=book-a-call` (used as iframe return URL).
- Screenshot: `screenshots/state-book-a-call-dialog.png`

## 14. Floating widget
- Fixed bottom-right “Book a call” pill (primary), opens the same dialog; present at every breakpoint.

## 15. Viewport / theme system (`x-view-mode`)
- On mount + resize: `window.innerWidth ≥ 768` → `desktop` else `mobile`; writes cookie `x-view-mode=<mode>; path=/; max-age=86400; SameSite=Lax`; toggles `.mobile` on `<html>` **only when the pathname is NOT a landing page** (landing list: `/`, `/music`, `/streamers`, `/gaming`, `/movies`, `/brands`, `/gta6`, `/reviews`, `/blog`, `/vs/*`, `/about`), then calls `router.refresh()`.
- Consequence on `/music`: cookie = `mobile` at 390px but **no `.mobile` class** → heading tokens stay desktop-sized (h4 = 24/32). Loading `/music/` (trailing slash) fails the landing check → `.mobile` added → headings shrink (16/24) and page grows ~150px. **Always open the local page as `/music`.**
- `.light` class on `<html>` selects the light color tokens (page is always light).

## 16. Motion inventory
- Hero staggered entrance (delays 0–560 ms) · scroll reveals (`data-reveal`) · marquees (logos + video columns/tracks) · count-ups · accordion grid-rows transitions (450–500 ms, `cubic-bezier(.22,1,.36,1)`) · underline progress bars · video autoplay in view · chip/button hover transitions (150–200 ms) · `prefers-reduced-motion` overrides present in CSS.
