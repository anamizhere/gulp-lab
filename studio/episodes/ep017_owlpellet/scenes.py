"""EP17 Owl pellet: mystery object (reverse reveal), calm dawn ranger. Pure functions of T synced to word times.
Owner rule (8 Dec): NO narration captions. Only sparse labels / numbers / sound words."""
from engine.lib import *
from engine import chars, props
import re

CAPTIONS = False
MBLUR = []
GRAIN = 0.04
VIGNETTE_STRENGTH = 0.55

DAWN = props.EP17_PAL_DAWN; NIGHT = props.EP17_PAL_NIGHT; LAB = props.EP17_PAL_LAB
MORN = dict(DAWN, top=hexc("#f7a6a0"), mid=hexc("#a8b890"), glow=hexc("#ffe0b0"))          # pink morning after the night
YEL = hexc("#ffd83a"); RED = hexc("#ff2d3b"); CYAN = hexc("#7af0ff")
TM = {}

def setup(ctx):
    TL = ctx["TL"]; L = TL["lines"]; Wd = TL["words"]
    def wf(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]["s"]
    END = TL["end"]
    TM.update(END=END, **{k: v["s"] for k, v in L.items()}, **{k + "e": v["e"] for k, v in L.items()})
    TM["mouth"] = wf("L1", "mouth"); TM["why"] = wf("L1", "why")
    TM["poop"] = wf("L2", "poop"); TM["fur"] = wf("L2", "fur"); TM["bones"] = wf("L2", "bones")
    TM["rewind"] = wf("L3", "rewind"); TM["six"] = wf("L3", "six"); TM["barn"] = wf("L3", "barn"); TM["spots"] = wf("L3", "spots"); TM["mouse"] = wf("L3", "mouse")
    TM["chew"] = wf("L4", "chew"); TM["gulp"] = wf("L4", "gulp"); TM["swallows"] = wf("L4", "swallows"); TM["whole"] = wf("L4", "whole")
    TM["soft"] = wf("L5", "soft"); TM["digested"] = wf("L5", "digest"); TM["but"] = wf("L5", "^but"); TM["bones5"] = wf("L5", "bones")
    TM["gizzard"] = wf("L6", "gizzard"); TM["packs"] = wf("L6", "packs"); TM["tight"] = wf("L6", "tight"); TM["pellet"] = wf("L6", "pellet")
    TM["hours"] = wf("L7", "hours"); TM["coughs"] = wf("L7", "cough"); TM["up"] = wf("L7", r"^up")
    TM["twist"] = wf("L8", "twist"); TM["scientists"] = wf("L8", "scientist"); TM["love"] = wf("L8", "love")
    TM["skulls"] = wf("L9", "skull"); TM["exactly"] = wf("L9", "exactly"); TM["ate"] = wf("L9", r"^ate")
    TM["one"] = wf("L10", "^one"); TM["two"] = wf("L10", "^two"); TM["day"] = wf("L10", "day"); TM["like"] = wf("L10", "^like")
    TM["loop"] = TM["like"] - 0.05           # 'Like this lump' plays over shot A at negative time -> seamless loop into L1
    TM["pre"] = TM["loop"] - END
    MBLUR[:] = [(TM["barn"] - .1, TM["barn"] + .12, 3), (TM["L4"] - .45, TM["L4"] - .05, 4), (TM["L5"] - .1, TM["L5"] + .1, 3),
                (TM["coughs"] + .05, TM["coughs"] + .4, 3), (TM["L8"] - .1, TM["L8"] + .12, 3)]

# ---------------------------------------------------------------- helpers
def label(c, T, t0, s, x, y, size=120, fill=skia.ColorWHITE, out_t=None, rot=-4, name="LilitaOne-Regular.ttf"):
    sc = pop(T, t0, .25, out_t)
    if sc > 0: text(c, s, x, y, size, fill=fill, scale=sc, rot=rot, name=name)

def red_x(c, x, y, r, T, t0):
    """a hand-drawn red cross (marker strokes)."""
    marker_stroke(c, [(x - r, y - r * .8), (x + r, y + r * .8)], T, t0, .18, color=RED, sw=22)
    marker_stroke(c, [(x + r, y - r * .8), (x - r, y + r * .8)], T, t0 + .15, .18, color=RED, sw=22)

