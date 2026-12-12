"""Cold open: inside one glass case, a tiny deep-sea fish with a balloon belly; pull out to the moonlit hall; the last case's heart."""
from engine.lib import *
from engine import chars, props
from long_kit import *
import long_kit as K
ABY = dict(top=hexc("#040716"), mid=hexc("#0a1236"), low=hexc("#020208"), glow=hexc("#5ff6ff"), glow2=hexc("#9a6bff"), ridge=hexc("#070a22"))
MBLUR = []

def swallower_meal(T, xray=1.0):
    def meal(c, cx, cy, R):
        pts = chars.ep14_coil_meal(1.0, R, cx, cy)
        if len(pts) > 2: chars.ep14_mackerel(c, pts[::-1], 24, T, xray=xray > .5, seed=3)
    return meal

def abyss_case(c, T, xray=0.0, big=False):
    """Case interior (local box 400x320 centred on 0,0): abyss + swallower with its giant meal."""
    c.drawRect(skia.Rect.MakeXYWH(-200, -160, 400, 320), lin((0, -160), (0, 160), [ABY["mid"], ABY["low"]]))
    for i in range(26):
        r = rng(i); x = (r.random() * 400 - 200 + T * 4 * (r.random() - .5)); y = ((r.random() * 320 + T * 6) % 320) - 160
        c.drawCircle(x, y, .6 + r.random() * 1.2, P(alpha(ABY["glow"], .25 + .3 * r.random())))
    chars.ep14_swallower(c, 8 + 6 * math.sin(T * .9), 6 + 4 * math.sin(T * 1.3), .42, T, belly=1.0, meal=swallower_meal(T, xray), xray=False,
                         swim=.4, glow=1.0, look=(math.cos(T * .8), .3), mood="sly", seed=1)

def setup(TL): pass

def draw(c, T, cc, t_next):
    t0, vo = cc["start"], cc["vo"]
    c2, c3, end = TM["C2"], TM["C3"], cc["end"]
    four = wf("C1", "four"); six = wf("C2", "six"); heart = wf("C3", "heart"); grow = wf("C3", "grow")
    # camera: start deep inside case 4 (the swallower), pull out on C2, glide to case 6 on C3
    cx4, cy = K.case_pos(4); cx6, _ = K.case_pos(5); cy += 24 * CASE_S     # aim at the belly
    zin = 6.6 - .4 * seg(T, 0, c2)                       # slow push-out already moving at frame 0
    z = lerp(zin, 1.0, ease_io(seg(T, c2 - .2, six + .3)))
    z = lerp(z, 2.8, ease_io(seg(T, c3 - .1, heart)))
    fx = lerp(cx4, W / 2, ease_io(seg(T, c2 - .2, six + .3))); fx = lerp(fx, cx6, ease_io(seg(T, c3 - .1, heart)))
    fy = lerp(cy, H / 2 - 40, ease_io(seg(T, c2 - .2, six + .3))); fy = lerp(fy, cy + 30, ease_io(seg(T, c3 - .1, heart)))
    lit = lambda i: 1.0 if i == 4 else smooth(seg(T, six - .2 + i * .12, six + .1 + i * .12))
    def inside(cc_, i):
        if i == 4: abyss_case(cc_, T)
        else: K.mini(K.EXHIBITS[i])(cc_, T)
        if i == 5:   # the last case: heart grows
            g = ease_out(seg(T, grow - .1, grow + .6))
            chars.ep16_heart(cc_, 0, 0, 80 + 40 * g, T, beat=.5 + .5 * math.sin(T * 7), glow=.6 + .4 * g, mood=.5 + .5 * g, flex=g)
    sx, sy = shake(T, four, .3, 10)
    with camera(c, z, fx, fy, dx=sx, dy=sy):
        K.hall_bg(c, T, blur=8, cases=6, lit=lit, case_draw=inside)
        if T >= heart - .1: red_ring(c, cx6, cy, 120, T, heart, sw=10 / max(1, z * .5))
    # flashlight sweep while we're inside the case
    fl = 1 - seg(T, c2 - .2, c2 + .5)
    if fl > 0: flashlight(c, T, W / 2 + 260 * math.sin(T * .9 + .4), H / 2 + 60 * math.sin(T * 1.3), 760, a=.55 * fl)
    # hook (<=5 words), gone by 2.5 s
    if T < 2.5:
        hook(c, T, 1 - seg(T, 2.1, 2.45))
    # red ring on the belly on "four"
    if four - .1 < T < c2:
        red_ring(c, W / 2 + 20, H / 2 + 170, 430, T, four, sw=14)
    flash(c, T, four, .2, peak=.35)

def hook(c, T, a=1.0):
    """'4x ITS LENGTH?!' (x drawn as a path), top third, pulsing."""
    w1, w2 = measure("4", 150), measure("ITS LENGTH?!", 120); gap = 90
    tot = w1 + gap + 24 + w2; x0 = W / 2 - tot / 2; sc = 1 + .03 * math.sin(T * 6)
    c.save(); c.translate(W / 2, 205); c.scale(sc, sc); c.translate(-W / 2, -205)
    text(c, "4", x0 + w1 / 2, 230, 150, fill=YEL, a=a); times_glyph(c, x0 + w1 + gap / 2, 185, 52, a=a)
    text(c, "ITS LENGTH?!", x0 + w1 + gap + 24 + w2 / 2, 225, 120, a=a); c.restore()

def times_glyph(c, x, y, s, a=1.0, col=None):
    """'×' drawn as a path (Lilita One lacks some glyphs)."""
    col = col or YEL
    for sgn in (-1, 1):
        c.drawLine(x - s * .5, y - s * .5 * sgn, x + s * .5, y + s * .5 * sgn, P(alpha(INK, a), stroke=s * .45))
    for sgn in (-1, 1):
        c.drawLine(x - s * .5, y - s * .5 * sgn, x + s * .5, y + s * .5 * sgn, P(alpha(col, a), stroke=s * .22))
