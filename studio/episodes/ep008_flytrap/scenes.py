"""EP08 Venus flytrap: countdown thriller with an on-screen touch counter. Shots are pure functions of T synced to word times.
Owner rule (8 Dec): NO narration captions. Only sparse labels / numbers / sound words."""
from engine.lib import *
from engine import chars, props
import re

CAPTIONS = False
MBLUR = []
GRAIN = 0.045
VIGNETTE_STRENGTH = 0.55

# a new palette per scene (dusky Carolina bog)
PAL_A = dict(top=hexc("#1e1430"), mid=hexc("#8a4424"), low=hexc("#1a240e"), glow=hexc("#ffb85a"), far=hexc("#1c1224"), grass=hexc("#46561e"), ground=hexc("#27330f"))
PAL_B = dict(top=hexc("#2b1a40"), mid=hexc("#b8622e"), low=hexc("#203010"), glow=hexc("#ffd27a"), far=hexc("#26182e"), grass=hexc("#566a24"), ground=hexc("#2e3c12"))
PAL_C = dict(top=hexc("#12081e"), mid=hexc("#5a1a3a"), low=hexc("#180a14"), glow=hexc("#ff7a8a"), far=hexc("#1a0a1e"), grass=hexc("#3a1e2a"), ground=hexc("#200c18"))
PAL_D = dict(top=hexc("#0a1a24"), mid=hexc("#1f5a4a"), low=hexc("#0a1a10"), glow=hexc("#c8ff7a"), far=hexc("#0c1a1c"), grass=hexc("#2a4a26"), ground=hexc("#132412"))
PAL_X = hexc("#0b0716")
LIME = hexc("#c8ff3a"); YEL = hexc("#ffd83a"); RED = hexc("#ff2d3b")

TM = {}
EV = []          # counter events (t, n)

def setup(ctx):
    TL = ctx["TL"]; L = TL["lines"]; Wd = TL["words"]
    def wfind(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]["s"]
    END = TL["end"]
    TM.update(END=END, **{k: v["s"] for k, v in L.items()}, **{k + "e": v["e"] for k, v in L.items()})
    TM["counting1"] = wfind("L1", "counting"); TM["lands"] = wfind("L2", "lands"); TM["bumps"] = wfind("L2", "bumps"); TM["one"] = wfind("L2", "^one")
    TM["rain"] = wfind("L3", "raindrop"); TM["waits"] = wfind("L3", "waits")
    TM["bump2"] = wfind("L4", "bump"); TM["two"] = wfind("L4", "^two"); TM["snap"] = wfind("L4", "snap")
    TM["tenth"] = wfind("L5", "tenth"); TM["catch"] = wfind("L6", "catch"); TM["eating"] = wfind("L6", "eating")
    TM["twig"] = wfind("L7", "twig"); TM["kick7"] = wfind("L7", "kick"); TM["day"] = wfind("L7", "trap"); TM["reopens"] = wfind("L7", "reopens")
    TM["three"] = wfind("L8", "three"); TM["four"] = wfind("L8", "four"); TM["five"] = wfind("L8", "five")
    TM["food"] = wfind("L9", "food"); TM["juices"] = wfind("L9", "juices"); TM["gulp"] = wfind("L9", "gulp")
    TM["days"] = wfind("L10", "days"); TM["swings"] = wfind("L10", "swings"); TM["counting"] = wfind("L11", "counting")
    TM["loop"] = TM["L11"] - 0.1          # the closing shot IS shot A at negative time -> seamless loop
    pre = TM["loop"] - END                 # negative start of the loop shot (≈ -2 s)
    TM["t1n"] = pre * .45; TM["t2n"] = -0.8   # loop: first touch, second touch (frame 0 = mid-snap)
    EV[:] = [(TM["t1n"], 1), (TM["t2n"], 2), (0.0, 2), (TM["counting1"] + .05, 0), (TM["one"], 1), (TM["two"], 2),
             (TM["three"], 3), (TM["four"], 4), (TM["five"], 5)]
    ts = TM["snap"]
    MBLUR[:] = [(ts - .14, ts + .12, 4), (TM["counting1"] + .05, TM["counting1"] + .5, 3), ]

def count_at(T):
    n, tc = 0, -9.0
    for t, k in EV:
        if T >= t: n, tc = k, t
    return n, tc

