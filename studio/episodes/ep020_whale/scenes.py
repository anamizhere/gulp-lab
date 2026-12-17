"""EP20 whale: myth trial staged as a tiny seaside night court (exhibits, evidence tags, gavel, MYTH stamp).
Pure functions of T synced to word times. Owner rule (8 Dec): NO narration captions; only sparse labels / numbers / sound words."""
from engine.lib import *
from engine import chars, props
import re

CAPTIONS = False
MBLUR = []
GRAIN = 0.04
VIGNETTE_STRENGTH = 0.55

YEL = hexc("#ffd83a"); RED = hexc("#ff2d3b"); CYAN = hexc("#7fe3ff")
TM = {}

def setup(ctx):
    TL = ctx["TL"]; L = TL["lines"]; Wd = TL["words"]
    def wf(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]["s"]
    END = TL["end"]
    TM.update(END=END, **{k: v["s"] for k, v in L.items()}, **{k + "e": v["e"] for k, v in L.items()})
    TM["court"] = wf("L1", "court"); TM["session"] = wf("L1", "session")
    TM["exhibit1"] = wf("L2", "exhibit"); TM["humpback"] = wf("L2", "humpback"); TM["scooped"] = wf("L2", "scoop"); TM["diver"] = wf("L2", "diver")
    TM["thirty"] = wf("L3", "thirty"); TM["seconds"] = wf("L3", "second"); TM["mouth"] = wf("L3", "mouth")
    TM["spat"] = wf("L4", "spat"); TM["out"] = wf("L4", r"^out")
    TM["throat5"] = wf("L5", "throat"); TM["fist"] = wf("L5", "fist")
    TM["blue"] = wf("L6", "blue"); TM["narrow"] = wf("L6", "narrow")
    TM["but"] = wf("L7", "but"); TM["exhibit2"] = wf("L7", "exhibit"); TM["sperm"] = wf("L7", "sperm")
    TM["throat8"] = wf("L8", "throat"); TM["giant"] = wf("L8", "giant"); TM["squid"] = wf("L8", "squid"); TM["person"] = wf("L8", "person")
    TM["ever"] = wf("L9", "ever"); TM["anyone"] = wf("L9", "anyone")
    TM["once"] = wf("L10", "once"); TM["record"] = wf("L10", "record"); TM["verdict"] = wf("L10", "verdict"); TM["myth"] = wf("L10", "myth")
    TM["swim"] = wf("L11", "swim"); TM["whales"] = wf("L11", "whale"); TM["wonder"] = wf("L11", "wonder")
    TM["gulp"] = TM["squid"] + .3                    # payoff GULP: the squid slides down the wide gullet
    TM["loop"] = TM["swim"] - .05                    # cut into shot A (negative time) -> seamless loop back to frame 0
    TM["pre"] = TM["loop"] - END
    TM["engulf"] = -0.55                             # (shot A time) diver passes the lips
    MBLUR[:] = [(TM["court"] - .1, TM["court"] + .12, 3), (TM["spat"] - .05, TM["spat"] + .5, 4), (TM["sperm"] - .12, TM["sperm"] + .15, 4),
                (TM["L5"] - .1, TM["L5"] + .1, 3), (TM["loop"] - .1, TM["loop"] + .12, 3)]

# ---------------------------------------------------------------- helpers
def label(c, T, t0, s, x, y, size=120, fill=skia.ColorWHITE, out_t=None, rot=-4, name="LilitaOne-Regular.ttf"):
    sc = pop(T, t0, .25, out_t)
    if sc > 0: text(c, s, x, y, size, fill=fill, scale=sc, rot=rot, name=name)

def approx(c, x, y, w, sc=1.0, col=None):
    """'about' sign as two wavy strokes (Lilita One has no approx glyph)."""
    if sc <= 0: return
    c.save(); c.translate(x, y); c.scale(sc, sc)
    for dy in (-w * .22, w * .22):
        p = smooth_path([(-w / 2 + w * i / 8, dy + w * .12 * math.sin(i / 8 * 2 * math.pi)) for i in range(9)], closed=False)
        c.drawPath(p, P(hexc("#14121c"), stroke=w * .3)); c.drawPath(p, P(col or YEL, stroke=w * .13))
    c.restore()

