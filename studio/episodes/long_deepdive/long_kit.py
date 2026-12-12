"""LONG shared kit: museum-at-night props (hall, display case, brass plaque, flashlight), timing helpers and chapter cards.
New props for LONG: museum hall with moonlit arches, glass display case with a living miniature, brass exhibit plaque,
guide's flashlight beam. All pure functions of T; 16:9 (GULP_FMT=16x9)."""
import re
from engine.lib import *
from engine import chars, props

GOLD = hexc("#ffcf5a"); BRASS = hexc("#c9953a"); YEL = hexc("#ffd83a"); RED = hexc("#ff2d3b"); INK = hexc("#14121c")
HALL = dict(top=hexc("#0b1022"), mid=hexc("#16203e"), low=hexc("#070912"), moon=hexc("#9fc4ff"), floor=hexc("#1a1a2a"))

TM = {}
def setup_times(TL):
    L = TL["lines"]; Wd = TL["words"]
    TM.clear(); TM.update({k: v["s"] for k, v in L.items()}); TM.update({k + "e": v["e"] for k, v in L.items()})
    TM["_words"] = Wd; TM["_ch"] = {c["id"]: c for c in TL["chapters"]}; TM["END"] = TL["end"]

def wf(lid, pat, k=0):
    hits = [w["s"] for w in TM["_words"] if w["line"] == lid and re.search(pat, w["w"], re.I)]
    return hits[k] if len(hits) > k else TM[lid]

def ch(cid): return TM["_ch"][cid]

# ------------------------------------------------------------------ text
def label(c, s, x, y, size, T, t0, col=skia.ColorWHITE, t_out=None, rot=0.0, a=1.0):
    k = pop(T, t0, .25, t_out, .2)
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    text(c, s, 0, 0, size, fill=alpha(col, a)); c.restore()

def tag(c, s, x, y, size, T, t0, t_out=None, col=None, a=1.0):
    """Rounded dark tag with a short white/yellow label (pointer labels)."""
    k = pop(T, t0, .25, t_out, .2)
    if k <= 0: return
    w = measure(s, size) + size * .9; h = size * 1.35
    c.save(); c.translate(x, y); c.scale(k, k)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2 + 6, w, h), h / 2, h / 2), P(alpha(INK, .55 * a), blur=8))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), h / 2, h / 2), P(alpha(hexc("#1c2238"), .92 * a)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), h / 2, h / 2), P(alpha(col or YEL, a), stroke=5))
    text(c, s, 0, size * .36, size, fill=alpha(col or YEL, a), stroke=None); c.restore()

def leader(c, x0, y0, x1, y1, T, t0, col=None, a=1.0):
    """Animated pointer line with a dot at the subject end."""
    k = ease_out(seg(T, t0, t0 + .35))
    if k <= 0: return
    x, y = lerp(x0, x1, k), lerp(y0, y1, k)
    c.drawLine(x0, y0, x, y, P(alpha(col or YEL, .9 * a), stroke=6))
    c.drawCircle(x0, y0, 11 * k, P(alpha(col or YEL, a)))

