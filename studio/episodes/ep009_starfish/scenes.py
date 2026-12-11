"""EP09 Starfish heist ('cracking the safe'). Shots are pure functions of T synced to word times.
Owner rule (8 Dec): NO narration captions. Only sparse labels / numbers / sound words."""
from engine.lib import *
from engine import chars, props
import re

CAPTIONS = False
MBLUR = []
GRAIN = 0.045
VIGNETTE_STRENGTH = 0.55

# a new palette per scene (midnight harbour heist)
PAL_A = dict(top=hexc("#061430"), mid=hexc("#0c3358"), low=hexc("#04101e"), far=hexc("#0a2440"), sand=hexc("#3a3a52"), glow=hexc("#9fe7ff"))
PAL_D = dict(top=hexc("#120a2e"), mid=hexc("#2a1a5a"), low=hexc("#080418"), far=hexc("#1c1240"), sand=hexc("#4a3a5a"), glow=hexc("#ff9fd0"))
PAL_E = dict(top=hexc("#041c22"), mid=hexc("#0a4048"), low=hexc("#021014"), far=hexc("#08303a"), sand=hexc("#2e4a48"), glow=hexc("#9fffe0"))
PAL_H = dict(top=hexc("#0a1036"), mid=hexc("#16306a"), low=hexc("#050a1e"), far=hexc("#10204a"), sand=hexc("#3c3a60"), glow=hexc("#ffe39f"))
YEL = hexc("#ffd83a"); RED = hexc("#ff2d3b"); CYAN = hexc("#7fe8ff"); PINK = hexc("#ff8fa3"); LIME = hexc("#c8ff7a")

TM = {}

def setup(ctx):
    TL = ctx["TL"]; L = TL["lines"]; Wd = TL["words"]
    def wfind(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]["s"]
    END = TL["end"]
    TM.update(END=END, **{k: v["s"] for k, v in L.items()}, **{k + "e": v["e"] for k, v in L.items()})
    TM["stomach1"] = wfind("L1", "stomach"); TM["target"] = wfind("L2", "target"); TM["safe"] = wfind("L2", "safe")
    TM["crew"] = wfind("L3", "crew"); TM["feet"] = wfind("L3", "feet"); TM["pull"] = wfind("L3", "pull")
    TM["holds"] = wfind("L4", "holds"); TM["tighter"] = wfind("L4", "tighter")
    TM["muscle"] = wfind("L5", "muscle"); TM["tired"] = wfind("L5", "tired"); TM["cracks"] = wfind("L5", "cracks")
    TM["mm"] = wfind("L6", "millimeter"); TM["needs"] = wfind("L6", "needs")
    TM["twist"] = wfind("L7", "twist"); TM["two"] = wfind("L7", "two"); TM["stomachs"] = wfind("L7", "stomachs")
    TM["out"] = wfind("L8", "out"); TM["shell8"] = wfind("L8", "shell")
    TM["digests"] = wfind("L9", "digests"); TM["inside"] = wfind("L9", "inside")
    TM["slurps"] = wfind("L10", "slurps"); TM["back"] = wfind("L10", "back"); TM["gulp"] = wfind("L10", "gulp")
    TM["empty"] = wfind("L11", "empty"); TM["getaway"] = wfind("L11", "getaway"); TM["who"] = wfind("L11", "who")
    TM["loop"] = TM["who"] - 0.05            # the closing run-up IS shot A at negative time -> seamless loop
    TM["cam"] = TM["L8"] - .15               # match cut into GULP-CAM
    MBLUR[:] = [(TM["L2"] - .12, TM["L2"] + .14, 4), (TM["L4"] - .1, TM["L4"] + .14, 4), (TM["cracks"] - .05, TM["cracks"] + .2, 3),
                (TM["slurps"] - .05, TM["slurps"] + .35, 3), (TM["loop"] - .1, TM["loop"] + .14, 4)]

