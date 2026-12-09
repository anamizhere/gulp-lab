"""EP11 Water journey: GULP-CAM POV guided tour (a droplet submarine rides one sip from the throat to the kidneys).
Shots are pure functions of T synced to word times. Owner rule (8 Dec): NO narration captions; only sparse labels / numbers / sound words."""
from engine.lib import *
from engine import chars, props
import re

CAPTIONS = False
MBLUR = []
GRAIN = 0.045
VIGNETTE_STRENGTH = 0.55

# a new palette per scene (inside the body: crimson/coral + aqua water glow)
PAL_A = dict(far=hexc("#14020c"), wall=hexc("#7a0f2c"), near=hexc("#240410"), rib=hexc("#ff5a6e"), glow=hexc("#7ff4ff"))      # throat
PAL_B = dict(top=hexc("#22040f"), wall=hexc("#86203c"), fold=hexc("#ff7a6a"), pool=hexc("#ffa85a"), glow=hexc("#ffb070"))      # stomach
PAL_C = dict(top=hexc("#1c0626"), mid=hexc("#5a1440"), glow=hexc("#ff8ab0"), floor=hexc("#7a1a44"))                            # villi
PAL_D = dict(glow=hexc("#ff7a6a"), plasma=hexc("#8a1022"), dark=hexc("#1e030a"), wall=hexc("#4a0816"))                          # blood
PAL_E = dict(top=hexc("#12041e"), mid=hexc("#3a0f4a"), glow=hexc("#c88aff"))                                                    # kidney
PAL_G = dict(top=hexc("#140a04"), mid=hexc("#4a2a0a"), glow=hexc("#ffd36a"))                                                    # exit
YEL = hexc("#ffd83a"); AQUA = hexc("#7ff4ff"); RED = hexc("#ff2d3b"); WHITE = skia.ColorWHITE

TM = {}

def setup(ctx):
    TL = ctx["TL"]; L = TL["lines"]; Wd = TL["words"]
    def wfind(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]["s"]
    END = TL["end"]
    TM.update(END=END, **{k: v["s"] for k, v in L.items()}, **{k + "e": v["e"] for k, v in L.items()})
    TM["blood1"] = wfind("L1", "blood"); TM["how"] = wfind("L1", "how")
    TM["aboard"] = wfind("L2", "aboard"); TM["down"] = wfind("L2", "down"); TM["slide"] = wfind("L2", "slide")
    TM["splash"] = wfind("L3", "splash"); TM["keep"] = wfind("L3", "keep")
    TM["forest"] = wfind("L4", "forest"); TM["fingers"] = wfind("L4", "fingers")
    TM["soak"] = wfind("L5", "soak"); TM["water5"] = wfind("L5", "water")
    TM["whoosh"] = wfind("L6", "whoosh"); TM["bloodstream"] = wfind("L6", "bloodstream"); TM["minutes6"] = wfind("L6", "minutes")
    TM["kidneys"] = wfind("L7", "kidneys"); TM["filters"] = wfind("L7", "filters")
    TM["hundred"] = wfind("L8", "hundred"); TM["day8"] = wfind("L8", "day")
    TM["back"] = wfind("L9", "back"); TM["almost"] = wfind("L9", "almost")
    TM["liter"] = wfind("L10", "liter"); TM["pee"] = wfind("L10", "pee")
    TM["nope"] = wfind("L11", "nope"); TM["sip11"] = wfind("L11", "sip"); TM["gulp"] = wfind("L11", "gulp")
    TM["loop"] = TM["L11"] - .1                      # closing shot IS shot A at negative time -> seamless loop
    TM["gn"] = TM["gulp"] - END                       # gulp time on the negative clock (≈ -0.9 s)
    sl = TM["slide"]
    MBLUR[:] = [(sl - .05, TM["L3"] - .25, 4), (TM["keep"] + .3, TM["L4"] + .25, 4), (TM["whoosh"] - .1, TM["whoosh"] + .55, 5),
                (TM["L7"] - .15, TM["L7"] + .2, 3), (TM["gulp"] - .05, TM["gulp"] + .5, 3)]

