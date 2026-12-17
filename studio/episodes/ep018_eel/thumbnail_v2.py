"""EP18 thumbnail v2 (chart #42 route-arrow): big bold X-ray fish with the eel still curled in its stomach, fat dashed red escape arrow from the eel to the gill, ring on the gill, slab 'WAY OUT?'."""
from engine.lib import *
from engine import chars, props, thumbkit as K
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); T = 0.6
    props.ep18_xray_bg(c, T)
    x0, y0, sc, rot = 520, 1060, 1.85, -4
    def loc(px, py): return chars.ep18_sleeper_to_world(x0, y0, sc, px, py, rot)
    def eel(c):
        sp = chars.ep18_spine(chars.EP18_ROUTE_IN, 0, 330, T, wig=6, speed=4)
        chars.ep18_eel(c, sp, 26, T, xray=1, glow=1)
    chars.ep18_sleeper(c, x0, y0, sc, T, rot=rot, xray=1, gill=0, look=(.5, .6), inside=eel)
    # bold outline over the X-ray body
    c.save(); c.translate(x0, y0); c.rotate(math.radians(rot)); c.scale(sc, sc)
    body = chars.ep18_sleeper_body()
    c.drawPath(body, P(alpha(hexc("#8fe6ff"), .5), stroke=16, blur=10)); c.drawPath(body, P(hexc("#bff4ff"), stroke=9))
    c.restore()
    gx, gy = loc(*chars.EP18_GILL_EXIT)
    hx, hy = loc(-120, 40)
    # fat dashed escape arrow: eel head -> up and over -> gill
    path = smooth_path([(hx + 10, hy - 20), loc(-60, -70), loc(50, -90), (gx - 70, gy - 70), (gx - 20, gy - 10)], closed=False)
    pe = skia.DashPathEffect.Make([48, 30], 0)
    c.drawPath(path, P(alpha(skia.ColorBLACK, .55), stroke=46, blur=5))
    c.drawPath(path, skia.Paint(AntiAlias=True, Color=hexc("#ff2d3b"), Style=skia.Paint.kStroke_Style, StrokeWidth=30, PathEffect=pe))
    for sg in (-1, 1):
        a = math.atan2(gy - 10 - (gy - 70), gx - 20 - (gx - 70)) + math.pi + sg * .55
        c.drawLine(gx - 20, gy - 10, gx - 20 + 80 * math.cos(a), gy - 10 + 80 * math.sin(a), P(hexc("#ff2d3b"), stroke=32))
    red_ring(c, gx, gy + 10, 170, 1, 0, sw=20)
    K.banner(c, "WAY OUT?", 540, 380, 210, rot=-3, bg=hexc("#f4f1e6"), fg=hexc("#14121c"))
    vignette(c, .45)
    return s.makeImageSnapshot()
