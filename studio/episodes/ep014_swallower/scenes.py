"""EP14 Black swallower: deep-sea mystery reveal (late-night radio case file). Pure functions of T synced to word times.
Owner rule (8 Dec): NO narration captions. Only sparse labels / numbers / sound words."""
from engine.lib import *
from engine import chars, props
import re

CAPTIONS = False
MBLUR = []
GRAIN = 0.045
VIGNETTE_STRENGTH = 0.6

# a new palette per scene (abyss navy-black + bioluminescent cyan/violet)
PAL_A = dict(top=hexc("#040716"), mid=hexc("#081032"), low=hexc("#020208"), glow=hexc("#5ff6ff"), glow2=hexc("#9a6bff"), ridge=hexc("#070a22"))
PAL_B = dict(top=hexc("#0a0626"), mid=hexc("#1a0f4a"), low=hexc("#05030f"), glow=hexc("#b38cff"), glow2=hexc("#5ff6ff"), ridge=hexc("#0e0830"))
PAL_C = dict(top=hexc("#020a14"), mid=hexc("#04243a"), low=hexc("#01060c"), glow=hexc("#3affd0"), glow2=hexc("#5f9bff"), ridge=hexc("#031522"))
PAL_G = dict(top=hexc("#0a1410"), mid=hexc("#1d2a3a"), low=hexc("#04060a"), glow=hexc("#c8ff7a"), glow2=hexc("#9a6bff"), ridge=hexc("#0a1418"))
PAL_X = dict(bg=hexc("#030818"), grid=hexc("#1a4a7a"))
CYAN = hexc("#5ff6ff"); VIO = hexc("#9a6bff"); YEL = hexc("#ffd83a"); RED = hexc("#ff2d3b")

TM = {}
PREY_W = 24          # snake mackerel half-width (in swallower-local units)

def setup(ctx):
    TL = ctx["TL"]; L = TL["lines"]; Wd = TL["words"]
    def wf(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]["s"]
    END = TL["end"]
    TM.update(END=END, **{k: v["s"] for k, v in L.items()}, **{k + "e": v["e"] for k, v in L.items()})
    TM["twice"] = wf("L1", "twice"); TM["how"] = wf("L1", "how")
    TM["swallower"] = wf("L2", "swallower"); TM["ruler"] = wf("L2", "ruler")
    TM["dark"] = wf("L3", "dark"); TM["jaws"] = wf("L3", "jaws"); TM["wide"] = wf("L3", "wide")
    TM["teeth"] = wf("L4", "teeth"); TM["fold"] = wf("L4", "fold"); TM["dinner"] = wf("L4", "dinner")
    TM["walks"] = wf("L5", "walks"); TM["bite1"] = wf("L5", "bite", 0); TM["bite2"] = wf("L5", "bite", 1)
    TM["belly"] = wf("L6", "belly"); TM["balloon"] = wf("L6", "balloon"); TM["gulp"] = wf("L6", "gulp")
    TM["ten"] = wf("L7", "ten"); TM["weight"] = wf("L7", "weight")
    TM["big"] = wf("L8", "big"); TM["digest"] = wf("L8", "digest")
    TM["spoils"] = wf("L9", "spoils"); TM["gas"] = wf("L9", "gas"); TM["floats"] = wf("L9", "floats"); TM["up"] = wf("L9", r"^up")
    TM["found"] = wf("L10", "found"); TM["four"] = wf("L10", "four"); TM["length10"] = wf("L10", "length")
    TM["years"] = wf("L11", "year"); TM["biggest"] = wf("L11", "biggest"); TM["came"] = wf("L11", "came")
    TM["tiny11"] = wf("L11", "tiny")
    TM["loop"] = TM["came"] - 0.1          # the closing shot IS shot A at negative time -> seamless loop
    TM["pre"] = TM["loop"] - END
    g = TM["gulp"]
    MBLUR[:] = [(g - .12, g + .1, 4), (TM["L3"] - .08, TM["L3"] + .1, 3), (TM["L5"] - .08, TM["L5"] + .1, 3),
                (TM["floats"] + .1, TM["L10"] - .05, 3), (TM["L10"] - .1, TM["L10"] + .12, 3)]