# ---------------------------------------------------------------- helpers
def hook(c, T, t0=-0.3):
    """≤5-word hook in the top third, popped across the loop seam, gone by 2.3 s."""
    a = 1 - seg(T, 2.0, 2.3)
    s = pop(T, t0, .3) if T < t0 + .3 else 1.0
    text(c, "BLOOD IN", W / 2, 400, 150, fill=WHITE, scale=s, a=a, rot=-4)
    text(c, "MINUTES?!", W / 2 + 20, 555, 165, fill=YEL, name="Bangers-Regular.ttf", scale=pop(T, t0 + .08, .3) if T < t0 + .4 else 1.0, a=a, rot=-4)

def route(c, T, k, a=1.0):
    props.ep11_route_map(c, 952, 470, .66, T, k=k, a=a)

def label(c, T, t0, s, x, y, size=110, col=WHITE, t_out=None, rot=-4, font_="LilitaOne-Regular.ttf"):
    text(c, s, x, y, size, fill=col, scale=pop(T, t0, .25, out_t=t_out), rot=rot, name=font_)

def stopwatch(c, x, y, r, T, t0, a=1.0):
    """EP11 prop: a little stopwatch whose hand whips round (minutes ticking by)."""
    if a <= .01 or T < t0: return
    s = pop(T, t0, .25)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRect(skia.Rect.MakeXYWH(-14, -r - 34, 28, 30), P(hexc("#c9d6e8"))); c.drawRect(skia.Rect.MakeXYWH(-14, -r - 34, 28, 30), P(hexc("#14121c"), stroke=6))
    c.drawCircle(0, 0, r + 10, P(hexc("#14121c"))); c.drawCircle(0, 0, r, rad((-r * .3, -r * .3), r * 1.4, [hexc("#ffffff"), hexc("#d8e4f0")]))
    for i in range(12):
        a_ = i * math.pi / 6; c.drawLine(math.cos(a_) * r * .78, math.sin(a_) * r * .78, math.cos(a_) * r * .9, math.sin(a_) * r * .9, P(hexc("#3a3a4a"), stroke=5))
    sweep = (T - t0) * 2.2 * math.pi
    wedge = skia.Path(); wedge.moveTo(0, 0); wedge.arcTo(skia.Rect.MakeXYWH(-r * .8, -r * .8, r * 1.6, r * 1.6), -90, min(359, math.degrees(sweep) * .35), False); wedge.close()
    c.drawPath(wedge, P(alpha(AQUA, .55)))
    ang = -math.pi / 2 + sweep
    c.drawLine(0, 0, math.cos(ang) * r * .78, math.sin(ang) * r * .78, P(RED, stroke=8)); c.drawCircle(0, 0, 9, P(hexc("#14121c")))
    c.restore()

def droplets_fg(c, T, n=14, seed=8, a=.55, speed=1.0, vp=(540, 900)):
    """Foreground droplets flying past toward the camera (tunnel depth cue)."""
    r = rng(seed)
    for i in range(n):
        ang = r.random() * 6.283; ph = (T * speed * (.5 + .6 * r.random()) + r.random()) % 1
        d = 80 + 1300 * ph * ph; rr = 4 + 26 * ph
        x, y = vp[0] + math.cos(ang) * d, vp[1] + math.sin(ang) * d * 1.3
        c.drawCircle(x, y, rr, P(alpha(hexc("#bff8ff"), a * math.sin(math.pi * ph)), blur=2 + 6 * ph))

# ---------------------------------------------------------------- A: GULP-CAM throat slide (frame 0) + loop run-up (T<0)
def phase_A(T):
    sl = TM["slide"]
    return 1.6 * T + 2.2 * smooth(seg(T, sl - .1, sl + .9)) * (T > 0)