def counter(c, T, x=852, y=700, s=.95, a=1.0, gold=False):
    n, tc = count_at(T)
    props.led_counter(c, x, y, s, T, n, t_change=tc, a=a, col=hexc("#ffd23a") if gold else LIME)

def hook(c, T, t0=-0.3):
    """≤5-word hook, top third, popped across the loop seam, gone by 2.3 s."""
    a = 1 - seg(T, 2.0, 2.3)
    s = pop(T, t0, .3) if T < t0 + .3 else 1.0
    text(c, "IT CAN COUNT", W / 2 - 60, 420, 150, fill=YEL, name="Bangers-Regular.ttf", scale=s, a=a, rot=-4)

def fly_on(trap, lx, ly, **kw):
    x, y, s = trap; return dict(x=x + lx * s, y=y + ly * s, **kw)

# ---------------------------------------------------------------- A: cold open, mid-snap (also the loop shot for T<0)
TRAP_A = (540, 1040, 1.32)
def shot_A(c, T):
    """Close-up: trap fills the frame mid-snap, fly frozen in the gap, counter at 2. T<0 = the loop run-up (land, touch 1, touch 2)."""
    x, y, s = TRAP_A
    if T < 0:
        pre = TM["loop"] - TM["END"]
        op = 1.0 - .45 * ease_out(seg(T, TM["t2n"] + .1, 0.0))
        z = lerp(.92, 1.0, smooth(seg(T, pre, 0)))
        # fly flies in, lands on the lower face, bumps hair 2 then hair 1
        land = pre + .45
        if T < land:
            u = ease_out(seg(T, pre, land)); fx, fy = lerp(520, 150, u), lerp(-520, 40, u); buzz, kick, look = 1.0, 0, (-.6, .6)
        else:
            w = smooth(seg(T, TM["t1n"] + .15, TM["t2n"])); fx, fy = lerp(150, 40, w), 40; buzz, kick, look = 0.0, .2, (-.4, .4)
        fear = smooth(seg(T, TM["t2n"], 0))
        hl = tuple(i for i, t in ((2, TM["t1n"]), (1, TM["t2n"])) if T >= t)
    else:
        op = .55 - .06 * smooth(seg(T, 0, TM["counting1"]))
        z = 1.0 + .05 * smooth(seg(T, 0, TM["counting1"]))
        fx, fy, buzz, kick, look, fear = 40, 40, 0.0, .3, (0, -.6), 1.0
        hl = (1, 2)
        rw = seg(T, TM["counting1"] + .05, TM["L2"])          # rewind: trap re-opens fast, counter rolls back
        if rw > 0:
            op = lerp(op, 1.0, ease_out(rw)); z = lerp(z, .9, rw); fy = lerp(40, -300, ease_in(rw)); fx = lerp(40, 260, ease_in(rw)); buzz = 1.0 * (rw > 0)
            hl = ()
    props.bog_bg(c, T, PAL_A, blur=13, sun=(260, 900))
    with camera(c, z, W / 2, 1000, 0, 0, 40):
        chars.flytrap_plant(c, x, y + 820 * s, s, T, open_=op, head_y=-760, rosette=False, hairs_lit=hl,
                            look=(.2, .4), squint=.25 if T < 0 else .5, seed=1)
        if op > .3:
            chars.fly(c, **fly_on((x, y + 40 * s, s), fx, fy, s=.75 * s, T=T, buzz=buzz, kick=kick, look=look, fear=fear, seed=2))
    if T >= 0:
        rw = seg(T, TM["counting1"] + .05, TM["L2"])
        if rw > 0: rewind_fx(c, T, rw)
    # counter: frozen "2" pulsing at frame 0
    if T >= TM["t1n"]:
        n, tc = count_at(T)
        a = 1 - seg(T, TM["counting1"] + .2, TM["L2"]) if T >= 0 else 1.0
        counter(c, T, a=a)
    if T >= -0.3: hook(c, T)

def rewind_fx(c, T, k):
    for i in range(7):
        yy = (300 + i * 230 + T * 2400) % 1700 + 150
        c.drawRect(skia.Rect.MakeXYWH(0, yy, W, 6 + 4 * (i % 2)), P(alpha(skia.ColorWHITE, .22 * math.sin(math.pi * k))))
    props.rewind_icon(c, 160, 330, .9, a=math.sin(math.pi * k))