# ---------------------------------------------------------------- helpers
def coil_meal(k, xray=False, T=0.0, dizzy=0.0, wig=1.0):
    """meal callback for the swallower's sac: the prey coiled inside, k = fraction of the prey inside."""
    def f(c, cx, cy, R):
        pts = chars.ep14_coil_meal(k, R, cx, cy)
        if len(pts) < 3: return
        # gentle squirm
        pts = [(x + 4 * wig * math.sin(T * 3 + i * .3), y + 3 * wig * math.cos(T * 2.6 + i * .25)) for i, (x, y) in enumerate(pts)]
        if k >= .98:
            chars.ep14_mackerel(c, pts, PREY_W, T, xray=xray, dizzy=dizzy, look=(-.5, .4), seed=3)   # head at the entry
        else:
            chars.ep14_mackerel(c, pts[::-1] + [pts[0]], PREY_W, T, xray=xray, seed=3)             # tail first inside
    return f

def full_fish(c, x, y, s, T, rot=0.0, xray=False, mood="sly", squint=0.0, look=(1, 0), glow=1.0, jaw=0.0, swim=1.0, bubbles=0.0, dizzy=0.0):
    def meal(c, cx, cy, R):
        coil_meal(1.0, xray, T, dizzy)(c, cx, cy, R)
        if bubbles > 0: props.ep14_gas_bubbles(c, T, cx, cy, R, bubbles)
    return chars.ep14_swallower(c, x, y, s, T, rot=rot, belly=1.0, meal=meal, xray=xray, mood=mood, squint=squint, look=look,
                                glow=glow, jaw=jaw, swim=swim, seed=1)

def to_screen(x, y, s, rot, lx, ly):
    r = math.radians(rot); return x + s * (lx * math.cos(r) - ly * math.sin(r)), y + s * (lx * math.sin(r) + ly * math.cos(r))

def times_label(c, T, t0, s_txt, x, y, size=200, out_t=None, rot=-6):
    sc = pop(T, t0, .3, out_t)
    if sc > 0: text(c, s_txt, x, y, size, fill=YEL, name="Bangers-Regular.ttf", scale=sc, rot=rot)

def gulp_cam_tag(c, T, t0, t1):
    a = seg(T, t0, t0 + .2) * (1 - seg(T, t1 - .2, t1))
    if a <= 0: return
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(70, 196, 380, 92), 22, 22)
    c.drawRRect(r, P(alpha(hexc("#061428"), .8 * a))); c.drawRRect(r, P(alpha(CYAN, a), stroke=5))
    c.drawCircle(112, 242, 14, P(alpha(RED, a * (.5 + .5 * (math.sin(T * 9) > 0)))))
    text(c, "GULP-CAM", 280, 270, 70, fill=CYAN, a=a)

def xray_bg(c, T, cam_x=0.0):
    c.drawRect(skia.Rect.MakeWH(W, H), rad((W / 2, H * .45), H * .8, [hexc("#0a2244"), PAL_X["bg"]]))
    off = (cam_x * .5) % 90
    for i in range(-1, 14):
        c.drawLine(i * 90 - off, 0, i * 90 - off, H, P(alpha(PAL_X["grid"], .35), stroke=2))
    for j in range(23):
        c.drawLine(0, j * 90, W, j * 90, P(alpha(PAL_X["grid"], .35), stroke=2))
    yy = (T * 520) % (H + 200) - 100                                   # scan line
    c.drawRect(skia.Rect.MakeXYWH(0, yy, W, 60), P(alpha(CYAN, .08), blur=20))