def gulp_cam_tag(c, T, t0, t1):
    a = seg(T, t0, t0 + .2) * (1 - seg(T, t1 - .2, t1))
    if a <= 0: return
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(70, 196, 380, 92), 22, 22)
    c.drawRRect(r, P(alpha(hexc("#061428"), .8 * a))); c.drawRRect(r, P(alpha(CYAN, a), stroke=5))
    c.drawCircle(112, 242, 14, P(alpha(RED, a * (.5 + .5 * (math.sin(T * 9) > 0)))))
    text(c, "GULP-CAM", 280, 270, 70, fill=CYAN, a=a)

def xray_bg(c, T, drift=0.0):
    c.drawRect(skia.Rect.MakeWH(W, H), rad((W / 2, H * .45), H * .8, [hexc("#10284a"), hexc("#040a1a")]))
    off = (drift * 40 + T * 12) % 90
    for i in range(-1, 14): c.drawLine(i * 90 - off, 0, i * 90 - off, H, P(alpha(hexc("#1e5a8a"), .35), stroke=2))
    for j in range(23): c.drawLine(0, j * 90, W, j * 90, P(alpha(hexc("#1e5a8a"), .35), stroke=2))
    yy = (T * 520) % (H + 200) - 100
    c.drawRect(skia.Rect.MakeXYWH(0, yy, W, 60), P(alpha(CYAN, .08), blur=20))

def branch(c, x0, y0, x1, y1, T, pal):
    c.drawPath(smooth_path([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 + 20), (x1, y1)], closed=False), P(hexc("#1a0e08"), stroke=64))
    c.drawPath(smooth_path([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 + 20), (x1, y1)], closed=False), P(mixc(hexc("#6b4a32"), pal["low"], .3), stroke=50))
    c.drawPath(smooth_path([(x0, y0 - 12), ((x0 + x1) / 2, (y0 + y1) / 2 + 8), (x1, y1 - 12)], closed=False), P(alpha(pal["glow"], .35), stroke=8))

def hook(c, T, t0=-0.3):
    """≤5-word hook in the top third, popped across the loop seam, gone by 2.3 s."""
    a = 1 - seg(T, 2.0, 2.3)
    s = pop(T, t0, .3) if T < t0 + .3 else 1.0
    text(c, "WHAT IS THIS?", W / 2, 430, 150, fill=YEL, name="Bangers-Regular.ttf", scale=s * (1 + .02 * math.sin(T * 6)), a=a, rot=-4)

# ---------------------------------------------------------------- A: the lump on the log, magnifier sweeping (also the loop shot for T<0)
PX, PY, PS = 540, 1080, 2.45
def lens_pos(T):
    """magnifier path: enters from the right before the seam, sweeps across the lump."""
    u = T - TM["pre"]
    x = 1300 - 520 * ease_out(clamp(u / 1.2)) - 160 * math.sin(T * 1.4) * smooth(clamp(u / 1.2))
    y = 900 + 50 * math.sin(T * 1.1)
    return x, y

def shot_A(c, T):
    z = lerp(1.0, 1.08, smooth(seg(T, TM["pre"], TM["L2"])))
    props.ep17_woods_bg(c, T, DAWN, blur=12)
    with camera(c, z, W / 2, 1080):
        props.ep17_log(c, 540, 1140, 1500, T)
        props.ep17_pellet(c, PX, PY, PS, T, rot=-4 + 1.5 * math.sin(T * 1.7), glow=.25)
        if T >= 0: red_ring(c, PX, PY + 10, 420, T, 0.25, sw=14)
    props.ep17_motes(c, T, DAWN, a=.5)
    lx, ly = lens_pos(T)
    def inside(c):
        with camera(c, z, W / 2, 1080):
            c.save(); c.translate(lx, ly); c.scale(1.5, 1.5); c.translate(-lx, -ly)
            props.ep17_log(c, 540, 1140, 1500, T)
            props.ep17_pellet(c, PX, PY, PS, T, rot=-4 + 1.5 * math.sin(T * 1.7), xray=.85)
            c.restore()
    props.ep17_magnifier(c, lx, ly, 230, T, draw_inside=inside, rot=30)
    if T >= -0.3: hook(c, T)