# ---------------------------------------------------------------- B: the fly arrives, touch ONE, the trap waits
TRAP_B = (540, 980, 1.15)
def shot_B(c, T):
    """Fly buzzes in, sips at the rim, bumps a trigger hair -> 1. Then the trap squints: could be a raindrop... waits (ring drains)."""
    t0 = TM["L2"]; x, y, s = TRAP_B
    z = lerp(1.0, 1.12, smooth(seg(T, t0, TM["L4"])))
    land = TM["lands"] + .35
    if T < land:
        u = ease_out(seg(T, t0, land)); fx, fy = lerp(560, 170, u), lerp(-700, 40, u) + 30 * math.sin(T * 9) * (1 - u); buzz, kick = 1.0, 0
    else:
        w = smooth(seg(T, TM["bumps"] - .5, TM["bumps"])); fx, fy = lerp(170, 140, w), 40; buzz, kick = 0.0, .15
    sip = (T > land) * (.5 + .5 * math.sin(T * 8))
    hl = (2,) if T >= TM["bumps"] else ()
    props.bog_bg(c, T, PAL_B, blur=12, sun=(820, 760))
    with camera(c, z, W / 2, 1050, 0, 0, 0):
        chars.flytrap_plant(c, x, y + 820 * s, s, T, open_=1.0, head_y=-760, hairs_lit=hl, look=(.5, .5) if T > land else (.8, -.6),
                            squint=.55 * smooth(seg(T, TM["L3"], TM["rain"])), seed=1)
        chars.fly(c, **fly_on((x, y + 40 * s, s), fx, fy - 8 * sip * (T < TM["bumps"]), s=.7 * s, T=T, buzz=buzz, kick=kick,
                              look=(-.6, .5), fear=0, seed=2))
    # key detail: the trigger hair (red arrow + ring), at the bump
    hx, hy = x + 118 * s * 1.0, y + 40 * s + (.42 * 146 - 82) * s
    sx, sy = W / 2 + (hx - W / 2) * z, H / 2 + (hy - 1050) * z
    if TM["bumps"] - .3 < T < TM["L3"] + .4:
        a = 1 - seg(T, TM["L3"] + .1, TM["L3"] + .4)
        with layer_alpha(c, a):
            red_ring(c, sx, sy + 20, 95, T, TM["bumps"] - .25)
            red_arrow(c, sx + 260, sy - 300, sx + 70, sy - 70, T, TM["bumps"] - .15)
            text(c, "HAIR", sx + 280, sy - 330, 110, scale=pop(T, TM["bumps"] - .1, .25), fill=skia.ColorWHITE, rot=-5)
    if T >= TM["one"]: counter(c, T)
    # the trap wonders: raindrop? (thought bubble) + memory window ring draining
    if T >= TM["L3"] - .1:
        k = pop(T, TM["L3"] - .1, .3, out_t=TM["L4"] - .25)
        bx, by = 300, 560
        if k > 0:
            c.save(); c.translate(bx, by); c.scale(k, k)
            for r_, dx, dy in ((22, 120, 150), (34, 70, 95)): c.drawCircle(dx, dy, r_, P(skia.ColorWHITE)); c.drawCircle(dx, dy, r_, P(hexc("#14121c"), stroke=6))
            c.drawPath(blob(0, 0, 150, 115, n=10, wob=.08, t=T, seed=3), P(skia.ColorWHITE)); c.drawPath(blob(0, 0, 150, 115, n=10, wob=.08, t=T, seed=3), P(hexc("#14121c"), stroke=7))
            props.raindrop(c, -30, 20 + 10 * math.sin(T * 4), 40, T)
            text(c, "?", 70, 45, 120, fill=RED, name="Bangers-Regular.ttf")
            c.restore()
        props.window_ring(c, 852, 700, 175, T, TM["one"], TM["bump2"] - TM["one"] + .2, a=1 - seg(T, TM["bump2"], TM["bump2"] + .2))

