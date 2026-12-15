"""EP19 thumbnail 1080x1920: huge capsule tumbling down the glowing throat tunnel (GULP-CAM), a mint trail of medicine grains,
red ring + arrow on the capsule, 4 words."""
from engine.lib import *
from engine import chars, props
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.3
    props.ep19_tunnel(c, T, props.EP19_PAL_THROAT, z=4.3, vp=(540, 900), blur=5)
    speed_lines(c, T, 540, 900, n=24, r0=460, r1=1400, color=hexc("#ffc0d0"), a=.35, seed=8)
    for i in range(14):
        chars.ep19_particle(c, 250 + 50 * i, 1500 - 30 * i + 40 * math.sin(i), 10 + i, T)
    chars.ep19_capsule(c, 560, 1080, 1.7, T, rot=-18, look=(.1, -.8), worried=.8, mood=.4, glow=.6)
    red_ring(c, 560, 1080, 560, 1, 0, sw=18)
    red_arrow(c, 170, 1680, 330, 1330, 1, 0, sw=18)
    text(c, "WHERE DOES", 540, 380, 160, fill=skia.ColorWHITE, rot=-4, name="Bangers-Regular.ttf")
    text(c, "IT GO?", 540, 580, 230, fill=hexc("#ffd83a"), rot=-3, name="Bangers-Regular.ttf")
    vignette(c, .45)
    return s.makeImageSnapshot()
