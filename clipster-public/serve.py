#!/usr/bin/env python3
"""
Standalone server for the public Clipster page bundle and local Discover API.
It serves captured assets and route flights locally and never proxies to production.

Features:
- Clean-URL routing (/music -> site/music/index.html, no trailing-slash redirect)
- Next.js image-optimizer endpoint (/_next/image?url=...) serving the mirrored
  original file (width/quality params ignored; original bytes are served)
- HTTP Range / 206 Partial Content so <video> elements stream and seek exactly
  like they do behind the original CDN
- gzip compression for text assets (HTML/CSS/JS/JSON/SVG) — the 795 KB page
  ships ~90 KB compressed, as the original CDN does
- Cache-Control: immutable for /_next/static + fonts, long-lived for media,
  revalidate for HTML
- CORS + OPTIONS support (preview proxies / cross-origin frames preflight)
- Replay of the original Next.js server-action response (text/x-component) for
  `next-action` POSTs, so router refreshes succeed without console errors
- Query strings (dpl=, _rsc=, etc.) ignored on static assets

Usage: python3 serve.py [port]
"""
import http.server
import gzip
import hashlib
import json
import mimetypes
import os
import posixpath
import re
import sys
import urllib.parse
import zlib
from pathlib import Path

import campaign_api as local_campaigns

ROOT = Path(__file__).resolve().parent / "site"
RSC_DIR = Path(__file__).resolve().parent / "rsc"
RSC_CACHE = Path(__file__).resolve().parent / "rsc_cache"
# Next client REJECTS flight responses missing this header (hard-reload fallback):
#   (res.headers.get('x-nextjs-deployment-id') ?? flight.b) !== getNavigationBuildId()
# Value must equal the build id embedded in the served HTML (the dpl id).
DEPLOYMENT_ID = "772f3f644158ec01373ddd7ebd0ed9179bc84d14"
ACTION_RESPONSE = Path(__file__).resolve().parent / "rsc" / "live_action_music.response"
DIAG_LOG = Path(__file__).resolve().parent / "data" / "diag_log.jsonl"
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
DIAG_ENABLED = os.environ.get("CLIPSTER_DIAG", "0") == "1"

GZIP_TYPES = {
    "text/html", "text/css", "text/plain", "text/javascript", "text/x-component",
    "application/javascript", "application/json", "application/xml",
    "image/svg+xml", "font/woff2",
}
IMMUTABLE_PREFIXES = ("/_next/static/", "/fonts/")
MEDIA_EXTS = {".mp4", ".webm", ".jpg", ".jpeg", ".png", ".webp", ".gif", ".woff2",
              ".ttf", ".otf", ".ico"}

EXPLICIT_TYPES = {
    ".html": "text/html", ".htm": "text/html", ".css": "text/css",
    ".js": "text/javascript", ".mjs": "text/javascript",
    ".json": "application/json", ".map": "application/json",
    ".svg": "image/svg+xml", ".woff2": "font/woff2", ".woff": "font/woff",
    ".ttf": "font/ttf", ".otf": "font/otf",
    ".mp4": "video/mp4", ".webm": "video/webm",
    ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
    ".webp": "image/webp", ".gif": "image/gif", ".ico": "image/x-icon",
    ".txt": "text/plain", ".xml": "application/xml",
    ".wasm": "application/wasm", ".pdf": "application/pdf",
}


def guess_content_type(path: str) -> str:
    ext = os.path.splitext(path)[1].lower()
    if ext in EXPLICIT_TYPES:
        return EXPLICIT_TYPES[ext]
    t, _ = mimetypes.guess_type(path)
    return t or "application/octet-stream"