def shot_A(c, T):
    END = TM["END"]; gn = TM["gn"]
    bend = (.35 * math.sin(T * .9), .18 * math.sin(T * .6 + 1))
    vp = (540 + 260 * bend[0], 860 + 200 * bend[1])
    fast = smooth(seg(T, TM["slide"] - .1, TM["slide"] + .3)) * (T > 0)
    props.ep11_tunnel(c, T, PAL_A, phase=phase_A(T), vp=vp, bend=bend)
    droplets_fg(c, T, speed=1.2 + 1.5 * fast, vp=vp)
    if fast > 0: speed_lines(c, T, vp[0], vp[1], n=30, r0=260, r1=1500, color=AQUA, a=.5 * fast)
    # the droplet sub (absent in the run-up until the new sip arrives at the gulp)
    if T < 0:
        k = ease_out(seg(T, gn + .05, 0.0))
        wave = seg(T, TM["loop"] - END, gn)                         # the new sip rushes in from the far end
        if wave < 1:
            c.drawCircle(vp[0], vp[1], lerp(60, 1500, ease_in(wave)), P(alpha(AQUA, .55 * wave), blur=60))
        if T >= gn + .05:
            x, y, s = lerp(vp[0], 540, k), lerp(vp[1], 1120, k), lerp(.25, 1.9, k)
            chars.ep11_droplet_sub(c, x, y, s, T, arms_up=1.0, mouth_open=.85, mood=1, look=(0, .25), tilt=-.12 * bend[0],
                                   squash=.15 * pulse(T, gn + .3, .4), glow=.4)
        # route map rewinds to the start while the tour resets
        ra = 1 - seg(T, gn - .5, gn)
        if ra > 0: route(c, T, 4 * (1 - smooth(seg(T, TM["loop"] - END, gn - .6))), a=ra)
        props.sound_word(c, T, gn, "GULP!", W / 2, 520, 250, color=YEL, t_out=-.45, rot=-6)
        flash(c, T, gn, .16, peak=.45)
    else:
        sl = TM["slide"]
        bob = 14 * math.sin(T * 5)
        arms = 1.0 - .55 * smooth(seg(T, TM["L2"] - .2, TM["aboard"])) * (1 - smooth(seg(T, TM["down"], TM["slide"])))
        wave_ = smooth(seg(T, TM["L2"] - .1, TM["aboard"] + .1)) * (1 - smooth(seg(T, TM["down"] - .2, TM["down"] + .1)))
        puzzled = smooth(seg(T, TM["how"] - .2, TM["how"])) * (1 - smooth(seg(T, TM["L2"] - .2, TM["L2"])))
        look = (lerp(0, .5, puzzled), lerp(.25, -.7, puzzled))
        y0 = 1120 + bob + 340 * ease_in(seg(T, TM["L3"] - .45, TM["L3"] - .05))          # drops out of frame into the stomach
        s0 = 1.9 * (1 + .15 * fast)
        chars.ep11_droplet_sub(c, 540 + 30 * math.sin(T * 1.3), y0, s0, T, arms_up=arms, wave=wave_, mouth_open=.85 - .5 * puzzled,
                               mood=1 - .7 * puzzled, look=look, tilt=-.12 * bend[0] + .1 * math.sin(T * 2.2) * fast,
                               squash=.12 * fast * (1 + math.sin(T * 12)) * .5, glow=.4)
        if T >= TM["how"] - .05:
            text(c, "?", 860, 880, 230, fill=YEL, name="Bangers-Regular.ttf", scale=pop(T, TM["how"], .25, out_t=TM["L2"] - .1), rot=10)
        if T >= TM["L2"] - .1: route(c, T, 0.0, a=smooth(seg(T, TM["L2"] - .1, TM["L2"] + .2)))
        if T >= TM["slide"]: props.sound_word(c, T, TM["slide"], "WHEE!", 300, 760, 150, color=AQUA, t_out=TM["L3"] - .35, rot=-10)
    props.gulpcam_frame(c, T, a=seg(T, 2.2, 2.5) if T >= 0 else 1 - seg(T, gn - .4, gn))
    if T >= -0.3: hook(c, T)

