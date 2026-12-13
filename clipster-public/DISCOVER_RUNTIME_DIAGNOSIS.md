# Discover runtime diagnosis and regression checks

Date: 2026-12-12. Tested against the preserved captured page at local port 8000 using headless Chromium via Playwright. No captured Discover HTML, CSS, or JS asset was changed.

## Root causes observed

The generic `500 / Something went wrong` screen was caused by runtime exceptions in the existing captured React components, triggered by new local API payloads that did not honor the original API contract. Further tests found two additional failures once the initial exception was fixed:

1. **Empty-database crash: niches response shape.** Captured `getNiches()` unwraps `response.data.data`; the onboarding niche helper then expects an object with arrays `creator_types` and `niches` and executes `creator_types.find(...)` and `niches.map(...)`. The previous local response was HTTP 200 with `{"data":[]}`. This made the unwrapped value an array, so `creator_types` was undefined. Browser console/stack:

   ```text
   TypeError: Cannot read properties of undefined (reading 'find')
       at /_next/static/chunks/25nnpg9o375-e.js:1:20260
       at /_next/static/chunks/3-d7fev2vro5h.js:1:118885
       at Array.map (<anonymous>)
       at /_next/static/chunks/3-d7fev2vro5h.js:1:118834
       at ey (.../3-d7fev2vro5h.js:1:73814)
       at ax (.../1eksns8dnhy_0.js:1:74371)
       at o4 (.../1eksns8dnhy_0.js:1:94664)
       at ih (.../1eksns8dnhy_0.js:1:106353)
       at sw (.../1eksns8dnhy_0.js:1:150658)
   ```

   Fix: `/campaigns/niches` now returns `{"data":{"niches":[],"creator_types":[]}}` when empty, and the matching structured arrays when populated. The client unwraps that to the shape it consumes.

2. **Populated All-campaigns failure: mixed sort-key types.** The captured request was:

   ```text
   GET /campaigns/public?limit=20&include_discord_exclusive=false&status=CAMPAIGN_STATUS_ACTIVE&page=1&sort=-is_popular%2C-rate_per_one_thousand_views
   ```

   A record with a missing numeric rate was sorted using `""` while other records used numbers; other sparse fields could similarly mix incomparable Python types. The original request closed without an HTTP response (`net::ERR_EMPTY_RESPONSE`), and the All section showed its campaign-load error. Exact server traceback:

   ```text
   File "serve.py", line 451, in _local_api
       self._json_result(local_campaigns.list_campaigns(query)); return True
   File "campaign_api.py", line 120, in list_campaigns
       all_items.sort(key=lambda c: (c.get(field) is None, c.get(field) or ""), reverse=descending)
   TypeError: '<' not supported between instances of 'str' and 'bool'
   ```

   Fix: sort values now normalize to a consistent type per field (numeric, boolean, or case-folded string) while retaining null ordering. The route also logs and responds with a JSON HTTP 500 on unexpected list failures rather than dropping the connection.

3. **Campaign details failure: absent required collection.** Opening a populated local campaign exposed a second React exception:

   ```text
   TypeError: Cannot read properties of undefined (reading 'length')
       at /_next/static/chunks/3-d7fev2vro5h.js:1:6995
       at ax (.../1eksns8dnhy_0.js:1:74371)
       at o4 (.../1eksns8dnhy_0.js:1:94664)
       at ih (.../1eksns8dnhy_0.js:1:106353)
       at sw (.../1eksns8dnhy_0.js:1:150658)
   ```

   The component at that offset reads `campaign.sounds.length` without optional chaining. Sparse manager campaign data omitted `sounds`. Fix: API output now supplies empty arrays for `sounds`, `platforms`, `allowed_platforms`, `geo_rules`, `asset_links`, `post_examples`, and `niches` when absent (including legacy rows).

## Loading/API observations

