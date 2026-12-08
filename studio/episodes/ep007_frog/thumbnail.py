"""EP07 thumbnail 1080x1920: huge frog face, eyeballs sunk in, cricket legs out of the mouth, red ring, 2 words."""
from engine.lib import *
from engine import chars, props
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.35
    pal = dict(top=hexc("#0b1d3a"), mid=hexc("#134e4a"), low=hexc("#0a2a22"), glow=hexc("#bdf5ff"), reed=hexc("#1f5a3a"), water=hexc("#0e3b45"))
    props.pond_bg(c, T, pal, blur=14)
    with camera(c, 1.3, W / 2, 1000, 0, 0, 150):
        props.lily_pad(c, W / 2 + 40, 1460, 520, T, seed=1)
        chars.frog_front(c, W / 2, 1060, 1.0, T, sink=0.85, legs_out=1.0, throat=.6, look=(.1, .4), cheeks=.6)
    red_ring(c, 262, 1005, 165, 1, 0, sw=16)
    red_arrow(c, 470, 700, 360, 850, 1, 0, sw=18)
    text(c, "EYES", W / 2, 380, 200, fill=skia.ColorWHITE, rot=-4)
    text(c, "GO IN?!", W / 2, 580, 210, fill=hexc("#ffd83a"), rot=-4, name="Bangers-Regular.ttf")
    vignette(c, .45)
    return s.makeImageSnapshot()
