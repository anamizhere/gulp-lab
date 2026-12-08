"""EP06 Pelican: slow-mo replay (telestrator). Shots are pure functions of T synced to word times."""
from engine.lib import *
from engine import chars, props
import re

CAPTION_HIDE = []          # filled in setup()
CAPTION_KEYS = ("pelican", "fish", "slow-mo", "sixty", "splash", "balloons", "three", "freeze", "drains", "gull", "gulp", "chew", "next")
MBLUR = []
GRAIN = 0.045
VIGNETTE_STRENGTH = 0.5

PAL_A = dict(top=hexc("#1d2b64"), mid=hexc("#f4845f"), low=hexc("#f7b267"), sea=hexc("#2a6f97"), sea2=hexc("#0b2545"), glow=hexc("#ffd6a5"))
PAL_C = dict(top=hexc("#0d3b66"), mid=hexc("#3aa6d0"), low=hexc("#bde0fe"), sea=hexc("#1b6ca8"), sea2=hexc("#062a4a"), glow=hexc("#fff3c4"))
PAL_D = dict(top=hexc("#1fa2c9"), mid=hexc("#0b5d84"), low=hexc("#052a44"))
PAL_G = dict(top=hexc("#12355b"), mid=hexc("#ff9f1c"), low=hexc("#ffbf69"), sea=hexc("#1d5c7a"), sea2=hexc("#08263a"), glow=hexc("#ffe8c2"))
PAL_I = dict(top=hexc("#2b2d42"), mid=hexc("#8d5a97"), low=hexc("#f2a65a"), sea=hexc("#355c7d"), sea2=hexc("#14213d"), glow=hexc("#ffd3a1"))
PAL_K = dict(top=hexc("#240046"), mid=hexc("#9d4edd"), low=hexc("#ff9e00"), sea=hexc("#3c096c"), sea2=hexc("#10002b"), glow=hexc("#ffd166"))
PAL_L = dict(top=hexc("#003049"), mid=hexc("#2a9d8f"), low=hexc("#e9c46a"), sea=hexc("#1d5e6e"), sea2=hexc("#04202c"), glow=hexc("#fff1c1"))

TM = {}

def setup(ctx):
    TL = ctx["TL"]; L = TL["lines"]; Wd = TL["words"]
    def ws(lid, i): return [w for w in Wd if w["line"] == lid][i]["s"]
    def wfind(lid, pat):
        for w in Wd:
            if w["line"] == lid and re.search(pat, w["w"], re.I): return w["s"]
        return L[lid]["s"]
    END = TL["end"]
    TM.update(END=END, **{k: v["s"] for k, v in L.items()}, **{k + "e": v["e"] for k, v in L.items()})
    TM["splash"] = wfind("L3", "splash"); TM["gal"] = wfind("L4", "three"); TM["x3"] = wfind("L5", "three")
    TM["gull"] = wfind("L9", "gull"); TM["gulp"] = wfind("L10", "gulp"); TM["back"] = wfind("L10", "back")
    TM["chew"] = wfind("L11", "chew"); TM["loop"] = END - 0.75
    CAPTION_HIDE[:] = [(TM["gal"] - .05, TM["L5"] - .05), (TM["x3"] - .05, TM["L5e"] + .1), (TM["gulp"] - .05, TM["gulp"] + 1.0),
                       (TM["chew"] - .3, TM["L11e"] + .25), (TM["splash"] - .05, TM["splash"] + .6), (-1, TM["L1"] + 0.01)]
    MBLUR[:] = [(TM["L3"], TM["splash"] + .1, 4), (TM["L8"] + .05, TM["L8"] + .45, 4), (TM["loop"] - .05, TM["loop"] + .2, 4)]

# world: pelican waterline at (0,0), s=1. Useful world points (neck .9, head level):
HEAD = (240, -618); POUCH = (565, -300)