# ------------------------------------------------------------------ museum hall
def hall_bg(c, T, cam_x=0.0, blur=8, pal=None, cases=6, lit=None, case_draw=None, glow=1.0):
    """Moonlit natural-history hall. 3 parallax layers: arches (blurred), case row (mid), floor shine."""
    pal = pal or HALL
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [pal["top"], pal["mid"], pal["low"]], [0, .62, 1]))
    with blurred(c, blur):
        c.save(); c.translate(-cam_x * .3, 0)
        for i in range(-1, 8):
            x = 120 + i * 300
            p = skia.Path(); p.moveTo(x, 640); p.lineTo(x, 260); p.arcTo(skia.Rect.MakeXYWH(x, 160, 200, 200), 180, 180, False); p.lineTo(x + 200, 640); p.close()
            c.drawPath(p, P(alpha(pal["moon"], .16)))
            c.drawPath(p, P(alpha(pal["moon"], .25), stroke=8))
            beam = skia.Path(); beam.moveTo(x, 300); beam.lineTo(x + 200, 300); beam.lineTo(x + 420, 980); beam.lineTo(x + 140, 980); beam.close()
            c.drawPath(beam, P(alpha(pal["moon"], .05 + .02 * math.sin(T * .7 + i))))
        for i in range(-1, 9):                                     # columns
            x = 40 + i * 300 - 30
            c.drawRect(skia.Rect.MakeXYWH(x, 120, 60, 560), lin((x, 0), (x + 60, 0), [shade(pal["mid"], .12), shade(pal["mid"], -.25)]))
        c.restore()
    # floor
    c.drawRect(skia.Rect.MakeXYWH(0, 700, W, H - 700), lin((0, 700), (0, H), [shade(pal["floor"], .1), shade(pal["floor"], -.4)]))
    for k in range(-2, 16):
        x0 = W / 2 + (k * 220 - W / 2 - cam_x * .6) * .55; x1 = W / 2 + (k * 220 - W / 2 - cam_x * .6) * 1.8
        c.drawLine(x0, 700, x1, H, P(alpha(skia.ColorWHITE, .035), stroke=3))
    # row of cases (mid layer)
    c.save(); c.translate(-cam_x * .7, 0)
    for i in range(cases):
        x, _ = case_pos(i)
        on = 1.0 if lit is None else lit(i)
        display_case(c, x, CASE_Y, CASE_S, T, glow=on * glow, seed=i, draw_inside=(lambda cc, i=i: case_draw(cc, i)) if case_draw else None)
    c.restore()

CASE_S, CASE_Y, CASE_DX = .7, 880, 312
def case_pos(i):
    """screen centre of case i's interior in the hall row (cam_x = 0)."""
    return W / 2 + (i - 2.5) * CASE_DX, CASE_Y - 330 * CASE_S