# ---------------------------------------------------------------- B: through the lens: not poop, fur and tiny bones
def shot_B(c, T):
    t0 = TM["L2"]
    props.ep17_woods_bg(c, T, DAWN, blur=16)
    k = ease_out(seg(T, t0, t0 + .4))
    R = lerp(230, 470, k); lx, ly = lerp(lens_pos(t0)[0], 540, k), lerp(lens_pos(t0)[1], 1020, k)
    xr = smooth(seg(T, TM["bones"] - .25, TM["bones"] + .3))
    def inside(c):
        c.drawRect(skia.Rect.MakeWH(W, H), P(hexc("#e8dcc0")))
        props.ep17_woods_bg(c, T, DAWN, blur=20)
        props.ep17_log(c, 540, 1240, 1800, T)
        props.ep17_pellet(c, 540, 1020, 3.0 + .15 * k, T, rot=-6, xray=xr)
    props.ep17_magnifier(c, lx, ly, R, T, draw_inside=inside, rot=35)
    props.ep17_motes(c, T, DAWN, a=.4, seed=9)
    if T < TM["fur"] - .05:
        label(c, T, TM["poop"] - .2, "POOP?", 540, 470, 150, out_t=TM["fur"] - .2, rot=-3)
        red_x(c, 540, 420, 190, T, TM["poop"] + .05)
    if T > TM["fur"] - .1:
        red_arrow(c, 170, 760, 330, 880, T, TM["fur"] - .1)
        label(c, T, TM["fur"] - .05, "FUR", 190, 700, 120)
    if T > TM["bones"] - .1:
        red_arrow(c, 920, 1400, 800, 1180, T, TM["bones"] - .05)
        label(c, T, TM["bones"], "BONES", 820, 1480, 120, fill=YEL)

# ---------------------------------------------------------------- C: rewind six hours (clock spins back, dawn -> night)
def shot_C(c, T):
    t0 = TM["L3"]; t1 = TM["barn"]
    u = smooth(seg(T, t0 + .1, t1 - .1))
    props.ep17_woods_bg(c, T, DAWN, blur=14)
    with layer_alpha(c, u): props.ep17_woods_bg(c, T, NIGHT, blur=14, moon=(760, 420))
    props.ep17_motes(c, T, DAWN if u < .5 else NIGHT, a=.5, seed=4)
    sc = pop(T, t0 - .05, .3)
    hrs = 6.0 - 6.0 * ease_io(seg(T, t0, t1 - .05))                      # 6:00 dawn -> 0:00 midnight, backwards
    if sc > 0:
        c.save(); c.translate(540, 1000); c.scale(sc, sc); c.translate(-540, -1000)
        props.ep17_rewind_arrow(c, 540, 1000, 400, T)
        props.ep17_clock(c, 540, 1000, 300, T, hrs, spin=seg(T, t0, t0 + .3) * (1 - seg(T, t1 - .3, t1)))
        c.restore()
    label(c, T, TM["six"] - .05, "-6 H", 540, 470, 190, fill=YEL, name="Bangers-Regular.ttf")
    speed_lines(c, T, 540, 1000, n=22, r0=520, r1=1400, color=alpha(skia.ColorWHITE, .5), a=.4 * seg(T, t0, t0 + .3) * (1 - seg(T, t1 - .4, t1)))

# ---------------------------------------------------------------- C2: night meadow: the owl spots a mouse
def mouse_x(T): return 700 - 140 * smooth(seg(T, TM["barn"], TM["L4"])) + 20 * math.sin(T * 3)
def shot_C2(c, T):
    t0 = TM["barn"]
    z = lerp(1.06, 1.0, ease_out(seg(T, t0, t0 + .5)))
    props.ep17_woods_bg(c, T, NIGHT, blur=12, moon=(780, 400), ground=1380)
    with camera(c, z, W / 2, 960):
        branch(c, -40, 640, 640, 600, T, NIGHT)
        look = (.6, .9) if T > TM["spots"] - .1 else (.2, .1)
        wide = smooth(seg(T, TM["spots"] - .1, TM["spots"] + .2))
        chars.ep17_owl(c, 300, 430 - 20 * wide, .62, T, look=look, tilt=-10 * wide, seed=1)
        chars.ep17_mouse(c, mouse_x(T), 1520, .7, T, run=.8, look=(1, 0), seed=2)
        props.ep17_fern(c, 120, 1720, 1.4, T, NIGHT); props.ep17_fern(c, 980, 1700, 1.2, T, NIGHT, seed=3)
    props.ep17_motes(c, T, NIGHT, a=.6, seed=5)
    if T > TM["spots"] - .15: red_ring(c, mouse_x(T) + 30, 1500, 170, T, TM["spots"] - .1)

