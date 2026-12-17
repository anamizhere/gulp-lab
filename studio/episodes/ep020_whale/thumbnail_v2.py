"""EP20 thumbnail v2 (chart #22 scale comparison tiny vs giant): enormous humpback mouth filling the frame, one tiny diver far below, big '?' and a TINY tag."""
from engine.lib import *
from engine import chars, props
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.4
    props.ep20_ocean_bg(c, T, blur=10)
    bubbles(c, T, (0, 0, W, H), n=16, seed=5, a=.4)
    x, y, sc, rot = 600, 1650, 2.0, -62
    chars.ep20_humpback(c, x, y, sc, T, mouth=1.0, pouch=.7, rot=rot, look=(.6, -.7), seed=2)
    chars.ep20_diver(c, 160, 1300, .42, T, rot=0, flail=.6, worried=1, look=(.6, -.4))
    red_ring(c, 160, 1300, 120, 1, 0, sw=16)
    red_arrow(c, 340, 1090, 220, 1210, 1, 0, sw=18)
    text(c, "TINY", 230, 980, 150, fill=skia.ColorWHITE, rot=-5, name="Bangers-Regular.ttf")
    text(c, "?", 620, 560, 560, fill=hexc("#ffd83a"), rot=-5, name="Bangers-Regular.ttf", sw=44)
    vignette(c, .45)
    return s.makeImageSnapshot()
