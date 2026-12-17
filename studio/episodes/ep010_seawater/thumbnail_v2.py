"""EP10 thumbnail v2 (chart #24 X vs Y face-off): fresh glass with a green tick vs salty glass with a red X."""
from engine.lib import *
from engine import chars, props, thumbkit as K
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.45
    pal = dict(top=hexc("#0b2a3c"), mid=hexc("#9a2a6a"), low=hexc("#ff7a4a"), glow=hexc("#ffc06a"), sea=hexc("#18466a"), sand=hexc("#5a3448"), far=hexc("#160e24"))
    props.beach_race_bg(c, T, pal, blur=16)
    props.versus_split(c, T, 1.0, tilt=6)
    chars.glass_racer(c, 270, 1560, 1.12, T, kind="fresh", level=.85, mood=1.0, look=(.4, -.5), seed=1)
    chars.glass_racer(c, 810, 1560, 1.12, T, kind="salt", level=.85, mood=-1.0, look=(-.4, -.3), seed=3, tired=.8)
    K.check(c, 270, 560, 120); K.xmark(c, 810, 560, 110)
    text(c, "FRESH", 270, 800, 150, fill=skia.ColorWHITE, rot=-5, name="Bangers-Regular.ttf")
    text(c, "SALT", 810, 800, 190, fill=hexc("#ffd83a"), rot=4, name="Bangers-Regular.ttf")
    c.drawCircle(540, 1000, 92, P(alpha(skia.ColorBLACK, .5), blur=10)); c.drawCircle(540, 1000, 86, P(hexc("#14121c"))); c.drawCircle(540, 1000, 86, P(hexc("#ffd83a"), stroke=8))
    text(c, "VS", 540, 1038, 100, fill=skia.ColorWHITE, name="Bangers-Regular.ttf")
    vignette(c, .45)
    return s.makeImageSnapshot()