# ---------------------------------------------------------------- D: swoop, no chewing, GULP: swallowed whole
def shot_D(c, T):
    t0 = TM["L4"]; sw0 = t0 - .45
    props.ep17_woods_bg(c, T, NIGHT, blur=12, moon=(780, 400), ground=1380)
    sw = ease_io(seg(T, sw0, t0 + .05))
    gu = TM["gulp"]
    # swoop: from the branch (top-left) down to the mouse, then a close-up on the ground
    if T < t0 + .05:
        x = lerp(300, 560, sw); y = lerp(430, 1380, sw); s = lerp(.62, 1.0, sw)
        chars.ep17_owl(c, x, y, s, T, wings=1, flap=.5 * math.sin(T * 20), talons=sw, look=(.2, 1), tilt=10 * sw, seed=1, lean=-10 * (1 - sw))
        chars.ep17_mouse(c, mouse_x(T), 1520, .7, T, run=.8, seed=2)
        speed_lines(c, T, x, y, n=18, r0=300, r1=1200, color=alpha(skia.ColorWHITE, .5), a=.5)
        return
    shk = shake(T, gu, .35, 18)
    swallow = smooth(seg(T, gu - .15, gu + .2))                            # the tail slips in
    z = 1.0 + .06 * smooth(seg(T, t0, TM["L5"]))
    with camera(c, z, W / 2, 1000, dx=shk[0], dy=shk[1]):
        chars.ep17_owl(c, 540, 1160, 1.45, T, tilt=-18 + 10 * swallow, neck=.4 - .3 * swallow,
                       beak=.75 * (1 - swallow) + .15 * pulse(T, gu + .25, .3), tail_out=1 - swallow, throat=swallow * (1 - .6 * seg(T, gu + .3, gu + 1.0)),
                       lid=.35 * swallow, look=(0, -.3), seed=1)
        props.ep17_fern(c, 100, 1800, 1.6, T, NIGHT); props.ep17_fern(c, 1000, 1820, 1.5, T, NIGHT, seed=3)
    props.ep17_motes(c, T, NIGHT, a=.5, seed=6)
    if T < gu - .1 and T > TM["chew"] - .1:
        label(c, T, TM["chew"] - .05, "NO CHEWING", 540, 380, 110, out_t=gu - .15)
    sc = pop(T, gu - .02, .25, TM["whole"] - .1)
    if sc > 0: text(c, "GULP!", 540, 440, 220, fill=YEL, name="Bangers-Regular.ttf", scale=sc, rot=-6)
    label(c, T, TM["whole"] - .05, "WHOLE!", 540, 440, 190, fill=YEL, name="Bangers-Regular.ttf", rot=-5)
    flash(c, T, gu, .15)

# ---------------------------------------------------------------- E: GULP-CAM: soft parts digested, bones + fur stay
def shot_E(c, T):
    t0 = TM["L5"]
    xray_bg(c, T)
    dig = smooth(seg(T, TM["soft"], TM["but"]))
    def meal(c, cx, cy):
        chars.ep17_mouse(c, cx - 6, cy, .5, T, curl=.85, xray=.35 + .65 * dig, a=1.0, seed=2, look=(0, 1))
        if dig > 0:                                                           # fur tufts left over
            r = rng(77)
            for i in range(10):
                fx, fy = cx - 70 + 140 * r.random(), cy - 50 + 90 * r.random()
                c.drawLine(fx, fy, fx + 18, fy + 6, P(alpha(hexc("#b0a8a4"), .9 * dig), stroke=6))
    z = lerp(1.0, 1.25, smooth(seg(T, t0, TM["L6"])))
    with camera(c, z, W / 2, 1040, dy=170):
        chars.ep17_owl(c, 540, 1000, 2.2, T, xray=1.0, gut=lambda c: props.ep17_gut(c, T, meal=meal, soft=1 - .5 * dig, glow=1 - dig),
                       look=(.1, .3), seed=1)
        if T > TM["bones5"] - .15: red_ring(c, 540, 1066, 250, T, TM["bones5"] - .1)
    gulp_cam_tag(c, T, t0, TM["L7"])
    if T > TM["bones5"] - .15:
        label(c, T, TM["bones5"], "BONES + FUR", 540, 1560, 120, fill=YEL)

