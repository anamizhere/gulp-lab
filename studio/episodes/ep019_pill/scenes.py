"""EP19 pill journey: GULP-CAM POV journey (ride along with a capsule), tracked on a calm night-shift mission-control HUD.
Pure functions of T synced to word times. Owner rule (8 Dec): NO narration captions; only sparse labels / numbers / sound words."""
from engine.lib import *
from engine import chars, props
import re

CAPTIONS = False
MBLUR = []
GRAIN = 0.04
VIGNETTE_STRENGTH = 0.55

YEL = hexc("#ffd83a"); RED = hexc("#ff2d3b"); AMB = props.EP19_AMBER; MINT = props.EP19_MINT
TM = {}

def setup(ctx):
    TL = ctx["TL"]; L = TL["lines"]; Wd = TL["words"]
    def wf(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]["s"]
    END = TL["end"]
    TM.update(END=END, **{k: v["s"] for k, v in L.items()}, **{k + "e": v["e"] for k, v in L.items()})
    TM["capsule"] = wf("L1", "capsule"); TM["where"] = wf("L1", "where"); TM["go"] = wf("L1", r"^go")
    TM["muscle"] = wf("L2", "muscle"); TM["squeeze"] = wf("L2", "squeeze"); TM["stomach"] = wf("L2", "stomach")
    TM["there"] = wf("L3", "there"); TM["shell"] = wf("L3", "shell"); TM["breaks"] = wf("L3", "breaks"); TM["dissolves"] = wf("L3", "dissolve")
    TM["most"] = wf("L4", "most"); TM["soak4"] = wf("L4", "soak"); TM["here"] = wf("L4", "here")
    TM["slides"] = wf("L5", "slide"); TM["small"] = wf("L5", "small"); TM["intestine"] = wf("L5", "intestine")
    TM["velvety"] = wf("L6", "velvet"); TM["lining6"] = wf("L6", "lining"); TM["soaks"] = wf("L6", "soak"); TM["up"] = wf("L6", r"^up")
    TM["thirty"] = wf("L7", "thirty"); TM["square"] = wf("L7", "square"); TM["metres"] = wf("L7", "met")
    TM["blood8"] = wf("L8", "blood"); TM["liver8"] = wf("L8", "liver"); TM["first"] = wf("L8", "first")
    TM["changes"] = wf("L9", "change"); TM["rest"] = wf("L9", "rest"); TM["tours"] = wf("L9", "tour"); TM["body"] = wf("L9", "body")
    TM["little"] = wf("L10", "little"); TM["gulp"] = wf("L10", "gulp")
    TM["loop"] = TM["gulp"] + .02                  # the new capsule is gulped -> cut into shot A at negative time -> seamless loop
    TM["pre"] = TM["loop"] - END
    TM["payoff"] = TM["soaks"]                     # GULP sting: the velvet lining gulps the medicine
    MBLUR[:] = [(TM["L2"] - .1, TM["L2"] + .12, 3), (TM["there"] - .15, TM["there"] + .2, 3), (TM["L5"] - .1, TM["L6"] - .05, 4),
                (TM["L8"] - .1, TM["L8"] + .12, 3), (TM["loop"] - .1, TM["loop"] + .12, 3)]

# ---------------------------------------------------------------- helpers
def label(c, T, t0, s, x, y, size=120, fill=skia.ColorWHITE, out_t=None, rot=-4, name="LilitaOne-Regular.ttf"):
    sc = pop(T, t0, .25, out_t)
    if sc > 0: text(c, s, x, y, size, fill=fill, scale=sc, rot=rot, name=name)

def approx_path(x, y, w):
    """'about' sign drawn as two wavy strokes (Lilita One has no approx glyph)."""
    for dy in (-w * .22, w * .22):
        pts = [(x - w / 2 + w * i / 8, y + dy + w * .12 * math.sin(i / 8 * 2 * math.pi)) for i in range(9)]
        p = smooth_path(pts, closed=False)
        c_ = None
        yield p

def draw_approx(c, x, y, w, sc=1.0, col=None):
    if sc <= 0: return
    c.save(); c.translate(x, y); c.scale(sc, sc)
    for p in approx_path(0, 0, w):
        c.drawPath(p, P(hexc("#14121c"), stroke=w * .32)); c.drawPath(p, P(col or YEL, stroke=w * .14))
    c.restore()

