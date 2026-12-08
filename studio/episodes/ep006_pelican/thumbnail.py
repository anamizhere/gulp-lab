"""EP06 thumbnail 1080x1920: huge pouch with fish, red ring, 2 words."""
from engine.lib import *
from engine import chars, props
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.35
    pal = dict(top=hexc("#1d2b64"), mid=hexc("#f4845f"), low=hexc("#f7b267"), sea=hexc("#2a6f97"), sea2=hexc("#0b2545"), glow=hexc("#ffd6a5"))
    props.sky_sea(c, T, pal, horizon=1050, blur=12)
    with camera(c, 1.5, 470, -380, 0, 0, 120):
        props.waves(c, T * .7, -70, pal["sea"], amp=18, wl=320, a=.6, foam=False, h=2400, x0=-3000, x1=3000)
        chars.pelican(c, 0, 0, 1.0, T, neck=0.9, head_rot=-4, pouch=1.0, water=.85, fish_u=.35, fish_wig=1.4, drain=.8, look=(.6, .6), fish_scale=1.3)
        props.waves(c, T, 40, pal["sea"], amp=22, wl=280, a=.92, h=2400, x0=-3000, x1=3000)
    red_ring(c, 600, 1060, 260, 1, 0, sw=16)
    red_arrow(c, 960, 1500, 790, 1230, 1, 0, sw=18)
    text(c, "FISHING", W / 2, 360, 190, fill=skia.ColorWHITE, rot=-4)
    text(c, "NET?", W / 2, 560, 230, fill=hexc("#ffd83a"), rot=-4, name="Bangers-Regular.ttf")
    vignette(c, .45)
    return s.makeImageSnapshot()