def display_case(c, x, y, s, T, glow=1.0, seed=0, draw_inside=None, plaque=None, plaque_k=1.0, glass=1.0):
    """Glass vitrine on a pedestal, bottom-centre at (x, y). draw_inside(c) draws in a 400x300 box centred at (0, -330)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    contact_shadow(c, 0, 8, 460, 60, .45)
    # pedestal
    ped = skia.Rect.MakeXYWH(-200, -170, 400, 170)
    c.drawRect(ped, lin((0, -170), (0, 0), [hexc("#3a2c22"), hexc("#1d1410")]))
    c.drawRect(skia.Rect.MakeXYWH(-215, -180, 430, 22), lin((0, -180), (0, -158), [hexc("#5a4330"), hexc("#2b1e15")]))
    # glow inside case
    box = skia.Rect.MakeXYWH(-200, -500, 400, 320)
    c.drawRect(box, rad((0, -330), 300, [alpha(hexc("#ffe6a8"), .30 * glow), alpha(hexc("#2a3050"), .85)]))
    if draw_inside:
        c.save(); c.clipRect(box); c.translate(0, -330); draw_inside(c); c.restore()
    # spotlight from the top
    c.drawRect(skia.Rect.MakeXYWH(-200, -500, 400, 14), P(alpha(hexc("#fff3c8"), .7 * glow)))
    cone = skia.Path(); cone.moveTo(-60, -486); cone.lineTo(60, -486); cone.lineTo(190, -185); cone.lineTo(-190, -185); cone.close()
    c.drawPath(cone, P(alpha(hexc("#fff3c8"), .08 * glow)))
    # glass + frame
    c.drawRect(box, P(alpha(hexc("#bfe3ff"), .06 * glass)))
    g = skia.Path(); g.moveTo(-170, -490); g.lineTo(-110, -490); g.lineTo(-190, -190); g.lineTo(-200, -190); g.lineTo(-200, -440); g.close()
    c.drawPath(g, P(alpha(skia.ColorWHITE, .10 * glass)))
    c.drawRect(box, P(hexc("#b08a4a"), stroke=8))
    c.drawRect(skia.Rect.MakeXYWH(-210, -512, 420, 16), lin((0, -512), (0, -496), [hexc("#d9b26a"), hexc("#7a5a2a")]))
    if plaque: brass_plaque(c, 0, -85, .78, T, plaque[0], plaque[1], k=plaque_k)
    c.restore()

def brass_plaque(c, x, y, s, T, num, title, k=1.0):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * k, s * k)
    w, h = 520, 170
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2 + 10, w, h), 18, 18), P(alpha(INK, .5), blur=10))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 18, 18), lin((0, -h / 2), (0, h / 2), [hexc("#f3d48a"), hexc("#b07f2e"), hexc("#7a5320")], [0, .55, 1]))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2 + 12, -h / 2 + 12, w - 24, h - 24), 12, 12), P(alpha(hexc("#5a3a12"), .8), stroke=4))
    sh = (math.sin(T * 1.3) * .5 + .5) * w - w / 2
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 18, 18))
    gl = skia.Path(); gl.moveTo(sh - 40, -h / 2); gl.lineTo(sh + 10, -h / 2); gl.lineTo(sh - 40, h / 2); gl.lineTo(sh - 90, h / 2); gl.close()
    c.drawPath(gl, P(alpha(skia.ColorWHITE, .25))); c.restore()
    if num:
        c.drawCircle(-w / 2 + 85, 0, 52, lin((0, -52), (0, 52), [hexc("#3a2410"), hexc("#1c1006")]))
        text(c, num, -w / 2 + 85, 26, 74, fill=GOLD, stroke=None)
        text(c, title, 50, 28, 82 if len(title) < 10 else 66, fill=hexc("#3a2410"), stroke=None)
    else:
        text(c, title, 0, 28, 82, fill=hexc("#3a2410"), stroke=None)
    c.restore()

def flashlight(c, T, x, y, R, a=0.85, soft=.45):
    """Darken the frame except a soft flashlight circle at (x, y)."""
    c.saveLayer(None, None)
    c.drawRect(skia.Rect.MakeWH(W, H), P(alpha(hexc("#03040a"), a)))
    p = P(skia.ColorBLACK); p.setBlendMode(skia.BlendMode.kDstOut)
    p.setShader(skia.GradientShader.MakeRadial((x, y), R, [skia.ColorBLACK, skia.ColorBLACK, skia.ColorTRANSPARENT], [0, 1 - soft, 1]))
    c.drawRect(skia.Rect.MakeWH(W, H), p)
    c.restore()
    c.drawCircle(x, y, R * .95, P(alpha(hexc("#fff2c0"), .06)))

def mini(cid):
    """A tiny living resident drawn inside a display case (for the hall shots)."""
    def f(c, T=1.0):
        if cid == "ch1": chars.pelican(c, 40, 150, .3, T, neck=.6, pouch=.5, water=.4)
        elif cid == "ch2": chars.frog_side(c, 20, 40, .32, T, look=(1, 0), throat=.3)
        elif cid == "ch3": chars.starfish(c, -60, 60, .38, T); chars.clam(c, 80, 90, .34, T)
        elif cid == "ch4": chars.ep12_anteater(c, 0, 120, .32, T, look=(1, .2))
        elif cid == "ch5": chars.ep14_swallower(c, 0, 0, .4, T, belly=.8, swim=.2)
        elif cid == "ch6": chars.ep16_heart(c, 0, 0, 80, T, beat=.5 + .5 * math.sin(T * 6), glow=.6)
    return f

EXHIBITS = ["ch1", "ch2", "ch3", "ch4", "ch5", "ch6"]

def card(c, T, cid, t0, t1):
    """Exhibit card (t0..t1): dolly along the hall to this exhibit's case, plaque pops, push into the glass, white flash."""
    i = EXHIBITS.index(cid); C = ch(cid)
    u = seg(T, t0, t1)
    cam = lerp(-300, 0, ease_out(seg(T, t0, t0 + 1.2)))
    z = lerp(1.0, 2.6, ease_in(seg(T, t1 - 1.1, t1)))
    hall_bg(c, T, cam_x=cam + i * 40, blur=10, cases=0)
    with camera(c, z, W / 2, 470 + 120 * seg(T, t1 - 1.1, t1)):
      for j, dx in ((-1, -620), (1, 620)):
        if 0 <= i + j < 6: display_case(c, W / 2 + dx - cam * .7, 900, .75, T, glow=.35, seed=i + j, draw_inside=lambda cc, k=i + j: mini(EXHIBITS[k])(cc, T))
      pk = back(seg(T, t0 + .35, t0 + .7))
      display_case(c, W / 2 - cam * .7, 960, 1.15, T, glow=.6 + .4 * pulse(T, t0 + .9, .8), seed=i, draw_inside=lambda cc: mini(cid)(cc, T),
                   plaque=(C["num"], C["card"]), plaque_k=pk)
    # the guide's flashlight finds the case
    fx = lerp(W * .2, W / 2, ease_io(seg(T, t0, t0 + .8)))
    flashlight(c, T, fx, 520, lerp(520, 1400, ease_in(seg(T, t1 - .9, t1))), a=.6 * (1 - seg(T, t1 - .5, t1)))
    flash(c, T, t1 - .12, .3, peak=.85)