def particles_burst(c, T, t0, cx, cy, n=36, spread=420, fall=1.0, fade_t=None, seed=3, r=16, changed_fn=None):
    """medicine grains bursting out of the opened capsule, then drifting down and fading (dissolving)."""
    if T < t0: return
    R = rng(seed); u = T - t0
    for i in range(n):
        an = R.random() * 2 * math.pi; sp = spread * (.35 + .65 * R.random()); rr = r * (.6 + .6 * R.random())
        k = 1 - math.exp(-u * 3.2)
        x = cx + math.cos(an) * sp * k + 14 * math.sin(T * 2 + i)
        y = cy + math.sin(an) * sp * k * .6 + fall * 90 * u * u
        a = 1.0
        if fade_t is not None: a = 1 - seg(T, fade_t, fade_t + .6 + .5 * R.random())
        if a > 0: chars.ep19_particle(c, x, y, rr * (.4 + .6 * a), T, a=a, seed=i)

# ---------------------------------------------------------------- A: GULP-CAM POV, the capsule falling down the throat (frame 0 + loop shot)
def shot_A(c, T):
    props.ep19_tunnel(c, T, props.EP19_PAL_THROAT, z=1.6 * T + 3, vp=(540, 880), blur=5)
    speed_lines(c, T, 540, 880, n=22, r0=420, r1=1400, color=hexc("#ffc0d0"), a=.35, seed=8)
    z = lerp(1.0, 1.08, smooth(seg(T, TM["pre"], TM["L2"])))
    with camera(c, z, 540, 1000):
        rot = -14 + 10 * math.sin(T * 1.9) + 6 * math.sin(T * 3.3)
        chars.ep19_capsule(c, 540 + 30 * math.sin(T * 1.3), 1020 + 22 * math.sin(T * 2.2), 1.45, T, rot=rot, look=(.1, -.8),
                           worried=.7, mood=.4, wob=1.0, glow=.35)
    props.ep19_hud(c, T, depth=8.0 + 4.1 * T, stage=0)
    a = 1 - seg(T, 2.1, 2.4)
    s = pop(T, -0.3, .3) if T < 0 else 1.0
    if T >= -0.3 and a > 0:
        text(c, "WHERE DOES", W / 2, 420, 120, fill=skia.ColorWHITE, name="Bangers-Regular.ttf", scale=s, a=a, rot=-4)
        text(c, "IT GO?", W / 2, 560, 160, fill=YEL, name="Bangers-Regular.ttf", scale=s * (1 + .02 * math.sin(T * 6)), a=a, rot=-4)

# ---------------------------------------------------------------- B: cut-away: muscle waves squeeze it down
def shot_B(c, T):
    t0, t1 = TM["L2"], TM["L3"]
    u = seg(T, t0, t1)
    cap_y = lerp(520, 1500, ease_io(u)); wave = cap_y - 290 + 30 * math.sin(T * 8)
    with camera(c, 1.45, 540, lerp(cap_y - 120, cap_y - 60, u)):
        props.ep19_oesophagus(c, T, wave, cap_y, y0=cap_y - 1400, y1=cap_y + 1400)
        chars.ep19_capsule(c, 540, cap_y, .62, T, rot=90, squash=.4 + .3 * math.sin(T * 9), look=(0, .9), worried=.3, mood=.6)
        for sgn in (-1, 1):                                    # muscle squeeze: red arrows on the ring
            red_arrow(c, 540 + sgn * 330, wave - 40, 540 + sgn * 170, wave, T, TM["squeeze"] - .1, sw=10)
    props.ep19_hud(c, T, stage=0)
    label(c, T, TM["squeeze"] - .05, "SQUEEZE!", 600, 440, 140, fill=YEL, name="Bangers-Regular.ttf", rot=-5)
    flash(c, T, t0, .1)

# ---------------------------------------------------------------- C: stomach splashdown, the shell breaks open, the medicine dissolves
POOL = 1260
def cap_C(T):
    td = TM["there"] + .15
    if T < td: y = lerp(-260, POOL - 40, ease_in(seg(T, TM["L3"] - .15, td)))
    else: y = POOL - 40 + 28 * math.exp(-(T - td) * 3) * math.sin((T - td) * 14) + 8 * math.sin(T * 2.4)
    return 540 + 20 * math.sin(T * 1.4), y
