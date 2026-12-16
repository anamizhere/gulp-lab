"""EP18 Japanese eel escape: heist / escape mission (prison break on an X-ray), calm night-shift aquarium keeper.
Pure functions of T synced to word times. Owner rule (8 Dec): NO narration captions; only sparse labels / numbers / sound words."""
from engine.lib import *
from engine import chars, props
import re

CAPTIONS = False
MBLUR = []
GRAIN = 0.04
VIGNETTE_STRENGTH = 0.55

RIV = props.EP18_PAL_RIVER; DUSK = props.EP18_PAL_DUSK
YEL = hexc("#ffd83a"); RED = hexc("#ff2d3b"); CYAN = hexc("#8fe6ff"); GRN = hexc("#3dff7a")
ESC = chars.EP18_ROUTE_ESC
EEL_L, EEL_W = 300.0, 22.0                 # eel length / head half-width in fish-local units
S_JUNC, S_GILL = 274.0, 331.0              # arc length along ESC: oesophagus junction, gill slit
TM = {}

def setup(ctx):
    TL = ctx["TL"]; L = TL["lines"]; Wd = TL["words"]
    def wf(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]["s"]
    END = TL["end"]
    TM.update(END=END, **{k: v["s"] for k, v in L.items()}, **{k + "e": v["e"] for k, v in L.items()})
    TM["swallowed"] = wf("L1", "swallow"); TM["how"] = wf("L1", "^how"); TM["escape"] = wf("L1", "escape")
    TM["plan"] = wf("L2", "plan"); TM["deep"] = wf("L2", "deep"); TM["hungry"] = wf("L2", "hungry"); TM["stomach"] = wf("L2", "stomach")
    TM["scientists"] = wf("L3", "scientist"); TM["xray"] = wf("L3", "x-?ray"); TM["video"] = wf("L3", "video")
    TM["step1"] = wf("L4", "first"); TM["way"] = wf("L4", "way"); TM["up4"] = wf("L4", r"^up")
    TM["turns"] = wf("L5", "turns"); TM["crawls"] = wf("L5", "crawl"); TM["tail5"] = wf("L5", "tail"); TM["first"] = wf("L5", "first")
    TM["step2"] = wf("L6", "^but"); TM["exit"] = wf("L6", "exit"); TM["mouth"] = wf("L6", "mouth")
    TM["gills"] = wf("L7", "gill"); TM["tail7"] = wf("L7", "tail"); TM["pokes"] = wf("L7", "poke"); TM["out7"] = wf("L7", r"^out")
    TM["wriggles"] = wf("L8", "wriggle"); TM["free"] = wf("L8", "free"); TM["minute"] = wf("L8", "minute")
    TM["thirty"] = wf("L9", "thirty"); TM["swallowed9"] = wf("L9", "swallow"); TM["nine"] = wf("L9", "nine"); TM["escaped"] = wf("L9", "escaped")
    TM["most"] = wf("L10", "most"); TM["make"] = wf("L10", "make"); TM["but"] = wf("L10", "^but"); TM["watch"] = wf("L10", "watch")
    TM["loop"] = TM["but"] - 0.08                 # 'But watch this one' plays over shot A at negative time -> seamless loop into L1
    TM["pre"] = TM["loop"] - END
    TM["snap"] = TM["L8e"] + 0.02                 # payoff: the fish gulps at empty water (GULP sting)
    MBLUR[:] = [(TM["L2"] - .1, TM["L2"] + .12, 3), (TM["hungry"] - .05, TM["stomach"] + .1, 4), (TM["L3"] - .1, TM["L3"] + .1, 3),
                (TM["L8"] - .1, TM["L8"] + .12, 3), (TM["snap"] - .1, TM["snap"] + .25, 4), (TM["loop"] - .1, TM["loop"] + .12, 3)]