def whip(T, t_cut, d=.16, dist=900):
    """Horizontal whip-pan offset entering a shot at t_cut (from the right)."""
    k = seg(T, t_cut, t_cut + d)
    return dist * (1 - ease_out(k)) if k < 1 else 0.0

def streaks(c, T, t_cut, d=.18):
    k = 1 - seg(T, t_cut, t_cut + d)
    if k <= 0: return
    for i in range(9):
        yy = 180 + i * 190 + 40 * math.sin(i * 7.1)
        c.drawRect(skia.Rect.MakeXYWH(-40, yy, W + 80, 10 + 8 * (i % 3)), P(alpha(skia.ColorWHITE, .2 * k), blur=6))

# ---------------------------------------------------------------- shared: the heist pose (clam = safe, star humped on top)
def heist(c, T, gap, stomach, pull=0.0, strain=0.0, fear=0.0, look=(0, -.8), slook=(0, .5), squint=0.0, mouth="smirk", clam_lid=0.0, seed=0):
    cs, cy, hs, hy = 1.5, 1250, .72, 965
    chars.clam(c, 540, cy, cs, T, gap=gap, strain=strain, fear=fear, look=look, lid=clam_lid, seed=seed)
    chars.starfish_hump(c, 540, hy - 8 * pull * (.5 + .5 * math.sin(T * 6)), hs, T, pull=pull, stomach=stomach, look=slook, squint=squint,
                        mouth=mouth, crack_y=(cy - gap * 70 * cs - hy) / hs + 8, seed=seed)
    return cs, cy

def hook(c, T, t0=-0.35):
    """≤5-word hook, top third, popped across the loop seam, gone by 2.4 s."""
    a = 1 - seg(T, 2.0, 2.35)
    s = pop(T, t0, .3) if T < t0 + .3 else 1.0
    text(c, "STOMACH", W / 2 - 40, 380, 150, fill=skia.ColorWHITE, name="Bangers-Regular.ttf", scale=s, a=a, rot=-5)
    text(c, "OUT?!", W / 2 + 120, 530, 170, fill=YEL, name="Bangers-Regular.ttf", scale=s, a=a, rot=-5)

# ---------------------------------------------------------------- A: cold open, stomach mid-ooze into the crack (also the loop shot for T<0)
def shot_A(c, T):
    pre = TM["loop"] - TM["END"]
    if T < 0:
        u = seg(T, pre, 0)
        z = lerp(1.25, 1.55, smooth(u)); st = lerp(.05, .72, smooth(seg(T, pre + .2, 0))); gap = lerp(.22, .42, smooth(u))
        dx = whip(T, pre)
    else:
        z = 1.55 + .1 * smooth(seg(T, 0, TM["L2"])); st = lerp(.72, 1.0, smooth(seg(T, 0, TM["stomach1"] + .4))); gap = .42; dx = 0
    props.seabed_bg(c, T, PAL_A, blur=12, floor=1250)
    with camera(c, z, 540, 1080, 0, dx, 80):
        heist(c, T, gap, st, pull=.6, strain=.8, fear=1, look=(0, -.9), slook=(0, .6), mouth="smirk", clam_lid=.15)
    bubbles(c, T, (0, 1500, W, 1900), n=6, seed=31, a=.4)
    if T < 0: streaks(c, T, pre)
    if T >= -0.35: hook(c, T)
    # key detail at "stomach?": red arrow onto the stomach
    if T >= TM["stomach1"] - .1:
        a = 1 - seg(T, TM["L2"] - .3, TM["L2"] - .05)
        with layer_alpha(c, a):
            red_arrow(c, 880, 760, 640, 1060, T, TM["stomach1"] - .1, sw=16)