def hook(c, T, t0=-0.3):
    """≤5-word hook, top third, popped across the loop seam, gone by 2.3 s."""
    a = 1 - seg(T, 2.0, 2.3)
    s = pop(T, t0, .3) if T < t0 + .3 else 1.0
    text(c, "HOW?!", W / 2, 470, 220, fill=YEL, name="Bangers-Regular.ttf", scale=s * (1 + .03 * math.sin(T * 6)), a=a, rot=-5)

# ---------------------------------------------------------------- A: cold open (also the loop shot for T<0)
FA = (500, 860, 1.32, -5)
def shot_A(c, T):
    """The impossible moment: tiny fish, giant glowing balloon belly with a long fish coiled inside, swimming.
    T<0: dark abyss, a searchlight sweeps and finds it (mystery reveal)."""
    x, y, s, rot = FA
    pre = TM["pre"]
    if T < 0:
        u = smooth(seg(T, pre, 0))
        bx, by = lerp(900, 520, u), lerp(380, 1000, u) + 60 * math.sin(u * 3)
        R = lerp(260, 640, u); dk = lerp(1.0, .55, u)
        z = lerp(.82, 1.0, ease_out(u)); dx = lerp(260, 0, ease_out(u))
    else:
        bx, by = 520 + 10 * math.sin(T * 2), 1000; R = 640 + 300 * smooth(seg(T, 0, TM["twice"])); dk = .55 - .2 * smooth(seg(T, 0, 1.2))
        z = 1.0 + .06 * smooth(seg(T, 0, TM["L2"])); dx = 0
    props.ep14_abyss_bg(c, T, PAL_A, blur=12)
    with camera(c, z, W / 2, 980, 0, dx, 20):
        full_fish(c, x + 18 * math.sin(T * 1.3), y + 14 * math.sin(T * 1.9), s, T, rot=rot + 2 * math.sin(T * 1.1), look=(1, .2))
    props.ep14_fg_specks(c, T, a=.45)
    props.ep14_darkness(c, bx, by, R, dk)
    props.ep14_beam(c, 960, -40, bx, by, R * .55, a=1.0 if T < 0 else 1 - .5 * seg(T, 0, 1.5))
    if T >= 0:
        cx, cy = to_screen(x, y, s, rot, -20, 300)
        if TM["twice"] - .2 < T < TM["L2"]:
            red_arrow(c, cx + 430, cy - 330, cx + 250, cy - 120, T, TM["twice"] - .15)
            times_label(c, T, TM["twice"], "×2", cx + 330, cy - 380, 210, out_t=TM["L2"] - .25)
    if T >= -0.3: hook(c, T)

# ---------------------------------------------------------------- B: meet the swallower (slim, before) + ruler
def shot_B(c, T):
    t0 = TM["L2"]
    s = 1.12; xr = 120; Lr = 840
    sw = ease_out(seg(T, t0, t0 + .7))
    x = lerp(1300, 530, sw); y = 820 + 10 * math.sin(T * 1.7)
    props.ep14_abyss_bg(c, T, PAL_B, blur=11)
    z = 1.0 + .05 * smooth(seg(T, t0, TM["L3"]))
    with camera(c, z, W / 2, 900):
        chars.ep14_swallower(c, x, y, s, T, belly=0.0, look=(-.3 if T > TM["ruler"] else 1, .6 if T > TM["ruler"] else 0), mood="sly", seed=1)
        rk = ease_out(seg(T, TM["ruler"] - .25, TM["ruler"] + .3))
        if rk > 0:
            props.ep14_ruler(c, xr, 1120, Lr, T, k=rk)
            # bracket: snout tip to tail tip = 25 of 30 cm
            fl = 700; bx0 = xr + 8; a = seg(T, TM["ruler"] + .2, TM["ruler"] + .4)
            c.drawLine(bx0, 1080, bx0 + fl * a, 1080, P(alpha(RED, a), stroke=8))
            for xx in (bx0, bx0 + fl * a): c.drawLine(xx, 1060, xx, 1100, P(alpha(RED, a), stroke=8))
    props.ep14_fg_specks(c, T, a=.4, seed=7)
    props.ep14_darkness(c, 560, 900, 900, .45)
    sc = pop(T, TM["ruler"] + .25, .3)
    if sc > 0: text(c, "25 cm", 540, 1330, 150, fill=skia.ColorWHITE, scale=sc, rot=-3)