def title_card(c, T, t0, t1):
    """After the cold open: wide hall, the six cases light up one by one, show title."""
    lit = lambda i: smooth(seg(T, t0 + .25 + i * .3, t0 + .55 + i * .3))
    cam = lerp(80, -40, seg(T, t0, t1))
    hall_bg(c, T, cam_x=cam, blur=8, cases=6, lit=lit, case_draw=lambda cc, i: mini(EXHIBITS[i])(cc, T))
    k = pop(T, t0 + 2.2, .3)
    if k > 0:
        c.save(); c.translate(W / 2, 250); c.scale(k, k)
        text(c, "IMPOSSIBLE", 0, -10, 150, fill=skia.ColorWHITE); text(c, "GULPS", 0, 140, 170, fill=YEL)
        c.restore()
    flash(c, T, t1 - .1, .25, peak=.6)

# ------------------------------------------------------------------ reuse of earlier episodes' pure shot helpers (re-framed for 16:9)
_LEG = {}
def legacy(ep):
    """Import an earlier episode's scenes.py (pure helper functions) once. Under GULP_FMT=16x9 its W/H are 1920x1080."""
    if ep not in _LEG:
        import importlib.util, os, sys
        d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ep)
        sys.path.insert(0, d)
        spec = importlib.util.spec_from_file_location(f"legacy_{ep}", os.path.join(d, "scenes.py"))
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); _LEG[ep] = m
    return _LEG[ep]

def jug(c, x, y, s, T, fill=1.0, a=1.0, label=None, col=None):
    """New prop: a gallon jug (bottom-centre x, y) filling with sea water."""
    col = col or hexc("#3ab7e8")
    c.save(); c.translate(x, y); c.scale(s, s)
    body = skia.Path(); body.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-80, -200, 160, 200), 34, 34))
    neck = skia.Rect.MakeXYWH(-30, -250, 60, 56)
    contact_shadow(c, 0, 4, 170, 26, .35 * a)
    c.drawPath(body, P(alpha(hexc("#dff3ff"), .18 * a)))
    if fill > 0:
        c.save(); c.clipPath(body, doAntiAlias=True)
        lvl = -200 * fill; wob = 6 * math.sin(T * 5) * (1 - fill * .5)
        wp = skia.Path(); wp.moveTo(-90, lvl + wob); wp.quadTo(0, lvl - wob, 90, lvl + wob); wp.lineTo(90, 10); wp.lineTo(-90, 10); wp.close()
        c.drawPath(wp, wp_paint(col, lvl, a))
        c.restore()
    c.drawRect(neck, P(alpha(hexc("#dff3ff"), .25 * a)))
    c.drawPath(body, P(alpha(skia.ColorWHITE, .85 * a), stroke=7)); c.drawRect(neck, P(alpha(skia.ColorWHITE, .85 * a), stroke=6))
    c.drawRect(skia.Rect.MakeXYWH(-36, -270, 72, 22), P(alpha(hexc("#ff7b54"), a)))
    c.drawLine(-50, -170, -50, -40, P(alpha(skia.ColorWHITE, .35 * a), stroke=10))
    c.restore()
    if label: text(c, label, x, y + 70 * s, 54 * s, a=a)

