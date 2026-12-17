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

# ------------------------------------------------------------------ cricket  (EP07)
CRK = {"body": hexc("#8a5a2b"), "dark": hexc("#4a2c14"), "light": hexc("#d39a55"), "leg": hexc("#6b4220")}

def cricket(c, x, y, s, T, rot=0.0, kick=0.0, look=(1, 0), seed=0, xray=False, antenna=1.0, legs_only=False, glow=None):
    """Field cricket, side view facing +x; origin at body centre; s=1 ≈ 260 px long. kick 0..1 extends hind legs.
    legs_only draws just the two hind legs + feet (for 'legs sticking out of a mouth')."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    ph = T * 7 + seed
    if xray:
        col = hexc("#e9fdff")
        body = blob(0, 0, 120, 48, n=12)
        if glow is not None:
            c.drawPath(blob(20, 0, 170, 80, n=12), P(alpha(glow, .55), blur=30)); col = shade(glow, .55)
        c.drawPath(body, P(alpha(hexc("#bff3ff"), .30))); c.drawPath(body, P(col, stroke=5))
        c.drawCircle(105, -6, 40, P(alpha(hexc("#bff3ff"), .30))); c.drawCircle(105, -6, 40, P(col, stroke=5))
        for k in range(3): c.drawLine(-60 + k * 50, -40, -50 + k * 50, 40, P(alpha(col, .6), stroke=3))
        kk = .4 + .6 * kick
        c.drawPath(smooth_path([(-40, 10), (-90, -70 - 30 * kk), (-170 - 40 * kk, 40)], closed=False, tension=.2), P(col, stroke=8))
        c.restore(); return
    # hind legs (big jumping legs) — always drawn
    kk = clamp(kick) ; wig = math.sin(ph * 2.3) * 8 * (0.4 + kk)
    for side, sh in ((-1, -0.25), (1, 0)):
        fx, fy = -10 + side * 8, 8
        knee = (-60 + side * 10, -95 - 40 * kk + wig * side)
        foot = (-170 - 90 * kk + wig, 40 - 30 * kk)
        thigh = smooth_path([(fx - 20, fy + 10), (knee[0] - 10, knee[1] + 6), (knee[0] + 14, knee[1] - 6), (fx + 30, fy - 8)], tension=.4)
        c.drawPath(thigh, lin((knee[0], knee[1]), (fx, fy), [shade(CRK["body"], .15 + sh), shade(CRK["leg"], sh)]))
        c.drawPath(thigh, P(OUT, stroke=5))
        c.drawLine(knee[0], knee[1], foot[0], foot[1], P(OUT, stroke=13)); c.drawLine(knee[0], knee[1], foot[0], foot[1], P(shade(CRK["leg"], sh), stroke=8))
        for k in range(4):  # spines on the shin
            u = .25 + k * .17; px, py = lerp(knee[0], foot[0], u), lerp(knee[1], foot[1], u)
            c.drawLine(px, py, px + 6, py + 16, P(OUT, stroke=3))
        c.drawLine(foot[0], foot[1], foot[0] - 22, foot[1] + 6, P(OUT, stroke=6))
    if legs_only: c.restore(); return
    # small legs
    for i, lx in enumerate((30, 70)):
        a = math.sin(ph * 3 + i) * 10
        c.drawPath(smooth_path([(lx, 30), (lx + 10 + a, 70), (lx + 30 + a, 88)], closed=False), P(OUT, stroke=7))
    # abdomen + wings
    body = smooth_path([(-120, 0), (-90, -40), (0, -50), (70, -38), (90, 10), (40, 42), (-60, 40), (-110, 25)], tension=.5)
    shaded(c, body, CRK["body"], rim=hexc("#ffcf8a"), rim_w=8, outline=OUT, ow=6)
    wing = smooth_path([(-130, -8), (-60, -44), (60, -40), (70, -20), (-40, -12)], tension=.4)
    c.drawPath(wing, lin((0, -44), (0, -8), [shade(CRK["dark"], .2), CRK["dark"]]))
    for k in range(5): c.drawLine(-100 + k * 34, -12 - k * 2, -40 + k * 30, -38, P(alpha(CRK["light"], .45), stroke=3))
    c.drawPath(wing, P(OUT, stroke=5))
    # cerci (tail feelers)
    for d in (-1, 1): c.drawLine(-118, 0, -170, -10 + d * 14, P(OUT, stroke=4))
    # head
    head = blob(100, -6, 46, 42, n=10)
    shaded(c, head, shade(CRK["body"], -.12), rim=hexc("#ffcf8a"), rim_w=6, outline=OUT, ow=6)
    eye(c, 112, -18, 15, T, look=look, blink_seed=seed + 5, iris=hexc("#2a1a10"))
    c.drawPath(smooth_path([(132, 14), (140, 20), (130, 26)], closed=False), P(OUT, stroke=4))  # mouth
    # antennae: long, springy
    for k, base in enumerate((-.3, -.55)):
        pts = []; ax, ay = 118, -40
        for i in range(8):
            u = i / 7; sway = math.sin(ph * 1.3 + u * 3 + k) * 26 * u * antenna
            pts.append((ax + 230 * u, ay - 120 * math.sin(base * -1.2) * u + 60 * u * u + sway))
        c.drawPath(smooth_path(pts, closed=False), P(OUT, stroke=4))
    c.restore()

# ------------------------------------------------------------------ frog  (EP07)
FRG = {"skin": hexc("#4fb848"), "dark": hexc("#256b2c"), "belly": hexc("#eef0b4"), "spot": hexc("#2f7f33"),
       "mouth": hexc("#7a1f3d"), "tongue": hexc("#ff7a9c"), "iris": hexc("#e8b52c"), "rim": hexc("#c9ff7a")}

def frog_eye(c, x, y, r, T, sink=0.0, look=(0, 0), seed=0, lid=0.0, squash=0.0):
    """Bulging frog eye with horizontal pupil. sink 0..1 pulls the eye down into the head (dome shrinks, lid closes)."""
    rr = r * (1 - .38 * sink); yy = y + r * .75 * sink
    ph = (T + 1.3 + seed * .53) % 3.7
    bl = 1 - abs(ph - .08) / .08 if ph < .16 and T > .4 else 0.0
    close = clamp(max(lid, bl, .75 * sink))
    # skin dome around the eye
    dome = blob(x, yy + rr * .25, rr * 1.32, rr * (1.18 - .25 * squash), n=12)
    shaded(c, dome, FRG["skin"], rim=FRG["rim"], rim_w=7, outline=OUT, ow=6, gloss=False)
    c.drawCircle(x, yy, rr * 1.02, P(hexc("#14121c")))
    c.drawCircle(x, yy, rr * .95, rad((x - rr * .3, yy - rr * .35), rr * 1.3, [shade(FRG["iris"], .35), FRG["iris"], shade(FRG["iris"], -.35)], [0, .5, 1]))
    k = math.floor(T * 1.5 + seed); gx = clamp(look[0] + noise1(k * 3.1, seed) * .15, -1, 1); gy = clamp(look[1] + noise1(k * 2.3, seed) * .1, -1, 1)
    px, py = x + gx * rr * .25, yy + gy * rr * .2
    c.drawOval(skia.Rect.MakeXYWH(px - rr * .58, py - rr * .26, rr * 1.16, rr * .52), P(hexc("#0d0d12")))
    for i in range(7):  # iris flecks
        a = i * .9 + seed; c.drawCircle(x + math.cos(a) * rr * .7, yy + math.sin(a) * rr * .7, rr * .06, P(alpha(hexc("#8a5a10"), .6)))
    c.drawCircle(x - rr * .35, yy - rr * .42, rr * .2, P(skia.ColorWHITE))
    c.drawCircle(x + rr * .3, yy + rr * .3, rr * .08, P(alpha(skia.ColorWHITE, .8)))
    if close > 0:
        c.save(); c.clipPath(skia.Path.Circle(x, yy, rr * 1.03), doAntiAlias=True)
        top = yy - rr * 1.05 + 2.1 * rr * close
        c.drawRect(skia.Rect.MakeLTRB(x - rr * 1.2, yy - rr * 1.2, x + rr * 1.2, top), lin((0, yy - rr), (0, top), [shade(FRG["skin"], .15), FRG["dark"]]))
        c.drawLine(x - rr * 1.05, top, x + rr * 1.05, top, P(OUT, stroke=rr * .1))
        c.restore()

def frog_front(c, x, y, s, T, sink=0.0, mouth=0.0, throat=0.0, look=(0, 0), legs_out=0.0, seed=0, squint=0.0, breathe=1.0, cheeks=0.0):
    """Frog face, front view; origin = head centre; s=1 → head ≈ 780 px wide.
    sink: eyeball retraction 0..1. mouth: open 0..1. throat: puff 0..1. legs_out 0..1: cricket hind legs kicking from the mouth corner."""
    c.save(); c.translate(x, y); c.scale(s, s)
    br = math.sin(T * 2 * math.pi * .9) * 6 * breathe
    # throat / body below
    contact_shadow(c, 0, 470, 900, 90, .45)
    body = blob(0, 300, 430, 230, n=14)
    shaded(c, body, FRG["skin"], rim=FRG["rim"], outline=OUT, ow=8, gloss=False)
    th = blob(0, 250 + 10 * throat, 260 + 60 * throat + br, 150 + 70 * throat + br, n=12)
    shaded(c, th, FRG["belly"], light=(0, -.8), outline=OUT, ow=6, gloss=throat > .3)
    # front feet
    for d in (-1, 1):
        fx = d * 300
        for k in range(4):
            a = math.radians(-120 + k * 25) if d < 0 else math.radians(-60 - k * 25)
            tx, ty = fx + d * 20 + math.cos(a) * -70 * d, 430 + 10 * k % 3
            c.drawLine(fx, 400, tx, ty, P(OUT, stroke=30)); c.drawLine(fx, 400, tx, ty, P(shade(FRG["skin"], -.05), stroke=20))
            c.drawCircle(tx, ty, 15, P(OUT)); c.drawCircle(tx, ty, 11, P(FRG["belly"]))
    # head
    hy = -40 + 10 * sink
    head = smooth_path([(-400, 40), (-330, -150), (-150, -210 + 30 * sink), (150, -210 + 30 * sink), (330, -150), (400, 40), (300, 160), (0, 190), (-300, 160)], tension=.55)
    shaded(c, head, FRG["skin"], rim=FRG["rim"], rim_w=12, outline=OUT, ow=9)
    c.save(); c.clipPath(head, doAntiAlias=True)
    r = rng(4 + seed)
    for i in range(9):  # spots
        sx, sy = r.uniform(-330, 330), r.uniform(-150, 120)
        if abs(sx) < 80 and sy < -60: continue
        c.drawPath(blob(sx, sy, r.uniform(18, 40), r.uniform(14, 30), n=8, seed=i), P(alpha(FRG["spot"], .55)))
    c.drawOval(skia.Rect.MakeXYWH(-220, -190, 220, 60), P(alpha(skia.ColorWHITE, .22), blur=18))  # gloss
    c.restore()
    # nostrils
    for d in (-1, 1): c.drawOval(skia.Rect.MakeXYWH(d * 55 - 12, -60, 24, 14), P(alpha(OUT, .85)))
    # blush
    for d in (-1, 1): c.drawOval(skia.Rect.MakeXYWH(d * 250 - 55, 20, 110, 50), P(alpha(hexc("#ff7f8f"), .35 + .2 * cheeks), blur=14))
    # mouth
    mo = clamp(mouth)
    if mo > 0.02:
        mp = smooth_path([(-330, 70), (-150, 80 + 40 * mo), (0, 85 + 110 * mo), (150, 80 + 40 * mo), (330, 70), (150, 100), (0, 105), (-150, 100)], tension=.5)
        c.drawPath(mp, P(FRG["mouth"]))
        c.save(); c.clipPath(mp, doAntiAlias=True)
        c.drawOval(skia.Rect.MakeXYWH(-120, 80 + 70 * mo, 240, 90), P(FRG["tongue"]))
        c.restore(); c.drawPath(mp, P(OUT, stroke=8))
    c.drawPath(smooth_path([(-380, 50), (-200, 95 - 20 * squint), (0, 104), (200, 95 - 20 * squint), (380, 50)], closed=False, tension=.5), P(OUT, stroke=10))
    for d in (-1, 1): c.drawPath(smooth_path([(d * 380, 50), (d * 400, 20), (d * 390, 0)], closed=False), P(OUT, stroke=8))
    # cricket legs sticking out of the right mouth corner
    if legs_out > 0:
        cricket(c, 250 + 60 * legs_out, 70, 1.5, T * 1.6, rot=-150, kick=.5 + .5 * math.sin(T * 9), legs_only=True)
    # eyes on top
    for d, sd in ((-1, 0), (1, 1)):
        frog_eye(c, d * 230, hy - 200, 112, T, sink=sink, look=look, seed=seed + sd, lid=squint * .4)
    c.restore()

def frog_side(c, x, y, s, T, sink=0.0, mouth=0.0, tongue=None, xray=False, prey_u=None, look=(1, 0), throat=0.0, seed=0, crouch=0.0, eye_hi=False):
    """Frog sitting, side view facing +x; origin at the ground under the body; s=1 ≈ 760 px long.
    tongue: dict(tx, ty, ext 0..1, prey=bool) in local coords. xray: skull + orbit + mouth cavity;
    sink pulls the eyeball down through the skull opening into the mouth; prey_u 0..1 moves a cricket from the mouth front to the throat."""
    c.save(); c.translate(x, y); c.scale(s, s)
    sq = crouch * 20
    body = smooth_path([(-330, -40), (-300, -230 + sq), (-120, -330 + sq), (100, -370 + sq), (250, -360 + sq), (360, -300 + sq), (400, -230 + sq),
                        (360, -170), (220, -120), (120, -40), (-100, 0), (-260, 0)], tension=.55)
    head_c = (250, -300 + sq); eye_c = (190, -400 + sq + 70 * sink)
    jaw_open = clamp(mouth)
    if xray:
        col = hexc("#bff3ff"); line = hexc("#e9fdff")
        c.drawPath(body, P(alpha(col, .16))); c.drawPath(body, P(alpha(line, .35), stroke=16, blur=8)); c.drawPath(body, P(alpha(line, .9), stroke=5))
        # back leg + front leg outlines
        c.drawPath(smooth_path([(-260, -40), (-140, -160), (-60, -60), (-180, -10), (40, 0)], closed=False), P(alpha(line, .6), stroke=5))
        c.drawPath(smooth_path([(120, -150), (150, -60), (190, 0)], closed=False), P(alpha(line, .6), stroke=5))
        # mouth cavity (pink glow) under the skull roof
        cav = smooth_path([(380, -250 + sq), (250, -270 + sq), (90, -265 + sq), (-20, -230), (60, -190), (250, -200 + 30 * jaw_open), (370, -215 + 20 * jaw_open)], tension=.5)
        c.drawPath(cav, P(alpha(hexc("#ff8fb1"), .42)))
        # throat tube (oesophagus) going back + down
        c.drawPath(smooth_path([(-10, -235), (-120, -220), (-200, -170)], closed=False), P(alpha(hexc("#ff8fb1"), .45), stroke=46))
        # skull: roof with a big opening (orbit) above the mouth
        skull = smooth_path([(395, -265 + sq), (330, -330 + sq), (240, -345 + sq), (110, -330 + sq), (20, -300 + sq), (-30, -255 + sq), (40, -250 + sq), (390, -255 + sq)], tension=.4)
        c.drawPath(skull, P(alpha(hexc("#ffffff"), .22)))
        c.drawPath(skull, P(line, stroke=6))
        orbit = skia.Rect.MakeXYWH(eye_c[0] - 95, -345 + sq, 190, 95)
        c.drawOval(orbit, P(hexc("#061a33"))); c.drawOval(orbit, P(alpha(hexc("#7ff0ff"), .9), stroke=5))
        # prey inside the mouth cavity
        if prey_u is not None:
            u = clamp(prey_u)
            px, py = lerp(300, -110, ease_io(u)), lerp(-228, -205, u)
            cricket(c, px, py, lerp(.95, .75, u), T, rot=180, xray=True, kick=.5 + .5 * math.sin(T * 8), glow=hexc("#ffb02e"))
        # eyeball: a glowing sphere, sinks through the orbit into the cavity
        ex, ey = eye_c[0], -395 + sq + 150 * sink
        c.drawCircle(ex, ey, 74, P(alpha(hexc("#ffe066"), .5)))
        c.drawCircle(ex, ey, 74, P(hexc("#fff3b0"), stroke=6))
        c.drawOval(skia.Rect.MakeXYWH(ex - 30 + 12 * look[0], ey - 12, 60, 24), P(alpha(hexc("#fff3b0"), .9)))
        # retractor muscle strands pulling down
        for dx in (-40, 0, 40):
            c.drawLine(ex + dx, ey + 60, ex + dx * .6, -250 + sq + 30, P(alpha(hexc("#ff6f91"), .7), stroke=7))
        c.restore(); return
    contact_shadow(c, 20, 5, 760, 60, .45)
    # hind leg (folded)
    thigh = blob(-170, -110, 170, 100, n=12, rot=-.35)
    shaded(c, thigh, shade(FRG["skin"], -.06), rim=FRG["rim"], outline=OUT, ow=7, gloss=False)
    c.drawPath(smooth_path([(-300, -10), (-120, -18), (40, -6), (120, 4)], closed=False), P(OUT, stroke=34))
    c.drawPath(smooth_path([(-300, -10), (-120, -18), (40, -6), (120, 4)], closed=False), P(FRG["skin"], stroke=22))
    for k in range(4): c.drawCircle(130 + k * 26, 6 - (k % 2) * 6, 12, P(FRG["belly"]))
    # body
    shaded(c, body, FRG["skin"], rim=FRG["rim"], rim_w=12, outline=OUT, ow=9)
    c.save(); c.clipPath(body, doAntiAlias=True)
    c.drawPath(smooth_path([(400, -210), (220, -130), (100, -50), (-120, 10), (-300, 10), (-300, 80), (400, 80)], tension=.4), P(FRG["belly"]))
    r = rng(9 + seed)
    for i in range(8):
        c.drawPath(blob(r.uniform(-260, 200), r.uniform(-320, -200), r.uniform(18, 38), r.uniform(12, 24), n=8, seed=i), P(alpha(FRG["spot"], .55)))
    # dorsolateral ridge
    c.drawPath(smooth_path([(-280, -230), (-60, -320), (150, -345)], closed=False), P(alpha(FRG["rim"], .5), stroke=10))
    c.restore()
    # throat puff
    if throat > 0:
        tp = blob(210, -150, 110 * throat + 20, 70 * throat + 10, n=10)
        shaded(c, tp, FRG["belly"], outline=OUT, ow=6)
    # front leg
    c.drawPath(smooth_path([(110, -150), (150, -70), (190, -4)], closed=False), P(OUT, stroke=40))
    c.drawPath(smooth_path([(110, -150), (150, -70), (190, -4)], closed=False), P(FRG["skin"], stroke=28))
    for k in range(3): c.drawCircle(175 + k * 26, 0, 11, P(FRG["belly"]))
    # mouth: upper jaw fixed, lower jaw rotates down about the hinge
    hinge = (60, -245 + sq)
    if jaw_open > .02:
        a = math.radians(26 * jaw_open)
        def rot(px, py): return hinge[0] + px * math.cos(a) - py * math.sin(a), hinge[1] + px * math.sin(a) + py * math.cos(a)
        tip = rot(335, 18)
        inside = smooth_path([hinge, (250, -250 + sq), (398, -232 + sq), tip, rot(200, 10)], tension=.3)
        c.drawPath(inside, P(FRG["mouth"]))
        lower = smooth_path([rot(0, 0), rot(200, 12), tip, rot(330, 48), rot(200, 58), rot(0, 40)], tension=.4)
        shaded(c, lower, FRG["skin"], outline=OUT, ow=7, gloss=False)
        c.drawPath(smooth_path([rot(40, 44), rot(200, 54), rot(320, 46)], closed=False), P(FRG["belly"], stroke=10))
    c.drawPath(smooth_path([(hinge[0] - 30, hinge[1] - 10), (200, -238 + sq), (398, -232 + sq)], closed=False, tension=.5), P(OUT, stroke=9))
    # tongue: attached at the front of the lower jaw, flips out to the target
    if tongue and tongue.get("ext", 0) > 0:
        ext = clamp(tongue["ext"]); jx = 330 - 20 * jaw_open; jy = -228 + sq + 120 * jaw_open
        tx, ty = lerp(jx, tongue["tx"], ext), lerp(jy, tongue["ty"], ext)
        mx, my = (jx + tx) / 2, (jy + ty) / 2 - 80 * math.sin(math.pi * ext) * tongue.get("arc", 1)
        tp = smooth_path([(jx, jy), (mx, my), (tx, ty)], closed=False)
        wob = tongue.get("wob", 0)
        c.drawPath(tp, P(OUT, stroke=66 + wob)); c.drawPath(tp, P(FRG["tongue"], stroke=52 + wob))
        c.drawPath(tp, P(alpha(skia.ColorWHITE, .35), stroke=12))
        c.drawPath(blob(tx, ty, 58 + wob, 48 + wob, n=10, wob=.1, t=T * 3), P(OUT))
        c.drawPath(blob(tx, ty, 50 + wob, 40 + wob, n=10, wob=.1, t=T * 3), rad((tx - 15, ty - 15), 60, [hexc("#ffc2d1"), FRG["tongue"]]))
    # nostril + eardrum + eye
    c.drawOval(skia.Rect.MakeXYWH(370, -290 + sq, 16, 10), P(OUT))
    c.drawCircle(70, -300 + sq, 44, P(shade(FRG["skin"], -.25))); c.drawCircle(70, -300 + sq, 44, P(OUT, stroke=5))
    frog_eye(c, eye_c[0], -410 + sq, 86, T, sink=sink, look=look, seed=seed)
    c.restore()

# ------------------------------------------------------------------ Venus flytrap + fly  (EP08)
VFT = {"out": hexc("#5fae3a"), "dark": hexc("#2c6a22"), "lip": hexc("#c6e86a"), "face": hexc("#d8283a"), "face_dk": hexc("#7a0d22"),
       "gland": hexc("#ff8a7a"), "tooth": hexc("#b9e25a"), "hair": hexc("#ffe7b0"), "rim": hexc("#f6ff9a"), "line": hexc("#1a2414")}

def _vft_teeth(c, R, h, up, n, T, seed, k_open, inter=0.0):
    """Cilia ('teeth') along a lobe rim: half-ellipse of half-width R, height h (up=-1 upper lobe, +1 lower).
    Open: they splay outwards along the normal; closed (k_open->0): they point across the seam and interlock."""
    pts = []
    for i in range(n):
        t = math.pi * (i + .5) / n
        x, y = R * math.cos(t), up * h * math.sin(t)
        nx, ny = math.cos(t) * max(h, 1) / R, up * math.sin(t)          # outward normal (unnormalised)
        L = math.hypot(nx, ny); nx, ny = nx / L, ny / L
        # closed: cross the seam (point toward the other lobe), offset half a tooth so they interlock
        cv = (math.cos(t) * .25, -up * 1.0)
        L2 = math.hypot(*cv); dx, dy = lerp(cv[0] / L2, nx, k_open), lerp(cv[1] / L2, ny, k_open)
        L3 = math.hypot(dx, dy); dx, dy = dx / L3, dy / L3
        ln = R * (.30 + .05 * math.sin(i * 2.7 + seed)) * (1 + .06 * math.sin(T * 3 + i))
        sx = x + (R / n) * .5 * inter * up
        tip = (sx + dx * ln + 6 * math.sin(T * 2 + i), y + dy * ln)
        mid = (sx + dx * ln * .55 + nx * 8, y + dy * ln * .55 + ny * 8)
        pts.append(((sx, y), mid, tip))
    for base, mid, tip in pts:
        pth = smooth_path([base, mid, tip], closed=False)
        c.drawPath(pth, P(VFT["line"], stroke=13)); c.drawPath(pth, P(VFT["tooth"], stroke=7))
        c.drawCircle(*tip, 3, P(VFT["rim"]))

def flytrap_head(c, x, y, s, T, open_=1.0, hairs_lit=(), eyes=True, look=(0, 0), squint=0.0, seed=0, juices=0.0, xray=None, shake_=0.0, glow=0.0):
    """Venus flytrap trap ('head'), 3/4 front 'mouth' view; origin = hinge centre; s=1 ≈ 560 px wide.
    open_ 1 = wide open (red faces + 3 trigger hairs each), 0 = shut (green pod, interlocked teeth).
    hairs_lit: indices 0..5 of glowing trigger hairs. xray: None or a draw(c) callback for GULP-CAM (pod wall goes see-through).
    juices 0..1: digestive fluid level inside (shown in x-ray). eyes: two small eyes on the top of the upper lobe."""
    c.save(); c.translate(x + shake_ * math.sin(T * 70), y); c.scale(s, s)
    R = 280; k = clamp(open_); kk = smooth(k)
    hu, hl = R * .78 * kk, R * .52 * kk                    # visible heights of upper / lower red faces
    breathe = 1 + .012 * math.sin(T * 2.1 + seed)
    c.scale(breathe, 1 / breathe)
    contact_shadow(c, 0, R * .62, R * 1.6, 60, .25)
    # --- pod (outer green of both lobes); seen fully when shut, as a backing lip when open
    pod_h = lerp(R * .50, R * .18, kk)
    up_back = skia.Path(); up_back.addOval(skia.Rect.MakeLTRB(-R * 1.06, -max(hu, pod_h) * 1.12 - 18, R * 1.06, max(hu, pod_h) * .35))
    lo_back = skia.Path(); lo_back.addOval(skia.Rect.MakeLTRB(-R * 1.04, -max(hl, pod_h) * .3, R * 1.04, max(hl, pod_h) * 1.12 + 16))
    shaded(c, lo_back, shade(VFT["out"], -.12), light=(-.3, .5), rim=VFT["rim"], rim_w=9, outline=VFT["line"], ow=7, gloss=False)
    shaded(c, up_back, VFT["out"], light=(-.35, -.7), rim=VFT["rim"], rim_w=10, outline=VFT["line"], ow=7, gloss=False)
    gl = -max(hu, pod_h) * .8
    c.drawOval(skia.Rect.MakeXYWH(-R * .75, gl - 10, R * .4, 26), P(alpha(skia.ColorWHITE, .28), blur=8))
    # veins on the outside
    for i in range(7):
        a = math.pi * (.12 + i * .127)
        c.drawLine(0, -6, R * .95 * math.cos(a), -max(hu, pod_h) * 1.0 * math.sin(a), P(alpha(VFT["dark"], .35), stroke=4))
    if xray is not None and k < .2:
        # GULP-CAM: shut pod becomes see-through: prey + rising juices inside
        win = skia.Path(); win.addOval(skia.Rect.MakeLTRB(-R * .92, -pod_h * .95, R * .92, pod_h * .95))
        c.save(); c.clipPath(win, doAntiAlias=True)
        c.drawPath(win, P(alpha(hexc("#3a0816"), .92)))
        xray(c)
        if juices > 0:
            lvl = pod_h * .95 - 2 * pod_h * .95 * juices
            jp = skia.Path(); jp.moveTo(-R, lvl)
            for i in range(21):
                xx = -R + i * R / 10; jp.lineTo(xx, lvl + 10 * math.sin(T * 5 + i * .9))
            jp.lineTo(R, R); jp.lineTo(-R, R); jp.close()
            c.drawPath(jp, P(alpha(hexc("#b8ff4a"), .55)))
            r = rng(seed + 44)
            for i in range(14):   # bubbles in the juice
                bx = -R * .8 + 1.6 * R * r.random(); by = pod_h - ((T * 60 * (1 + r.random()) + 200 * r.random()) % (pod_h * 2 * juices + 1))
                if by > lvl: c.drawCircle(bx, by, 4 + 6 * r.random(), P(alpha(hexc("#f4ffc8"), .8), stroke=3))
        c.restore()
        c.drawPath(win, P(alpha(hexc("#bff3ff"), .8), stroke=6))
    # --- faces (red interior) with glands, nectar lip and trigger hairs
    if kk > .02:
        for up, h in ((1, hl), (-1, hu)):
            f = skia.Path(); f.addArc(skia.Rect.MakeLTRB(-R, -h, R, h), 0 if up > 0 else 180, 180); f.close()
            c.drawPath(f, rad((0, up * h * .25), R, [VFT["face"], shade(VFT["face"], -.15), VFT["face_dk"]], [0, .6, 1]))
            c.drawPath(f, P(alpha(VFT["lip"], .9), stroke=16))       # nectar rim
            r = rng(seed + 7 + up)
            for i in range(34):    # glands
                t = math.pi * r.random(); rr = .2 + .72 * math.sqrt(r.random())
                c.drawCircle(R * rr * math.cos(t), up * h * rr * math.sin(t), 4 + 3 * r.random(), P(alpha(VFT["gland"], .7)))
            # crease shadow toward the hinge + far-lobe tint (depth)
            c.save(); c.clipPath(f, doAntiAlias=True)
            c.drawRect(skia.Rect.MakeLTRB(-R, -h if up < 0 else 0, R, h if up > 0 else 0),
                       lin((0, 0), (0, up * h), [alpha(hexc("#2a0010"), .75), alpha(hexc("#2a0010"), 0)], [0, .45]))
            if up < 0: c.drawRect(skia.Rect.MakeLTRB(-R, -h, R, 0), P(alpha(hexc("#ff9a7a"), .08)))
            c.restore()
            c.drawPath(f, P(VFT["line"], stroke=6))
            # trigger hairs: 3 per face
            for j in range(3):
                idx = j + (0 if up > 0 else 3)
                hx = (-.42 + .42 * j) * R; hy = up * h * (.42 + .08 * (j % 2))
                L = 82 * kk; lit = idx in hairs_lit
                sway = 4 * math.sin(T * 6 + idx)
                tipx, tipy = hx + sway, hy - up * L
                if lit: c.drawCircle(tipx, tipy, 30, P(alpha(hexc("#fff36a"), .75), blur=14))
                c.drawLine(hx, hy, tipx, tipy, P(VFT["line"], stroke=12)); c.drawLine(hx, hy, tipx, tipy, P(hexc("#fff36a") if lit else VFT["hair"], stroke=7))
                c.drawCircle(hx, hy, 10, P(shade(VFT["face"], .3))); c.drawCircle(hx, hy, 10, P(VFT["line"], stroke=3))
        # dark seam (hinge) where the faces meet
        c.drawLine(-R * .98, 0, R * .98, 0, P(VFT["face_dk"], stroke=8))
    # teeth on both rims
    _vft_teeth(c, R * 1.02, max(hl, 0) + 4, 1, 15, T, seed, kk, inter=1 - kk)
    _vft_teeth(c, R * 1.02, max(hu, 0) + 4, -1, 15, T, seed + 3, kk, inter=-(1 - kk))
    if kk <= .02:
        c.drawLine(-R * .98, 0, R * .98, 0, P(VFT["line"], stroke=7))
    # eyes on top of the upper lobe (character)
    if eyes:
        ey = -max(hu, pod_h) * 1.12 - 26
        for i, ex in enumerate((-70, 70)):
            c.drawCircle(ex, ey + 8, 50, P(VFT["line"]))
            c.drawCircle(ex, ey + 8, 44, P(VFT["out"]))
            eye(c, ex, ey, 36, T, look=look, blink_seed=seed + i * .3, lid=squint, iris=hexc("#b01e32"))
        # little brows that frown when squinting
        for d in (-1, 1):
            c.drawLine(d * 105, ey - 46 - 12 * squint, d * 35, ey - 40 + 10 * squint, P(VFT["line"], stroke=10))
    if glow > 0: c.drawCircle(0, 0, R * 1.2, P(alpha(hexc("#fff36a"), .25 * glow), blur=60))
    c.restore()

def flytrap_plant(c, x, y, s, T, open_=1.0, head_y=-720, lean=0.0, rosette=True, **kw):
    """Whole plant: rosette of small traps at the ground (origin = soil level) + one big leaf stalk carrying the hero trap."""
    c.save(); c.translate(x, y); c.scale(s, s)
    sw = 6 * math.sin(T * 1.2) + lean
    if rosette:
        for i, (a, L) in enumerate(((-150, 330), (-30, 320), (-120, 260), (-60, 280), (-170, 220), (-10, 230))):
            ar = math.radians(a + 4 * math.sin(T + i)); ex, ey_ = math.cos(ar) * L, math.sin(ar) * L * .45
            leaf = smooth_path([(0, 0), (ex * .5 - 18, ey_ * .5 - 10), (ex, ey_), (ex * .5 + 18, ey_ * .5 + 10)], tension=.5)
            shaded(c, leaf, shade(VFT["out"], -.15), rim=VFT["rim"], rim_w=5, outline=VFT["line"], ow=5, gloss=False)
            mini = 0.16 + .03 * (i % 3)
            flytrap_head(c, ex, ey_ - 10, mini, T, open_=.85, eyes=False, seed=i + 10)
    hx, hy = sw * 2.2, head_y
    stalk = smooth_path([(-26, 0), (-20 + sw * .6, hy * .5), (hx - 70, hy + 170), (hx + 70, hy + 170), (20 + sw * .6, hy * .5), (26, 0)], tension=.4)
    shaded(c, stalk, VFT["out"], rim=VFT["rim"], rim_w=7, outline=VFT["line"], ow=6, gloss=False)
    c.drawPath(smooth_path([(0, 0), (sw * .6, hy * .5), (hx, hy + 150)], closed=False), P(alpha(VFT["dark"], .6), stroke=5))
    c.restore()
    flytrap_head(c, x + hx * s, y + (hy + 40) * s, s, T, open_=open_, **kw)

def fly(c, x, y, s, T, rot=0.0, buzz=0.0, kick=0.0, look=(0, 0), fear=0.0, seed=0, xray=False):
    """Cartoon housefly-style fly, front 3/4 view. s=1 ≈ 200 px wide (with wings). buzz 0..1 wing blur; kick 0..1 flailing legs."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    ph = T * 9 + seed
    col = hexc("#3a3f4a"); line = hexc("#121218")
    if xray:
        g = hexc("#e9fdff")
        c.drawPath(blob(0, 20, 60, 52, n=10), P(alpha(g, .25))); c.drawPath(blob(0, 20, 60, 52, n=10), P(g, stroke=5))
        c.drawCircle(0, -40, 44, P(alpha(g, .25))); c.drawCircle(0, -40, 44, P(g, stroke=5))
        for d in (-1, 1): c.drawLine(d * 40, 40, d * (80 + 20 * math.sin(ph * 2)), 80 + 20 * kick * math.sin(ph * 3), P(g, stroke=5))
        c.restore(); return
    # wings (behind): translucent, blurred when buzzing
    for d in (-1, 1):
        flapA = math.sin(ph * 6) * 35 * buzz
        c.save(); c.translate(d * 28, -10); c.rotate(d * (-30 - flapA) - 10 * d)
        wing = blob(d * 60, -40, 70, 34, n=10, rot=d * .3)
        c.drawPath(wing, P(alpha(hexc("#dff3ff"), .45 - .2 * buzz), blur=3 + 12 * buzz))
        c.drawPath(wing, P(alpha(hexc("#ffffff"), .7 - .4 * buzz), stroke=3, blur=buzz * 6))
        for v in range(3): c.drawLine(d * 10, -30, d * (70 + v * 18), -54 + v * 14, P(alpha(line, .3 - .2 * buzz), stroke=2))
        c.restore()
    # legs (6)
    for i in range(3):
        for d in (-1, 1):
            a = math.sin(ph * (2 + kick * 3) + i * 1.7 + d) * (6 + 22 * kick)
            hip = (d * (18 + i * 6), 10 + i * 18); knee = (d * (62 + i * 8), 10 + i * 26 + a * .5); foot = (d * (78 + i * 10) + a * d * .4, 64 + i * 22 + a)
            c.drawPath(smooth_path([hip, knee, foot], closed=False, tension=.3), P(line, stroke=7))
    # abdomen + thorax
    abd = blob(0, 30, 52, 50, n=12)
    shaded(c, abd, col, light=(-.4, -.6), rim=hexc("#9fe7ff"), rim_w=7, outline=line, ow=5)
    for k in range(3): c.drawArc(skia.Rect.MakeXYWH(-46, 6 + k * 16, 92, 30), 20, 140, False, P(alpha(hexc("#1c1f26"), .6), stroke=4))
    # head with big red compound eyes (with pupils: character)
    shaded(c, blob(0, -34, 46, 38, n=10), shade(col, .1), rim=hexc("#9fe7ff"), rim_w=6, outline=line, ow=5)
    for i, d in enumerate((-1, 1)):
        ex, ey = d * 30, -44
        c.drawCircle(ex, ey, 31, P(line))
        c.drawCircle(ex, ey, 27, rad((ex - 8, ey - 10), 34, [hexc("#ff6a5a"), hexc("#c0182a"), hexc("#6a0a14")], [0, .6, 1]))
        for gx in range(-2, 3):
            for gy in range(-2, 3):
                if gx * gx + gy * gy <= 4: c.drawCircle(ex + gx * 8, ey + gy * 8, 2, P(alpha(hexc("#ffb3a8"), .35)))
        lx, ly = look; px, py = ex + lx * 9, ey + ly * 8
        pr = 9 + 4 * fear
        c.drawCircle(px, py, pr, P(hexc("#ffffff"))); c.drawCircle(px + lx * 2, py + ly * 2, pr * .5, P(hexc("#111111")))
        c.drawCircle(ex - 10, ey - 12, 6, P(alpha(skia.ColorWHITE, .9)))
    # proboscis / mouth: worried wobble when afraid
    if fear > .3:
        c.drawPath(smooth_path([(-12, -10), (-4, -14 + 3 * math.sin(T * 30)), (4, -10), (12, -14)], closed=False), P(line, stroke=4))
    else:
        c.drawLine(0, -12, 0, 2, P(line, stroke=7)); c.drawCircle(0, 4, 6, P(line))
    c.restore()


