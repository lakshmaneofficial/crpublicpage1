"""Persistent local campaign API for the captured Clipster Discover frontend.

This is a standalone local dataset. It is not connected to Clipster production.
"""
from __future__ import annotations

import json
import os
import re
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qs

ROOT = Path(__file__).resolve().parent
DB_PATH = Path(os.environ.get("CLIPSTER_LOCAL_DB", ROOT / "data" / "campaigns.sqlite3"))
MEDIA_TYPES = {"image/jpeg", "image/png", "image/webp", "image/gif"}
SORTABLE = {"name", "launched_at", "created_at", "updated_at", "rate_per_one_thousand_views", "used_budget_percentage", "is_popular", "max_earnings"}


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(DB_PATH, timeout=15)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA journal_mode=WAL")
    db.execute("PRAGMA foreign_keys=ON")
    db.executescript("""
      CREATE TABLE IF NOT EXISTS campaigns (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        type TEXT NOT NULL,
        status TEXT NOT NULL DEFAULT 'CAMPAIGN_STATUS_ACTIVE',
        payload TEXT NOT NULL,
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL
      );
      CREATE INDEX IF NOT EXISTS campaigns_status_type ON campaigns(status, type);
      CREATE TABLE IF NOT EXISTS campaign_media (
        campaign_id TEXT NOT NULL REFERENCES campaigns(id) ON DELETE CASCADE,
        role TEXT NOT NULL DEFAULT 'thumbnail',
        content_type TEXT NOT NULL,
        filename TEXT NOT NULL,
        body BLOB NOT NULL,
        PRIMARY KEY(campaign_id, role)
      );
    """)
    # Upgrade databases created by the first local backend version, whose media
    # table allowed just one image per campaign.
    columns = {row["name"] for row in db.execute("PRAGMA table_info(campaign_media)")}
    if "role" not in columns:
        db.execute("ALTER TABLE campaign_media RENAME TO campaign_media_legacy")
        db.executescript("""
          CREATE TABLE campaign_media (
            campaign_id TEXT NOT NULL REFERENCES campaigns(id) ON DELETE CASCADE,
            role TEXT NOT NULL DEFAULT 'thumbnail', content_type TEXT NOT NULL,
            filename TEXT NOT NULL, body BLOB NOT NULL,
            PRIMARY KEY(campaign_id, role)
          );
          INSERT INTO campaign_media(campaign_id, role, content_type, filename, body)
            SELECT campaign_id, 'thumbnail', content_type, filename, body FROM campaign_media_legacy;
          DROP TABLE campaign_media_legacy;
        """)
    return db


def unpack(row):
    item = json.loads(row["payload"])
    # Keep sparse manager records safe for the captured campaign detail
    # components, which directly read some collection fields (notably
    # campaign.sounds.length) instead of optional-chaining them.
    for key in ("allowed_platforms", "platforms", "sounds", "geo_rules", "asset_links", "post_examples", "niches"):
        if item.get(key) is None:
            item[key] = []
    item.update(id=row["id"], name=row["name"], title=item.get("title") or row["name"], type=row["type"], category=item.get("category") or row["type"], status=row["status"], created_at=row["created_at"], updated_at=row["updated_at"])
    return item


def values(params, name):
    result = []
    for key in (name, name + "[]", name.replace("[in]", "")):
        result.extend(params.get(key, []))
    return [v for v in result if v]