def water_scene(c, T, pal, cam, pel, fg_wave=True, wave_y=40, blur=9):
    """Draw sky/sea bg, pelican with pose dict, foreground waves, all under camera cam=(zoom,cx,cy,rot,dx,dy)."""
    z, cx, cy = cam[:3]; rot = cam[3] if len(cam) > 3 else 0; dx = cam[4] if len(cam) > 4 else 0; dy = cam[5] if len(cam) > 5 else 0
    props.sky_sea(c, T, pal, horizon=1050 - cy * 0.15, cam_y=0, blur=blur)
    with camera(c, z, cx, cy, rot, dx, dy):
        props.waves(c, T * .7, -70, pal["sea"], amp=18, wl=320, a=.6, foam=False, h=2400, x0=-3000, x1=3000)
        contact_shadow(c, -150, 10, 760, 60, .3)
        chars.pelican(c, 0, 0, 1.0, T, **pel)
        if fg_wave: props.waves(c, T, wave_y, pal["sea"], amp=22, wl=280, a=.92, h=2400, x0=-3000, x1=3000)
    r = rng(3)
    for i in range(10):  # foreground spray specks (parallax, unblurred)
        x = (r.random() * W + T * 60) % W; y = 1500 + r.random() * 300 - 40 * math.sin(T + i)
        c.drawCircle(x, y, 4 + 6 * r.random(), P(alpha(skia.ColorWHITE, .35), blur=2))

# ---------------------------------------------------------------- A: hook close-up (valid for negative T)
def shot_A(c, T):
    k = smooth(seg(T, -0.75, 0.05))
    z = lerp(1.05, 1.38, k) + 0.03 * max(T, 0)
    fill = lerp(0.6, 1.0, ease_out(seg(T, -0.75, 0.0)))
    pel = dict(neck=0.9, head_rot=-3 + 2 * math.sin(T * 2), pouch=fill, water=0.85, fish_u=0.35 + 0.05 * math.sin(T * 3),
               fish_wig=1.6, drain=0.9, look=(0.6, 0.5), n_fish=1, fish_scale=1.15)
    water_scene(c, T, PAL_A, (z, 430, -420, 0, 0, 40), pel)
    # hook text, top third, gone by 2.4 s
    a = 1 - seg(T, 2.1, 2.4)
    if a > 0 and T >= -0.01:
        n = 3 if T < 0.9 else 2 if T < 1.8 else 1
        s = pop(T, -0.2 if n == 3 else (0.9 if n == 2 else 1.8), .2)
        text(c, "GULP IN", W / 2 - 90, 330, 120, fill=skia.ColorWHITE, a=a)
        text(c, f"{n}...", W / 2 + 250, 330, 140, fill=hexc("#ffd83a"), scale=s, a=a)
    if T < 0:  # whip into the loop: streaks
        props_whip(c, 1 - seg(T, -0.75, -0.45))

def props_whip(c, k):
    if k <= 0: return
    r = rng(17)
    for i in range(30):
        y = r.random() * H; L = 300 + 600 * r.random()
        x = (r.random() * W * 1.5) - 200
        c.drawLine(x, y, x + L, y, P(alpha(skia.ColorWHITE, .5 * k), stroke=4 + 10 * r.random()))

# ---------------------------------------------------------------- B + C: replay rewind, then the dive
def dive_world(c, T, u, pal, rewind=False):
    """u: 0 (high in sky) .. 1 (hits water). Camera follows the bird."""
    by = lerp(-1900, -150, ease_in(u)); bx = lerp(-380, 120, u)
    cam_y = lerp(by + 200, -380, seg(u, .75, 1))
    props.sky_sea(c, T, pal, horizon=lerp(2400, 1250, seg(u, .4, 1)), blur=10, sun=(260, 520))
    with camera(c, 0.82, bx + 150, cam_y, 0, 0, 0):
        props.waves(c, T, 0, pal["sea"], amp=20, a=.95, h=3000, x0=-3000, x1=3000)
        if u < 1:
            chars.pelican_dive(c, bx, by, 1.0, T, angle=lerp(58, 72, u))
    if u > 0.05 and u < 1:
        speed_lines(c, T, W / 2, H * .45, n=26, r0=420, a=.5 * seg(u, .05, .3))