# ---------------------------------------------------------------- B: blueprint briefing: the target = the safe
def shot_B(c, T):
    t0 = TM["L2"]
    props.blueprint_bg(c, T)
    dx = whip(T, t0)
    with camera(c, 1.0 + .05 * seg(T, t0, TM["L3"]), 540, 1000, -2, dx, 0):
        # chalk sketch of the safe outline + hinge + dimension lines
        props.sketch_line(c, [(40, 1170), (150, 760), (540, 650), (930, 760), (1040, 1170), (540, 1380)], T, t0, .6, closed=True, sw=8)
        props.sketch_line(c, [(60, 1470), (1020, 1470)], T, t0 + .3, .4, sw=6)
        for xx in (60, 1020): props.sketch_line(c, [(xx, 1440), (xx, 1500)], T, t0 + .6, .1, sw=6)
        chars.clam(c, 540, 1180, 2.3, T, gap=0, look=(.2 * math.sin(T * 1.3), -.3), fear=.3 * seg(T, TM["safe"], TM["safe"] + .3), seed=2)
        props.padlock(c, 540, 1270, 1.3, T, TM["safe"] - .1, shake_amp=3 * seg(T, TM["safe"], TM["safe"] + .5))
        props.safe_dial(c, 850, 470, 100, T, -40 + 300 * ease_io(seg(T, t0 + .1, TM["L3"])), a=seg(T, t0 + .2, t0 + .4))
    props.target_stamp(c, T=T, x=330, y=500, s=1.2, t0=TM["target"] + .05)
    streaks(c, T, t0)

# ---------------------------------------------------------------- C: the crew: hundreds of tube feet -> PULL!
def shot_C(c, T):
    t0, tp = TM["L3"], TM["pull"]
    c.drawRect(skia.Rect.MakeWH(W, H), rad((540, 900), 1200, [hexc("#2a1240"), hexc("#12062a"), hexc("#06020e")], [0, .5, 1]))
    sh = shake(T, tp, .3, 16)
    z = 1.0 + .06 * seg(T, t0, TM["L4"])
    with camera(c, z, 540, 960, 0, *sh):
        # underside of one arm, seen from below: a long orange band with rows of tube feet reaching DOWN to the shell
        arm = skia.Path(); arm.addRoundRect(skia.Rect.MakeXYWH(-120, 520, 1320, 300), 150, 150)
        shaded(c, arm, chars.STAR_COL, light=(-.2, -.6), rim=chars.STAR_RIM, rim_w=12, outline=chars.STAR_OUT, ow=9)
        c.drawRect(skia.Rect.MakeXYWH(-100, 655, 1280, 30), P(alpha(shade(chars.STAR_COL, -.4), .6)))
        k = ease_out(seg(T, tp - .1, tp + .2))            # taut on PULL
        shell_y = 1150 - 50 * k
        for row in range(2):
            for i in range(7):
                n_i = row * 7 + i; ti = TM["crew"] + .07 * n_i
                reach = ease_out(seg(T, ti, ti + .35))
                bx = 90 + i * 150 + row * 75; by = 800 + row * 30
                ex = bx + 24 * math.sin(T * 4 + n_i) * (1 - k); ey = lerp(by + 70, shell_y, reach) - 30 * abs(math.sin(T * 5 + n_i)) * (1 - k) * reach
                chars.tube_foot(c, bx, by, ex, ey, T, w=66 - 10 * row, seed=n_i)
        # top edge of the clam shell below
        sh_p = skia.Path(); sh_p.moveTo(-60, shell_y + 20); sh_p.cubicTo(300, shell_y - 30, 780, shell_y - 30, 1140, shell_y + 20); sh_p.lineTo(1140, 1700); sh_p.lineTo(-60, 1700); sh_p.close()
        shaded(c, sh_p, hexc("#efe2c8"), light=(-.2, -.8), outline=hexc("#2a1d14"), ow=7)
        for i in range(-6, 7): c.drawLine(540 + i * 80, shell_y + 30, 540 + i * 120, 1700, P(alpha(hexc("#9a8a70"), .5), stroke=6))
    if T >= TM["feet"] - .1:
        text(c, "TUBE FEET", 540, 420, 120, fill=YEL, scale=pop(T, TM["feet"] - .1, .25, out_t=tp - .05), rot=-3)
    props.sound_word(c, T, tp, "PULL!", 540, 460, 240, color=YEL, t_out=TM["L4"] - .05, rot=-6)
    flash(c, T, tp, .12, peak=.3)

