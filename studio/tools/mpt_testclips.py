"""Render short code-animated test clips (our engine) for the MoneyPrinterTurbo 'local' assembly test."""
import sys, os, math, subprocess, skia
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine import chars, lib
W, H, FPS = 1080, 1920, 30
def bg(c, top, low):
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [top, low]))
    c.drawRect(skia.Rect(0, 0, W, H), p)
def frog(c, T):
    bg(c, 0xFF0B3D2E, 0xFF04140F)
    m = max(0.0, math.sin(T * 2.2)); chars.frog_front(c, W / 2, H * 0.55, 2.2, T, mouth=m, throat=0.5 + 0.5 * math.sin(T * 4), look=(math.sin(T), 0))
def pelican(c, T):
    bg(c, 0xFF12305A, 0xFF060E1F)
    c.save(); c.translate(W / 2, H * 0.5); c.scale(1.6, 1.6)
    chars.pelican_head(c, T, bill_open=0.5 + 0.5 * math.sin(T * 1.8), pouch=0.5 + 0.5 * math.sin(T * 1.8 - 0.6)); c.restore()
def flytrap(c, T):
    bg(c, 0xFF3A1240, 0xFF12051A)
    o = 0.5 + 0.5 * math.cos(T * 2.0); chars.flytrap_plant(c, W / 2, H * 0.92, 1.3, T, open_=o)
def render(fn, out, secs=3.0):
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", out], stdin=subprocess.PIPE)
    s = skia.Surface(W, H)
    for f in range(int(secs * FPS)):
        T = f / FPS; c = s.getCanvas(); c.clear(0xFF000000); fn(c, T); lib.vignette(c); lib.grain(c, T)
        p.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close(); p.wait()
if __name__ == "__main__":
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for k, fn in enumerate([frog, pelican, flytrap]): render(fn, f"{o}/clip{k}.mp4")
    print(sorted(os.listdir(o)))