def shot_B(c, T):
    t0, t1 = TM["L2"] - .1, TM["L3"]
    u = 1 - ease_io(seg(T, t0 + .1, t1))          # rewinding: from water back up to the sky
    dive_world(c, T, u, PAL_C, rewind=True)
    c.drawRect(skia.Rect.MakeWH(W, H), P(alpha(hexc("#1a1030"), .25)))
    props.scanlines(c, .12, T * 120)
    jitter = 6 * math.sin(T * 90)
    c.drawRect(skia.Rect.MakeXYWH(0, (T * 900) % H, W, 30), P(alpha(skia.ColorWHITE, .12)))
    props.rewind_icon(c, 230 + jitter, 300, 1.2)
    props.replay_banner(c, T, t0, t1 - .25, "REPLAY", y=560)

def shot_C(c, T):
    t0, ts = TM["L3"], TM["splash"]
    u = seg(T, t0, ts)
    dive_world(c, T, u, PAL_C)
    if T >= ts:
        with camera(c, 0.82, 120 + 150, -380):
            props.splash(c, T, ts, 330, -20, 1.6)
        props.sound_word(c, T, ts, "SPLASH!", W / 2, 560, 210, color=hexc("#bfefff"), t_out=ts + .8)
        flash(c, T, ts, .16)
    if T < ts:
        text(c, "60 FT", 300, 1560, 110, fill=hexc("#ffd83a"), scale=pop(T, wfirst("L3", "sixty"), .2), rot=-6)
        # telestrator dotted trajectory
        marker_stroke(c, [(220, 260), (420, 700), (560, 1250)], T, t0 + .1, .8, sw=8)

def wfirst(lid, pat):
    return TM.get("_" + lid + pat) or TM[lid] + 0.9

# ---------------------------------------------------------------- D: pouch balloons (underwater cutaway)
def shot_D(c, T):
    t0 = TM["L4"]; k = ease_out(seg(T, t0, TM["gal"] + .2))
    props.underwater(c, T, PAL_D)
    with camera(c, 1.05 + 0.08 * seg(T, t0, TM["L5"]), POUCH[0] - 80, POUCH[1] + 60):
        chars.pelican(c, 0, 0, 1.0, T, neck=0.9, head_rot=8 - 8 * k, pouch=lerp(0.15, 1.0, k), water=lerp(.2, .95, k),
                      fish_u=0.3, fish_wig=2.0, look=(0.8, 0.6), bill_open=lerp(0.6, 0.2, k), fish_scale=1.15)
    # surface line at the top
    props.waves(c, T, 150, hexc("#7fd3f0"), amp=12, a=.35, foam=True, h=-300)
    if props.number_slam(c, T, TM["gal"], "UP TO 11 L", "3 GALLONS", y=520, t_out=TM["L5"] - .1, size=170):
        x, y = shake(T, TM["gal"], .3, 18)
    flash(c, T, TM["gal"], .12, peak=.45)