# ------------------------------------------------------------------ EP09 starfish + clam (heist)
STAR_COL = hexc("#ff7a3d"); STAR_RIM = hexc("#ffd7a0"); STAR_OUT = hexc("#3a1208")
STOMACH_COL = hexc("#ff8fa3")

def _arm_path(a, L, w0, w1, bend=0.0, curl=0.0, n=14):
    """One tapered starfish arm along a bent centreline (angle a in radians, length L, base/tip half-widths)."""
    pts_l, pts_r, cen = [], [], []
    for i in range(n + 1):
        u = i / n; ang = a + bend * u + curl * u * u
        if i == 0: x, y = 0.0, 0.0
        else:
            px, py = cen[-1]; step = L / n
            x, y = px + math.cos(ang) * step, py + math.sin(ang) * step
        cen.append((x, y))
    for i, (x, y) in enumerate(cen):
        u = i / n; ang = a + bend * u + curl * u * u; w = lerp(w0, w1, u ** .8)
        nx, ny = -math.sin(ang), math.cos(ang)
        pts_l.append((x + nx * w, y + ny * w)); pts_r.append((x - nx * w, y - ny * w))
    tx, ty = cen[-1]; ang = a + bend + curl
    tip = (tx + math.cos(ang) * w1 * 1.1, ty + math.sin(ang) * w1 * 1.1)
    p = smooth_path(pts_l + [tip] + pts_r[::-1], closed=True, tension=.45)
    return p, cen

def starfish(c, x, y, s, T, rot=0.0, look=(0, 0), squint=0.0, mouth="grin", wiggle=1.0, curl=0.0, seed=0, xray=False,
             stomachs=0.0, cardiac_out=0.0, mask=False, col=None):
    """Coral-orange 5-armed sea star, top view, cartoon face on the disc. s=1 ≈ 520 px tip to tip.
    curl: arms curl (hug); xray: translucent body showing 2 stomachs (stomachs 0..1 = highlight); cardiac_out: lower stomach slides out."""
    col = col or STAR_COL
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    contact_shadow(c, 10, 30, 520, 170, .3)
    arms = []; body = skia.Path.Circle(0, 0, 92)
    for k in range(5):
        a = math.radians(-90 + 72 * k) + .05 * wiggle * math.sin(T * 2.1 + k * 1.3 + seed)
        bend = .25 * wiggle * math.sin(T * 1.7 + k * 2.1 + seed) + curl * .4
        ap, cen = _arm_path(a, 250, 70, 22, bend=bend, curl=curl * .9)
        arms.append((ap, cen, a)); body = skia.Op(body, ap, skia.PathOp.kUnion_PathOp)
    if xray:
        g = hexc("#bff6ff")
        c.drawPath(body, P(alpha(hexc("#0e3a52"), .55))); c.drawPath(body, P(alpha(g, .9), stroke=7))
        for ap, cen, a in arms:   # pyloric caeca: digestive glands down each arm
            c.drawPath(smooth_path(cen[2:12], closed=False), P(alpha(hexc("#ffd36a"), .55 + .35 * stomachs), stroke=34))
        # stomach 2 (pyloric, upper, small star) and stomach 1 (cardiac, lower, big frilly sac)
        py_ = blob(0, -6, 62, 50, n=10, wob=.06, t=T, seed=4)
        c.drawPath(py_, P(alpha(hexc("#ffd36a"), .8))); c.drawPath(py_, P(hexc("#fff3c4"), stroke=5))
        k = cardiac_out
        car = blob(0, 30 + 40 * k, 86 - 20 * k, 52 - 10 * k, n=14, wob=.14, t=T * 1.5, seed=5)
        c.drawPath(car, rad((-20, 10), 110, [hexc("#ffc2cf"), STOMACH_COL, hexc("#d8506e")], [0, .5, 1]))
        c.drawPath(car, P(hexc("#ffe4ea"), stroke=5))
        c.drawOval(skia.Rect.MakeXYWH(-40, 8 + 40 * k, 34, 14), P(alpha(skia.ColorWHITE, .6), blur=3))
        c.restore(); return
    shaded(c, body, col, light=(-.35, -.55), rim=STAR_RIM, rim_w=12, outline=STAR_OUT, ow=8)
    r = rng(90 + seed)
    for ap, cen, a in arms:    # bumpy tubercles + a darker groove line down each arm
        c.drawPath(smooth_path(cen[1:13], closed=False), P(alpha(shade(col, -.35), .5), stroke=10))
        for i in range(2, 13):
            cx_, cy_ = cen[i]; w = lerp(46, 16, i / 14)
            for d in (-1, 1):
                ang = a + math.pi / 2
                bx, by = cx_ + d * math.cos(ang) * w * .55, cy_ + d * math.sin(ang) * w * .55
                rr = lerp(11, 5, i / 14) * (.8 + .4 * r.random())
                c.drawCircle(bx, by, rr, P(shade(col, .28))); c.drawCircle(bx - rr * .3, by - rr * .3, rr * .4, P(alpha(skia.ColorWHITE, .55)))
    for i in range(14):
        a = r.random() * math.tau; d = 30 + r.random() * 45
        c.drawCircle(math.cos(a) * d, math.sin(a) * d + 18, 5 + r.random() * 4, P(shade(col, .25)))
    if mask:   # heist mask band across the eyes
        band = skia.Path(); band.addRoundRect(skia.Rect.MakeXYWH(-96, -48, 192, 52), 26, 26)
        c.drawPath(band, P(hexc("#1b1530"))); c.drawPath(band, P(STAR_OUT, stroke=5))
    lid = squint
    for d in (-1, 1): eye(c, d * 36, -22, 25, T, look=look, blink_seed=seed + d, lid=lid, iris=hexc("#2b1a6a"))
    c.drawCircle(-62, 14, 14, P(alpha(hexc("#ff3a5a"), .35), blur=6)); c.drawCircle(62, 14, 14, P(alpha(hexc("#ff3a5a"), .35), blur=6))
    if mouth == "grin":
        c.drawPath(smooth_path([(-30, 22), (0, 40), (30, 22)], closed=False), P(STAR_OUT, stroke=7))
    elif mouth == "o":
        c.drawOval(skia.Rect.MakeXYWH(-14, 20, 28, 26), P(STAR_OUT))
    elif mouth == "smirk":
        c.drawPath(smooth_path([(-24, 30), (6, 36), (30, 20)], closed=False), P(STAR_OUT, stroke=7))
    c.restore()

def clam(c, x, y, s, T, gap=0.0, look=(0, 0), fear=0.0, strain=0.0, eyes=True, seed=0, col=None, empty=False, lid=0.0):
    """Hard-shelled clam, front view (lips facing camera). s=1 ≈ 420 px wide. gap 0..1 opens the top valve (crack).
    strain: shell trembles + sweat; empty: no meat inside (open, eyeless shell)."""
    col = col or hexc("#efe2c8"); out = hexc("#2a1d14")
    c.save(); c.translate(x, y); c.scale(s, s)
    tr = strain * 3 * math.sin(T * 47 + seed)
    contact_shadow(c, 0, 92, 460, 70, .45)
    g = 70 * gap
    # inside (dark cavity with meat) visible through the gap
    if g > 1:
        cav = skia.Path(); cav.addOval(skia.Rect.MakeXYWH(-190, -g - 6, 380, g + 26))
        c.drawPath(cav, P(hexc("#2a0f18")))
        if not empty:
            c.save(); c.clipPath(cav, doAntiAlias=True)
            c.drawPath(blob(0, 4, 150, 18 + g * .25, n=10, wob=.1, t=T, seed=seed), rad((0, -5), 160, [hexc("#ffe6c4"), hexc("#f0a98a")]))
            c.restore()
    # bottom valve
    bot = skia.Path(); bot.moveTo(-210, 0)
    bot.cubicTo(-200, 95, 200, 95, 210, 0); bot.close()
    shaded(c, bot, shade(col, -.08), light=(-.3, .2), rim=hexc("#ffffff"), rim_w=8, outline=out, ow=7)
    for i in range(-4, 5):
        c.drawLine(i * 40, 4, i * 30, 70 - abs(i) * 6, P(alpha(shade(col, -.35), .55), stroke=5))
    # top valve (lifted by gap)
    c.save(); c.translate(tr, -g)
    top = skia.Path(); top.moveTo(-210, 0)
    top.cubicTo(-205, -190, 205, -190, 210, 0)
    for i in range(10, -11, -1):   # wavy lip
        top.lineTo(i * 21, 5 * math.sin(i * 1.6))
    top.close()
    shaded(c, top, col, light=(-.4, -.7), rim=hexc("#c8b6ff"), rim_w=10, outline=out, ow=7)
    for i, cc_ in enumerate((hexc("#b48ac8"), hexc("#e2a37a"))):   # growth bands
        c.save(); c.clipPath(top, doAntiAlias=True)
        c.drawPath(smooth_path([(-230, -40 - 50 * i), (0, -110 - 52 * i), (230, -40 - 50 * i)], closed=False), P(alpha(cc_, .55), stroke=16))
        c.restore()
    for i in range(-5, 6):
        c.drawLine(i * 6, -150, i * 38, -8, P(alpha(shade(col, -.3), .45), stroke=4))
    if eyes and not empty:
        for d in (-1, 1): eye(c, d * 52, -78, 30, T, look=look, blink_seed=seed + 3 * d, lid=max(lid, .5 * strain), iris=hexc("#3a5a2a"))
        if fear > 0:   # worried brows
            for d in (-1, 1): c.drawLine(d * 22, -122 - 6 * fear, d * 84, -116 + 8 * fear, P(out, stroke=8))
        if strain > 0:
            ph = (T * 1.3 + seed) % 1
            c.drawPath(blob(150, -120 + 140 * ph, 10, 15, n=8), P(alpha(hexc("#bfe9ff"), .9 * (1 - ph) * strain)))
            c.drawPath(blob(-160, -90 + 110 * ((ph + .5) % 1), 9, 13, n=8), P(alpha(hexc("#bfe9ff"), .9 * strain)))
    c.restore()
    c.restore()

def clam_side(c, x, y, s, T, gap=0.0, meat=1.0, muscle=1.0, xray=True, seed=0, col=None, thick=False):
    """Clam in side cut-away (GULP-CAM): hinge on the left, opening on the right. s=1 ≈ 600 px long.
    gap 0..1 opens the valves; meat 0..1 how much of the clam is left; muscle 0..1 adductor strength (fades/thins)."""
    col = col or hexc("#efe2c8"); out = hexc("#2a1d14")
    c.save(); c.translate(x, y); c.scale(s, s)
    ga = math.radians(16 * gap)
    glow = hexc("#bff6ff")
    def valve(up):
        p = skia.Path(); p.moveTo(-290, 0)
        if up: p.cubicTo(-250, -170, 240, -170, 300, 0)
        else: p.cubicTo(-250, 140, 240, 140, 300, 0)
        ki = .45 if thick else 1.0
        p.lineTo(260, 0 if up else 0); p.cubicTo(200, (-118 if up else 100) * ki, -230, (-118 if up else 100) * ki, -260, 0); p.close()
        return p
    # meat (inside) and adductor muscle
    if meat > 0.02:
        m = blob(-10, 4, 210 * (.35 + .65 * meat), 78 * (.4 + .6 * meat), n=12, wob=.1, t=T * .8, seed=seed)
        c.drawPath(m, rad((-40, -20), 220, [hexc("#ffe8c8"), hexc("#f2a98a"), hexc("#c56a5a")], [0, .6, 1]))
        c.drawPath(m, P(alpha(hexc("#7a2a2a"), .6), stroke=5))
        c.drawOval(skia.Rect.MakeXYWH(-90, -40, 70, 22), P(alpha(skia.ColorWHITE, .45), blur=4))
    mw = 46 * max(muscle, .25)
    c.save(); c.rotate(-math.degrees(ga) / 2)
    mus = skia.Path(); mus.addRoundRect(skia.Rect.MakeXYWH(120 - mw / 2, -92, mw, 184), mw / 2, mw / 2)
    c.drawPath(mus, lin((120, -90), (120, 90), [hexc("#ff7a8a"), hexc("#c23a5a")]))
    for i in range(5): c.drawLine(120 - mw / 2 + 6, -80 + i * 40, 120 + mw / 2 - 6, -70 + i * 40, P(alpha(hexc("#ffd0d8"), .6), stroke=3))
    c.drawPath(mus, P(out, stroke=5))
    c.restore()
    for up in (True, False):
        c.save(); c.translate(-280, 0); c.rotate(-math.degrees(ga) if up else math.degrees(ga) * .3); c.translate(280, 0)
        v = valve(up)
        if xray:
            c.drawPath(v, P(alpha(col, .92))); c.drawPath(v, P(alpha(shade(col, -.25), .9), stroke=4))
            c.drawPath(v, P(alpha(glow, .5), stroke=10, blur=6)); c.drawPath(v, P(out, stroke=6))
        else: shaded(c, v, col, outline=out, ow=6)
        if thick:   # growth ribs across the shell
            c.save(); c.clipPath(v, doAntiAlias=True)
            for i in range(1, 6):
                c.drawPath(smooth_path([(-280 + i * 8, 0), (0, (-150 if up else 125) * (1 - i * .13)), (290 - i * 10, 0)], closed=False),
                           P(alpha(shade(col, -.3), .5), stroke=5))
            c.restore()
        c.restore()
    c.drawCircle(-284, 0, 16, P(hexc("#6a4a2a"))); c.drawCircle(-284, 0, 16, P(out, stroke=5))
    c.restore()

def tube_foot(c, x0, y0, x1, y1, T, stick=1.0, w=12, col=None, seed=0):
    """One stretchy tube foot from (x0,y0) on the arm to a suction disc at (x1,y1)."""
    col = col or hexc("#ffb08a")
    mx, my = (x0 + x1) / 2 + 6 * math.sin(T * 6 + seed), (y0 + y1) / 2
    c.drawPath(smooth_path([(x0, y0), (mx, my), (x1, y1)], closed=False), P(hexc("#5a1e10"), stroke=w + 6))
    c.drawPath(smooth_path([(x0, y0), (mx, my), (x1, y1)], closed=False), P(col, stroke=w))
    c.drawPath(smooth_path([(x0 - 2, y0), (mx - 2, my), (x1 - 2, y1)], closed=False), P(alpha(skia.ColorWHITE, .35), stroke=w * .3))
    c.drawOval(skia.Rect.MakeXYWH(x1 - w * 1.1, y1 - w * .45, w * 2.2, w * .9), P(hexc("#5a1e10")))
    c.drawOval(skia.Rect.MakeXYWH(x1 - w * .9, y1 - w * .35, w * 1.8, w * .6), P(shade(col, .25 * stick)))

def starfish_hump(c, x, y, s, T, lift=0.0, pull=0.0, stomach=0.0, look=(0, .4), squint=0.0, mouth="smirk", seed=0, feet=True, crack_y=None):
    """Front view: the sea star humped over a clam (clam drawn by caller at (x, y+260*s) with scale s, BEFORE this).
    lift: top valve raised (match clam gap); pull 0..1 arms flex (tube feet taut); stomach 0..1: pink stomach slides from the
    centre of the underside down into the crack. s=1 ≈ 760 px wide."""
    c.save(); c.translate(x, y); c.scale(s, s)
    col = STAR_COL; fl = 8 * pull * math.sin(T * 7 + seed); ly = -20 * lift
    # back arms: out to the sides behind the dome, curving down to the sand
    for d in (-1, 1):
        ap, _ = _arm_path(math.radians(90 - d * 95), 300, 56, 20, bend=d * (.9 + .1 * math.sin(T * 1.6 + d)), curl=d * .2)
        c.save(); c.translate(d * 70, -40 + ly)
        shaded(c, ap, shade(col, -.22), rim=STAR_RIM, rim_w=8, outline=STAR_OUT, ow=7); c.restore()
    # front arms: drape down over the clam's shoulders, gripping with tube feet
    for d in (-1, 1):
        ap, cen = _arm_path(math.radians(90 - d * 74), 280 - 14 * pull, 60, 26, bend=d * (.75 + .2 * pull), curl=d * .2)
        c.save(); c.translate(d * 120, 10 + ly + fl * .3)
        if feet:
            for i in (6, 8, 10, 12, 14):
                bx, by = cen[i]
                tube_foot(c, bx, by, bx - d * (22 + 18 * pull), by + 42 + 22 * pull, T, w=14, seed=i + d)
        shaded(c, ap, col, light=(-.3 * d, -.5), rim=STAR_RIM, rim_w=10, outline=STAR_OUT, ow=7)
        for i in range(2, 13, 2):
            bx, by = cen[i]; c.drawCircle(bx, by, 9 - i * .35, P(shade(col, .28)))
        c.restore()
    # stomach: glossy pink sac from the mouth (under the dome) down into the crack (local y ≈ 255 - 70*lift)
    if stomach > 0.01:
        k = clamp(stomach); top_y = 40 + ly; cy_ = 262 - 70 * lift if crack_y is None else crack_y; bot_y = lerp(top_y + 30, cy_, min(1, k * 1.3))
        wv = 10 * math.sin(T * 5 + seed); n0 = 40; n1 = lerp(50, 120, k)
        st = skia.Path(); st.moveTo(-n0, top_y)
        st.cubicTo(-n0 - 30 + wv, lerp(top_y, bot_y, .45), -n1 * .8, bot_y - 50, -n1, bot_y)
        st.cubicTo(-n1 * .4, bot_y + 26, n1 * .4, bot_y + 22, n1, bot_y)
        st.cubicTo(n1 * .8, bot_y - 50, n0 + 30 - wv, lerp(top_y, bot_y, .45), n0, top_y); st.close()
        c.drawPath(st, rad((-20, lerp(top_y, bot_y, .3)), 200, [hexc("#ffd0da"), STOMACH_COL, hexc("#d4486c")], [0, .45, 1]))
        for i in range(3):
            fy = lerp(top_y, bot_y, (i + 1) / 4); ww = lerp(n0, n1, (i + 1) / 4) * .8
            c.drawPath(smooth_path([(-ww, fy), (0, fy + 10 + 5 * math.sin(T * 4 + i)), (ww, fy)], closed=False), P(alpha(hexc("#b8305a"), .4), stroke=5))
        c.drawPath(st, P(hexc("#7a1a34"), stroke=6))
        c.drawPath(smooth_path([(-n0 * .5, top_y + 20), (-n0 * .9, lerp(top_y, bot_y, .6))], closed=False), P(alpha(skia.ColorWHITE, .75), stroke=10, blur=2))
    # central dome (disc from the front) with face
    dome = blob(0, -70 + ly, 175, 112, n=14, wob=.04, t=T, seed=seed)
    shaded(c, dome, col, light=(-.35, -.6), rim=STAR_RIM, rim_w=12, outline=STAR_OUT, ow=8)
    rr = rng(60 + seed)
    for i in range(16):
        a_ = rr.random() * math.tau; dd = .3 + .6 * rr.random()
        c.drawCircle(math.cos(a_) * 140 * dd, -70 + ly + math.sin(a_) * 80 * dd - 20, 6 + rr.random() * 5, P(shade(col, .27)))
    for d in (-1, 1): eye(c, d * 50, -88 + ly, 32, T, look=look, blink_seed=seed + d, lid=squint, iris=hexc("#2b1a6a"))
    c.drawCircle(-104, -40 + ly, 18, P(alpha(hexc("#ff3a5a"), .35), blur=7)); c.drawCircle(104, -40 + ly, 18, P(alpha(hexc("#ff3a5a"), .35), blur=7))
    yy = -40 + ly
    if mouth == "smirk": c.drawPath(smooth_path([(-36, yy), (8, yy + 10), (40, yy - 10)], closed=False), P(STAR_OUT, stroke=8))
    elif mouth == "o": c.drawOval(skia.Rect.MakeXYWH(-18, yy - 10, 36, 30), P(STAR_OUT))
    else: c.drawPath(smooth_path([(-36, yy - 6), (0, yy + 16), (36, yy - 6)], closed=False), P(STAR_OUT, stroke=8))
    c.restore()

# ------------------------------------------------------------------ EP10: water cell racer, glass racers, kidney
CELL = dict(body=hexc("#ff8fa6"), rim=hexc("#ffe0ea"), line=hexc("#5a1830"), nuc=hexc("#b8326a"), dry=hexc("#b4735e"), cheek=hexc("#ff5a7a"))
def _cell_path(R, plump, T, seed=0, squash=0.0):
    """Round cell outline; plump 1 = smooth full circle, 0 = shrivelled raisin (crenated, wrinkly)."""
    k = clamp(plump); wr = (1 - k) * .16; n = 26; pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        w = wr * (math.sin(7 * a + seed) * .6 + math.sin(11 * a + 2 * seed) * .4) + (1 - k) * .05 * noise1(i * .7, seed)
        wob = .02 * math.sin(T * 3.1 + i * .9 + seed) * k
        r = R * (1 + w + wob)
        pts.append((r * math.cos(a) * (1 + squash), r * math.sin(a) * (1 - squash)))
    return smooth_path(pts, tension=.5)

def water_cell(c, x, y, s, T, plump=1.0, look=(0, 0), mood=0.0, seed=0, col=None, squash=0.0, blink_seed=0, sweat=0.0, glow=0.0):
    """EP10 body-cell racer, front view; origin = centre, s=1 ≈ 400 px wide when plump. plump 1 → 0 shrinks to a wrinkled raisin
    (~62% size, duller colour, wrinkle lines, tired eyes). mood +1 = big smile, -1 = wince. sweat 0..1 = drops flying off."""
    k = clamp(plump); base = col or CELL["body"]
    body = mixc(CELL["dry"], base, k)
    R = 200 * lerp(.62, 1.0, ease_out(k))
    c.save(); c.translate(x, y); c.scale(s, s)
    contact_shadow(c, 0, R * 1.05, R * 1.5, 46, .3)
    if glow > 0: c.drawCircle(0, 0, R * 1.5, P(alpha(hexc("#7ff0ff"), .35 * glow), blur=40))
    path = _cell_path(R, k, T, seed, squash)
    shaded(c, path, body, light=(-.35, -.6), rim=mixc(CELL["rim"], hexc("#ffd9b0"), 1 - k), rim_w=12, gloss=k > .3, outline=CELL["line"], ow=9)
    # cytoplasm specks + nucleus (moves off-centre, a little behind the face)
    r = rng(seed + 90)
    for i in range(9):
        a = r.random() * 6.283; d = R * (.35 + .45 * r.random())
        c.drawCircle(d * math.cos(a) + 6 * math.sin(T * 1.7 + i), d * math.sin(a) * .9, R * (.03 + .03 * r.random()), P(alpha(shade(body, -.3), .6)))
    c.drawOval(skia.Rect.MakeXYWH(R * .18, R * .28, R * .42, R * .34), P(alpha(CELL["nuc"], .55)))
    c.drawOval(skia.Rect.MakeXYWH(R * .26, R * .34, R * .12, R * .09), P(alpha(skia.ColorWHITE, .35)))
    if k < .8:   # wrinkle creases
        for i in range(5):
            a = .6 + i * 1.2 + seed
            c.drawPath(smooth_path([(R * .55 * math.cos(a), R * .55 * math.sin(a)), (R * .78 * math.cos(a + .18), R * .8 * math.sin(a + .18)),
                                    (R * .92 * math.cos(a + .05), R * .92 * math.sin(a + .05))], closed=False),
                       P(alpha(CELL["line"], .55 * (1 - k / .8)), stroke=6))
    # face
    er = R * lerp(.17, .2, k); ey = -R * .18; lid = lerp(.45, 0, k)
    for sx in (-1, 1):
        eye(c, sx * R * .3, ey, er, T, look=look, blink_seed=blink_seed + (sx > 0) * .2, lid=lid)
    if k > .4 and mood >= 0:
        c.drawOval(skia.Rect.MakeXYWH(-R * .62, R * .02, R * .22, R * .12), P(alpha(CELL["cheek"], .55), blur=8))
        c.drawOval(skia.Rect.MakeXYWH(R * .4, R * .02, R * .22, R * .12), P(alpha(CELL["cheek"], .55), blur=8))
    my = R * .2; mw = R * .28
    if mood >= 0:
        sm = skia.Path(); sm.moveTo(-mw, my); sm.quadTo(0, my + mw * (.4 + .9 * mood), mw, my); sm.quadTo(0, my + mw * (.1 + .3 * mood), -mw, my); sm.close()
        c.drawPath(sm, P(hexc("#5a1424"))); c.drawPath(sm, P(CELL["line"], stroke=5))
        if mood > .5: c.drawOval(skia.Rect.MakeXYWH(-mw * .4, my + mw * .45 * mood, mw * .8, mw * .35), P(hexc("#ff6f8a")))
    else:   # wince: wavy line + tongue
        m = -mood
        c.drawPath(smooth_path([(-mw, my), (-mw * .5, my - 8 * m), (0, my + 4), (mw * .5, my - 8 * m), (mw, my + 2)], closed=False), P(CELL["line"], stroke=7))
        if m > .5: c.drawOval(skia.Rect.MakeXYWH(-mw * .1, my, mw * .4, mw * .45 * m), P(hexc("#e8607a")))
    if sweat > 0:
        for i in range(3):
            ph = (T * 1.6 + i / 3) % 1; a = -2.3 + i * .55
            dx, dy = (R + 30 + 120 * ph) * math.cos(a), (R + 30 + 120 * ph) * math.sin(a) + 160 * ph * ph
            _drop(c, dx, dy, 18 * (1 - ph * .5), hexc("#8fe8ff"), a=sweat * (1 - ph))
    c.restore()

