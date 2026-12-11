"""EP10 Seawater: versus race (fresh-water glass vs seawater glass, one body cell each). Shots are pure functions of T synced to word times.
Owner rule (8 Dec): NO narration captions. Only sparse labels / numbers / sound words."""
from engine.lib import *
from engine import chars, props
import re

CAPTIONS = False
MBLUR = []
GRAIN = 0.045
VIGNETTE_STRENGTH = 0.55

AQUA = hexc("#33c8ff"); SALMON = hexc("#ff7a5a"); YEL = hexc("#ffd83a"); RED = hexc("#ff2d3b"); WHITE = skia.ColorWHITE; GREEN = hexc("#5dff8a")
# a new palette per scene (dusk beach race)
PAL_BEACH = dict(top=hexc("#0b2a3c"), mid=hexc("#8a2a6a"), low=hexc("#ff7a4a"), glow=hexc("#ffc06a"), sea=hexc("#18466a"), sand=hexc("#5a3448"), far=hexc("#160e24"))
PAL_GOLD = dict(top=hexc("#1a1a4a"), mid=hexc("#c0367a"), low=hexc("#ffb03a"), glow=hexc("#ffe08a"), sea=hexc("#2a3a7a"), sand=hexc("#6a3a3a"), far=hexc("#1a0a26"))

TM = {}

def setup(ctx):
    TL = ctx["TL"]; L = TL["lines"]; Wd = TL["words"]
    def wfind(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]["s"]
    END = TL["end"]
    TM.update(END=END, **{k: v["s"] for k, v in L.items()}, **{k + "e": v["e"] for k, v in L.items()})
    TM["how"] = wfind("L1", "how")
    TM["race"] = wfind("L2", "race"); TM["time"] = wfind("L2", "fresh"); TM["fresh2"] = wfind("L2", "fresh"); TM["versus"] = wfind("L2", "versus")
    TM["sea2"] = wfind("L2", "seawater"); TM["cell2"] = wfind("L2", "cell"); TM["each"] = wfind("L2", "each")
    TM["slips"] = wfind("L3", "slips"); TM["cell3"] = wfind("L3", "cell"); TM["plumps"] = wfind("L3", "plumps")
    TM["three"] = wfind("L4", "three"); TM["percent"] = wfind("L4", "percent"); TM["salt4"] = wfind("L4", "salt")
    TM["pulls"] = wfind("L5", "pulls"); TM["out5"] = wfind("L5", "out"); TM["squeeze"] = wfind("L5", "squeeze")
    TM["kidneys"] = wfind("L6", "kidneys"); TM["flush"] = wfind("L6", "flush")
    TM["urine"] = wfind("L7", "urine"); TM["salty7"] = wfind("L7", "salty"); TM["sea7"] = wfind("L7", "seawater")
    TM["spend"] = wfind("L8", "spend"); TM["extra"] = wfind("L8", "extra"); TM["more"] = wfind("L8", "more"); TM["drank"] = wfind("L8", "drank")
    TM["racer"] = wfind("L9", "racer"); TM["drier"] = wfind("L9", "drier")
    TM["line10"] = wfind("L10", "finish"); TM["gulp"] = wfind("L10", "gulp"); TM["winner"] = wfind("L10", "winner")
    TM["salty11"] = wfind("L11", "salty"); TM["back"] = wfind("L11", "back"); TM["start"] = wfind("L11", "start")
    TM["loop"] = TM["L11"] - 0.1               # the closing shot IS shot A at negative time -> seamless loop
    TM["pre"] = TM["loop"] - END                # negative start of the loop shot (≈ -2.5 s)
    TM["shrink0"] = -0.9                         # loop: salt reaches the right cell and it starts shrinking (frame 0 = mid-shrink)
    MBLUR[:] = [(TM["L10"] - .05, TM["L10"] + .35, 4), (TM["L3"] - .05, TM["L3"] + .25, 3), (TM["drank"] - .05, TM["drank"] + .2, 3)]