def list_campaigns(query_string):
    q = parse_qs(query_string, keep_blank_values=False)
    page = max(1, min(int((q.get("page") or ["1"])[0]), 100000))
    limit = max(1, min(int((q.get("limit") or ["20"])[0]), 100))
    clauses, args = [], []
    status = (q.get("status") or [None])[0]
    if status:
        clauses.append("status = ?"); args.append(status)
    types = list(dict.fromkeys(values(q, "type") + values(q, "category")))
    if types and "all" not in types:
        clauses.append("type IN (" + ",".join("?" for _ in types) + ")"); args.extend(types)
    popular = (q.get("is_popular") or [None])[0]
    if popular is not None:
        clauses.append("json_extract(payload, '$.is_popular') = ?")
        args.append(1 if popular.lower() in ("true", "1", "yes") else 0)
    search = (q.get("search") or [""])[0].strip()
    if search:
        clauses.append("(name LIKE ? OR json_extract(payload, '$.description') LIKE ? OR json_extract(payload, '$.brief') LIKE ? OR json_extract(payload, '$.creator_username') LIKE ?)")
        args.extend([f"%{search}%"] * 4)
    where = " WHERE " + " AND ".join(clauses) if clauses else ""
    with connect() as db:
        all_items = [unpack(row) for row in db.execute("SELECT * FROM campaigns" + where, args).fetchall()]
        active = db.execute("SELECT COUNT(*) FROM campaigns WHERE status = 'CAMPAIGN_STATUS_ACTIVE'").fetchone()[0]
    # Local screenshot-reference samples can separate homepage ranking (`is_popular`)
    # from the smaller Featured carousel (`is_featured`). Existing records that do
    # not set is_featured retain the captured API's historical is_popular behavior.
    if popular and popular.lower() in ("true", "1", "yes"):
        all_items = [item for item in all_items if item.get("is_featured", True)]
    platforms = values(q, "allowed_platform[in]") or values(q, "allowed_platform")
    niches = values(q, "niche[in]") or values(q, "niche")
    if platforms:
        all_items = [c for c in all_items if set(platforms).intersection(set(c.get("allowed_platforms") or c.get("platforms") or []))]
    if niches:
        wanted = {_niche_code(value) for value in niches}
        all_items = [c for c in all_items if wanted.intersection({_niche_code(value) for value in (c.get("niches") or [])})]
    sort_keys = (q.get("sortBy") or q.get("sort") or ["created_at"])[0].split(",")
    default_order = (q.get("sortOrder") or ["desc"])[0]
    numeric_fields = {"rate_per_one_thousand_views", "used_budget_percentage", "max_earnings"}
    for key in reversed(sort_keys):
        descending = key.startswith("-") or (not key.startswith("+") and default_order == "desc")
        field = key.lstrip("+-")
        if field in SORTABLE:
            def sort_value(c, field=field):
                value = c.get(field)
                if field in numeric_fields:
                    try:
                        comparable = float(value) if value is not None else 0.0
                    except (TypeError, ValueError):
                        comparable = 0.0
                elif field == "is_popular":
                    comparable = bool(value)
                else:
                    comparable = str(value or "").casefold()
                # Uniform comparable types prevent sparse values (e.g. missing
                # rates) from comparing strings with numbers in Python 3.
                return (value is None, comparable)
            all_items.sort(key=sort_value, reverse=descending)
    total = len(all_items)
    campaigns = all_items[(page - 1) * limit:page * limit]
    return {"data": {"campaigns": campaigns, "total_count_active_campaigns": active}, "metadata": {"total": total, "pagination": {"page": page, "limit": limit, "total_items": total, "total_pages": (total + limit - 1) // limit}}}


def get_campaign(cid):
    with connect() as db:
        row = db.execute("SELECT * FROM campaigns WHERE id=?", (cid,)).fetchone()
    return unpack(row) if row else None


def create_campaign(obj):
    if not isinstance(obj, dict):
        raise ValueError("Campaign JSON object is required.")
    name = obj.get("name") or obj.get("title")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Campaign title is required.")
    kind = obj.get("type") or obj.get("category")
    if not isinstance(kind, str) or not kind.strip():
        raise ValueError("Campaign category is required.")
    cid, stamp = str(obj.get("id") or uuid.uuid4()), now()
    status = str(obj.get("status") or "CAMPAIGN_STATUS_ACTIVE")
    payload = dict(obj)
    for key in ("id", "name", "title", "type", "status"):
        payload.pop(key, None)
    payload["title"] = name.strip()
    payload["category"] = obj.get("category") or kind
    payload.setdefault("is_popular", True)
    payload.setdefault("launched_at", stamp)
    payload.setdefault("description", "")
    payload.setdefault("niches", [])
    payload.setdefault("allowed_platforms", [])
    with connect() as db:
        db.execute("INSERT INTO campaigns(id,name,type,status,payload,created_at,updated_at) VALUES(?,?,?,?,?,?,?)", (cid, name.strip(), kind, status, json.dumps(payload, ensure_ascii=False), stamp, stamp))
        row = db.execute("SELECT * FROM campaigns WHERE id=?", (cid,)).fetchone()
    return unpack(row)


def update_campaign(cid, obj):
    existing = get_campaign(cid)
    if existing is None:
        return None
    if not isinstance(obj, dict):
        raise ValueError("JSON object required.")
    merged = {**existing, **obj}
    name = str(merged.get("name") or merged.get("title") or "").strip()
    kind = str(merged.get("type") or merged.get("category") or "").strip()
    if not name or not kind:
        raise ValueError("Campaign title and category are required.")
    payload = {k: v for k, v in merged.items() if k not in {"id", "name", "type", "status", "created_at", "updated_at"}}
    payload["title"] = name
    stamp = now()
    with connect() as db:
        db.execute("UPDATE campaigns SET name=?,type=?,status=?,payload=?,updated_at=? WHERE id=?", (name, kind, str(merged.get("status") or "CAMPAIGN_STATUS_ACTIVE"), json.dumps(payload, ensure_ascii=False), stamp, cid))
        return unpack(db.execute("SELECT * FROM campaigns WHERE id=?", (cid,)).fetchone())


def delete_campaign(cid):
    with connect() as db:
        cur = db.execute("DELETE FROM campaigns WHERE id=?", (cid,))
        return cur.rowcount > 0


def campaign_media(cid, role="thumbnail"):
    with connect() as db:
        row = db.execute("SELECT content_type,filename,body FROM campaign_media WHERE campaign_id=? AND role=?", (cid, role)).fetchone()
        return tuple(row) if row else None


def upload_media(cid, content_type, filename, body, role="thumbnail"):
    if not get_campaign(cid):
        return False
    role = "creator" if role in ("creator", "profile", "avatar", "creator-profile") else "thumbnail"
    if content_type not in MEDIA_TYPES:
        raise ValueError("Image must be JPEG, PNG, WebP, or GIF.")
    if not body or len(body) > 8 * 1024 * 1024:
        raise ValueError("Image must be between 1 byte and 8 MB.")
    safe = re.sub(r"[^A-Za-z0-9._-]", "_", filename or "campaign-image")[:120]
    with connect() as db:
        db.execute("INSERT INTO campaign_media(campaign_id,role,content_type,filename,body) VALUES(?,?,?,?,?) ON CONFLICT(campaign_id,role) DO UPDATE SET content_type=excluded.content_type,filename=excluded.filename,body=excluded.body", (cid, role, content_type, safe, body))
        row = db.execute("SELECT payload FROM campaigns WHERE id=?", (cid,)).fetchone()
        payload = json.loads(row[0])
        key = "creator_avatar_url" if role == "creator" else "thumbnail_url"
        payload[key] = f"/campaign-media/{cid}/{role}"
        if role == "creator":
            payload["creator_profile_image_url"] = payload[key]
        db.execute("UPDATE campaigns SET payload=?,updated_at=? WHERE id=?", (json.dumps(payload, ensure_ascii=False), now(), cid))
    return True


def remove_media(cid, role="thumbnail"):
    role = "creator" if role in ("creator", "profile", "avatar", "creator-profile") else "thumbnail"
    with connect() as db:
        cur = db.execute("DELETE FROM campaign_media WHERE campaign_id=? AND role=?", (cid, role))
        row = db.execute("SELECT payload FROM campaigns WHERE id=?", (cid,)).fetchone()
        if row is None:
            return None
        payload = json.loads(row[0])
        keys = ("creator_avatar_url", "creator_profile_image_url") if role == "creator" else ("thumbnail_url",)
        for key in keys:
            payload.pop(key, None)
        db.execute("UPDATE campaigns SET payload=?,updated_at=? WHERE id=?", (json.dumps(payload, ensure_ascii=False), now(), cid))
        return cur.rowcount > 0


def _niche_code(value):
    """Stable API-safe code for a niche label entered in the local manager."""
    return re.sub(r"[^a-z0-9]+", "_", str(value).strip().lower()).strip("_")


def facets(field):
    with connect() as db:
        rows = db.execute("SELECT type, payload FROM campaigns").fetchall()
    if field == "niches":
        # The captured client unwraps response.data.data and consumes an object
        # with both `niches` and `creator_types`. Returning a bare array (even
        # nested under `data`) makes its onboarding niche helper call
        # undefined.find(...) and trips the root error boundary on /discover.
        labels = {}
        kinds = {}
        for row in rows:
            payload = json.loads(row["payload"])
            raw = payload.get("niches") or []
            if isinstance(raw, str):
                raw = [raw]
            group = "ugc" if "UGC" in (row["type"] or "").upper() else "clips"
            for value in raw:
                label = str(value).strip()
                code = _niche_code(label)
                if code:
                    labels.setdefault(code, label)
                    kinds.setdefault(group, set()).add(code)
        return {"data": {
            "niches": [{"code": code, "label": label} for code, label in sorted(labels.items())],
            "creator_types": [{"type": kind, "niches": sorted(codes)} for kind, codes in sorted(kinds.items())],
        }}
    result = set()
    for row in rows:
        value = json.loads(row["payload"]).get(field) or []
        if isinstance(value, str):
            value = [value]
        result.update(str(v) for v in value)
    return {"data": sorted(result)}


def parse_id(path):
    match = re.fullmatch(r"/campaigns/([^/]+)", path)
    return match.group(1) if match else None


def parse_media(path):
    match = re.fullmatch(r"/campaign-media/([^/]+)(?:/(thumbnail|creator))?", path)
    return (match.group(1), match.group(2) or "thumbnail") if match else None


def admin_page():
    return (ROOT / "local_campaigns.html").read_bytes()