def local(x, y, s, rot, px, py):
    """whale-local point -> world (same transform as the chars)."""
    a = math.radians(rot); return x + s * (px * math.cos(a) - py * math.sin(a)), y + s * (px * math.sin(a) + py * math.cos(a))

def gulpcam_badge(c, T, a=1.0):
    with layer_alpha(c, a):
        r = skia.Rect.MakeXYWH(60, 190, 300, 74); c.drawRoundRect(r, 18, 18, P(alpha(hexc("#06121e"), .75)))
        c.drawRoundRect(r, 18, 18, P(CYAN, stroke=4)); c.drawCircle(98, 227, 12, P(alpha(RED, .5 + .5 * (math.sin(T * 6) > 0))))
        text(c, "GULP-CAM", 236, 250, 50, fill=CYAN, align="c", shadow=False)

def xray_bg(c, T):
    c.drawRect(skia.Rect.MakeWH(W, H), rad((540, 960), 1300, [hexc("#0d2a44"), hexc("#040c18")]))
    for k in range(0, W + 1, 90): c.drawLine(k, 0, k, H, P(alpha(CYAN, .06), stroke=2))
    for k in range(0, H + 1, 90): c.drawLine(0, k, W, k, P(alpha(CYAN, .06), stroke=2))
    yy = (T * 300) % H; c.drawRect(skia.Rect.MakeXYWH(0, yy, W, 60), P(alpha(CYAN, .05), blur=20))

def diver_bubbles(c, T, x, y, n=8, seed=3):
    R = rng(seed)
    for i in range(n):
        ph = (T * .9 + i / n) % 1; bx = x + 30 * math.sin(T * 3 + i) + R.uniform(-20, 20); by = y - ph * 260
        c.drawCircle(bx, by, 6 + 8 * R.random(), P(alpha(hexc("#d8f6ff"), .55 * (1 - ph)), stroke=3))

# ---------------------------------------------------------------- A: frame 0 (and loop): a humpback lunges up and engulfs a diver
HA = dict(x=430, y=1300, s=1.5, rot=-66)
def a_mouth(T):
    if T < -1.4: return .15 + .1 * seg(T, -3, -1.4)
    if T < -0.7: return lerp(.25, 1.0, ease_out(seg(T, -1.4, -0.7)))
    return lerp(1.0, .12, ease_io(seg(T, -0.35, 1.3)))
def a_diver_local(T):
    """diver position in whale-local coords: ahead of the snout, then sucked into the mouth."""
    u = ease_in(seg(T, -1.2, TM["engulf"] + .15))
    return lerp(700, 330, u), lerp(-40, 40, u)

def shot_A(c, T):
    rise = ease_out(seg(T, -2.6, -0.2))
    props.ep20_ocean_bg(c, T, blur=10, cam_y=-120 * rise)
    bubbles(c, T, (0, 0, W, H), n=16, seed=5, a=.35)
    z = lerp(1.0, 1.1, smooth(seg(T, -1.0, 1.6)))
    hx, hy = HA["x"], HA["y"] + 380 * (1 - rise)
    with camera(c, z, 540, 900):
        m = a_mouth(T); pouch = smooth(seg(T, -0.6, 0.8))
        dlx, dly = a_diver_local(T)
        inside = None
        if T >= TM["engulf"]:
            def inside(c, dlx=dlx, dly=dly):
                chars.ep20_diver(c, dlx, dly, .42, T, rot=70, flail=1, worried=1, look=(.6, -.4), kick=1.5)
        chars.ep20_humpback(c, hx, hy, HA["s"], T, mouth=m, pouch=pouch, rot=HA["rot"], look=(.6, -.7), inside=inside, seed=2)
        if T < TM["engulf"]:
            dx, dy = local(hx, hy, HA["s"], HA["rot"], dlx, dly)
            chars.ep20_diver(c, dx, dy, .62, T, rot=20 - 30 * seg(T, -1.2, -.6), flail=.4 + .6 * seg(T, -1.2, -.7), worried=seg(T, -1.4, -.8), look=(0, .8))
            diver_bubbles(c, T, dx, dy - 80)
    dust(c, T, n=26, seed=4, a=.25, color=hexc("#cdf6ff"))
    if T >= -.3:
        sc = pop(T, -.3, .2, 2.15)
        if sc > 0:
            text(c, "SWALLOWED", 540, 330, 150, fill=skia.ColorWHITE, scale=sc, rot=-4, name="Bangers-Regular.ttf")
            text(c, "WHOLE?", 540, 500, 190, fill=YEL, scale=sc, rot=-3, name="Bangers-Regular.ttf")