# ---------------------------------------------------------------- E: GULP-CAM stomach comparison (x-ray)
STOM = (-120, -150)
def shot_E(c, T):
    t0 = TM["L5"]
    props.xray_bg(c, T)
    with camera(c, 0.66, 120, -330, 0, 0, 60):
        chars.pelican(c, 0, 0, 1.0, T, xray=True, neck=0.9, pouch=1.0, water=.6, fish_u=.35)
        # the stomach (small) glowing inside the body
        sx, sy = STOM
        c.drawPath(blob(sx, sy, 95, 70, n=10, wob=.06, t=T), P(alpha(hexc("#ff8fb1"), .55)))
        c.drawPath(blob(sx, sy, 95, 70, n=10, wob=.06, t=T), P(hexc("#ffd1e0"), stroke=6))
        red_ring(c, sx, sy, 135, T, t0 + .15)
        # three stomach-copies fly into the pouch
        for i in range(3):
            ti = TM["x3"] + i * .18; k = back(seg(T, ti, ti + .35))
            if k <= 0: continue
            tx, ty = 470 + (i - 1) * 190, -330 + (i % 2) * 120
            x, y = lerp(sx, tx, k), lerp(sy, ty, k) - 160 * math.sin(math.pi * clamp(k))
            c.drawPath(blob(x, y, 80, 60, n=10), P(alpha(hexc("#ff8fb1"), .6)))
            c.drawPath(blob(x, y, 80, 60, n=10), P(hexc("#ffd1e0"), stroke=5))
    props.gulpcam_frame(c, T)
    text(c, "STOMACH", 260, 1500, 58, fill=hexc("#ffd1e0"), scale=pop(T, t0 + .3, .2))
    props.number_slam(c, T, TM["x3"] + .1, "3x", "THE STOMACH", y=600, color=hexc("#ffd83a"), t_out=TM["L6"] - .05, size=260)

# ---------------------------------------------------------------- F: freeze-frame telestrator, G: drain
def pelican_full_pose(T, tip=0.0, drain=0.0, pouch=1.0, water=.9):
    return dict(neck=0.85, head_rot=lerp(0, 24, tip), pouch=pouch, water=water, fish_u=.4, fish_wig=1.2, drain=drain, look=(.7, .5), fish_scale=1.15)

def desat(c, amount):
    m = [0.2126 + .7874 * (1 - amount), .7152 * amount, .0722 * amount, 0, 0,
         .2126 * amount, .7152 + .2848 * (1 - amount), .0722 * amount, 0, 0,
         .2126 * amount, .7152 * amount, .0722 + .9278 * (1 - amount), 0, 0, 0, 0, 0, 1, 0]
    p = skia.Paint(); p.setColorFilter(skia.ColorFilters.Matrix(m)); return p

def shot_F(c, T):
    t0, t1 = TM["L6"], TM["L7"]
    Tf = t0  # frozen time
    c.saveLayer(None, desat(c, .65 * seg(T, t0, t0 + .15)))
    water_scene(c, Tf, PAL_G, (1.2, POUCH[0] - 60, POUCH[1] - 40), pelican_full_pose(Tf))
    c.restore()
    flash(c, T, t0, .12, peak=.5)
    props.pause_icon(c, 160, 310, 1.0, a=seg(T, t0, t0 + .1))
    text(c, "FREEZE", 230, 340, 70, align="l", a=seg(T, t0, t0 + .1))
    # telestrator: circle the fish, underline the water, arrows
    pts = [(560 + 230 * math.cos(a), 960 + 150 * math.sin(a)) for a in [i * .45 for i in range(16)]]
    marker_stroke(c, pts, T, t0 + .35, .5)
    text(c, "FISH", 560, 760, 72, fill=hexc("#ffe14d"), scale=pop(T, t0 + .5, .2))
    marker_stroke(c, [(220, 1130), (500, 1110), (800, 1135), (980, 1105)], T, TM["L6"] + 1.2, .45, color=hexc("#7fe3ff"))
    text(c, "WATER", 860, 1220, 64, fill=hexc("#7fe3ff"), scale=pop(T, TM["L6"] + 1.4, .2))

def shot_G(c, T):
    t0, t1 = TM["L7"], TM["L8"]
    k = ease_io(seg(T, t0 + .15, t1 - .1))
    pose = pelican_full_pose(T, tip=k, drain=seg(T, t0 + .3, t0 + .6) * (1 - seg(T, t1 - .2, t1)),
                             pouch=lerp(1.0, .5, k), water=lerp(.9, .08, k))
    water_scene(c, T, PAL_G, (1.1, POUCH[0] - 60, POUCH[1] - 10), pose)
    # telestrator flow arrows (water out)
    for i, x in enumerate((330, 560, 790)):
        red_arrow(c, x, 1180, x + 30, 1440, T, t0 + .5 + i * .12, sw=11, color=hexc("#7fe3ff"))
    red_ring(c, 470, 980, 210, T, t0 + .2)