# Diagnostic beacon injected into served HTML (serve-time only; files on disk
# stay byte-exact). Reports style/JS/font/video state from the preview browser.
BEACON = b"""<script>(function(){
var E=[];
function s(x){try{E.push(String(x).slice(0,140))}catch(_){}}
try{window.addEventListener('error',function(e){s((e.message||'e')+'@'+String(e.filename||'').split('/').pop()+':'+(e.lineno||''))})}catch(_){}
try{window.addEventListener('unhandledrejection',function(e){s('rej:'+String((e.reason&&e.reason.message)||e.reason))})}catch(_){}
function rep(){
var d={t:'v3',href:'',origin:'',vp:[0,0],bg:'',css:0,cssHref:'',fonts:'na',geist:'na',react:0,h:0,vids:0,play:0,imgs:0,broken:0,pending:0,errs:[],cookie:'na',ls:'na',res:[],resFail:0};
try{d.href=String(location.href).slice(0,200);d.origin=String(location.origin);d.vp=[innerWidth,innerHeight]}catch(_){}
try{d.bg=getComputedStyle(document.body).backgroundColor}catch(_){d.bg='ERR'}
try{d.css=document.styleSheets.length;d.cssHref=String((document.styleSheets[0]&&document.styleSheets[0].href)||'').slice(-70)}catch(_){}
try{d.fonts=document.fonts.status;d.geist=document.fonts.check('16px Geist')?'yes':'no'}catch(_){}
try{d.react=!!document.querySelector('[data-hero-entrance]')}catch(_){}
try{d.h=document.body.scrollHeight}catch(_){}
try{var V=document.querySelectorAll('video');d.vids=V.length;for(var i=0;i<V.length;i++){if(!V[i].paused){d.play++}}}catch(_){}
try{var I=document.images;d.imgs=I.length;for(var j=0;j<I.length;j++){if(I[j].complete&&I[j].naturalWidth===0){d.broken++}else if(!I[j].complete){d.pending++}}}catch(_){}
try{d.cookie=(function(){try{document.cookie;return 'ok'}catch(e){return e.name}})()}catch(_){}
try{d.ls=(function(){try{localStorage.getItem('x');return 'ok'}catch(e){return e.name}})()}catch(_){}
try{var R=performance.getEntriesByType('resource')||[];for(var k=0;k<R.length;k++){var n=R[k].name;if(/_next\\/static|\\/fonts\\//.test(n)){d.res.push([String(n.split('/').pop()||'').slice(0,44),R[k].decodedBodySize||0,R[k].responseStatus||0]);if(!(R[k].decodedBodySize>0)){d.resFail++}}}d.res=d.res.slice(0,14)}catch(_){}
d.errs=E.slice(0,8);
var p=JSON.stringify(d);
try{navigator.sendBeacon('/__diag',p)}catch(_){try{new Image().src='/__diag?d='+encodeURIComponent(p)}catch(__){}}
}
try{if(document.readyState==='complete'){setTimeout(rep,2000)}else{window.addEventListener('load',function(){setTimeout(rep,2000)})}}catch(_){}
})();</script>"""


def safe_path(url_path: str) -> Path | None:
    """Map a URL path to a file under ROOT, or None if not found."""
    p = posixpath.normpath(urllib.parse.unquote(url_path.split("?")[0]))
    if p.startswith("/"):
        p = p[1:]
    if p.startswith("..") or "/../" in p:
        return None
    base = (ROOT / p).resolve()
    try:
        base.relative_to(ROOT)
    except ValueError:
        return None
    return base