# ---------------------------------------------------------------- C: second bump -> TWO -> SNAP (a tenth of a second)
TRAP_C = (540, 1000, 1.3)
def shot_C(c, T):
    t0, ts = TM["L4"], TM["snap"]; x, y, s = TRAP_C
    sh = shake(T, ts, .4, 28)
    z = lerp(1.0, 1.08, smooth(seg(T, t0, ts))) * (1 + .04 * pulse(T, ts, .25))
    op = 1.0 - ease_in(seg(T, ts - .1, ts))
    bounce = .06 * math.sin(seg(T, ts, ts + .5) * math.pi * 3) * (1 - seg(T, ts, ts + .5))
    w = smooth(seg(T, TM["bump2"] - .4, TM["bump2"])); fx = lerp(140, 10, w)
    hl = (2, 1) if T >= TM["bump2"] else (2,)
    props.bog_bg(c, T, PAL_C, blur=14, sun=(540, 700))
    with camera(c, z, W / 2, 1000, 0, sh[0], sh[1]):
        chars.flytrap_head(c, x, y + 40 * s, s, T, open_=max(op, 0) , hairs_lit=hl, look=(0, .7), squint=.7 * (T > ts - .5),
                           shake_=4 * (T > ts) * (1 - seg(T, ts, ts + .6)))
        if op > .25:
            chars.fly(c, **fly_on((x, y + 40 * s, s), fx, 40 - 60 * (1 - op), s=.55 * s, T=T, kick=.2 + .8 * (T > TM["bump2"]),
                                  look=(.2, -.8) if T > TM["two"] else (-.5, .4), fear=smooth(seg(T, TM["two"], ts)), seed=2))
        else:
            caught_eyes(c, x, y + 40 * s, s, T, ts)
    if ts - .2 < T < ts + .25: speed_lines(c, T, W / 2, 1040, n=26, r0=300, a=.55)
    props.sound_word(c, T, ts, "SNAP!", 520, 540, 230, color=YEL, t_out=TM["L5"] + .3, rot=-8)
    flash(c, T, ts, .14, peak=.55)
    counter(c, T)

def caught_eyes(c, x, y, s, T, ts):
    """Inside the shut trap: just the fly's two red eyes peeking between the teeth."""
    k = seg(T, ts + .15, ts + .4)
    if k <= 0: return
    for d in (-1, 1):
        ex, ey = x + (40 + d * 26) * s, y - 2 * s
        c.drawCircle(ex, ey, 22 * s * k, P(hexc("#c0182a"))); c.drawCircle(ex + 4 * math.sin(T * 13), ey, 8 * s * k, P(skia.ColorWHITE))

# ---------------------------------------------------------------- D: 0.1 s number slam (re-hook)
def shot_D(c, T):
    t0 = TM["L5"]; tn = TM["tenth"]
    props.bog_bg(c, T, PAL_D, blur=16, sun=(800, 600))
    z = 1.25 + .06 * seg(T, t0, TM["L6"])
    with camera(c, z, W / 2, 1000, 0, *shake(T, t0, .3, 14)):
        chars.flytrap_head(c, 540, 1180, 1.1, T, open_=0.0, look=(-.4, -.6), squint=.3, shake_=3)
        caught_eyes(c, 540, 1180, 1.1, T, t0 - 1)
    # stopwatch hand ticking a tiny slice (drawn, no glyphs)
    cx, cy, r = 300, 470, 140
    k = pop(T, t0 + .05, .25)
    if k > 0:
        c.save(); c.translate(cx, cy); c.scale(k, k)
        c.drawCircle(0, 0, r + 14, P(hexc("#14121c"))); c.drawCircle(0, 0, r, rad((-40, -40), r * 1.4, [hexc("#ffffff"), hexc("#d8dde8")]))
        c.drawRoundRect(skia.Rect.MakeXYWH(-26, -r - 52, 52, 40), 10, 10, P(hexc("#14121c")))
        sweep = 36 * ease_out(seg(T, t0 + .2, tn + .1))
        c.drawArc(skia.Rect.MakeXYWH(-r + 14, -r + 14, 2 * r - 28, 2 * r - 28), -90, sweep, True, P(alpha(RED, .85)))
        for i in range(10):
            a = math.radians(-90 + i * 36); c.drawLine(math.cos(a) * (r - 26), math.sin(a) * (r - 26), math.cos(a) * (r - 6), math.sin(a) * (r - 6), P(hexc("#14121c"), stroke=7))
        a = math.radians(-90 + sweep); c.drawLine(0, 0, math.cos(a) * (r - 20), math.sin(a) * (r - 20), P(hexc("#14121c"), stroke=10)); c.drawCircle(0, 0, 14, P(hexc("#14121c")))
        c.restore()
    props.number_slam(c, T, tn, "0.1 s", y=720, size=230, t_out=TM["L6"] - .1, color=YEL)
    flash(c, T, tn, .12, peak=.35)