# ---------------------------------------------------------------- D: tug of war: muscle meter drains -> the safe CRACKS
def shot_D(c, T):
    t0, tc = TM["L4"], TM["cracks"]
    tug = .5 + .5 * math.sin((T - t0) * 5.0)
    gap = .05 * tug * (T < tc) + .38 * ease_out(seg(T, tc, tc + .35))
    lvl = 1 - smooth(seg(T, TM["holds"], TM["tired"] + .3))
    sh = shake(T, tc, .45, 26)
    z = lerp(1.38, 1.5, smooth(seg(T, t0, TM["L6"]))) * (1 + .03 * pulse(T, tc, .3))
    props.seabed_bg(c, T, PAL_D, blur=13, floor=1250)
    with camera(c, z, 540, 1090, 0, sh[0] + whip(T, t0), sh[1] + 40):
        heist(c, T, gap, 0.0, pull=.6 + .4 * tug, strain=.4 + .6 * (1 - lvl), fear=.6 + .4 * (T > tc), look=(.3 * math.sin(T * 3), -.6),
              slook=(0, .4), squint=.25 * (T < TM["tighter"] + .3), mouth="smirk" if T < tc else "o", clam_lid=.5 * (1 - lvl) * (T < tc), seed=4)
    a = seg(T, TM["holds"] - .25, TM["holds"]) * (1 - seg(T, tc - .1, tc + .08))
    props.fatigue_meter(c, 540, 420, 1.1, T, lvl, label="MUSCLE", a=a)
    if T >= TM["tighter"] - .05:   # tug arrows (drawn): the arms heave up
        k = pop(T, TM["tighter"] - .05, .25, out_t=TM["L5"] - .1)
        if k > 0:
            for d in (-1, 1): red_arrow(c, 540 + d * 400, 1020, 540 + d * 400, 760, T, TM["tighter"] - .05, sw=16, color=YEL)
    props.sound_word(c, T, tc, "CRACK!", 540, 600, 230, color=YEL, t_out=TM["L6"] - .1, rot=-7)
    flash(c, T, tc, .14, peak=.5)
    streaks(c, T, t0)

# ---------------------------------------------------------------- E: macro on the crack: caliper -> 1 mm
def shot_E(c, T):
    t0, tm = TM["L6"], TM["mm"]
    props.seabed_bg(c, T, PAL_E, blur=16, floor=1250)
    z = lerp(2.6, 2.8, seg(T, t0, TM["L7"]))
    with camera(c, z, 540, 1155, 0, 0, 120):
        chars.clam(c, 540, 1250, 1.5, T, gap=.38, strain=.3, fear=1, look=(0, -.9), seed=4)
    # crack line on screen ≈ y = H/2+120 + (1250-.38*70*1.5-1155)*z
    cy = H / 2 + 120 + (1250 - .38 * 70 * 1.5 - 1155) * z
    cal = ease_out(seg(T, t0 + .05, tm))
    props.caliper(c, 760, lerp(cy - 600, cy - 8, cal), 1.0, T, 26, a=seg(T, t0, t0 + .15))
    if T >= tm - .2:
        red_ring(c, 760, cy - 10, 110, T, tm - .2, sw=14)
        red_arrow(c, 560, cy - 330, 690, cy - 80, T, tm - .1, sw=14)
    if T >= tm: text(c, "1 mm", W / 2, 560, 250, fill=YEL, scale=pop(T, tm, .26, out_t=TM["L7"] - .15), rot=-5)
    flash(c, T, tm, .1, peak=.3)

