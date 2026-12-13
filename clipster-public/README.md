# Clipster Public Page

This folder is the self-contained public-page project. It serves the captured public Clipster pages and local Discover campaign samples. It uses only the Python standard library and has no authentication gate for public routes.

## Run locally

```sh
python3 serve.py 8000
```

Open `http://localhost:8000/` for the public landing page or `http://localhost:8000/discover` for Discover. The server binds to `0.0.0.0` and serves static assets, same-origin local campaign APIs, and captured route-flight data. It does not call Clipster production APIs. `data/campaigns.sqlite3` is the bundled local screenshot-reference dataset; it is not production campaign data. Creator profile photos were not present in the supplied reference, so the manager displays an explicit neutral placeholder when a photo is absent.

Launch campaign actions are disabled until a destination is supplied. No redirect or new page is opened.

## Project layout

- `site/`: captured public page HTML, styles, scripts, fonts, and image/video assets.
- `rsc/`: captured route-flight fallback data and the local server-action response.
- `rsc_cache/`: compact local cache variants for the homepage and Discover.
- `serve.py`, `campaign_api.py`: static/API server and local campaign data adapter.
- `data/campaigns.sqlite3`: screenshot-reference campaigns and their locally stored image crops.
- `local_campaigns.html`: local campaign editor for preview data.
- `docs/`: route, asset, interaction, responsive, and motion notes.

No install/build step is required.