# ---------------------------------------------------------------- H/I: the gull twist
def head_top_world(head_rot, neck=0.85, up=150):
    ext = neck; hx, hy = lerp(150, 250, ext), lerp(-420, -640, ext)
    a = math.radians(head_rot)
    lx, ly = -10, -up
    return hx + lx * math.cos(a) - ly * math.sin(a), hy + lx * math.sin(a) + ly * math.cos(a)

def gull_scene(c, T, pal, tip, pouch, swallow_u=None, gull_state="sit", gl=0.0, look=(.7, -.8), lid=0.0):
    pose = dict(neck=0.85, head_rot=tip, pouch=pouch, water=0.1, fish_u=.45 if swallow_u is None else None, fish_wig=1.5, look=look, lid=lid,
                swallow={"u": swallow_u, "scale": 1.0} if swallow_u is not None else None, fish_scale=1.15)
    z, cx, cy = 0.95, 330, -560
    props.sky_sea(c, T, pal, horizon=1150, blur=10)
    with camera(c, z, cx, cy):
        props.waves(c, T * .7, -70, pal["sea"], amp=18, wl=320, a=.6, foam=False, h=2400, x0=-3000, x1=3000)
        chars.pelican(c, 0, 0, 1.0, T, **pose)
        hxw, hyw = head_top_world(tip)
        if gull_state == "land":   # swooping in from top right
            k = ease_out(gl)
            gx, gy = lerp(1100, hxw, k), lerp(-1500, hyw, k)
            chars.gull(c, gx, gy, 1.0, T, flap=1 - k * .7, lean=lerp(-20, 0, k), feet=k > .6, beak_open=.3, look=(-.5, .6), face=-1)
        elif gull_state == "sit":
            chars.gull(c, hxw + 10, hyw + 10 + 4 * math.sin(T * 6), 1.0, T, lean=lerp(10, 30, gl), beak_open=.5 + .3 * math.sin(T * 8),
                       look=(1, 1), flap=.15 * gl, face=1)
        elif gull_state == "fall":
            k = gl
            gx = hxw + 40 + 700 * k; gy = hyw - 300 * math.sin(math.pi * min(k, .5)) + 900 * max(0, k - .5) ** 2
            chars.gull(c, gx, gy, 1.0, T, flap=.5 + .5 * math.sin(T * 30), lean=lerp(20, 120, k), beak_open=.8, look=(-1, -1), feet=True)
        props.waves(c, T, 40, pal["sea"], amp=22, wl=280, a=.92, h=2400, x0=-3000, x1=3000)

def shot_H(c, T):
    t0, t1 = TM["L8"], TM["L9"]
    gl = seg(T, t0 + .05, t1 + .25)
    gull_scene(c, T, PAL_I, tip=10, pouch=.5, gull_state="land", gl=gl, look=(.8, -1))
    # shadow sweep + suspicion
    if T < t0 + .5: c.drawRect(skia.Rect.MakeWH(W, H), P(alpha(skia.ColorBLACK, .35 * (1 - seg(T, t0, t0 + .5)))))
    text(c, "?", 170, 1020, 170, fill=hexc("#ffd83a"), scale=pop(T, t0 + .2, .2), rot=-8)

def shot_I(c, T):
    t0, t1 = TM["L9"], TM["L10"]
    if T < t0 + .25:
        gull_scene(c, T, PAL_I, tip=10, pouch=.5, gull_state="land", gl=1.0); return
    gull_scene(c, T, PAL_I, tip=10 - 6 * seg(T, t0, t1), pouch=.5, gull_state="sit", gl=seg(T, t0 + .3, t1), look=(.2, -1))
    hx, hy = 560, 520
    red_ring(c, hx, hy, 190, T, TM["gull"])
    props.sound_word(c, T, TM["gull"] + .5, "THIEF!", 830, 440, 110, color=hexc("#ff5d6c"), t_out=t1 - .1, rot=8)

