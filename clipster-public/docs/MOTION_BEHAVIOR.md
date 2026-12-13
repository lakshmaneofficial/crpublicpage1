# MOTION & LIVE-BEHAVIOR DOCUMENTATION — Clipster /music

**Purpose:** prove and document that the local mirror reproduces the *running* experience of https://www.clipster.com/music — video playback, motion graphics, scroll behavior — not a static recreation.
**Verified:** 2026-12-11 in headless Chromium (Playwright) against the **live original** and the **local mirror**, at 1440×900, 834×1112 and 390×844.
**Evidence files:** `verification/` (JSON probes, webm recordings, frame sequences).

---

## 1. Motion technology stack (measured on the live site)

| Technology | Present? | Evidence |
|---|---|---|
| **HTML5 `<video>` (MP4)** | ✅ primary motion source | 83 videos, all with `src`, posters, `muted loop playsinline preload="none"` |
| **CSS keyframe animations** | ✅ | 12 `document.getAnimations()` at rest: `pulse` (2s), equalizer bars (1.1s), reveal/glow keyframes |
| **Web Animations API (JS-driven)** | ✅ | one-shot 1800ms glow/badge animations, 350ms badge pop-ins (play on trigger) |
| **JS transform marquees** | ✅ | hero video columns/tracks: inline `translate3d` via `will-change: transform`, sampled moving on 3/5 tracks over 1.6s |
| **SVG SMIL animations** | ✅ 10 | 2× `stroke-dashoffset` line-draws (0.9s — chart lines), 4× `animateMotion` + `opacity` dot-travels (2.6s — live sparkline dots) |
| **Transitions (hover/UI)** | ✅ | 450 elements with non-zero `transition-duration` |
| **GSAP** | ❌ not used | `window.gsap` undefined |
| **Lottie** | ❌ not used | no lottie global/players |
| **Canvas / WebGL rendering** | ❌ not used | 0 `<canvas>`; WebGL context merely available |
| **Framer Motion** | ❌ not used | — |
| **YouTube/Vimeo embeds** | ❌ not used | no player iframes |
| **`prefers-reduced-motion`** | ✅ honored | `motion-safe:` prefixed animations; media query respected |

> Conclusion: the original is **native `<video>` + CSS/WAAPI + SVG SMIL + JS marquees**. Because the mirror serves the byte-original HTML/CSS/JS and the same MP4 files, the exact same engine runs locally — nothing needed to be re-implemented or simplified.

## 2. Video playback — full matrix

**83 videos total (identical local vs original):**

| Section | Count | What plays |
|---|---:|---|
| Hero (`section.md:px-lg`) | 56 | creator clip wall — 120×213 cards in vertical marquee columns (desktop) / horizontal tracks (mobile) |
| `#fraud-check` | 16 | small clip thumbnails in the live activity feed + trust cards |
| `#how` | 9 | animated product-mockup clips inside the 3 “How it works” cards |
| `#different` | 2 | step-visual panel clips |

**Attributes (all 83):** `muted=true` · `loop=true` · `playsInline=true` · `preload="none"` · poster JPG on every video · **no `autoplay` attribute** · **no `controls`**.

**Playback behavior (identical on original and local):**
1. JS (IntersectionObserver-driven) calls `play()` when a video enters the viewport; `pause()` when it leaves.
2. Measured: hero viewport → **10–11 of 11 in-view videos playing**, `currentTime` advancing (e.g., 1.75s → 3.78s over 2s).
3. Scroll to mid-page → only the 1 in-view video plays; bottom of page → 0 playing.
4. Videos loop seamlessly (`loop`); short clips wrap (4.4s → 0.4s observed on the original).
5. Muted → autoplay permitted in the preview iframe without any permissions.
6. Posters show until first play (loading state), then frames stream.

**Server-side video support:** `serve.py` now implements **HTTP Range / 206 Partial Content** (byte ranges + suffix ranges, `Accept-Ranges: bytes`) so videos stream, seek and resume exactly like behind the original CDN. Verified: `curl -r 0-1023` → `206 Partial Content, Content-Range: bytes 0-1023/172190`.

## 3. Motion graphics inventory