# ---------------------------------------------------------------- shared bits
def soft_bg(c, T, cols, blobs, seed=0, blur=12, cam=(0, 0)):
    """Non-beach backdrop: radial gradient + blurred floating cell discs (bg layer) + fg bubbles."""
    c.drawRect(skia.Rect.MakeWH(W, H), rad((W / 2 + cam[0] * .1, 900 + cam[1] * .1), 1400, cols))
    with blurred(c, blur):
        r = rng(seed)
        for i in range(10):
            x = (r.random() * 1300 - 110 + 30 * math.sin(T * .5 + i) - cam[0] * .25); y = (r.random() * 2000 - T * 18 * (1 + r.random()) - cam[1] * .25) % 2100 - 90
            rr = 70 + 90 * r.random()
            c.drawCircle(x, y, rr, P(alpha(blobs, .35))); c.drawCircle(x, y, rr * .45, P(alpha(shade(blobs, -.3), .3)))
    bubbles(c, T, (0, 200, W, 1700), n=14, seed=seed + 3, a=.35, rmax=12, speed=90)

def hook(c, T, t0=-0.3):
    """≤5-word hook, top third, popped across the loop seam, gone by 2.3 s."""
    a = 1 - seg(T, 2.0, 2.3)
    s = pop(T, t0, .3) if T < t0 + .3 else 1.0
    text(c, "THIRSTIER?!", W / 2, 430, 170, fill=YEL, name="Bangers-Regular.ttf", scale=s, a=a, rot=-4)

def drop_flight(c, T, t0, dur, p0, p1, r=22, col=None, arc=-120, n=1, gap=.12, a=1.0):
    """Water drops flying p0 -> p1 along an arc (n drops staggered)."""
    col = col or hexc("#8fe8ff")
    for i in range(n):
        u = seg(T, t0 + i * gap, t0 + i * gap + dur)
        if 0 < u < 1:
            x = lerp(p0[0], p1[0], u); y = lerp(p0[1], p1[1], u) + arc * math.sin(math.pi * u)
            chars._drop(c, x, y, r * (1 - .3 * u), col, a=a * min(1, 4 * (1 - u)))

def check_mark(c, x, y, s, T, t0, col=None):
    """Green tick drawn as a path (Lilita lacks the glyph)."""
    k = ease_out(seg(T, t0, t0 + .25))
    if k <= 0: return
    sc = back(seg(T, t0, t0 + .3), 2.2)
    c.save(); c.translate(x, y); c.scale(s * sc, s * sc)
    p = skia.Path(); p.moveTo(-60, 0); p.lineTo(-15, 45); p.lineTo(70, -55)
    c.drawPath(p, P(hexc("#0c1a10"), stroke=44)); c.drawPath(p, P(col or GREEN, stroke=26))
    c.restore()

def cross_mark(c, x, y, s, T, t0):
    sc = back(seg(T, t0, t0 + .3), 2.2)
    if sc <= 0: return
    c.save(); c.translate(x, y); c.scale(s * sc, s * sc)
    for a, b in (((-50, -50), (50, 50)), ((50, -50), (-50, 50))):
        c.drawLine(*a, *b, P(hexc("#1a0a0c"), stroke=44)); c.drawLine(*a, *b, P(RED, stroke=26))
    c.restore()

def gt_sign(c, x, y, s, T, t0, col=None):
    """'>' drawn as a path, popped."""
    sc = pop(T, t0, .25)
    if sc <= 0: return
    c.save(); c.translate(x, y); c.scale(s * sc, s * sc)
    p = skia.Path(); p.moveTo(-40, -60); p.lineTo(45, 0); p.lineTo(-40, 60)
    c.drawPath(p, P(hexc("#14121c"), stroke=50)); c.drawPath(p, P(col or YEL, stroke=30))
    c.restore()