# ---------------------------------------------------------------- B: stomach splash
def shot_B(c, T):
    t0 = TM["L2e"] + .02; sp = TM["splash"] + .12
    props.ep11_stomach_bg(c, T, PAL_B, slosh=pulse(T, sp, 1.2), pool_y=1260, blur=9)
    bubbles(c, T, (60, 1300, 1020, 1500), n=14, a=.45, speed=90)
    z = 1 + .06 * seg(T, t0, TM["L4"])
    with camera(c, z, W / 2, 1100, 0, *shake(T, sp, .3, 18)):
        if T < sp:
            u = ease_in(seg(T, t0, sp)); x, y, sq, arms = 560, lerp(-260, 1200, u), 0.0, 1.0
        else:
            leave = ease_in(seg(T, TM["keep"] - .1, TM["L4"] - .05))
            x = lerp(560, 1300, leave); y = 1210 + 10 * math.sin(T * 6) + lerp(0, 380, leave)
            sq = .3 * pulse(T, sp, .5); arms = lerp(.3, 1.0, leave)
        chars.ep11_droplet_sub(c, x, y, 1.25, T, arms_up=arms, mouth_open=.9, mood=1, look=(.4, -.2), squash=sq,
                               tilt=.5 * ease_in(seg(T, TM["keep"], TM["L4"])), glow=.3)
        props.splash(c, T, sp, 560, 1270, 1.1, seed=4)
    props.sound_word(c, T, sp, "SPLASH!", W / 2 - 70, 640, 170, color=AQUA, t_out=TM["keep"] - .05, rot=-7)
    route(c, T, smooth(seg(T, t0, TM["keep"])))
    props.gulpcam_frame(c, T)

# ---------------------------------------------------------------- C: villi forest (soak)
VILLI_FAR = [(i * 150 - 60, 1260 + 25 * (i % 2), 380 + 60 * ((i * 7) % 3), 95) for i in range(9)]
VILLI_MID = [(i * 230 - 120, 1440, 560 + 130 * ((i * 5) % 3), 150 + 20 * (i % 2)) for i in range(8)]
VILLI_NEAR = [(-90, 2000, 820, 240), (1170, 2020, 880, 260)]