# ---------------------------------------------------------------- C: deep in the dark: depth gauge, jaws swing wide (CREAK)
def shot_C(c, T):
    t0 = TM["L3"]
    props.ep14_abyss_bg(c, T, PAL_C, blur=13)
    dk = ease_out(seg(T, t0, TM["jaws"]))
    jaw = ease_out(seg(T, TM["jaws"] - .05, TM["wide"] + .1))
    jaw = jaw + .04 * math.sin(T * 18) * seg(T, TM["jaws"], TM["wide"]) * (1 - seg(T, TM["wide"], TM["wide"] + .3))
    z = lerp(1.0, 1.9, ease_io(seg(T, t0 + .3, TM["jaws"] + .1)))
    sx, sy = shake(T, TM["wide"], .3, 14)
    with camera(c, z, 700, 840, 0, -60 + sx, sy):
        chars.ep14_swallower(c, 560, 900, 1.15, T, jaw=jaw, look=(1, .4), mood="shock" if jaw > .5 else "sly", swim=.6, seed=1)
    props.ep14_fg_specks(c, T, a=.45, seed=9)
    props.ep14_darkness(c, 640, 860, 1000 - 250 * dk, .25 + .45 * dk)
    # depth gauge (above y=900 on the right edge is fine)
    ga = seg(T, t0, t0 + .25) * (1 - seg(T, TM["jaws"] - .1, TM["jaws"] + .15))
    if ga > 0:
        props.ep14_depth_gauge(c, 880, 560, .7, T, ease_out(seg(T, t0, TM["dark"] + .3)), a=ga)
        text(c, "700 m+", 720, 380, 100, fill=CYAN, scale=pop(T, TM["dark"] - .1, .25), a=ga, rot=-4)
    # hinge: red ring + CREAK!
    if T > TM["wide"] - .3:
        hx, hy = W / 2 - 60 + sx + (560 + 112 * 1.15 - 700) * z, H / 2 + sy + (900 + 18 * 1.15 - 840) * z
        red_ring(c, hx, hy, 85, T, TM["wide"] - .25)
        red_arrow(c, hx - 300, hy - 330, hx - 70, hy - 80, T, TM["wide"] - .15)
    sc = pop(T, TM["jaws"] + .05, .25)
    if sc > 0: text(c, "CREAK!", 560, 470, 170, fill=YEL, name="Bangers-Regular.ttf", scale=sc, rot=-8)

# ---------------------------------------------------------------- D: teeth fold back to let dinner in
def shot_D(c, T):
    t0 = TM["L4"]
    props.ep14_abyss_bg(c, T, PAL_C, blur=14)
    s = 2.5; x, y = 180, 980
    slide = ease_io(seg(T, TM["fold"] - .2, TM["L5"]))
    fold = ease_out(seg(T, TM["fold"] - .1, TM["fold"] + .35))
    with camera(c, 1.0 + .04 * smooth(seg(T, t0, TM["L5"])), W / 2, H / 2):
        # prey tail slides into the mouth from the right (drawn behind the head)
        mx, my = to_screen(x, y, s, 0, 240, 70)
        tail_x = lerp(W + 150, mx - 60, slide)
        pts = [(tail_x + 1400, my + 40 + 30 * math.sin(T * 3)), (tail_x + 700, my + 20 + 20 * math.sin(T * 3 + 1)), (tail_x, my)]
        chars.ep14_mackerel(c, pts, PREY_W * s * .9, T, seed=3)
        chars.ep14_swallower(c, x, y, s, T, jaw=.85 - .1 * slide, teeth_fold=fold, look=(1, .3), mood="happy", swim=.3, seed=1)
    props.ep14_fg_specks(c, T, a=.5, seed=11)
    props.ep14_darkness(c, 600, 960, 900, .3)
    tx, ty = to_screen(x, y, s, 0, 205, -10)
    if TM["teeth"] - .2 < T:
        red_ring(c, tx + 20, ty + 60, 120, T, TM["teeth"] - .15)
        red_arrow(c, tx + 360, ty - 380, tx + 90, ty - 60, T, TM["teeth"] - .05)