def wp_paint(col, lvl, a):
    p = skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeLinear([(0, lvl), (0, 0)], [alpha(shade(col, .2), .95 * a), alpha(shade(col, -.35), .95 * a)]))
    return p

def altitude(c, x, y0, y1, T, t0, lab="60 FT", a=1.0):
    """New prop: dashed altitude bracket from the bird (y0) down to the sea (y1), label pops."""
    k = ease_out(seg(T, t0, t0 + .5))
    if k <= 0: return
    ye = lerp(y0, y1, k)
    p = P(alpha(skia.ColorWHITE, .85 * a), stroke=6); p.setPathEffect(skia.DashPathEffect.Make([22, 16], -T * 60))
    c.drawLine(x, y0, x, ye, p)
    for yy in (y0, ye): c.drawLine(x - 26, yy, x + 26, yy, P(alpha(skia.ColorWHITE, .9 * a), stroke=7))
    tag(c, lab, x + 150, (y0 + y1) / 2, 64, T, t0 + .25, a=a)

def stopwatch(c, x, y, R, T, k, a=1.0, readout=None):
    """New prop: chrome stopwatch, hand sweeps k (0..1 of a turn), optional readout below."""
    c.save(); c.translate(x, y)
    contact_shadow(c, 0, R * 1.05, R * 1.6, R * .25, .3 * a)
    c.drawRect(skia.Rect.MakeXYWH(-R * .18, -R * 1.32, R * .36, R * .26), P(alpha(hexc("#c9ccd6"), a)))
    c.drawCircle(0, 0, R * 1.08, lin((0, -R), (0, R), [alpha(hexc("#f1f3f8"), a), alpha(hexc("#7d8494"), a)]))
    c.drawCircle(0, 0, R * .9, rad((-R * .3, -R * .3), R * 1.3, [alpha(hexc("#ffffff"), a), alpha(hexc("#d8deea"), a)]))
    for i in range(60):
        ang = i / 60 * 2 * math.pi; L = R * (.14 if i % 5 == 0 else .07)
        c.drawLine(math.sin(ang) * (R * .86 - L), -math.cos(ang) * (R * .86 - L), math.sin(ang) * R * .86, -math.cos(ang) * R * .86,
                   P(alpha(INK, a), stroke=R * (.03 if i % 5 == 0 else .015)))
    sweep = skia.Path(); sweep.moveTo(0, 0); sweep.arcTo(skia.Rect.MakeXYWH(-R * .8, -R * .8, R * 1.6, R * 1.6), -90, 360 * k, False); sweep.close()
    c.drawPath(sweep, P(alpha(RED, .25 * a)))
    ang = k * 2 * math.pi
    c.drawLine(0, 0, math.sin(ang) * R * .78, -math.cos(ang) * R * .78, P(alpha(RED, a), stroke=R * .05))
    c.drawCircle(0, 0, R * .07, P(alpha(INK, a)))
    c.restore()
    if readout: text(c, readout, x, y + R * 1.6, R * .55, fill=YEL, a=a)

def goo(c, x0, y0, x1, y1, T, k, thick=1.0, col=None, seed=0):
    """New prop: stretchy saliva strands between two points (k 0..1 = how stringy/thick)."""
    col = col or hexc("#e9fbff")
    for i in range(4):
        r = rng(seed + i); ox = (r.random() - .5) * 60; sag = 30 + 50 * r.random()
        p = skia.Path(); p.moveTo(x0 + ox, y0); p.quadTo((x0 + x1) / 2 + ox, (y0 + y1) / 2 + sag * (1 + .2 * math.sin(T * 4 + i)), x1 + ox * .5, y1)
        c.drawPath(p, P(alpha(col, .55 * k), stroke=(3 + 7 * thick) * (1 - .3 * i / 4)))

