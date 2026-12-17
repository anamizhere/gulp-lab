"""EP08 thumbnail v2 (chart #30 hand-drawn guess annotation): flytrap + scared fly, chalk touch tally 1-5 with the 2 circled in red, 'SNAPS AT...?'."""
from engine.lib import *
from engine import chars, props
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.45
    pal = dict(top=hexc("#1e1430"), mid=hexc("#9a4a24"), low=hexc("#1a240e"), glow=hexc("#ffb85a"), far=hexc("#1c1224"), grass=hexc("#46561e"), ground=hexc("#27330f"))
    props.bog_bg(c, T, pal, blur=16, sun=(260, 900))
    x, y, sc = 540, 1250, 1.35
    with camera(c, 1.0, W / 2, 1000, 0, 0, 0):
        chars.flytrap_plant(c, x, y + 820 * sc, sc, T, open_=.62, head_y=-760, rosette=False, hairs_lit=(1, 2), look=(.1, .5), squint=.55, seed=1)
        chars.fly(c, x + 30 * sc, y + 70 * sc, .75 * sc, T, kick=.6, fear=1, look=(0, -.7), seed=2)
    # chalkboard strip with the touch tally
    c.save(); c.translate(540, 640); c.rotate(math.radians(-2))
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-470, -105, 940, 210), 28, 28)
    c.drawRRect(rr, P(alpha(skia.ColorBLACK, .5), blur=14)); c.drawRRect(rr, P(hexc("#1f3b2c"))); c.drawRRect(rr, P(hexc("#c9a46a"), stroke=14))
    for i in range(5):
        text(c, str(i + 1), -360 + i * 180, 55, 160, fill=hexc("#f4f1e6"), stroke=hexc("#0d1a12"), sw=4, name="Bangers-Regular.ttf", rot=(-5, 4, -3, 5, -4)[i], shadow=False)
    c.restore()
    red_ring(c, 540 - 360 + 180 * 1 - 0, 640 - 8, 100, 1, 0, sw=16)
    red_arrow(c, 920, 960, 720, 1130, 1, 0, sw=18)
    text(c, "SNAPS AT", 520, 330, 200, fill=skia.ColorWHITE, rot=-4, name="Bangers-Regular.ttf")
    text(c, "WHICH ONE?", 540, 1650, 190, fill=hexc("#ffd83a"), rot=-3, name="Bangers-Regular.ttf")
    vignette(c, .45)
    return s.makeImageSnapshot()