# ---------------------------------------------------------------- helpers
def label(c, T, t0, s, x, y, size=120, fill=skia.ColorWHITE, out_t=None, rot=-4, name="LilitaOne-Regular.ttf"):
    sc = pop(T, t0, .25, out_t)
    if sc > 0: text(c, s, x, y, size, fill=fill, scale=sc, rot=rot, name=name)

def red_x(c, x, y, r, T, t0):
    marker_stroke(c, [(x - r, y - r * .8), (x + r, y + r * .8)], T, t0, .18, color=RED, sw=22)
    marker_stroke(c, [(x + r, y - r * .8), (x - r, y + r * .8)], T, t0 + .15, .18, color=RED, sw=22)

def gulp_cam_tag(c, T, t0, t1):
    a = seg(T, t0, t0 + .2) * (1 - seg(T, t1 - .2, t1))
    if a <= 0: return
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(70, 196, 380, 92), 22, 22)
    c.drawRRect(r, P(alpha(hexc("#061428"), .8 * a))); c.drawRRect(r, P(alpha(CYAN, a), stroke=5))
    c.drawCircle(112, 242, 14, P(alpha(RED, a * (.5 + .5 * (math.sin(T * 9) > 0)))))
    text(c, "GULP-CAM", 280, 270, 70, fill=CYAN, a=a)

def wl(px, py, F):
    """fish-local -> world for a fish placement F=(x, y, s, rot)."""
    return chars.ep18_sleeper_to_world(F[0], F[1], F[2], px, py, F[3])

OUT_CLIP = [(196, 20), (206, 700), (-900, 700), (-900, 20 + .408 * 1096)]      # fish-local region outside, behind the gill slit
def clip_outside(c):
    p = skia.Path(); p.moveTo(*OUT_CLIP[0])
    for q in OUT_CLIP[1:]: p.lineTo(*q)
    p.close(); c.clipPath(p, doAntiAlias=True)

def eel_esc(c, T, p, xray=0.0, glow=0.0, wig=7.0, worried=0.0):
    """eel on the escape route, TAIL FIRST: tail tip at arc length p, head at p - EEL_L (fish-local coords)."""
    chars.ep18_eel(c, chars.ep18_spine(ESC, p - EEL_L, p, T, wig=wig, speed=9), EEL_W, T, xray=xray, glow=glow, look=(1, -.2), worried=worried)

def stomach_loop():
    return [(-40 + 105 * math.cos(-a * math.pi / 18), 46 + 48 * math.sin(-a * math.pi / 18)) for a in range(0, 145)]
LOOP = stomach_loop(); LOOP_L = chars.ep18_route_len(LOOP)
def eel_circling(c, T, xray=1.0, glow=.6):
    p = 260 + 120 * T
    p = p % (LOOP_L / 4) + LOOP_L / 4                   # circling, head first, stays on the loop route
    chars.ep18_eel(c, chars.ep18_spine(LOOP, p, p - EEL_L * .9, T, wig=5, speed=8), EEL_W, T, xray=xray, glow=glow)

FXR = (520, 1010, 1.15, -4)                             # full-frame X-ray fish placement

# ---------------------------------------------------------------- A: X-ray, the tail already poking out of the gill (frame 0 + loop shot for T<0)
def shot_A(c, T):
    props.ep18_xray_bg(c, T)
    z = lerp(1.55, 1.65, smooth(seg(T, TM["pre"], TM["L2"])))
    gx, gy = wl(*chars.EP18_GILL_EXIT, FXR); fx, fy = wl(110, 60, FXR)
    p = S_GILL + 150 + 18 * math.sin(T * 2.4)
    with camera(c, z, fx, fy - 40):
        chars.ep18_sleeper(c, *FXR[:3], T, rot=FXR[3], xray=1, gill=.7 + .3 * math.sin(T * 5), look=(.4, .6),
                           inside=lambda c: eel_esc(c, T, p, xray=1, glow=.8, wig=10),
                           outside=lambda c: (c.save(), clip_outside(c), eel_esc(c, T, p, xray=1, glow=1, wig=10), c.restore()))
        if T >= 0: red_ring(c, gx - 20, gy + 60, 150, T, .3, sw=10)
    bubbles(c, T, (60, 300, 1020, 1700), n=10, seed=4, a=.35, rmax=10, speed=80)
    a = 1 - seg(T, 2.0, 2.3)
    s = pop(T, -0.3, .3) if T < 0 else 1.0
    if T >= -0.3 and a > 0:
        text(c, "EATEN...", W / 2, 360, 130, fill=skia.ColorWHITE, name="Bangers-Regular.ttf", scale=s, a=a, rot=-4)
        text(c, "THEN ESCAPED?", W / 2, 510, 150, fill=YEL, name="Bangers-Regular.ttf", scale=s * (1 + .02 * math.sin(T * 6)), a=a, rot=-4)

