"""EP08 thumbnail 1080x1920: huge flytrap mid-snap, scared fly in the gap, glowing counter 2, red ring on the trigger hair, 3 words."""
from engine.lib import *
from engine import chars, props
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.45
    pal = dict(top=hexc("#1e1430"), mid=hexc("#9a4a24"), low=hexc("#1a240e"), glow=hexc("#ffb85a"), far=hexc("#1c1224"), grass=hexc("#46561e"), ground=hexc("#27330f"))
    props.bog_bg(c, T, pal, blur=16, sun=(260, 900))
    x, y, sc = 540, 1120, 1.5
    with camera(c, 1.0, W / 2, 1000, 0, 0, 0):
        chars.flytrap_plant(c, x, y + 820 * sc, sc, T, open_=.62, head_y=-760, rosette=False, hairs_lit=(1, 2), look=(.1, .5), squint=.55, seed=1)
        chars.fly(c, x + 30 * sc, y + 70 * sc, .8 * sc, T, kick=.6, fear=1, look=(0, -.7), seed=2)
    props.led_counter(c, 870, 760, 1.0, 9, 2, t_change=-9)
    hx, hy = x + 118 * sc, y + 40 * sc + (.42 * 280 * .52 * .62 - 82 * .62) * sc
    red_ring(c, x + 30 * sc, y + 60 * sc, 150, 1, 0, sw=16)
    red_arrow(c, 230, 800, 430, 1110, 1, 0, sw=18)
    text(c, "IT CAN", 420, 380, 190, fill=skia.ColorWHITE, rot=-4)
    text(c, "COUNT!", 430, 580, 230, fill=hexc("#ffd83a"), rot=-4, name="Bangers-Regular.ttf")
    vignette(c, .45)
    return s.makeImageSnapshot()
