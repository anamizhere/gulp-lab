"""EP18 thumbnail 1080x1920: huge X-ray dark sleeper, the glowing eel's tail bursting out of the gill, green EXIT sign, red ring + arrow; 3 words."""
from engine.lib import *
from engine import chars, props
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.6
    props.ep18_xray_bg(c, T)
    F = (470, 1060, 1.55, -6)
    p = 331 + 190
    def eel(c, clip):
        sp = chars.ep18_spine(chars.EP18_ROUTE_ESC, p - 300, p, T, wig=14, speed=9)
        if clip:
            pa = skia.Path(); pts = [(196, 20), (206, 700), (-900, 700), (-900, 467)]; pa.moveTo(*pts[0])
            for q in pts[1:]: pa.lineTo(*q)
            pa.close(); c.save(); c.clipPath(pa, doAntiAlias=True)
        chars.ep18_eel(c, sp, 22, T, xray=1, glow=1)
        if clip: c.restore()
    chars.ep18_sleeper(c, *F[:3], T, rot=F[3], xray=1, gill=1, look=(.5, .6), inside=lambda c: eel(c, False), outside=lambda c: eel(c, True))
    gx, gy = chars.ep18_sleeper_to_world(*F[:3], 186, 90, F[3])
    red_ring(c, gx - 20, gy + 40, 200, 1, 0, sw=18)
    props.ep18_exit_sign(c, 300, 1560, .9, T, lit=1, arrow=1, rot=-6)
    red_arrow(c, 470, 1500, gx - 80, gy + 150, 1, 0, sw=18)
    text(c, "IT ESCAPED", 540, 360, 170, fill=skia.ColorWHITE, rot=-4)
    text(c, "THE FISH!", 540, 540, 190, fill=hexc("#ffd83a"), rot=-3, name="Bangers-Regular.ttf")
    vignette(c, .45)
    return s.makeImageSnapshot()
