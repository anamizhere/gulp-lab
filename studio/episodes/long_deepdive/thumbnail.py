"""LONG thumbnail 1280x720 (drawn at 1920x1080, scaled): huge black swallower with its giant coiled meal (left), the python's
glowing X-ray heart (right), red ring + arrow, 3 words."""
from engine.lib import *
from engine import chars, props
import long_kit as K
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.45
    pal = dict(top=hexc("#040716"), mid=hexc("#0c1646"), low=hexc("#020208"), glow=hexc("#5ff6ff"), glow2=hexc("#9a6bff"), ridge=hexc("#070a22"))
    props.ep14_abyss_bg(c, T, pal, blur=16)
    c.drawRect(skia.Rect.MakeXYWH(1180, 0, 740, H), lin((1180, 0), (1920, 0), [alpha(hexc("#3a0a1e"), 0), alpha(hexc("#3a0a1e"), .95)]))
    def meal(c, cx, cy, R):
        chars.ep14_mackerel(c, chars.ep14_coil_meal(1.0, R, cx, cy), 24, T, seed=3, look=(-.5, .4))
    x, y, sc = 600, 470, 1.55
    sx, sy, R = chars.ep14_swallower(c, x, y, sc, T, rot=-6, belly=1.0, meal=meal, mood="happy", look=(.6, .3), seed=1)
    r = math.radians(-6); cx = x + sc * (sx * math.cos(r) - sy * math.sin(r)); cy = y + sc * (sx * math.sin(r) + sy * math.cos(r))
    red_ring(c, cx, cy, R * sc * 1.12, 1, 0, sw=20)
    chars.ep16_heart(c, 1560, 640, 200, T, beat=.8, glow=1.0, mood=1.0, flex=1.0)
    text(c, "+40%", 1560, 980, 150, fill=hexc("#ffd83a"), rot=-5, name="Bangers-Regular.ttf")
    red_arrow(c, 1250, 200, 1080, 420, 1, 0, sw=20)
    text(c, "6 IMPOSSIBLE", 1460, 190, 120, fill=skia.ColorWHITE, rot=-3)
    text(c, "GULPS", 1540, 360, 170, fill=hexc("#ffd83a"), rot=-3, name="Bangers-Regular.ttf")
    vignette(c, .4)
    img = s.makeImageSnapshot()
    out = skia.Surface(1280, 720); out.getCanvas().drawImageRect(img, skia.Rect.MakeWH(1280, 720), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    return out.makeImageSnapshot()