# ---------------------------------------------------------------- F: the gizzard packs them into a tight pellet
def shot_F(c, T):
    t0 = TM["L6"]
    xray_bg(c, T, 1)
    pk = ease_io(seg(T, TM["packs"] - .1, TM["pellet"] + .1))
    sq = 1 - .12 * seg(T, TM["packs"] - .2, TM["pellet"] + .2) * (.5 + .5 * math.sin(T * 2 * math.pi * 2.4))
    cx, cy = 540, 1000
    gz = blob(cx, cy, 420 * sq, 360 / sq ** .4, n=14, wob=.03, t=T, seed=4)
    c.drawPath(gz, lin((0, cy - 360), (0, cy + 360), [hexc("#e06a62"), hexc("#7a2230")]))
    c.drawPath(gz, P(alpha(hexc("#bfefff"), .9), stroke=10))
    for i in range(6):
        yy = cy - 250 + i * 100
        c.drawPath(smooth_path([(cx - 380 * sq, yy), (cx, yy - 16), (cx + 380 * sq, yy)], closed=False), P(alpha(hexc("#ffb0a0"), .4), stroke=8))
    c.drawOval(skia.Rect.MakeXYWH(cx - 330 * sq, cy - 270, 660 * sq, 540), P(alpha(hexc("#3a0a14"), .6)))
    r = rng(17)
    if pk < .98:
        for i in range(11):                                                   # scattered bones + fur tufts converge
            a0 = r.random() * 2 * math.pi; rr = 160 + 120 * r.random()
            sx, sy = cx + math.cos(a0) * rr * 1.1, cy + math.sin(a0) * rr * .9
            ex, ey = cx + math.cos(a0) * 50, cy + math.sin(a0) * 30
            px, py = lerp(sx, ex, pk), lerp(sy, ey, pk); ang = a0 + T * .3 * (1 - pk)
            with layer_alpha(c, 1 - pk):
                if i % 3: props._ep17_bone(c, px - 40 * math.cos(ang), py - 40 * math.sin(ang), px + 40 * math.cos(ang), py + 40 * math.sin(ang), 14)
                else:
                    for q in range(5): c.drawLine(px + q * 6, py, px + q * 6 + 24, py + 10, P(hexc("#b0a8a4"), stroke=7))
        if pk < .5:
            c.save(); c.translate(cx - 120 * (1 - pk), cy - 90 * (1 - pk)); chars.ep17_skull_path_draw(c, 1.1); c.restore()
    props.ep17_pellet(c, cx, cy, .3 + 1.1 * pk, T, rot=-6, xray=1 - .6 * seg(T, TM["pellet"], TM["pellet"] + .4), a=seg(pk, .2, .6))
    gulp_cam_tag(c, T, TM["L5"], TM["L7"])
    label(c, T, TM["gizzard"] - .05, "GIZZARD", 540, 470, 130, out_t=TM["pellet"] - .2)
    label(c, T, TM["pellet"] - .05, "PELLET", 540, 1560, 150, fill=YEL)
    if T > TM["tight"] - .1: red_ring(c, cx, cy, 260, T, TM["tight"] - .1)

# ---------------------------------------------------------------- G: hours later: the owl coughs it back up
def shot_G(c, T):
    t0 = TM["L7"]
    props.ep17_woods_bg(c, T, MORN, blur=12)
    hk = TM["coughs"]
    z = 1.0 + .05 * smooth(seg(T, t0, TM["L8"]))
    st = smooth(seg(T, hk - .35, hk)) * (1 - smooth(seg(T, hk + .35, hk + .7)))   # neck stretch + beak open
    with camera(c, z, W / 2, 900):
        branch(c, -40, 1260, 1120, 1220, T, MORN)
        oy, os_ = 900 + 20 * st, 1.35
        chars.ep17_owl(c, 540, oy, os_, T, neck=.5 * st, beak=st, lid=.5 * st, look=(0, .6), seed=1)
        # pellet: out of the beak at the cough, then falls past the branch
        if T > hk - .05:
            u = T - hk
            by = oy + os_ * (-90 - 70 * .5 - 120 + 95)
            py = by + 90 * clamp(u / .25) + 2400 * max(0, u - .3) ** 2
            props.ep17_pellet(c, 540, py, .35 + .15 * clamp(u / .25), T, rot=20 * u)
    props.ep17_motes(c, T, MORN, a=.5, seed=8)
    if T < TM["coughs"] - .3:                                               # small forward-running clock
        props.ep17_clock(c, 860, 400, 110, T, 0 + 6 * ease_io(seg(T, t0 - .1, TM["coughs"] - .5)), spin=.8)
        label(c, T, TM["hours"] - .05, "+6 H", 860, 590, 100, fill=YEL, out_t=TM["coughs"] - .35)
    label(c, T, hk, "HACK!", 760, 460, 180, fill=YEL, name="Bangers-Regular.ttf", rot=8)