# ---------------------------------------------------------------- B: court's in session (gavel raps twice)
def shot_B(c, T):
    t0 = TM["court"] - .05; ts = TM["session"]
    props.ep20_court_bg(c, T, cam_x=40 * (T - t0))
    lift = 1 - ease_in(seg(T, ts - .32, ts - .2)) + ease_out(seg(T, ts - .2, ts - .1)) * .6 - ease_in(seg(T, ts - .1, ts)) * .6
    lift = clamp(lift)
    sx, sy = shake(T, ts, .3, 18)
    with camera(c, lerp(1.08, 1.0, ease_out(seg(T, t0, t0 + .5))), 540, 1100, dx=sx, dy=sy):
        props.ep20_bench(c, 1320, T)
        props.ep20_gavel(c, 380, 1300, 1.25, T, lift=lift)
    flash(c, T, ts, .12, peak=.35)

# ---------------------------------------------------------------- C: exhibit one: a humpback scooped up a diver
def shot_C(c, T):
    t0 = TM["L2"] - .05
    props.ep20_ocean_bg(c, T, cam_x=120 * (T - t0))
    glide = ease_out(seg(T, t0, TM["humpback"] + .3))
    wx, wy, s = lerp(-300, 380, glide), 1060, 1.0
    m = ease_out(seg(T, TM["scooped"] - .15, TM["scooped"] + .2)) * (1 - ease_io(seg(T, TM["diver"], TM["diver"] + .6)))
    u = ease_in(seg(T, TM["scooped"], TM["diver"] + .1))
    dlx, dly = lerp(580, 330, u), lerp(-60, 40, u)
    eng = u > .55
    inside = (lambda c: chars.ep20_diver(c, dlx, dly, .4, T, rot=80, flail=1, worried=1)) if eng else None
    chars.ep20_humpback(c, wx, wy, s, T, mouth=m, pouch=m * .8, rot=-6, inside=inside, look=(1, 0), seed=4)
    if not eng:
        dx, dy = local(wx, wy, s, -6, dlx, dly)
        chars.ep20_diver(c, dx, dy, .55, T, rot=10, flail=.3 + .7 * seg(T, TM["scooped"] - .2, TM["scooped"]), worried=seg(T, TM["humpback"], TM["scooped"]))
        diver_bubbles(c, T, dx, dy - 80)
    mx, my = local(wx, wy, s, -6, 360, 30)
    if T > TM["diver"] - .05: red_ring(c, mx, my, 190, T, TM["diver"] - .05)
    props.ep20_tag(c, 540, lerp(-200, 430, back(seg(T, TM["exhibit1"] - .1, TM["exhibit1"] + .3))), 1.0, T, word="EXHIBIT 1")