# ---------------------------------------------------------------- E: the catch: a twig can't kick -> reopens in 1-2 days
def shot_E(c, T):
    t0 = TM["L6"]; x, y, s = 540, 1060, 1.3
    z = lerp(1.0, 1.1, smooth(seg(T, t0, TM["L8"])))
    ro = smooth(seg(T, TM["day"], TM["reopens"] + .3))      # time-lapse reopen
    op = .9 * ro
    sky = ro
    pal = {k: mixc(v, hexc("#0a0f2a"), .5 * math.sin(math.pi * ro)) for k, v in PAL_B.items()}
    props.bog_bg(c, T, pal, blur=13, sun=(lerp(200, 900, ro), 760 - 200 * math.sin(math.pi * ro)))
    twig_out = smooth(seg(T, TM["reopens"] + .1, TM["L8"] - .05))
    with camera(c, z, W / 2, 1000, 0, 0, 0):
        chars.flytrap_head(c, x, y, s, T, open_=op, look=(.3 * math.sin(T * 2.5), .2), squint=.6 * (1 - ro), seed=1)
        if T >= TM["twig"] - .2:
            # twig sticks out of the shut trap (pops into view: the 'prey' is a twig)
            k = pop(T, TM["twig"] - .2, .3)
            props.twig(c, x + 210 * s + 120 * twig_out, y - 10 * s - 40 * ro + 260 * ease_in(twig_out), 360 * s * k, T, rot=-12 + 40 * twig_out)
    if T < TM["twig"]:
        for i, (qx, qy, t) in enumerate(((330, 560, TM["catch"] - .1), (560, 470, TM["eating"] - .2), (780, 580, TM["eating"]))):
            text(c, "?", qx, qy + 10 * math.sin(T * 5 + i), 200, fill=YEL if i != 1 else RED, name="Bangers-Regular.ttf", scale=pop(T, t, .25, out_t=TM["twig"] - .2), rot=-8 + 8 * i)
    if T >= TM["kick7"] - .05:     # no kicks = the counter is stuck at 2 (red X over a kick)
        a = 1 - seg(T, TM["day"] - .2, TM["day"])
        counter(c, T, x=852, y=700, a=a)
        k = pop(T, TM["kick7"] - .05, .25)
        if k > 0 and a > 0:
            with layer_alpha(c, a):
                for d in (-1, 1): c.drawLine(852 - 120 * k, 700 + d * 150 * k, 852 + 120 * k, 700 - d * 150 * k, P(RED, stroke=24))
    props.day_dial(c, 540, 500, 210, T, ro * 1.5, a=seg(T, TM["day"] - .2, TM["day"]) * (1 - seg(T, TM["L8"] - .3, TM["L8"])))
    if T >= TM["day"]:
        text(c, "1-2 DAYS", 540, 560, 120, fill=YEL, name="Bangers-Regular.ttf", scale=pop(T, TM["day"], .25, out_t=TM["L8"] - .3), rot=-4)

