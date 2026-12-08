"""EP07 Frog: GULP-CAM X-ray inside the head. Shots are pure functions of T synced to word times.
Owner rule (8 Dec): NO narration captions. Only sparse labels / numbers / sound words."""
from engine.lib import *
from engine import chars, props
import re

CAPTIONS = False
MBLUR = []
GRAIN = 0.045
VIGNETTE_STRENGTH = 0.5

PAL_A = dict(top=hexc("#0b1d3a"), mid=hexc("#134e4a"), low=hexc("#0a2a22"), glow=hexc("#bdf5ff"), reed=hexc("#1f5a3a"), water=hexc("#0e3b45"))
PAL_B = dict(top=hexc("#140b33"), mid=hexc("#3b2a73"), low=hexc("#10263a"), glow=hexc("#ffe6a8"), reed=hexc("#2b4a2f"), water=hexc("#1a2f55"))
PAL_C = dict(top=hexc("#3a0b2e"), mid=hexc("#8c1d4f"), low=hexc("#2b0a1f"))
PAL_D = dict(top=hexc("#05283a"), mid=hexc("#0b6e75"), low=hexc("#052019"))
PAL_E = dict(top=hexc("#2b1505"), mid=hexc("#7a3e0b"), low=hexc("#1c3412"), glow=hexc("#ffd9a0"), reed=hexc("#4a5a1f"), water=hexc("#2a3a1a"))
PAL_I = hexc("#1a0b33")
PAL_J = dict(top=hexc("#05232e"), mid=hexc("#0e5a4f"), low=hexc("#081a14"))

TM = {}

def setup(ctx):
    TL = ctx["TL"]; L = TL["lines"]; Wd = TL["words"]
    def wfind(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]["s"]
    END = TL["end"]
    TM.update(END=END, **{k: v["s"] for k, v in L.items()}, **{k + "e": v["e"] for k, v in L.items()})
    TM["snap"] = wfind("L2", "snap"); TM["flips"] = wfind("L2", "flips")
    TM["ten"] = wfind("L3", "ten"); TM["runny"] = wfind("L4", "runny"); TM["thick"] = wfind("L4", "thick"); TM["grips"] = wfind("L4", "sticky")
    TM["chew"] = wfind("L5", "chew"); TM["how"] = wfind("L5", "how")
    TM["eyes6"] = wfind("L6", "eyes"); TM["sink"] = wfind("L7", "sink"); TM["mouth7"] = wfind("L7", "mouth")
    TM["shove"] = wfind("L8", "shove"); TM["throat"] = wfind("L8", "throat"); TM["gulp"] = wfind("L8", "gulp")
    TM["stopped"] = wfind("L9", "stopped"); TM["num"] = wfind("L10", "seventy"); TM["swallows"] = wfind("L10", "swallows")
    TM["blinks"] = wfind("L11", "blinks"); TM["watch"] = wfind("L11", "watch")
    TM["loop"] = TM["L11"] - 0.05          # the closing shot IS shot A at negative time -> seamless loop
    MBLUR[:] = [(TM["snap"] - .25, TM["snap"] + .2, 4), (TM["L6"] - .05, TM["L6"] + .3, 3), (TM["gulp"] - .1, TM["gulp"] + .3, 3)]