def shot_C(c, T):
    td = TM["there"] + .15; tb = TM["breaks"] - .05
    dis = seg(T, TM["dissolves"], TM["L3e"] + .4)
    props.ep19_stomach_bg(c, T, slosh=.6 * math.exp(-max(0, T - td) * 2) if T > td else 0, pool_y=POOL)
    if dis > 0: c.drawRect(skia.Rect.MakeLTRB(0, POOL - 30, W, H), P(alpha(MINT, .22 * dis), blur=40))
    x, y = cap_C(T)
    if T > td:                                                 # splash droplets
        u = T - td
        for i in range(14):
            an = math.pi * (1.1 + .8 * i / 13); v = 700 + 200 * (i % 3)
            px, py = x + math.cos(an) * v * u, POOL - 20 + math.sin(an) * v * u + 1400 * u * u
            if py < POOL + 10 and u < .8: c.drawCircle(px, py, 13, P(alpha(hexc("#e8f4a0"), .9)))
    with camera(c, 1.0 + .08 * smooth(seg(T, tb, tb + .5)), x, y):
        chars.ep19_capsule(c, x, y, 1.15, T, rot=-6 + 4 * math.sin(T * 2), open_=seg(T, tb, tb + .35), look=(0, .6), mood=.3, wob=.6)
        particles_burst(c, T, tb + .05, x, y, n=40, spread=440, fade_t=TM["dissolves"])
    props.ep19_hud(c, T, stage=1)
    label(c, T, TM["there"] + .1, "SPLASH!", 540, 440, 130, fill=skia.ColorWHITE, name="Bangers-Regular.ttf", out_t=tb - .1)
    label(c, T, tb, "FIZZ!", 540, 460, 170, fill=YEL, name="Bangers-Regular.ttf", rot=-6)
    flash(c, T, tb, .1)

# ---------------------------------------------------------------- D: most of it doesn't soak in here (absorbed gauge barely moves)
def shot_D(c, T):
    t0 = TM["L4"]
    props.ep19_stomach_bg(c, T, pool_y=1520, blur=14)
    c.drawRect(skia.Rect.MakeLTRB(0, 1480, W, H), P(alpha(MINT, .2), blur=40))
    R = rng(11)
    for i in range(16):                                        # grains drift to the wall and bounce back off the thick mucus
        ph = (T * .7 + R.random()) % 1; bx = 860 + 60 * R.random()
        x = 300 + (bx - 300) * math.sin(math.pi * ph); y = 760 + 640 * R.random() + 30 * math.sin(T + i)
        chars.ep19_particle(c, x, y, 14, T)
    c.drawRect(skia.Rect.MakeLTRB(900, 0, W, H), lin((900, 0), (W, 0), [alpha(hexc("#ffd0e0"), .0), alpha(hexc("#ffd0e0"), .35)]))
    k = back(seg(T, t0 - .05, t0 + .3))
    v = .06 + .03 * seg(T, t0, TM["here"] + .3)
    if k > 0:
        c.save(); c.translate(540, 1000); c.scale(k, k); c.translate(-540, -1000)
        props.ep19_gauge(c, 540, 1040, 230, v, T)
        c.restore()
        red_ring(c, 540, 960, 330, T, TM["soak4"] - .1, sw=12)
    props.ep19_hud(c, T, stage=1)
    label(c, T, TM["here"] - .1, "LOW", 540, 1260, 150, fill=YEL, name="Bangers-Regular.ttf", rot=-4)

# ---------------------------------------------------------------- E: whip into the small intestine (POV ride with the medicine)
def shot_E(c, T):
    t0 = TM["L5"]; u = T - t0
    props.ep19_gut_bg(c, T, flow=3.2 * u + 1.2 * u * u, blur=8)
    speed_lines(c, T, 540, 860, n=30, r0=300, r1=1400, color=hexc("#ffd0dc"), a=.5, seed=4)
    R = rng(5)
    for i in range(18):                                        # grains racing ahead into the tunnel
        ph = (u * .9 + R.random()) % 1; an = R.random() * 2 * math.pi; d = 520 * (1 - ph) + 60
        chars.ep19_particle(c, 540 + math.cos(an) * d, 860 + math.sin(an) * d * 1.2, 8 + 18 * (1 - ph), T, a=clamp(ph * 3))
    props.ep19_hud(c, T, stage=2)
    flash(c, T, t0, .1)

# ---------------------------------------------------------------- F: the velvet lining soaks it up (payoff GULP)
def vill_rows():
    rows = []
    for r_, (y, h, w, n, blur) in enumerate([(1180, 300, 70, 11, 6), (1500, 470, 104, 8, 0), (1960, 640, 150, 6, 0)]):
        rows.append([(-60 + (W + 120) * (i + .5 * (r_ % 2)) / (n - 1), y, h, w, blur, r_ * 20 + i) for i in range(n)])
    return rows