# ---------------------------------------------------------------- B: rewind to the river: the dark sleeper gulps the eel whole
FB = (400, 1040, 1.05, 0)
GULP_R = [(900, -220), (760, -120), (600, -30), (470, 0), (350, 14), (250, 16), (140, 22), (30, 40), (-100, 52)]
def shot_B(c, T):
    t0 = TM["L2"]
    props.ep18_river_bg(c, T, RIV, blur=12)
    open_k = smooth(seg(T, TM["hungry"] - .35, TM["hungry"])) * (1 - smooth(seg(T, TM["stomach"] + .05, TM["stomach"] + .3)))
    sw = ease_in(seg(T, TM["hungry"] - .05, TM["stomach"] + .1))
    p = 470 + 70 * seg(T - .3, t0 - .3, TM["hungry"]) + 520 * sw              # head arc length on GULP_R (mouth at ~600)
    bul = smooth(seg(T, TM["stomach"], TM["stomach"] + .2)) * (1 - .6 * seg(T, TM["stomach"] + .3, TM["L3"]))
    z = lerp(1.5, 1.62, smooth(seg(T, t0, TM["L3"])))
    sx, sy = shake(T, TM["stomach"] + .05, .3, 14)
    fx, fy = wl(250, 20, FB)
    with camera(c, z, fx + sx, fy + 40 + sy):
        def outside(c):
            if p - EEL_L > 900: return
            c.save(); cp = chars.ep18_sleeper_body(); c.clipPath(cp, skia.ClipOp.kDifference, True)
            chars.ep18_eel(c, chars.ep18_spine(GULP_R, p, p - EEL_L, T, wig=12 * (1 - sw) + 4, speed=10), EEL_W, T,
                           look=(1, .2), worried=seg(T, TM["hungry"] - .3, TM["hungry"]), mouth=.5)
            c.restore()
        chars.ep18_sleeper(c, *FB[:3], T, rot=FB[3], mouth=open_k, look=(.9, -.3), cheeks=bul, smug=bul, outside=outside)
        if open_k > .2:                                                        # suction streaks into the mouth
            mx, my = wl(360, 20, FB)
            for k in range(7):
                u = (T * 3 + k / 7) % 1; an = -.5 + k * .16
                x0, y0 = mx + math.cos(an) * (300 - 240 * u), my + math.sin(an) * (300 - 240 * u)
                c.drawLine(x0, y0, x0 - math.cos(an) * 60, y0 - math.sin(an) * 60, P(alpha(skia.ColorWHITE, .5 * open_k * (1 - u)), stroke=5))
    props.ep18_particles(c, T, RIV, a=.45)
    label(c, T, TM["stomach"] - .02, "GULP!", 540, 470, 190, fill=YEL, name="Bangers-Regular.ttf", rot=-6)
    flash(c, T, t0, .12)

