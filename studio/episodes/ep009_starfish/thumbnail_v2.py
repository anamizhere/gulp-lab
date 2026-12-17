"""EP09 thumbnail v2 (chart #40 shocked character + 2-word slam): terrified clam, starfish hunched on it, black slab 'NO ESCAPE'."""
from engine.lib import *
from engine import chars, props, thumbkit as K
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.45
    pal = dict(top=hexc("#061430"), mid=hexc("#104070"), low=hexc("#04101e"), far=hexc("#0a2440"), sand=hexc("#3a3a52"), glow=hexc("#9fe7ff"))
    props.seabed_bg(c, T, pal, blur=16, floor=1250)
    g = .5; cs, cy, hs, hy = 1.9, 1330, .86, 905
    with camera(c, 1.55, 540, 1080, 0, 0, 120):
        chars.clam(c, 540, cy, cs, T, gap=g, strain=1.0, fear=1, look=(0, -.9))
        chars.starfish_hump(c, 540, hy, hs, T, pull=1.0, stomach=1.0, look=(.3, .7), mouth="smirk", crack_y=(cy - g * 70 * cs - hy) / hs + 8)
    red_arrow(c, 930, 930, 760, 1180, 1, 0, sw=20)
    K.banner(c, "NO ESCAPE!", 540, 400, 200, rot=-4)
    vignette(c, .45)
    return s.makeImageSnapshot()