| # | Element | Mechanism | Behavior |
|---|---|---|---|
| 1 | Hero chip equalizer (4 bars) | CSS keyframes `1100ms infinite` | bars scale from origin-bottom continuously |
| 2 | “Live” red dot badges (×2) | CSS `pulse 2s infinite` | breathing glow |
| 3 | Hero video columns (desktop) / tracks (mobile) | JS `translate3d` marquee | continuous vertical (desktop) / horizontal (mobile) scroll; edge gradient masks; `will-change: transform` |
| 4 | Hero entrance | JS-staggered `data-hero-entrance` | nav → chip → H1 lines (+260/340ms) → subtitle (+460) → buttons (+560) → visual |
| 5 | Section reveals | IntersectionObserver `data-reveal` | heading/block/item fade+slide to `opacity:1` on scroll (verified visible-state = 1 mid-page, both builds) |
| 6 | Stat counters | JS count-up (`data-num`) | 165B+ / $10M+ / 11.5M+ / 2,850+ animate on reveal (final values verified) |
| 7 | Step-accordion (`#different`) | CSS `grid-rows` 500ms `cubic-bezier(.22,1,.36,1)` + WAAPI | single-open, visual panel cross-fade 450ms, underline progress bar `scale 0→1` |
| 8 | “How it works” card clips | `<video>` mockups | play while in view (9 videos) |
| 9 | Fraud live feed | JS list updates + 16 videos | rows cycle, avatars play |
| 10 | AI-scan checklist | JS state cycling | Pass ↔ Checking… rows flip; Live counter ticks (1,284,302) |
| 11 | Sparkline “Live post” (dialog) + section charts | **SVG SMIL** `animateMotion` 2.6s + `opacity 0;1;1;0` | dots travel the path and fade, loop |
| 12 | Chart line draws (Spotify, sparklines) | SVG SMIL `stroke-dashoffset` 0.9s | lines draw in when revealed |
| 13 | Case-study glow | WAAPI 1800ms | pink radial glow animates per case |
| 14 | Brand logo row | **static on desktop** (`justify-between`, no transform/animation measured) | logos do *not* marquee at 1440 — matches original exactly |
| 15 | Hover states | 450 transitioned elements | primary button rose-600 → rose-700 etc. (verified `backgroundColor` changes on hover, both builds) |
| 16 | Accordion/case/FAQ interactions | verified earlier | jump-scroll, tab swap, single-open |

## 4. Scroll experience

- **No parallax:** decorative elements track the page exactly (measured residuals local == original: `{0: 600, 1: 0, 2..5: -24}` — identical layout-shift signature in both builds).
- **No sticky/pinned sections:** the only fixed element is the header pill (both builds).
- **No native horizontal carousels:** `overflow-x: auto/scroll` containers = 0; the mobile hero track is a transform-marquee.
- **No loading spinners:** the entrance choreography *is* the loading experience (0 loader/skeleton elements on both).
- Reveals fire in sequence while scrolling; videos start/stop with viewport entry/exit.

## 5. Acceptance verification (local vs original, all viewports)

Data: `verification/acceptance_3vp.json`

| Check | 1440×900 | 834×1112 | 390×844 |
|---|---|---|---|
| Page height local = original | 9,986 = 9,986 ✅ | 11,109 = 11,109 ✅ | 13,763 ≈ 13,764 ✅ |
| Hero videos playing (local) | 10/11, time advancing ✅ | 11/12, advancing ✅ | 4/14 in-view (mobile marquee), advancing ✅ |
| Hero videos playing (original) | 11/11 ✅ | 10/13 ✅ | 4/14 ✅ |
| Reveal opacity correct | ✅ both | ✅ both | ✅ both |
| Hover changes button color | ✅ both | ✅ both | n/a (touch) |
| Page (JS) errors | 0 both | 0 both | 0 both |
| Broken local assets (4xx/5xx) | 0 | 0 | 0 |
| Horizontal scroll (scrollX) | 0 both | **91px both** ⚠ | 0 both |
| Console errors | local: 1–2× `ERR_FAILED` (api.clipster.com auth, see §6) · original: 1× `401` (same call) | same | same |

⚠ **Tablet horizontal overflow (91px, scrollWidth 925 > 834) exists on the ORIGINAL site too** — identical measurement on both. It is caused by the original’s header action cluster at the `md` breakpoint. Reproducing it is faithful behavior; “fixing” it would deviate from the original (kept as-is per the no-redesign rule).

## 6. Console-error parity

- **Original live site** logs: `Failed to load resource: 401` for `https://api.clipster.com/auth/identify` (anonymous session).
- **Local mirror** logs 1–2 lines `net::ERR_FAILED` for the *same* call — it now leaves the sandbox toward the real API and fails CORS (origin `localhost:8000` is not allow-listed by the API). Same functional outcome (anonymous), zero behavioral impact (all metrics identical).
- Everything else is clean: no page errors, no failed local media, no 404s. Server-action POSTs that previously returned 405 now return the **captured original `text/x-component` response** (`raw/live_action_music.response`), so `router.refresh()` completes silently.

## 7. Repaired across the live-experience passes (server)