def _drop(c, x, y, r, col, a=1.0):
    p = skia.Path(); p.moveTo(x, y - r * 1.9); p.cubicTo(x + r * .4, y - r, x + r, y - r * .4, x + r, y + r * .15)
    p.cubicTo(x + r, y + r * .75, x + r * .5, y + r, x, y + r); p.cubicTo(x - r * .5, y + r, x - r, y + r * .75, x - r, y + r * .15)
    p.cubicTo(x - r, y - r * .4, x - r * .4, y - r, x, y - r * 1.9); p.close()
    c.drawPath(p, P(alpha(col, a))); c.drawPath(p, P(alpha(hexc("#0e2a3a"), a), stroke=max(2, r * .16)))
    c.drawCircle(x - r * .35, y - r * .1, r * .22, P(alpha(skia.ColorWHITE, .8 * a)))

GLASS = dict(fresh=hexc("#4fd6ff"), salt=hexc("#6fa69a"), line=hexc("#14222e"), glass=hexc("#dff6ff"))
def glass_racer(c, x, y, s, T, kind="fresh", level=1.0, run=0.0, look=(0, 0), mood=0.5, lean=0.0, seed=0, crystals=None, tired=0.0, blink_seed=0):
    """EP10 drinking-glass racer with a face and running legs. origin = ground point between the feet; s=1 ≈ 300 px wide, 520 px tall.
    kind 'fresh' (clear blue) or 'salt' (murky green-grey with salt crystals). level 0..1 = water fill. run = run speed (0 = standing).
    lean in degrees (forward = +). tired 0..1 droops the glass and the eyelids."""
    wcol = GLASS[kind]; ln = GLASS["line"]
    crystals = (kind == "salt") if crystals is None else crystals
    ph = T * 9 * (run > 0) + seed; bob = -abs(math.sin(ph)) * 22 * run
    c.save(); c.translate(x, y); c.scale(s, s)
    contact_shadow(c, 0, 4, 260, 34, .35)
    # legs (behind the glass) — sneakers, alternate stride
    for i, side in enumerate((-1, 1)):
        a = math.sin(ph + i * math.pi) * .7 * run
        hx, hy = side * 50, -120 + bob
        kx, ky = hx + 50 * math.sin(a), hy + 70 - 10 * abs(math.sin(a))
        fx, fy = hx + 80 * math.sin(a) + 10, min(0, hy + 120 - 30 * max(0, math.sin(a)))
        c.drawPath(smooth_path([(hx, hy), (kx, ky), (fx, fy - 16)], closed=False), P(ln, stroke=20))
        shoe = skia.Path(); shoe.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(fx - 30, fy - 34, 74, 34), 16, 16))
        shaded(c, shoe, hexc("#ff3d6e") if kind == "fresh" else hexc("#ffb03a"), rim=hexc("#ffffff"), rim_w=4, gloss=False, outline=ln, ow=5)
    c.translate(0, bob); c.rotate(lean + 6 * tired)
    # arms swinging
    for i, side in enumerate((-1, 1)):
        a = math.sin(ph + i * math.pi + math.pi) * .8 * run - .3 * tired
        sx0, sy0 = side * 120, -300
        c.drawPath(smooth_path([(sx0, sy0), (sx0 + side * 40 + 40 * math.sin(a), sy0 + 60), (sx0 + side * 30 + 70 * math.sin(a), sy0 + 120 - 20 * run)], closed=False),
                   P(ln, stroke=16))
        c.drawCircle(sx0 + side * 30 + 70 * math.sin(a), sy0 + 124 - 20 * run, 18, P(GLASS["glass"])); c.drawCircle(sx0 + side * 30 + 70 * math.sin(a), sy0 + 124 - 20 * run, 18, P(ln, stroke=5))
    # glass body (tumbler: wider top)
    top, bot = -520 + 30 * tired, -110
    gp = skia.Path(); gp.moveTo(-150, top); gp.lineTo(150, top); gp.lineTo(118, bot); gp.quadTo(0, bot + 18, -118, bot); gp.close()
    c.drawPath(gp, P(alpha(GLASS["glass"], .28)))
    # water
    lv = clamp(level)
    if lv > 0.01:
        wy = lerp(bot, top + 40, lv); slosh = 14 * math.sin(T * 6 + seed) * (.3 + run)
        c.save(); c.clipPath(gp, doAntiAlias=True)
        wp = skia.Path(); wp.moveTo(-160, wy - slosh)
        for i in range(1, 9): wp.lineTo(-160 + i * 40, wy - slosh * (1 - i / 4) + 5 * math.sin(T * 7 + i))
        wp.lineTo(160, bot + 40); wp.lineTo(-160, bot + 40); wp.close()
        c.drawPath(wp, lin((0, wy), (0, bot), [shade(wcol, .25), wcol, shade(wcol, -.3)]))
        c.drawPath(smooth_path([(-160, wy - slosh)] + [(-160 + i * 40, wy - slosh * (1 - i / 4) + 5 * math.sin(T * 7 + i)) for i in range(1, 9)], closed=False),
                   P(alpha(skia.ColorWHITE, .6), stroke=6))
        r = rng(seed + 7)
        for i in range(8 if kind == "fresh" else 5):   # bubbles
            bx = -100 + 200 * r.random(); by = bot - ((T * 70 * (1 + r.random()) + 300 * r.random()) % max(1, bot - wy))
            c.drawCircle(bx, by, 5 + 6 * r.random(), P(alpha(skia.ColorWHITE, .55), stroke=3))
        if crystals:
            for i in range(9):
                bx = -105 + 210 * r.random(); by = lerp(wy + 30, bot - 20, r.random()) + 10 * math.sin(T * 2 + i)
                if by > wy + 10: salt_cube(c, bx, by, 14 + 8 * r.random(), T * 40 * (r.random() - .5) + i * 30)
        c.restore()
    # glass rim highlight + outline + gloss streaks
    c.drawPath(gp, P(alpha(skia.ColorWHITE, .5), stroke=16, blur=6))
    c.drawPath(gp, P(ln, stroke=9))
    c.drawOval(skia.Rect.MakeXYWH(-150, top - 16, 300, 32), P(alpha(GLASS["glass"], .5))); c.drawOval(skia.Rect.MakeXYWH(-150, top - 16, 300, 32), P(ln, stroke=7))
    c.drawLine(-110, top + 50, -92, bot - 50, P(alpha(skia.ColorWHITE, .55), stroke=14)); c.drawLine(-78, top + 70, -70, top + 170, P(alpha(skia.ColorWHITE, .4), stroke=8))
    # face on the glass
    fy = top + 150
    for sx in (-1, 1):
        eye(c, sx * 48, fy, 34, T, look=look, blink_seed=blink_seed + seed + (sx > 0) * .3, lid=.5 * tired)
    mw, my = 42, fy + 70
    if mood >= 0:
        sm = skia.Path(); sm.moveTo(-mw, my); sm.quadTo(0, my + mw * (.5 + mood), mw, my); sm.quadTo(0, my + mw * .3, -mw, my); sm.close()
        c.drawPath(sm, P(hexc("#2a1020"))); c.drawPath(sm, P(ln, stroke=5))
    else:
        c.drawPath(smooth_path([(-mw, my + 8), (0, my - 10 * -mood), (mw, my + 8)], closed=False), P(ln, stroke=7))
    c.drawOval(skia.Rect.MakeXYWH(-112, fy + 30, 40, 22), P(alpha(hexc("#ff6f9a"), .45), blur=6)); c.drawOval(skia.Rect.MakeXYWH(72, fy + 30, 40, 22), P(alpha(hexc("#ff6f9a"), .45), blur=6))
    c.restore()

def salt_cube(c, x, y, r, rot=0.0, a=1.0):
    """A sparkly salt crystal (cube in 3/4 view), centre x,y, half-size r."""
    c.save(); c.translate(x, y); c.rotate(rot)
    top = skia.Path(); top.moveTo(-r, -r * .45); top.lineTo(0, -r * .95); top.lineTo(r, -r * .45); top.lineTo(0, 0); top.close()
    lf = skia.Path(); lf.moveTo(-r, -r * .45); lf.lineTo(0, 0); lf.lineTo(0, r); lf.lineTo(-r, r * .5); lf.close()
    rf = skia.Path(); rf.moveTo(r, -r * .45); rf.lineTo(0, 0); rf.lineTo(0, r); rf.lineTo(r, r * .5); rf.close()
    c.drawPath(top, P(alpha(hexc("#ffffff"), a))); c.drawPath(lf, P(alpha(hexc("#d8e8f0"), a))); c.drawPath(rf, P(alpha(hexc("#a8c0d0"), a)))
    for pth in (top, lf, rf): c.drawPath(pth, P(alpha(hexc("#3a5060"), a), stroke=max(1.5, r * .12)))
    c.restore()

KID = dict(body=hexc("#c8465c"), rim=hexc("#ffb0a0"), line=hexc("#3e0c1a"), tube=hexc("#ffd23a"))
def kidney(c, x, y, s, T, strain=0.0, look=(0, 0), mood=0.3, seed=0, drip=0.0, blink_seed=0):
    """EP10 kidney 'checkpoint' character: bean shape facing right (hilum notch on the left), face, ureter tube at the bottom.
    origin = centre; s=1 ≈ 360 px wide. strain 0..1 = squeezing/sweating; drip 0..1 = yellowish drops leave the tube."""
    sq = .05 * strain * math.sin(T * 14)
    c.save(); c.translate(x, y); c.scale(s * (1 + sq), s * (1 - sq))
    contact_shadow(c, 0, 250, 300, 40, .28)
    # ureter
    c.drawPath(smooth_path([(-90, 40), (-120, 150), (-60, 230), (-40, 320)], closed=False), P(KID["line"], stroke=34))
    c.drawPath(smooth_path([(-90, 40), (-120, 150), (-60, 230), (-40, 320)], closed=False), P(hexc("#f2c26a"), stroke=22))
    if drip > 0:
        for i in range(3):
            ph = (T * 1.4 + i / 3) % 1
            _drop(c, -40, 330 + 160 * ph, 16, KID["tube"], a=drip * (1 - ph))
    bean = smooth_path([(20, -230), (150, -170), (190, -20), (150, 160), (20, 230), (-110, 190), (-160, 90), (-70, 20), (-70, -40), (-160, -100), (-120, -200)], tension=.45)
    shaded(c, bean, KID["body"], light=(.2, -.6), rim=KID["rim"], rim_w=12, outline=KID["line"], ow=9)
    for i in range(4):   # subtle lobes
        c.drawPath(smooth_path([(0, -140 + i * 90), (60, -120 + i * 90), (110, -130 + i * 90)], closed=False), P(alpha(KID["line"], .25), stroke=5))
    for sx in (-1, 1):
        eye(c, 40 + sx * 50, -60, 36, T, look=look, blink_seed=blink_seed + seed + (sx > 0) * .4, lid=.25 * strain)
        c.drawLine(40 + sx * 50 - 30, -112 - 12 * strain * (sx < 0) + 6 * strain * (sx > 0), 40 + sx * 50 + 30, -112 + 12 * strain * (sx < 0) - 6 * strain * (sx > 0), P(KID["line"], stroke=9))
    mw, my = 40, 30
    if mood >= 0 and strain < .5:
        sm = skia.Path(); sm.moveTo(40 - mw, my); sm.quadTo(40, my + mw * (.5 + mood), 40 + mw, my); sm.quadTo(40, my + mw * .3, 40 - mw, my); sm.close()
        c.drawPath(sm, P(hexc("#2a0812"))); c.drawPath(sm, P(KID["line"], stroke=5))
    else:   # gritted teeth
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(40 - mw, my - 14, 2 * mw, 30), 10, 10)
        c.drawRRect(rr, P(skia.ColorWHITE)); c.drawLine(40 - mw, my + 1, 40 + mw, my + 1, P(KID["line"], stroke=4))
        for i in range(1, 4): c.drawLine(40 - mw + i * mw / 2, my - 14, 40 - mw + i * mw / 2, my + 16, P(KID["line"], stroke=3))
        c.drawRRect(rr, P(KID["line"], stroke=5))
    if strain > 0:
        for i in range(2):
            ph = (T * 1.2 + i * .5) % 1
            _drop(c, 170 + 30 * ph, -170 + 120 * ph, 20, hexc("#8fe8ff"), a=strain * (1 - ph))
    c.restore()


# ================================================================ EP11 (water journey): droplet submarine, villus, red blood cell
EP11 = dict(body=hexc("#3fd6ff"), deep=hexc("#0f86c4"), rim=hexc("#d4fcff"), line=hexc("#08365a"), cheek=hexc("#ff8fb0"),
            mouth=hexc("#0b2846"), tongue=hexc("#ff7f9e"), brass=hexc("#ffc94a"), flag=hexc("#ff6a4a"), flag2=hexc("#ffe14d"))

def _ep11_drop_path(R, squash=0.0, T=0.0, wob=0.0):
    sx, sy = 1 + .5 * squash, 1 - squash
    pts = [(0, -1.55 * R)]
    for i in range(11):
        a = math.radians(-38 + i * (256 / 10))
        k = 1 + wob * .03 * math.sin(T * 7 + i * 1.3)
        pts.append((R * math.cos(a) * k, R * math.sin(a) * k))
    return smooth_path([(x * sx, y * sy) for x, y in pts], tension=.62)

def ep11_droplet_sub(c, x, y, s, T, look=(0, 0), mood=0.8, arms_up=0.0, flag=True, tilt=0.0, squash=0.0, blink_seed=0,
                     spin=None, glow=0.35, wave=0.0, mouth_open=0.4, periscope=1.0, a=1.0):
    """EP11 hero: a water-droplet submarine with a face (the 'passenger' the guide flies). Origin = body centre, s=1 ≈ 300 px wide.
    arms_up 0 = arms out, 1 = both up (waterslide whee); flag = tour-guide pennant in the right hand; wave 0..1 waves the left hand;
    periscope on the tip, propeller under the belly (spin = angle, default from T)."""
    R = 150.0; C = EP11
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    if a < .999: c.saveLayerAlpha(None, int(255 * clamp(a)))
    if glow > 0: c.drawCircle(0, -R * .1, R * 1.45, P(alpha(hexc("#7ff4ff"), .3 * glow), blur=45))
    # propeller (behind the belly)
    sp = T * 26 if spin is None else spin
    c.drawRect(skia.Rect.MakeXYWH(-10, R * .9, 20, 44), P(shade(C["brass"], -.25)))
    for k in (0, 1):
        w = abs(math.cos(sp + k * math.pi / 2)) * 70 + 8
        c.drawOval(skia.Rect.MakeXYWH(-w, R * .9 + 34, 2 * w, 26), P(alpha(shade(C["brass"], .1 - .25 * k), .95)))
    c.drawCircle(0, R * .9 + 47, 14, P(C["brass"])); c.drawCircle(-4, R * .9 + 43, 5, P(alpha(skia.ColorWHITE, .7)))
    # periscope from the tip
    if periscope > 0:
        h = 70 * periscope; px0, py0 = R * .08, -1.42 * R
        c.drawLine(px0, py0, px0, py0 - h, P(C["line"], stroke=30)); c.drawLine(px0, py0, px0, py0 - h, P(shade(C["brass"], -.1), stroke=20))
        c.drawLine(px0, py0 - h, px0 + 46, py0 - h, P(C["line"], stroke=30)); c.drawLine(px0, py0 - h, px0 + 46, py0 - h, P(C["brass"], stroke=20))
        c.drawCircle(px0 + 52, py0 - h, 17, P(C["line"])); c.drawCircle(px0 + 52, py0 - h, 12, rad((px0 + 48, py0 - h - 4), 14, [hexc("#ffffff"), hexc("#7fe8ff")]))
    # arms (behind body edge): shoulder -> hand
    def arm(sx_, up, wv):
        shx, shy = sx_ * R * .86, R * .12
        ang = lerp(math.radians(25), math.radians(-62), up) + wv
        ang = ang if sx_ > 0 else math.pi - ang
        el = (shx + math.cos(ang) * 62, shy + math.sin(ang) * 62)
        hx, hy = el[0] + math.cos(ang - sx_ * .35) * 58, el[1] + math.sin(ang - sx_ * .35) * 58
        path = smooth_path([(shx, shy), el, (hx, hy)], closed=False)
        c.drawPath(path, P(C["line"], stroke=30)); c.drawPath(path, P(C["body"], stroke=20))
        c.drawCircle(hx, hy, 20, P(C["line"])); c.drawCircle(hx, hy, 15, P(shade(C["body"], .15)))
        return hx, hy
    wv = .45 * math.sin(T * 14) * wave
    arm(-1, max(arms_up, wave * .9), wv)
    hx, hy = arm(1, arms_up, 0.0)
    if flag:
        top = (hx + 6, hy - 150)
        c.drawLine(hx, hy + 10, *top, P(hexc("#2a1a10"), stroke=9))
        fl = [(top[0], top[1] + 4)]
        for i in range(1, 6):
            u = i / 5; fl.append((top[0] + 120 * u, top[1] + 4 + 30 * u + 9 * math.sin(T * 9 - u * 4) * u))
        fl += [(top[0], top[1] + 62)]
        pth = smooth_path(fl, tension=.3)
        c.drawPath(pth, lin((top[0], top[1]), (top[0] + 120, top[1] + 40), [C["flag"], C["flag2"]]))
        c.drawPath(pth, P(C["line"], stroke=5))
        c.drawCircle(*top, 8, P(C["brass"]))
    # body
    body = _ep11_drop_path(R, squash, T, wob=1.0)
    contact = skia.Path(body)
    shaded(c, body, C["body"], light=(-.35, -.55), rim=C["rim"], rim_w=13, gloss=True, outline=C["line"], ow=9)
    c.save(); c.clipPath(body, doAntiAlias=True)
    c.drawOval(skia.Rect.MakeXYWH(-R * .2, R * .35, R * 1.3, R * .9), P(alpha(C["deep"], .45), blur=30))   # deep core
    r = rng(111)
    for i in range(6):                                                                  # tiny inner bubbles drifting up
        bx = (r.random() - .5) * R * 1.3; ph = (T * (.3 + .3 * r.random()) + r.random()) % 1
        by = lerp(R * .8, -R * .9, ph); br = 6 + 9 * r.random()
        c.drawCircle(bx, by, br, P(alpha(skia.ColorWHITE, .45 * math.sin(math.pi * ph)), stroke=2.5))
    c.restore()
    c.drawPath(smooth_path([(-R * .62, -R * .55), (-R * .72, -R * .1), (-R * .62, R * .3)], closed=False), P(alpha(skia.ColorWHITE, .55), stroke=12))
    # face
    er = R * .24; ey = -R * .12
    for sx_ in (-1, 1):
        eye(c, sx_ * R * .34, ey, er, T, look=look, blink_seed=blink_seed, iris=hexc("#1a4a8a"))
    for sx_ in (-1, 1):
        c.drawOval(skia.Rect.MakeXYWH(sx_ * R * .58 - R * .14, R * .12, R * .28, R * .14), P(alpha(C["cheek"], .6), blur=8))
    my, mw = R * .3, R * .3
    mo = clamp(mouth_open)
    sm = skia.Path(); sm.moveTo(-mw, my); sm.quadTo(0, my + mw * (.35 + .55 * mood + .9 * mo), mw, my)
    sm.quadTo(0, my + mw * (.1 + .2 * mood), -mw, my); sm.close()
    c.drawPath(sm, P(C["mouth"]))
    if mo > .25:
        c.save(); c.clipPath(sm, doAntiAlias=True)
        c.drawOval(skia.Rect.MakeXYWH(-mw * .45, my + mw * (.25 + .5 * mo), mw * .9, mw * .6), P(C["tongue"])); c.restore()
    c.drawPath(sm, P(C["line"], stroke=6))
    if a < .999: c.restore()
    c.restore()

VIL = dict(body=hexc("#ff6f8c"), deep=hexc("#b8284c"), rim=hexc("#ffd6de"), line=hexc("#4a0a1e"), cap_r=hexc("#ff2a3a"), cap_b=hexc("#6a7cff"))

def _ep11_villus_path(x, y, h, w, sway, T, seed):
    L, R_ = [], []
    n = 9
    for i in range(n + 1):
        u = i / n
        cx = x + sway * h * .28 * u * u + 10 * math.sin(T * 1.6 + seed + u * 2) * u
        cy = y - h * u
        ww = w * (.5 - .08 * u) * (1 + .06 * math.sin(T * 2 + seed * 3 + u * 5))
        L.append((cx - ww, cy)); R_.append((cx + ww, cy))
    tip = (L[-1][0] + R_[-1][0]) / 2, L[-1][1] - w * .42
    return smooth_path(L + [tip] + R_[::-1], tension=.55), tip

def ep11_villus(c, x, y, h, w, T, sway=0.0, soak=0.0, seed=0, col=None, lit=0.0):
    """EP11 villus: a soft finger standing on the gut wall (base at x,y; height h; width w). sway bends it;
    soak 0..1 = aqua water specks drawn in through the tip and down its middle into a capillary; lit = aqua glow."""
    base = col or VIL["body"]
    path, tip = _ep11_villus_path(x, y, h, w, sway, T, seed)
    if lit > 0: c.drawPath(path, P(alpha(hexc("#7ff4ff"), .5 * lit), blur=26))
    shaded(c, path, base, light=(-.4, -.5), rim=VIL["rim"], rim_w=max(4, w * .09), gloss=True, outline=VIL["line"], ow=max(3, w * .06))
    c.save(); c.clipPath(path, doAntiAlias=True)
    for k, col_ in ((-.18, VIL["cap_r"]), (.18, VIL["cap_b"])):           # capillary loop inside
        pts = []
        for i in range(8):
            u = .05 + .85 * i / 7
            cx = x + sway * h * .28 * u * u + 10 * math.sin(T * 1.6 + seed + u * 2) * u
            pts.append((cx + k * w * (1 - .3 * u) + 4 * math.sin(i * 1.7 + seed), y - h * u))
        c.drawPath(smooth_path(pts, closed=False), P(alpha(col_, .55), stroke=max(2, w * .05)))
    if soak > 0:
        r = rng(seed + 300)
        for i in range(7):
            ph = (T * .9 + i / 7 + r.random() * .1) % 1
            u = 1.02 - ph
            cx = x + sway * h * .28 * u * u + 10 * math.sin(T * 1.6 + seed + u * 2) * u
            c.drawCircle(cx, y - h * u, max(3, w * .07) * (1 - .4 * ph), P(alpha(hexc("#9ff6ff"), soak * math.sin(math.pi * ph))))
    c.restore()

def ep11_rbc(c, x, y, r, T=0.0, rot=0.0, tilt=0.55, a=1.0, col=None):
    """EP11 red blood cell: biconcave disc (rx = r, ry = r*tilt), darker dimple, gloss."""
    col = col or hexc("#e5283c")
    c.save(); c.translate(x, y); c.rotate(rot)
    rx, ry = r, r * clamp(tilt, .18, 1)
    o = skia.Rect.MakeXYWH(-rx, -ry, 2 * rx, 2 * ry)
    c.drawOval(o, rad((-rx * .3, -ry * .5), rx * 1.4, [alpha(shade(col, .25), a), alpha(col, a), alpha(shade(col, -.45), a)], [0, .5, 1]))
    c.drawOval(skia.Rect.MakeXYWH(-rx * .55, -ry * .5 + ry * .08, rx * 1.1, ry * 1.0), P(alpha(shade(col, -.3), .7 * a), blur=max(2, r * .12)))
    c.drawOval(skia.Rect.MakeXYWH(-rx * .7, -ry * .82, rx * .7, ry * .3), P(alpha(skia.ColorWHITE, .35 * a), blur=max(1, r * .06)))
    c.drawOval(o, P(alpha(hexc("#4a0610"), a), stroke=max(2, r * .07)))

# ------------------------------------------------------------------ EP12 giant anteater + worker ant
EP12_FUR = hexc("#6b5a4a"); EP12_DARK = hexc("#1e1712"); EP12_CREAM = hexc("#efe4cc")

def ep12_snout_tip(x, y, s, facing=1, droop=0.0, head_rot=0.0):
    """World position of the anteater's snout tip (where the tongue comes out), matching ep12_anteater()."""
    hx, hy = 250, -262
    tx, ty = 640 - hx, -170 + 60 * droop - hy
    a = math.radians(head_rot); rx, ry = tx * math.cos(a) - ty * math.sin(a), tx * math.sin(a) + ty * math.cos(a)
    return x + facing * s * (hx + rx), y + s * (hy + ry)

def ep12_anteater(c, x, y, s, T, facing=1, walk=0.0, walk_ph=None, droop=0.0, head_rot=0.0, look=(1, 0), squint=0.0,
                  ouch=0.0, tail_sway=1.0, seed=0, xray=None, stomach_squeeze=0.0):
    """Giant anteater, side view, facing right (facing=-1 mirrors). Anchor (x,y) = ground under the body. s=1 ~ 1250 px nose-to-tail.
    walk 0..1 knuckle-walk cycle amplitude; droop 0..1 snout dips to the ground; head_rot degrees; ouch 0..1 = wince (eyes shut, ears back).
    xray: callable(c) drawn inside the belly (GULP-CAM), stomach_squeeze passed by caller."""
    c.save(); c.translate(x, y); c.scale(facing * s, s)
    ph = (T * 2.4 + seed) * 2 * math.pi if walk_ph is None else walk_ph
    bob = -10 * walk * abs(math.sin(ph))
    c.translate(0, bob)
    contact_shadow(c, -40, 2 - bob, 760, 44, .4)
    fur_l = shade(EP12_FUR, .18); fur_d = shade(EP12_FUR, -.35)
    # --- tail: huge bushy flag (behind everything)
    sw_ = 10 * tail_sway * math.sin(T * 1.6 + seed)
    tail = smooth_path([(-260, -300), (-420, -360 + sw_ * .3), (-600, -430 + sw_), (-700, -360 + sw_), (-660, -230 + sw_ * .6),
                        (-560, -140), (-420, -120), (-280, -170)], tension=.55)
    c.drawPath(tail, P(alpha(skia.ColorBLACK, .25), blur=14))
    shaded(c, tail, shade(EP12_FUR, -.12), light=(-.3, -.8), rim=hexc("#ffcf7a"), rim_w=12, outline=OUT, ow=7)
    for i in range(16):   # long hair strands
        u = i / 15; bx, by = lerp(-300, -640, u), lerp(-260, -330, u) + sw_ * u
        c.drawLine(bx, by + 60, bx - 40, by + 110 + 10 * math.sin(i), P(alpha(fur_d, .7), stroke=5))
        c.drawLine(bx, by - 40, bx - 50, by - 80 - 12 * math.cos(i), P(alpha(fur_l, .6), stroke=4))
    # --- far legs (darker)
    def leg(px, py, ph_, front, far):
        col = shade(EP12_CREAM if front else EP12_FUR, -.3 if far else 0)
        lift = max(0, math.sin(ph_)) * 34 * walk; swing = math.cos(ph_) * 40 * walk
        knee = (px + swing * .4, py + 110 - lift * .5); foot = (px + swing, -8 - lift)
        c.drawPath(smooth_path([(px - 40, py), knee, (foot[0] - 34, foot[1]), (foot[0] + 34, foot[1]), (px + 44, py + 10)], tension=.4),
                   P(col)); c.drawPath(smooth_path([(px - 40, py), knee, (foot[0] - 34, foot[1]), (foot[0] + 34, foot[1]), (px + 44, py + 10)], tension=.4), P(OUT, stroke=6))
        if front:  # black wristband + big curled claws (knuckle-walker)
            c.drawRect(skia.Rect.MakeXYWH(knee[0] - 30, knee[1] + 8, 62, 26), P(shade(EP12_DARK, .1 if not far else -.1)))
            for k in range(3):
                cx_ = foot[0] - 6 + k * 14
                c.drawPath(smooth_path([(cx_, foot[1] - 6), (cx_ + 16, foot[1] - 4), (cx_ + 10, foot[1] + 12)], closed=False, tension=.5), P(hexc("#d9cfb8"), stroke=7))
        else:
            c.drawOval(skia.Rect.MakeXYWH(foot[0] - 38, foot[1] - 14, 80, 30), P(shade(col, -.2)))
    leg(150, -170, ph + math.pi, True, True); leg(-230, -170, ph, False, True)
    # --- body
    body = smooth_path([(-330, -250), (-250, -380), (-40, -420), (160, -390), (260, -320), (250, -190), (140, -120), (-100, -110), (-300, -150)], tension=.55)
    shaded(c, body, EP12_FUR, light=(-.2, -.8), rim=hexc("#ffcf7a"), rim_w=16, outline=OUT, ow=7)
    if xray:
        c.save(); c.clipPath(body, doAntiAlias=True)
        c.drawPath(body, P(alpha(hexc("#08223a"), .82)))
        c.translate(-20, -260); xray(c); c.restore()
        c.drawPath(body, P(alpha(hexc("#7ff0ff"), .9), stroke=6))
    else:
        r = rng(121 + seed)   # fur texture
        for i in range(60):
            fx, fy = -300 + 540 * r.random(), -390 + 260 * r.random()
            c.drawLine(fx, fy, fx - 18, fy + 22, P(alpha(fur_d if i % 2 else fur_l, .35), stroke=3))
        # signature diagonal stripe: black band with white edges, chest -> shoulder
        band = smooth_path([(250, -230), (120, -300), (-60, -400), (-20, -420), (150, -350), (262, -290)], tension=.4)
        c.save(); c.clipPath(body, doAntiAlias=True)
        c.drawPath(band, P(EP12_CREAM, stroke=40)); c.drawPath(band, P(EP12_DARK)); c.drawPath(band, P(EP12_DARK, stroke=14))
        c.restore()
    # --- near legs
    leg(-200, -160, ph + math.pi, False, False); leg(180, -160, ph, True, False)
    # --- head + long tube snout
    c.save(); c.translate(250, -262); c.rotate(head_rot)
    tip_y = -170 + 60 * droop + 262
    snout = smooth_path([(-40, -70), (90, -58), (260, -20 + tip_y * .25), (390, tip_y - 18), (395, tip_y + 14), (250, tip_y * .5 + 30),
                         (100, 52), (-20, 70), (-70, 10)], tension=.45)
    shaded(c, snout, shade(EP12_FUR, .1), light=(-.2, -.9), rim=hexc("#ffcf7a"), rim_w=10, outline=OUT, ow=7)
    c.drawOval(skia.Rect.MakeXYWH(372, tip_y - 16, 26, 30), P(EP12_DARK))          # tiny mouth/nose tip
    # ear (folds back on ouch)
    ear = blob(-20 - 10 * ouch, -70 + 6 * ouch, 26, 20 + 6 * (1 - ouch), n=8, rot=-.5 - ouch)
    shaded(c, ear, shade(EP12_FUR, -.05), outline=OUT, ow=5)
    # eye: small but expressive (saccades + blinks), wince on ouch
    ex, ey = 60, -14
    if ouch > .5:
        for d in (-1, 1): c.drawLine(ex - 18, ey + d * 10, ex + 16, ey, P(OUT, stroke=7))
    else:
        eye(c, ex, ey, 21, T, look=look, blink_seed=seed + 3, lid=squint, iris=hexc("#3a2414"))
    c.drawPath(smooth_path([(ex - 26, ey - 30), (ex + 4, ey - 38 - 8 * ouch), (ex + 30, ey - 30)], closed=False), P(OUT, stroke=6))  # brow
    c.drawCircle(ex + 70, ey + 34, 14, P(alpha(hexc("#ff8a8a"), .35), blur=6))   # blush
    c.restore()
    c.restore()

