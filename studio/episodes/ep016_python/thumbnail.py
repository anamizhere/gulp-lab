"""EP16 thumbnail 1080x1920: huge X-ray python with a glowing, oversized heart, red ring on the heart, pixel +40%, 3 words."""
from engine.lib import *
from engine import chars, props
import math
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.6
    c.drawRect(skia.Rect.MakeWH(W, H), rad((W / 2, 1000), 1300, [hexc("#0a3a24"), hexc("#021a12"), hexc("#000000")], [0, .6, 1]))
    props.scanlines(c, a=.07)
    pts = [(540 + 330 * math.cos(math.pi * (-.5 + 3.1 * i / 63)), 760 + 3.1 * i / 63 * 310) for i in range(64)]
    with camera(c, 1.22, 600, 1040, 0, 0, 40):
        chars.ep16_python(c, pts, 112, T, bulge_u=.64, bulge=.6, xray=1.0, heart=2.1, beat=.4, heart_glow=1.0, gut=1.3, meal=.8, look=(-.6, .3), seed=1)
    # the heart sits at u=.22 of the spine: find its screen position for the ring
    i = int(.22 * 71); hx, hy = 860, 1010
    red_ring(c, 765, 935, 180, 1, 0, sw=18)
    red_arrow(c, 150, 900, 560, 935, 1, 0, sw=20)
    text(c, "HEART", 400, 400, 190, fill=skia.ColorWHITE, rot=-4)
    text(c, "GROWS!", 470, 600, 220, fill=hexc("#ffd83a"), rot=-4, name="Bangers-Regular.ttf")
    props.ep16_pixel_text(c, "+40%", 790, 1380, 22, col=props.EP16_GOLD, rot=-5)
    vignette(c, .45)
    return s.makeImageSnapshot()