# ---------------------------------------------------------------- C: the night-shift X-ray monitor
def shot_C(c, T):
    t0 = TM["L3"]
    c.drawRect(skia.Rect.MakeWH(W, H), rad((540, 900), 1300, [hexc("#1e3a44"), hexc("#081216")]))
    with blurred(c, 12):                                                       # the tanks glowing behind
        for k in range(3):
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-80 + k * 420, 200, 360, 1300), 30, 30), P(alpha(hexc("#2a7a8a"), .35)))
    k = ease_out(seg(T, t0 - .05, t0 + .4))
    mw, mh = lerp(1240, 960, k), lerp(1260, 980, k)
    def screen(c, r):
        props.ep18_xray_bg(c, T)
        F = (r.centerX() + 10, r.centerY() + 20, .95 * r.width() / 900, -4)
        chars.ep18_sleeper(c, *F[:3], T, rot=F[3], xray=1, look=(.4, .5), inside=lambda c: eel_circling(c, T, glow=.8))
        if T > TM["video"] - .15:
            ex, ey = wl(-40, 46, F); red_ring(c, ex, ey, 150, T, TM["video"] - .15, sw=12)
    props.ep18_monitor(c, 540, 1000, mw, mh, T, draw_inside=screen)
    props.ep18_particles(c, T, RIV, n=16, a=.3, seed=12)
    label(c, T, TM["scientists"] - .05, "X-RAY", 540, 400, 170, fill=CYAN, name="Bangers-Regular.ttf", rot=-4)

# ---------------------------------------------------------------- D/E/F/G: the escape plan on the X-ray (GULP-CAM)
def route_world(F, s0, s1, n=30):
    return [wl(*chars.ep18_route_pt(ESC, lerp(s0, s1, i / (n - 1)))[0], F) for i in range(n)]

def dotted(c, pts, T, t0, dur=.5, col=None, gap=34):
    """dotted marker route drawn on over time + arrow head."""
    k = ease_out(seg(T, t0, t0 + dur))
    if k <= 0: return
    col = col or YEL; tot = 0; d = [0]
    for i in range(1, len(pts)): d.append(d[-1] + math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]))
    L = d[-1] * k; s = 0; j = 0
    while s < L:
        while j < len(d) - 2 and d[j + 1] < s: j += 1
        u = (s - d[j]) / ((d[j + 1] - d[j]) or 1); x = lerp(pts[j][0], pts[j + 1][0], u); y = lerp(pts[j][1], pts[j + 1][1], u)
        c.drawCircle(x, y, 12, P(hexc("#14121c"))); c.drawCircle(x, y, 8, P(col)); s += gap
    if k > .95:
        (x0, y0), (x1, y1) = pts[-2], pts[-1]
        ap = props.ep18_arrow_path(x1 - (x1 - x0) * 3, y1 - (y1 - y0) * 3, x1 + (x1 - x0) * 2, y1 + (y1 - y0) * 2, w=0, head=60)
        c.drawPath(ap, P(col)); c.drawPath(ap, P(hexc("#14121c"), stroke=5))

def eel_p_plan(T):
    """tail-tip arc length during the plan shots."""
    a = TM["turns"] - .1
    p = lerp(30, S_JUNC - 10, ease_io(seg(T, a, TM["first"] + .3)))                 # L5: crawls back up, tail first
    p += 8 * math.sin(T * 6) * seg(T, TM["L6"], TM["gills"])                       # L6: hesitates at the junction
    p = lerp(p, S_GILL + 160, ease_out(seg(T, TM["tail7"] - .1, TM["out7"] + .2)))   # L7: the tail pokes out of the gill
    return p