# ---------------------------------------------------------------- F/G: GULP-CAM inside the trap: 3, 4, 5 -> juices -> GULP
def shot_F(c, T):
    t0 = TM["L8"]; x, y, s = 540, 1020, 1.55
    kicks = [TM["kick8"] if "kick8" in TM else t0 + .25, TM["three"], TM["four"], TM["five"]]
    hit = max([t for t in kicks if t <= T], default=-9)
    sh = shake(T, hit, .25, 16, seed=int(hit * 10) % 7)
    xr = smooth(seg(T, t0 - .05, t0 + .3))                 # match-cut into GULP-CAM
    gp = TM["gulp"]
    juice = smooth(seg(T, TM["juices"] - .1, gp)) * .62
    squeeze = .04 * pulse(T, gp - .05, .4)
    c.drawRect(skia.Rect.MakeWH(W, H), rad((W / 2, 1000), 1300, [hexc("#2a0c2a"), PAL_X]))
    props.scanlines(c, a=.08, off=int(T * 60) % 8)
    with camera(c, 1.0 + .08 * seg(T, t0, TM["L10"]) + squeeze, W / 2, 1020, 0, *sh):
        def inside(cc):
            kick = 1.0 if T < gp + .1 else max(0, 1 - seg(T, gp, gp + .5))
            chars.fly(cc, 30 + 30 * math.sin(T * 7), -10, .95, T, kick=kick, fear=1, look=(math.sin(T * 6), -.3), buzz=kick * .6, seed=2)
            # hairs inside light up per kick
            for i, t in enumerate(kicks[1:]):
                if T >= t:
                    hx = (-140 + 140 * i)
                    cc.drawCircle(hx, 70, 34 * (1 + .3 * pulse(T, t, .3)), P(alpha(hexc("#fff36a"), .7), blur=12))
                    cc.drawLine(hx, 100, hx + 6 * math.sin(T * 9), 40, P(hexc("#fff36a"), stroke=8))
        chars.flytrap_head(c, x, y, s, T, open_=0.0, eyes=True, look=(0, .8), squint=.4, xray=inside, juices=juice,
                           shake_=2 * (T < gp))
    props.gulpcam_frame(c, T, a=xr)
    gold = T >= TM["food"]
    counter(c, T, x=W / 2, y=470, s=.9, gold=gold)
    if T >= TM["food"]:
        text(c, "FOOD!", W / 2 + 230, 470, 110, fill=YEL, name="Bangers-Regular.ttf", scale=pop(T, TM["food"], .25, out_t=gp - .2), rot=6)
    if T >= TM["juices"] - .1:
        red_arrow(c, 210, 1420, 300, 1220, T, TM["juices"], sw=12, color=LIME)
        text(c, "JUICES", 230, 1480, 70, fill=LIME, scale=pop(T, TM["juices"], .25, out_t=gp - .1))
    props.sound_word(c, T, gp, "GULP!", W / 2, 1450, 230, color=YEL, t_out=TM["L10"] - .1, rot=-6)
    flash(c, T, gp, .16, peak=.4)

# ---------------------------------------------------------------- H: days later (time-lapse), the trap swings open
def shot_H(c, T):
    t0, t1 = TM["L10"], TM["loop"]
    k = seg(T, t0, t1)
    cyc = k * 3.0                                           # sun/moon spin: several days
    night = .5 + .5 * math.cos(2 * math.pi * cyc)
    pal = {kk: mixc(v, hexc("#060a1e"), .65 * (1 - night)) for kk, v in PAL_A.items()}
    props.bog_bg(c, T, pal, blur=13, sun=(540 + 420 * math.cos(math.pi * (1 + cyc % 1)), 900 + 300 * math.sin(math.pi * (1 + cyc % 1))))
    op = smooth(seg(T, TM["swings"] - .2, t1 - .05))
    x, y, s = TRAP_A
    z = lerp(.88, .92, k)
    with camera(c, z, W / 2, 1000, 0, 0, 40):
        chars.flytrap_plant(c, x, y + 820 * s, s, T, open_=op, head_y=-760, rosette=False, look=(.2, -.6), squint=.5 * (1 - op), seed=1)
        # leftover husk drifts away on the breeze
        if op > .3:
            u = seg(T, TM["swings"] + .1, t1 + .5)
            with layer_alpha(c, 1 - u):
                chars.fly(c, x + (40 + 600 * u) * s, y + (40 - 300 * u) * s, .45 * s, T, rot=u * 4, look=(0, 0), seed=5)
    props.day_dial(c, 540, 560, 230, T, cyc, a=seg(T, t0, t0 + .2) * (1 - seg(T, t1 - .3, t1)))
    if T >= TM["days"]:
        text(c, "5-12 DAYS", 540, 640, 120, fill=YEL, name="Bangers-Regular.ttf", scale=pop(T, TM["days"], .25, out_t=t1 - .35), rot=-4)

SHEET_TIMES = None
def draw(c, T, ctx):
    END = TM["END"]
    if T >= TM["loop"]: shot_A(c, T - END); return
    if T < 0: shot_A(c, T); return
    if T < TM["L2"]: shot_A(c, T)
    elif T < TM["L4"]: shot_B(c, T)
    elif T < TM["L5"]: shot_C(c, T)
    elif T < TM["L6"]: shot_D(c, T)
    elif T < TM["L8"]: shot_E(c, T)
    elif T < TM["L10"]: shot_F(c, T)
    else: shot_H(c, T)
