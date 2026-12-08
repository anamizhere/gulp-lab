"""Frame assembly, parallel video render (segments + concat), stills and contact sheets."""
import os, json, subprocess, math, multiprocessing as mp
import numpy as np, skia
from engine.lib import W, H, FPS, grain, vignette
from engine import captions as CAP

def to_np(img): return img.toarray(colorType=skia.kRGBA_8888_ColorType)
def save_png(img, path): img.save(path, skia.kPNG)

def episode_frame(d, load):
    """Returns f(T)->skia.Image. scenes.py must define draw(c, T, ctx); optional CAPTION_HIDE, MBLUR, CAPTION_KEYS."""
    S = load(d, "scenes")
    TL = json.load(open(os.path.join(d, "build", "timeline.json")))
    caps = CAP.chunks(TL["words"])
    ctx = {"TL": TL, "END": TL["end"], "caps": caps, "d": d}
    if hasattr(S, "setup"): S.setup(ctx)
    hide = getattr(S, "CAPTION_HIDE", [])
    keys = set(getattr(S, "CAPTION_KEYS", ()))
    mblur = getattr(S, "MBLUR", [])
    surf = skia.Surface(W, H)

    def one(T):
        c = surf.getCanvas(); c.clear(skia.ColorBLACK)
        S.draw(c, T, ctx)
        return surf.makeImageSnapshot()

    def f(T):
        END = TL["end"]
        Tm = max(0.0, T - END) if T >= END - 1e-3 else T   # END is rounded to 4 dp: wrap frames/30 too
        n = 1
        for a, b, k in mblur:
            if a <= Tm <= b: n = k
        if n > 1:
            acc = None
            for i in range(n):
                arr = to_np(one(Tm - (i / n) * (1 / FPS) * 0.7)).astype(np.float32)
                acc = arr if acc is None else acc + arr
            img = skia.Image.fromarray((acc / n).astype(np.uint8), colorType=skia.kRGBA_8888_ColorType)
            s2 = skia.Surface(W, H); c = s2.getCanvas(); c.drawImage(img, 0, 0)
        else:
            img = one(Tm); s2 = surf; c = surf.getCanvas()
        # global overlays (not motion-blurred): captions, vignette, grain
        if getattr(S, "VIGNETTE", True): vignette(c, getattr(S, "VIGNETTE_STRENGTH", 0.5))
        if getattr(S, "CAPTIONS", False): CAP.draw(c, Tm, caps, hide=hide, keys=keys)   # owner rule 8 Dec: no narration captions
        if hasattr(S, "overlay"): S.overlay(c, Tm, ctx)
        grain(c, Tm, getattr(S, "GRAIN", 0.045))
        return s2.makeImageSnapshot()
    return f

def _worker(args):
    d, i0, i1, path = args
    import sys, importlib.util
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from build import load
    f = episode_frame(d, load)
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p",
                          "-x264-params", "keyint=30", path], stdin=subprocess.PIPE)
    for i in range(i0, i1):
        p.stdin.write(to_np(f(i / FPS)).tobytes())
    p.stdin.close(); p.wait()
    return path

def render_video(d, frames, out, workers=4):
    bd = os.path.join(d, "build", "seg"); os.makedirs(bd, exist_ok=True)
    n = workers * 3; step = math.ceil(frames / n)
    jobs = [(d, k * step, min(frames, (k + 1) * step), os.path.join(bd, f"s{k:02d}.mp4")) for k in range(n) if k * step < frames]
    with mp.get_context("spawn").Pool(workers) as pool:
        paths = pool.map(_worker, jobs)
    lst = os.path.join(bd, "list.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in paths))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out], check=True)

def contact_sheet(f, ts, path, cols=4, tw=270, th=480):
    rows = math.ceil(len(ts) / cols)
    s = skia.Surface(cols * tw, rows * (th + 30)); c = s.getCanvas(); c.clear(skia.ColorSetRGB(30, 30, 36))
    from engine.lib import font, P
    for i, t in enumerate(ts):
        img = f(t); x, y = (i % cols) * tw, (i // cols) * (th + 30)
        c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw, th), skia.SamplingOptions(skia.FilterMode.kLinear))
        c.drawString(f"{t:.2f}s", x + 8, y + th + 22, font(20), P(skia.ColorWHITE))
    s.makeImageSnapshot().save(path, skia.kPNG)
