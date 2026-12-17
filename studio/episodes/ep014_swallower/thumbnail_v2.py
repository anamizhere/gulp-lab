"""EP14 thumbnail v2 (chart #72 mystery 'how?!' with red circle): glowing see-through belly with a fish too big for it, huge 'HOW?!'."""
from engine.lib import *
from engine import chars, props
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.45
    XR = True
    pal = dict(top=hexc("#040716"), mid=hexc("#0a1440"), low=hexc("#020208"), glow=hexc("#5ff6ff"), glow2=hexc("#9a6bff"), ridge=hexc("#070a22"))
    props.ep14_abyss_bg(c, T, pal, blur=16)
    def meal(c, cx, cy, R):
        n = 60; pts = []
        for i in range(n):
            a = math.radians(165 - 215 * i / (n - 1)); pts.append((cx + R * .86 * math.cos(a), cy + R * .62 * math.sin(a) + R * .1))
        chars.ep14_mackerel(c, pts, 52, T, seed=3, look=(.5, .6), xray=False)
        for k in range(5, 52, 3):   # scales: small arcs along the body
            x0, y0 = pts[k]; x1, y1 = pts[k + 1]; ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
            c.drawArc(skia.Rect.MakeXYWH(x0 - 13, y0 - 13, 26, 26), ang + 90, 160, False, P(alpha(skia.ColorWHITE, .55), stroke=3))
    x, y, sc = 560, 1000, 1.7
    sx, sy, R = chars.ep14_swallower(c, x, y, sc, T, rot=-6, belly=1.0, meal=meal, mood="happy", look=(.3, .6), seed=1, skin=1.0)
    props.ep14_darkness(c, 540, 1100, 1100, .3)
    r = math.radians(-6); cx = x + sc * (sx * math.cos(r) - sy * math.sin(r)); cy = y + sc * (sx * math.sin(r) + sy * math.cos(r))
    red_ring(c, cx, cy, R * sc * 1.15, 1, 0, sw=20)
    red_arrow(c, 980, 640, 880, 860, 1, 0, sw=20)
    text(c, "HOW?!", 540, 560, 330, fill=hexc("#ffd83a"), rot=-5, name="Bangers-Regular.ttf", sw=34)
    vignette(c, .45)
    return s.makeImageSnapshot()