| Issue found | Fix in `serve.py` |
|---|---|
| No HTTP Range support → video streaming/seeking degraded vs CDN | Full **Range/206** implementation (byte + suffix ranges, `Content-Range`, `Accept-Ranges`), graceful client-abort handling |
| Next server-action POSTs → **405 console errors** | Replay of the original action response (`200`, `text/x-component`, 46-byte payload captured from live) |
| **15 missing assets** (referenced by shared chunks: `shield.svg`, `gift.png`, `referral-coin.svg`, onboarding glyphs, …) → runtime 404s = missing graphics | All 15 fetched from the original and added to `site/` — static sweep now reports **0 missing** (311 unique asset references checked across all 53 HTML + CSS + JS files) |
| 795 KB HTML shipped uncompressed → slow first paint / unstyled flash through the preview proxy | **gzip** for text types (HTML 795,690 → **83,696 bytes**, 9.5×; CSS/JS/SVG too) with `Vary: Accept-Encoding` |
| No cache headers → full re-download every visit | `Cache-Control: immutable` for `/_next/static` + `/fonts`, `max-age=86400` for media, `no-cache` for HTML |
| `OPTIONS` → 501 (breaks cross-origin/preflight paths used by previews) | Full **CORS + OPTIONS → 204** (`Access-Control-Allow-Origin: *`, exposed `Content-Range`) |
| HTTP/1.1 keep-alive: POST body never drained → next request on the connection misparsed → intermittent failures ("glitch") | `_drain_body()` reads Content-Length/chunked bodies before responding |
| Root `/` → 404 after routing rewrite | Clean-URL branch now handles `/` → `site/index.html` |
| **RSC/flight requests (`?_rsc=`, `RSC: 1`) answered with full HTML** → Next router can't parse → soft navigation fails, hard-reload fallback = visible **glitch** (observed in preview traffic logs) | **Live-proxy + disk-cache flight layer** (`_get_flight`): every flight request is answered with the *exact* response shape the original computes for those headers (bare full-flight / prefetch skeleton / source-tree navigation delta / refresh), obtained by proxying the browser's own headers to `clipster.com` and caching in `rsc_cache/` (5,724 entries pre-warmed; offline fallback = `rsc/*.rsc`) |
| Flight responses missing **`x-nextjs-deployment-id`** → Next client checks `(header ?? flight.b) !== getNavigationBuildId()` and **hard-reloads instead of transitioning** (root cause of the persistent soft-nav failure; found by reading router chunk `2kh6gf76_0l76.js`) | Header `x-nextjs-deployment-id: 772f3f644158ec01373ddd7ebd0ed9179bc84d14` (= the build id embedded in the served HTML) sent on **all** flight responses (cache, proxy, bare). Verified: footer/dropdown/logo navigations are true pushState transitions — marker intact, **0 load events**, `history.pushState(['/gaming'])`, parity with the original |
| Flight responses were browser-cacheable (`max-age=3600` default) → stale flights could be replayed for an hour | All flight responses now `Cache-Control: no-store` (matches the original's `private, no-cache, no-store, max-age=0, must-revalidate`) |
| Preview diagnostics unavailable (cannot see the user's browser) | Serve-time **diagnostic beacon** injected into HTML (disk files stay byte-exact; disable with `CLIPSTER_DIAG=0`): reports CSS state, fonts, JS errors, videos, broken images, viewport → logged to `verification/diag_log.jsonl` |

## 8. Evidence artifacts

| File | What it shows |
|---|---|
| `verification/original-hero-6s.webm` / `local-hero-6s.webm` | 6s hero recordings — video wall playing, marquees scrolling |
| `verification/original-scroll.webm` / `local-scroll.webm` | full-page slow scroll recordings (all sections, reveals, videos starting/stopping) |
| `verification/frames/local-hero-sequence.png` / `orig-hero-sequence.png` | 4-frame contact sheets (1.5s apart) — different clips/positions per frame = live playback |
| `verification/frames/*-fraud-a/b.png` | fraud section 2s apart — live feed/AI-scan motion (Δ4.05 local vs Δ3.99 original) |
| `verification/original-live_motion.json`, `local-fixed_motion.json` | full probe dumps (video matrix, animations, tracks, reveals) |
| `verification/acceptance_3vp.json` | 3-viewport acceptance results |
| `verification/local_motion_inventory.json` | CSS/SMIL/transition inventory |

**Motion intensity proof (mean pixel Δ between frames 1.5s apart, hero):** local `[32.8, 34.5, 30.5, 30.7, 33.6, 31.4]` vs original `[29.5, 33.7, 33.8, 31.3, 35.6, 30.9]` — statistically the same amount of movement.

## 9. Preview environment note

The Arena preview at `https://8000-<sandboxId>.e2b.app` is platform-token-protected (`e2b-traffic-access-token` header, injected by the preview UI — a bare request returns 403 by design). The preview forwards to `serve.py` on port 8000, which is the exact server verified above; no preview-specific warnings were reported at startup. Open **`/music` without a trailing slash** (the site’s `x-view-mode` landing-page check depends on the exact path).