# ---------------------------------------------------------------- A: hook close-up (also the loop shot for T<0)
def shot_A(c, T):
    """Frog face fills the frame, cricket legs kicking out of the mouth, eyeballs squeezing down (blink-swallow)."""
    pre = TM["loop"] - TM["END"]                           # negative start of the loop shot
    k = smooth(seg(T, pre, 0.0)) if T < 0 else 1.0
    z = lerp(0.78, 1.12, k) + 0.025 * max(T, 0)
    # eyes sink in a gulp rhythm; at T<0 they start sinking just before frame 0 ("watch closely")
    if T < 0:
        sink = 0.55 * ease_in(seg(T, -0.9, 0.0))
        legs = smooth(seg(T, pre + .2, pre + .8))
    else:
        sink = 0.55 + 0.45 * math.sin(math.pi * clamp(T / 1.1)) if T < 1.1 else 0.55 * (1 - ease_out(seg(T, 1.1, 1.5))) + 0.6 * pulse(T, 2.2, .6)
        legs = 1.0 - smooth(seg(T, 1.8, 2.4))
    props.pond_bg(c, T, PAL_A, blur=12)
    with camera(c, z, W / 2, 1000, 0, 0, 40):
        props.lily_pad(c, W / 2 + 40, 1460, 520, T, seed=1)
        chars.frog_front(c, W / 2, 1060, 1.0, T, sink=sink, legs_out=legs, throat=.25 + .35 * sink, look=(.1, .4), cheeks=.5)
    for i, x in enumerate((60, 1010)): props.reed_fg(c, T, x, 760 + 120 * i, seed=i)
    # hook text, top third, ≤5 words, gone by 2.4 s
    if T > -0.2:   # the hook pops in from -0.2 s, so it is already growing at the loop seam
        a = 1 - seg(T, 2.1, 2.4)
        text(c, "EYES IN?!", W / 2, 400, 150, fill=hexc("#ffd83a"), scale=max(pop(T, -0.2, .25), .0) if T > -0.2 else 0, a=a, rot=-4,
             name="Bangers-Regular.ttf")
        red_arrow(c, 250, 470, 330, 600, T, 0.25)
        red_arrow(c, 830, 470, 750, 600, T, 0.35)
    else:
        ey = 1060 - 40 + 10 * sink - 200 + 112 * .75 * sink
        ra = 1 - seg(T, -0.45, -0.2)
        if ra > 0 and T <= -0.2:
            with layer_alpha(c, ra): red_ring(c, W / 2 + 230 * z, H / 2 + 40 + (ey - 1000) * z, 150 * z, T, TM["watch"] - TM["END"])

def pulse(t, t0, dur):
    return math.sin(math.pi * seg(t, t0, t0 + dur))

# ---------------------------------------------------------------- B: the tongue strike (slow-mo on the hit)
CRK_W = (470, -600)   # cricket position in frog-local world (frog origin at the ground)
def pond_side(c, T, pal, cam, frog_kw, cricket_kw=None, fg=True):
    z, cx, cy = cam[:3]; dx, dy = (cam[3], cam[4]) if len(cam) > 3 else (0, 0)
    props.pond_bg(c, T, pal, cam_x=cx - 400, blur=12, horizon=1150)
    with camera(c, z, cx, cy, 0, dx, dy):
        props.lily_pad(c, 60, 30, 560, T, seed=2)
        chars.frog_side(c, -150, 0, 1.0, T, **frog_kw)
        if cricket_kw: chars.cricket(c, **cricket_kw)
    if fg:
        for i, x in enumerate((40, 1050)): props.reed_fg(c, T, x, 640 + 200 * i, seed=3 + i)

def strike(T):
    ts = TM["snap"]
    ext = ease_out(seg(T, ts - .22, ts - .02))              # out fast
    ret = ease_io(seg(T, ts + .35, TM["L3"] + .1))           # back slower, with the bug
    return ext * (1 - ret), ext, ret

