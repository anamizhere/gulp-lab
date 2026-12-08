"""Gulp Lab characters. Never rewrite an existing character: add new ones / new pose params.
pelican(...)  EP06  brown pelican, side view facing right; pose-driven.
gull(...)     EP06  cheeky gull thief.
fish(...)     EP06  silver anchovy-like fish (generic, wriggles)."""
from engine.lib import *

OUT = hexc("#1d1820")

# ------------------------------------------------------------------ fish
def fish(c, x, y, L, T, rot=0.0, wig=1.0, seed=0, color=None, xray=False, look=1.0):
    """Fish centred at x,y, length L, facing +x (rot in degrees). wig = wriggle amount."""
    color = color or hexc("#9fb8c9")
    c.save(); c.translate(x, y); c.rotate(rot)
    ph = T * 9 + seed
    def bend(u):  # lateral offset along the body, tail moves most
        return math.sin(ph - u * 3.2) * wig * L * 0.06 * (0.25 + u * u)
    top, bot = [], []
    n = 12
    for i in range(n + 1):
        u = i / n; xx = L * (0.5 - u)                     # u=0 nose, u=1 tail root
        th = L * 0.16 * math.sin(math.pi * min(1, u * 1.08) ** 0.8) + 1
        top.append((xx, bend(u) - th)); bot.append((xx, bend(u) + th * 0.9))
    body = smooth_path(top + bot[::-1], closed=True, tension=0.45)
    tx, ty = -L * 0.5, bend(1.0)
    tail = smooth_path([(tx + 4, ty - 4), (tx - L * 0.2, ty - L * 0.16 + bend(1.2)), (tx - L * 0.13, ty + bend(1.1)),
                        (tx - L * 0.2, ty + L * 0.16 + bend(1.2)), (tx + 4, ty + 4)], closed=True, tension=0.3)
    if xray:
        c.drawPath(tail, P(alpha(hexc("#bff3ff"), .35))); c.drawPath(body, P(alpha(hexc("#bff3ff"), .35)))
        c.drawPath(body, P(hexc("#e9fdff"), stroke=5)); c.drawPath(tail, P(hexc("#e9fdff"), stroke=5))
        # spine
        c.drawPath(smooth_path([(L * .38, bend(.1)), (0, bend(.5)), (-L * .45, bend(.95))], closed=False), P(hexc("#ffffff"), stroke=4))
        for k in range(7):
            u = 0.2 + k * 0.1; xx = L * (0.5 - u)
            c.drawLine(xx, bend(u) - L * .08, xx + 6, bend(u) + L * .08, P(alpha(hexc("#ffffff"), .8), stroke=2.5))
        c.restore(); return
    c.drawPath(tail, lin((tx, ty - 40), (tx, ty + 40), [shade(color, -.1), shade(color, -.4)]))
    c.drawPath(tail, P(OUT, stroke=L * 0.025))
    c.drawPath(body, lin((0, -L * .18), (0, L * .18), [hexc("#4f7186"), color, hexc("#eef6fb")], [0, .45, 1]))
    # stripe + scales shimmer
    c.save(); c.clipPath(body, doAntiAlias=True)
    c.drawPath(smooth_path([(L * .45, bend(.05)), (0, bend(.5)), (-L * .5, bend(1))], closed=False),
               P(alpha(hexc("#d8f0ff"), .7), stroke=L * .035))
    sh = 0.5 + 0.5 * math.sin(T * 3 + seed)
    c.drawOval(skia.Rect.MakeXYWH(-L * .2 + sh * L * .2, -L * .1, L * .25, L * .06), P(alpha(skia.ColorWHITE, .5), blur=6))
    c.restore()
    c.drawPath(body, P(OUT, stroke=L * 0.025))
    # gill + fin
    gx = L * 0.3
    c.drawPath(smooth_path([(gx, bend(.2) - L * .09), (gx - L * .04, bend(.2)), (gx, bend(.2) + L * .09)], closed=False), P(alpha(OUT, .7), stroke=L * .018))
    eye(c, L * 0.39, bend(0.1) - L * 0.035, L * 0.055, T, look=(look, 0), blink_seed=seed + 3, iris=hexc("#1c2a38"))
    c.restore()

