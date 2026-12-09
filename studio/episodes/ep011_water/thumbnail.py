"""EP11 thumbnail 1080x1920: huge droplet sub sliding down the glowing throat (GULP-CAM), red ring on the droplet, 3 words."""
from engine.lib import *
from engine import chars, props
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.6
    pal = dict(far=hexc("#14020c"), wall=hexc("#8a1230"), near=hexc("#240410"), rib=hexc("#ff5a6e"), glow=hexc("#7ff4ff"))
    props.ep11_tunnel(c, T, pal, phase=1.3, vp=(560, 880), bend=(.15, 0))
    speed_lines(c, T, 560, 880, n=26, r0=300, r1=1500, color=hexc("#7ff4ff"), a=.45)
    chars.ep11_droplet_sub(c, 510, 1180, 2.0, T, arms_up=1.0, mouth_open=.9, mood=1, look=(0, .2), glow=.6)
    red_ring(c, 510, 1150, 410, 1, 0, sw=18)
    red_arrow(c, 960, 1700, 820, 1480, 1, 0, sw=18)
    text(c, "IN YOUR", 540, 330, 170, fill=skia.ColorWHITE, rot=-4)
    text(c, "BLOOD!", 560, 540, 240, fill=hexc("#ffd83a"), rot=-4, name="Bangers-Regular.ttf")
    vignette(c, .45)
    return s.makeImageSnapshot()