def shot_plan(c, T):
    props.ep18_xray_bg(c, T)
    F = FXR
    t_turn = TM["turns"] - .1
    zoom = 1.42 + .06 * smooth(seg(T, TM["L5"], TM["L6"])) + .2 * smooth(seg(T, TM["gills"] - .1, TM["gills"] + .4))
    gx, gy = wl(*chars.EP18_GILL_EXIT, F); fx, fy = wl(120, 40, F)
    kz = smooth(seg(T, TM["gills"] - .1, TM["gills"] + .4))
    cx = lerp(fx, gx - 30, kz); cy = lerp(fy, gy + 60, kz)
    sx, sy = shake(T, TM["gills"], .3, 12)
    p = eel_p_plan(T)
    gill = smooth(seg(T, TM["gills"] - .2, TM["gills"] + .2))
    def inside(c):
        if T < t_turn: eel_circling(c, T)
        else: eel_esc(c, T, p, xray=1, glow=.7 + .3 * math.sin(T * 8), worried=seg(T, TM["L6"], TM["mouth"]) * (1 - seg(T, TM["gills"], TM["gills"] + .2)))
    def outside(c):
        if T >= t_turn and p > S_GILL:
            c.save(); clip_outside(c); eel_esc(c, T, p, xray=1, glow=1); c.restore()
    with camera(c, zoom, cx + sx, cy + sy):
        chars.ep18_sleeper(c, *F[:3], T, rot=F[3], xray=1, gill=gill, look=(.4, .6), inside=inside, outside=outside)
        if T < TM["L6"]:                                                         # STEP 1: the way back up
            dotted(c, route_world(F, -60, S_JUNC - 20), T, TM["way"] - .1, .6)
        if TM["L6"] - .05 <= T < TM["gills"] + .2:                               # STEP 2: the mouth is NOT the exit
            mx, my = wl(290, -140, F)
            sa = seg(T, TM["exit"] - .2, TM["exit"]) * (1 - seg(T, TM["gills"], TM["gills"] + .2))
            props.ep18_exit_sign(c, mx, my, .6 * back(min(1, sa)) if sa < 1 else .6, T, lit=.5, arrow=1, a=min(1, sa * 2))
            if T > TM["mouth"] - .05: red_x(c, mx, my, 110, T, TM["mouth"] - .05)
        if T >= TM["gills"] - .1:                                                # twist: the gill EXIT lights up
            ex, ey = wl(40, 230, F)
            props.ep18_exit_sign(c, ex, ey, .6, T, lit=seg(T, TM["gills"] - .1, TM["gills"] + .3) * 1.0, arrow=1)
            red_ring(c, gx - 15, gy + 45, 110, T, TM["gills"], sw=9)
            red_arrow(c, ex + 120, ey - 40, gx - 40, gy + 70, T, TM["gills"] + .1, sw=9)
        if TM["tail5"] - .1 <= T < TM["L6"] - .05:                               # TAIL FIRST pointer
            (tx, ty), _ = chars.ep18_route_pt(ESC, p); tx, ty = wl(tx, ty, F)
            red_arrow(c, tx + 90, ty - 170, tx + 12, ty - 25, T, TM["tail5"] - .05, sw=9)
    bubbles(c, T, (60, 300, 1020, 1700), n=8, seed=6, a=.3, rmax=10, speed=70)
    gulp_cam_tag(c, T, TM["L4"] - .1, TM["L8"])
    label(c, T, TM["step1"] - .05, "STEP 1", 540, 470, 160, fill=YEL, name="Bangers-Regular.ttf", out_t=TM["L5"] - .1)
    label(c, T, TM["tail5"] - .05, "TAIL FIRST", 540, 470, 150, fill=skia.ColorWHITE, out_t=TM["L6"] - .1)
    label(c, T, TM["step2"] - .05, "STEP 2", 540, 470, 160, fill=YEL, name="Bangers-Regular.ttf", out_t=TM["gills"] - .15)
    label(c, T, TM["gills"] - .05, "GILLS!", 540, 470, 190, fill=GRN, name="Bangers-Regular.ttf", rot=-6)
    flash(c, T, TM["gills"], .14)