# ------------------------------------------------------------------ gull
def gull(c, x, y, s, T, flap=0.0, lean=0.0, beak_open=0.0, look=(1, 0), feet=True, seed=0, face=1):
    """Gull standing/hovering; origin at feet. s = scale (1 ≈ 300 px tall). flap 0..1 wings up."""
    c.save(); c.translate(x, y); c.scale(s * face, s); c.rotate(lean)
    white, grey, dark = hexc("#f6f7fb"), hexc("#a9b3c2"), hexc("#26262e")
    if feet:
        for fx in (-22, 18):
            c.drawLine(fx, -70, fx + 4, -6, P(hexc("#e8a33c"), stroke=9))
            c.drawPath(smooth_path([(fx - 18, 0), (fx + 4, -10), (fx + 26, 0)], closed=False), P(hexc("#e8a33c"), stroke=9))
    body = smooth_path([(-120, -150), (-40, -215), (60, -205), (105, -150), (70, -85), (-20, -70), (-95, -100)], tension=.5)
    shaded(c, body, white, rim=hexc("#cfe8ff"), outline=OUT, ow=6)
    # wing (folded or flapping)
    a = -lerp(0, 75, flap) + 6 * math.sin(T * 14) * flap
    c.save(); c.translate(-20, -170); c.rotate(a)
    wing = smooth_path([(10, 0), (-60, -25), (-170, -5), (-200, 18), (-120, 30), (-20, 30)], tension=.5)
    shaded(c, wing, grey, outline=OUT, ow=6, gloss=False)
    tip = smooth_path([(-150, 0), (-200, 18), (-160, 26), (-120, 22)], tension=.4)
    c.drawPath(tip, P(dark)); c.drawCircle(-180, 14, 5, P(white))
    c.restore()
    # head
    hx, hy = 80, -235
    head = blob(hx, hy, 62, 54, n=10)
    shaded(c, head, white, rim=hexc("#cfe8ff"), outline=OUT, ow=6)
    # beak with red spot
    bo = beak_open * 14
    up = smooth_path([(125, hy - 8), (205, hy + 2), (212, hy + 12), (128, hy + 8)], tension=.3)
    lo = smooth_path([(125, hy + 10), (200, hy + 12 + bo), (195, hy + 22 + bo), (128, hy + 22)], tension=.3)
    c.drawPath(lo, P(hexc("#f0c234"))); c.drawPath(lo, P(OUT, stroke=5))
    c.drawPath(up, P(hexc("#ffd23f"))); c.drawPath(up, P(OUT, stroke=5))
    c.drawCircle(188, hy + 16 + bo * .6, 7, P(hexc("#e0352b")))
    # mischievous eye + brow
    eye(c, 96, hy - 10, 19, T, look=look, blink_seed=seed + 7, iris=hexc("#e8c23a"))
    c.drawLine(74, hy - 36, 118, hy - 26, P(OUT, stroke=8))
    c.restore()

# ------------------------------------------------------------------ pelican
PEL = {"body": hexc("#7a6a5a"), "wing": hexc("#8d7d69"), "wing2": hexc("#5c4e42"), "head": hexc("#f3ead6"),
       "crown": hexc("#f1d36e"), "neck": hexc("#5a3b2c"), "bill": hexc("#b4aa9a"), "tip": hexc("#d8743a"),
       "pouch": hexc("#6b6455"), "water": hexc("#3fa7d6")}