def rewind_fx(c, T, k):
    for i in range(7):
        yy = (300 + i * 230 + T * 2400) % 1700 + 150
        c.drawRect(skia.Rect.MakeXYWH(0, yy, W, 6 + 4 * (i % 2)), P(alpha(WHITE, .22 * math.sin(math.pi * k))))
    props.rewind_icon(c, 160, 330, .9, a=math.sin(math.pi * k))

# ---------------------------------------------------------------- A: cold open, split-screen versus (also the loop shot for T<0)
def plump_right(T):
    return 1.0 - .85 * smooth(seg(T, TM["shrink0"], 1.6))

def shot_A(c, T):
    """Split screen: left = fresh glass feeding a happy plump cell, right = seawater glass, its cell shrinking like a raisin.
    T<0 = the loop run-up (rewind to the start, both plump, salt arrives at -0.9 s)."""
    pre = TM["pre"]
    z = 1.0 + .04 * smooth(seg(T, pre, TM["L2"]))
    props.beach_race_bg(c, T, PAL_BEACH, blur=14, lanes=True)
    props.versus_split(c, T, 1.0, cols=(hexc("#1ea8ff"), hexc("#ff5a3a")), tilt=6)
    with camera(c, z, W / 2, 960, 0, 0, 0):
        pr = plump_right(T)
        mood_r = lerp(-1, .6, pr)
        chars.water_cell(c, 285, 860, 1.12, T, plump=1.0, mood=.9, look=(.6, -.2), seed=1, glow=.4 * (.5 + .5 * math.sin(T * 3)))
        chars.water_cell(c, 790, 860, 1.05, T, plump=pr, mood=mood_r, look=(-.7, .3), seed=4, sweat=1 - pr, squash=.05 * math.sin(T * 9) * (1 - pr), blink_seed=2)
        chars.glass_racer(c, 285, 1560, .62, T, kind="fresh", level=.75, run=0, look=(.3, -.8), mood=.7, seed=1)
        chars.glass_racer(c, 790, 1560, .62, T, kind="salt", level=.75, run=0, look=(-.3, -.8), mood=-.4, seed=3)
        # fresh drops fly into the left cell; water drops leave the right cell (salt pulls them out)
        for i in range(4):
            ph = (T * .8 + i / 4) % 1
            chars._drop(c, lerp(285, 285, ph) + 60 * math.sin(i * 2.1), lerp(1240, 1000, ph), 18, hexc("#8fe8ff"), a=math.sin(math.pi * ph))
        if T > TM["shrink0"]:
            for i in range(5):
                ph = (T * 1.1 + i / 5) % 1; a = -2.6 + i * .5
                chars._drop(c, 790 + (170 + 260 * ph) * math.cos(a) * .9, 860 + (170 + 260 * ph) * math.sin(a), 20, hexc("#8fe8ff"), a=math.sin(math.pi * ph) * min(1, (T - TM["shrink0"]) * 2))
            r = rng(9)
            for i in range(8):
                ang = r.random() * 6.28 + T * .6; d = 260 + 40 * math.sin(T * 2 + i)
                chars.salt_cube(c, 790 + d * math.cos(ang) * .8, 860 + d * math.sin(ang), 16, T * 60 + i * 20, a=min(1, (T - TM["shrink0"]) * 2))
    if T < 0:
        k = seg(T, pre, pre + .9)
        if k < 1: rewind_fx(c, T, k)
    if T >= 0 and T < TM["L2"]:
        red_ring(c, 790, 860, 230, T, TM["how"] - .1, sw=12)
    if T >= -0.3: hook(c, T)

