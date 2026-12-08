"""Punch captions: 1-3 word chunks synced to whisper word times. Key word (noun/number) in yellow."""
import re
from engine.lib import *
STOP = set("a an the and or but so to of in on at it its it's is are was this that with up from by for be just now what who who's how".split())
YELLOW = hexc("#ffd83a")
DISPLAY = {"sixty": "60", "three": "3", "eleven": "11", "zero": "0"}

def chunks(words, max_words=3, max_chars=16):
    out, cur = [], []
    for w in words:
        txt = w["w"].strip()
        if not txt: continue
        cur.append(w)
        joined = " ".join(x["w"] for x in cur)
        end_punct = re.search(r"[.!?,…]$", txt)
        if len(cur) >= max_words or len(joined) >= max_chars or end_punct:
            out.append(cur); cur = []
    if cur: out.append(cur)
    res = []
    for i, ch in enumerate(out):
        s = ch[0]["s"]; e = ch[-1]["e"]
        nxt = out[i + 1][0]["s"] if i + 1 < len(out) else e + 0.6
        res.append({"words": [x["w"] for x in ch], "s": s, "e": min(max(e + 0.12, s + 0.35), nxt)})
    return res

def key_index(ws, keys=()):
    clean = [re.sub(r"[^\w']", "", w).lower() for w in ws]
    for i, w in enumerate(clean):
        if w in keys: return i
    for i, w in enumerate(clean):
        if w.isdigit(): return i
    best, bl = None, 0
    for i, w in enumerate(clean):
        if w not in STOP and len(w) > bl: best, bl = i, len(w)
    return best

def draw(c, T, cap_chunks, hide=(), y=1320, size=78, keys=(), upper=True):
    for h0, h1 in hide:
        if h0 <= T <= h1: return
    for ch in cap_chunks:
        if ch["s"] - 0.02 <= T <= ch["e"]:
            ws = [re.sub(r"[“”\"]", "", w) for w in ch["words"]]
            ws = [DISPLAY.get(re.sub(r"[^\w]", "", w).lower(), None) and DISPLAY[re.sub(r"[^\w]", "", w).lower()] + re.sub(r"[\w']", "", w) or w for w in ws]
            ws = [w.upper() if upper else w for w in ws]
            ki = key_index(ch["words"], keys)
            k = back(seg(T, ch["s"] - 0.02, ch["s"] + 4 / 30), 2.2)
            sc = 0.6 + 0.4 * k
            total = sum(measure(w + " ", size) for w in ws) - measure(" ", size)
            x = W / 2 - total * sc / 2
            c.save(); c.translate(W / 2, y); c.scale(sc, sc); c.translate(-W / 2, -y)
            xx = W / 2 - total / 2
            for i, w in enumerate(ws):
                col = YELLOW if i == ki else skia.ColorWHITE
                text(c, w, xx, y, size, fill=col, align="l", sw=size * 0.17, a=clamp(k * 1.5))
                xx += measure(w + " ", size)
            c.restore()
            return