# ---------------------------------------------------------------- E/F: GULP-CAM: walks its jaws up, belly balloons, GULP
def prey_k(T):
    """fraction of the prey inside the swallower."""
    k = .12
    for tb, dk in ((TM["walks"], .14), (TM["bite1"], .16), (TM["bite2"], .16), (TM["belly"], .14), (TM["balloon"], .14), (TM["gulp"] - .25, .14)):
        k += dk * ease_out(seg(T, tb - .05, tb + .3))
    return min(k, 1.0)

def shot_E(c, T):
    """X-ray: the swallower inches its jaws up the long prey, bite by bite; the belly balloons; GULP."""
    t0 = TM["L5"]; k = prey_k(T)
    bites = [TM["walks"], TM["bite1"], TM["bite2"], TM["belly"], TM["balloon"], TM["gulp"] - .25]
    jaw = .35
    for tb in bites:
        u = seg(T, tb - .12, tb + .3)
        if 0 < u < 1: jaw = .35 + .55 * math.sin(math.pi * u)
    if T > TM["gulp"]: jaw = .35 * (1 - ease_out(seg(T, TM["gulp"], TM["gulp"] + .3)))
    belly = clamp(.15 + .85 * (k - .12) / .88)
    x, y, s = 330, 640, 1.05
    xray_bg(c, T, cam_x=k * 900)
    sx, sy = shake(T, TM["gulp"], .4, 26)
    z = lerp(1.0, .92, smooth(seg(T, TM["belly"], TM["gulp"])))
    with camera(c, z, W / 2, 900, 0, sx, sy):
        # outside part of the prey: straight out of the mouth to the right, head at the far end
        Lp = 1180 * s; out = (1 - k) * Lp
        mx, my = to_screen(x, y, s, 0, 250, 40)
        if out > 20:
            pts = [(mx + out, my - 20 + 25 * math.sin(T * 4)), (mx + out * .5, my - 10 + 15 * math.sin(T * 4 + 1)), (mx - 30, my)]
            chars.ep14_mackerel(c, pts, PREY_W * s, T, xray=True, seed=3, look=(1, 0))
        def meal(c, cx, cy, R): coil_meal(min(1, k * 1.02), True, T)(c, cx, cy, R)
        chars.ep14_swallower(c, x, y, s, T, jaw=jaw, belly=belly, meal=meal, xray=True, swim=.5, look=(1, 0), seed=1)
    gulp_cam_tag(c, T, t0, TM["gulp"] + .1)
    flash(c, T, t0, .22, color=CYAN, peak=.6)
    # GULP!
    g = TM["gulp"]
    if T >= g - .05:
        text(c, "GULP!", W / 2, 470, 230, fill=YEL, name="Bangers-Regular.ttf", scale=pop(T, g - .05, .3), rot=-6)
    flash(c, T, g, .2)