def shot_B(c, T):
    t0, ts = TM["L2"], TM["snap"]
    e, ext, ret = strike(T)
    tx, ty = CRK_W[0] + 150, CRK_W[1] + 160   # frog-local coords are offset by -150 (frog drawn at x=-150)
    tongue = dict(tx=tx - 0 - (-150) - 150, ty=ty, ext=e, arc=.6)
    tongue = dict(tx=CRK_W[0] + 150, ty=CRK_W[1] + 40, ext=e, arc=.5)
    cam_z = lerp(1.12, 1.22, seg(T, t0, ts))
    hit = T >= ts - .02
    if hit:  # cricket stuck to the tongue pad
        jx, jy = 330, -228 + 120 * .8
        px = lerp(jx, tongue["tx"], e) - 150; py = lerp(jy, tongue["ty"], e)
        ck = dict(x=px + 60, y=py - 30, s=.9, T=T, rot=-20 + 30 * math.sin(T * 20), kick=1.0, look=(-1, .3))
    else:
        ck = dict(x=CRK_W[0], y=CRK_W[1], s=.9, T=T, rot=-8, kick=.2, look=(1, 0))
    pond_side(c, T, PAL_B, (cam_z, 140, -390, 0, 60),
              dict(mouth=.8 * smooth(seg(T, ts - .3, ts - .15)) * (1 - seg(T, TM["L3"] - .1, TM["L3"] + .1)), tongue=tongue,
                   look=(1, -.2), throat=.2), ck)
    if ts - .25 < T < ts + .25:
        speed_lines(c, T, 700, 850, n=18, angle=0, spread=.25, a=.6)
    props.sound_word(c, T, ts, "SNAP!", 760, 520, 220, color=hexc("#ffd83a"), t_out=ts + .7, rot=-8)
    flash(c, T, ts, .12, peak=.4)
    # slow-mo badge: playback ring
    if T > t0 + .1:
        a = seg(T, t0 + .1, t0 + .3) * (1 - seg(T, TM["L3"] - .2, TM["L3"]))
        c.drawCircle(160, 330, 46, P(alpha(skia.ColorWHITE, .85 * a), stroke=8))
        props.pause_icon(c, 160, 330, .45, a=a) if T < ts - .25 else None

# ---------------------------------------------------------------- C: soft tongue close-up (10x)
def shot_C(c, T):
    t0 = TM["L3"]; tn = TM["ten"]
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [PAL_C["top"], PAL_C["mid"], PAL_C["low"]], [0, .5, 1]))
    with blurred(c, 10):
        for i in range(9):
            c.drawCircle(150 + i * 110, 300 + 140 * math.sin(i * 1.7 + T * .6), 60 + 30 * math.sin(i), P(alpha(hexc("#ff8fb1"), .25)))
    jig = math.sin((T - t0) * 15) * 26 * math.exp(-2.2 * max(0, T - tn)) + 8 * math.sin(T * 5)
    z = lerp(1.0, 1.12, seg(T, t0, TM["L4"]))
    with camera(c, z, W / 2, 1000):
        # a big jelly tongue pad with the cricket stuck on it, wobbling
        cx, cy = W / 2, 1050
        tp = blob(cx, cy, 330 + jig, 250 - jig * .7, n=14, wob=.05, t=T * 2)
        stem = smooth_path([(-200, cy + 260), (cx - 360, cy + 200 + jig * .3), (cx - 200, cy + 60)], closed=False)
        c.drawPath(stem, P(hexc("#3a0b1e"), stroke=190)); c.drawPath(stem, P(hexc("#ff7a9c"), stroke=170))
        c.drawPath(stem, P(alpha(skia.ColorWHITE, .3), stroke=30))
        shaded(c, tp, hexc("#ff7a9c"), light=(-.3, -.7), rim=hexc("#ffd0dc"), rim_w=14, outline=hexc("#3a0b1e"), ow=10)
        for i in range(30):   # papillae
            a = i * 2.4; rr = 40 + (i * 37) % 220
            c.drawCircle(cx + math.cos(a) * rr * 1.1, cy + math.sin(a) * rr * .7, 7, P(alpha(hexc("#ffc2d1"), .7)))
        chars.cricket(c, cx + 40, cy - 190 + jig * .4, 1.25, T, rot=-12 + 6 * math.sin(T * 9), kick=.6 + .4 * math.sin(T * 11), look=(-.6, .6))
        # finger-poke dent: a soft ring that ripples
        for k in range(3):
            rr = 60 + 260 * ((T * .9 + k / 3) % 1)
            c.drawOval(skia.Rect.MakeXYWH(cx - rr, cy + 40 - rr * .6, 2 * rr, 1.2 * rr), P(alpha(skia.ColorWHITE, .25 * (1 - ((T * .9 + k / 3) % 1))), stroke=5))
    props.number_slam(c, T, tn, "10x", "SOFTER", y=470, size=250, t_out=TM["L4"] - .05)
    dx, dy = shake(T, tn, .3, 14)

