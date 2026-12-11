"""EP14 thumbnail 1080x1920: huge black swallower with a glowing see-through balloon belly and a long fish coiled inside; red ring; 3 words."""
from engine.lib import *
from engine import chars, props
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.45
    pal = dict(top=hexc("#040716"), mid=hexc("#0a1440"), low=hexc("#020208"), glow=hexc("#5ff6ff"), glow2=hexc("#9a6bff"), ridge=hexc("#070a22"))
    props.ep14_abyss_bg(c, T, pal, blur=16)
    def meal(c, cx, cy, R):
        chars.ep14_mackerel(c, chars.ep14_coil_meal(1.0, R, cx, cy), 24, T, seed=3, look=(-.5, .4))
    x, y, sc = 590, 900, 1.6
    sx, sy, R = chars.ep14_swallower(c, x, y, sc, T, rot=-6, belly=1.0, meal=meal, mood="happy", look=(.3, .6), seed=1)
    props.ep14_darkness(c, 540, 1080, 1100, .35)
    r = math.radians(-6); cx = x + sc * (sx * math.cos(r) - sy * math.sin(r)); cy = y + sc * (sx * math.sin(r) + sy * math.cos(r))
    red_ring(c, cx, cy, R * sc * 1.15, 1, 0, sw=18)
    red_arrow(c, 1010, 700, 900, 950, 1, 0, sw=18)
    text(c, "ATE ONE", 520, 360, 170, fill=skia.ColorWHITE, rot=-4)
    text(c, "2× LONGER!", 540, 560, 190, fill=hexc("#ffd83a"), rot=-4, name="Bangers-Regular.ttf")
    vignette(c, .45)
    return s.makeImageSnapshot()
