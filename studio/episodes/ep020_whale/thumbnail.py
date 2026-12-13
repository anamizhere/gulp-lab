"""EP20 thumbnail 1080x1920: huge humpback lunging up with its mouth open around a tiny diver, red ring + arrow on the diver,
'SWALLOWED WHOLE?' + a small MYTH? stamp tease. 2-3 words."""
from engine.lib import *
from engine import chars, props
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.4
    props.ep20_ocean_bg(c, T, blur=10)
    bubbles(c, T, (0, 0, W, H), n=20, seed=5, a=.4)
    x, y, sc, rot = 430, 1380, 1.75, -66
    chars.ep20_humpback(c, x, y, sc, T, mouth=.95, pouch=.6, rot=rot, look=(.6, -.7), seed=2,
                        inside=lambda c: chars.ep20_diver(c, 380, 30, .5, T, rot=70, flail=1, worried=1, look=(.6, -.4)))
    a = math.radians(rot); dx, dy = x + sc * (380 * math.cos(a) - 30 * math.sin(a)), y + sc * (380 * math.sin(a) + 30 * math.cos(a))
    red_ring(c, dx, dy, 170, 1, 0, sw=18)
    red_arrow(c, 160, 1350, dx - 130, dy + 150, 1, 0, sw=18)
    text(c, "SWALLOWED", 540, 330, 170, fill=skia.ColorWHITE, rot=-4, name="Bangers-Regular.ttf")
    text(c, "WHOLE?", 540, 540, 240, fill=hexc("#ffd83a"), rot=-3, name="Bangers-Regular.ttf")
    vignette(c, .45)
    return s.makeImageSnapshot()