# ---------------------------------------------------------------- B: race start (lights + versus labels)
def shot_B(c, T):
    t0 = TM["L2"]
    z = lerp(1.08, 1.0, ease_out(seg(T, t0, t0 + .6)))
    go = TM["each"] + .1
    props.beach_race_bg(c, T, PAL_BEACH, blur=11)
    props.versus_split(c, T, ease_out(seg(T, TM["versus"] - .1, TM["versus"] + .25)), tilt=6)
    lean = 10 * smooth(seg(T, TM["cell2"], go))
    with camera(c, z, W / 2, 1100, 0, 0, 0):
        chars.glass_racer(c, 300, 1430, 1.0, T, kind="fresh", level=.85, run=.15 * (T > go), lean=lean, look=(.5, -.3), mood=.8, seed=1)
        chars.glass_racer(c, 780, 1430, 1.0, T, kind="salt", level=.85, run=.15 * (T > go), lean=lean, look=(-.5, -.3), mood=.4, seed=3)
        # one cell each: little cells hop onto the glasses
        for x, t, pl, sd in ((300, TM["cell2"], 1.0, 1), (780, TM["cell2"] + .12, 1.0, 4)):
            if T >= t:
                k = back(seg(T, t, t + .3), 2.0)
                chars.water_cell(c, x + 120, 830 - 30 * math.sin(math.pi * seg(T, t, t + .3)), .38 * k, T, plump=pl, mood=.7, look=(0, .5), seed=sd)
    lit = (T >= TM["race"]) + (T >= TM["time"] + .1) + (T >= TM["versus"])
    props.start_lights(c, W / 2, 380, .85, T, lit=lit, go=T >= go, a=1 - seg(T, go, go + .15))
    text(c, "FRESH", 300, 640, 92, fill=AQUA, scale=pop(T, TM["fresh2"], .25, out_t=TM["cell2"] - .2), rot=-4)
    text(c, "SEA", 780, 640, 92, fill=SALMON, scale=pop(T, TM["sea2"], .25, out_t=TM["cell2"] - .2), rot=4)
    if T >= TM["versus"]:
        text(c, "VS", W / 2, 1000, 130, fill=YEL, name="Bangers-Regular.ttf", scale=pop(T, TM["versus"], .25), rot=-6)
    if T >= go: text(c, "GO!", W / 2, 420, 190, fill=GREEN, name="Bangers-Regular.ttf", scale=pop(T, go, .2, out_t=TM["L3"] - .1))

# ---------------------------------------------------------------- C: GULP-CAM — fresh water slips in, its cell plumps
def shot_C(c, T):
    t0, t1 = TM["L3"], TM["L4"]
    k1 = seg(T, t0, TM["cell3"] - .1)                           # part 1: follow the drink down the X-ray body
    k2 = smooth(seg(T, TM["cell3"] - .3, TM["cell3"] + .2))     # part 2: match-cut push into the blood vessel
    soft_bg(c, T, [hexc("#0e3a5a"), hexc("#061424")], hexc("#2a7aa8"), seed=31, blur=12)
    props.scanlines(c, a=.07, off=int(T * 60) % 8)
    zoom = lerp(1.0, 3.4, ease_io(k2))
    pts = props.body_xray(c, -2000, -2000, 1.0, T, a=0)        # key points (unit scale) for the path
    bx, by, bs = 600, 560, 1.05
    tgt = (bx + (-150) * bs, by + 520 * bs)
    with camera(c, zoom, lerp(W / 2, tgt[0], k2), lerp(960, tgt[1], k2), 0, 0, 0):
        P_ = props.body_xray(c, bx, by, bs, T, a=1 - k2 * .6)
        # the drink (aqua blob) slides down the throat into the stomach, then into the blood
        path = [P_["mouth"], P_["throat"], P_["stomach"], P_["vessel"]]
        u = ease_io(k1) * 3
        i = min(2, int(u)); f = u - i
        dx, dy = lerp(path[i][0], path[i + 1][0], f), lerp(path[i][1], path[i + 1][1], f)
        if k2 < .9:
            c.drawCircle(dx, dy, 90, P(alpha(hexc("#4fd6ff"), .5 * (1 - k2)), blur=30))
            for j in range(3):
                chars._drop(c, dx - 10 * j, dy - 46 * j, 40 - 8 * j, hexc("#4fd6ff"), a=1 - k2)
            if k1 < .95: red_arrow(c, dx + 260, dy - 160, dx + 70, dy - 30, T, t0 + .1, sw=12)
        # blood plasma stream with the fresh-water cell inside
        if k2 > 0:
            with layer_alpha(c, k2):
                cx, cy = tgt
                c.drawCircle(cx, cy, 120, P(alpha(hexc("#ff4a6a"), .3), blur=30))
    if k2 > .5:
        a = seg(T, TM["cell3"] - .05, TM["cell3"] + .15)
        with layer_alpha(c, a):
            c.drawRect(skia.Rect.MakeWH(W, H), rad((W / 2, 950), 1100, [hexc("#8a1a3a"), hexc("#2a0616")]))
            r = rng(33)
            for i in range(14):   # flowing plasma particles
                x = (r.random() * W + T * 260 * (1 + r.random())) % (W + 200) - 100; y = 300 + 1300 * r.random()
                c.drawCircle(x, y, 10 + 22 * r.random(), P(alpha(hexc("#ff8aa0"), .25), blur=8))
            pl = lerp(.55, 1.0, back(seg(T, TM["plumps"] - .15, TM["plumps"] + .35), 2.0))
            chars.water_cell(c, W / 2, 960, 1.45, T, plump=pl, mood=lerp(0, 1, seg(T, TM["plumps"], TM["plumps"] + .3)), look=(0, -.3), seed=1,
                             squash=-.06 * pulse(T, TM["plumps"], .4), glow=.6 * pulse(T, TM["plumps"], .8))
            drop_flight(c, T, TM["cell3"] - .1, .45, (-60, 700), (W / 2 - 100, 960), r=26, col=hexc("#4fd6ff"), n=3, gap=.1)
            drop_flight(c, T, TM["cell3"] - .05, .45, (W + 60, 1300), (W / 2 + 100, 1000), r=26, col=hexc("#4fd6ff"), n=3, gap=.1, arc=100)
            check_mark(c, 830, 600, 1.2, T, TM["plumps"] + .15)
    props.gulpcam_frame(c, T, a=1.0)