def shot_F(c, T):
    """Full colour again: the full balloon belly; ×10 its own weight (scale)."""
    t0 = TM["L7"] - .15
    props.ep14_abyss_bg(c, T, PAL_B, blur=12)
    x, y, s = 520, 760, 1.15
    z = 1.0 + .05 * smooth(seg(T, t0, TM["L8"]))
    with camera(c, z, W / 2, 940):
        full_fish(c, x, y + 10 * math.sin(T * 2), s, T, mood="happy", look=(.2, .8), squint=.15)
    props.ep14_fg_specks(c, T, a=.45, seed=13)
    props.ep14_darkness(c, 540, 1000, 1000, .3)
    cx, cy = to_screen(x, y, s, 0, -20, 300)
    red_ring(c, W / 2 + (cx - W / 2) * z, 940 * 0 + H / 2 + (cy - 940) * z, 330, T, TM["ten"] - .2, sw=14)
    times_label(c, T, TM["ten"] - .05, "×10", W / 2 + 10, 470, 250)
    sc = pop(T, TM["weight"] - .05, .25)
    if sc > 0: weight_icon(c, 830, 330, sc)
    flash(c, T, t0, .15)

def weight_icon(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(8)
    p = skia.Path(); p.moveTo(-70, 70); p.lineTo(70, 70); p.lineTo(50, -30); p.lineTo(-50, -30); p.close()
    c.drawPath(p, lin((0, -30), (0, 70), [hexc("#8a94a8"), hexc("#3a4258")])); c.drawPath(p, P(hexc("#14121c"), stroke=8))
    c.drawCircle(0, -48, 26, P(hexc("#14121c"), stroke=12))
    text(c, "kg", 0, 45, 60, fill=skia.ColorWHITE, sw=6)
    c.restore()

# ---------------------------------------------------------------- G: twist: too big to digest -> gas -> floats up
def shot_G(c, T):
    t0 = TM["L8"]
    rise = ease_in(seg(T, TM["floats"] - .1, TM["L10"]))
    bub = ease_out(seg(T, TM["big"], TM["gas"] + .4))
    light = .9 * rise
    cam_y = rise * 900
    props.ep14_abyss_bg(c, T, PAL_G, blur=12, cam_y=cam_y, light=light, surface=lerp(-200, 260, ease_out(seg(T, TM["up"], TM["L10"]))) if T > TM["up"] else None)
    x, y, s = 520, lerp(820, 560, rise), 1.1
    wob = (seg(T, TM["digest"], H) > 0) * 4 * math.sin(T * 14) * (1 - rise)
    sq = .35 * seg(T, TM["big"], TM["digest"])
    z = lerp(1.12, 1.0, smooth(seg(T, t0, TM["gas"])))
    with camera(c, z, W / 2, 940, 0, wob, 0):
        full_fish(c, x, y, s, T, mood="worried", squint=sq, look=(-.4, -.6) if T < TM["floats"] else (0, -1), bubbles=bub,
                  rot=-4 * rise, swim=.4, dizzy=0.0)
        for i in range(int(6 * rise) + (1 if T > TM["gas"] else 0)):                    # escaping gas bubbles trail
            r = rng(300 + i).random(2)
            bx = x - 80 + 160 * r[0] + 20 * math.sin(T * 3 + i); by = y + 500 - ((T * 300 + i * 120) % 700)
            c.drawCircle(bx, by, 10 + 14 * r[1], P(alpha(skia.ColorWHITE, .7), stroke=3))
    props.ep14_fg_specks(c, T, a=.4, seed=15, cam_y=cam_y)
    props.ep14_darkness(c, 540, 960, 900 + 900 * rise, .35 * (1 - rise))
    if T > TM["gas"] - .1:
        a = 1 - seg(T, TM["floats"] + .2, TM["floats"] + .5)
        sc = pop(T, TM["gas"] - .05, .25)
        if sc > 0: text(c, "GAS", 300, 1380, 140, fill=hexc("#c8ff7a"), scale=sc, a=a, rot=6)
    if T > TM["floats"] - .1:
        red_arrow(c, 880, 1250, 880, 640, T, TM["floats"] - .05, sw=18)

# ---------------------------------------------------------------- H: case file 2007: a fish four times its length
def shot_H(c, T):
    t0 = TM["L10"]
    props.ep14_abyss_bg(c, T, PAL_A, blur=14)
    props.ep14_darkness(c, 540, 1000, 900, .35)
    sl = ease_out(seg(T, t0, t0 + .45))
    four = seg(T, TM["four"] - .1, TM["four"] + .5)
    def inside(c, w, h):
        c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), lin((0, -h / 2), (0, h / 2), [hexc("#2a6a9a"), hexc("#0e2a4a")]))
        # the swallower (with its belly full) + the prey laid out straight beneath it, 4x as long
        fs = .26; fl = 614 * fs
        chars.ep14_swallower(c, -w / 2 + 40 + 300 * fs, -h / 2 + 140, fs, T, belly=.75, swim=.2, glow=.8, seed=1,
                             meal=coil_meal(1.0, False, T, wig=0))
        ly = 150
        k = ease_out(four)
        x0 = -w / 2 + 50
        if k > 0:
            pts = [(x0 + 4 * fl * k, ly), (x0 + 2 * fl * k, ly + 6), (x0, ly)]
            chars.ep14_mackerel(c, pts, 16, T, seed=3)
            for i in range(5):
                xx = x0 + i * fl * k
                c.drawLine(xx, ly - 60, xx, ly - 34, P(alpha(YEL, k), stroke=5))
            c.drawLine(x0, ly - 47, x0 + 4 * fl * k, ly - 47, P(alpha(YEL, k), stroke=5))
        c.drawLine(x0, -h / 2 + 260, x0 + fl, -h / 2 + 260, P(alpha(skia.ColorWHITE, .9), stroke=5))
    yy = lerp(1900, 1000, sl)
    props.ep14_case_card(c, 540, yy, 1.08, T, rot=lerp(12, -3, sl), draw_inside=inside, stamp_k=seg(T, TM["found"], TM["found"] + .5))
    times_label(c, T, TM["four"], "×4", 560, 470, 260)
    flash(c, T, t0, .12)