# ---------------------------------------------------------------- F: twist: X-ray -> TWO stomachs, one slides out
def shot_F(c, T):
    t0, t2 = TM["L7"], TM["two"]
    c.drawRect(skia.Rect.MakeWH(W, H), rad((W / 2, 960), 1200, [hexc("#0e3a52"), hexc("#061a2a"), hexc("#020a12")], [0, .5, 1]))
    props.scanlines(c, a=.08, off=int(T * 60) % 8)
    xr = smooth(seg(T, t0 - .05, t0 + .3))
    z = lerp(1.0, 1.12, smooth(seg(T, t0, TM["cam"])))
    with camera(c, z, 540, 1000, 0, 0, 0):
        with layer_alpha(c, 1 - xr):
            chars.starfish(c, 540, 1000, 1.7, T, look=(0, .3), mouth="smirk", mask=True, seed=3)
        with layer_alpha(c, xr):
            chars.starfish(c, 540, 1000, 1.7, T, xray=True, stomachs=pulse(T, TM["stomachs"], .6), cardiac_out=smooth(seg(T, TM["L8"] - .3, TM["cam"])))
    if T >= t2 - .05:
        for i, (lx, ly, num) in enumerate(((540 + 260, 990 - 60, "2"), (540 + 260, 1060 + 110, "1"))):
            k = pop(T, t2 - .05 + .18 * i, .25, out_t=TM["cam"] - .2)
            if k > 0:
                c.drawCircle(lx, ly, 62 * k, P(hexc("#14121c"))); c.drawCircle(lx, ly, 52 * k, P(YEL if i == 0 else PINK))
                text(c, num, lx, ly + 30 * k, 90, fill=skia.ColorWHITE, scale=k)
                c.drawLine(lx - 60 * k, ly, 540 + (90 if i == 0 else 120), ly, P(alpha(skia.ColorWHITE, .7 * min(1, k)), stroke=6))
    props.number_slam(c, T, TM["stomachs"], "2 STOMACHS", y=470, size=170, t_out=TM["L8"] - .1, color=YEL)
    props.gulpcam_frame(c, T, a=xr * .0)

# ---------------------------------------------------------------- G: GULP-CAM inside the safe: stomach in, digest, slurp back
def stomach_in(c, T, x, y, s, spread, retract=0.0):
    """Pink stomach entering the side cut-away clam through the gap (right) and spreading over the meat."""
    if spread <= 0.01: return
    gx, gy = x + 290 * s, y - 6 * s
    k = spread * (1 - retract)
    tube = [(W + 80, y - 520 * s), (gx + 160 * s, y - 260 * s), (gx + 20 * s, gy - 10 * s), (gx - 160 * s * k, gy)]
    c.drawPath(smooth_path(tube, closed=False), P(hexc("#7a1a34"), stroke=78 * s))
    c.drawPath(smooth_path(tube, closed=False), P(PINK, stroke=64 * s))
    c.drawPath(smooth_path(tube, closed=False), P(alpha(skia.ColorWHITE, .45), stroke=14 * s, blur=3))
    if k > .05:
        sac = blob(x + (60 - 70 * k) * s, y + 2 * s, (40 + 210 * k) * s, (30 + 72 * k) * s, n=14, wob=.1, t=T * 1.6, seed=9)
        c.drawPath(sac, P(alpha(PINK, .72))); c.drawPath(sac, P(hexc("#c23a5a"), stroke=6))
        c.drawOval(skia.Rect.MakeXYWH(x - 80 * s * k, y - 50 * s * k, 120 * s * k, 26 * s * k), P(alpha(skia.ColorWHITE, .55), blur=4))