# ---------------------------------------------------------------- D: seawater = 3.5% salt (number slam, salt meter)
def shot_D(c, T):
    t0 = TM["L4"]
    sh = shake(T, TM["three"], .35, 20)
    soft_bg(c, T, [hexc("#1f5a56"), hexc("#06161a")], hexc("#5ad0b8"), seed=41, blur=13)
    z = lerp(1.0, 1.1, smooth(seg(T, t0, TM["L5"])))
    with camera(c, z, 420, 1150, 0, *sh):
        chars.glass_racer(c, 420, 1700, 1.55, T, kind="salt", level=.9, run=0, look=(.7, -.3), mood=-.2, seed=3)
        red_ring(c, 410, 1250, 190, T, TM["salt4"] - .05, sw=14)
    k = ease_out(seg(T, TM["three"] - .1, TM["percent"] + .2))
    props.salt_meter(c, 900, 1000, .85, T, k * .7, a=seg(T, t0, t0 + .2))
    props.number_slam(c, T, TM["three"], "3.5%", small=None, y=560, color=YEL, t_out=TM["L5"] - .2, size=260, rot=-5)
    if T >= TM["salt4"]: text(c, "SALT", 880, 1460, 90, fill=WHITE, scale=pop(T, TM["salt4"], .22), rot=4)
    flash(c, T, TM["three"], .14, peak=.35)

