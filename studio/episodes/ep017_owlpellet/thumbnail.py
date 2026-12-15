"""EP17 thumbnail 1080x1920: huge X-ray owl pellet on a mossy log (skull + bones glowing through), the barn owl peering down, red ring; 3 words."""
from engine.lib import *
from engine import chars, props
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.6
    props.ep17_woods_bg(c, T, props.EP17_PAL_DAWN, blur=16)
    c.save(); c.translate(540, 700); c.scale(1.0, 1.0); c.translate(-540, -700)
    c.drawPath(smooth_path([(-40, 760), (540, 790), (1120, 740)], closed=False), P(hexc("#1a0e08"), stroke=64))
    c.drawPath(smooth_path([(-40, 760), (540, 790), (1120, 740)], closed=False), P(hexc("#6b4a32"), stroke=50))
    c.restore()
    chars.ep17_owl(c, 760, 560, .62, T, look=(-.6, .9), tilt=12, seed=1)
    props.ep17_log(c, 540, 1360, 1500, T)
    props.ep17_pellet(c, 520, 1240, 2.6, T, rot=-6, xray=.6, glow=.4)
    red_ring(c, 520, 1250, 440, 1, 0, sw=18)
    red_arrow(c, 640, 760, 600, 930, 1, 0, sw=18)
    text(c, "AN OWL", 330, 330, 170, fill=skia.ColorWHITE, rot=-4)
    text(c, "COUGHED THIS!", 540, 1640, 150, fill=hexc("#ffd83a"), rot=-3, name="Bangers-Regular.ttf")
    props.ep17_motes(c, T, props.EP17_PAL_DAWN, a=.5)
    vignette(c, .45)
    return s.makeImageSnapshot()