def pelican_head(c, T, bill_open=0.0, pouch=0.0, fish_u=None, fish_wig=1.0, water=0.0, xray=False,
                 look=(1, 0), lid=0.0, seed=0, drain=0.0, fish_rot=0.0, fish_scale=1.0, n_fish=1):
    """Head + bill + pouch in local coords: skull centre (0,0), bill points +x (~520 px long).
    pouch 0..1 (balloon depth), water 0..1, fish_u position of fish along pouch (0 tip..1 throat) or None."""
    C = PEL
    jaw = bill_open * 14  # lower jaw rotation (deg)
    depth = lerp(18, 430, ease_out(pouch)) * (1 + 0.04 * math.sin(T * 7) * pouch)
    # --- lower mandible + pouch (rotate together)
    c.save(); c.translate(40, 34); c.rotate(jaw)
    bx0, bx1 = 0, 470
    sag = depth
    pp = [(bx0 - 10, 0), (bx1, 6), (bx1 - 40, 10 + sag * .25), (bx1 * .62, sag * .92), (bx1 * .3, sag),
          (bx0 - 40, sag * .78), (bx0 - 80, sag * .35), (bx0 - 60, 40)]
    pouch_path = smooth_path(pp, tension=.55)
    if xray:
        c.drawPath(pouch_path, P(alpha(hexc("#bff3ff"), .16))); c.drawPath(pouch_path, P(hexc("#e9fdff"), stroke=6))
    else:
        c.drawPath(pouch_path, lin((0, 0), (0, sag + 20), [shade(C["pouch"], .1), C["pouch"], shade(C["pouch"], -.35)]))
    if water > 0:
        c.save(); c.clipPath(pouch_path, doAntiAlias=True)
        wl = lerp(sag + 30, sag * 0.18, water) + 8 * math.sin(T * 5)
        wp = skia.Path(); wp.moveTo(-200, wl)
        for k in range(14): wp.lineTo(-200 + k * 60, wl + 7 * math.sin(T * 6 + k))
        wp.lineTo(700, sag + 100); wp.lineTo(-200, sag + 100); wp.close()
        c.drawPath(wp, lin((0, wl), (0, sag), [alpha(C["water"], .55 if not xray else .35), alpha(shade(C["water"], -.4), .75)]))
        c.restore()
    if fish_u is not None and pouch > 0.15:
        for k in range(n_fish):
            u = clamp(fish_u + k * 0.13)
            fx = lerp(bx1 - 120, bx0 + 20, u); fy = lerp(sag * .45, sag * .55, u) + 10 * math.sin(T * 3 + k)
            c.save(); c.clipPath(pouch_path, doAntiAlias=True) if not xray else None
            fish(c, fx, fy, 230 * fish_scale, T, rot=200 + fish_rot + 6 * math.sin(T * 4 + k), wig=fish_wig, seed=seed + k * 5, xray=xray)
            c.restore()
    if not xray:
        # membrane highlights / stretch lines
        c.save(); c.clipPath(pouch_path, doAntiAlias=True)
        for k in range(5):
            xx = 40 + k * 85
            c.drawPath(smooth_path([(xx, 14), (xx - 15, sag * .5), (xx - 35, sag * .95)], closed=False),
                       P(alpha(skia.ColorWHITE, .07 + .08 * pouch), stroke=5))
        c.drawOval(skia.Rect.MakeXYWH(bx1 * .25, sag * .25, bx1 * .35, sag * .2), P(alpha(skia.ColorWHITE, .18 * pouch), blur=18))
        c.restore()
        c.drawPath(pouch_path, P(OUT, stroke=7))
    # drain: water spilling over the edges of the bill and running down the outside of the pouch
    if drain > 0:
        r = rng(seed + 31)
        for k, (x0, lean) in enumerate(((bx1 - 40, 70), (bx0 + 10, -50))):   # spill at the bill tip and the corner
            L = sag * (0.35 if k == 0 else 0.9) + 560
            pts = [(x0, 4), (x0 + lean * .5 + 8 * math.sin(T * 8 + k), L * .22), (x0 + lean + 12 * math.sin(T * 6 + k * 2), L * .6), (x0 + lean * 1.2, L)]
            p = smooth_path(pts, closed=False)
            for j, (wd, col, aa) in enumerate(((34, hexc("#0d4f73"), .3), (24, hexc("#8fd8ff"), .9), (8, skia.ColorWHITE, .85))):
                w = (wd + 5 * math.sin(T * 11 + k + j)) * drain
                c.drawPath(p, P(alpha(col, aa * drain), stroke=w))
        for k in range(22):
            ph = (T * (1.4 + r.random()) + r.random()) % 1
            x0 = bx1 - 40 + 70 * ph if k % 2 else bx0 + 10 - 50 * ph
            x0 += 30 * (r.random() - .5)
            c.drawCircle(x0, 6 + ph * ph * (sag + 560), 5 + 7 * r.random(), P(alpha(hexc("#d6f3ff"), drain * (1 - ph * .6))))
    # lower mandible rami
    ram = smooth_path([(bx0 - 10, -6), (bx1 + 8, 2), (bx1 + 8, 14), (bx0 - 10, 14)], tension=.2)
    c.drawPath(ram, P(shade(C["bill"], -.15) if not xray else alpha(hexc("#e9fdff"), .5)))
    c.drawPath(ram, P(OUT if not xray else hexc("#e9fdff"), stroke=6))
    c.restore()
    # --- skull
    skull = smooth_path([(-120, 10), (-95, -75), (-10, -112), (70, -88), (112, -30), (92, 42), (10, 70), (-80, 62)], tension=.5)
    if xray:
        c.drawPath(skull, P(alpha(hexc("#bff3ff"), .16))); c.drawPath(skull, P(hexc("#e9fdff"), stroke=6))
    else:
        shaded(c, skull, C["head"], rim=hexc("#fff6c8"), outline=OUT, ow=7)
        c.save(); c.clipPath(skull, doAntiAlias=True)
        c.drawOval(skia.Rect.MakeXYWH(-110, -125, 200, 90), P(alpha(C["crown"], .85), blur=10)); c.restore()
        c.drawPath(skull, P(OUT, stroke=7))
    # --- upper mandible (long, hooked orange tip)
    up = smooth_path([(60, -40), (300, -18), (520, 0), (548, 14), (530, 34), (470, 30), (260, 28), (60, 40)], tension=.35)
    if xray:
        c.drawPath(up, P(alpha(hexc("#e9fdff"), .25))); c.drawPath(up, P(hexc("#e9fdff"), stroke=6))
    else:
        c.drawPath(up, lin((0, -40), (0, 40), [shade(C["bill"], .25), C["bill"], shade(C["bill"], -.25)]))
        c.save(); c.clipPath(up, doAntiAlias=True)
        c.drawRect(skia.Rect.MakeLTRB(470, -40, 600, 60), lin((470, 0), (560, 0), [alpha(C["tip"], 0), C["tip"]]))
        c.drawPath(smooth_path([(90, -14), (300, -4), (500, 10)], closed=False), P(alpha(skia.ColorWHITE, .35), stroke=6))
        c.restore()
        c.drawPath(up, P(OUT, stroke=7))
        # ridge line
        c.drawPath(smooth_path([(80, 8), (300, 14), (520, 18)], closed=False), P(alpha(OUT, .4), stroke=3))
    # eye
    if not xray:
        eye(c, 30, -30, 24, T, look=look, blink_seed=seed + 1, lid=lid, iris=hexc("#d9e6f0"))
        c.drawCircle(30, -30, 33, P(alpha(hexc("#f0a7a0"), .6), stroke=6))  # pink eye-ring
    else:
        c.drawCircle(30, -30, 24, P(hexc("#e9fdff"), stroke=5))