# ---------------------------------------------------------------- H: real view: it wriggles free; the fish snaps at empty water
FH = (420, 1020, 1.05, -2)
def shot_H(c, T):
    t0 = TM["L8"]
    props.ep18_river_bg(c, T, DUSK, blur=12)
    p = lerp(S_GILL + 160, S_GILL + EEL_L + 60, ease_io(seg(T, t0, TM["free"] + .1)))
    p += 520 * max(0, T - TM["free"] - .1) ** 1.3                                    # darts away
    snap = TM["snap"]
    mouth = smooth(seg(T, snap - .25, snap)) * (1 - smooth(seg(T, snap + .05, snap + .2)))
    lunge = 60 * smooth(seg(T, snap - .25, snap)) * (1 - smooth(seg(T, snap + .2, snap + .8)))
    F = (FH[0] + lunge, FH[1] + lunge * .3, FH[2], FH[3] + 6 * smooth(seg(T, snap - .25, snap)))
    puzz = smooth(seg(T, snap + .25, snap + .5))
    sx, sy = shake(T, snap, .3, 16)
    gx, gy = wl(100, 120, FH)
    with camera(c, 1.45, gx + 40 + sx, gy - 60 + sy):
        def outside(c):
            c.save(); clip_outside(c); eel_esc(c, T, p, wig=12 if T < TM["free"] + .2 else 16, worried=0); c.restore()
        chars.ep18_sleeper(c, *F[:3], T, rot=F[3], gill=1 - seg(T, TM["free"] + .1, TM["free"] + .4), mouth=mouth, look=(.3, .9) if T < snap else (1, 0),
                           puzzled=puzz, outside=outside)
    props.ep18_particles(c, T, DUSK, a=.45, seed=9)
    props.ep18_stopwatch(c, 870, 420, 120, T, 56 * ease_io(seg(T, t0, TM["minute"] + .1)), a=seg(T, t0 - .05, t0 + .2))
    label(c, T, TM["minute"] - .05, "1 MIN", 870, 620, 100, fill=YEL)
    label(c, T, TM["free"] - .05, "FREE!", 360, 440, 170, fill=GRN, name="Bangers-Regular.ttf", out_t=snap - .15)
    label(c, T, snap, "GULP?", 400, 470, 180, fill=YEL, name="Bangers-Regular.ttf", rot=-8)
    flash(c, T, snap, .12)

# ---------------------------------------------------------------- I/J: the tally: 9 of 32 escaped; most didn't
def shot_I(c, T):
    t0 = TM["L9"]
    props.ep18_river_bg(c, T, RIV, blur=16)
    c.drawRect(skia.Rect.MakeWH(W, H), P(alpha(hexc("#0a0e06"), .45)))
    k = ease_out(seg(T, t0 - .05, TM["swallowed9"] + .2))
    hi = smooth(seg(T, TM["nine"] - .1, TM["nine"] + .25))
    dim = seg(T, TM["most"], TM["make"] + .3)
    z = 1.0 + .04 * smooth(seg(T, t0, TM["loop"]))
    with camera(c, z, 540, 1060):
        props.ep18_tally(c, 540, 1060, T, k=k, hi=hi, cell=118, a=1.0, dim=dim)
    props.ep18_particles(c, T, RIV, n=20, a=.35, seed=14)
    label(c, T, TM["thirty"] - .05, "32", 540, 470, 200, fill=skia.ColorWHITE, name="Bangers-Regular.ttf", out_t=TM["nine"] - .1)
    label(c, T, TM["nine"] - .05, "9/32", 540, 470, 230, fill=GRN, name="Bangers-Regular.ttf", rot=-5)
    label(c, T, TM["escaped"] - .05, "ESCAPED", 540, 640, 120, fill=YEL)

# ---------------------------------------------------------------- timeline
def draw(c, T, ctx):
    if T < TM["L2"] - .02 or T >= TM["loop"]:
        shot_A(c, T - TM["END"] if T >= TM["loop"] else T)
    elif T < TM["L3"] - .05: shot_B(c, T)
    elif T < TM["L4"] - .05: shot_C(c, T)
    elif T < TM["L8"] - .05: shot_plan(c, T)
    elif T < TM["L9"] - .05: shot_H(c, T)
    else: shot_I(c, T)