# ---------------------------------------------------------------- D: spit goes runny, then thick
def shot_D(c, T):
    t0, tr, tt = TM["L4"], TM["runny"], TM["thick"]
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [PAL_D["top"], PAL_D["mid"], PAL_D["low"]], [0, .55, 1]))
    props.bubbles(c, T, (0, 200, W, 1500), n=14, a=.3)
    pull = ease_io(seg(T, tt, TM["L5"] - .05))
    cx, cy = W / 2, 1180 - 380 * pull
    # tongue pad from below, pulling the bug upward-left (retraction)
    tp = blob(cx, cy + 120, 300, 170, n=12, wob=.05, t=T * 2)
    stem = smooth_path([(-200, cy + 700), (cx - 380, cy + 330), (cx - 120, cy + 170)], closed=False)
    c.drawPath(stem, P(hexc("#3a0b1e"), stroke=170)); c.drawPath(stem, P(hexc("#ff7a9c"), stroke=150))
    shaded(c, tp, hexc("#ff7a9c"), rim=hexc("#ffd0dc"), outline=hexc("#3a0b1e"), ow=9)
    lift0 = 70 * ease_out(seg(T, tt - .05, tt + .3)) * (.6 + .4 * math.sin(T * 9))
    chars.cricket(c, cx + 10, cy - 40 - lift0, 1.2, T, rot=-6, kick=.8 + .2 * math.sin(T * 12), look=(-.3, .8))
    # runny: thin saliva film spreads over the bug (wave of light blue)
    kr = ease_out(seg(T, tr - .1, tr + .5))
    if kr > 0:
        c.save(); c.clipPath(blob(cx, cy - 40, 360 * kr + 1, 150 * kr + 1, n=12, wob=.12, t=T * 4))
        c.drawRect(skia.Rect.MakeWH(W, H), P(alpha(hexc("#9fe8ff"), .38)))
        c.restore()
        for i in range(10):
            a = i / 10 * 2 * math.pi; rr = 380 * kr
            c.drawCircle(cx + math.cos(a) * rr, cy - 40 + math.sin(a) * rr * .45, 12, P(alpha(hexc("#cff6ff"), .8 * (1 - seg(T, tt, tt + .3)))))
    # thick: honey-like strands hold the struggling cricket to the pad
    if T >= tt - .05:
        kk = ease_out(seg(T, tt - .05, tt + .3)); lift = 70 * kk * (.6 + .4 * math.sin(T * 9))
        for i, ox in enumerate((-150, -60, 30, 120, 190)):
            top = (cx + ox * .9, cy - 20 - lift); bot = (cx + ox, cy + 110)
            c.drawPath(smooth_path([top, ((top[0] + bot[0]) / 2 + 14 * math.sin(T * 6 + i), (top[1] + bot[1]) / 2), bot], closed=False),
                       P(alpha(hexc("#ffc14d"), .9), stroke=10 + 10 * kk))
    # language-neutral viscosity gauge (thin drop -> thick drop)
    gk = .1 if T < tr else (.12 if T < tt else lerp(.12, .92, ease_out(seg(T, tt, tt + .45))))
    a = seg(T, t0, t0 + .2)
    if a > 0:
        c.save(); c.translate(W / 2, 470); c.scale(a, a); c.translate(-W / 2, -470)
        props.gauge(c, W / 2, 470, 210, gk, T)
        c.restore()
    red_ring(c, cx + 10, cy - 40, 300, T, TM["grips"])

# ---------------------------------------------------------------- E: no chewing -> how?
def shot_E(c, T):
    t0, tc, th = TM["L5"], TM["chew"], TM["how"]
    props.pond_bg(c, T, PAL_E, blur=12)
    z = 0.92 + 0.05 * seg(T, t0, TM["L6"])
    chomp = .25 * pulse((T - t0) % .5, 0, .5) if tc - .2 < T < th else 0
    with camera(c, z, W / 2, 1000, 0, 0, 120):
        props.lily_pad(c, W / 2, 1460, 520, T, seed=4)
        chars.frog_front(c, W / 2, 1080, .95, T, legs_out=1.0, mouth=chomp, throat=.3, look=(.0, -.3), squint=.2 * seg(T, th, th + .3), cheeks=1)
    props.tooth_no(c, 260, 520, 1.0, T, tc)
    text(c, "?", 800, 600, 260, fill=hexc("#ffd83a"), scale=pop(T, th, .25), rot=10, name="Bangers-Regular.ttf")