def ep12_tongue(c, pts, T, w=26, ants=0, seed=0, slime=1.0, ant_s=0.5):
    """Long sticky tongue along pts (snout tip first). Tapered, glossy, saliva beads; `ants` stuck along it."""
    if len(pts) < 2: return
    path = smooth_path(pts, closed=False, tension=.5)
    me = skia.PathMeasure(path, False); L = me.getLength()
    if L < 2: return
    n = max(8, int(L / 14))
    prev = None
    for i in range(n + 1):        # tapered stroke as overlapping round segments
        u = i / n; pos, tan = me.getPosTan(L * u)
        ww = w * (1 - .55 * u)
        if prev is not None:
            c.drawLine(prev[0], prev[1], pos.x(), pos.y(), P(hexc("#7a2a4a"), stroke=ww + 8))
        prev = (pos.x(), pos.y())
    prev = None
    for i in range(n + 1):
        u = i / n; pos, tan = me.getPosTan(L * u); ww = w * (1 - .55 * u)
        if prev is not None:
            c.drawLine(prev[0], prev[1], pos.x(), pos.y(), P(hexc("#e06a8e"), stroke=ww))
            c.drawLine(prev[0], prev[1] - ww * .22, pos.x(), pos.y() - ww * .22, P(alpha(hexc("#ffc2d4"), .7), stroke=ww * .25))
        prev = (pos.x(), pos.y())
    r = rng(300 + seed)
    for i in range(int(L / 60) * int(slime > 0)):   # saliva beads (gloss)
        pos, tan = me.getPosTan(L * r.random()); dd = (r.random() - .5) * w * .7
        c.drawCircle(pos.x(), pos.y() + dd, 4 + 4 * r.random(), P(alpha(hexc("#ffffff"), .55 * slime)))
    for i in range(ants):
        u = .25 + .73 * ((i * .618 + r.random() * .2) % 1); pos, tan = me.getPosTan(L * u)
        side = 1 if i % 2 else -1
        ep12_ant(c, pos.x(), pos.y() + side * w * .35, ant_s * (1 - .3 * u), T, rot=math.degrees(math.atan2(tan.y(), tan.x())) + side * 70 + 20 * math.sin(i),
                 stuck=1.0, seed=i + seed)
    return me.getPosTan(L)[0]

def ep12_ant(c, x, y, s, T, rot=0.0, walk=0.0, angry=0.0, bite=0.0, stuck=0.0, look=(1, 0), seed=0, col=None):
    """Worker ant, side view facing right, s=1 ~ 150 px long. walk 0..1 legs; angry 0..1 (brows + open jaws); bite 0..1 jaw snap; stuck = flailing."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    col = col or hexc("#c8361e"); line = hexc("#1a0d0a")
    ph = T * 14 + seed * 1.7
    for i in range(3):   # legs
        hx = -6 + i * 18; a = math.sin(ph + i * 2.1) * (10 * walk + 18 * stuck)
        c.drawPath(smooth_path([(hx, 4), (hx + 8 + a * .4, 26), (hx - 6 + a, 46)], closed=False, tension=.3), P(line, stroke=6))
    c.drawPath(blob(-44, 0, 34, 26, n=10), P(line))                       # outline layers
    gaster = blob(-44, 0, 30, 22, n=10); shaded(c, gaster, col, light=(-.3, -.7), rim=hexc("#ffb36a"), rim_w=5)
    shaded(c, blob(0, -2, 18, 14, n=8), col, outline=line, ow=4)          # thorax
    shaded(c, blob(34, -8, 24, 22, n=10), shade(col, .08), rim=hexc("#ffb36a"), rim_w=5, outline=line, ow=5)
    for d in (0, 1):   # antennae
        aw = 6 * math.sin(ph * .7 + d)
        c.drawPath(smooth_path([(40, -26), (52 + d * 8, -52 + aw), (70 + d * 10, -46 + aw)], closed=False), P(line, stroke=4))
    # jaws
    jo = .3 + .7 * angry * (1 - bite) + .2 * math.sin(ph) * stuck
    for d in (-1, 1):
        c.drawPath(smooth_path([(52, -4 + d * 2), (66, -4 + d * 10 * jo), (72, -4 + d * 4 * jo)], closed=False), P(line, stroke=6))
    eye(c, 40, -14, 8, T, look=look, blink_seed=seed, iris=hexc("#2a1a10"))
    if angry > .2:
        c.drawLine(30, -28 + 4 * angry, 50, -22 - 2 * angry, P(line, stroke=5))
    c.restore()


# ---------------------------------------------------------------- EP13 (wrong pipe)

def _ep13_st(p, w):
    """EP13: turn a gradient paint into a stroke paint."""
    p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); return p
def ep13_epiglottis(c, x, y, s, T, ang=0.0, look=(0, 0), mood=0.0, laugh=0.0, lantern=1.0, wave=0.0, jiggle=0.0, seed=0, a=1.0):
    """EP13 heroine: the epiglottis as a railway switch operator. A leaf-shaped rose flap hinged at (x, y),
    pointing up at ang=0 (degrees, +90 = lying to the right). Conductor cap on the tip, brass lantern arm.
    mood 0 calm -> 1 alarmed (O mouth, raised brows); laugh 0..1 (closed happy eyes, big open grin, shaking)."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang + laugh * 4 * math.sin(T * 38)); c.scale(s, s)
    sq = 1 + .05 * jiggle * math.sin(T * 22) + .03 * laugh * math.sin(T * 38 + 1)
    c.scale(1 / sq, sq)
    base, rim, line = hexc("#ff8fb5"), hexc("#ffe0ec"), hexc("#5a1030")
    body = smooth_path([(-26, 14), (-46, -70), (-66, -160), (-62, -228), (-36, -266), (0, -276), (36, -266), (62, -228),
                        (66, -160), (46, -70), (26, 14)])
    contact_shadow(c, 0, 10, 90, 26, .25)
    shaded(c, body, base, light=(-.5, -.6), rim=rim, rim_w=10, outline=line, ow=7)
    # cartilage texture: soft veins
    for k in (-1, 1):
        c.drawPath(smooth_path([(0, 0), (k * 14, -70), (k * 26, -130)], closed=False), P(alpha(hexc("#e0607e"), .35), stroke=5))
    c.drawPath(smooth_path([(0, 6), (0, -120)], closed=False), P(alpha(hexc("#e0607e"), .4), stroke=6))
    # blush
    for k in (-1, 1): c.drawOval(skia.Rect.MakeXYWH(k * 42 - 16, -158, 32, 16), P(alpha(hexc("#ff4f7f"), .45), blur=5))
    # eyes / brows
    ey, ex, er = -196, 24, 21
    if laugh > .5:
        for k in (-1, 1):
            c.drawPath(smooth_path([(k * ex - 16, ey + 6), (k * ex, ey - 10), (k * ex + 16, ey + 6)], closed=False), P(line, stroke=7))
    else:
        for k in (-1, 1): eye(c, k * ex, ey, er, T, look=look, blink_seed=seed + k, iris=hexc("#7a2a12"))
    bl = 10 * mood
    for k in (-1, 1):
        c.drawLine(k * ex - 14, ey - 34 - bl + (k * 4 * mood), k * ex + 14, ey - 34 - bl - (k * 4 * mood), P(line, stroke=6))
    # mouth
    my = -150
    if laugh > .3:
        m = skia.Path(); m.moveTo(-28, my - 6); m.cubicTo(-24, my + 34 * laugh, 24, my + 34 * laugh, 28, my - 6); m.close()
        c.drawPath(m, P(hexc("#5a0c24"))); c.drawPath(m, P(line, stroke=5))
        c.drawOval(skia.Rect.MakeXYWH(-12, my + 8 * laugh, 24, 12 * laugh), P(hexc("#ff6f8f")))
    elif mood > .4:
        c.drawOval(skia.Rect.MakeXYWH(-11 - 4 * mood, my - 8, 22 + 8 * mood, 18 + 14 * mood), P(hexc("#5a0c24")))
    else:
        c.drawPath(smooth_path([(-18, my - 4), (0, my + 8), (18, my - 4)], closed=False), P(line, stroke=6))
    # conductor cap on the tip
    crown = smooth_path([(-46, -252), (-50, -292), (-30, -312), (30, -312), (50, -292), (46, -252)])
    shaded(c, crown, hexc("#27306a"), light=(-.4, -.6), rim=hexc("#7a8cff"), rim_w=6, outline=hexc("#0e1030"), ow=5)
    c.drawRoundRect(skia.Rect.MakeLTRB(-58, -262, 58, -246), 8, 8, lin((0, -262), (0, -246), [hexc("#ffe38a"), hexc("#b07a1a")]))
    c.drawRoundRect(skia.Rect.MakeLTRB(-58, -262, 58, -246), 8, 8, P(hexc("#3a2408"), stroke=3))
    c.drawCircle(0, -286, 11, rad((-3, -290), 13, [hexc("#fff2b0"), hexc("#d8a22a"), hexc("#8a5a10")]))
    # stubby arm + brass lantern (right side)
    if lantern > 0:
        sw_ = 18 * math.sin(T * 3 + seed) + wave * 40 * math.sin(T * 14)
        hx, hy = 64, -120
        lx, ly = hx + 46 * math.cos(math.radians(-30 + sw_)), hy + 46 * math.sin(math.radians(-30 + sw_))
        c.drawLine(hx - 6, hy, lx, ly, P(line, stroke=24)); c.drawLine(hx - 6, hy, lx, ly, P(base, stroke=14))
        c.drawCircle(lx, ly + 34, 46 * lantern, P(alpha(hexc("#ffcf5a"), .35 * lantern), blur=18))
        c.drawLine(lx, ly, lx, ly + 12, P(hexc("#3a2408"), stroke=4))
        body_l = skia.Rect.MakeLTRB(lx - 15, ly + 12, lx + 15, ly + 52)
        c.drawRoundRect(body_l, 6, 6, rad((lx, ly + 32), 26, [hexc("#fff6c0"), hexc("#ffc23a")]))
        c.drawRoundRect(body_l, 6, 6, P(hexc("#7a4a0a"), stroke=4))
        c.drawRect(skia.Rect.MakeLTRB(lx - 19, ly + 6, lx + 19, ly + 14), P(hexc("#c08a22")))
    c.restore()


def ep13_crumb(c, x, y, s, T, rot=0.0, look=(0, 0), fear=0.0, happy=0.0, seed=0, shadow=True):
    """EP13 crumb passenger: a golden bread crumb with crust patches, pores and a face. rot in degrees (it rolls)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    if shadow: contact_shadow(c, 0, 62, 110, 24, .3)
    c.save(); c.rotate(rot)
    body = blob(0, 0, 64, 56, n=9, wob=.16, t=0.0, seed=seed + 3)
    shaded(c, body, hexc("#f2b25a"), light=(-.4, -.6), rim=hexc("#fff0c0"), rim_w=8, outline=hexc("#4a2408"), ow=6)
    c.save(); c.clipPath(body, doAntiAlias=True)
    r = rng(seed + 7)
    for i in range(5):  # crust patches
        a0 = r.uniform(0, 2 * math.pi); c.drawOval(skia.Rect.MakeXYWH(58 * math.cos(a0) - 30, 52 * math.sin(a0) - 18, 60, 36),
                                                  P(alpha(hexc("#a8561a"), .75), blur=4))
    for i in range(9):  # pores
        px, py = r.uniform(-40, 40), r.uniform(-34, 34)
        c.drawOval(skia.Rect.MakeXYWH(px, py, r.uniform(5, 10), r.uniform(4, 7)), P(alpha(hexc("#c4761e"), .7)))
    c.restore(); c.restore()
    # face stays upright (reads better while rolling)
    for k in (-1, 1): eye(c, k * 19, -8, 13 + 3 * fear, T, look=look, blink_seed=seed + 2 * k, iris=hexc("#4a2a10"))
    if fear > .4:
        c.drawOval(skia.Rect.MakeXYWH(-8, 14, 16, 12 + 8 * fear), P(hexc("#4a1408")))
        for k in (-1, 1): c.drawLine(k * 19 - 9, -30 - 6 * fear, k * 19 + 9, -30 - 6 * fear + k * 5, P(hexc("#4a2408"), stroke=4))
    elif happy > .3:
        m = skia.Path(); m.moveTo(-14, 14); m.cubicTo(-10, 32, 10, 32, 14, 14); m.close(); c.drawPath(m, P(hexc("#4a1408")))
    else:
        c.drawPath(smooth_path([(-10, 16), (0, 22), (10, 16)], closed=False), P(hexc("#4a2408"), stroke=4))
    for k in (-1, 1): c.drawOval(skia.Rect.MakeXYWH(k * 34 - 9, 8, 18, 9), P(alpha(hexc("#ff6a4a"), .4), blur=3))
    c.restore()

# ------------------------------------------------------------------ EP14 black swallower + snake mackerel prey
EP14_BODY = hexc("#141a36"); EP14_DARK = hexc("#05060f"); EP14_CYAN = hexc("#5ff6ff"); EP14_VIO = hexc("#9a6bff")
EP14_OUT = hexc("#2c2f6e")

def _ep14_ribbon(pts, widths):
    """Closed path around a polyline spine with per-point half-widths."""
    n = len(pts); L, R = [], []
    for i in range(n):
        a = pts[max(0, i - 1)]; b = pts[min(n - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; m = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / m, dx / m; w = widths[i]
        L.append((pts[i][0] + nx * w, pts[i][1] + ny * w)); R.append((pts[i][0] - nx * w, pts[i][1] - ny * w))
    return smooth_path(L + R[::-1], closed=True, tension=0.4)

def _ep14_resample(pts, n):
    d = [0.0]
    for i in range(1, len(pts)): d.append(d[-1] + math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]))
    tot = d[-1] or 1.0; out = []; j = 0
    for k in range(n):
        tgt = tot * k / (n - 1)
        while j < len(d) - 2 and d[j + 1] < tgt: j += 1
        u = (tgt - d[j]) / ((d[j + 1] - d[j]) or 1.0)
        out.append((lerp(pts[j][0], pts[j + 1][0], u), lerp(pts[j][1], pts[j + 1][1], u)))
    return out, tot

def ep14_mackerel(c, pts, w, T, a=1.0, xray=False, seed=0, look=(1, 0), dizzy=0.0):
    """Snake mackerel (long, thin, silver, big eye, fangs) drawn along a spine polyline pts[0]=HEAD .. pts[-1]=TAIL. w = max half-width."""
    sp, tot = _ep14_resample(pts, 48)
    n = len(sp); ws = []
    for i in range(n):
        u = i / (n - 1)
        ws.append(w * (0.55 + 0.45 * math.sin(math.pi * min(.5, u * 3.4 + .1))) if u < .15 else w * (1 - .75 * ((u - .15) / .85) ** 1.4))
    body = _ep14_ribbon(sp, ws)
    with layer_alpha(c, a):
        tx, ty = sp[-1]; px, py = sp[-3]; ang = math.atan2(ty - py, tx - px)
        tail = skia.Path(); tl = w * 1.5
        tail.moveTo(tx, ty)
        for da, r in ((.55, tl), (0, tl * .55), (-.55, tl)):
            tail.lineTo(tx + math.cos(ang + da) * r, ty + math.sin(ang + da) * r)
        tail.close()
        if xray:
            gl = hexc("#c9f7ff")
            c.drawPath(tail, P(alpha(gl, .35))); c.drawPath(body, P(alpha(gl, .28)))
            c.drawPath(body, P(alpha(gl, .9), stroke=4)); c.drawPath(tail, P(alpha(gl, .9), stroke=3))
            c.drawPath(smooth_path(sp[2:-1], closed=False), P(alpha(skia.ColorWHITE, .85), stroke=3))
            for i in range(4, n - 3, 3):
                (x0, y0), (x1, y1) = sp[i - 1], sp[i + 1]; m = math.hypot(x1 - x0, y1 - y0) or 1
                nx, ny = -(y1 - y0) / m, (x1 - x0) / m; ww = ws[i] * .8
                c.drawLine(sp[i][0] - nx * ww, sp[i][1] - ny * ww, sp[i][0] + nx * ww, sp[i][1] + ny * ww, P(alpha(skia.ColorWHITE, .55), stroke=2))
        else:
            c.drawPath(tail, P(hexc("#5d7088"))); c.drawPath(tail, P(EP14_OUT, stroke=3))
            hx, hy = sp[0]
            c.drawPath(body, lin((hx, hy - w), (hx, hy + w), [hexc("#3a4f6e"), hexc("#b9cde0"), hexc("#eef6ff")], [0, .5, 1]))
            c.save(); c.clipPath(body, doAntiAlias=True)
            c.drawPath(smooth_path(sp[1:], closed=False), P(alpha(hexc("#1c2c4a"), .55), stroke=w * .5, blur=3))   # dark back stripe
            sh = (T * .6 + seed * .3) % 1
            i0 = int(sh * (n - 6)); c.drawPath(smooth_path(sp[i0:i0 + 6], closed=False), P(alpha(skia.ColorWHITE, .5), stroke=w * .4, blur=6))
            c.restore()
            c.drawPath(body, P(EP14_OUT, stroke=4))
            # dorsal fin line
            c.drawPath(smooth_path([(sp[i][0], sp[i][1]) for i in range(10, 40, 3)], closed=False), P(alpha(hexc("#7fa0c0"), .6), stroke=3))
        # head: big eye + jaw + fangs
        hx, hy = sp[0]; bx, by = sp[2]; ang = math.atan2(hy - by, hx - bx)
        ca, sa = math.cos(ang), math.sin(ang)
        def L2W(u, v): return (hx + ca * u - sa * v, hy + sa * u + ca * v)
        jaw = skia.Path(); p0 = L2W(-w * 1.6, w * .2); jaw.moveTo(*p0); jaw.lineTo(*L2W(w * .6, w * .35))
        c.drawPath(jaw, P(hexc("#16203a") if not xray else alpha(skia.ColorWHITE, .8), stroke=3))
        for k in range(3):
            fx, fy = L2W(w * (.2 - k * .5), w * .3)
            fang = skia.Path(); fang.moveTo(fx - 3, fy); fang.lineTo(fx + 3, fy); fang.lineTo(*L2W(w * (.2 - k * .5), w * .62)); fang.close()
            c.drawPath(fang, P(skia.ColorWHITE))
        ex, ey = L2W(-w * .95, -w * .25)
        if xray:
            c.drawCircle(ex, ey, w * .55, P(alpha(skia.ColorWHITE, .9), stroke=3))
        elif dizzy > 0:
            c.drawCircle(ex, ey, w * .6, P(hexc("#f4f8ff"))); c.drawCircle(ex, ey, w * .6, P(EP14_OUT, stroke=3))
            sp2 = skia.Path()
            for k in range(30):
                r = w * .5 * k / 30; an = k * .55 + T * 6
                (sp2.moveTo if k == 0 else sp2.lineTo)(ex + r * math.cos(an), ey + r * math.sin(an))
            c.drawPath(sp2, P(hexc("#1c2a38"), stroke=3))
        else:
            eye(c, ex, ey, w * .6, T, look=look, blink_seed=seed + 7, iris=hexc("#3a6a9a"))


def ep14_swallower(c, x, y, s, T, rot=0.0, jaw=0.0, belly=0.0, teeth_fold=0.0, look=(1, 0), squint=0.0, swim=1.0,
                   xray=False, glow=1.0, meal=None, seed=0, blush=1.0, mood="sly", fin=None, skin=0.0):
    """Black swallower, side view facing +x. Origin = middle of the body. Body ~560*s long (snout to tail fin).
    jaw 0..1 (hinged jaws swing wide), belly 0..1 (see-through balloon stomach), teeth_fold 0..1 (teeth tip back),
    meal(c, sac_cx, sac_cy, R) draws inside the sac in LOCAL coords (clipped), xray = GULP-CAM outlines."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    ph = T * 5.5 + seed
    def bend(u): return math.sin(ph - u * 3.0) * swim * 14 * (0.15 + u * u)       # u=0 snout, u=1 tail root
    # spine x from +230 (snout) to -300 (tail root)
    top, bot = [], []
    N = 14
    for i in range(N + 1):
        u = i / N; xx = 230 - 530 * u
        h = 74 * (1 - u) ** 0.9 + 14
        if u < .12: h *= .55 + .45 * (u / .12) ** .6
        top.append((xx, bend(u) - h * .95)); bot.append((xx, bend(u) + h * .8 + (24 * (1 - abs(u - .35) / .35) if abs(u - .35) < .35 else 0) * (1 - belly)))
    body = smooth_path(top + bot[::-1], closed=True, tension=0.45)
    tx, ty = -300, bend(1.0)
    tail = smooth_path([(tx + 8, ty - 10), (tx - 70, ty - 62 + bend(1.2)), (tx - 48, ty + bend(1.1)), (tx - 70, ty + 62 + bend(1.2)), (tx + 8, ty + 10)], closed=True, tension=.3)
    fd = fin or {}
    # fins (behind body)
    d1 = smooth_path([(40, bend(.36) - 60), (0, bend(.43) - 98 - 6 * math.sin(ph)), (-90, bend(.6) - 70), (-110, bend(.64) - 45)], closed=False)
    d2 = smooth_path([(-120, bend(.66) - 42), (-170, bend(.75) - 80 - 6 * math.sin(ph + 1)), (-260, bend(.92) - 38), (-280, bend(.96) - 22)], closed=False)
    an = smooth_path([(-120, bend(.66) + 36), (-180, bend(.77) + 74 + 6 * math.sin(ph + 2)), (-262, bend(.93) + 34), (-282, bend(.97) + 20)], closed=False)
    finc = alpha(EP14_VIO, .55 if not xray else .25)
    for fp in (d1, d2, an):
        q = skia.Path(fp); q.close(); c.drawPath(q, P(finc)); c.drawPath(fp, P(alpha(EP14_CYAN, .6 * glow), stroke=4))
        for k in range(5):
            pass
    # --- balloon stomach (hangs under the belly, behind the body outline)
    sac_cx, sac_cy, R = 0, 0, 0
    if belly > 0.02:
        R = lerp(40, 250, belly); sac_cx = lerp(20, -40, belly); sac_cy = bend(.4) + 30 + R * .78
        sac = skia.Path(); sac.addOval(skia.Rect.MakeXYWH(sac_cx - R * 1.18, sac_cy - R, R * 2.36, R * 2))
        neck = smooth_path([(120 if skin else 90, bend(.27) + 30), (sac_cx + R * .9, sac_cy - R * .5), (sac_cx - R * .9, sac_cy - R * .5), (-150 if skin else -120, bend(.66) + 25)], closed=True, tension=.4)
        sac = skia.Op(sac, neck, skia.PathOp.kUnion_PathOp) or sac
        thin = clamp((belly - .4) / .6)
        c.drawOval(skia.Rect.MakeXYWH(sac_cx - R * 1.3, sac_cy - R * 1.1, R * 2.6, R * 2.2), P(alpha(EP14_CYAN, .22 * glow * belly), blur=40))
        c.drawPath(sac, rad((sac_cx - R * .4, sac_cy - R * .5), R * 1.6,
                            [alpha(hexc("#5a4bd8"), .55 - .25 * thin), alpha(hexc("#241a5a"), .75 - .35 * thin), alpha(hexc("#0c0a24"), .9 - .35 * thin)]))
        if meal is not None:
            c.save(); c.clipPath(sac, doAntiAlias=True); meal(c, sac_cx, sac_cy, R); c.restore()
        # veins / stretch lines + rim
        c.save(); c.clipPath(sac, doAntiAlias=True)
        for k in range(5):
            a0 = -2.4 + k * .45
            c.drawArc(skia.Rect.MakeXYWH(sac_cx - R * (.6 + .1 * k), sac_cy - R * (.5 + .08 * k), R * (1.2 + .2 * k), R * (1 + .16 * k)),
                      math.degrees(a0), 50, False, P(alpha(EP14_VIO, .35 * thin), stroke=3))
        c.restore()
        if skin > 0:   # one continuous body: same outline as the body, extra stretch lines (thumbnail v2)
            c.save(); c.clipPath(sac, doAntiAlias=True)
            for k in range(9):
                c.drawArc(skia.Rect.MakeXYWH(sac_cx - R * (.25 + .11 * k), sac_cy - R * (.2 + .09 * k), R * (.5 + .22 * k), R * (.4 + .18 * k)),
                          -150 + 6 * k, 70, False, P(alpha(EP14_CYAN, .38), stroke=4))
            c.restore()
            c.drawPath(sac, P(EP14_OUT, stroke=8)); c.drawPath(sac, P(alpha(EP14_CYAN, .9 * glow), stroke=4, blur=5))
        else:
            c.drawPath(sac, P(alpha(EP14_CYAN, .85 * glow), stroke=6))
        c.drawOval(skia.Rect.MakeXYWH(sac_cx - R * .75, sac_cy - R * .7, R * .55, R * .28), P(alpha(skia.ColorWHITE, .45), blur=8))
        c.drawCircle(sac_cx + R * .55, sac_cy + R * .35, R * .06, P(alpha(skia.ColorWHITE, .5), blur=3))
    # --- tail + body
    if xray:
        c.drawPath(tail, P(alpha(EP14_CYAN, .18))); c.drawPath(tail, P(alpha(EP14_CYAN, .9), stroke=5))
        c.drawPath(body, P(alpha(hexc("#1a2a6a"), .35))); c.drawPath(body, P(alpha(EP14_CYAN, .95), stroke=6))
        c.drawPath(smooth_path([(150, bend(.15)), (0, bend(.43)), (-290, bend(.98))], closed=False), P(alpha(skia.ColorWHITE, .8), stroke=4))
        for k in range(12):
            u = .3 + k * .055; xx = 230 - 530 * u
            c.drawLine(xx + 8, bend(u) - 40 * (1 - u) - 12, xx - 8, bend(u) + 34 * (1 - u) + 10, P(alpha(skia.ColorWHITE, .5), stroke=2.5))
    else:
        c.drawPath(tail, lin((tx, ty - 60), (tx - 70, ty + 60), [hexc("#2a2c66"), EP14_DARK]))
        c.drawPath(tail, P(EP14_OUT, stroke=5))
        shaded(c, body, EP14_BODY, light=(.35, -.7), rim=alpha(EP14_CYAN, .9 * glow), rim_w=9, gloss=False)
        c.save(); c.clipPath(body, doAntiAlias=True)
        c.drawPath(smooth_path([(200, bend(.06) - 30), (0, bend(.43) - 55), (-290, bend(.98) - 10)], closed=False),
                   P(alpha(EP14_VIO, .35), stroke=26, blur=14))                                 # violet sheen
        for k in range(26):                                                                       # tiny glints (skin)
            gx = 200 - (k * 97 % 480); gy = bend((230 - gx) / 530) + ((k * 53) % 90 - 45)
            c.drawCircle(gx, gy, 2.2, P(alpha(EP14_CYAN, .25 + .2 * math.sin(T * 2 + k))))
        c.drawOval(skia.Rect.MakeXYWH(60, bend(.3) - 62, 110, 22), P(alpha(skia.ColorWHITE, .28), blur=6))   # gloss
        c.restore()
        c.drawPath(body, P(EP14_OUT, stroke=6))
        c.drawPath(body, P(alpha(EP14_CYAN, .35 * glow), stroke=3, blur=6))
        # gill arc + pectoral fin
        c.drawArc(skia.Rect.MakeXYWH(62, bend(.25) - 46, 60, 92), 100, 160, False, P(alpha(EP14_CYAN, .45), stroke=4))
        pf = smooth_path([(70, bend(.3) + 10), (20, bend(.36) + 40 + 10 * math.sin(ph * 1.3)), (5, bend(.38) + 18)], closed=True)
        c.drawPath(pf, P(alpha(EP14_VIO, .7))); c.drawPath(pf, P(alpha(EP14_CYAN, .7), stroke=3))
    # --- jaws (hinge behind the eye; lower jaw juts past the upper)
    hx, hy = 112, bend(.22) + 18
    up_a = -32 * ease_out(jaw); lo_a = 58 * ease_out(jaw)
    mouth_in = skia.Path(); mouth_in.moveTo(hx, hy)
    ua, la = math.radians(up_a - 4), math.radians(lo_a + 4)
    mouth_in.lineTo(hx + 135 * math.cos(ua), hy + 135 * math.sin(ua)); mouth_in.lineTo(hx + 150 * math.cos(la), hy + 150 * math.sin(la)); mouth_in.close()
    if jaw > .03:
        c.drawPath(mouth_in, rad((hx + 20, hy), 150, [hexc("#3a0f2e"), hexc("#12040e")]))
    def teeth(c, L0, n, down):
        for k in range(n):
            u = .2 + .8 * k / (n - 1); tx0 = L0 * u
            big = k >= n - 3; hh = (22 if big else 12) * (1.25 if big else 1)
            fold = math.radians(-70 * teeth_fold * (1 if down else -1))
            dx, dy = math.sin(fold) * hh, math.cos(fold) * hh * (1 if down else -1)
            th = skia.Path(); th.moveTo(tx0 - 5, 0); th.lineTo(tx0 + 5, 0); th.lineTo(tx0 + dx, dy); th.close()
            c.drawPath(th, P(hexc("#f4fbff") if not xray else alpha(skia.ColorWHITE, .9)))
            c.drawPath(th, P(alpha(EP14_OUT, .8), stroke=1.5))
    # lower jaw
    c.save(); c.translate(hx, hy); c.rotate(lo_a)
    lj = smooth_path([(-10, -6), (60, -8), (148, -10), (152, 6), (120, 26), (30, 30), (-14, 16)], closed=True, tension=.35)
    if xray: c.drawPath(lj, P(alpha(EP14_CYAN, .2))); c.drawPath(lj, P(alpha(EP14_CYAN, .95), stroke=5))
    else: shaded(c, lj, EP14_BODY, light=(.3, -.8), rim=alpha(EP14_CYAN, .8 * glow), rim_w=6, gloss=False); c.drawPath(lj, P(EP14_OUT, stroke=5))
    teeth(c, 146, 7, False); c.restore()
    # upper jaw / snout
    c.save(); c.translate(hx, hy); c.rotate(up_a)
    uj = smooth_path([(-30, -40), (40, -44), (120, -26), (132, -6), (116, 6), (20, 8), (-20, 4)], closed=True, tension=.35)
    if xray: c.drawPath(uj, P(alpha(EP14_CYAN, .2))); c.drawPath(uj, P(alpha(EP14_CYAN, .95), stroke=5))
    else: shaded(c, uj, EP14_BODY, light=(.3, -.8), rim=alpha(EP14_CYAN, .8 * glow), rim_w=6, gloss=False); c.drawPath(uj, P(EP14_OUT, stroke=5))
    teeth(c, 126, 6, True)
    # eye rides on the upper head
    ex, ey = 62, -42
    if xray:
        c.drawCircle(ex, ey, 26, P(alpha(skia.ColorWHITE, .9), stroke=4)); c.drawCircle(ex + 6 * look[0], ey + 4 * look[1], 9, P(alpha(skia.ColorWHITE, .9)))
    else:
        c.drawCircle(ex, ey, 38, P(alpha(EP14_CYAN, .35 * glow), blur=12))
        eye(c, ex, ey, 30, T, look=look, blink_seed=seed + 2, lid=squint, iris=hexc("#2fb7d6"))
        # brow (mood)
        bro = {"sly": -8, "shock": -22, "worried": 10, "happy": -14}.get(mood, -8)
        c.drawLine(ex - 30, ey - 40 + (bro if mood == "worried" else 0), ex + 28, ey - 40 - (0 if mood == "worried" else -bro * .4) - 6,
                   P(alpha(EP14_CYAN, .8), stroke=6))
        if blush > 0: c.drawOval(skia.Rect.MakeXYWH(ex + 6, ey + 26, 44, 16), P(alpha(hexc("#c46bff"), .45 * blush), blur=6))
    c.restore()
    c.restore()
    return sac_cx, sac_cy, R