# ---------------------------------------------------------------- I: the year's biggest gulp: plankton fireworks, sink into the dark (-> A)
def shot_I(c, T):
    t0 = TM["L11"]
    props.ep14_abyss_bg(c, T, PAL_B, blur=12)
    x, y, s = 520, 860, 1.2
    z = lerp(.95, 1.02, smooth(seg(T, t0, TM["loop"])))
    with camera(c, z, W / 2, 960):
        full_fish(c, x, y + 12 * math.sin(T * 2), s, T, mood="happy", look=(.4, -.8), squint=.1)
    for i, (dt, bx, by) in enumerate(((TM["years"] - .1, 260, 520), (TM["biggest"] - .05, 800, 420), (TM["biggest"] + .3, 560, 300))):
        props.ep14_plankton_burst(c, T, dt, bx, by, seed=i + 1)
    props.ep14_fg_specks(c, T, a=.45, seed=17)
    props.ep14_darkness(c, 540, 1000, 900, .35 + .55 * smooth(seg(T, TM["biggest"] + .3, TM["loop"])))

# ---------------------------------------------------------------- timeline
def draw(c, T, ctx):
    if T < TM["L2"] - .02 or T >= TM["loop"]:
        shot_A(c, T - TM["END"] if T >= TM["loop"] else T)
    elif T < TM["L3"] - .05: shot_B(c, T)
    elif T < TM["L4"] - .05: shot_C(c, T)
    elif T < TM["L5"] - .05: shot_D(c, T)
    elif T < TM["L7"] - .15: shot_E(c, T)
    elif T < TM["L8"] - .05: shot_F(c, T)
    elif T < TM["L10"] - .05: shot_G(c, T)
    elif T < TM["L11"] - .05: shot_H(c, T)
    else: shot_I(c, T)
