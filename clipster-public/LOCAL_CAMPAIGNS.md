# Local Discover campaigns

This local development backend feeds the preserved captured Clipster Discover frontend. It is **not** connected to Clipster's production API or campaign database. The application does not seed records automatically. The ignored SQLite database currently contains 15 local-only screenshot-reference records transcribed from the user's Discover screenshot; their visible campaign thumbnail crops come from that supplied image, and the screenshot does not include full production briefs. These are not connected to or represented as current Clipster production records. The first API request creates `data/campaigns.sqlite3`; this directory is git-ignored and persists between server restarts.

## Run and manage

From `clipster_extraction/`, run `python3 serve.py 8000`, then visit `/discover`. Use `/local-campaigns` to create, inspect, edit, or delete local-only records. The form has fields for title, description, category, niches, platforms, creator/profile name, Featured membership, campaign thumbnail, and creator profile image. Both image files are stored as SQLite BLOBs, survive restarts, and are served from same-origin URLs. Editing can replace or remove images. New installs start with no records; records are created manually through this manager.

Records need campaign information you own or are authorized to use. The Discover UI reads active campaigns from the local database; empty results remain a genuine empty state.

## API

All endpoints are same-origin. JSON responses preserve the captured app's nested data/pagination structure. Image uploads accept raw JPEG/PNG/WebP/GIF bytes up to 8 MB.

- `GET /campaigns/public` and `GET /campaigns`: list; supports `page`, `limit` (max 100), `status`, `type`/`category`, `search`, `niche[in]`, `allowed_platform[in]`, `is_popular`, `sort`/`sortBy`, and `sortOrder`.
- `GET /campaigns/{id}`: details.
- `POST /campaigns`: create; accepts `title` or `name`, and `category` or `type`.
- `PUT|PATCH /campaigns/{id}`: update.
- `DELETE /campaigns/{id}`: delete campaign and associated images.
- `POST /campaigns/{id}/image?role=thumbnail|creator`: persist a campaign thumbnail or creator profile image.
- `DELETE /campaigns/{id}/image?role=thumbnail|creator`: remove an image.
- `GET /campaign-media/{id}/thumbnail` or `/campaign-media/{id}/creator`: serve persisted image bytes.
- `GET /campaigns/niches` and `/campaigns/geo-regions`: facets derived from stored records.

The captured Discover HTML/CSS/JavaScript and card/detail components remain unchanged. The local server adds a launch-action guard at response time; launch links and buttons are disabled until a destination is provided. Campaign lists use `data.campaigns` plus `metadata.pagination`; facets use `data` wrappers. The captured client's `/campaigns/niches` query unwraps `data.data` and reads both `niches` and `creator_types`, so the local endpoint returns those arrays even when empty. Campaign data includes `thumbnail_url`, `allowed_platforms`, `type`, and other card fields; sparse local records receive safe empty arrays for detail fields such as `sounds` and `platforms`. For screenshot-reference rows, `is_featured` selects Featured-carousel membership while `is_popular` controls All-campaign ranking; older records without `is_featured` preserve the original `is_popular` behavior. The backend supports multi-key sorting with numeric-safe values and defaults launch timestamps to creation time. When no theme preference has been saved, the local Discover route uses the screenshot's dark theme and 80% page scale; an explicit saved light/dark/system preference is respected. Campaign thumbnails come from screenshot crops; the reference does not provide creator profile photos. The captured public Discover UI does not consume the local creator-avatar fields. The local campaign manager now shows an explicit neutral placeholder when no creator profile image exists or an image fails to load.

## Security and limits

This utility is for local preview, not a production multi-user service. The campaign API itself has no user authorization or rate limiting. Do not expose its write endpoints to untrusted networks or enter sensitive/private campaign details.