def vial(c, x, y, s, T, fill=.8, fat=0.0, n_fat=12, glow=0.0, a=1.0, seed=0):
    """New prop: a stoppered blood vial; fat 0..1 adds rising golden fat droplets."""
    c.save(); c.translate(x, y); c.scale(s, s)
    body = skia.Path(); body.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-50, -300, 100, 340), 48, 48))
    contact_shadow(c, 0, 50, 140, 26, .35 * a)
    if glow > 0: c.drawCircle(0, -130, 190, P(alpha(GOLD, .25 * glow * a), blur=40))
    c.drawPath(body, P(alpha(hexc("#dff3ff"), .14 * a)))
    c.save(); c.clipPath(body, doAntiAlias=True)
    lvl = 40 - 340 * fill
    c.drawRect(skia.Rect.MakeLTRB(-60, lvl, 60, 50), lin((0, lvl), (0, 40), [alpha(hexc("#e0314a"), a), alpha(hexc("#7a0a1e"), a)]))
    c.drawOval(skia.Rect.MakeXYWH(-50, lvl - 8, 100, 16), P(alpha(hexc("#ff6a7e"), a)))
    for i in range(n_fat):
        r_ = rng(seed + i); u = (r_.random() + T * (.08 + .05 * r_.random())) % 1
        fy = lerp(30, lvl + 20, u); fx = (r_.random() - .5) * 60 + 6 * math.sin(T * 2 + i)
        rr = (5 + 9 * r_.random()) * fat
        if rr > .5 and fy > lvl:
            c.drawCircle(fx, fy, rr, P(alpha(hexc("#ffd86a"), .95 * a))); c.drawCircle(fx - rr * .3, fy - rr * .3, rr * .35, P(alpha(skia.ColorWHITE, .7 * a)))
    c.restore()
    c.drawPath(body, P(alpha(skia.ColorWHITE, .85 * a), stroke=7))
    c.drawLine(-28, -250, -28, -20, P(alpha(skia.ColorWHITE, .35 * a), stroke=10))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-60, -340, 120, 60), 14, 14), lin((0, -340), (0, -280), [alpha(hexc("#6a8aff"), a), alpha(hexc("#2a3a9a"), a)]))
    c.restore()

def jungle_bg(c, T, cam_x=0.0, blur=10, pal=None):
    """New background: moonlit rainforest floor. Far trunks (blurred), mid ferns, foreground leaves; fireflies."""
    pal = pal or dict(top=hexc("#04140e"), mid=hexc("#0b3324"), low=hexc("#020806"), moon=hexc("#bfffe0"), leaf=hexc("#0f4a2c"), floor=hexc("#1a1a0e"))
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [pal["top"], pal["mid"], pal["low"]], [0, .6, 1]))
    c.drawCircle(1500 - cam_x * .05, 220, 110, P(alpha(pal["moon"], .25), blur=40))
    with blurred(c, blur):
        for i in range(9):
            x = (i * 260 - cam_x * .3) % (W + 300) - 150; w_ = 60 + 30 * (i % 3)
            c.drawRect(skia.Rect.MakeXYWH(x, 0, w_, H), lin((x, 0), (x + w_, 0), [shade(pal["mid"], -.2), shade(pal["mid"], -.5)]))
        for i in range(14):
            x = (i * 170 - cam_x * .55) % (W + 300) - 150
            leaf = blob(x, 760 + 30 * (i % 2), 160, 60, n=10, wob=.2, t=T * .3, seed=i, rot=-20 + 12 * (i % 3))
            c.drawPath(leaf, P(shade(pal["leaf"], .05 * (i % 3))))
    c.drawRect(skia.Rect.MakeXYWH(0, 840, W, H - 840), lin((0, 840), (0, H), [shade(pal["floor"], .1), shade(pal["floor"], -.5)]))
    for i in range(18):
        r_ = rng(40 + i); x = (r_.random() * W + T * 12 * (r_.random() - .5)) % W; y = 200 + r_.random() * 600 + 30 * math.sin(T + i)
        c.drawCircle(x, y, 4, P(alpha(hexc("#e8ff9a"), .5 + .5 * math.sin(T * 3 + i)), blur=3))

def jungle_fg(c, T, cam_x=0.0):
    for i in range(3):
        x = (i * 820 - cam_x * 1.3) % (W + 600) - 300
        leaf = blob(x, 1130, 320, 120, n=10, wob=.15, t=T * .4, seed=70 + i, rot=-10 + 20 * i)
        with blurred(c, 6): c.drawPath(leaf, P(hexc("#06200f")))