# ---------------------------------------------------------------- E: salt pulls water out of cells — SQUEEZE!
def shot_E(c, T):
    t0 = TM["L5"]
    sh = shake(T, TM["squeeze"], .4, 24)
    soft_bg(c, T, [hexc("#6a1a4a"), hexc("#16061a")], hexc("#c84a7a"), seed=51, blur=12)
    pl = 1.0 - .85 * ease_io(seg(T, TM["pulls"], TM["squeeze"] + .25))
    sq = .12 * pulse(T, TM["squeeze"], .45)
    with camera(c, lerp(1.0, 1.15, smooth(seg(T, t0, TM["L6"]))), W / 2, 960, 0, *sh):
        r = rng(52)
        for i in range(12):   # salt crystals crowd in around the cell
            ang = r.random() * 6.28 + T * .3 * (1 if i % 2 else -1); d = lerp(560, 360, smooth(seg(T, t0, TM["pulls"] + .3))) + 40 * math.sin(T * 2 + i)
            chars.salt_cube(c, W / 2 + d * math.cos(ang) * .85, 960 + d * math.sin(ang) * 1.1, 26 + 10 * r.random(), T * 50 + i * 30)
        chars.water_cell(c, W / 2, 960, 1.5, T, plump=pl, mood=lerp(-1, .2, pl), look=(.4 * math.sin(T * 3), -.4), seed=4, squash=sq, sweat=1 - pl, blink_seed=2)
        # drops yanked out with arrows
        for i in range(6):
            a = -2.8 + i * 1.05; t = TM["pulls"] + i * .12
            u = seg(T, t, t + .7)
            if 0 < u < 1:
                rr = lerp(160, 520, ease_in(u))
                chars._drop(c, W / 2 + rr * math.cos(a), 960 + rr * math.sin(a), 30, hexc("#8fe8ff"), a=1 - u * u)
    if T >= TM["out5"]:
        red_arrow(c, W / 2 + 230, 820, W / 2 + 420, 650, T, TM["out5"], sw=14, color=hexc("#8fe8ff"))
        red_arrow(c, W / 2 - 230, 1100, W / 2 - 420, 1270, T, TM["out5"] + .08, sw=14, color=hexc("#8fe8ff"))
    props.sound_word(c, T, TM["squeeze"], "SQUEEZE!", W / 2, 470, 190, color=YEL, t_out=TM["L6"] - .1, rot=-6)
    flash(c, T, TM["squeeze"], .12, peak=.3)

# ---------------------------------------------------------------- F: kidney checkpoint (L6) and the urine limit (L7)
def shot_F(c, T):
    t0 = TM["L6"]; t7 = TM["L7"]
    soft_bg(c, T, [hexc("#3a1a5a"), hexc("#0c061a")], hexc("#8a4ac8"), seed=61, blur=12)
    k7 = smooth(seg(T, t7 - .1, t7 + .35))
    strain = smooth(seg(T, TM["salty7"], TM["sea7"] + .2))
    kx, ky, ks = lerp(W / 2, 220, k7), lerp(1000, 1220, k7), lerp(1.45, .78, k7)
    with camera(c, 1.0 + .04 * math.sin(T * .8), W / 2, 960, 0, 0, 0):
        # checkpoint flag
        if k7 < 1:
            with layer_alpha(c, 1 - k7):
                c.drawLine(880, 1500, 880, 640, P(hexc("#14121c"), stroke=22)); c.drawLine(880, 1500, 880, 640, P(hexc("#e8e8f0"), stroke=10))
                fl = skia.Path(); fl.moveTo(886, 650); fl.lineTo(1000, 690 + 10 * math.sin(T * 6)); fl.lineTo(886, 740); fl.close()
                c.drawPath(fl, P(SALMON)); c.drawPath(fl, P(hexc("#14121c"), stroke=6))
        chars.kidney(c, kx, ky, ks * (back(seg(T, t0 - .05, t0 + .3), 2.0) if T < t0 + .3 else 1), T, strain=strain, look=(.5, -.2) if k7 < .5 else (.8, -.4),
                     mood=.5, drip=seg(T, TM["flush"], TM["flush"] + .3) * (1 - .5 * k7))
        # salt arrives to be flushed (L6)
        if k7 < 1:
            r = rng(62)
            for i in range(7):
                u = seg(T, TM["kidneys"] + i * .08, TM["flush"] + .3 + i * .08)
                if 0 < u < 1: chars.salt_cube(c, lerp(-80, W / 2 - 40 + 30 * i - 90, u), lerp(400 + 80 * i, 950, u) - 120 * math.sin(math.pi * u), 24, T * 90 + i * 40, a=1 - k7)
    if T < t7 - .05:
        props.sound_word(c, T, TM["flush"], "FLUSH!", W / 2, 470, 150, color=AQUA, t_out=t7 - .2, rot=-5)
    # L7: urine vs seawater saltiness: urine bar tops out below the seawater bar
    if k7 > 0:
        ku = .58 * ease_out(seg(T, TM["urine"] - .05, TM["urine"] + .5)) + .02 * math.sin(T * 14) * strain
        ks_ = .95 * ease_out(seg(T, TM["sea7"] - .15, TM["sea7"] + .3))
        props.salt_bars(c, 680, 1000, .85, T, k_sea=max(ks_, .001), k_urine=max(ku, .001), a=k7, max_line=seg(T, TM["salty7"], TM["salty7"] + .4))
        if T >= TM["urine"]: text(c, "URINE", 570, 560, 70, fill=YEL, scale=pop(T, TM["urine"], .22), rot=-3)
        if T >= TM["sea7"]: text(c, "SEA", 790, 560, 70, fill=hexc("#5ad0b8"), scale=pop(T, TM["sea7"], .22), rot=3)
        if T >= TM["sea7"] + .2:
            red_ring(c, 570, 1000, 120, T, TM["sea7"] + .2, sw=12)
            cross_mark(c, 220, 820, .9, T, TM["sea7"] + .35)