- Initial HTML `/discover`: HTTP 200; original captured frontend assets loaded. No HTML/design bundle replacements.
- `/api/runtime/env`: HTTP 200 with `BASE_API_URL` empty, so the captured frontend uses same-origin API routes; `NODE_ENV` is `production`, matching the captured runtime mode.
- `/auth/identify`: HTTP 401 `{"error":{"code":"AUTH_USER_NOT_FOUND","message":"No local session"}}`; this is the expected logged-out contract, not a page failure.
- `/announcements`: local endpoint returns HTTP 200 `{"data":[]}`; it has no local announcement records.
- Public list: `data.campaigns`, `data.total_count_active_campaigns`, and `metadata.pagination` structure is consumed correctly by captured query hooks. Featured, New, and All requests return HTTP 200 after the fixes.
- `/campaigns/niches`: the endpoint's `data.data` unwrapped shape now has the required arrays; code/label niche entries and creator-type mappings are built from local campaign records.
- Image requests: campaign thumbnail URLs return actual image bytes from `/campaign-media/{id}/thumbnail`. Creator profile uploads are persisted and `/campaign-media/{id}/creator` returns image bytes. The captured JS bundle contains no references to `creator_avatar_url` or `creator_profile_image_url`; consequently that profile image is not displayed by the preserved Discover card/detail UI. The existing local manager list does render creator photos from those fields, and the API serves the image bytes. Showing them inside Discover would require a frontend change outside the captured UI contract.

## Verification after fixes

- **Empty DB:** real Chromium reload returned HTTP 200 and rendered “There are no campaigns matching your selected filters.” with no generic 500 screen and no `find` exception.
- **Four populated test campaigns (Music, Logo, UGC, plus a sparse manager-equivalent record):** Featured/New/All rendered; all category types and cards appeared. Six rendered campaign thumbnail elements decoded successfully (`naturalWidth > 0`). A sparse record opened in the captured campaign detail modal with no `sounds.length` error.
- **Filters/search/refresh:** Music category filter, TikTok/Instagram platform filtering, niche-code filtering (`niche[in]=filteralpha`), search isolation, and page reload all passed in Chromium.
- **Image persistence contract:** creator profile image endpoint returned HTTP 200 with an `image/*` content type; campaign thumbnail browser requests returned HTTP 200 and decoded.
- **Try Again behavior:** one test-only injected HTTP 500 on the All-list request displayed the captured error boundary. Clicking “Try again” reissued that exact public list request (request count 1 → 2), then recovered to the empty state once the response was allowed through. No successful response was substituted for a failure.
- Earlier five fictional `LOCAL PREVIEW` examples were replaced in the visual-reference pass. The ignored local database now contains 15 records transcribed from visible text in the supplied screenshot, with local crops from that screenshot for matching thumbnails. Missing full production briefs and source media were not fabricated or represented as production data.
- Chromium verified the current screenshot-reference card labels and media through the preserved campaign UI; image crops are local SQLite BLOBs. The 15-record count is the number of visible reference-derived samples, not the original screenshot's 119-campaign production total.
- The prior Local Demo Mode toolbar/script has been removed from the served app. The captured HTML/CSS/JS assets remain unchanged on disk; `serve.py` now injects only a launch-action guard into served HTML responses.
- The guard disables launch-labeled buttons and removes navigation targets from launch links, including actions inserted later by client-side rendering. Keyboard and click activation are also prevented.
- Chromium refreshed `/discover`: no demo banner or saved-count controls rendered. All campaign thumbnail images in the visible campaign grid decoded successfully. The campaign-manager image renderer now shows a neutral placeholder when a creator image is absent or fails, rather than leaving a broken/blurred image slot. The reference screenshot does not provide authentic creator profile photos, so no such photos were fabricated.
- Existing Music category, TikTok platform, niche, search, sort, featured-carousel, and detail interactions remain part of the unchanged captured UI.

## Unrelated network failures observed

Chromium cannot reach third-party analytics/fingerprinting/Firebase endpoints from this sandbox; it reports `net::ERR_CONNECTION_CLOSED` and the fingerprint bundle emits `FingerprintError: Failed to load the JS script of the agent`. These are external telemetry/service requests, not local campaign API requests; after the fixes they did not trigger the Discover error boundary or prevent empty/populated cards from rendering. Logged-out `/auth/identify` 401 is likewise expected.
