"""EP14 thumbnail v2 (chart #72 mystery 'how?!' with red circle): glowing see-through belly with a fish too big for it, huge 'HOW?!'."""
from engine.lib import *
from engine import chars, props
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.45
    XR = True
    pal = dict(top=hexc("#040716"), mid=hexc("#0a1440"), low=hexc("#020208"), glow=hexc("#5ff6ff"), glow2=hexc("#9a6bff"), ridge=hexc("#070a22"))
    props.ep14_abyss_bg(c, T, pal, blur=16)
    def meal(c, cx, cy, R):
        chars.ep14_mackerel(c, list(reversed(chars.ep14_coil_meal(1.0, R * 1.18, cx, cy, turns=.78))), 46, T, seed=3, look=(.5, .6), xray=False)
    x, y, sc = 560, 1000, 1.7
    sx, sy, R = chars.ep14_swallower(c, x, y, sc, T, rot=-6, belly=1.0, meal=meal, mood="happy", look=(.3, .6), seed=1)
    props.ep14_darkness(c, 540, 1100, 1100, .3)
    r = math.radians(-6); cx = x + sc * (sx * math.cos(r) - sy * math.sin(r)); cy = y + sc * (sx * math.sin(r) + sy * math.cos(r))
    red_ring(c, cx, cy, R * sc * 1.15, 1, 0, sw=20)
    red_arrow(c, 980, 640, 880, 860, 1, 0, sw=20)
    text(c, "HOW?!", 540, 560, 330, fill=hexc("#ffd83a"), rot=-5, name="Bangers-Regular.ttf", sw=34)
    vignette(c, .45)
    return s.makeImageSnapshot()
