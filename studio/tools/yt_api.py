"""Minimal YouTube Data/Analytics API client (owner OAuth via env vars).
Never prints tokens. Credentials: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN_Gulp."""
import os, json, requests

_TOKEN = None
API = "https://www.googleapis.com/youtube/v3"

def token():
    global _TOKEN
    if _TOKEN:
        return _TOKEN
    r = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id": os.environ["YT_CLIENT_ID"],
        "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN_Gulp"],
        "grant_type": "refresh_token"}, timeout=30)
    r.raise_for_status()
    _TOKEN = r.json()["access_token"]
    return _TOKEN

def _h():
    return {"Authorization": f"Bearer {token()}"}

def get(path, **params):
    r = requests.get(f"{API}/{path}", headers=_h(), params=params, timeout=60)
    if r.status_code >= 400:
        raise RuntimeError(f"GET {path} {r.status_code}: {r.text[:500]}")
    return r.json()

def put(path, body, **params):
    r = requests.put(f"{API}/{path}", headers=_h(), params=params, json=body, timeout=60)
    if r.status_code >= 400:
        raise RuntimeError(f"PUT {path} {r.status_code}: {r.text[:500]}")
    return r.json()

def post(path, body, **params):
    r = requests.post(f"{API}/{path}", headers=_h(), params=params, json=body, timeout=60)
    if r.status_code >= 400:
        raise RuntimeError(f"POST {path} {r.status_code}: {r.text[:500]}")
    return r.json()

def video(vid, parts="snippet,status"):
    items = get("videos", part=parts, id=vid).get("items", [])
    return items[0] if items else None

def analytics(**params):
    r = requests.get("https://youtubeanalytics.googleapis.com/v2/reports", headers=_h(), params=params, timeout=60)
    if r.status_code >= 400:
        raise RuntimeError(f"analytics {r.status_code}: {r.text[:500]}")
    return r.json()

BAD = ["SOURCES_TO_ADD", "two sentences", "TODO", "<"]
def lint_text(s):
    return [b for b in BAD if b in s]
