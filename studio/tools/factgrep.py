"""Fetch a URL (or read a saved file) and print sentences matching keywords. Usage: factgrep.py URL kw1 kw2 ..."""
import sys, re, requests, hashlib, os, html
url, kws = sys.argv[1], sys.argv[2:]
fn = "page_" + hashlib.md5(url.encode()).hexdigest()[:8] + ".txt"
if not os.path.exists(fn):
    r = requests.get(url, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}, timeout=40)
    t = re.sub(r"(?is)<(script|style).*?</\1>", " ", r.text)
    t = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)))
    open(fn, "w").write(f"{r.status_code} {url}\n{t}")
t = open(fn).read()
print(t.split("\n")[0], len(t))
for s in re.split(r"(?<=[.!?])\s+", t):
    if any(k.lower() in s.lower() for k in kws) and len(s) < 600:
        print(" -", s.strip()[:400])