def shot_C(c, T):
    t0 = TM["L4"] - .05; t1 = TM["L6"]
    pan = (T - t0) * 120
    soak = smooth(seg(T, TM["soak"] - .2, TM["soak"] + .4))
    push = smooth(seg(T, TM["forest"] - .3, TM["fingers"])) * .12 + smooth(seg(T, TM["L5"] - .2, TM["water5"])) * .22
    c.drawRect(skia.Rect.MakeWH(W, H), rad((540, 900), 1400, [PAL_C["glow"], PAL_C["mid"], PAL_C["top"]], [0, .35, 1]))
    with blurred(c, 12):                                                    # far layer
        for i, (x, y, h, w) in enumerate(VILLI_FAR):
            chars.ep11_villus(c, (x - pan * .35) % 1350 - 120, y, h, w, T, sway=.25 * math.sin(T * .9 + i), soak=soak * .6, seed=i + 20,
                              col=mixc(hexc("#ff6f8c"), PAL_C["top"], .45))
    dust(c, T, n=30, a=.3, color=hexc("#ffd0e0"))
    focus = (600, 1000)
    with camera(c, 1 + push, *focus, 0, 0, 0):
        c.drawRect(skia.Rect.MakeXYWH(-300, 1420, 1700, 700), lin((0, 1420), (0, 1900), [PAL_C["floor"], PAL_C["top"]]))
        big = None; ringv = None
        for i, (x, y, h, w) in enumerate(VILLI_MID):
            xx = (x - pan * .7) % 1840 - 300
            lit = soak * (1 if i % 2 == 0 else .5)
            chars.ep11_villus(c, xx, y, h, w, T, sway=.3 * math.sin(T * 1.1 + i * 1.7), soak=soak, seed=i, lit=lit)
            if big is None and 380 < xx < 760: big = (xx, y, h, w, i)
        hx_, hh_, hw_ = 830, 660, 170                                         # hero villus (does not pan): ringed on "fingers"
        chars.ep11_villus(c, hx_, 1450, hh_, hw_, T, sway=.12 * math.sin(T * 1.3), soak=soak, seed=9, lit=.4 + .6 * soak)
        ringv = (hx_ + .12 * math.sin(T * 1.3) * hh_ * .28, 1450 - hh_ - hw_ * .3 + 40)
        # the droplet sub cruises in, flag pointing; on "soak" it is drawn toward a villus tip and sucked in
        u = ease_out(seg(T, t0, TM["forest"]))
        sx, sy = lerp(-200, 420, u), 860 + 30 * math.sin(T * 2.4)
        if big:
            bx, by, bh, bw, bi = big
            tipx, tipy = bx + .3 * math.sin(T * 1.1 + bi * 1.7) * bh * .28, by - bh - bw * .3
            pull = ease_in(seg(T, TM["soak"], TM["L6"] - .25))
            sx, sy = lerp(sx, tipx, pull), lerp(sy, tipy, pull)
        else: pull = 0.0
        if pull < .98:
            chars.ep11_droplet_sub(c, sx, sy, .95 * (1 - .8 * pull), T, arms_up=.2 + .8 * pull, wave=0, mouth_open=.6 + .3 * pull,
                                   mood=1, look=(.6, .3) if T < TM["L5"] else (.2, .8), squash=.35 * pull, glow=.5 + soak * .3,
                                   tilt=.15 * math.sin(T * 1.7))
    with blurred(c, 9):                                                     # near foreground villi
        for i, (x, y, h, w) in enumerate(VILLI_NEAR):
            chars.ep11_villus(c, x - pan * .15, y, h, w, T, sway=.2 * math.sin(T + i), seed=40 + i, col=hexc("#d24a6a"))
    # key detail: red ring + arrow + label on a villus tip (tracked through the camera push)
    if TM["fingers"] - .3 < T < TM["L5"] + .5 and ringv:
        a = 1 - seg(T, TM["L5"] + .2, TM["L5"] + .5)
        z = 1 + push; rx_, ry_ = W / 2 + (ringv[0] - focus[0]) * z, H / 2 + (ringv[1] + 70 - focus[1]) * z
        ly = max(640, ry_ - 250)
        with layer_alpha(c, a):
            red_ring(c, rx_, ry_, 120, T, TM["fingers"] - .2)
            red_arrow(c, rx_ - 60, ly + 25, rx_ - 15, ry_ - 105, T, TM["fingers"] - .1)
            label(c, T, TM["fingers"], "VILLI", min(rx_ - 40, 760), ly, 120, col=YEL)
    if T >= TM["soak"]:
        props.sound_word(c, T, TM["soak"], "SLURP!", 700, 1180, 150, color=AQUA, t_out=TM["water5"] + .3, rot=8)
    route(c, T, 1 + smooth(seg(T, t0, TM["forest"])))
    props.gulpcam_frame(c, T)

# ---------------------------------------------------------------- D: bloodstream whoosh
def shot_D(c, T):
    t0 = TM["L6"] - .05; wh = TM["whoosh"]
    fl = 1.5 + 2.5 * (1 - smooth(seg(T, wh, wh + 1.2)))
    ph = (T - t0) * 1.5 + 2.5 * smooth(seg(T, wh - .1, wh + 1.2))
    props.ep11_vessel_bg(c, T, PAL_D, phase=ph, blur=8)
    speed_lines(c, T, -200, 960, n=22, color=hexc("#ffd0d0"), a=.45 * (1 - seg(T, wh + .6, wh + 1.6)), angle=0.0, spread=.5)
    u = ease_out(seg(T, wh - .05, wh + .7))
    x, y = lerp(-250, 520, u), 980 + 40 * math.sin(T * 3)
    r = rng(77)
    for i in range(7):                                                      # foreground blood cells racing past
        cx = (r.random() * 1500 + ph * 700) % 1500 - 200; cy = 300 + r.random() * 1150
        if abs(cy - y) < 260 and abs(cx - x) < 300: cy += 330
        chars.ep11_rbc(c, cx, cy, 85 + 40 * r.random(), T, rot=r.random() * 3 + T * .5, tilt=.3 + .6 * abs(math.sin(T * 1.2 + i)))
    chars.ep11_droplet_sub(c, x, y, 1.35, T, arms_up=1.0 - .7 * seg(T, TM["bloodstream"], TM["minutes6"]), mouth_open=.9, mood=1,
                           look=(.5, 0), tilt=.25 * (1 - u) + .06 * math.sin(T * 2), squash=-.12 * (1 - u), glow=.45, flag=True)
    props.sound_word(c, T, wh, "WHOOSH!", W / 2 - 60, 520, 175, color=WHITE, t_out=TM["bloodstream"] - .1, rot=-8)
    if T >= TM["bloodstream"]: label(c, T, TM["bloodstream"], "BLOOD", W / 2 - 60, 520, 150, col=YEL, t_out=TM["L7"] - .3)
    stopwatch(c, 800, 1360, 95, T, TM["minutes6"] - .1, a=1 - seg(T, TM["L7"] - .3, TM["L7"]))
    route(c, T, 2 + smooth(seg(T, wh, wh + .6)))
    props.gulpcam_frame(c, T)

