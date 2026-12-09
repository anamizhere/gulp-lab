"""EP10 thumbnail 1080x1920: huge split versus, happy plump cell vs shrivelled seawater cell, glasses, red ring on the shrunk cell, 3 words."""
from engine.lib import *
from engine import chars, props
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.45
    pal = dict(top=hexc("#0b2a3c"), mid=hexc("#9a2a6a"), low=hexc("#ff7a4a"), glow=hexc("#ffc06a"), sea=hexc("#18466a"), sand=hexc("#5a3448"), far=hexc("#160e24"))
    props.beach_race_bg(c, T, pal, blur=16)
    props.versus_split(c, T, 1.0, tilt=6)
    chars.water_cell(c, 270, 980, 1.2, T, plump=1.0, mood=1.0, look=(.6, -.2), seed=1, glow=.5)
    chars.water_cell(c, 790, 1000, 1.25, T, plump=0.05, mood=-1, look=(-.6, .3), seed=4, sweat=1)
    chars.glass_racer(c, 270, 1640, .62, T, kind="fresh", level=.8, mood=.8, look=(.3, -.8), seed=1)
    chars.glass_racer(c, 790, 1640, .62, T, kind="salt", level=.8, mood=-.6, look=(-.3, -.8), seed=3)
    red_ring(c, 790, 1000, 200, 1, 0, sw=16)
    red_arrow(c, 980, 640, 860, 830, 1, 0, sw=18)
    text(c, "SEAWATER", 540, 380, 170, fill=skia.ColorWHITE, rot=-4, name="Bangers-Regular.ttf")
    text(c, "THIRSTIER?!", 540, 560, 170, fill=hexc("#ffd83a"), rot=-4, name="Bangers-Regular.ttf")
    vignette(c, .45)
    return s.makeImageSnapshot()
