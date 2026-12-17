"""EP09 thumbnail v2 (chart #40 shocked character + 2-word slam): clear 5-armed starfish wrapped over a terrified clam, pink stomach tube in the crack, slab 'NO ESCAPE!'."""
from engine.lib import *
from engine import chars, props, thumbkit as K
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.45
    pal = dict(top=hexc("#061430"), mid=hexc("#104070"), low=hexc("#04101e"), far=hexc("#0a2440"), sand=hexc("#3a3a52"), glow=hexc("#9fe7ff"))
    props.seabed_bg(c, T, pal, blur=16, floor=1350)
    chars.clam(c, 540, 1460, 1.75, T, gap=.42, strain=1.0, fear=1, look=(0, -.9))
    # pink stomach tube from the star's middle down into the crack
    tube = smooth_path([(540, 1010), (548, 1150), (536, 1290), (540, 1350)], closed=False)
    c.drawPath(tube, P(alpha(skia.ColorBLACK, .4), stroke=92, blur=6)); c.drawPath(tube, P(hexc("#7a1f45"), stroke=82)); c.drawPath(tube, P(hexc("#ff8aa8"), stroke=64))
    c.drawPath(tube, P(alpha(skia.ColorWHITE, .35), stroke=14))
    chars.starfish(c, 540, 1000, 1.9, T, rot=-6, look=(.2, .6), mouth="smirk", wiggle=1.0, seed=2)
    red_ring(c, 540, 1330, 150, 1, 0, sw=18)
    red_arrow(c, 930, 1010, 760, 1250, 1, 0, sw=20)
    K.banner(c, "NO ESCAPE!", 540, 400, 200, rot=-4)
    vignette(c, .45)
    return s.makeImageSnapshot()