# ---------------------------------------------------------------- G: twist — water OUT > water IN (L8), the salty racer dries up (L9)
def shot_G(c, T):
    t0, t9 = TM["L8"], TM["L9"]
    sh = shake(T, TM["drank"], .4, 26)
    k9 = smooth(seg(T, t9 - .15, t9 + .3))
    soft_bg(c, T, [hexc("#12305a"), hexc("#040a1a")], hexc("#3a6ac8"), seed=71, blur=13)
    if k9 < 1:
        with layer_alpha(c, 1 - k9):
            with camera(c, 1.0, W / 2, 960, 0, *sh):
                kin = ease_out(seg(T, t0, TM["spend"] + .3))
                kout = 1.0 * ease_out(seg(T, TM["extra"] - .1, TM["more"])) + .38 * back(seg(T, TM["more"], TM["drank"] + .2), 2.0)
                props.water_scoreboard(c, W / 2, 880, .9, T, k_in=kin, k_out=kout)
                text(c, "IN", W / 2 - 144, 450, 100, fill=AQUA, scale=pop(T, t0, .22))
                text(c, "OUT", W / 2 + 144, 450, 100, fill=SALMON, scale=pop(T, TM["spend"], .22))
                gt_sign(c, W / 2 - 160, 1080, 0, T, 9e9)
            if T >= TM["drank"]:
                text(c, "OUT", 370, 1420, 120, fill=SALMON, name="Bangers-Regular.ttf", scale=pop(T, TM["drank"], .22), rot=-5)
                gt_sign(c, W / 2 + 20, 1415, 1.0, T, TM["drank"] + .05)
                text(c, "IN", 700, 1420, 120, fill=AQUA, name="Bangers-Regular.ttf", scale=pop(T, TM["drank"] + .1, .22), rot=-5)
            flash(c, T, TM["drank"], .14, peak=.4)
    if k9 > 0:
        with layer_alpha(c, k9):
            props.beach_race_bg(c, T, PAL_BEACH, blur=13, cam_x=-200 * (T - t9))
            u = seg(T, t9, TM["L10"])
            tired = smooth(seg(T, t9, TM["drier"] + .2))
            with camera(c, 1.05, W / 2, 1100, 0, 0, 0):
                chars.glass_racer(c, 560 + 80 * u, 1480, 1.0, T, kind="salt", level=lerp(.35, 0.0, tired), run=lerp(.5, .15, tired), lean=4,
                                  look=(-.3, .6), mood=-.7, seed=3, tired=tired)
                chars.water_cell(c, 700 + 80 * u, 880, .55, T, plump=.15 - .1 * tired, mood=-1, look=(-.5, .4), seed=4, sweat=1)
            if T >= TM["drier"]:
                text(c, "DRIER", 560, 520, 130, fill=SALMON, name="Bangers-Regular.ttf", scale=pop(T, TM["drier"], .25, out_t=TM["L10"] - .15), rot=-4)
                red_arrow(c, 300, 560, 600, 790, T, TM["drier"] + .1, sw=14)

