"""LONG thumbnail v2 (chart #26/#28 iceberg-levels): an iceberg of 'impossible swallows', tiny frog above the waterline,
bigger gulps deeper, black swallower + giant meal at the bottom with a red ring. 1280x720 (drawn 1920x1080)."""
from engine.lib import *
from engine import chars, props
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.45
    # sky above, deep water below
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [hexc("#2a3f78"), hexc("#16295c"), hexc("#0a3a5e"), hexc("#06203a"), hexc("#020a18")], [0, .28, .31, .6, 1]))
    c.drawRect(skia.Rect.MakeXYWH(0, 300, W, 8), P(alpha(skia.ColorWHITE, .5), blur=3))
    # light shafts
    for i, x0 in enumerate((300, 700, 1500)):
        p = skia.Path(); p.moveTo(x0, 308); p.lineTo(x0 + 80, 308); p.lineTo(x0 + 330, H); p.lineTo(x0 - 120, H); p.close()
        c.drawPath(p, P(alpha(hexc("#7fe3ff"), .06)))
    # iceberg: tip above, body below
    tip = smooth_path([(560, 308), (640, 200), (720, 120), (800, 170), (880, 250), (960, 308)], closed=False)
    body = smooth_path([(520, 308), (980, 308), (1130, 520), (1190, 760), (1060, 960), (760, 1060), (480, 980), (360, 780), (400, 520)])
    c.drawPath(body, lin((0, 308), (0, 1060), [hexc("#7fd7ff"), hexc("#2a7fbe"), hexc("#0f3f7a")]))
    c.drawPath(body, P(alpha(hexc("#bff4ff"), .8), stroke=8))
    c.drawPath(tip, P(hexc("#ffffff")))
    # level lines
    for y in (440, 690):
        c.drawLine(380, y, 1140, y, P(alpha(skia.ColorWHITE, .55), stroke=5))
    # level 1: tiny frog above water
    chars.frog_front(c, 760, 232, .27, T, mouth=.4, look=(0, 0), seed=1)
    # level 2: mid starfish
    chars.starfish(c, 760, 590, .62, T, rot=-8, look=(.3, .3), mouth="grin", seed=2)
    # level 3: black swallower with giant coiled meal
    def meal(c, cx, cy, R): chars.ep14_mackerel(c, chars.ep14_coil_meal(1.0, R, cx, cy), 20, T, seed=3, look=(-.5, .4))
    x, y, sc = 770, 800, .58
    sx, sy, R = chars.ep14_swallower(c, x, y, sc, T, rot=-4, belly=1.0, meal=meal, mood="happy", look=(.6, .3), seed=1)
    r = math.radians(-4); cx = x + sc * (sx * math.cos(r) - sy * math.sin(r)); cy = y + sc * (sx * math.sin(r) + sy * math.cos(r))
    red_ring(c, cx, cy, R * sc * 1.15, 1, 0, sw=18)
    # depth arrow + words
    red_arrow(c, 250, 380, 250, 930, 1, 0, sw=26)
    text(c, "DEEPER", 1560, 520, 200, fill=skia.ColorWHITE, rot=-4, name="Bangers-Regular.ttf")
    text(c, "= CRAZIER", 1560, 740, 190, fill=hexc("#ffd83a"), rot=-4, name="Bangers-Regular.ttf")
    vignette(c, .4)
    img = s.makeImageSnapshot()
    out = skia.Surface(1280, 720); out.getCanvas().drawImageRect(img, skia.Rect.MakeWH(1280, 720), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    return out.makeImageSnapshot()