# ---------------------------------------------------------------- J: head back + GULP (cut to GULP-CAM)
def shot_J(c, T):
    t0, tb, tg = TM["L10"], TM["back"], TM["gulp"]
    tip = lerp(4, -58, back(seg(T, tb - .1, tg - .05), 1.2))
    su = seg(T, tg - .05, tg + .9)
    xr = tg - .02 <= T <= tg + 1.0
    if not xr:
        gs = "sit" if T < tb else "fall"
        gull_scene(c, T, PAL_I, tip=tip, pouch=lerp(.5, .25, seg(T, tb, tg)), swallow_u=su if T > tg else None,
                   gull_state=gs, gl=seg(T, tb, tb + 1.3), look=(.3, -1) if T < tb else (.6, -.2))
        if T < tb: text(c, "TOO SLOW", W / 2, 330, 110, fill=skia.ColorWHITE, scale=pop(T, t0 + .1, .2, out_t=tb), rot=-5)
    else:
        props.xray_bg(c, T, hexc("#061a33"))
        dx, dy = shake(T, tg, .4, 26)
        with camera(c, 0.78, 160, -430, 0, dx, dy + 60):
            chars.pelican(c, 0, 0, 1.0, T, xray=True, neck=0.85, head_rot=-58, pouch=.2, water=0, swallow={"u": su, "scale": 1.15})
        props.gulpcam_frame(c, T)
        props.sound_word(c, T, tg, "GULP!", W / 2, 640, 260, color=hexc("#ffd83a"), t_out=tg + .9)
        flash(c, T, tg, .14, peak=.8)

# ---------------------------------------------------------------- K: zero chews
def shot_K(c, T):
    t0 = TM["L11"]
    water_scene(c, T, PAL_K, (0.95, 330, -560), dict(neck=0.8, head_rot=-6, pouch=.12, water=0, look=(.3, .2), lid=.55))
    text(c, "0", W / 2 - 170, 600, 240, fill=hexc("#ffd83a"), scale=pop(T, TM["chew"] - .1, .28), rot=-4, name="Bangers-Regular.ttf")
    red_ring(c, W / 2 - 170, 515, 135, T, TM["chew"] + .1)
    text(c, "CHEWS", W / 2 + 120, 590, 130, scale=pop(T, TM["chew"], .25), rot=-4)

# ---------------------------------------------------------------- L: where's the next fish? -> loops to A
def shot_L(c, T):
    t0 = TM["L12"]
    lx = -1 if ((T - t0) % 1.0) < .5 else 1
    water_scene(c, T, PAL_L, (0.95 + 0.25 * seg(T, t0, TM["loop"]), 330, -560),
                dict(neck=lerp(.8, .95, seg(T, t0, TM["loop"])), head_rot=6 * math.sin((T - t0) * 6), pouch=.12, water=0, look=(lx, .3)))
    text(c, "?", 300, 640, 150, fill=hexc("#ffd83a"), scale=pop(T, t0 + .3, .2), rot=-10)
    text(c, "?", 820, 600, 120, fill=hexc("#ffd83a"), scale=pop(T, t0 + .6, .2), rot=12)

def draw(c, T, ctx):
    END = TM["END"]
    if T >= TM["loop"]: shot_A(c, T - END); return
    if T < TM["L2"] - .1: shot_A(c, T)
    elif T < TM["L3"]: shot_B(c, T)
    elif T < TM["L4"]: shot_C(c, T)
    elif T < TM["L5"]: shot_D(c, T)
    elif T < TM["L6"]: shot_E(c, T)
    elif T < TM["L7"]: shot_F(c, T)
    elif T < TM["L8"]: shot_G(c, T)
    elif T < TM["L9"]: shot_H(c, T)
    elif T < TM["L10"]: shot_I(c, T)
    elif T < TM["L11"]: shot_J(c, T)
    elif T < TM["L12"]: shot_K(c, T)
    else: shot_L(c, T)