# ---------------------------------------------------------------- H: finish line — fresh water wins, GULP!
def shot_H(c, T):
    t0 = TM["L10"]; gp = TM["gulp"]
    whip = 1 - ease_out(seg(T, t0 - .05, t0 + .35))
    sh = shake(T, gp, .35, 18)
    props.beach_race_bg(c, T, PAL_GOLD, blur=12, cam_x=600 * whip)
    tape_t = TM["line10"] - .05
    with camera(c, lerp(1.0, 1.08, smooth(seg(T, t0, TM["L11"]))), W / 2, 1100, 0, sh[0] - 700 * whip, sh[1]):
        props.finish_tape(c, 140, 940, 1080, T, broke=seg(T, tape_t, tape_t + .35))
        run_u = ease_out(seg(T, t0 - .1, tape_t + .3))
        chars.glass_racer(c, lerp(-250, 540, run_u), 1500, 1.05, T, kind="fresh", level=.85, run=lerp(1, .2, seg(T, tape_t, tape_t + .6)), lean=lerp(14, 0, seg(T, tape_t, gp)),
                          look=(.3, -.6), mood=1, seed=1)
        # plump cell rides on top, gulps the last drop
        cx = lerp(-250, 540, run_u) + 10
        chars.water_cell(c, cx, 820, .62, T, plump=1.0, mood=lerp(.4, 1.0, seg(T, gp, gp + .2)), look=(0, -.6), seed=1,
                         squash=-.12 * pulse(T, gp, .35), glow=.8 * pulse(T, gp, .9))
        drop_flight(c, T, gp - .4, .38, (cx + 260, 520), (cx, 800), r=28, col=hexc("#4fd6ff"), arc=-80)
    if T >= gp + .25:
        props.trophy(c, 830, 1460, .75, T, a=1, shine=1.0)
        # confetti
        r = rng(81)
        for i in range(26):
            u = (T - gp) * (1 + r.random()); x = 540 + (r.random() - .5) * 1100 * min(1, u * 1.5); y = 300 + 900 * u * u * .6 + 300 * r.random()
            c.save(); c.translate(x, y); c.rotate(T * 300 * (r.random() - .5) + i * 30)
            c.drawRect(skia.Rect.MakeXYWH(-10, -5, 20, 10), P((AQUA, YEL, SALMON, GREEN)[i % 4])); c.restore()
    props.sound_word(c, T, gp, "GULP!", W / 2, 470, 230, color=YEL, t_out=TM["winner"] - .05, rot=-6)
    if T >= TM["winner"]:
        text(c, "WINNER!", W / 2, 470, 170, fill=AQUA, name="Bangers-Regular.ttf", scale=pop(T, TM["winner"], .25, out_t=TM["loop"] - .25), rot=-4)
        red_ring(c, 540, 820, 170, T, TM["winner"], sw=12)
    flash(c, T, gp, .16, peak=.45)

SHEET_TIMES = None
def draw(c, T, ctx):
    END = TM["END"]
    if T >= TM["loop"]: shot_A(c, T - END); return
    if T < 0: shot_A(c, T); return
    if T < TM["L2"]: shot_A(c, T)
    elif T < TM["L3"]: shot_B(c, T)
    elif T < TM["L4"]: shot_C(c, T)
    elif T < TM["L5"]: shot_D(c, T)
    elif T < TM["L6"]: shot_E(c, T)
    elif T < TM["L8"]: shot_F(c, T)
    elif T < TM["L10"]: shot_G(c, T)
    else: shot_H(c, T)