# ---------------------------------------------------------------- D: ~30 seconds in the dark mouth
def shot_D(c, T):
    t0 = TM["L3"] - .05
    c.drawRect(skia.Rect.MakeWH(W, H), rad((540, 1100), 1100, [hexc("#4a1424"), hexc("#160408")]))
    for k in range(20):                                          # baleen curtain silhouettes at the top
        bx = -30 + k * 60 + 8 * math.sin(T * 1.5 + k); c.drawRect(skia.Rect.MakeXYWH(bx, -10, 34, 420 + 40 * math.sin(k * 1.7)), P(hexc("#1a0e0a")))
    tg = skia.Path(); tg.moveTo(-50, H); tg.cubicTo(200, 1350 + 20 * math.sin(T * 2), 880, 1350, W + 50, H); tg.close()
    c.drawPath(tg, rad((540, 1500), 700, [hexc("#d06a80"), hexc("#7a2a3c")]))
    c.drawRect(skia.Rect.MakeXYWH(0, 395, W, 18), P(alpha(hexc("#ffe2a8"), .5 * (.5 + .5 * math.sin(T * 1.7))), blur=10))   # light at the lips
    z = lerp(1.0, 1.12, smooth(seg(T, t0, TM["L4"])))
    with camera(c, z, 540, 1050):
        chars.ep20_diver(c, 540 + 30 * math.sin(T * 2.3), 1180 + 20 * math.sin(T * 3.1), 1.25, T, rot=8 * math.sin(T * 2), flail=1, worried=1, look=(.4 * math.sin(T * 3), -.3))
    vignette(c, .8)
    frac = seg(T, TM["L3"], TM["seconds"] + .2)
    props.ep20_timer(c, 540, 330, 95, T, frac, a=pop(T, TM["L3"], .2) > 0)
    sc = pop(T, TM["thirty"], .25)
    if sc > 0:
        approx(c, 340, 560, 80, sc); text(c, "30 s", 600, 600, 160, fill=YEL, scale=sc, rot=-3)

# ---------------------------------------------------------------- E: then it spat him out
def shot_E(c, T):
    t0 = TM["L4"] - .05; ts = TM["spat"]
    c.drawRect(skia.Rect.MakeWH(W, 620), lin((0, 0), (0, 620), [hexc("#ffb27a"), hexc("#ffd9a8")]))        # dusk sky
    c.drawRect(skia.Rect.MakeXYWH(0, 600, W, H - 600), lin((0, 600), (0, H), [hexc("#1a7a96"), hexc("#06283c")]))
    sx, sy = shake(T, ts, .3, 16)
    rise = ease_out(seg(T, t0, ts + .1))
    with camera(c, 1.0, 540, 960, dx=sx, dy=sy):
        m = ease_out(seg(T, ts - .15, ts + .05)) * (1 - .6 * seg(T, ts + .6, ts + 1.2))
        wx, wy = 560, lerp(1700, 1280, rise)
        chars.ep20_humpback(c, wx, wy, 1.1, T, mouth=m, pouch=.4 * (1 - m), rot=-58, look=(.5, -.6), seed=6, mood=seg(T, ts + .4, ts + .8))
        c.drawRect(skia.Rect.MakeXYWH(0, 600, W, 14), P(alpha(skia.ColorWHITE, .5)))           # water line
        mx, my = local(wx, wy, 1.1, -58, 470, 0)
        if T >= ts - .05:                                        # diver shoots out in an arc with spray
            u = T - ts + .05
            dx, dy = mx + 260 * u, my - 700 * u + 800 * u * u
            R = rng(12)
            for i in range(26):
                an = math.radians(-90 + R.uniform(-55, 55)); sp = R.uniform(300, 900)
                px, py = mx + math.cos(an) * sp * u, my + math.sin(an) * sp * u + 700 * u * u
                c.drawCircle(px, py, R.uniform(6, 16) * (1 - clamp(u / 1.2)), P(alpha(hexc("#e8fbff"), .85)))
            chars.ep20_diver(c, dx, dy, .7, T, rot=200 * u, flail=1, worried=.6)
        else:
            pass
    label(c, T, ts + .02, "PTOO!", 700, 470, 170, fill=YEL, rot=-8, name="Bangers-Regular.ttf")

# ---------------------------------------------------------------- F: GULP-CAM X-ray: its throat ~ a fist
HF = dict(x=540, y=960, s=.98, rot=0)
def shot_F(c, T):
    t0 = TM["L5"] - .05
    xray_bg(c, T)
    tx, ty = local(HF["x"], HF["y"], HF["s"], 0, 80, 30)
    z = lerp(1.0, 1.55, ease_io(seg(T, TM["throat5"] - .1, TM["throat5"] + .5)))
    with camera(c, z, lerp(540, tx, ease_io(seg(T, TM["throat5"] - .1, TM["throat5"] + .5))), lerp(960, ty + 120, ease_io(seg(T, TM["throat5"] - .1, TM["throat5"] + .5)))):
        chars.ep20_humpback(c, HF["x"], HF["y"], HF["s"], T, xray=ease_out(seg(T, t0, t0 + .3)) * .0 + 1, throat_hi=seg(T, TM["throat5"], TM["throat5"] + .3), seed=4)
        if T > TM["throat5"]: red_ring(c, tx, ty, 95, T, TM["throat5"], sw=10)
    sc = pop(T, TM["fist"] - .05, .25)
    if sc > 0:
        c.save(); c.translate(540, 1300); c.scale(sc, sc); props.ep20_fist(c, 0, 0, 1.05, T); c.restore()
        red_arrow(c, 540, 1160, 540, 1060, T, TM["fist"])
    gulpcam_badge(c, T)
    flash(c, T, t0 + .05, .1, color=CYAN, peak=.3)

