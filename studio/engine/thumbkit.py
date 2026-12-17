"""Thumbnail helpers (v2 experiment, 17 Dec): code-drawn glyphs lacking in Lilita/Bangers, banners, split tints."""
from engine.lib import *

def xmark(c, x, y, r, col=None, sw=None):
    col = col or hexc("#ff2d3b"); sw = sw or r * .38
    for a, b in (((-1, -1), (1, 1)), ((-1, 1), (1, -1))):
        c.drawLine(x + a[0] * r, y + a[1] * r, x + b[0] * r, y + b[1] * r, P(alpha(skia.ColorBLACK, .5), stroke=sw + 14, blur=4))
    for a, b in (((-1, -1), (1, 1)), ((-1, 1), (1, -1))):
        c.drawLine(x + a[0] * r, y + a[1] * r, x + b[0] * r, y + b[1] * r, P(col, stroke=sw))

def check(c, x, y, r, col=None, sw=None):
    col = col or hexc("#2cf07a"); sw = sw or r * .38
    pts = [(x - r, y), (x - r * .25, y + r * .75), (x + r, y - r * .8)]
    p = skia.Path(); p.moveTo(*pts[0]); p.lineTo(*pts[1]); p.lineTo(*pts[2])
    c.drawPath(p, P(alpha(skia.ColorBLACK, .5), stroke=sw + 14, blur=4)); c.drawPath(p, P(col, stroke=sw))

def banner(c, s, x, y, size, rot=-3, bg=None, fg=skia.ColorWHITE, name="LilitaOne-Regular.ttf", pad=40):
    """Solid slab with big text (chart #40 style)."""
    w = measure(s, size, name) + pad * 2; h = size * 1.25
    c.save(); c.translate(x, y); c.rotate(math.radians(rot))
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h * .62, w, h), 18, 18)
    c.drawRRect(rr, P(alpha(skia.ColorBLACK, .5), blur=14)); c.drawRRect(rr, P(bg or hexc("#0b0b10"))); c.drawRRect(rr, P(hexc("#ffd83a"), stroke=8))
    text(c, s, 0, size * .32, size, fill=fg, stroke=None, sw=0, name=name, shadow=False)
    c.restore()

def tint_halves(c, left, right, x=W / 2, a=.22):
    c.drawRect(skia.Rect.MakeXYWH(0, 0, x, H), P(alpha(left, a))); c.drawRect(skia.Rect.MakeXYWH(x, 0, W - x, H), P(alpha(right, a)))
    c.drawRect(skia.Rect.MakeXYWH(x - 6, 0, 12, H), P(alpha(skia.ColorWHITE, .9)))