def ep14_coil_meal(k, R, cx, cy, turns=1.8, w=None, entry=None):
    """Spine points for a prey coiled in the sac: from the entry (throat) spiralling inward; returns (pts HEAD->TAIL order reversed later)."""
    pts = []
    if entry: pts.append(entry)
    n = 90
    for i in range(n):
        u = i / (n - 1); r = R * (.78 - .5 * u); a = -math.pi * .55 + u * turns * 2 * math.pi
        pts.append((cx + r * 1.15 * math.cos(a), cy + r * .95 * math.sin(a)))
    sp, tot = _ep14_resample(pts, 120)
    m = max(2, int(len(sp) * clamp(k)))
    return sp[:m]

# ------------------------------------------------------------------ EP15 flamingo (adult + chick + brine shrimp)
EP15_PINK = hexc("#ff86b0"); EP15_DEEP = hexc("#ff4f86"); EP15_GREY = hexc("#b9b2ba"); EP15_WHITE = hexc("#f7f1ef")
EP15_OUT = hexc("#5a2a40")

def _ep15_bez(p0, p1, p2, p3, n=24):
    pts = []
    for i in range(n + 1):
        u = i / n; a, b, cc, d = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
        pts.append((a * p0[0] + b * p1[0] + cc * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + cc * p2[1] + d * p3[1]))
    return pts

def ep15_flamingo_head_pose(head_down, sweep=0.0, T=0.0):
    """Local head (x, y, rot deg) for a head_down 0 (S-neck up) .. 1 (upside down in the water, bill tip pointing back at the feet)."""
    k = ease_io(head_down)
    hx = lerp(70, 300, k); hy = lerp(-470, 455, k) - 60 * math.sin(math.pi * k)
    rot = lerp(0, 180, k) + sweep * 9 * math.sin(T * 2 * math.pi * 1.25)
    return hx, hy, rot

def ep15_flamingo(c, x, y, s, T, pink=1.0, base=None, head_down=0.0, head=None, look=(1, 0), lid=0.0, tuck=0.0, sweep=0.0,
                  seed=0, facing=1, beak_open=0.0, wide=0.0, bob=1.0, legs=True, leg_spread=0.0):
    """EP15 flamingo, side view facing right (facing=-1 mirrors). x,y = body centre, s = scale (1.0 ~ 1000 px tall standing).
    pink 0..1 fills colour feather by feather over base (grey juvenile or white faded parent). head_down 0..1 dips the head upside
    down into the water (feeding); head=(hx, hy, rot) overrides. Returns world coords of the bill tip and the head centre."""
    base = base if base is not None else EP15_GREY
    col = mixc(base, EP15_PINK, clamp(pink)); deep = mixc(shade(base, -.06), EP15_DEEP, clamp(pink))
    legc = mixc(hexc("#8d8790"), hexc("#ff7aa4"), clamp(pink * 1.2))
    hx, hy, hr = head if head is not None else ep15_flamingo_head_pose(head_down, sweep, T)
    by = bob * 6 * math.sin(T * 2 * math.pi * .6 + seed)
    c.save(); c.translate(x, y); c.scale(s * facing, s)
    # ---- legs (behind body): long, backward 'knee' (the ankle) half way down
    if legs:
        contact_shadow(c, 10, 540, 260, 34, .25)
        for k, (dx, tk) in enumerate(((-30 - 40 * leg_spread, 0.0), (25 + 40 * leg_spread, tuck))):
            lc = shade(legc, -.12) if k == 0 else legc
            if tk < .5:
                pts = [(dx, 60 + by), (dx + 6, 300), (dx - 4, 525)]
            else:
                pts = [(dx, 60 + by), (dx + 70, 230), (dx - 10, 250)]
            if 0 < tk < 1:
                a = [(dx, 60 + by), (dx + 6, 300), (dx - 4, 525)]; b = [(dx, 60 + by), (dx + 70, 230), (dx - 10, 250)]
                pts = [(lerp(p[0], q[0], ease_io(tk)), lerp(p[1], q[1], ease_io(tk))) for p, q in zip(a, b)]
            c.drawPath(smooth_path(pts, closed=False, tension=.1), P(EP15_OUT, stroke=24))
            c.drawPath(smooth_path(pts, closed=False, tension=.1), P(lc, stroke=15))
            c.drawCircle(pts[1][0], pts[1][1], 13, P(lc)); c.drawCircle(pts[1][0], pts[1][1], 13, P(EP15_OUT, stroke=4))
            if tk < .5:
                fx, fy = pts[2]; ft = skia.Path(); ft.moveTo(fx - 14, fy - 6); ft.lineTo(fx + 58, fy + 4); ft.lineTo(fx + 40, fy + 14); ft.lineTo(fx - 18, fy + 10); ft.close()
                c.drawPath(ft, P(lc)); c.drawPath(ft, P(EP15_OUT, stroke=5))
    # ---- tail + dark flight feathers (barely visible at rest)
    tail = skia.Path(); tail.moveTo(-120, -30 + by); tail.lineTo(-235, 5 + by); tail.lineTo(-215, 28 + by); tail.lineTo(-120, 40 + by); tail.close()
    c.drawPath(tail, P(hexc("#211a22"))); c.drawPath(tail, P(EP15_OUT, stroke=6))
    # ---- body
    body = blob(0, by, 165, 95, n=14, wob=.02, t=T, seed=seed + 3, rot=-.12)
    contact = None
    shaded(c, body, col, rim=alpha(hexc("#fff3e8"), .9), rim_w=12, outline=EP15_OUT, ow=7)
    # feather scallops, each turns pink at its own threshold (feather by feather)
    r = rng(seed + 151)
    c.save(); c.clipPath(body, doAntiAlias=True)
    for row in range(5):
        for j in range(9):
            fx = -150 + j * 38 + (row % 2) * 19; fy = -70 + row * 34 + by
            th = r.random() * .85
            fk = clamp((pink - th) / .12)
            fc = mixc(base, EP15_PINK if row < 3 else deep, fk)
            p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(fx - 22, fy - 22, 44, 44), 0, 180)
            c.drawPath(p, P(shade(fc, -.05))); c.drawPath(p, P(alpha(shade(fc, -.35), .55), stroke=3))
    c.restore()
    # wing coverts: a deeper pink oval with a row of feathers
    wing = blob(10, -10 + by, 115, 58, n=12, wob=.0, rot=-.2)
    c.save(); c.clipPath(body, doAntiAlias=True)
    shaded(c, wing, deep, gloss=False, outline=None)
    for j in range(6):
        fx = -75 + j * 34; fy = 22 - j * 6 + by
        th = r.random() * .85; fk = clamp((pink - th) / .12)
        fc = mixc(shade(base, -.08), EP15_DEEP, fk)
        p = skia.Path(); p.moveTo(fx - 18, fy - 20); p.quadTo(fx + 4, fy + 34, fx + 22, fy - 12); p.close()
        c.drawPath(p, P(fc)); c.drawPath(p, P(alpha(EP15_OUT, .45), stroke=3))
    c.restore()
    c.drawPath(body, P(EP15_OUT, stroke=7))
    # ---- neck (cubic S from shoulder to head)
    k = ease_io(clamp(head_down)) if head is None else clamp((hy + 470) / 925)
    B0 = (120, -45 + by)
    C1 = (lerp(30, 330, k), lerp(-210, -150, k)); C2 = (hx + lerp(150, 90, k), hy + lerp(170, -260, k))
    nk = _ep15_bez(B0, C1, C2, (hx, hy))
    npath = smooth_path(nk, closed=False, tension=.3)
    c.drawPath(npath, P(EP15_OUT, stroke=50)); c.drawPath(npath, P(col, stroke=38))
    c.drawPath(npath, P(alpha(hexc("#fff3e8"), .45), stroke=8, blur=3))
    c.drawPath(npath, P(alpha(shade(col, -.3), .35), stroke=10, blur=4)) if False else None
    # ---- head
    c.save(); c.translate(hx, hy); c.rotate(hr)
    jaw = beak_open * 10
    lower = skia.Path(); lower.moveTo(18, 6); lower.lineTo(70, 20); lower.quadTo(98, 30, 108, 56); lower.lineTo(96, 66); lower.quadTo(80, 40, 30, 30); lower.close()
    c.save(); c.translate(20, 8); c.rotate(jaw); c.translate(-20, -8)
    c.drawPath(lower, P(hexc("#efd2d6"))); c.save(); c.clipPath(lower, doAntiAlias=True)
    c.drawRect(skia.Rect.MakeLTRB(84, -40, 140, 90), P(hexc("#1e1a20"))); c.restore(); c.drawPath(lower, P(EP15_OUT, stroke=5))
    c.restore()
    upper = skia.Path(); upper.moveTo(14, -26); upper.lineTo(70, -24); upper.quadTo(108, -14, 118, 22); upper.quadTo(122, 48, 110, 62)
    upper.quadTo(100, 34, 74, 14); upper.lineTo(18, 10); upper.close()
    c.drawPath(upper, lin((0, -26), (0, 14), [hexc("#fff0ef"), hexc("#f2c9d0")])); c.save(); c.clipPath(upper, doAntiAlias=True)
    c.drawRect(skia.Rect.MakeLTRB(88, -40, 140, 90), P(hexc("#211c24"))); c.drawRect(skia.Rect.MakeLTRB(80, -40, 88, 90), P(hexc("#7a5a66")))
    c.restore(); c.drawPath(upper, P(EP15_OUT, stroke=5))
    hp = skia.Path.Circle(0, 0, 44)
    shaded(c, hp, col, rim=alpha(hexc("#fff3e8"), .9), rim_w=8, outline=EP15_OUT, ow=6)
    c.drawOval(skia.Rect.MakeXYWH(-30, 8, 26, 14), P(alpha(hexc("#ff5d8f"), .35 + .3 * pink), blur=5))   # blush
    er = 15 * (1 + .45 * wide)
    lk = (look[0] * facing * (1 if abs(hr) < 90 else -1), look[1])
    eye(c, 4, -12, er, T, look=lk, blink_seed=seed + 2, lid=lid, iris=hexc("#f0c020"))
    c.restore()
    c.restore()
    # world coords of the bill tip and head centre
    def wpt(px, py):
        a = math.radians(hr); qx = hx + px * math.cos(a) - py * math.sin(a); qy = hy + px * math.sin(a) + py * math.cos(a)
        return x + qx * s * facing, y + qy * s
    return dict(tip=wpt(112, 60), head=wpt(0, 0))

def ep15_chick(c, x, y, s, T, look=(1, 0), lid=0.0, seed=0, facing=1, beak_open=0.0, wide=0.0, hop=0.0, crop=0.0, milk=0.0):
    """EP15 fluffy grey flamingo chick (straight dark bill, stubby legs). x,y = body centre; s=1 ~ 420 px tall.
    crop 0..1 swells the throat pouch (filling with red crop milk); milk 0..1 shows red milk splashes on the fluff."""
    hy = -abs(math.sin(T * 2 * math.pi * 1.6)) * 18 * hop
    c.save(); c.translate(x, y + hy); c.scale(s * facing, s)
    contact_shadow(c, 0, 205 - hy / s, 230, 30, .3)
    for dx in (-30, 32):
        c.drawPath(smooth_path([(dx, 80), (dx + 2, 150), (dx, 196)], closed=False), P(EP15_OUT, stroke=30))
        c.drawPath(smooth_path([(dx, 80), (dx + 2, 150), (dx, 196)], closed=False), P(hexc("#6a6470"), stroke=20))
        ft = skia.Path(); ft.moveTo(dx - 16, 192); ft.lineTo(dx + 40, 198); ft.lineTo(dx + 30, 210); ft.lineTo(dx - 18, 208); ft.close()
        c.drawPath(ft, P(hexc("#6a6470"))); c.drawPath(ft, P(EP15_OUT, stroke=4))
    grey = hexc("#a9a3ab")
    body = blob(0, 10, 125, 108, n=16, wob=.03, t=T, seed=seed + 7)
    # fluff fringe
    r = rng(seed + 9)
    for i in range(34):
        a = 2 * math.pi * i / 34; rr = 1 + .05 * math.sin(T * 3 + i)
        c.drawCircle(math.cos(a) * 122 * rr, 10 + math.sin(a) * 104 * rr, 20 + 6 * r.random(), P(shade(grey, -.1 + .2 * r.random())))
    shaded(c, body, grey, rim=alpha(hexc("#f4ecf6"), .9), rim_w=12, outline=None)
    for i in range(26):
        a = 2 * math.pi * i / 26
        c.drawPath(smooth_path([(math.cos(a) * 112, 10 + math.sin(a) * 96), (math.cos(a + .08) * 138, 10 + math.sin(a + .08) * 120)], closed=False),
                   P(alpha(hexc("#e8e2ea"), .55), stroke=4))
    # head
    hx, hyy = 52, -118
    if crop > 0:
        cp = skia.Path.Oval(skia.Rect.MakeXYWH(hx + 6, hyy + 40, 70 * (.6 + .4 * crop), 64 * (.5 + .5 * crop)))
        c.drawPath(cp, P(mixc(grey, hexc("#e8506a"), .55 * crop))); c.drawPath(cp, P(alpha(EP15_OUT, .6), stroke=4))
    jaw = beak_open * 14
    c.save(); c.translate(hx + 55, hyy + 10); c.rotate(jaw)
    lo = skia.Path(); lo.moveTo(0, 0); lo.lineTo(62, 4); lo.lineTo(58, 14); lo.lineTo(0, 14); lo.close()
    c.drawPath(lo, P(hexc("#3a3440"))); c.drawPath(lo, P(EP15_OUT, stroke=4)); c.restore()
    up = skia.Path(); up.moveTo(hx + 52, hyy - 6); up.lineTo(hx + 122, hyy + 4); up.lineTo(hx + 118, hyy + 13); up.lineTo(hx + 52, hyy + 12); up.close()
    c.drawPath(up, P(hexc("#4a4450"))); c.drawPath(up, P(EP15_OUT, stroke=4))
    for i in range(18):
        a = 2 * math.pi * i / 18
        c.drawCircle(hx + math.cos(a) * 70, hyy + math.sin(a) * 66, 15 + 4 * math.sin(i * 1.7), P(shade(grey, .05 - .12 * (i % 2))))
    hp = skia.Path.Oval(skia.Rect.MakeXYWH(hx - 74, hyy - 70, 148, 138))
    shaded(c, hp, shade(grey, .06), rim=alpha(hexc("#f4ecf6"), .9), rim_w=9, outline=None)
    c.drawOval(skia.Rect.MakeXYWH(hx - 6, hyy + 12, 34, 18), P(alpha(hexc("#ff8fb0"), .45), blur=6))
    eye(c, hx + 6, hyy - 14, 24 * (1 + .4 * wide), T, look=(look[0] * facing, look[1]), blink_seed=seed + 5, lid=lid, iris=hexc("#3a2a2a"))
    if milk > 0:
        for i in range(7):
            mx, my = hx + 20 + 60 * r.random() - 30, hyy + 40 + 140 * r.random()
            c.drawCircle(mx, my, (6 + 10 * r.random()) * milk, P(alpha(hexc("#e0283c"), .9)))
    c.restore()

def ep15_shrimp(c, x, y, L, T, rot=0.0, seed=0, glow=0.0, col=None):
    """EP15 brine shrimp: curved segmented body, feathery legs that beat, tail fork. L = length in px. glow 0..1 = pigment glow."""
    col = col or hexc("#ff8a5a")
    c.save(); c.translate(x, y); c.rotate(rot + 6 * math.sin(T * 5 + seed)); sc = L / 200; c.scale(sc, sc)
    if glow > 0: c.drawCircle(0, 0, 150, P(alpha(hexc("#ffb36a"), .35 * glow), blur=40))
    segs = 10; pts = []
    for i in range(segs + 1):
        u = i / segs; a = -.6 + u * 1.2 + .15 * math.sin(T * 6 + seed + u * 3)
        pts.append((-100 + 200 * u, 30 * math.sin(a * 2)))
    for i in range(segs):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]; w = 34 - 2.2 * abs(i - 3)
        c.drawCircle(x0, y0, w / 2 + 4, P(EP15_OUT)); c.drawCircle(x0, y0, w / 2, P(shade(col, .1 - .03 * i)))
        if 1 <= i <= 7:
            lb = 26 * math.sin(T * 14 + i * .9 + seed)
            c.drawLine(x0, y0 + w / 2, x0 - 10 + lb * .3, y0 + w / 2 + 34, P(alpha(shade(col, -.15), .9), stroke=4))
    tx, ty = pts[-1]
    for d in (-1, 1): c.drawLine(tx, ty, tx + 30, ty + d * 18, P(shade(col, -.2), stroke=6))
    hx, hy = pts[0]
    c.drawCircle(hx - 6, hy, 16, P(shade(col, .15))); c.drawCircle(hx - 6, hy, 16, P(EP15_OUT, stroke=4))
    for d in (-1, 1):
        c.drawLine(hx - 10, hy + d * 6, hx - 26, hy + d * 26, P(EP15_OUT, stroke=4)); c.drawCircle(hx - 26, hy + d * 26, 7, P(hexc("#1a1418")))
    c.drawCircle(hx - 2, hy - 10, 3, P(alpha(skia.ColorWHITE, .8)))
    c.restore()

def ep15_shrimp2(c, x, y, L, T, rot=0.0, seed=0, glow=0.0, col=None):
    """EP15 brine shrimp v2 (cartoon): plump C-curved body tapering to a forked tail, stalked eyes, leafy legs that ripple."""
    col = col or hexc("#ff8a5a")
    c.save(); c.translate(x, y); c.rotate(rot + 5 * math.sin(T * 4 + seed)); sc = L / 200; c.scale(sc, sc)
    if glow > 0: c.drawCircle(0, 0, 140, P(alpha(hexc("#ffb36a"), .45 * glow), blur=40))
    n = 9; pts = []
    for i in range(n + 1):
        u = i / n; a = math.pi * (.15 + .7 * u) + .08 * math.sin(T * 6 + seed + u * 4)
        pts.append((-math.cos(a) * 95, -math.sin(a) * 55 + 30))
    for i in range(1, 7):   # leafy legs under the body
        (x0, y0) = pts[i]; lb = 14 * math.sin(T * 12 + i * .8 + seed)
        lp = skia.Path(); lp.moveTo(x0 - 8, y0 + 8); lp.quadTo(x0 - 4 + lb, y0 + 40, x0 + 10 + lb, y0 + 34); lp.quadTo(x0 + 8, y0 + 18, x0 + 8, y0 + 8); lp.close()
        c.drawPath(lp, P(alpha(shade(col, .25), .85))); c.drawPath(lp, P(alpha(EP15_OUT, .6), stroke=2.5))
    for i in range(n, -1, -1):
        x0, y0 = pts[i]; w = lerp(46, 14, i / n)
        c.drawCircle(x0, y0, w / 2 + 4, P(EP15_OUT))
    for i in range(n, -1, -1):
        x0, y0 = pts[i]; w = lerp(46, 14, i / n)
        c.drawCircle(x0, y0, w / 2, rad((x0 - w * .2, y0 - w * .3), w, [shade(col, .3), col, shade(col, -.2)]))
        if i % 2 == 0: c.drawCircle(x0 - w * .15, y0 - w * .2, w * .12, P(alpha(skia.ColorWHITE, .5)))
    tx, ty = pts[-1]
    for d in (-1, 1):
        fp = skia.Path(); fp.moveTo(tx, ty); fp.quadTo(tx + 20, ty + d * 6, tx + 34, ty + d * 22); fp.quadTo(tx + 14, ty + d * 18, tx, ty); fp.close()
        c.drawPath(fp, P(shade(col, -.1))); c.drawPath(fp, P(EP15_OUT, stroke=3))
    hx, hy = pts[0]
    for d in (-1, 1):
        ex, ey = hx - 22, hy - 16 + d * 14
        c.drawLine(hx - 6, hy - 6, ex, ey, P(EP15_OUT, stroke=5)); c.drawCircle(ex, ey, 9, P(hexc("#1a1418"))); c.drawCircle(ex - 2, ey - 3, 3, P(skia.ColorWHITE))
    c.drawLine(hx - 10, hy + 6, hx - 40, hy + 26, P(alpha(EP15_OUT, .8), stroke=3))
    c.restore()

# ------------------------------------------------------------------ EP16 python (side body + X-ray), heart hero, rat meal
EP16_OUT = hexc("#1a1208")
EP16_SKIN = hexc("#d8a64a")
EP16_BLOTCH = hexc("#6a3c18")
EP16_HEART = hexc("#ff2a3c")

def ep16_heart_path(cx, cy, r):
    """Cartoon heart (rounded lobes) centred at (cx,cy), half-width r."""
    p = skia.Path(); p.moveTo(cx, cy + r * 1.0)
    p.cubicTo(cx - r * 1.35, cy + r * .1, cx - r * 1.1, cy - r * 1.05, cx - r * .45, cy - r * .9)
    p.cubicTo(cx - r * .15, cy - r * .85, cx, cy - r * .6, cx, cy - r * .45)
    p.cubicTo(cx, cy - r * .6, cx + r * .15, cy - r * .85, cx + r * .45, cy - r * .9)
    p.cubicTo(cx + r * 1.1, cy - r * 1.05, cx + r * 1.35, cy + r * .1, cx, cy + r * 1.0)
    p.close(); return p

def ep16_heart(c, x, y, r, T, beat=0.0, glow=0.0, face=True, look=(0, 0), mood=0.5, flex=0.0, seed=0, a=1.0, blink_seed=3):
    """Heart hero: glossy red heart with rim light, optional face and little flexing arms. beat 0..1 = squeeze pulse."""
    if a <= 0.01: return
    sq = 1 + .10 * beat
    with layer_alpha(c, a):
        if glow > 0:
            c.drawCircle(x, y, r * (1.7 + .3 * beat), P(alpha(hexc("#ff3050"), .45 * glow), blur=r * .5))
            c.drawCircle(x, y, r * 1.25, P(alpha(hexc("#ffd0d8"), .25 * glow), blur=r * .3))
        if flex > 0:   # little arms flexing (power-up pose)
            for sgn in (-1, 1):
                ax, ay = x + sgn * r * 1.0, y - r * .05
                ex, ey = ax + sgn * r * .45, ay - r * (.1 + .35 * flex)
                hx, hy = ex - sgn * r * .05, ey - r * .45 * flex
                c.drawPath(smooth_path([(ax, ay), (ex, ey), (hx, hy)], closed=False), P(EP16_OUT, stroke=r * .2))
                c.drawPath(smooth_path([(ax, ay), (ex, ey), (hx, hy)], closed=False), P(hexc("#e01c30"), stroke=r * .12))
                c.drawCircle(ex + sgn * r * .02, ey - r * .12, r * .13 * flex, P(hexc("#ff5466")))   # bicep
                c.drawCircle(hx, hy, r * .1, P(hexc("#e01c30"))); c.drawCircle(hx, hy, r * .1, P(EP16_OUT, stroke=r * .04))
        c.save(); c.translate(x, y); c.scale(sq * (1 - .03 * beat), sq * (1 + .02 * beat)); c.translate(-x, -y)
        h = ep16_heart_path(x, y, r)
        contact = skia.Path(h); c.drawPath(contact, P(alpha(skia.ColorBLACK, .35), blur=r * .12))
        shaded(c, h, EP16_HEART, light=(-.45, -.55), rim=hexc("#ffb0bc"), rim_w=r * .07, gloss=False, outline=EP16_OUT, ow=r * .07)
        # vessels on top (aorta stubs)
        for dx, hh in ((-.18, .5), (.12, .62)):
            vx = x + dx * r; c.drawRoundRect(skia.Rect.MakeLTRB(vx - r * .1, y - r * (.6 + hh), vx + r * .1, y - r * .5), r * .1, r * .1, P(hexc("#c41a2e")))
            c.drawRoundRect(skia.Rect.MakeLTRB(vx - r * .1, y - r * (.6 + hh), vx + r * .1, y - r * .5), r * .1, r * .1, P(EP16_OUT, stroke=r * .05))
        c.drawPath(ep16_heart_path(x, y, r), P(EP16_OUT, stroke=r * .07))
        c.drawOval(skia.Rect.MakeXYWH(x - r * .78, y - r * .72, r * .42, r * .22), P(alpha(skia.ColorWHITE, .55), blur=r * .04))
        if face:
            er = r * .2
            eye(c, x - r * .34, y - r * .05, er, T, look=look, blink_seed=blink_seed)
            eye(c, x + r * .34, y - r * .05, er, T, look=look, blink_seed=blink_seed)
            c.drawCircle(x - r * .62, y + r * .22, r * .12, P(alpha(hexc("#ff8aa0"), .7), blur=r * .05))
            c.drawCircle(x + r * .62, y + r * .22, r * .12, P(alpha(hexc("#ff8aa0"), .7), blur=r * .05))
            m = skia.Path(); mw = r * (.18 + .12 * mood)
            m.moveTo(x - mw, y + r * .28); m.quadTo(x, y + r * (.28 + .35 * mood), x + mw, y + r * .28)
            c.drawPath(m, P(EP16_OUT, stroke=r * .07))
        c.restore()

def ep16_rat(c, x, y, s, T, rot=0.0, look=(1, 0), seed=0, tail=1.0, a=1.0, xray=False):
    """Plain grey cartoon rat (the meal), side view facing +x. xray=True draws a pale skeleton silhouette."""
    if a <= 0.01: return
    with layer_alpha(c, a):
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
        body = blob(0, 0, 120, 70, n=14, wob=.03, t=T, seed=seed)
        head = smooth_path([(60, -50), (150, -30), (190, 6), (150, 36), (70, 40)], tension=.5)
        tl = smooth_path([(-110, 10), (-190, 40 + 10 * math.sin(T * 5 + seed)), (-260, 10 + 20 * math.sin(T * 4 + seed)), (-330, 30)], closed=False)
        if xray:
            gl = hexc("#c9f7ff")
            c.drawPath(body, P(alpha(gl, .18))); c.drawPath(head, P(alpha(gl, .18)))
            c.drawPath(body, P(alpha(gl, .7), stroke=5)); c.drawPath(head, P(alpha(gl, .7), stroke=5))
            c.drawPath(smooth_path([(-100, -10), (-30, -30), (60, -25), (150, 0)], closed=False), P(alpha(skia.ColorWHITE, .8), stroke=6))
            for i in range(6):
                rx = -70 + i * 22; c.drawLine(rx, -26, rx + 6, 30, P(alpha(skia.ColorWHITE, .5), stroke=4))
            c.drawCircle(150, 2, 22, P(alpha(skia.ColorWHITE, .5), stroke=4))
        else:
            if tail > 0: c.drawPath(tl, P(EP16_OUT, stroke=16)); c.drawPath(tl, P(hexc("#f0a0a8"), stroke=10))
            for fx in (-60, 50):
                c.drawOval(skia.Rect.MakeXYWH(fx - 20, 50, 46, 26), P(hexc("#f0a0a8"))); c.drawOval(skia.Rect.MakeXYWH(fx - 20, 50, 46, 26), P(EP16_OUT, stroke=5))
            shaded(c, body, hexc("#9a96a6"), rim=hexc("#e8e4f4"), rim_w=8, outline=EP16_OUT, ow=7)
            shaded(c, head, hexc("#a8a4b4"), rim=hexc("#e8e4f4"), rim_w=6, gloss=False, outline=EP16_OUT, ow=7)
            c.drawOval(skia.Rect.MakeXYWH(70, -98, 62, 70), P(hexc("#a8a4b4"))); c.drawOval(skia.Rect.MakeXYWH(84, -84, 36, 44), P(hexc("#f0a0a8")))
            c.drawOval(skia.Rect.MakeXYWH(70, -98, 62, 70), P(EP16_OUT, stroke=6))
            c.drawCircle(190, 6, 12, P(hexc("#ff8a9a"))); c.drawCircle(190, 6, 12, P(EP16_OUT, stroke=4))
            eye(c, 138, -8, 16, T, look=look, blink_seed=seed + 2)
            for k in (-1, 1): c.drawLine(176, 14, 230, 14 + 16 * k, P(alpha(EP16_OUT, .7), stroke=3))
        c.restore()

