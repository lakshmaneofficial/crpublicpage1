#!/usr/bin/env python3
"""
Local preview server for the extracted Clipster Music site (live-experience mirror).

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
import urllib.request
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "site"
RSC_DIR = Path(__file__).resolve().parent / "rsc"
RSC_CACHE = Path(__file__).resolve().parent / "rsc_cache"
LIVE_ORIGIN = "https://www.clipster.com"
# Next client REJECTS flight responses missing this header (hard-reload fallback):
#   (res.headers.get('x-nextjs-deployment-id') ?? flight.b) !== getNavigationBuildId()
# Value must equal the build id embedded in the served HTML (the dpl id).
DEPLOYMENT_ID = "772f3f644158ec01373ddd7ebd0ed9179bc84d14"
ACTION_RESPONSE = Path(__file__).resolve().parent / "raw" / "live_action_music.response"
DIAG_LOG = Path(__file__).resolve().parent / "verification" / "diag_log.jsonl"
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
DIAG_ENABLED = os.environ.get("CLIPSTER_DIAG", "1") != "0"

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
        # serve-time diagnostic beacon (HTML only; disk files stay byte-exact)
        if DIAG_ENABLED and include_body and ctype.startswith("text/html") and b"<head>" in data:
            data = data.replace(b"<head>", b"<head>" + BEACON, 1)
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
        """Return (bytes, content-type) for a flight request.

        The original server computes the body per (path, state-tree, prefetch
        flag): delta flights for navigation, tiny skeletons for prefetches.
        Strategy: serve from local disk cache when present (offline-fast),
        otherwise proxy the exact request to the live original and cache it.
        """
        tree = self.headers.get("Next-Router-State-Tree", "")
        prefetch = self.headers.get("Next-Router-Prefetch", "")
        next_url = self.headers.get("Next-Url", "")
        sig = "|".join([path, tree, prefetch, next_url])
        key = hashlib.md5(sig.encode()).hexdigest()
        cached = RSC_CACHE / f"{key}.rsc"
        if cached.is_file():
            data = cached.read_bytes()
            print(f"RSC-SERVE path={path} src=cache sz={len(data)} "
                  f"md5={hashlib.md5(data).hexdigest()[:10]} tree_len={len(tree)}",
                  file=sys.stderr, flush=True)
            return data, "text/x-component"

        # fall back to the bare per-route capture (offline best effort)
        rel = "index" if path in ("/", "") else path.lstrip("/")
        bare = RSC_DIR / (rel + ".rsc")

        # proxy to the live original with identical semantics
        if path.startswith("/") and ".." not in path and not path.startswith("//"):
            url = LIVE_ORIGIN + path + ("?" + query if query else "")
            hdrs = {
                "User-Agent": ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                               "Chrome/126.0 Safari/537.36"),
                "RSC": "1",
                "Accept": "*/*",
            }
            if tree:
                hdrs["Next-Router-State-Tree"] = tree
            if prefetch:
                hdrs["Next-Router-Prefetch"] = prefetch
            if next_url:
                hdrs["Next-Url"] = next_url
            import time as _time
            body = None
            ctype = ""
            for attempt in range(3):
                try:
                    req = urllib.request.Request(url, headers=hdrs)
                    with urllib.request.urlopen(req, timeout=25) as resp:
                        body = resp.read()
                        ctype = resp.headers.get("Content-Type", "text/x-component")
                    break
                except Exception as e:
                    last_err = e
                    print(f"RSC proxy attempt {attempt+1} failed for {path}: {e}",
                          file=sys.stderr, flush=True)
                    _time.sleep(0.6 * (attempt + 1))
            else:
                body = None
                print(f"RSC proxy gave up for {path}: {last_err}",
                      file=sys.stderr, flush=True)
            try:
                if body is not None and "x-component" in ctype and len(body) < 2_000_000:
                    try:
                        RSC_CACHE.mkdir(parents=True, exist_ok=True)
                        tmp = cached.with_suffix(".tmp")
                        tmp.write_bytes(body)
                        tmp.replace(cached)
                        (RSC_CACHE / f"{key}.json").write_text(
                            json.dumps({"path": path, "tree": tree[:120],
                                        "prefetch": prefetch, "size": len(body)}))
                    except OSError:
                        pass
                    print(f"RSC-SERVE path={path} src=proxy sz={len(body)} "
                          f"md5={hashlib.md5(body).hexdigest()[:10]} tree_len={len(tree)}",
                          file=sys.stderr, flush=True)
                    return body, "text/x-component"
            except Exception as e:
                print(f"RSC proxy failed for {path}: {e}", file=sys.stderr, flush=True)

        if bare.is_file():
            data = bare.read_bytes()
            print(f"RSC-SERVE path={path} src=BARE-FALLBACK sz={len(data)} "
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

    def do_POST(self):
        body = self._drain_body()
        path = urllib.parse.urlparse(self.path).path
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
        print(f"Clipster live-experience mirror: http://0.0.0.0:{PORT}/music  (root={ROOT})")
        httpd.serve_forever()