# ---------------------------------------------------------------- E/F: kidney filter station: 180 L slam, then the twist (back in!)
def shot_E(c, T):
    t0 = TM["L7"] - .05
    c.drawRect(skia.Rect.MakeWH(W, H), rad((540, 860), 1400, [PAL_E["glow"], PAL_E["mid"], PAL_E["top"]], [0, .3, 1]))
    with blurred(c, 10):
        for i in range(10):
            ph = (T * .25 + i / 10) % 1
            chars.ep11_rbc(c, -100 + 1300 * ph, 300 + (i * 173) % 1300, 60, T, rot=i, tilt=.5, a=.35, col=hexc("#a02a4a"))
    dust(c, T, n=28, a=.25, color=hexc("#e0c0ff"))
    hs = TM["hundred"]; tw = TM["L9"]
    sh = shake(T, hs, .3, 20)
    z = lerp(.86, 1.0, ease_out(seg(T, t0, t0 + .9))) + .05 * smooth(seg(T, hs, TM["L9e"]))
    filt = .5 + .5 * smooth(seg(T, TM["filters"] - .2, hs))
    back = smooth(seg(T, tw + .1, TM["back"] + .2))
    with camera(c, z, W / 2, 1000, 0, *sh):
        props.ep11_kidney_station(c, 540, 1000, 1.05, T, filt=filt, back=back, out=.4 * back, glow=.4 + .6 * pulse(T, hs, .6))
        # the droplet sub: watches from the front, then gets swept up and round with the returning water (the twist)
        sw_ = ease_io(seg(T, tw + .25, TM["back"] + .3))
        ang = math.pi * .85 + sw_ * math.pi * 1.25
        cx_, cy_ = lerp(300, 560, sw_), lerp(1440, 880, sw_)
        x = cx_ + 230 * math.cos(ang) * sw_ * (1 - sw_) * 4 if sw_ > 0 else 300
        y = cy_ + 230 * math.sin(ang) * sw_ * (1 - sw_) * 4 if sw_ > 0 else 1440
        if sw_ > .9: x, y = lerp(x, 900, seg(sw_, .9, 1)), lerp(y, 760, seg(sw_, .9, 1))
        surprised = smooth(seg(T, tw, tw + .2))
        chars.ep11_droplet_sub(c, x, y + 12 * math.sin(T * 3), .85, T, arms_up=.3 + .7 * surprised, mouth_open=.4 + .55 * surprised, mood=1 - .3 * surprised,
                               look=(.3, -.7) if T < hs else (-.2, -.4), tilt=sw_ * 2.2, glow=.5, flag=T < tw)
    props.ep11_sonar_ping(c, 300, 1380, T, TM["L7"] - .05)
    if T >= TM["kidneys"]: label(c, T, TM["kidneys"], "KIDNEYS", W / 2 - 50, 470, 125, col=WHITE, t_out=hs - .25)
    props.number_slam(c, T, hs, "180 L", small="EVERY DAY", y=560, t_out=tw - .15, size=250)
    flash(c, T, hs, .15, peak=.35)
    # the twist: big red U-turn arrows from the filter back up into the return pipe
    if T >= tw:
        ep = [(420, 1150), (380, 820), (620, 620), (900, 560)]
        props.ep11_curved_arrow(c, ep, T, tw + .05, dur=.5, sw=20)
        props.ep11_curved_arrow(c, [(660, 1160), (760, 900), (960, 760)], T, tw + .25, dur=.45, sw=14)
        label(c, T, TM["back"] - .1, "BACK IN!", W / 2 - 50, 470, 140, col=YEL, font_="Bangers-Regular.ttf", t_out=TM["L10"] - .2)
    route(c, T, 3 + smooth(seg(T, t0, TM["kidneys"])))
    props.gulpcam_frame(c, T)