def pelican(c, x, y, s, T, head_rot=0.0, neck=0.5, wing="fold", flap=0.0, body_rot=0.0, xray=False, swallow=None,
            seed=0, neck_fwd=False, show_body=True, **head):
    """Full pelican floating/standing. Origin (x,y) = waterline under body. s scale (1 ≈ 900 px long).
    neck 0..1 (tucked..extended), head_rot deg (neg = tip bill up), wing: fold|dive|spread.
    swallow: dict(u=0..1 along neck, scale) draws fish bulge in neck (GULP-CAM if xray)."""
    C = PEL
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(body_rot)
    bob = 6 * math.sin(T * 2.1 + seed)
    c.translate(0, bob)
    # body
    body = smooth_path([(-430, -60), (-300, -250), (-60, -300), (120, -230), (170, -110), (90, 10), (-200, 30), (-420, 0)], tension=.5)
    if xray:
        c.drawPath(body, P(alpha(hexc("#bff3ff"), .12))); c.drawPath(body, P(hexc("#e9fdff"), stroke=6))
    else:
        shaded(c, body, C["body"], rim=hexc("#ffd9a0"), outline=OUT, ow=7)
        # tail
        c.drawPath(smooth_path([(-400, -60), (-520, -90), (-500, -40), (-420, -10)], tension=.4), P(C["wing2"]))
    # neck: S-curve from body front to head base
    nx0, ny0 = 60, -230
    ext = lerp(0.0, 1.0, neck)
    hx, hy = lerp(150, 250, ext), lerp(-420, -640, ext)
    n_pts = [(nx0, ny0), (lerp(170, 210, ext), lerp(-290, -380, ext)), (lerp(120, 200, ext), lerp(-360, -520, ext)), (hx - 40, hy + 40)]
    if neck_fwd:   # stretched straight forward (dive)
        nx0, ny0 = 120, -170; hx, hy = 470, -190
        n_pts = [(nx0, ny0), (250, -185), (hx - 60, hy + 5)]
    neck_path = smooth_path(n_pts, closed=False)
    bul = None
    if swallow:
        me = skia.PathMeasure(neck_path, False); L = me.getLength()
        u = clamp(swallow.get("u", 0)); fs = swallow.get("scale", 1.0)
        pos, tan = me.getPosTan(L * (1 - u)); ang = math.degrees(math.atan2(tan.y(), tan.x()))
        bul = skia.Path(); bul.addOval(skia.Rect.MakeXYWH(-95 * fs, -72 * fs, 190 * fs, 144 * fs))
        m = skia.Matrix(); m.setRotate(ang); m.postTranslate(pos.x(), pos.y()); bul.transform(m)
    if xray:
        c.drawPath(neck_path, P(alpha(hexc("#bff3ff"), .2), stroke=110)); c.drawPath(neck_path, P(hexc("#e9fdff"), stroke=4))
        if bul is not None:
            c.drawPath(bul, P(alpha(hexc("#bff3ff"), .2)))
            fish(c, pos.x(), pos.y(), 200 * fs, T, rot=ang + 180, wig=0.3, xray=True)
    else:
        c.drawPath(neck_path, P(OUT, stroke=124))
        if bul is not None: c.drawPath(bul, P(OUT, stroke=14))
        c.drawPath(neck_path, P(C["head"], stroke=110))
        if bul is not None: c.drawPath(bul, P(C["head"]))
        c.drawPath(neck_path, P(C["neck"], stroke=52))   # chestnut back-of-neck stripe
        if bul is not None:
            c.save(); c.clipPath(bul, doAntiAlias=True); c.drawPath(bul, rad((pos.x() - 30, pos.y() - 30), 120 * fs, [shade(C["head"], .1), shade(C["head"], -.25)])); c.restore()
        c.save(); c.translate(-30, 10); c.drawPath(neck_path, P(alpha(skia.ColorWHITE, .25), stroke=20)); c.restore()
    # wing
    if not xray:
        c.save(); c.translate(-50, -150)
        if wing == "fold":
            w = smooth_path([(170, -60), (-60, -115), (-330, -70), (-440, 20), (-250, 70), (60, 60)], tension=.5)
            shaded(c, w, C["wing"], outline=OUT, ow=7, gloss=False)
            for k in range(6):  # covert feathers scallops
                xx = 60 - k * 70
                c.drawPath(smooth_path([(xx, -40 + k * 4), (xx - 40, 0 + k * 4), (xx - 70, -30 + k * 6)], closed=False), P(alpha(skia.ColorWHITE, .22), stroke=5))
            c.drawPath(smooth_path([(-300, 30), (-430, 60), (-400, 20)], tension=.4), P(C["wing2"]))
        elif wing == "swept":
            w = smooth_path([(170, -70), (-150, -120), (-520, -60), (-640, -10), (-380, 30), (40, 40)], tension=.5)
            shaded(c, w, C["wing"], outline=OUT, ow=7, gloss=False)
            for k in range(5):
                xx = -380 - k * 55
                c.drawPath(smooth_path([(xx, -60), (xx - 60, -25), (xx - 20, 10)], closed=False), P(C["wing2"], stroke=22))
        else:
            c.rotate(-lerp(5, 60, flap))
            w = smooth_path([(150, -20), (-200, -160), (-560, -170), (-700, -120), (-500, -40), (-160, 40)], tension=.5)
            shaded(c, w, C["wing"], outline=OUT, ow=7, gloss=False)
            for k in range(5):
                xx = -470 - k * 45
                c.drawPath(smooth_path([(xx, -150), (xx - 40, -90), (xx + 10, -60)], closed=False), P(C["wing2"], stroke=26))
        c.restore()
    # head
    c.save(); c.translate(hx, hy); c.rotate(head_rot); c.scale(1.18, 1.18)
    pelican_head(c, T, xray=xray, seed=seed, **head)
    c.restore()
    c.restore()

def pelican_dive(c, x, y, s, T, angle=62, seed=0, xray=False):
    """Plunge-dive: side view, wings swept back, neck stretched, whole bird pitched down by `angle` deg.
    (x,y) = bill tip region centre of rotation is the body."""
    c.save(); c.translate(x, y); c.rotate(angle)
    pelican(c, 0, 0, s, T, head_rot=4, neck=1.0, wing="swept", seed=seed, xray=xray, look=(1, 0.3), bill_open=0, pouch=0, neck_fwd=True)
    c.restore()