# ---------------------------------------------------------------- F/G/H: GULP-CAM x-ray inside the head
def xray_world(c, T, sink, prey_u, cam, look=(1, 0)):
    z, cx, cy = cam[:3]; dx, dy = (cam[3], cam[4]) if len(cam) > 3 else (0, 0)
    with camera(c, z, cx, cy, 0, dx, dy):
        chars.frog_side(c, -150, 0, 1.0, T, xray=True, sink=sink, prey_u=prey_u, look=look)

def eye_screen(z, cx, cy, sink, dx=0, dy=0):
    """Screen position of the eyeball under camera (frog at x=-150, s=1)."""
    ex, ey = -150 + 190, -395 + 150 * sink
    return W / 2 + dx + (ex - cx) * z, H / 2 + dy + (ey - cy) * z

def shot_F(c, T):
    """Scanner wipe: normal frog -> x-ray (GULP-CAM switches on)."""
    t0 = TM["L6"]; k = ease_io(seg(T, t0, t0 + .55))
    cam = (1.55, 40, -300, 0, 40)
    props.xray_bg(c, T)
    xray_world(c, T, 0.0, .05, cam)
    if k < 1:   # normal frog on the right part, x-ray revealed from the left by the scan bar
        sx = W * k
        c.save(); c.clipRect(skia.Rect.MakeLTRB(sx, 0, W, H))
        props.pond_bg(c, T, PAL_B, blur=12, horizon=1150)
        with camera(c, *cam[:3], 0, cam[3], cam[4]):
            chars.frog_side(c, -150, 0, 1.0, T, look=(1, 0), throat=.3)
        c.restore()
        c.drawRect(skia.Rect.MakeXYWH(sx - 14, 0, 28, H), P(alpha(hexc("#7ff0ff"), .9), blur=6))
    props.gulpcam_frame(c, T, a=seg(T, t0 + .1, t0 + .3))
    ex, ey = eye_screen(cam[0], cam[1], cam[2], 0, cam[3], cam[4])
    red_ring(c, ex, ey, 150, T, TM["eyes6"])

def shot_G(c, T):
    t0 = TM["L7"]
    sink = ease_io(seg(T, TM["sink"] - .05, TM["mouth7"] + .25))
    z = lerp(1.55, 1.7, seg(T, t0, TM["L8"]))
    cam = (z, 40, -300 + 30 * sink, 0, 40)
    props.xray_bg(c, T)
    xray_world(c, T, sink, .08, cam)
    props.gulpcam_frame(c, T)
    ex, ey = eye_screen(z, cam[1], cam[2], 0, cam[3], cam[4])
    red_arrow(c, ex + 190, ey - 60, ex + 190, ey + 260, T, TM["sink"])

def shot_H(c, T):
    t0, tg = TM["L8"], TM["gulp"]
    pu = lerp(.08, .75, ease_io(seg(T, TM["shove"] - .1, TM["throat"] + .2)))
    pu = lerp(pu, 1.0, ease_in(seg(T, tg - .1, tg + .25)))
    sink = 1.0 - back(seg(T, tg + .2, tg + .6), 2.2)          # eye pops back up after the gulp
    dx, dy = shake(T, tg, .4, 26)
    cam = (1.7, 20, -270, dx, 40 + dy)
    props.xray_bg(c, T)
    xray_world(c, T, max(sink, 0), pu, cam)
    props.gulpcam_frame(c, T)
    ex, ey = eye_screen(cam[0], cam[1], cam[2], 1.0, cam[3], cam[4])
    # red arrow along the push direction (front -> throat)
    if T < tg: red_arrow(c, ex + 240, ey + 220, ex - 260, ey + 250, T, TM["shove"], color=hexc("#ffd83a"))
    props.sound_word(c, T, tg, "GULP!", W / 2, 560, 260, color=hexc("#ffd83a"), t_out=tg + .9)
    flash(c, T, tg, .12, peak=.45)