# ---------------------------------------------------------------- G: the exit (only a liter or two leaves... as pee)
def shot_G(c, T):
    t0 = TM["L10"] - .05; t1 = TM["loop"]
    c.drawRect(skia.Rect.MakeWH(W, H), rad((540, 1100), 1400, [PAL_G["glow"], PAL_G["mid"], PAL_G["top"]], [0, .3, 1]))
    pan = ease_io(seg(T, t0, TM["liter"] + .2))
    with camera(c, 1.0, W / 2, lerp(700, 1050, pan), 0, 0, 0):
        props.ep11_kidney_station(c, 540, 420, .9, T, filt=.8, back=1.0, out=1.0)
        c.drawPath(smooth_path([(522, 740), (540, 1000), (500, 1220)], closed=False), P(hexc("#2a0626"), stroke=60))
        c.drawPath(smooth_path([(522, 740), (540, 1000), (500, 1220)], closed=False), P(hexc("#c8961c"), stroke=42))
        for i in range(5):
            ph = (T * 1.2 + i / 5) % 1
            c.drawCircle(lerp(526, 500, ph), lerp(760, 1230, ph), 12, P(hexc("#ffe066")))
        door_open = smooth(seg(T, TM["pee"] - .3, TM["pee"]))
        props.ep11_exit_door(c, 500, 1420, 1.1, T, open_=door_open)
        # a tiny golden droplet waves bye and pops out of the door on 'pee'
        u = ease_out(seg(T, TM["pee"] - .1, t1))
        if T > TM["pee"] - .3:
            chars.ep11_droplet_sub(c, lerp(470, 760, u), lerp(1460, 1520, u), .42, T, arms_up=0, wave=1.0, mood=1, mouth_open=.7,
                                   look=(.8, 0), flag=False, periscope=0, glow=.3, a=smooth(seg(T, TM["pee"] - .3, TM["pee"])))
        # our sub waves from the return pipe above (it stays in the blood)
        chars.ep11_droplet_sub(c, 720, 640, .55, T, wave=1.0, mood=1, mouth_open=.5 + .4 * pulse(T, TM["pee"], .6), look=(-.6, .6), tilt=-.2, glow=.3)
    if T >= TM["liter"]:
        label(c, T, TM["liter"], "1-2 L", 740, 860, 180, col=YEL, t_out=t1 - .25, font_="Bangers-Regular.ttf")
        label(c, T, TM["liter"] + .12, "A DAY", 740, 950, 80, t_out=t1 - .25)
    if T >= TM["pee"]:
        props.sound_word(c, T, TM["pee"] + .05, "BYE!", 330, 1250, 120, color=WHITE, t_out=t1 - .2, rot=-12)
    route(c, T, 4.0)
    props.gulpcam_frame(c, T)

SHEET_TIMES = None
def draw(c, T, ctx):
    END = TM["END"]
    if T >= TM["loop"]: shot_A(c, T - END); return
    if T < 0: shot_A(c, T); return
    if T < TM["L2e"] + .02: shot_A(c, T)
    elif T < TM["L4"] - .05: shot_B(c, T)
    elif T < TM["L6"] - .05: shot_C(c, T)
    elif T < TM["L7"] - .05: shot_D(c, T)
    elif T < TM["L10"] - .05: shot_E(c, T)
    else: shot_G(c, T)