ROWS = vill_rows()
HERO = (ROWS[1][3][0], ROWS[1][3][1], ROWS[1][3][2], ROWS[1][3][3])        # the ringed villus
def shot_F(c, T):
    t0 = TM["L6"]; tp = TM["payoff"]
    props.ep19_gut_bg(c, T, flow=.3 * T, blur=14, lit=seg(T, tp, tp + .4))
    z = lerp(1.0, 1.12, smooth(seg(T, t0, TM["L7"])))
    hx, hy, hh, hw = HERO
    with camera(c, z, hx, hy - hh * .7):
        for ri, row in enumerate(ROWS):
            def draw_row():
                for (x, y, h, w, bl, sd) in row:
                    hero = ri == 1 and abs(x - hx) < 1
                    soak = seg(T, t0 + .2 + (sd % 7) * .12, t0 + 1.2 + (sd % 7) * .12) * .22
                    g = seg(T, tp - .05, tp + .45) if hero else 0
                    if hero: soak = max(soak, seg(T, tp, tp + .6))
                    chars.ep19_villus(c, x, y, h, w, T, sway=math.sin(T * 1.6 + sd * .7), soak=soak, seed=sd, gulp=g, lit=g)
            if row[0][4] > 0:
                with blurred(c, row[0][4]): draw_row()
            else: draw_row()
            if ri == 1:                                         # grains drifting down onto the mid row
                R = rng(21)
                for i in range(14):
                    tt = t0 - .3 + i * .1; ph = clamp((T - tt) / 1.1)
                    if 0 < ph < 1:
                        x = -40 + 1160 * R.random(); y = lerp(300, 1100, ph)
                        chars.ep19_particle(c, x, y, 15, T, a=1 - ph ** 6)
                gp = clamp((T - (tp - .7)) / .7)                # the hero grain lands in the hero villus at the payoff
                if gp < 1:
                    chars.ep19_particle(c, hx + 20 * math.sin(T * 3) * (1 - gp), lerp(600, hy - hh + 20, ease_in(gp)), 20, T)
        red_ring(c, hx, hy - hh * .62, hw * 1.15, T, TM["velvety"] - .05, sw=11)
        red_arrow(c, hx + 300, hy - hh - 220, hx + hw * .6, hy - hh * .9, T, TM["velvety"] + .1, sw=12)
    props.ep19_hud(c, T, stage=2)
    label(c, T, tp - .02, "GULP!", 540, 470, 200, fill=YEL, name="Bangers-Regular.ttf", rot=-6)
    sx, sy = shake(T, tp, .3, 10)
    flash(c, T, tp, .12)

# ---------------------------------------------------------------- G: number slam: about 30 square metres (floor-plan tiles)
def shot_G(c, T):
    t0 = TM["L7"]; th = TM["thirty"]
    props.ep19_gut_bg(c, T, flow=.2 * T, blur=18)
    c.drawRect(skia.Rect.MakeWH(W, H), P(alpha(props.EP19_NAVY, .55)))
    for gx in range(0, W + 1, 90): c.drawLine(gx, 0, gx, H, P(alpha(MINT, .06), stroke=2))
    sx, sy = shake(T, th, .35, 16)
    k = ease_out(seg(T, t0 - .05, TM["metres"] + .3))
    with camera(c, 1.0 + .05 * smooth(seg(T, t0, TM["L8"])), 540 - sx, 1080 - sy):
        props.ep19_floor_grid(c, 540, 1120, k, T, cell=132)
        chars.ep19_capsule(c, 860, 1460, .14, T, rot=-10, look=(-.6, -.5))         # a capsule for scale, tiny on the floor plan
    sc = pop(T, th - .05, .28)
    if sc > 0:
        draw_approx(c, 230, 440, 110, sc)
        text(c, "30 m²", 600, 500, 210, fill=YEL, scale=sc, rot=-4)
    props.ep19_hud(c, T, stage=2, cam_a=0)
    flash(c, T, th, .12)

