"""EP09 thumbnail 1080x1920: huge masked starfish humped on a scared clam, pink stomach in the crack, red ring on the stomach, 3 words."""
from engine.lib import *
from engine import chars, props
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.45
    pal = dict(top=hexc("#061430"), mid=hexc("#104070"), low=hexc("#04101e"), far=hexc("#0a2440"), sand=hexc("#3a3a52"), glow=hexc("#9fe7ff"))
    props.seabed_bg(c, T, pal, blur=16, floor=1250)
    g = .45; cs, cy, hs, hy = 1.5, 1250, .72, 965
    with camera(c, 1.7, 540, 1080, 0, 0, 200):
        chars.clam(c, 540, cy, cs, T, gap=g, strain=.8, fear=1, look=(0, -.9))
        chars.starfish_hump(c, 540, hy, hs, T, pull=.8, stomach=1.0, look=(.3, .7), mouth="smirk", crack_y=(cy - g * 70 * cs - hy) / hs + 8)
    red_ring(c, 540, 1300, 190, 1, 0, sw=18)
    red_arrow(c, 920, 960, 720, 1190, 1, 0, sw=18)
    text(c, "STOMACH", 520, 380, 200, fill=skia.ColorWHITE, rot=-4, name="Bangers-Regular.ttf")
    text(c, "INSIDE IT!", 540, 590, 190, fill=hexc("#ffd83a"), rot=-4, name="Bangers-Regular.ttf")
    vignette(c, .45)
    return s.makeImageSnapshot()