# ---------------------------------------------------------------- G: even blue whales have narrow throats
def shot_G(c, T):
    t0 = TM["L6"] - .05
    props.ep20_ocean_bg(c, T, cam_x=200 * (T - t0))
    u = ease_io(seg(T, t0, TM["narrow"] + .2))
    s = 1.3; wx, wy, rot = lerp(250, -120, u), 1000, -6
    xr = ease_out(seg(T, TM["narrow"] - .15, TM["narrow"] + .15))
    chars.ep20_bluewhale(c, wx, wy, s, T, xray=xr * .85, throat_hi=xr, seed=3, rot=rot)
    for k in range(3):                                           # tiny divers for scale
        dx, dy = local(wx, wy, s, rot, 470 + k * 80, -210 + 24 * k)
        chars.ep20_diver(c, dx, dy, .26, T, rot=-20, flail=.2, seed=k)
    tx, ty = local(wx, wy, s, rot, 360, 34)
    if T > TM["narrow"]: red_ring(c, tx, ty, 110, T, TM["narrow"], sw=12)
    label(c, T, TM["narrow"], "NARROW!", 560, 560, 150, fill=YEL, rot=-4)

# ---------------------------------------------------------------- H: but exhibit two: the sperm whale
def shot_H(c, T):
    t0 = TM["L7"] - .05; ts = TM["sperm"] - .08
    if T < ts:
        props.ep20_court_bg(c, T, lamp=1.2)
        sx, sy = shake(T, TM["but"] + .05, .25, 10)
        with camera(c, 1.0, 540, 960, dx=sx, dy=sy):
            props.ep20_bench(c, 1320, T)
            lift = clamp(1 - ease_in(seg(T, TM["but"] - .15, TM["but"] + .05)))
            props.ep20_gavel(c, 380, 1300, 1.25, T, lift=lift)
            props.ep20_tag(c, 560, lerp(-200, 600, back(seg(T, TM["exhibit2"] - .1, TM["exhibit2"] + .3))), 1.15, T, word="EXHIBIT 2", rot=6)
        return
    props.ep20_ocean_bg(c, T, props.EP20_DEEP, cam_x=300 * (T - ts))
    u = ease_out(seg(T, ts, ts + .7))
    chars.ep20_sperm(c, lerp(-500, 520, u), 980, 1.0, T, look=(1, .1), seed=2)
    flash(c, T, ts, .1, peak=.5)
    if T > TM["sperm"] + .2: props.ep20_tag(c, 760, 560, .8, T, word="EXHIBIT 2", rot=6)

