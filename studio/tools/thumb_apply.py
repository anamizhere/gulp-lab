"""Apply thumbnail v2 (+ optional new title) to a video via the YouTube API, then read back.
usage: python tools/thumb_apply.py <videoId> <png> [new title]   (snapshot must exist: research/snapshots/2026-12-17_<id>.json)
Only the snippet (title) and the thumbnail change; status (privacy/publishAt/madeForKids) is never sent."""
import os, sys, json, datetime, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt_api as y
vid, png = sys.argv[1], sys.argv[2]; new = sys.argv[3] if len(sys.argv) > 3 else None
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
snap = json.load(open(f"{ROOT}/research/snapshots/2026-12-17_{vid}.json"))
before = y.get("videos", part="snippet,status", id=vid)["items"][0]
assert before["status"]["privacyStatus"] == "private", "unexpected privacy"
if os.path.getsize(png) > 2_000_000: sys.exit("png > 2MB")
with open(png, "rb") as f:
    tr = requests.post(f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}", headers={**y._h(), "Content-Type": "image/png"}, data=f, timeout=120)
if tr.status_code >= 400: sys.exit(f"thumb {tr.status_code} {tr.text[:300]}")
if new and new != before["snippet"]["title"]:
    s = before["snippet"]
    body = {"id": vid, "snippet": {k: s[k] for k in ("title", "description", "categoryId", "tags", "defaultLanguage", "defaultAudioLanguage") if k in s}}
    body["snippet"]["title"] = new
    y.put("videos", body, part="snippet")
after = y.get("videos", part="snippet,status", id=vid)["items"][0]
ok = (after["status"] == before["status"] and after["snippet"]["categoryId"] == before["snippet"]["categoryId"]
      and after["snippet"]["description"] == before["snippet"]["description"] and after["snippet"].get("tags") == before["snippet"].get("tags")
      and after["snippet"]["title"] == (new or before["snippet"]["title"]))
th_url = after["snippet"]["thumbnails"].get("maxres", after["snippet"]["thumbnails"].get("high", {})).get("url")
print(vid, "VERIFIED" if ok else "MISMATCH", "|", after["snippet"]["title"], "|", after["status"]["privacyStatus"], after["status"].get("publishAt"), "| thumb", th_url)
print("changed_at", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%MZ"))
