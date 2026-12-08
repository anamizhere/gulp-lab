"""Upload a finished episode: resumable upload as private with publishAt, thumbnail, verify, optional playlist.
python tools/yt_upload.py <ep> --publish-at 2026-12-12T14:00:00Z [--playlist PLxxx]
Refuses unless the lint passes and the episode QA file says pass. Writes out/<ep>_youtube.json."""
import os, sys, json, argparse, requests, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt_api as y, lint_upload
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")

def upload(ep, publish_at, playlist=None, force=False):
    up = os.path.join(OUT, f"{ep}_upload.md"); mp4 = os.path.join(OUT, f"{ep}.mp4"); th = os.path.join(OUT, f"{ep}_thumbnail.png")
    qa = os.path.join(OUT, f"{ep}_qa.json")
    errs, meta = lint_upload.check(up)
    if errs: sys.exit(f"lint failed: {errs}")
    if not force:
        q = json.load(open(qa))
        if not q.get("pass"): sys.exit(f"QA not passed: {q}")
    rec = os.path.join(OUT, f"{ep}_youtube.json")
    if os.path.exists(rec): sys.exit(f"already uploaded: {open(rec).read()}")
    body = {"snippet": {"title": meta["title"], "description": meta["desc"], "tags": meta["tags"], "categoryId": "24",
                        "defaultLanguage": "en", "defaultAudioLanguage": "en"},
            "status": {"privacyStatus": "private", "publishAt": publish_at, "selfDeclaredMadeForKids": False,
                       "containsSyntheticMedia": False, "embeddable": True, "license": "youtube", "publicStatsViewable": True}}
    size = os.path.getsize(mp4)
    r = requests.post("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
                      headers={**y._h(), "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)}, json=body, timeout=60)
    if r.status_code >= 400: sys.exit(f"init {r.status_code} {r.text[:300]}")
    loc = r.headers["Location"]
    for a in range(5):
        with open(mp4, "rb") as f:
            r = requests.put(loc, headers={**y._h(), "Content-Type": "video/mp4"}, data=f, timeout=600)
        if r.status_code in (200, 201): break
        time.sleep(5 * (a + 1))
    if r.status_code not in (200, 201): sys.exit(f"upload {r.status_code} {r.text[:300]}")
    vid = r.json()["id"]
    json.dump({"id": vid, "publishAt": publish_at, "title": meta["title"]}, open(rec, "w"))
    if os.path.exists(th):
        with open(th, "rb") as f:
            tr = requests.post(f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}", headers={**y._h(), "Content-Type": "image/png"}, data=f, timeout=120)
        print("thumbnail", tr.status_code, tr.text[:150] if tr.status_code >= 400 else "ok")
    if playlist:
        y.post("playlistItems", {"snippet": {"playlistId": playlist, "resourceId": {"kind": "youtube#video", "videoId": vid}}}, part="snippet")
    v = y.video(vid, "snippet,status")
    print("uploaded", vid, v["snippet"]["title"], v["status"]["privacyStatus"], v["status"].get("publishAt"), "cat", v["snippet"]["categoryId"])
    return vid

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("ep"); ap.add_argument("--publish-at", required=True); ap.add_argument("--playlist"); ap.add_argument("--force", action="store_true")
    a = ap.parse_args(); upload(a.ep, a.publish_at, a.playlist, a.force)
