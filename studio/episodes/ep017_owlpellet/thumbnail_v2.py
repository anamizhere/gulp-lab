"""EP17 thumbnail v2 (chart #72/#82 'what's inside?' object close-up): giant pellet on a mossy log, a skull glinting through, red ring."""
from engine.lib import *
from engine import chars, props
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.6
    props.ep17_woods_bg(c, T, props.EP17_PAL_DAWN, blur=18)
    props.ep17_log(c, 540, 1500, 1500, T)
    props.ep17_pellet(c, 540, 1100, 3.6, T, rot=-8, xray=.45, glow=.5)
    red_ring(c, 560, 1090, 520, 1, 0, sw=20)
    red_arrow(c, 130, 600, 300, 830, 1, 0, sw=20)
    text(c, "WHAT'S", 470, 330, 190, fill=skia.ColorWHITE, rot=-4)
    text(c, "INSIDE?", 540, 560, 250, fill=hexc("#ffd83a"), rot=-4, name="Bangers-Regular.ttf")
    props.ep17_motes(c, T, props.EP17_PAL_DAWN, a=.5)
    vignette(c, .45)
    return s.makeImageSnapshot()