class Handler(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    # ------------------------------------------------------------------ helpers
    def _cors(self, extra=None):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, HEAD, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers",
                         "*, Next-Action, Next-Router-State-Tree, RSC, "
                         "Content-Type, Range, If-None-Match, If-Modified-Since")
        self.send_header("Access-Control-Expose-Headers", "Content-Range, Accept-Ranges")
        if extra:
            for k, v in extra:
                self.send_header(k, v)

    def _cache_for(self, path: str) -> str:
        if path.startswith(IMMUTABLE_PREFIXES):
            return "public, max-age=31536000, immutable"
        ext = os.path.splitext(path)[1].lower()
        if ext in MEDIA_EXTS:
            return "public, max-age=86400"
        if ext == ".html" or path in ("/", ""):
            return "no-cache"
        return "public, max-age=3600"

    def _parse_range(self, header: str, size: int):
        """Return (start, end) inclusive, None if unsatisfiable, 'ignore' otherwise."""
        m = re.match(r"bytes=(\d*)-(\d*)\s*$", header.strip())
        if not m:
            return "ignore"
        start_s, end_s = m.groups()
        if start_s == "" and end_s == "":
            return "ignore"
        if start_s == "":
            suffix = int(end_s)
            if suffix == 0:
                return None
            start = max(0, size - suffix)
            end = size - 1
        else:
            start = int(start_s)
            end = int(end_s) if end_s else size - 1
        if start >= size:
            return None
        end = min(end, size - 1)
        if start > end:
            return None
        return start, end

    def _wants_gzip(self, ctype: str) -> bool:
        ae = (self.headers.get("Accept-Encoding") or "").lower()
        return "gzip" in ae and ctype.split(";")[0].strip() in GZIP_TYPES

    def _send_bytes(self, data: bytes, ctype: str, path: str = "",
                    status: int = 200, range_header: str | None = None,
                    include_body: bool = True,
                    cache_control: str | None = None,
                    extra_headers: dict | None = None) -> None:
        """Send data with Range/206, gzip, CORS and cache handling."""
        size = len(data)
        rng_parsed = None
        if range_header:
            rng_parsed = self._parse_range(range_header, size)
            if rng_parsed is None:  # unsatisfiable
                self.send_response(416)
                self._cors()
                self.send_header("Content-Range", f"bytes */{size}")
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
        start, end = 0, size - 1
        use_gzip = False
        if rng_parsed not in (None, "ignore"):
            # range applies to the identity representation (never combined w/ gzip)
            start, end = rng_parsed
            status = 206
            payload = data[start:end + 1]
        else:
            payload = data
            use_gzip = self._wants_gzip(ctype)
            if use_gzip:
                payload = gzip.compress(data, 6)
        length = len(payload)
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self._cors()
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(length))
        self.send_header("Cache-Control", cache_control or self._cache_for(path))
        if use_gzip:
            self.send_header("Content-Encoding", "gzip")
            self.send_header("Vary", "Accept-Encoding")
        if status == 206:
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        if extra_headers:
            for hk, hv in extra_headers.items():
                self.send_header(hk, hv)
        self.end_headers()
        if not include_body:
            return
        try:
            # stream in chunks for large media
            if len(payload) <= 262144:
                self.wfile.write(payload)
            else:
                for i in range(0, len(payload), 65536):
                    self.wfile.write(payload[i:i + 65536])
        except (BrokenPipeError, ConnectionResetError):
            pass

    def _send_file(self, fpath: Path, include_body: bool = True) -> None:
        data = fpath.read_bytes()
        ctype = guess_content_type(str(fpath))
        # Serve-time additions only; captured HTML and frontend assets on disk remain byte-exact.
        if include_body and ctype.startswith("text/html"):
            if DIAG_ENABLED and b"<head>" in data:
                data = data.replace(b"<head>", b"<head>" + BEACON, 1)
            relative = fpath.relative_to(ROOT).as_posix()
            if relative == "discover/index.html":
                theme_bootstrap = (b'<script>(function(){try{if(!localStorage.getItem("theme"))'
                                   b'localStorage.setItem("theme","dark")}catch(_){}})();</script>'
                                   b'<style>body{zoom:0.8}</style>')
                if b"<head>" in data:
                    data = data.replace(b"<head>", b"<head>" + theme_bootstrap, 1)
            launch_guard = b'<script src="/launch_guard.js" defer></script>'
            if b"</body>" in data and b"/launch_guard.js" not in data:
                data = data.replace(b"</body>", launch_guard + b"</body>", 1)
        rng = self.headers.get("Range") if include_body else None
        # only parse Range for media-ish/large files (video seeking); text uses gzip path
        ext = fpath.suffix.lower()
        if ext not in MEDIA_EXTS and ext not in {".html", ""}:
            rng = None
        self._send_bytes(data, ctype, path="/" + str(fpath.relative_to(ROOT)),
                         range_header=rng, include_body=include_body)

    def _resolve(self, path: str) -> Path | None:
        return safe_path(path)

    # ------------------------------------------------------------------ flight (RSC)
    def _get_flight(self, path: str, query: str):
        """Serve a captured route flight, never proxying to Clipster production."""
        tree = self.headers.get("Next-Router-State-Tree", "")
        prefetch = self.headers.get("Next-Router-Prefetch", "")
        next_url = self.headers.get("Next-Url", "")
        sig = "|".join([path, tree, prefetch, next_url])
        key = hashlib.md5(sig.encode()).hexdigest()
        cached = RSC_CACHE / f"{key}.rsc"
        if cached.is_file():
            data = cached.read_bytes()
            print(f"RSC-SERVE path={path} src=local-cache sz={len(data)} "
                  f"md5={hashlib.md5(data).hexdigest()[:10]} tree_len={len(tree)}",
                  file=sys.stderr, flush=True)
            return data, "text/x-component"

        rel = "index" if path in ("/", "") else path.lstrip("/")
        bare = RSC_DIR / (rel + ".rsc")
        if bare.is_file():
            data = bare.read_bytes()
            print(f"RSC-SERVE path={path} src=local-capture sz={len(data)} "
                  f"md5={hashlib.md5(data).hexdigest()[:10]} tree_len={len(tree)}",
                  file=sys.stderr, flush=True)
            return data, "text/x-component"
        return None, None

    # ------------------------------------------------------------------ verbs
    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_HEAD(self):
        self._route(head_only=True)

    def do_GET(self):
        self._route(head_only=False)

    def do_PUT(self):
        body = self._drain_body()
        parsed = urllib.parse.urlparse(self.path)
        if not self._local_api("PUT", parsed.path, parsed.query, body):
            self._send_bytes(b'{"error":{"message":"Not found"}}', "application/json", status=404)

    def do_PATCH(self):
        body = self._drain_body()
        parsed = urllib.parse.urlparse(self.path)
        if not self._local_api("PATCH", parsed.path, parsed.query, body):
            self._send_bytes(b'{"error":{"message":"Not found"}}', "application/json", status=404)

    def do_DELETE(self):
        parsed = urllib.parse.urlparse(self.path)
        if not self._local_api("DELETE", parsed.path, parsed.query, self._drain_body()):
            self._send_bytes(b'{"error":{"message":"Not found"}}', "application/json", status=404)

    def _store_diag(self, payload: str) -> None:
        try:
            DIAG_LOG.parent.mkdir(parents=True, exist_ok=True)
            with open(DIAG_LOG, "a") as f:
                f.write(payload.strip() + "\n")
            print("DIAG " + payload[:900], file=sys.stderr, flush=True)
        except OSError:
            pass

    def _drain_body(self) -> bytes:
        """Read the request body so keep-alive framing stays valid; return it."""
        captured = bytearray()
        try:
            if self.headers.get("Transfer-Encoding", "").lower() == "chunked":
                while True:
                    line = self.rfile.readline(65536).strip()
                    if not line:
                        break
                    size = int(line.split(b";")[0], 16)
                    if size == 0:
                        # consume trailer lines up to blank line
                        while True:
                            t = self.rfile.readline(65536)
                            if t in (b"\r\n", b"\n", b""):
                                break
                        break
                    remaining = size
                    while remaining > 0:
                        chunk = self.rfile.read(min(65536, remaining))
                        if not chunk:
                            break
                        captured += chunk
                        remaining -= len(chunk)
                    self.rfile.readline(65536)  # trailing CRLF
            else:
                length = int(self.headers.get("Content-Length") or 0)
                remaining = length
                while remaining > 0:
                    chunk = self.rfile.read(min(65536, remaining))
                    if not chunk:
                        break
                    captured += chunk
                    remaining -= len(chunk)
        except (ValueError, OSError):
            pass
        return bytes(captured)

    def _json_result(self, value, status=200):
        self._send_bytes(json.dumps(value, ensure_ascii=False).encode("utf-8"),
                         "application/json", status=status, path=self.path)

    def _local_api(self, method, path, query="", body=b""):
        """Handle the isolated local SQLite campaign API. Return False if unrelated."""
        if path == "/local-campaigns":
            if method == "GET":
                self._send_bytes(local_campaigns.admin_page(), "text/html", path=path)
            else:
                self._json_result({"error": {"message": "Method not allowed"}}, 405)
            return True
        media_ref = local_campaigns.parse_media(path)
        if media_ref and method in ("GET", "HEAD"):
            cid, role = media_ref
            media = local_campaigns.campaign_media(cid, role)
            if not media:
                self._json_result({"error": {"message": "Image not found"}}, 404)
            else:
                ctype, filename, data = media
                self._send_bytes(data, ctype, path=path, include_body=method != "HEAD",
                                 extra_headers={"Content-Disposition": f'inline; filename="{filename}"', "X-Content-Type-Options": "nosniff"})
            return True
        if path == "/announcements" and method == "GET":
            # The captured app expects {data: [...]} and treats no announcements
            # as a normal state. The local database has no announcements table.
            self._json_result({"data": []}); return True
        if path == "/auth/identify" and method == "GET":
            # Match the production API's logged-out contract. This does not
            # create a session or weaken access to protected campaign actions.
            self._json_result({"error": {"code": "AUTH_USER_NOT_FOUND", "message": "No local session"}}, 401); return True
        if path in ("/campaigns/geo-regions", "/campaigns/niches") and method == "GET":
            self._json_result(local_campaigns.facets("geo_regions" if path.endswith("geo-regions") else "niches")); return True
        if path in ("/campaigns", "/campaigns/public"):
            if method == "GET":
                try:
                    self._json_result(local_campaigns.list_campaigns(query))
                except Exception as exc:
                    import traceback
                    traceback.print_exc()
                    self._json_result({"error": {"message": str(exc)}}, 500)
                return True
            if method == "POST" and path == "/campaigns":
                try:
                    obj = json.loads(body or b"{}")
                    self._json_result({"data": local_campaigns.create_campaign(obj)}, 201)
                except (ValueError, json.JSONDecodeError) as exc:
                    self._json_result({"error": {"message": str(exc)}}, 400)
                except Exception as exc:
                    self._json_result({"error": {"message": str(exc)}}, 409)
                return True
            self._json_result({"error": {"message": "Method not allowed"}}, 405); return True
        image_match = re.fullmatch(r"/campaigns/([^/]+)/image", path)
        if image_match and method in ("POST", "DELETE"):
            role = (urllib.parse.parse_qs(query).get("role") or ["thumbnail"])[0]
            media_role = "creator" if role in ("creator", "profile", "avatar", "creator-profile") else "thumbnail"
            if method == "DELETE":
                result = local_campaigns.remove_media(image_match.group(1), media_role)
                if result is None: self._json_result({"error": {"message": "Campaign not found"}}, 404)
                else: self._json_result({"data": {"removed": result}})
            else:
                try:
                    ok = local_campaigns.upload_media(image_match.group(1), self.headers.get("Content-Type", "").split(";")[0], self.headers.get("X-Filename", "campaign-image"), body, media_role)
                    if not ok: self._json_result({"error": {"message": "Campaign not found"}}, 404)
                    else:
                        key = "creator_avatar_url" if media_role == "creator" else "thumbnail_url"
                        self._json_result({"data": {key: f"/campaign-media/{image_match.group(1)}/{media_role}"}}, 201)
                except ValueError as exc: self._json_result({"error": {"message": str(exc)}}, 400)
            return True
        cid = local_campaigns.parse_id(path)
        if cid:
            if method == "GET":
                item = local_campaigns.get_campaign(cid)
                self._json_result({"data": item} if item else {"error": {"message": "Campaign not found"}}, 200 if item else 404)
            elif method in ("PUT", "PATCH"):
                try:
                    item = local_campaigns.update_campaign(cid, json.loads(body or b"{}"))
                    self._json_result({"data": item} if item else {"error": {"message": "Campaign not found"}}, 200 if item else 404)
                except (ValueError, json.JSONDecodeError) as exc: self._json_result({"error": {"message": str(exc)}}, 400)
            elif method == "DELETE":
                if local_campaigns.delete_campaign(cid):
                    self.send_response(204); self._cors(); self.send_header("Content-Length", "0"); self.end_headers()
                else: self._json_result({"error": {"message": "Campaign not found"}}, 404)
            else: self._json_result({"error": {"message": "Method not allowed"}}, 405)
            return True
        return False

    def do_POST(self):
        body = self._drain_body()
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        if self._local_api("POST", path, parsed.query, body): return
        if path == "/__diag":
            try:
                self._store_diag(body.decode("utf-8", "replace"))
            except Exception:
                pass
            self.send_response(204)
            self._cors()
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        # Next.js server action (router refresh): replay the captured original
        # response so hydration/refresh completes without console errors.
        if "next-action" in self.headers and ACTION_RESPONSE.is_file():
            payload = ACTION_RESPONSE.read_bytes()
            self._send_bytes(payload, "text/x-component", path="",
                             include_body=True)
            return
        self._send_bytes(b'{"error":"Static mirror: POST not supported"}',
                         "application/json", status=405)

    # ------------------------------------------------------------------ routing
    def _route(self, head_only: bool) -> None:
        parsed = urllib.parse.urlparse(self.path)
        path, query = parsed.path, parsed.query

        if (path.startswith("/campaigns") or path.startswith("/campaign-media/")
                or path == "/local-campaigns" or path in ("/announcements", "/auth/identify")):
            if self._local_api("HEAD" if head_only else "GET", path, query):
                return

        if path == "/_next/image":
            self._handle_image(query, include_body=not head_only)
            return
        if path == "/api/runtime/env":
            fpath = ROOT / "api" / "runtime" / "env"
            if fpath.is_file():
                self._send_bytes(fpath.read_bytes(), "application/json",
                                 path=path, include_body=not head_only)
            else:
                self._send_bytes(b"{}", "application/json", status=404)
            return
        if path == "/__diag":
            if not head_only:
                q = urllib.parse.parse_qs(query)
                payload = (q.get("d") or [""])[0]
                if payload:
                    self._store_diag(payload)
            self.send_response(204)
            self._cors()
            self.send_header("Content-Length", "0")
            self.end_headers()
            return

        # Next.js flight (RSC) requests: ?_rsc=... or RSC: 1 header
        is_rsc = (self.headers.get("RSC") == "1") or ("_rsc" in urllib.parse.parse_qs(query))
        if is_rsc:
            body, ctype = self._get_flight(path, query)
            if body is not None:
                # flights must NEVER be cached by browsers (original sends
                # no-store; stale flights break soft navigation) and MUST carry
                # x-nextjs-deployment-id or the client hard-reloads.
                self._send_bytes(body, ctype, path="", include_body=not head_only,
                                 cache_control="no-store",
                                 extra_headers={"x-nextjs-deployment-id": DEPLOYMENT_ID})
                return
            # no flight available — fall through to HTML

        # Clean-URL routing for extensionless paths (incl. "/")
        if not os.path.splitext(path)[1]:
            f = self._resolve(path)
            if f is not None:
                if f.is_dir():
                    idx = f / "index.html"
                    if idx.is_file():
                        self._send_file(idx, include_body=not head_only)
                        return
                elif not f.exists():
                    alt = Path(str(f) + ".html")
                    if alt.is_file():
                        self._send_file(alt, include_body=not head_only)
                        return

        f = self._resolve(path)
        if f is not None and f.is_file():
            self._send_file(f, include_body=not head_only)
            return
        # fallback: 404 JSON (do not emit HTML error pages)
        self._send_bytes(b'{"error":"Not found"}', "application/json", status=404)

    def _handle_image(self, query: str, include_body: bool) -> None:
        qs = urllib.parse.parse_qs(query)
        src = (qs.get("url") or [""])[0]
        if not src:
            self._send_bytes(b'{"error":"Missing url parameter"}',
                             "application/json", status=400)
            return
        fpath = None
        if src.startswith("/"):
            fpath = safe_path(src)
        elif src.startswith("http"):
            u = urllib.parse.urlparse(src)
            if u.netloc in ("www.clipster.com", "clipster.com",
                            "localhost", f"localhost:{PORT}"):
                fpath = safe_path(u.path)
            else:
                self.send_response(302)
                self._cors()
                self.send_header("Location", src)
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
        else:
            fpath = safe_path("/" + src)
        if fpath and fpath.is_file():
            self._send_file(fpath, include_body=include_body)
        else:
            self._send_bytes(b'{"error":"Image not found"}',
                             "application/json", status=404)

    def log_message(self, fmt, *args):
        sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))


class Server(http.server.ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True
    request_queue_size = 128


if __name__ == "__main__":
    with Server(("0.0.0.0", PORT), Handler) as httpd:
        print(f"Clipster public page: http://0.0.0.0:{PORT}/  (Discover: /discover; root={ROOT})")
        httpd.serve_forever()