# ---------------------------------------------------------------- H: twist: the blood takes it to the liver FIRST (route map)
MAPX, MAPY, MAPS = 560, 1080, 1.05
def shot_H(c, T):
    t0 = TM["L8"]; tl = TM["liver8"]
    k = lerp(.56, .83, ease_io(seg(T, t0 + .1, tl + .1)))
    z = lerp(1.0, 1.35, smooth(seg(T, tl - .2, TM["L9"])))
    R = props.ep19_route_pts(MAPX, MAPY, MAPS); lx, ly = R["liver"]
    with camera(c, z, lerp(MAPX, lx, smooth(seg(T, tl - .2, TM["L9"]))), lerp(MAPY, ly, smooth(seg(T, tl - .2, TM["L9"])))):
        props.ep19_body_map(c, MAPX, MAPY, MAPS, T, k_route=k, liver_hi=seg(T, tl - .1, tl + .2), gut_hi=1 - seg(T, t0, t0 + .6))
        red_ring(c, lx, ly, 190, T, tl, sw=10)
    props.ep19_hud(c, T, stage=3, cam_a=0)
    label(c, T, tl - .05, "LIVER", 540, 420, 170, fill=skia.ColorWHITE, name="Bangers-Regular.ttf", rot=-4)
    label(c, T, TM["first"] - .05, "1ST!", 820, 560, 150, fill=YEL, name="Bangers-Regular.ttf", rot=8)
    flash(c, T, TM["first"], .1)

# ---------------------------------------------------------------- I: the liver changes some; the rest tours the body
def shot_I(c, T):
    t0 = TM["L9"]; tr = TM["rest"] - .05
    if T < tr:
        c.drawRect(skia.Rect.MakeWH(W, H), rad((540, 1000), 1300, [hexc("#3a1428"), hexc("#14060e")]))
        with blurred(c, 12):
            for k in range(6): c.drawCircle(100 + k * 200, 400 + 260 * (k % 3), 160, P(alpha(hexc("#6a2040"), .5)))
        scan = (T - t0) * 1.4 % 1
        chars.ep19_liver(c, 540, 1080, 1.25, T, look=(.6 * math.sin(T * 2), .2), scan=scan, scan_on=1, mood=.6)
        bx = 540 + 1.25 * lerp(-330, 350, scan)
        R = rng(31)
        for i in range(12):                                    # grains pass through the scanner; some come out changed
            ph = ((T - t0) * .55 + i / 12) % 1; x = lerp(-60, W + 60, ph); y = 1250 + 120 * math.sin(i * 1.7) + 20 * math.sin(T * 3 + i)
            ch = 1.0 if (i % 3 == 0 and x > bx - 40 and T > TM["changes"] - .1) or (i % 3 == 0 and x > 900) else 0.0
            chars.ep19_particle(c, x, y, 20, T, changed=ch)
        label(c, T, TM["changes"] - .05, "CHANGED", 540, 470, 130, fill=hexc("#c9b2e8"), rot=-4)
        props.ep19_hud(c, T, stage=3)
    else:
        sp = ease_out(seg(T, tr, TM["body"] + .4))
        props.ep19_body_map(c, MAPX, MAPY, MAPS, T, k_route=1.0, spread=sp)
        props.ep19_hud(c, T, stage=4, cam_a=0)
        flash(c, T, tr, .08)

# ---------------------------------------------------------------- J: a new capsule, one little gulp (zoom into the mouth -> loop)
def shot_J(c, T):
    t0 = TM["L10"]; tg = TM["gulp"]
    R = props.ep19_route_pts(MAPX, MAPY, MAPS); mx, my = R["mouth"]
    z = lerp(1.0, 3.4, ease_in(seg(T, t0, tg + .05)))
    with camera(c, z, lerp(MAPX, mx, smooth(seg(T, t0, tg))), lerp(MAPY, my, smooth(seg(T, t0, tg)))):
        props.ep19_body_map(c, MAPX, MAPY, MAPS, T, k_route=0.0, spread=1 - seg(T, t0, t0 + .5))
        u = ease_in(seg(T, t0 + .1, tg))
        chars.ep19_capsule(c, mx + 4, lerp(my - 300, my, u), .18, T, rot=lerp(-30, 90, u), look=(0, .8), a=1 - seg(T, tg - .05, tg))
    props.ep19_hud(c, T, stage=0, cam_a=seg(T, t0, t0 + .3))

# ---------------------------------------------------------------- timeline
def draw(c, T, ctx):
    if T < TM["L2"] - .02 or T >= TM["loop"]:
        shot_A(c, T - TM["END"] if T >= TM["loop"] else T)
    elif T < TM["L3"] - .05: shot_B(c, T)
    elif T < TM["L4"] - .05: shot_C(c, T)
    elif T < TM["L5"] - .05: shot_D(c, T)
    elif T < TM["L6"] - .05: shot_E(c, T)
    elif T < TM["L7"] - .05: shot_F(c, T)
    elif T < TM["L8"] - .05: shot_G(c, T)
    elif T < TM["L9"] - .05: shot_H(c, T)
    elif T < TM["L10"] - .05: shot_I(c, T)
    else: shot_J(c, T)