def shot_G(c, T):
    t0 = TM["cam"]; ts = TM["slurps"]; tg = TM["gulp"]
    c.drawRect(skia.Rect.MakeWH(W, H), rad((W / 2, 1000), 1300, [hexc("#3a0c2a"), hexc("#14061e"), hexc("#06020c")], [0, .5, 1]))
    props.scanlines(c, a=.08, off=int(T * 60) % 8)
    spread = ease_out(seg(T, t0, TM["shell8"] + .3))
    meat = 1 - .82 * smooth(seg(T, TM["digests"], ts))
    retract = ease_in(seg(T, ts, ts + .45))
    sh = shake(T, ts, .4, 14)
    x, y, s = 500, 1060, 1.35
    z = 1.0 + .06 * seg(T, t0, ts) + .05 * pulse(T, ts, .4)
    with camera(c, z, 540, 1060, 0, *sh):
        chars.clam_side(c, x, y, s, T, gap=.75, meat=meat * (1 - .7 * retract), muscle=.35, seed=1, thick=True)
        with layer_alpha(c, .9): chars.starfish(c, W + 40, y - 640 * s, 1.25, T, rot=20, xray=True, cardiac_out=1 - retract)
        stomach_in(c, T, x, y, s, spread, retract)
        if TM["digests"] - .2 < T < ts + .1:
            props.drip_drops(c, T, x - 40, y - 140, n=9, col=LIME, a=.9 * seg(T, TM["digests"] - .2, TM["digests"] + .2), spread=300)
            bubbles(c, T, (x - 300, y - 120, 520, 200), n=10, seed=7, a=.5, rmax=12, speed=60)
    props.gulpcam_frame(c, T, a=smooth(seg(T, t0, t0 + .25)) * (1 - seg(T, tg - .25, tg - .05)))
    if T >= TM["digests"] - .1:
        red_arrow(c, 860, 760, 620, 960, T, TM["digests"] - .1, sw=14, color=LIME)
    props.sound_word(c, T, ts + .05, "SLURP!", 600, 560, 210, color=PINK, t_out=tg - .15, rot=6)
    streaks(c, T, ts, .3)
    if T >= tg - .2:      # GULP: the starfish (top view) gulps the meal home, a bulge in its disc
        k = smooth(seg(T, tg - .2, tg + .05))
        with layer_alpha(c, k):
            props.seabed_bg(c, T, PAL_H, blur=14, floor=1300)
            sq = 1 + .12 * pulse(T, tg, .35)
            c.save(); c.translate(540, 1050); c.scale(sq, 2 - sq); c.translate(-540, -1050)
            chars.starfish(c, 540, 1050, 1.75, T, look=(0, -.2), squint=.6 * pulse(T, tg, .6), mouth="o" if T < tg + .25 else "grin", mask=True, seed=3)
            c.restore()
    props.sound_word(c, T, tg, "GULP!", 540, 560, 250, color=YEL, t_out=TM["L11"] - .1, rot=-6)
    flash(c, T, tg, .16, peak=.45)

# ---------------------------------------------------------------- H: clean getaway: EMPTY shell, the star glides off
def shot_H(c, T):
    t0, t1 = TM["L11"], TM["loop"]
    u = seg(T, TM["getaway"] - .2, t1)
    props.seabed_bg(c, T, PAL_H, blur=12, floor=1300, cam_x=300 * u)
    with camera(c, 1.0, 540, 1000, 0, 0, 0):
        chars.clam(c, 430, 1300, 1.7, T, gap=1.0, empty=True, seed=5)
        sx = lerp(700, 1500, ease_in(u)); sy = lerp(700, 520, u)
        chars.starfish(c, sx, sy, .95, T, rot=-25 * u + 8 * math.sin(T * 2), look=(1, -.2), mouth="grin", mask=True, wiggle=1 + 2 * u, seed=3)
    props.target_stamp(c, 430, 1190, 1.15, T, TM["empty"] - .05, word="EMPTY")
    props.laser_grid(c, T, TM["getaway"] - .1, t1 + .05, a=.8)

SHEET_TIMES = None
def draw(c, T, ctx):
    END = TM["END"]
    if T >= TM["loop"]: shot_A(c, T - END); return
    if T < 0: shot_A(c, T); return
    if T < TM["L2"]: shot_A(c, T)
    elif T < TM["L3"]: shot_B(c, T)
    elif T < TM["L4"]: shot_C(c, T)
    elif T < TM["L6"]: shot_D(c, T)
    elif T < TM["L7"]: shot_E(c, T)
    elif T < TM["cam"]: shot_F(c, T)
    elif T < TM["L11"]: shot_G(c, T)
    else: shot_H(c, T)