# ---------------------------------------------------------------- H/I: twist: scientists open it, tiny skulls tell what it ate
def shot_H(c, T):
    t0 = TM["L8"]
    props.ep17_lab_bg(c, T, blur=12)
    sl = ease_out(seg(T, t0, t0 + .45))
    k = ease_io(seg(T, TM["love"], TM["skulls"] + .1))
    cx, cy = 540, lerp(2100, 1180, sl)
    skg = smooth(seg(T, TM["skulls"] - .1, TM["skulls"] + .3))
    z = lerp(1.0, 1.3, smooth(seg(T, TM["skulls"] - .2, TM["exactly"])))
    with camera(c, z, 540, lerp(1120, 1000, smooth(seg(T, TM["skulls"] - .2, TM["exactly"])))):
        props.ep17_tray(c, cx, cy, 900, 640, T)
        if k < .02: props.ep17_pellet(c, cx, cy - 40, 1.4, T, rot=-4)
        else: props.ep17_pellet_open(c, cx, cy - 20, 1.25, T, k=k, skull_glow=skg)
        tp = (cx + 230 - 120 * k + 20 * math.sin(T * 2), cy - 120 - 40 * k)
        props.ep17_tweezers(c, tp[0], tp[1], T, rot=-35, pinch=.5 + .5 * math.sin(T * 3))
        if T > TM["skulls"] - .1: red_ring(c, cx, cy - 32, 140, T, TM["skulls"] - .05)
        if T > TM["ate"] - .1:                                              # ghost of the mouse it came from
            ga = smooth(seg(T, TM["ate"] - .1, TM["ate"] + .3))
            chars.ep17_mouse(c, cx - 40, cy - 400, .9, T, a=.6 * ga, seed=2, look=(-.4, .5))
    label(c, T, TM["twist"] - .05, "TWIST!", 540, 430, 160, fill=YEL, name="Bangers-Regular.ttf", out_t=TM["L9"] - .1)
    flash(c, T, t0, .12)

# ---------------------------------------------------------------- J: one or two a day (pellets drop onto the log) -> loop to A
def shot_J(c, T):
    t0 = TM["L10"]
    props.ep17_woods_bg(c, T, DAWN, blur=12)
    with camera(c, 1.0, W / 2, 960):
        branch(c, -40, 500, 1120, 470, T, DAWN)
        chars.ep17_owl(c, 700, 260, .55, T, look=(-.3, .8), lid=.2, seed=1)
        props.ep17_log(c, 540, 1240, 1500, T)
        for i, tt in enumerate((TM["one"] - .2, TM["two"] - .2)):
            if T > tt:
                u = T - tt; land = 1180
                py = min(land, 420 + 2600 * u ** 2); bnc = 30 * math.exp(-8 * max(0, u - .4)) * abs(math.sin(14 * max(0, u - .4))) if py >= land else 0
                props.ep17_pellet(c, 400 + 260 * i, py - bnc, .8, T, rot=-6 + 8 * i, seed=i)
    props.ep17_motes(c, T, DAWN, a=.5, seed=10)
    label(c, T, TM["one"] - .05, "1-2", 540, 520, 230, fill=YEL, name="Bangers-Regular.ttf", rot=-5)
    label(c, T, TM["day"] - .05, "A DAY", 540, 690, 130)

# ---------------------------------------------------------------- timeline
def draw(c, T, ctx):
    if T < TM["L2"] - .02 or T >= TM["loop"]:
        shot_A(c, T - TM["END"] if T >= TM["loop"] else T)
    elif T < TM["L3"] - .05: shot_B(c, T)
    elif T < TM["barn"] - .05: shot_C(c, T)
    elif T < TM["L4"] - .45: shot_C2(c, T)
    elif T < TM["L5"] - .05: shot_D(c, T)
    elif T < TM["L6"] - .05: shot_E(c, T)
    elif T < TM["L7"] - .05: shot_F(c, T)
    elif T < TM["L8"] - .05: shot_G(c, T)
    elif T < TM["L10"] - .05: shot_H(c, T)
    else: shot_J(c, T)