# ---------------------------------------------------------------- I: its throat fits giant squid (GULP) and maybe a person
HI = dict(x=420, y=960, s=1.28)
def shot_I(c, T):
    t0 = TM["L8"] - .05
    xray_bg(c, T)
    xr = ease_out(seg(T, t0, t0 + .35))
    u = ease_io(seg(T, TM["giant"] - .1, TM["gulp"]))
    def inside(c):
        if T > TM["giant"] - .2:
            chars.ep20_squid(c, lerp(560, -150, u), lerp(90, 60, u), .42, T, curl=.4 + .4 * u, look=(-1, 0), seed=4)
        if T > TM["person"] - .05:
            with layer_alpha(c, pop(T, TM["person"] - .05, .25) > 0):
                chars.ep20_diver(c, 120, 66, .45, T, rot=-90, outline=True)
    sx, sy = shake(T, TM["gulp"], .3, 12)
    with camera(c, 1.0, 540, 960, dx=sx, dy=sy):
        chars.ep20_sperm(c, HI["x"], HI["y"], HI["s"], T, xray=xr, gullet_hi=seg(T, TM["throat8"], TM["throat8"] + .3), inside=inside, seed=2)
    gx, gy = local(HI["x"], HI["y"], HI["s"], 0, 150, 70)
    if TM["throat8"] < T < TM["giant"]: red_ring(c, gx, gy, 260, T, TM["throat8"], sw=12)
    label(c, T, TM["gulp"], "GULP!", 540, 560, 190, fill=YEL, rot=-6, out_t=TM["person"] - .2, name="Bangers-Regular.ttf")
    label(c, T, TM["person"], "MAYBE?", 540, 1400, 140, fill=YEL, rot=-4)
    if T > TM["person"]: red_arrow(c, 300, 1330, 600, 1080, T, TM["person"])
    flash(c, T, TM["gulp"], .12, peak=.4)
    gulpcam_badge(c, T)

# ---------------------------------------------------------------- J/K: the case file: 0 cases on record -> MYTH stamp
def page(T):
    def draw(c):
        for k in range(3):
            y = -250 + k * 90; text(c, f"{k + 1}.", -210, y, 60, fill=hexc("#5a6a80"), stroke=None, shadow=False)
            if T > TM["ever"] + .15 * k: c.drawLine(-160, y - 10, lerp(-160, 230, seg(T, TM["ever"] + .15 * k, TM["ever"] + .15 * k + .3)), y - 10,
                                                   P(alpha(hexc("#9ab8d8"), .8), stroke=5))
        sc = pop(T, TM["once"], .25)
        if sc > 0:
            text(c, "0", -110, 70, 260, fill=RED, scale=sc, rot=-4)
            text(c, "CASES", 110, 40, 100, fill=skia.ColorWHITE, scale=sc, rot=-4)
    return draw

def shot_J(c, T):
    t0 = TM["L9"] - .05
    props.ep20_court_bg(c, T, lamp=1.3)
    sx, sy = shake(T, TM["myth"], .4, 22)
    z = lerp(1.0, 1.06, smooth(seg(T, t0, TM["myth"])))
    with camera(c, z, 540, 900, dx=sx, dy=sy):
        props.ep20_bench(c, 1420, T)
        op = ease_io(seg(T, TM["ever"] - .2, TM["ever"] + .2))
        props.ep20_file(c, 540, 860, 1.05, T, open_=op, draw_page=page(T), rot=-2)
        if T > TM["once"] + .05: red_ring(c, 432, 820, 120, T, TM["once"] + .05, sw=11)
        props.ep20_stamp(c, 540, 1110, .95, T, TM["myth"], word="MYTH", rot=-10)
        if T > TM["myth"] - .5:
            lift = clamp(1 - ease_in(seg(T, TM["myth"] - .25, TM["myth"])) + .5 * seg(T, TM["myth"] + .3, TM["myth"] + .8))
            props.ep20_gavel(c, 160, 1400, 1.0, T, lift=lift, block=True)
    label(c, T, TM["anyone"], "?", 880, 420, 260, fill=YEL, rot=8, out_t=TM["once"] - .1, name="Bangers-Regular.ttf")
    flash(c, T, TM["myth"], .14, peak=.6)

# ---------------------------------------------------------------- timeline
def draw(c, T, ctx):
    if T < TM["court"] - .05 or T >= TM["loop"]:
        shot_A(c, T - TM["END"] if T >= TM["loop"] else T)
    elif T < TM["L2"] - .05: shot_B(c, T)
    elif T < TM["L3"] - .05: shot_C(c, T)
    elif T < TM["L4"] - .05: shot_D(c, T)
    elif T < TM["L5"] - .05: shot_E(c, T)
    elif T < TM["L6"] - .05: shot_F(c, T)
    elif T < TM["L7"] - .05: shot_G(c, T)
    elif T < TM["L8"] - .05: shot_H(c, T)
    elif T < TM["L9"] - .05: shot_I(c, T)
    else: shot_J(c, T)