def _ep16_frames(sp):
    out = []
    for i in range(len(sp)):
        a = sp[max(0, i - 1)]; b = sp[min(len(sp) - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; m = math.hypot(dx, dy) or 1.0
        out.append((dx / m, dy / m, -dy / m, dx / m))
    return out

def ep16_python(c, pts, w, T, bulge_u=0.45, bulge=0.0, xray=0.0, xwin=(0.12, 0.80), heart=1.0, beat=0.0, heart_glow=0.0,
                gut=1.0, gut_glow=0.0, meal=0.0, look=(1, 0), jaw=0.0, tongue=0.0, squint=0.0, seed=0, a=1.0, face=True, belly_side=1):
    """Python side body along a spine polyline pts[0]=HEAD .. pts[-1]=TAIL, max half-width w.
    bulge: meal lump (0..1) centred at bulge_u. xray 0..1 fades an X-ray window (xwin = spine range) showing spine/ribs, heart (u≈.22,
    scaled by `heart`, pulsing with `beat`), gut tube (thickness `gut`) and the meal skeleton (alpha `meal`). jaw 0..1 opens the mouth."""
    if a <= 0.01: return
    sp, tot = _ep14_resample(pts, 72); n = len(sp); fr = _ep16_frames(sp)
    ws = []
    for i in range(n):
        u = i / (n - 1)
        base = w * (.7 if u < .03 else (.7 + .3 * smooth(seg(u, .03, .2)))) * (1 - .92 * smooth(seg(u, .62, 1.0)) ** 1.2)
        ws.append(base + w * .95 * bulge * math.exp(-((u - bulge_u) / .075) ** 2))
    body = _ep14_ribbon(sp, ws)
    hx, hy = sp[0]; tx_, ty_, nx_, ny_ = fr[0]
    ang = math.degrees(math.atan2(-ty_, -tx_))  # head points backwards along the spine direction
    with layer_alpha(c, a):
        # contact shadow under the lowest stretch
        lo = max(sp, key=lambda p: p[1]); contact_shadow(c, lo[0], lo[1] + w * 1.1, w * 7, w * .7, a=.3)
        shaded(c, body, EP16_SKIN, light=(-.3, -.7), rim=hexc("#ffe9a8"), rim_w=w * .12, gloss=False)
        c.save(); c.clipPath(body, doAntiAlias=True)
        # belly stripe (pale) on one side
        bel = [(sp[i][0] - fr[i][2] * ws[i] * .78 * belly_side, sp[i][1] - fr[i][3] * ws[i] * .78 * belly_side) for i in range(n)]
        c.drawPath(smooth_path(bel, closed=False), P(alpha(hexc("#f6e2b0"), .9), stroke=w * .42, blur=w * .05))
        # Burmese-style blotches: dark patches with a lighter rim along the back
        for k, i in enumerate(range(5, n - 4, 4)):
            u = i / (n - 1); r = ws[i] * (.55 + .12 * math.sin(k * 2.1 + seed))
            off = ws[i] * .18 * belly_side
            bx, by = sp[i][0] + fr[i][2] * off, sp[i][1] + fr[i][3] * off
            rot = math.atan2(fr[i][1], fr[i][0])
            c.drawPath(blob(bx, by, r * 1.15, r * .8, n=9, wob=.12, seed=k + seed, rot=rot), P(hexc("#2e1a0a")))
            c.drawPath(blob(bx, by, r * .95, r * .62, n=9, wob=.12, seed=k + seed, rot=rot), P(EP16_BLOTCH))
            c.drawPath(blob(bx, by, r * .38, r * .22, n=7, wob=.1, seed=k + seed + 9, rot=rot), P(alpha(hexc("#c08a3a"), .8)))
        # top-light gloss band
        top = [(sp[i][0] + fr[i][2] * ws[i] * .55, sp[i][1] + fr[i][3] * ws[i] * .55) for i in range(3, n - 8)]
        c.drawPath(smooth_path(top, closed=False), P(alpha(skia.ColorWHITE, .22), stroke=w * .14, blur=w * .06))
        c.restore()
        # ---- X-ray window
        if xray > 0.01:
            i0, i1 = int(xwin[0] * (n - 1)), int(xwin[1] * (n - 1))
            win = _ep14_ribbon(sp[i0:i1 + 1], [x_ * 1.02 for x_ in ws[i0:i1 + 1]])
            c.save(); c.clipPath(win, doAntiAlias=True)
            with layer_alpha(c, xray):
                c.drawPath(body, P(hexc("#06221c")))
                c.drawPath(body, P(alpha(hexc("#39ff8a"), .10)))
                gl = hexc("#b8ffd8")
                # gut tube from u .30 to .78, thickness grows with gut
                gi = [i for i in range(n) if .30 <= i / (n - 1) <= .78]
                gpts = [(sp[i][0] - fr[i][2] * ws[i] * .18 * belly_side, sp[i][1] - fr[i][3] * ws[i] * .18 * belly_side) for i in gi]
                gw = [ws[i] * .2 * gut * (1 + .06 * math.sin(T * 5 + i * .5)) for i in gi]
                gp = _ep14_ribbon(gpts, gw)
                if gut_glow > 0: c.drawPath(gp, P(alpha(hexc("#ffb060"), .6 * gut_glow), blur=w * .3))
                c.drawPath(gp, lin(gpts[0], gpts[-1], [hexc("#ff9a6a"), hexc("#ff7aa0")]))
                c.drawPath(gp, P(alpha(hexc("#ffe0c0"), .8), stroke=4))
                for k in range(0, len(gpts) - 2, 3):  # folds
                    (x0, y0) = gpts[k]; ii = gi[k]
                    c.drawLine(x0 - fr[ii][2] * gw[k] * .8, y0 - fr[ii][3] * gw[k] * .8, x0 + fr[ii][2] * gw[k] * .8, y0 + fr[ii][3] * gw[k] * .8, P(alpha(hexc("#b0405a"), .5), stroke=3))
                # spine + ribs
                spn = [(sp[i][0] + fr[i][2] * ws[i] * .55, sp[i][1] + fr[i][3] * ws[i] * .55) for i in range(n)]
                c.drawPath(smooth_path(spn[2:-6], closed=False), P(alpha(gl, .85), stroke=w * .07))
                for i in range(3, n - 8, 2):
                    rr = ws[i] * 1.4
                    c.drawPath(smooth_path([spn[i], (sp[i][0] - fr[i][2] * rr * .2 + fr[i][0] * w * .1, sp[i][1] - fr[i][3] * rr * .2 + fr[i][1] * w * .1),
                                            (sp[i][0] - fr[i][2] * rr * .62 + fr[i][0] * w * .2, sp[i][1] - fr[i][3] * rr * .62 + fr[i][1] * w * .2)], closed=False),
                               P(alpha(gl, .45), stroke=w * .035))
                # meal skeleton inside the bulge
                if meal > 0.01 and bulge > .05:
                    bi = int(bulge_u * (n - 1)); mx, my = sp[bi]; rot = math.degrees(math.atan2(fr[bi][1], fr[bi][0]))
                    ep16_rat(c, mx, my, ws[bi] / 95, T, rot=rot + 180, a=meal, xray=True)
                # heart (u ≈ .22)
                hi = int(.22 * (n - 1)); hxp, hyp = sp[hi]
                ep16_heart(c, hxp - fr[hi][2] * ws[hi] * .1, hyp - fr[hi][3] * ws[hi] * .1, ws[hi] * .58 * heart, T, beat=beat,
                           glow=heart_glow, face=False)
            c.restore()
            c.drawPath(win, P(alpha(hexc("#39ff8a"), .8 * xray), stroke=w * .05))
        c.drawPath(body, P(EP16_OUT, stroke=w * .07))
        # ---- head
        c.save(); c.translate(hx, hy); c.rotate(ang)
        hl, hw = w * 1.6, w * .9
        jw = jaw
        upper = smooth_path([(-w * .4, -hw * .9), (hl * .45, -hw * 1.0), (hl * .95, -hw * .55), (hl * 1.05, -hw * .05 - jw * hw * .9), (hl * .5, -hw * .1 - jw * hw * .5), (-w * .3, hw * .1)], tension=.45)
        lower = smooth_path([(-w * .3, -hw * .1), (hl * .5, hw * .05 + jw * hw * .6), (hl * .95, hw * .15 + jw * hw * 1.2), (hl * .85, hw * .55 + jw * hw * 1.1), (hl * .3, hw * .85), (-w * .4, hw * .9)], tension=.45)
        if jw > .05:
            mouth = smooth_path([(hl * .1, 0), (hl * 1.0, -jw * hw * .95), (hl * .9, hw * .2 + jw * hw * 1.15)], tension=.3)
            c.drawPath(mouth, P(hexc("#7a1830"))); c.drawPath(mouth, P(hexc("#c84060"), blur=6))
        if tongue > 0:
            tl_ = hl * (1.0 + .55 * tongue); fy = 6 * math.sin(T * 30)
            c.drawLine(hl * .8, hw * .1, tl_, hw * .1 + fy, P(hexc("#e0284a"), stroke=w * .07))
            for s_ in (-1, 1): c.drawLine(tl_, hw * .1 + fy, tl_ + w * .25 * tongue, hw * .1 + fy + s_ * w * .14 * tongue, P(hexc("#e0284a"), stroke=w * .05))
        shaded(c, lower, mixc(EP16_SKIN, hexc("#f6e2b0"), .5), light=(-.3, -.7), rim=hexc("#ffe9a8"), rim_w=w * .08, gloss=False, outline=EP16_OUT, ow=w * .07)
        shaded(c, upper, EP16_SKIN, light=(-.3, -.7), rim=hexc("#ffe9a8"), rim_w=w * .08, gloss=True, outline=EP16_OUT, ow=w * .07)
        # head marking (arrowhead shape)
        mk = smooth_path([(hl * .05, -hw * .55), (hl * .55, -hw * .7), (hl * .85, -hw * .4), (hl * .45, -hw * .35)], tension=.4)
        c.drawPath(mk, P(alpha(EP16_BLOTCH, .9)))
        c.drawCircle(hl * .96, -hw * .3 - jw * hw * .55, w * .045, P(EP16_OUT))   # nostril
        if face:
            er = w * .28
            ex, ey = hl * .62, -hw * .42 - jw * hw * .25
            eye(c, ex, ey, er, T, look=look, blink_seed=seed + 5, lid=squint, iris=hexc("#c88a10"))
            c.drawPath(smooth_path([(ex - er * 1.3, ey - er * 1.1), (ex, ey - er * 1.5), (ex + er * 1.3, ey - er * 1.0)], closed=False), P(EP16_OUT, stroke=w * .07))
            c.drawCircle(ex - er * .3, ey + er * 1.6, er * .55, P(alpha(hexc("#ff8a7a"), .45), blur=er * .3))   # blush
        c.restore()

# ---------------------------------------------------------------- LONG (Deep Dive): lab mouse
def long_mouse(c, x, y, s, T, look=(1, 0), facing=1, sniff=1.0, heart=0.0, heart_k=0.0, seed=0):
    """Small white lab mouse, side view facing +x (facing=-1 mirrors). Anchor (x, y) = ground under the body; s=1 ~ 300 px nose-to-rump.
    heart>0 shows a see-through chest with a beating heart scaled by (1 + heart_k)."""
    c.save(); c.translate(x, y); c.scale(s * facing, s)
    contact_shadow(c, 0, 4, 260, 30, .35)
    tail = smooth_path([(-120, -40), (-190, -20 + 10 * math.sin(T * 3 + seed)), (-260, -60 + 16 * math.sin(T * 2.4 + seed)), (-320, -30)], closed=False)
    c.drawPath(tail, P(hexc("#c97a86"), stroke=12)); c.drawPath(tail, P(hexc("#f3b5bd"), stroke=7))
    body = blob(-10, -80, 140, 82, n=14, wob=.04, t=T, seed=seed + 3)
    shaded(c, body, hexc("#f4f1ee"), light=(-.3, -.7), rim=hexc("#bfe6ff"), rim_w=8, outline=hexc("#5a5068"), ow=6)
    for fx in (-70, 60):   # feet
        c.drawOval(skia.Rect.MakeXYWH(fx - 22, -14, 44, 16), P(hexc("#f3b5bd"))); c.drawOval(skia.Rect.MakeXYWH(fx - 22, -14, 44, 16), P(hexc("#5a5068"), stroke=4))
    sn = 4 * math.sin(T * 14) * sniff
    head = blob(118, -110 + sn * .3, 78, 62, n=12, wob=.04, t=T, seed=seed + 5, rot=-12)
    shaded(c, head, hexc("#f7f4f1"), light=(-.3, -.7), rim=hexc("#bfe6ff"), rim_w=7, outline=hexc("#5a5068"), ow=6)
    for ex_, ey_, r_ in ((92, -176, 34), (40, -170, 30)):   # ears
        c.drawCircle(ex_, ey_, r_, P(hexc("#f7f4f1"))); c.drawCircle(ex_, ey_, r_ * .62, P(hexc("#f6a7b3"))); c.drawCircle(ex_, ey_, r_, P(hexc("#5a5068"), stroke=5))
    c.drawCircle(196, -104 + sn * .3, 12, P(hexc("#ff7f91")))
    for k in (-1, 1):   # whiskers
        c.drawLine(186, -100, 250, -100 + k * 18 + sn, P(alpha(hexc("#5a5068"), .7), stroke=2.5))
    eye(c, 140, -124, 15, T, look=look, blink_seed=seed + 2, iris=hexc("#d2425a"))
    c.drawCircle(124, -92, 12, P(alpha(hexc("#ff8a9a"), .45), blur=4))
    if heart > 0:
        c.drawCircle(20, -84, 58, P(alpha(hexc("#1b2a48"), .55 * heart)))
        c.drawCircle(20, -84, 58, P(alpha(hexc("#7ff0ff"), .9 * heart), stroke=4))
        b = 1 + .08 * max(0, math.sin(T * 9))
        hp = skia.Path(); r = 22 * (1 + heart_k) * b
        hp.moveTo(20, -84 + r * .9); hp.cubicTo(20 - r * 1.6, -84 - r * .2, 20 - r * .6, -84 - r * 1.3, 20, -84 - r * .4)
        hp.cubicTo(20 + r * .6, -84 - r * 1.3, 20 + r * 1.6, -84 - r * .2, 20, -84 + r * .9); hp.close()
        c.drawPath(hp, P(alpha(hexc("#ff3b5c"), heart))); c.drawPath(hp, P(alpha(hexc("#7a0a22"), heart), stroke=3))
    c.restore()

# ------------------------------------------------------------------ EP17 barn owl + field mouse
EP17_OUT = hexc("#2a1c14")
EP17_BUFF = hexc("#d9a35a"); EP17_GREY = hexc("#9a8e88"); EP17_CREAM = hexc("#fbf3e4")

def _ep17_disc(cx, cy, w, h):
    """barn-owl heart-shaped facial disc."""
    p = skia.Path(); p.moveTo(cx, cy - h * .38)
    p.cubicTo(cx + w * .18, cy - h * .62, cx + w * .56, cy - h * .5, cx + w * .5, cy - h * .05)
    p.cubicTo(cx + w * .46, cy + h * .3, cx + w * .16, cy + h * .45, cx, cy + h * .52)
    p.cubicTo(cx - w * .16, cy + h * .45, cx - w * .46, cy + h * .3, cx - w * .5, cy - h * .05)
    p.cubicTo(cx - w * .56, cy - h * .5, cx - w * .18, cy - h * .62, cx, cy - h * .38); p.close()
    return p

def _ep17_wing(side, spread, flap, T):
    """folded: (path, []). spread: (arm path, feathers) where feathers = list of (cx, cy, len, width, angle_deg, shade)."""
    if spread < .02:
        return blob(side * 118, 40, 62, 150, n=12, rot=side * -.12), []
    sx, sy = side * 95, -40
    ang = math.radians(lerp(80, 8, spread) - 28 * flap)
    L = lerp(150, 330, spread)
    wx, wy = sx + side * L * math.cos(ang), sy + L * math.sin(ang)
    nx, ny = -math.sin(ang) * side * 0 + 0, 1.0
    D = lerp(80, 120, spread)
    arm = smooth_path([(sx, sy - 34), (lerp(sx, wx, .5), lerp(sy, wy, .5) - 40 * spread), (wx + side * 20, wy - 6), (wx, wy + 60),
                       (lerp(sx, wx, .5), lerp(sy, wy, .5) + D), (sx - side * 10, sy + 120)], tension=.45)
    fe = []
    for k in range(6):                                                  # secondaries along the arm
        u = .15 + k * .15
        bx, by = lerp(sx, wx, u), lerp(sy, wy, u) + D * .7
        fe.append((bx, by + 50, 150 + 10 * k, 54, 90 + side * (-8 * k * spread), k % 2))
    base = math.degrees(ang) if side > 0 else 180 - math.degrees(ang)
    for k in range(6):                                                  # primaries fanning from the wrist
        a = base + side * (10 + k * 14) * spread
        L2 = lerp(120, 230, spread) * (1 - .06 * k)
        fe.append((wx + math.cos(math.radians(a)) * L2 * .5, wy + 40 + math.sin(math.radians(a)) * L2 * .5, L2, 46, a, (k + 1) % 2))
    return arm, fe

def ep17_owl(c, x, y, s, T, wings=0.0, flap=0.0, tilt=0.0, beak=0.0, look=(0, 0), lid=0.0, neck=0.0, talons=0.0,
             xray=0.0, gut=None, tail_out=0.0, throat=0.0, lean=0.0, seed=0, fluff=1.0):
    """EP17 barn owl, front view. x,y = body centre; s=1 ~ 620 px tall (head top -360 .. feet +250).
    wings 0 folded .. 1 spread (flap adds a beat), tilt = head rotation (deg), beak 0..1 open, neck 0..1 stretches the head up/forward,
    talons 0..1 reaches the feet forward, xray 0..1 fades the body to a see-through cut-away and calls gut(c) in owl-local coords
    (oesophagus top (0,-150), stomach (0,30), gizzard (10,120)); tail_out 0..1 shows a mouse tail hanging from the beak; throat 0..1 bulge."""
    c.save(); c.translate(x, y); c.rotate(lean); c.scale(s, s)
    br = 1 + .012 * math.sin(T * 2 * math.pi * .35 + seed)                  # breathing
    contact_shadow(c, 0, 262, 300, 40, .3 * (1 - wings))
    # wings behind body when spread
    wl, tl = _ep17_wing(-1, wings, flap, T); wr, tr = _ep17_wing(1, wings, flap, T)
    if wings >= .02:
        for wp, fe in ((wl, tl), (wr, tr)):
            for (fx, fy, fl, fw, fa, sh) in fe:
                c.save(); c.translate(fx, fy); c.rotate(fa)
                fr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-fl / 2, -fw / 2, fl, fw), fw / 2, fw / 2)
                c.drawRRect(fr, P(mixc(EP17_BUFF, EP17_CREAM, .35 if sh else .05)))
                for q in range(3): c.drawLine(-fl * .3 + q * fl * .25, -fw * .4, -fl * .3 + q * fl * .25 + 6, fw * .4, P(alpha(EP17_GREY, .6), stroke=5))
                c.drawRRect(fr, P(EP17_OUT, stroke=5)); c.restore()
            shaded(c, wp, EP17_BUFF, rim=alpha(hexc("#ffe7b8"), .9), rim_w=12, gloss=False, outline=EP17_OUT, ow=7)
            c.save(); c.clipPath(wp, doAntiAlias=True)
            r = rng(seed + 31)
            for i in range(30):
                px, py = r.random() * 900 - 450, r.random() * 300 - 120
                c.drawCircle(px, py, 4, P(alpha(skia.ColorWHITE, .7)))
                c.drawLine(px + 8, py, px + 20, py + 4, P(alpha(EP17_GREY, .6), stroke=5))
            c.restore()
    # tail
    tp = skia.Path(); tp.moveTo(-60, 190); tp.lineTo(60, 190); tp.lineTo(40, 270); tp.lineTo(-40, 270); tp.close()
    c.drawPath(tp, P(EP17_BUFF)); c.drawPath(tp, P(EP17_OUT, stroke=6))
    # feet / talons
    for sd in (-1, 1):
        fx = sd * 52; fy = 228 - 40 * talons
        c.drawPath(smooth_path([(sd * 40, 170), (fx, fy)], closed=False), P(EP17_CREAM, stroke=34))
        for k in (-1, 0, 1):
            ex, ey = fx + k * 22 + sd * 4, fy + 34 + 18 * talons * (1 - abs(k))
            c.drawLine(fx, fy, ex, ey, P(hexc("#c9a98a"), stroke=13))
            c.drawPath(smooth_path([(ex, ey), (ex + k * 6, ey + 16), (ex + k * 4 - 4 * sd, ey + 24)], closed=False), P(hexc("#2a2220"), stroke=7))
    # body
    body = blob(0, 40, 150 * br, 195, n=16, wob=.02 * fluff, t=T, seed=seed + 3)
    xa = clamp(xray)
    if xa < .99:
        with layer_alpha(c, 1 - .8 * xa):
            shaded(c, body, EP17_CREAM, rim=alpha(hexc("#ffffff"), .9), rim_w=12, outline=EP17_OUT, ow=7)
            r = rng(seed + 5)
            for i in range(22):                                                    # breast speckles
                px, py = r.random() * 200 - 100, r.random() * 260 - 70
                c.drawCircle(px, py, 4 + 2 * r.random(), P(alpha(hexc("#b07a40"), .55)))
            if wings < .02:
                for sd in (-1, 1):
                    wp, _ = _ep17_wing(sd, 0, 0, T)
                    shaded(c, wp, EP17_BUFF, rim=alpha(hexc("#ffe7b8"), .9), rim_w=10, gloss=False, outline=EP17_OUT, ow=7)
                    for i in range(7):
                        c.drawLine(sd * 100, -40 + i * 30, sd * 128, -34 + i * 30, P(alpha(EP17_GREY, .8), stroke=6))
                        c.drawCircle(sd * 118, -30 + i * 30, 4, P(alpha(skia.ColorWHITE, .8)))
    if xa > 0.01:
        gl = hexc("#bfefff")
        c.drawPath(body, P(alpha(hexc("#123048"), .55 * xa))); c.drawPath(body, P(alpha(gl, .8 * xa), stroke=6))
        if gut:
            with layer_alpha(c, xa): gut(c)
    _hl = layer_alpha(c, 1 - .5 * xa) if xa > .01 else None
    if _hl: _hl.__enter__()
    # head (rotates about the neck; neck lifts it)
    c.save(); c.translate(0, -90 - 70 * neck); c.rotate(tilt); c.translate(0, -120)
    if throat > 0:
        c.drawOval(skia.Rect.MakeXYWH(-50 * (.6 + .4 * throat), 90, 100 * (.6 + .4 * throat), 90 * throat), P(EP17_CREAM))
        c.drawOval(skia.Rect.MakeXYWH(-50 * (.6 + .4 * throat), 90, 100 * (.6 + .4 * throat), 90 * throat), P(EP17_OUT, stroke=5))
    head = blob(0, 0, 170, 150, n=14, wob=.015 * fluff, t=T, seed=seed + 9)
    shaded(c, head, EP17_BUFF, rim=alpha(hexc("#ffe7b8"), .95), rim_w=12, outline=EP17_OUT, ow=7)
    r = rng(seed + 8)
    for i in range(14):
        a = -math.pi * (.15 + .7 * r.random()); rr = 120 + 25 * r.random()
        c.drawCircle(math.cos(a) * rr, math.sin(a) * rr * .85, 4, P(alpha(skia.ColorWHITE, .85)))
    disc = _ep17_disc(0, 14, 290, 250)
    c.drawPath(disc, rad((0, -10), 190, [hexc("#ffffff"), EP17_CREAM, hexc("#f0dcc0")], [0, .6, 1]))
    c.drawPath(disc, P(hexc("#c98a4a"), stroke=9))
    c.drawPath(smooth_path([(0, -80), (0, -20)], closed=False), P(alpha(hexc("#d8b890"), .7), stroke=6))
    for sd in (-1, 1):
        c.drawOval(skia.Rect.MakeXYWH(sd * 92 - 22, 30, 44, 22), P(alpha(hexc("#ff9aa0"), .45), blur=6))     # blush
        eye(c, sd * 62, -10, 36, T, look=look, blink_seed=seed + 2, lid=lid, iris=hexc("#1c1210"))
    # beak (hooked, opens: lower mandible drops)
    bo = clamp(beak)
    if bo > 0:
        c.drawOval(skia.Rect.MakeXYWH(-30, 40, 60, 30 + 70 * bo), P(hexc("#5a1e24")))
        if tail_out > 0:
            c.drawPath(smooth_path([(4, 60), (14, 100 + 40 * tail_out), (-6, 150 + 70 * tail_out), (8, 190 + 80 * tail_out)], closed=False),
                       P(hexc("#e9a3a0"), stroke=9))
    lo = skia.Path(); lo.moveTo(-18, 46 + 60 * bo); lo.lineTo(18, 46 + 60 * bo); lo.lineTo(0, 70 + 66 * bo); lo.close()
    c.drawPath(lo, P(hexc("#e8c9a8"))); c.drawPath(lo, P(EP17_OUT, stroke=4))
    up = skia.Path(); up.moveTo(-22, 18); up.lineTo(22, 18); up.quadTo(16, 58, 0, 74 - 6 * bo); up.quadTo(-16, 58, -22, 18); up.close()
    shaded(c, up, hexc("#f2dcc2"), rim=None, gloss=True, outline=EP17_OUT, ow=5)
    c.restore()
    if _hl: _hl.__exit__(None, None, None)
    c.restore()

def ep17_mouse(c, x, y, s, T, rot=0.0, look=(1, 0), seed=0, run=0.0, xray=0.0, curl=0.0, a=1.0, facing=1):
    """EP17 brown field mouse, side view facing +x. s=1 ~ 300 px long (+ tail). run 0..1 scurry cycle, curl 0..1 curls it into a ball
    (as packed inside), xray 0..1 shows the skeleton (skull, spine, ribs, legs) for the GULP-CAM."""
    if a <= .01: return
    with layer_alpha(c, a):
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * facing, s)
        k = curl; ph = T * 2 * math.pi * 4.5 * run
        bob = -abs(math.sin(ph)) * 8 * run
        c.translate(0, bob)
        tl = smooth_path([(-110, 10), (-180 + 60 * k, 40 + 10 * math.sin(T * 5 + seed) - 60 * k), (-250 + 160 * k, 0 + 20 * math.sin(T * 4 + seed) - 110 * k),
                          (-310 + 260 * k, 30 - 120 * k)], closed=False)
        body = blob(-10 * k, 0, 125 - 25 * k, 72 + 18 * k, n=14, wob=.03, t=T, seed=seed)
        hx = 110 - 40 * k
        head = smooth_path([(hx - 50, -52), (hx + 40, -36), (hx + 92, 4), (hx + 40, 38), (hx - 40, 40)], tension=.5)
        BR = hexc("#a0663a"); OUTC = EP17_OUT
        if xray < .99:
            with layer_alpha(c, 1 - xray):
                c.drawPath(tl, P(OUTC, stroke=14)); c.drawPath(tl, P(hexc("#e9a3a0"), stroke=8))
                for i, fx in enumerate((-60, 50)):
                    sw = 14 * math.sin(ph + i * math.pi) * run
                    c.drawOval(skia.Rect.MakeXYWH(fx - 20 + sw, 52 - 10 * k, 40, 22), P(hexc("#f0b0a8")))
                    c.drawOval(skia.Rect.MakeXYWH(fx - 20 + sw, 52 - 10 * k, 40, 22), P(OUTC, stroke=5))
                shaded(c, body, BR, rim=hexc("#ffd9a8"), rim_w=8, outline=OUTC, ow=7)
                c.drawOval(skia.Rect.MakeXYWH(-80, 10, 170, 56), P(alpha(hexc("#f6e2c8"), .8), blur=6))          # pale belly
                shaded(c, head, shade(BR, .06), rim=hexc("#ffd9a8"), rim_w=6, gloss=False, outline=OUTC, ow=7)
                for ex, sz in ((hx - 30, 46), (hx - 2, 38)):                                                   # two big round ears
                    c.drawCircle(ex, -70, sz, P(shade(BR, .05))); c.drawCircle(ex, -70, sz * .62, P(hexc("#f3a6a6")))
                    c.drawCircle(ex, -70, sz, P(OUTC, stroke=6))
                c.drawCircle(hx + 92, 4, 11, P(hexc("#3a2420")))
                eye(c, hx + 32, -8, 17, T, look=look, blink_seed=seed + 4, iris=hexc("#100808"))
                c.drawOval(skia.Rect.MakeXYWH(hx + 34, 14, 26, 12), P(alpha(hexc("#ff8a9a"), .5), blur=4))
                for kk in (-1, 1): c.drawLine(hx + 80, 12, hx + 136, 12 + 14 * kk, P(alpha(OUTC, .7), stroke=3))
        if xray > .01:
            gl = hexc("#c9f7ff")
            with layer_alpha(c, xray):
                c.drawPath(body, P(alpha(gl, .15))); c.drawPath(body, P(alpha(gl, .5), stroke=4, blur=1))
                c.drawPath(smooth_path([(-110, 6), (-40, -30 - 10 * k), (40, -30), (hx - 30, -6)], closed=False), P(alpha(skia.ColorWHITE, .9), stroke=7))
                for i in range(6):
                    rx = -70 + i * 22; c.drawLine(rx, -26, rx + 6, 30, P(alpha(skia.ColorWHITE, .6), stroke=4))
                c.drawPath(tl, P(alpha(skia.ColorWHITE, .5), stroke=4))
                c.save(); c.translate(hx + 20, -2); ep17_skull_path_draw(c, .62, a=.95); c.restore()
                for fx in (-60, 50): c.drawLine(fx, 20, fx + 6, 60, P(alpha(skia.ColorWHITE, .7), stroke=5))
        c.restore()

