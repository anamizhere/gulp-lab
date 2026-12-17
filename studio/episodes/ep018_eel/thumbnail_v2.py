"""EP18 thumbnail v2 (chart #42 'STAY AWAY'-style route arrow): X-ray fish, the eel's glowing route out drawn as a fat dashed red arrow, white slab 'WAY OUT?'."""
from engine.lib import *
from engine import chars, props, thumbkit as K
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.6
    props.ep18_xray_bg(c, T)
    F = (480, 1000, 1.95, -6)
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
    # fat dashed route arrow curving from the belly to the gill
    path = smooth_path([(gx - 380, gy + 420), (gx - 330, gy + 250), (gx - 160, gy + 130), (gx - 40, gy + 70)], closed=False)
    pe = skia.DashPathEffect.Make([50, 34], 0)
    c.drawPath(path, P(alpha(skia.ColorBLACK, .5), stroke=44, blur=5))
    c.drawPath(path, skia.Paint(AntiAlias=True, Color=hexc("#ff2d3b"), Style=skia.Paint.kStroke_Style, StrokeWidth=30, PathEffect=pe))
    red_ring(c, gx - 10, gy + 30, 200, 1, 0, sw=18)
    ex, ey = gx - 40, gy + 70
    for sg in (-1, 1): c.drawLine(ex, ey, ex - 70 * math.cos(.35 + sg * .6) , ey + 70 * math.sin(.35 + sg * .6) * -1 + 0, P(hexc('#ff2d3b'), stroke=30))
    K.banner(c, "WAY OUT?", 540, 380, 210, rot=-3, bg=hexc("#f4f1e6"), fg=hexc("#14121c"))
    vignette(c, .45)
    return s.makeImageSnapshot()