# ---------------------------------------------------------------- I: twist: eyes locked
def shot_I(c, T):
    t0 = TM["L9"]
    c.drawRect(skia.Rect.MakeWH(W, H), rad((W / 2, H * .45), H * .8, [shade(PAL_I, .15), PAL_I]))
    g = P(alpha(hexc("#c77dff"), .09), stroke=2)
    for x in range(0, W + 90, 90): c.drawLine(x, 0, x, H, g)
    tremble = .08 * math.sin(T * 40) * seg(T, TM["stopped"] + .3, TM["stopped"] + .5)
    pu = .1 + .25 * pulse((T - t0) % .8, 0, .8)       # prey stuck near the front: swallow tries
    cam = (1.55, 40, -300, 0, 40)
    with camera(c, *cam[:3], 0, cam[3], cam[4]):
        chars.frog_side(c, -150, 0, 1.0, T, xray=True, sink=max(0, .12 + tremble), prey_u=pu)
    ex, ey = eye_screen(cam[0], cam[1], cam[2], 0, cam[3], cam[4])
    props.padlock(c, ex + 170, ey - 170, 1.1, T, TM["stopped"], shake_amp=4)
    flash(c, T, t0, .1, color=hexc("#c77dff"), peak=.35)
    text(c, "?!", 230, 560, 220, fill=hexc("#ffd83a"), scale=pop(T, t0 + .1, .25), rot=-10, name="Bangers-Regular.ttf")

# ---------------------------------------------------------------- J: the number: 2.3 -> 4.0 swallows, +74%
def shot_J(c, T):
    t0, tn = TM["L10"], TM["num"]
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [PAL_J["top"], PAL_J["mid"], PAL_J["low"]], [0, .5, 1]))
    props.dust(c, T, n=30, a=.2)
    base = 1420; unit = 175
    for i, (val, x, col, lock) in enumerate(((2.3, 330, hexc("#7ff0ff"), False), (4.0, 750, hexc("#ff9f1c"), True))):
        k = ease_out(seg(T, t0 + .15 + i * .35, t0 + .75 + i * .45))
        h = unit * val * k
        bar = skia.Path(); bar.addRoundRect(skia.Rect.MakeXYWH(x - 120, base - h, 240, h), 26, 26)
        if h > 2: shaded(c, bar, col, outline=hexc("#14121c"), ow=8)
        for g in range(int(val * k + .999)):   # gulp units stacked inside
            gy = base - unit * (g + .5)
            if gy > base - h: props.gulp_icon(c, x, gy, 1.2, min(1, val * k - g) if val * k - g < 1 else 1)
        text(c, f"{val:.1f}", x, base - h - 40, 120, fill=skia.ColorWHITE, scale=pop(T, t0 + .5 + i * .45, .2), name="Bangers-Regular.ttf")
        # under each bar: an eye icon (free) or a locked eye
        chars.frog_eye(c, x, base + 80, 52, T, look=(0, 0), seed=i)
        if lock: props.padlock(c, x + 60, base + 50, .55, T, t0 + .7)
    arrow_k = seg(T, t0 + .9, t0 + 1.1)
    if arrow_k > 0: props.arrow_glyph(c, 540, 1080, 150 * arrow_k, color=hexc("#ffd83a"))
    if props.number_slam(c, T, tn, "+74%", None, y=520, size=300, t_out=TM["L11"] - .05):
        pass
    flash(c, T, tn, .12, peak=.35)

def draw(c, T, ctx):
    END = TM["END"]
    if T >= TM["loop"]: shot_A(c, T - END); return
    if T < TM["L2"]: shot_A(c, T)
    elif T < TM["L3"]: shot_B(c, T)
    elif T < TM["L4"]: shot_C(c, T)
    elif T < TM["L5"]: shot_D(c, T)
    elif T < TM["L6"]: shot_E(c, T)
    elif T < TM["L7"]: shot_F(c, T)
    elif T < TM["L8"]: shot_G(c, T)
    elif T < TM["L9"]: shot_H(c, T)
    elif T < TM["L10"]: shot_I(c, T)
    else: shot_J(c, T)