def ep17_skull_path_draw(c, s, a=1.0, glow=0.0, col=None):
    """tiny mouse skull, side view facing +x, centred at (0,0); s=1 ~ 150 px long. Long snout, big eye socket, curved incisors."""
    col = col or hexc("#f4ecdc")
    c.save(); c.scale(s, s)
    if glow > 0: c.drawOval(skia.Rect.MakeXYWH(-100, -70, 200, 140), P(alpha(hexc("#fff4c0"), .5 * glow), blur=30))
    sk = skia.Path(); sk.moveTo(-70, 10); sk.cubicTo(-76, -40, -30, -58, 10, -48); sk.cubicTo(40, -42, 66, -22, 80, -4)
    sk.lineTo(78, 8); sk.lineTo(30, 16); sk.cubicTo(10, 28, -20, 34, -50, 30); sk.close()
    c.drawPath(sk, P(alpha(col, a))); c.drawPath(sk, P(alpha(EP17_OUT, a), stroke=5))
    c.drawOval(skia.Rect.MakeXYWH(-10, -34, 38, 28), P(alpha(hexc("#3a2a24"), a)))                     # eye socket
    c.drawOval(skia.Rect.MakeXYWH(-56, -24, 30, 18), P(alpha(shade(col, -.15), a)))                     # braincase shading
    c.drawPath(smooth_path([(74, 6), (86, 22), (78, 38)], closed=False), P(alpha(hexc("#f0c24a"), a), stroke=7))   # incisor (orange enamel)
    jaw = skia.Path(); jaw.moveTo(-40, 34); jaw.cubicTo(0, 46, 40, 40, 70, 32); jaw.lineTo(64, 44); jaw.cubicTo(30, 56, -10, 58, -44, 46); jaw.close()
    c.drawPath(jaw, P(alpha(col, a))); c.drawPath(jaw, P(alpha(EP17_OUT, a), stroke=4))
    c.drawPath(smooth_path([(64, 36), (74, 26)], closed=False), P(alpha(hexc("#f0c24a"), a), stroke=6))
    for i in range(3): c.drawRect(skia.Rect.MakeXYWH(-6 + i * 12, 14, 8, 8), P(alpha(hexc("#e2d6c0"), a)))   # molars
    c.restore()


# ================================================================== EP18 (Japanese eel escape / dark sleeper)
EP18_OUT = hexc("#16140e")

def ep18_route_pt(route, s):
    """point + unit tangent at arc length s along a polyline route (clamped; extrapolates past the ends)."""
    d = [0.0]
    for i in range(1, len(route)): d.append(d[-1] + math.hypot(route[i][0] - route[i - 1][0], route[i][1] - route[i - 1][1]))
    if s <= 0:
        (x0, y0), (x1, y1) = route[0], route[1]; m = math.hypot(x1 - x0, y1 - y0) or 1; tx, ty = (x1 - x0) / m, (y1 - y0) / m
        return (x0 + tx * s, y0 + ty * s), (tx, ty)
    if s >= d[-1]:
        (x0, y0), (x1, y1) = route[-2], route[-1]; m = math.hypot(x1 - x0, y1 - y0) or 1; tx, ty = (x1 - x0) / m, (y1 - y0) / m
        return (x1 + tx * (s - d[-1]), y1 + ty * (s - d[-1])), (tx, ty)
    j = 0
    while d[j + 1] < s: j += 1
    u = (s - d[j]) / ((d[j + 1] - d[j]) or 1)
    (x0, y0), (x1, y1) = route[j], route[j + 1]; m = math.hypot(x1 - x0, y1 - y0) or 1
    return (lerp(x0, x1, u), lerp(y0, y1, u)), ((x1 - x0) / m, (y1 - y0) / m)

def ep18_route_len(route):
    return sum(math.hypot(route[i][0] - route[i - 1][0], route[i][1] - route[i - 1][1]) for i in range(1, len(route)))

def ep18_spine(route, head_s, tail_s, T, n=40, wig=0.0, waves=1.6, speed=7.0, phase=0.0):
    """Eel spine sampled along `route` from arc length head_s (pts[0]=HEAD) to tail_s, with a travelling side-to-side wave.
    The route is first smoothed by sampling; wig = wave amplitude in px (tapers at the head)."""
    pts = []
    for i in range(n):
        u = i / (n - 1); s = lerp(head_s, tail_s, u)
        (x, y), (tx, ty) = ep18_route_pt(route, s)
        a = wig * (.25 + .75 * u) * math.sin(u * waves * 2 * math.pi - T * speed + phase)
        pts.append((x - ty * a, y + tx * a))
    return pts

def ep18_eel(c, pts, w, T, a=1.0, xray=0.0, seed=0, look=(1, 0), mouth=0.0, glow=0.0, worried=0.0):
    """Juvenile Japanese eel (cartoon): long slim body along a spine pts[0]=HEAD .. pts[-1]=TAIL, olive-brown back,
    pale cream belly, continuous fin ribbon, big friendly eye, small pectoral fin. w = half-width at the head.
    xray 0..1 blends to the glowing contrast-agent look (bright ice-cyan with a white backbone)."""
    sp, tot = _ep14_resample(pts, 56)
    n = len(sp); ws = []
    for i in range(n):
        u = i / (n - 1)
        ws.append(w * (.62 + .38 * math.sin(math.pi * min(.5, u * 5 + .08))) if u < .1 else w * (1 - .78 * ((u - .1) / .9) ** 1.3))
    body = _ep14_ribbon(sp, ws)
    fin = _ep14_ribbon(sp[int(n * .3):], [x * 1.45 + 5 for x in ws[int(n * .3):]])     # dorsal/anal fin ribbon round the tail
    hx, hy = sp[0]; bx, by = sp[3]; ang = math.atan2(hy - by, hx - bx); ca, sa = math.cos(ang), math.sin(ang)
    def L2W(u, v): return (hx + ca * u - sa * v, hy + sa * u + ca * v)
    with layer_alpha(c, a):
        if xray < 1:
            with layer_alpha(c, 1 - xray):
                c.drawPath(fin, P(alpha(hexc("#8a8a52"), .75))); c.drawPath(fin, P(alpha(EP18_OUT, .7), stroke=3))
                c.drawPath(body, lin(L2W(0, -w), L2W(0, w), [hexc("#3f4a22"), hexc("#7d8640"), hexc("#efe3b4")], [0, .45, 1]))
                c.save(); c.clipPath(body, doAntiAlias=True)
                c.drawPath(smooth_path(sp, closed=False), P(alpha(hexc("#2a3014"), .5), stroke=w * .55, blur=4))     # dark back
                sh = (T * .5 + seed * .37) % 1; i0 = int(sh * (n - 8))
                c.drawPath(smooth_path(sp[i0:i0 + 8], closed=False), P(alpha(skia.ColorWHITE, .45), stroke=w * .35, blur=6))   # gloss slides
                c.drawPath(body, P(alpha(hexc("#ffe7a8"), .5), stroke=w * .4, blur=w * .3))                          # warm rim
                c.restore()
                c.drawPath(body, P(EP18_OUT, stroke=max(3, w * .16)))
                # pectoral fin
                fx, fy = L2W(-w * 2.2, w * .45); fp = skia.Path(); fp.moveTo(fx, fy)
                fl = .5 + .5 * math.sin(T * 9 + seed)
                fp.quadTo(*L2W(-w * 2.6, w * (1.2 + .3 * fl)), *L2W(-w * 3.1, w * .7)); fp.close()
                c.drawPath(fp, P(hexc("#c9b46a"))); c.drawPath(fp, P(EP18_OUT, stroke=3))
                # mouth + blush
                mp = skia.Path(); mp.moveTo(*L2W(w * .55, w * .15)); mp.quadTo(*L2W(-w * .1, w * (.35 + .4 * mouth)), *L2W(-w * .5, w * .25))
                c.drawPath(mp, P(EP18_OUT, stroke=max(3, w * .12)))
                bx_, by_ = L2W(-w * .7, w * .45); c.drawCircle(bx_, by_, w * .22, P(alpha(hexc("#ff8a7a"), .45), blur=w * .1))
        if xray > 0:
            with layer_alpha(c, xray):
                gl = hexc("#bff6ff")
                c.drawPath(fin, P(alpha(gl, .22))); c.drawPath(body, P(alpha(gl, .55 + .25 * glow), blur=2))
                c.drawPath(body, P(alpha(gl, .9), stroke=4))
                c.drawPath(body, P(alpha(hexc("#7ae8ff"), .5 * (.4 + glow)), stroke=w * .9, blur=w * .8))
                c.drawPath(smooth_path(sp[2:-2], closed=False), P(alpha(skia.ColorWHITE, .95), stroke=max(2, w * .14)))
                for i in range(5, n - 4, 2):
                    (x0, y0), (x1, y1) = sp[i - 1], sp[i + 1]; m = math.hypot(x1 - x0, y1 - y0) or 1
                    nx, ny = -(y1 - y0) / m, (x1 - x0) / m; ww = ws[i] * .7
                    c.drawLine(sp[i][0] - nx * ww, sp[i][1] - ny * ww, sp[i][0] + nx * ww, sp[i][1] + ny * ww, P(alpha(skia.ColorWHITE, .5), stroke=2))
        ex, ey = L2W(-w * .95, -w * .28); er = w * .5
        if xray < .6:
            eye(c, ex, ey, er, T, look=look, blink_seed=seed + 3, iris=hexc("#2b2410"))
            if worried > 0:
                br = skia.Path(); br.moveTo(*L2W(-w * .5, -w * (.8 + .2 * worried))); br.lineTo(*L2W(-w * 1.4, -w * .75))
                c.drawPath(br, P(EP18_OUT, stroke=max(3, w * .12)))
        else:
            c.drawCircle(ex, ey, er * .8, P(alpha(skia.ColorWHITE, .95), stroke=3)); c.drawCircle(ex, ey, er * .3, P(skia.ColorWHITE))


def ep18_sleeper_body():
    """Dark sleeper outline in fish-local coords (facing +x, origin mid-body, ~800 px snout to tail tip at s=1)."""
    top = [(345, -2), (318, -58), (250, -112), (150, -140), (30, -138), (-120, -112), (-250, -72), (-330, -46)]
    bot = [(-330, 44), (-250, 66), (-110, 112), (40, 146), (180, 132), (280, 86), (340, 34)]
    return smooth_path(top + bot, closed=True, tension=.45)

EP18_GILL = [(176, -108), (196, -40), (194, 30), (168, 104)]          # posterior edge of the gill cover (local)
EP18_GILL_EXIT = (186, 52)                                             # where a tail pokes out of the gill slit (local)
EP18_MOUTH = (338, 14)
# eel escape route inside the fish (local): stomach loop -> back up the oesophagus -> branch down through the gill slit -> out
EP18_ROUTE_IN = [(-150, 40), (-90, 85), (10, 88), (70, 40), (40, -5), (-40, 0), (-80, 40)]          # curled in the stomach
EP18_ROUTE_ESC = [(-110, 50), (-40, 30), (40, 20), (110, 14), (160, 16), (182, 36), (190, 62), (176, 110), (140, 170), (90, 230), (20, 280), (-80, 300)]

def ep18_sleeper(c, x, y, s, T, rot=0.0, mouth=0.0, gill=0.0, xray=0.0, look=(1, 0), lid=0.0, swim=1.0, seed=0,
                 inside=None, outside=None, a=1.0, cheeks=0.0, smug=0.0, puzzled=0.0, flip=False):
    """Dark sleeper (Odontobutis-like, cartoon): chunky mottled brown goby-shaped fish with a broad flat head, big
    underslung mouth, small high eyes, two dorsal fins and a round tail fin. Faces +x (flip=True faces -x).
    mouth 0..1 opens the jaw; gill 0..1 lifts the gill cover (dark slit shows); xray 0..1 fades the skin to an X-ray
    cut-away (oesophagus, stomach, gill arches). inside(c)/outside(c) draw in FISH-LOCAL coords (inside is clipped to the body)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(-s if flip else s, s)
    sw_ = swim * math.sin(T * 3.2 + seed)
    body = ep18_sleeper_body()
    def tailfin(col, out):
        tp = skia.Path(); bx0 = -320
        tp.moveTo(bx0, -40); tp.cubicTo(bx0 - 90, -120 + 10 * sw_, bx0 - 190, -60 + 14 * sw_, bx0 - 175 + 6 * sw_, 0 + 10 * sw_)
        tp.cubicTo(bx0 - 190, 60 + 14 * sw_, bx0 - 90, 120 + 10 * sw_, bx0, 40); tp.close()
        c.drawPath(tp, col); c.drawPath(tp, out)
        for k in range(-3, 4):
            c.drawLine(bx0 - 10, k * 8, bx0 - 150, k * 30 + 10 * sw_, P(alpha(EP18_OUT, .35), stroke=3))
    def fins(col, out):
        for (x0, x1, h) in ((80, -30, 70), (-70, -250, 62)):
            fp = skia.Path(); fp.moveTo(x0, -132 if x0 > 0 else -118)
            fp.cubicTo(x0 - 10, -132 - h, (x0 + x1) / 2, -128 - h - 6 * sw_, x1, -112 if x0 > 0 else -78); fp.close()
            c.drawPath(fp, col); c.drawPath(fp, out)
        ap = skia.Path(); ap.moveTo(-70, 118); ap.cubicTo(-90, 180, -200, 170 + 6 * sw_, -250, 70); ap.close()
        c.drawPath(ap, col); c.drawPath(ap, out)
    skin = 1 - xray
    with layer_alpha(c, a):
        c.drawOval(skia.Rect.MakeXYWH(-330, 150, 620, 60), P(alpha(skia.ColorBLACK, .22 * skin), blur=26))     # soft shadow below
        if skin > 0:
            with layer_alpha(c, skin):
                fc = P(hexc("#8a6a3e")); fo = P(EP18_OUT, stroke=6)
                tailfin(fc, fo); fins(fc, fo)
                shaded(c, body, hexc("#7a5a30"), rim=hexc("#ffd27a"), rim_w=12, gloss=True)
                c.save(); c.clipPath(body, doAntiAlias=True)
                R = rng(11)
                for k in range(26):                                           # mottled blotches
                    bxk, byk = R.uniform(-320, 300), R.uniform(-130, 90); r = R.uniform(14, 40)
                    c.drawOval(skia.Rect.MakeXYWH(bxk - r, byk - r * .7, r * 2, r * 1.4), P(alpha(hexc("#3a2612"), .45), blur=5))
                c.drawRect(skia.Rect.MakeXYWH(-360, 40, 720, 140), lin((0, 40), (0, 150), [alpha(hexc("#f0dcae"), 0), alpha(hexc("#f0dcae"), .65)]))   # pale belly
                for k in range(4):                                            # dark saddle bands
                    c.drawOval(skia.Rect.MakeXYWH(-250 + k * 130, -150, 70, 120), P(alpha(hexc("#2a1a0c"), .35), blur=10))
                c.restore()
                c.drawPath(body, P(EP18_OUT, stroke=7))
                # pectoral fin (fans)
                pf = skia.Path(); pf.moveTo(150, 20)
                pf.cubicTo(110, 60 + 10 * sw_, 60, 110 + 14 * sw_, 40, 70); pf.cubicTo(70, 40, 110, 20, 150, 20); pf.close()
                c.drawPath(pf, P(alpha(hexc("#a88452"), .9))); c.drawPath(pf, P(EP18_OUT, stroke=4))
                # gill cover edge (+ dark slit when open)
                gk = gill
                gp = smooth_path([(gx + 26 * gk * math.sin(i / 3 * math.pi), gy) for i, (gx, gy) in enumerate(EP18_GILL)], closed=False)
                if gk > .02:
                    slit = smooth_path(EP18_GILL + [(gx + 26 * gk * math.sin(i / 3 * math.pi), gy) for i, (gx, gy) in reversed(list(enumerate(EP18_GILL)))], closed=True)
                    c.drawPath(slit, P(hexc("#2a0c10"))); c.drawPath(slit, P(alpha(hexc("#ff5a6a"), .6), stroke=4))
                c.drawPath(gp, P(EP18_OUT, stroke=6))
                # mouth: broad underslung jaw, hinge at (240, 30); open = dark cavity between upper lip and dropped jaw
                th = math.radians(38 * mouth)
                def jrot(px, py): return (240 + (px - 240) * math.cos(th) - (py - 30) * math.sin(th), 30 + (px - 240) * math.sin(th) + (py - 30) * math.cos(th))
                if mouth > .03:
                    cav = skia.Path(); cav.moveTo(236, 28); cav.quadTo(300, 30, 354, 12); cav.lineTo(*jrot(354, 24)); cav.quadTo(*jrot(300, 44), *jrot(238, 34)); cav.close()
                    c.drawPath(cav, lin((300, 0), (300, 120), [hexc("#5a1020"), hexc("#200408")])); c.drawPath(cav, P(EP18_OUT, stroke=4))
                    tg = skia.Path(); tg.moveTo(*jrot(250, 36)); tg.quadTo(*jrot(290, 22), *jrot(320, 30)); c.drawPath(tg, P(alpha(hexc("#ff7a8a"), .8), stroke=10))
                jp = skia.Path(); jp.moveTo(*jrot(240, 30)); jp.quadTo(*jrot(300, 50), *jrot(354, 24)); jp.lineTo(*jrot(352, 40)); jp.quadTo(*jrot(300, 74), *jrot(236, 50)); jp.close()
                c.drawPath(jp, P(hexc("#6a4c28"))); c.drawPath(jp, P(EP18_OUT, stroke=5))
                lip = skia.Path(); lip.moveTo(236, 26); lip.quadTo(300, 34 - 8 * smug, 352, 10); c.drawPath(lip, P(EP18_OUT, stroke=7))
                c.drawCircle(262, 52, 16, P(alpha(hexc("#ff8a7a"), .35 * (1 + cheeks)), blur=8))
                # eye: small and high on the head, with a heavy lid
                eye(c, 252, -66, 30, T, look=look, blink_seed=seed + 5, lid=lid, iris=hexc("#c79a2a"))
                if puzzled > 0:
                    br = skia.Path(); br.moveTo(220, -112 - 14 * puzzled); br.quadTo(252, -126 - 20 * puzzled, 288, -108); c.drawPath(br, P(EP18_OUT, stroke=6))
                else:
                    br = skia.Path(); br.moveTo(218, -100); br.lineTo(286, -94 + 8 * smug); c.drawPath(br, P(EP18_OUT, stroke=7))
        if xray > 0:
            with layer_alpha(c, xray):
                gl = hexc("#9fd8ff")
                tailfin(P(alpha(gl, .12)), P(alpha(gl, .7), stroke=3)); fins(P(alpha(gl, .1)), P(alpha(gl, .6), stroke=3))
                c.drawPath(body, P(alpha(hexc("#0e2a48"), .55))); c.drawPath(body, P(alpha(gl, .85), stroke=5))
                c.save(); c.clipPath(body, doAntiAlias=True)
                c.drawPath(body, P(alpha(gl, .35), stroke=50, blur=22))
                # backbone + ribs
                c.drawPath(smooth_path([(-330, -10), (-150, -40), (60, -52), (180, -50)], closed=False), P(alpha(skia.ColorWHITE, .55), stroke=8))
                for k in range(12):
                    xx = -300 + k * 38; c.drawLine(xx, -38 + k * -1.2, xx - 14, 40, P(alpha(skia.ColorWHITE, .2), stroke=4))
                # skull plate
                c.drawPath(smooth_path([(200, -110), (300, -60), (330, 0), (260, -20), (200, -40)], closed=True), P(alpha(skia.ColorWHITE, .18)))
                # oesophagus + stomach (soft tissue)
                oes = smooth_path([(335, 16), (260, 14), (170, 14), (90, 16), (30, 28)], closed=False)
                c.drawPath(oes, P(alpha(hexc("#ff9fc0"), .25), stroke=56)); c.drawPath(oes, P(alpha(hexc("#ffc4dc"), .6), stroke=3))
                st = blob(-40, 44, 150, 82, n=10, wob=.05, t=T * .6, seed=4)
                c.drawPath(st, P(alpha(hexc("#ff9fc0"), .22))); c.drawPath(st, P(alpha(hexc("#ffc4dc"), .7), stroke=4))
                # gill arches
                for k in range(4):
                    xx = 196 - k * 9 - 4 * gill
                    c.drawPath(smooth_path([(xx + 20, -80), (xx + 38, -10), (xx + 34, 50), (xx + 10, 100)], closed=False), P(alpha(hexc("#ff7a9a"), .55), stroke=5))
                c.restore()
                gp = smooth_path([(gx + 26 * gill * math.sin(i / 3 * math.pi), gy) for i, (gx, gy) in enumerate(EP18_GILL)], closed=False)
                c.drawPath(gp, P(alpha(gl, .9), stroke=4))
                c.drawCircle(252, -66, 26, P(alpha(skia.ColorWHITE, .7), stroke=3))
        if inside is not None:
            c.save(); c.clipPath(body, doAntiAlias=True); inside(c); c.restore()
        if outside is not None: outside(c)
    c.restore()

def ep18_sleeper_to_world(x, y, s, px, py, rot=0.0, flip=False):
    """fish-local point -> world (same transform as ep18_sleeper)."""
    lx = (-px if flip else px) * s; ly = py * s; r = math.radians(rot)
    return (x + lx * math.cos(r) - ly * math.sin(r), y + lx * math.sin(r) + ly * math.cos(r))

# ------------------------------------------------------------------ EP19 pill journey (generic capsule, liver, velvet villi)
EP19 = dict(coral=hexc("#ff6b5a"), coral_d=hexc("#b8303a"), cream=hexc("#fff1d6"), cream_d=hexc("#d9b98a"),
            line=hexc("#3a1420"), rim=hexc("#ffe7b0"), mint=hexc("#7dffc8"), mint_d=hexc("#1f9a72"),
            liver=hexc("#8a3a4c"), liver_d=hexc("#4a1626"), liver_rim=hexc("#ffb0a0"), amber=hexc("#ffb43a"),
            vel=hexc("#ff7d9c"), vel_d=hexc("#9c2048"), vel_rim=hexc("#ffd0dc"), changed=hexc("#b9a2d8"))
EP19_CAP_L, EP19_CAP_R = 520.0, 112.0

def _ep19_pill_path(x0, x1, R):
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, -R, x1, R), R, R)); return p

def ep19_capsule(c, x, y, s, T, rot=0.0, open_=0.0, look=(0, 0), mood=0.6, squash=0.0, glow=0.0, face=True, a=1.0,
                 blink_seed=3, worried=0.0, wob=0.0):
    """EP19 hero prop/character: a GENERIC two-tone capsule (coral body + cream cap, no markings, no brand), with a small face on
    the coral half. Origin = centre, s=1 is 520 px long. open_ 0..1 = the shell breaks open (halves drift apart and tilt, the powder
    inside shows). squash = peristalsis squeeze (thinner + longer). wob = jelly wobble amount."""
    C = EP19; L, R = EP19_CAP_L, EP19_CAP_R
    c.save(); c.translate(x, y); c.rotate(rot)
    sq = 1 + .18 * squash + .04 * wob * math.sin(T * 17); c.scale(s * sq, s / sq)
    if a < .999: c.saveLayerAlpha(None, int(255 * clamp(a)))
    if glow > 0: c.drawOval(skia.Rect.MakeLTRB(-L * .62, -R * 1.7, L * .62, R * 1.7), P(alpha(C["amber"], .35 * glow), blur=50))
    k = ease_out(open_); gap = 170 * k; tilt = 24 * k
    # contact shadow (soft, under the body)
    c.drawOval(skia.Rect.MakeLTRB(-L * .45, R * .95, L * .45, R * 1.25), P(alpha(skia.ColorBLACK, .22 * (1 - k)), blur=14))
    def half(sign):
        c.save(); c.translate(sign * gap * .5, 8 * k); c.rotate(sign * tilt)
        if sign < 0:
            body = _ep19_pill_path(-L / 2, 30, R); clipr = skia.Rect.MakeLTRB(-L, -2 * R, 6, 2 * R); base, dark = C["coral"], C["coral_d"]
        else:
            body = _ep19_pill_path(-36, L / 2, R * 1.04); clipr = skia.Rect.MakeLTRB(-36, -2 * R, L, 2 * R); base, dark = C["cream"], C["cream_d"]
        c.save(); c.clipRect(clipr, doAntiAlias=True)
        if k > .02:                                                   # powder inside, seen through the open end
            c.drawOval(skia.Rect.MakeLTRB(sign * 10 - 40, -R * .8, sign * 10 + 40, R * .8), P(shade(C["cream"], -.1)))
        c.drawPath(body, lin((0, -R), (0, R), [shade(base, .25), base, dark], [0, .45, 1]))
        c.save(); c.clipPath(body, doAntiAlias=True)                   # rim light along the bottom edge + key light top
        c.drawOval(skia.Rect.MakeLTRB(-L * .6, R * .55, L * .6, R * 1.6), P(alpha(C["rim"], .55), blur=10))
        c.drawRect(skia.Rect.MakeLTRB(-L, -R * 1.2, L, -R * .55), P(alpha(skia.ColorWHITE, .12), blur=6))
        c.restore()
        c.drawPath(body, P(C["line"], stroke=9))
        c.restore()
        if k > .02:                                                   # open rim
            ex = 6 if sign < 0 else -36; rw = 34 * min(1, k * 2); rh = R * .9
            c.drawOval(skia.Rect.MakeLTRB(ex - rw, -rh, ex + rw, rh), P(shade(dark, -.25)))
            c.drawOval(skia.Rect.MakeLTRB(ex - rw * .7, -rh * .75, ex + rw * .7, rh * .75), P(shade(C["cream"], -.05)))
            c.drawOval(skia.Rect.MakeLTRB(ex - rw, -rh, ex + rw, rh), P(C["line"], stroke=7))
        c.restore()
    half(-1); half(1)
    # gloss streak across both halves
    if k < .5:
        g = skia.Path(); g.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-L * .36, -R * .72, L * .36, -R * .5), 12, 12))
        c.drawPath(g, P(alpha(skia.ColorWHITE, .55 * (1 - 2 * k)), blur=3))
        c.drawCircle(L * .3, -R * .58, 9, P(alpha(skia.ColorWHITE, .8 * (1 - 2 * k))))
    if face and k < .6:
        fa = 1 - k / .6
        with layer_alpha(c, fa):
            fx = -112 - gap * .5
            for ex in (-42, 42):
                bs = blink_seed + (ex > 0); eye(c, fx + ex, -18, 25, T, look=look, blink_seed=bs, lid=.15 * worried)
                ph = (T + 1.1 + bs * 0.37) % 3.3                     # same blink clock as eye(): repaint the lid in capsule coral
                close = clamp(max(.15 * worried, 1 - abs(ph - 0.07) / 0.07 if ph < 0.14 and T > 0.4 else 0.0))
                if close > 0:
                    r_ = 25; c.save(); c.clipPath(skia.Path.Circle(fx + ex, -18, r_ * 1.1), doAntiAlias=True)
                    top = -18 - r_ * 1.1 + 2.2 * r_ * close
                    c.drawRect(skia.Rect.MakeLTRB(fx + ex - r_ * 1.2, -18 - r_ * 1.2, fx + ex + r_ * 1.2, top), P(shade(C["coral"], .08)))
                    c.drawLine(fx + ex - r_ * 1.1, top, fx + ex + r_ * 1.1, top, P(C["line"], stroke=r_ * .14))
                    c.restore()
                if worried > 0:                                        # worried brows
                    c.drawLine(fx + ex - 22, -58 - 6 * (ex < 0) * worried, fx + ex + 20, -58 - 6 * (ex > 0) * worried,
                               P(alpha(C["line"], worried), stroke=7))
            c.drawOval(skia.Rect.MakeXYWH(fx - 92, 18, 40, 20), P(alpha(hexc("#ff3a5a"), .45), blur=6))
            c.drawOval(skia.Rect.MakeXYWH(fx + 52, 18, 40, 20), P(alpha(hexc("#ff3a5a"), .45), blur=6))
            m = skia.Path(); sm = lerp(16, -10, worried) * mood
            m.moveTo(fx - 22, 34); m.quadTo(fx, 34 + sm, fx + 22, 34)
            c.drawPath(m, P(C["line"], stroke=7))
    if a < .999: c.restore()
    c.restore()

def ep19_particle(c, x, y, r, T, changed=0.0, seed=0, a=1.0, glow=.6):
    """medicine particle: a soft glowing mint grain; changed 0..1 -> dull lavender (after the liver)."""
    col = mixc(EP19["mint"], EP19["changed"], changed); g = glow * (1 - .7 * changed)
    if g > 0: c.drawCircle(x, y, r * 2.4, P(alpha(col, .3 * g * a), blur=r * 1.2))
    c.drawCircle(x, y, r, P(alpha(shade(col, -.45), a)))
    c.drawCircle(x, y, r * .78, P(alpha(col, a)))
    c.drawCircle(x - r * .3, y - r * .3, r * .28, P(alpha(skia.ColorWHITE, .8 * a)))

def ep19_liver_path():
    p = skia.Path()
    p.moveTo(-330, -40); p.cubicTo(-300, -170, -60, -190, 120, -150); p.cubicTo(260, -125, 360, -90, 350, -20)
    p.cubicTo(340, 40, 230, 70, 120, 110); p.cubicTo(20, 150, -120, 190, -230, 150); p.cubicTo(-320, 115, -350, 40, -330, -40)
    p.close(); return p

def ep19_liver(c, x, y, s, T, look=(0, 0), scan=0.0, scan_on=0.0, mood=.5, blink_seed=5, a=1.0):
    """EP19: the liver as a calm checkpoint officer. Origin = centre, s=1 is ~700 px wide. Plum-brown lobes, gallbladder tuck,
    face on the big right lobe (viewer's left), and an amber scanner visor band; scan 0..1 = beam position, scan_on = beam alpha."""
    C = EP19
    c.save(); c.translate(x, y); c.scale(s, s)
    if a < .999: c.saveLayerAlpha(None, int(255 * clamp(a)))
    c.drawOval(skia.Rect.MakeLTRB(-300, 150, 300, 220), P(alpha(skia.ColorBLACK, .3), blur=20))
    body = ep19_liver_path()
    c.drawPath(body, rad((-120, -110), 520, [shade(C["liver"], .3), C["liver"], C["liver_d"]], [0, .45, 1]))
    c.save(); c.clipPath(body, doAntiAlias=True)
    c.drawPath(body, P(alpha(C["liver_rim"], .6), stroke=26, blur=10))                 # rim light
    sh = skia.Path(body); sh.offset(16, 22); c.drawPath(sh, P(alpha(C["liver"], .9), blur=12))
    lob = skia.Path(); lob.moveTo(60, -150); lob.cubicTo(40, -60, 70, 20, 120, 110)        # lobe groove
    c.drawPath(lob, P(alpha(C["liver_d"], .8), stroke=10, blur=2))
    for i in range(14):                                                                 # soft lobule texture
        r_ = rng(i + 40); px, py = -280 + 600 * r_.random(), -140 + 260 * r_.random()
        c.drawCircle(px, py, 10 + 14 * r_.random(), P(alpha(C["liver_d"], .18), blur=4))
    c.restore()
    c.drawOval(skia.Rect.MakeXYWH(-150, -150, 170, 40), P(alpha(skia.ColorWHITE, .28), blur=8))   # gloss
    gb = skia.Path(); gb.addOval(skia.Rect.MakeXYWH(40, 80, 70, 100)); c.drawPath(gb, lin((40, 80), (110, 180), [hexc("#8fd07a"), hexc("#3d7a3a")]))
    c.drawPath(gb, P(C["line"], stroke=7))
    c.drawPath(body, P(C["line"], stroke=10))
    # face
    for ex in (-190, -80):
        eye(c, ex, -50, 34, T, look=look, blink_seed=blink_seed + (ex > -100), lid=.35)
    m = skia.Path(); m.moveTo(-170, 30); m.quadTo(-135, 30 + 26 * mood, -100, 30); c.drawPath(m, P(C["line"], stroke=8))
    c.drawOval(skia.Rect.MakeXYWH(-250, 0, 46, 22), P(alpha(hexc("#ff6a8a"), .45), blur=6))
    c.drawOval(skia.Rect.MakeXYWH(-70, 0, 46, 22), P(alpha(hexc("#ff6a8a"), .45), blur=6))
    # scanner visor band + beam
    vis = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-250, -100, -20, -86), 7, 7)
    c.drawRRect(vis, P(alpha(C["amber"], .9))); c.drawRRect(vis, P(C["line"], stroke=5))
    if scan_on > 0:
        bx = lerp(-330, 350, scan)
        c.drawRect(skia.Rect.MakeLTRB(bx - 8, -230, bx + 8, 230), P(alpha(C["amber"], .8 * scan_on), blur=6))
        c.drawRect(skia.Rect.MakeLTRB(bx - 60, -230, bx + 60, 230), P(alpha(C["amber"], .18 * scan_on), blur=24))
    if a < .999: c.restore()
    c.restore()

