"""EP16 thumbnail v2 (chart #36 time-lapse pair '7:00 -> 7:00'): small heart 'DAY 0' vs big glowing heart 'DAY 2', pixel '+40%'."""
from engine.lib import *
from engine import chars, props
import math
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.6
    c.drawRect(skia.Rect.MakeWH(W, H), rad((W / 2, 1000), 1300, [hexc("#0a3a24"), hexc("#021a12"), hexc("#000000")], [0, .6, 1]))
    props.scanlines(c, a=.07)
    chars.ep16_heart(c, 330, 640, 170, T, beat=.3, glow=.3, mood=.2, flex=0.0)
    chars.ep16_heart(c, 700, 1230, 300, T, beat=.7, glow=1.0, mood=1.0, flex=1.0)
    text(c, "DAY 0", 330, 400, 130, fill=skia.ColorWHITE, rot=-4, name="Bangers-Regular.ttf")
    text(c, "DAY 2", 880, 900, 130, fill=hexc("#ffd83a"), rot=-3, name="Bangers-Regular.ttf")
    red_arrow(c, 470, 760, 600, 930, 1, 0, sw=22)
    props.ep16_pixel_text(c, "+40%", 540, 1640, 30, col=props.EP16_GOLD, rot=-5)
    red_ring(c, 700, 1230, 350, 1, 0, sw=18)
    vignette(c, .45)
    return s.makeImageSnapshot()