def ep19_villus(c, x, y, h, w, T, sway=0.0, soak=0.0, seed=0, lit=0.0, gulp=0.0):
    """EP19 velvet villus: a soft rose finger rooted at (x, y) growing up by h. soak 0..1 fills it with mint glow from the tip;
    gulp 0..1 = a little swallow bulge travelling down."""
    C = EP19
    bend = sway * h * .18
    tip = (x + bend, y - h)
    bul = 1 + .35 * math.sin(math.pi * clamp(gulp)) if 0 < gulp < 1 else 1
    pts_l = [(x - w * .5, y), (x - w * .48 + bend * .3, y - h * .45), (tip[0] - w * .46 * bul, tip[1] + w * .5)]
    pts_r = [(tip[0] + w * .46 * bul, tip[1] + w * .5), (x + w * .48 + bend * .3, y - h * .45), (x + w * .5, y)]
    p = smooth_path(pts_l + [(tip[0], tip[1] - w * .05)] + pts_r, closed=True, tension=.45)
    c.drawPath(p, lin((x, y - h), (x, y), [shade(C["vel"], .2), C["vel"], C["vel_d"]], [0, .4, 1]))
    c.save(); c.clipPath(p, doAntiAlias=True)
    c.drawPath(p, P(alpha(C["vel_rim"], .55), stroke=w * .22, blur=w * .1))
    if soak > 0:
        c.drawRect(skia.Rect.MakeLTRB(x - w + bend, tip[1] - w, x + w + bend, tip[1] + (h + w) * soak), P(alpha(shade(C["mint"], .1), .8), blur=w * .2))
    c.restore()
    if lit > 0: c.drawPath(p, P(alpha(C["mint"], .7 * lit), stroke=8, blur=4))
    c.drawPath(p, P(alpha(shade(C["vel_d"], -.4), .9), stroke=5))
    c.drawCircle(tip[0] - w * .14, tip[1] + w * .3, w * .09, P(alpha(skia.ColorWHITE, .55)))


# ================================================================== EP20 whales (myth trial: could a whale swallow you?)
EP20_OUT = hexc("#0b1522")
def _ep20_tf(pts, hinge, ang, wfun):
    """rotate each point about the hinge by ang*w(pt) degrees (partial rotation -> a jaw that bends, not a rigid flap)."""
    out = []
    for (px, py) in pts:
        a = math.radians(ang * wfun(px, py)); dx, dy = px - hinge[0], py - hinge[1]
        out.append((hinge[0] + dx * math.cos(a) - dy * math.sin(a), hinge[1] + dx * math.sin(a) + dy * math.cos(a)))
    return out

def _ep20_poly(pts, closed=True):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if closed: p.close()
    return p

EP20_HB_HINGE = (130, 6)
def ep20_humpback(c, x, y, s, T, mouth=0.0, pouch=0.0, xray=0.0, throat_hi=0.0, look=(1, 0), lid=0.0, swim=1.0, seed=0,
                  inside=None, a=1.0, flip=False, rot=0.0, mood=0.0):
    """Humpback whale (cartoon side view, faces +x, ~1050 px snout to fluke at s=1). Slate-blue back, pale pleated throat,
    knobbly tubercles, long white pectoral fin. mouth 0..1 drops the lower jaw (baleen shows); pouch 0..1 balloons the
    pleated throat; xray 0..1 fades to an X-ray with a NARROW throat tube (throat_hi lights it). inside(c) draws in
    whale-local coords, clipped to the open mouth cavity. mood>0 = small smile at the eye."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(-s if flip else s, s)
    sw_ = swim * math.sin(T * 2.2 + seed); H_ = EP20_HB_HINGE
    top = [(472, -6), (430, -40), (340, -78), (200, -112), (40, -126), (-140, -112), (-300, -82), (-430, -44), (-520, -16)]
    belly_back = [(-520, 14), (-430, 40), (-300, 74), (-150, 104)]
    jaw0 = [H_, (300, 2), (470, 4), (462, 22), (400, 52), (300, 86), (170, 118), (20, 126), (-90, 118), (-150, 104)]
    ang = 34 * ease_out(mouth)
    wj = lambda px, py: clamp((px + 120) / 260)
    jaw = _ep20_tf(jaw0, H_, ang, wj)
    bl = 46 * pouch + 18 * ease_out(mouth)                     # throat pouch balloons down
    jaw = [(px, py + bl * math.sin(math.pi * clamp((px + 150) / 600)) * (1 if i > 3 else 0)) for i, (px, py) in enumerate(jaw)]
    upper = smooth_path(top + belly_back + [(-60, 70), (60, 30), H_, (300, -4)], closed=True, tension=.4)
    lower = smooth_path(jaw, closed=True, tension=.35)
    cav = _ep20_poly([H_, (300, -4), (468, -2)] + [jaw[2], jaw[1]])
    skin = 1 - xray; BODY = hexc("#2f4a66"); PALE = hexc("#d3dde6")
    with layer_alpha(c, a):
        def fluke(col, out):
            fp = skia.Path(); bx = -515
            fp.moveTo(bx, -10); fp.cubicTo(bx - 60, -40 + 30 * sw_, bx - 150, -120 + 40 * sw_, bx - 200, -110 + 40 * sw_)
            fp.cubicTo(bx - 160, -60 + 30 * sw_, bx - 150, -10 + 20 * sw_, bx - 175, 30 + 20 * sw_)
            fp.cubicTo(bx - 120, 40 + 14 * sw_, bx - 60, 30, bx, 12); fp.close()
            c.drawPath(fp, col); c.drawPath(fp, out)
        def pec(col, out):
            pp = skia.Path(); fa = 8 * math.sin(T * 1.6 + seed)
            pp.moveTo(70, 70); pp.cubicTo(20, 160 + fa, -120, 270 + fa, -300, 300 + fa)
            pp.cubicTo(-200, 250 + fa, -60, 160, 0, 96); pp.close()
            c.drawPath(pp, col); c.drawPath(pp, out)
            for k in range(5):
                bx_ = -40 - k * 50; c.drawCircle(bx_, 140 + k * 33 + fa * (k / 5), 7, P(alpha(shade(PALE, -.3), .8)))
        c.drawOval(skia.Rect.MakeXYWH(-520, 170, 1000, 70), P(alpha(skia.ColorBLACK, .18 * skin), blur=36))
        if skin > 0:
            with layer_alpha(c, skin):
                if mouth > .01:
                    c.drawPath(cav, rad((300, 30), 260, [hexc("#b8506a"), hexc("#5a1a2e")]))
                    c.save(); c.clipPath(cav, doAntiAlias=True)
                    for k in range(26):                          # baleen comb hanging from the upper jaw
                        bx_ = 170 + k * 11.5; c.drawLine(bx_, -4, bx_ - 6, 30 + 40 * mouth, P(alpha(hexc("#3a2a22"), .9), stroke=5))
                        c.drawLine(bx_ + 3, -4, bx_ - 2, 22 + 34 * mouth, P(alpha(hexc("#8a7660"), .7), stroke=2))
                    if inside: inside(c)
                    c.restore()
                    c.drawPath(cav, P(EP20_OUT, stroke=6))
                fluke(P(BODY), P(EP20_OUT, stroke=7))
                shaded(c, lower, PALE, light=(-.2, -.7), rim=hexc("#9fe8ff"), rim_w=9, gloss=False)
                c.save(); c.clipPath(lower, doAntiAlias=True)                       # throat pleats follow the jaw
                for k in range(9):
                    pts = [(px, py) for (px, py) in jaw[3:10]]
                    pl = [(px, py - (k + 1) * (12 + 3 * pouch)) for (px, py) in pts]
                    c.drawPath(smooth_path(pl, closed=False), P(alpha(shade(PALE, -.35), .7), stroke=4))
                c.restore()
                c.drawPath(lower, P(EP20_OUT, stroke=7))
                shaded(c, upper, BODY, light=(-.3, -.8), rim=hexc("#7fe3ff"), rim_w=12, gloss=True)
                c.save(); c.clipPath(upper, doAntiAlias=True)
                c.drawPath(upper, P(alpha(skia.ColorBLACK, .0)))
                c.drawOval(skia.Rect.MakeXYWH(-400, 20, 600, 120), P(alpha(PALE, .25), blur=30))   # pale flank
                R = rng(seed + 20)
                for k in range(40):                                                 # barnacle speckle
                    px = R.uniform(-480, 420); py = R.uniform(-110, 70)
                    c.drawCircle(px, py, R.uniform(2, 6), P(alpha(shade(BODY, .35), .45)))
                c.restore()
                c.drawPath(upper, P(EP20_OUT, stroke=7))
                dp = skia.Path(); dp.moveTo(-250, -92); dp.cubicTo(-270, -130, -300, -138, -330, -122); dp.lineTo(-320, -80); dp.close()
                c.drawPath(dp, P(BODY)); c.drawPath(dp, P(EP20_OUT, stroke=6))    # small dorsal hump
                for (tx, ty) in ((440, -26), (400, -46), (360, -62), (320, -74), (420, -10), (370, -32), (330, -48)):   # tubercles
                    c.drawCircle(tx, ty, 9, rad((tx - 3, ty - 3), 10, [shade(BODY, .4), BODY])); c.drawCircle(tx, ty, 9, P(EP20_OUT, stroke=3))
                pec(P(PALE), P(EP20_OUT, stroke=6))
                ex, ey = 150, -26
                eye(c, ex, ey, 22, T, look=look, blink_seed=seed + 3, lid=lid, iris=hexc("#2a3a52"))
                if mood > 0:
                    sm = skia.Path(); sm.moveTo(ex + 40, ey + 36); sm.quadTo(ex + 70, ey + 46 + 10 * mood, ex + 100, ey + 34)
                    c.drawPath(sm, P(alpha(EP20_OUT, .7 * mood), stroke=5))
        if xray > 0:
            with layer_alpha(c, xray):
                for pth in (upper, lower):
                    c.drawPath(pth, P(alpha(hexc("#0e3a5c"), .55)))
                    c.drawPath(pth, P(alpha(hexc("#7fe3ff"), .9), stroke=6, blur=3)); c.drawPath(pth, P(alpha(skia.ColorWHITE, .8), stroke=2.5))
                for k in range(12):                                                  # spine
                    vx = 60 - k * 46; c.drawRoundRect(skia.Rect.MakeXYWH(vx - 16, -78 + k * 2.5, 32, 26), 8, 8, P(alpha(hexc("#bfe9ff"), .45)))
                tube = smooth_path([(200, 20), (90, 30), (-30, 36), (-120, 30)], closed=False)   # the NARROW throat
                c.drawPath(tube, P(alpha(hexc("#ff6a7a"), .55 + .45 * throat_hi), stroke=16 + 6 * throat_hi, blur=2 + 6 * throat_hi))
                c.drawPath(tube, P(alpha(skia.ColorWHITE, .9), stroke=4))
                c.drawOval(skia.Rect.MakeXYWH(-250, 0, 140, 90), P(alpha(hexc("#ff9aa8"), .35)))
                c.drawOval(skia.Rect.MakeXYWH(-250, 0, 140, 90), P(alpha(hexc("#ffc2ca"), .8), stroke=4))
    c.restore()

EP20_SP_HINGE = (30, 112)
def ep20_sperm(c, x, y, s, T, mouth=0.0, xray=0.0, gullet_hi=0.0, look=(1, 0), lid=0.0, swim=1.0, seed=0, inside=None, a=1.0,
               flip=False, rot=0.0):
    """Sperm whale (cartoon side view, faces +x, ~1100 px at s=1): giant square head, wrinkled dark grey-brown skin, narrow
    underslung toothy lower jaw, small eye near the jaw hinge. xray 0..1 shows a WIDE gullet from the mouth to the stomach
    (gullet_hi lights it); inside(c) draws in whale-local coords clipped to the gullet (for the squid / person outline)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(-s if flip else s, s)
    sw_ = swim * math.sin(T * 1.9 + seed); H_ = EP20_SP_HINGE
    body = smooth_path([(520, -120), (500, -150), (380, -170), (160, -170), (0, -158), (-200, -120), (-380, -70), (-520, -20),
                        (-520, 18), (-380, 60), (-200, 112), (-20, 132), (40, 118), (520, 104), (540, 60), (540, -80)], closed=True, tension=.3)
    jaw0 = [H_, (440, 112), (440, 128), (300, 138), (100, 140), (20, 130)]
    jaw = _ep20_tf(jaw0, H_, 28 * ease_out(mouth), lambda px, py: clamp((px - 20) / 60))
    jawp = smooth_path(jaw, closed=True, tension=.2)
    gul = smooth_path([(420, 70), (250, 50), (60, 30), (-120, 10), (-240, 20), (-240, 110), (-120, 112), (60, 108), (250, 104), (420, 104)],
                      closed=True, tension=.4)
    BODY = hexc("#4b4f5e"); skin = 1 - xray
    with layer_alpha(c, a):
        c.drawOval(skia.Rect.MakeXYWH(-520, 190, 1060, 70), P(alpha(skia.ColorBLACK, .18 * skin), blur=36))
        def fluke(col, out):
            fp = skia.Path(); bx = -515
            fp.moveTo(bx, -14); fp.cubicTo(bx - 70, -50 + 30 * sw_, bx - 150, -130 + 40 * sw_, bx - 210, -110 + 40 * sw_)
            fp.cubicTo(bx - 170, -60 + 30 * sw_, bx - 160, 0 + 20 * sw_, bx - 190, 40 + 20 * sw_)
            fp.cubicTo(bx - 120, 50 + 14 * sw_, bx - 60, 30, bx, 14); fp.close()
            c.drawPath(fp, col); c.drawPath(fp, out)
        if skin > 0:
            with layer_alpha(c, skin):
                fluke(P(BODY), P(EP20_OUT, stroke=7))
                if mouth > .01:
                    cav = _ep20_poly([H_, (520, 104)] + [jaw[1], jaw[0]])
                    c.drawPath(cav, P(hexc("#e8a0b0")))
                shaded(c, jawp, hexc("#d9d4cc"), light=(-.2, -.6), gloss=False)
                for k in range(11):                                                    # teeth on the lower jaw
                    tx, ty = jaw[0][0] + (jaw[1][0] - jaw[0][0]) * (k + 1) / 12, jaw[0][1] + (jaw[1][1] - jaw[0][1]) * (k + 1) / 12
                    tp = _ep20_poly([(tx - 7, ty + 2), (tx, ty - 18), (tx + 7, ty + 2)]); c.drawPath(tp, P(hexc("#fffbf0"))); c.drawPath(tp, P(EP20_OUT, stroke=2))
                c.drawPath(jawp, P(EP20_OUT, stroke=6))
                shaded(c, body, BODY, light=(-.2, -.8), rim=hexc("#9fd8ff"), rim_w=12, gloss=True)
                c.save(); c.clipPath(body, doAntiAlias=True)
                for k in range(14):                                                    # prune-like wrinkles
                    yy = -120 + k * 16; xx = -360 + (k % 3) * 30
                    wp = smooth_path([(xx + i * 70, yy + 7 * math.sin(i * 1.3 + k)) for i in range(8)], closed=False)
                    c.drawPath(wp, P(alpha(shade(BODY, -.35), .45), stroke=3))
                c.drawOval(skia.Rect.MakeXYWH(-300, 40, 700, 110), P(alpha(hexc("#8a8e9c"), .35), blur=26))
                c.restore()
                c.drawPath(body, P(EP20_OUT, stroke=7))
                for k in range(4):                                                     # knuckled dorsal ridge
                    hx = -260 - k * 55; c.drawCircle(hx, -104 + k * 12, 14 - k * 2, P(BODY)); c.drawCircle(hx, -104 + k * 12, 14 - k * 2, P(EP20_OUT, stroke=3))
                bh = skia.Path(); bh.addOval(skia.Rect.MakeXYWH(470, -168, 34, 14)); c.drawPath(bh, P(hexc("#1a1c24")))   # blowhole
                pp = skia.Path(); fa = 6 * math.sin(T * 1.7 + seed)
                pp.moveTo(-10, 100); pp.cubicTo(-30, 150 + fa, -90, 190 + fa, -150, 196 + fa); pp.cubicTo(-110, 160, -70, 120, -40, 96); pp.close()
                c.drawPath(pp, P(shade(BODY, -.1))); c.drawPath(pp, P(EP20_OUT, stroke=5))
                eye(c, 60, 70, 18, T, look=look, blink_seed=seed + 7, lid=lid, iris=hexc("#3a2a1a"))
        if xray > 0:
            with layer_alpha(c, xray):
                for pth in (body, jawp):
                    c.drawPath(pth, P(alpha(hexc("#0e3a5c"), .55)))
                    c.drawPath(pth, P(alpha(hexc("#7fe3ff"), .9), stroke=6, blur=3)); c.drawPath(pth, P(alpha(skia.ColorWHITE, .8), stroke=2.5))
                c.drawOval(skia.Rect.MakeXYWH(100, -150, 400, 170), P(alpha(hexc("#ffe7a8"), .18)))   # spermaceti organ (soft)
                c.drawPath(gul, P(alpha(hexc("#ff6a7a"), .35 + .35 * gullet_hi), blur=2 + 4 * gullet_hi))
                if inside:
                    c.save(); c.clipPath(gul, doAntiAlias=True); inside(c); c.restore()
                c.drawPath(gul, P(alpha(skia.ColorWHITE, .9), stroke=5))
                c.drawPath(gul, P(alpha(hexc("#ff8a9a"), .5 + .5 * gullet_hi), stroke=14, blur=6))
                c.drawOval(skia.Rect.MakeXYWH(-400, -20, 180, 140), P(alpha(hexc("#ff9aa8"), .3)))
                c.drawOval(skia.Rect.MakeXYWH(-400, -20, 180, 140), P(alpha(hexc("#ffc2ca"), .8), stroke=4))
    c.restore()

def ep20_bluewhale(c, x, y, s, T, xray=0.0, throat_hi=0.0, swim=1.0, seed=0, look=(1, 0), a=1.0, flip=False, rot=0.0):
    """Blue whale (cartoon side view, faces +x, ~1500 px long at s=1): very long, slender, mottled blue-grey, broad flat
    U-shaped head, tiny dorsal fin far back. xray shows a tiny throat tube (throat_hi lights it)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(-s if flip else s, s)
    sw_ = swim * math.sin(T * 1.6 + seed)
    body = smooth_path([(760, 0), (720, -40), (560, -78), (300, -100), (0, -96), (-300, -72), (-560, -36), (-720, -10),
                        (-720, 12), (-560, 34), (-300, 70), (0, 104), (300, 100), (560, 66), (720, 30)], closed=True, tension=.4)
    BODY = hexc("#5f86a8"); skin = 1 - xray
    with layer_alpha(c, a):
        fp = skia.Path(); bx = -715
        fp.moveTo(bx, -8); fp.cubicTo(bx - 60, -40 + 25 * sw_, bx - 140, -100 + 35 * sw_, bx - 190, -90 + 35 * sw_)
        fp.cubicTo(bx - 150, -50 + 25 * sw_, bx - 150, 0, bx - 170, 30 + 20 * sw_); fp.cubicTo(bx - 110, 36, bx - 50, 24, bx, 10); fp.close()
        if skin > 0:
            with layer_alpha(c, skin):
                c.drawPath(fp, P(BODY)); c.drawPath(fp, P(EP20_OUT, stroke=7))
                shaded(c, body, BODY, light=(-.2, -.8), rim=hexc("#b8f0ff"), rim_w=12, gloss=True)
                c.save(); c.clipPath(body, doAntiAlias=True); R = rng(seed + 40)
                for k in range(70):
                    c.drawOval(skia.Rect.MakeXYWH(R.uniform(-700, 700), R.uniform(-100, 60), R.uniform(14, 40), R.uniform(8, 18)),
                               P(alpha(shade(BODY, .3 if k % 2 else -.25), .35)))
                for k in range(8): c.drawLine(560, 40 + k * 7, 120, 60 + k * 8, P(alpha(shade(BODY, -.35), .5), stroke=3))   # pleats
                c.restore()
                c.drawPath(body, P(EP20_OUT, stroke=7))
                df = _ep20_poly([(-440, -50), (-470, -84), (-500, -46)]); c.drawPath(df, P(BODY)); c.drawPath(df, P(EP20_OUT, stroke=5))
                c.drawLine(720, 14, 470, 30, P(alpha(EP20_OUT, .8), stroke=5))                                    # mouth line
                eye(c, 470, 2, 16, T, look=look, blink_seed=seed + 9, iris=hexc("#22344a"))
        if xray > 0:
            with layer_alpha(c, xray):
                c.drawPath(body, P(alpha(hexc("#0e3a5c"), .55)))
                c.drawPath(body, P(alpha(hexc("#7fe3ff"), .9), stroke=6, blur=3)); c.drawPath(body, P(alpha(skia.ColorWHITE, .8), stroke=2.5))
                c.drawPath(fp, P(alpha(hexc("#7fe3ff"), .7), stroke=4))
                tube = smooth_path([(470, 30), (360, 34), (240, 36)], closed=False)
                c.drawPath(tube, P(alpha(hexc("#ff6a7a"), .6 + .4 * throat_hi), stroke=12 + 6 * throat_hi, blur=2 + 6 * throat_hi))
                c.drawPath(tube, P(alpha(skia.ColorWHITE, .9), stroke=3))
    c.restore()

def ep20_diver(c, x, y, s, T, rot=0.0, flail=0.0, look=(0, 0), seed=0, a=1.0, outline=False, worried=0.0, kick=1.0):
    """Cartoon scuba/snorkel diver (~330 px head to fin tip at s=1), upright, arms up. Black wetsuit with teal stripes,
    yellow mask with big eyes behind the glass, snorkel, long fins. flail 0..1 waves arms/legs; outline=True draws only
    a glowing dashed person outline (used for 'maybe a person' inside the X-ray gullet)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    ph = T * (3 + 6 * flail) + seed; k1 = math.sin(ph); k2 = math.sin(ph + 1.7)
    SUIT = hexc("#1d2530"); TEAL = hexc("#29d3c2")
    arm = lambda sx: [(sx * 34, -40), (sx * (70 + 10 * k1 * flail), -110 - 30 * flail * k2), (sx * (60 + 30 * flail * k2), -175 - 20 * flail)]
    leg = lambda sx, kk: [(sx * 22, 70), (sx * (28 + 10 * kk * kick), 150), (sx * (24 + 16 * kk * kick), 215)]
    torso = blob(0, 10, 46, 80, n=10, seed=seed)
    with layer_alpha(c, a):
        if outline:
            pe = skia.DashPathEffect.Make([22, 14], (T * 60) % 36)
            pp = P(alpha(hexc("#ffe07a"), .95), stroke=7); pp.setPathEffect(pe)
            for sx in (-1, 1):
                c.drawPath(smooth_path(arm(sx), closed=False), pp); c.drawPath(smooth_path(leg(sx, k1 if sx < 0 else k2), closed=False), pp)
            c.drawPath(torso, pp); c.drawCircle(0, -98, 44, pp); c.restore(); return
        for sx in (-1, 1):                                       # legs + fins
            kk = k1 if sx < 0 else k2; L = leg(sx, kk)
            c.drawPath(smooth_path(L, closed=False), P(SUIT, stroke=34)); c.drawPath(smooth_path(L, closed=False), P(TEAL, stroke=5))
            fx, fy = L[-1]; fn = _ep20_poly([(fx - 20, fy - 8), (fx + 20, fy - 8), (fx + 30 + 10 * kk, fy + 90), (fx - 30 + 10 * kk, fy + 90)])
            c.drawPath(fn, P(hexc("#ffcf3a"))); c.drawPath(fn, P(EP20_OUT, stroke=5))
        for sx in (-1, 1):                                       # arms + hands
            A = arm(sx); c.drawPath(smooth_path(A, closed=False), P(SUIT, stroke=30))
            c.drawPath(smooth_path(A, closed=False), P(EP20_OUT, stroke=3)); hx, hy = A[-1]
            c.drawCircle(hx, hy, 19, rad((hx - 5, hy - 5), 20, [hexc("#ffd9b8"), hexc("#e0a27a")])); c.drawCircle(hx, hy, 19, P(EP20_OUT, stroke=4))
        tk = skia.Rect.MakeXYWH(-34, -30, 68, 110); c.drawRoundRect(tk.makeOffset(0, 0), 24, 24, P(hexc("#d8dde4")))   # tank behind
        shaded(c, torso, SUIT, rim=TEAL, rim_w=8, gloss=True); c.drawPath(torso, P(EP20_OUT, stroke=5))
        c.drawLine(-38, 0, 38, 0, P(TEAL, stroke=6))
        hx, hy = 0, -98
        c.drawCircle(hx, hy, 44, rad((hx - 12, hy - 14), 50, [hexc("#ffd9b8"), hexc("#d89a72")])); c.drawCircle(hx, hy, 44, P(EP20_OUT, stroke=5))
        c.drawArc(skia.Rect.MakeXYWH(hx - 46, hy - 50, 92, 70), 180, 180, False, P(SUIT))            # hood
        mk = skia.Rect.MakeXYWH(hx - 40, hy - 22, 80, 40); c.drawRoundRect(mk, 16, 16, P(hexc("#ffcf3a"))); c.drawRoundRect(mk, 16, 16, P(EP20_OUT, stroke=4))
        gl = skia.Rect.MakeXYWH(hx - 33, hy - 16, 66, 28); c.drawRoundRect(gl, 12, 12, P(hexc("#bfefff")))
        for ex in (-14, 14): eye(c, hx + ex, hy - 2, 10 + 3 * worried, T, look=look, blink_seed=seed + 2, iris=hexc("#3a5a2a"))
        c.drawLine(hx + 40, hy - 4, hx + 52, hy - 60, P(hexc("#29d3c2"), stroke=9)); c.drawLine(hx + 40, hy - 4, hx + 52, hy - 60, P(EP20_OUT, stroke=2))
        mo = skia.Path(); mo.addOval(skia.Rect.MakeXYWH(hx - 10, hy + 20, 20, 10 + 10 * worried)); c.drawPath(mo, P(hexc("#5a1a22")))
    c.restore()

def ep20_squid(c, x, y, s, T, rot=0.0, curl=0.0, look=(1, 0), seed=0, a=1.0, xray=False):
    """Giant squid (cartoon, ~700 px at s=1, faces +x = arms forward... drawn mantle pointing -x, arms trailing +x).
    Red-orange mantle with fins, huge blue eye, 8 arms + 2 long clubbed tentacles that wave; curl 0..1 bunches the arms."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    RED_ = hexc("#d9443a"); ph = T * 2.4 + seed
    mantle = smooth_path([(-330, 0), (-250, -46), (-80, -66), (40, -56), (60, 0), (40, 56), (-80, 66), (-250, 46)], closed=True, tension=.45)
    with layer_alpha(c, a):
        for k in range(10):                                       # arms first (behind the head)
            long_ = k >= 8; n = 9; L_ = (420 if long_ else 240) * (1 - .45 * curl); yy = (-36 + k * 9) if not long_ else (-20 if k == 8 else 20)
            pts = [(80 + L_ * i / n, yy * (1 + i / n * 1.2 * (1 - curl)) + 18 * math.sin(ph + i * .7 + k) * i / n) for i in range(n + 1)]
            w_ = 16 if not long_ else 10
            c.drawPath(smooth_path(pts, closed=False), P(EP20_OUT, stroke=w_ + 6)); c.drawPath(smooth_path(pts, closed=False), P(shade(RED_, -.05), stroke=w_))
            if long_:
                cx_, cy_ = pts[-1]; c.drawOval(skia.Rect.MakeXYWH(cx_ - 30, cy_ - 13, 60, 26), P(RED_)); c.drawOval(skia.Rect.MakeXYWH(cx_ - 30, cy_ - 13, 60, 26), P(EP20_OUT, stroke=4))
        head = blob(90, 0, 70, 52, n=10, seed=seed)
        shaded(c, head, RED_, rim=hexc("#ffb08a"), rim_w=8); c.drawPath(head, P(EP20_OUT, stroke=5))
        for sgn in (-1, 1):
            fn = _ep20_poly([(-330, 0), (-250, sgn * 40), (-230, sgn * 110), (-300, sgn * 60)])
            c.drawPath(smooth_path([(-330, 0), (-250, sgn * 40), (-230, sgn * 105), (-300, sgn * 60)], closed=True), P(shade(RED_, -.1)))
            c.drawPath(smooth_path([(-330, 0), (-250, sgn * 40), (-230, sgn * 105), (-300, sgn * 60)], closed=True), P(EP20_OUT, stroke=5))
        shaded(c, mantle, RED_, rim=hexc("#ffb08a"), rim_w=10, gloss=True); c.drawPath(mantle, P(EP20_OUT, stroke=6))
        R = rng(seed + 5)
        for k in range(22): c.drawCircle(R.uniform(-280, 30), R.uniform(-45, 45), R.uniform(3, 8), P(alpha(shade(RED_, -.35), .55)))
        eye(c, 96, -6, 30, T, look=look, blink_seed=seed + 4, iris=hexc("#2a6ad0"))
    c.restore()
