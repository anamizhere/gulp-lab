"""EP15 Flamingo: nature's slowest makeover. Shots are pure functions of T synced to word times.
Owner rule (8 Dec): NO narration captions. Only sparse labels / numbers / sound words."""
from engine.lib import *
from engine import chars, props
import re

CAPTIONS = False
MBLUR = []
GRAIN = 0.04
VIGNETTE_STRENGTH = 0.5

def _pal(top, mid, low, sun, salt, water, water2, flock):
    return dict(top=hexc(top), mid=hexc(mid), low=hexc(low), sun=hexc(sun), salt=hexc(salt), water=hexc(water), water2=hexc(water2), flock=hexc(flock))
# pastel flamingo pink + lagoon turquoise + salt-flat white: a new mix per scene
PAL_A = _pal("#ff8fb8", "#ffc2b4", "#ffeedd", "#fff4c8", "#fbf6f0", "#3fd2cc", "#127f8e", "#ff7fae")   # sunrise lagoon (open/loop)
PAL_B = _pal("#e0458f", "#ff8fbf", "#ffd6e6", "#fff0f6", "#fff6fa", "#35c6d0", "#0f6f86", "#ff5d9a")   # makeover stage
PAL_C = _pal("#3fb8e8", "#a8e8ee", "#fff6ea", "#ffffff", "#fbf8f2", "#2fd0c0", "#0a7a88", "#ff8fb4")   # bright midday
PAL_D = _pal("#5a3a9a", "#d77aaf", "#ffc9b0", "#ffe6b0", "#f6e8ee", "#36b4c4", "#123f6e", "#e070a8")   # twist: lavender dusk
PAL_E = _pal("#c9c2dc", "#f0e6ee", "#fffaf6", "#ffffff", "#ffffff", "#8fdcd8", "#3f8e9a", "#e8d6de")   # pale, washed out
YEL = hexc("#ffd83a"); RED = hexc("#ff2d3b"); WHITE = skia.ColorWHITE; PINK = hexc("#ff4f86"); TEAL = hexc("#22c8c0")
SWEEP_HZ = 1.25           # head sweep while filtering (ep15_flamingo_head_pose)

TM = {}
def setup(ctx):
    TL = ctx["TL"]; L = TL["lines"]; Wd = TL["words"]
    def wfind(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]["s"]
    END = TL["end"]
    TM.update(END=END, **{k: v["s"] for k, v in L.items()}, **{k + "e": v["e"] for k, v in L.items()})
    for key, lid, pat in (("pink1", "L1", "pink"), ("where", "L1", "how"), ("makeover", "L2", "makeover"), ("star", "L3", "star"),
                          ("fluffy", "L3", "fluffy"), ("chick3", "L3", "chick"), ("dinner", "L4", "dinner"), ("upside", "L4", "upside"),
                          ("beak", "L5", "beak"), ("sieve", "L5", "sieve"), ("tongue", "L5", "tongue"), ("pumps", "L5", "pumps"),
                          ("out6", "L6", "out"), ("in6", "L6", "shrimp"), ("shrimp", "L6", "shrimp"), ("algae", "L6", "algae"),
                          ("pigments", "L7", "pigment"), ("carrots", "L7", "carrot"), ("feather", "L8", "feather"), ("turns", "L8", "turns"),
                          ("years", "L8", "years"), ("twist", "L9", "twist"), ("parents", "L9", "parents"), ("fade", "L9", "fade"),
                          ("red", "L10", "red"), ("milk", "L10", "milk"), ("chick10", "L10", "chick"), ("send", "L11", "end"),
                          ("white", "L11", "white"), ("worry", "L12", "worry"), ("eat", "L12", "eat"), ("back", "L12", "back")):
        TM[key] = wfind(lid, pat)
    TM["gulp"] = TM["L6e"] + .12                             # voice no longer says "Gulp": the SFX lands just after "algae in."
    TM["after"] = max(TM["back"] + .3, TM["L12e"])          # refill runs to the end of the last line
    TM["sB"] = TM["L2"] - .05; TM["sC"] = TM["L4"] - .08; TM["sD"] = TM["L5"] - .1; TM["sE"] = TM["L7"] - .08; TM["sF"] = TM["L8"] - .1
    TM["sG"] = TM["L9"] - .08; TM["sH"] = TM["L11"] - .08; TM["sI"] = TM["L12"] - .1
    TM["loop"] = END - .4                                   # the closing shot hands over to shot A at negative time
    MBLUR[:] = [(TM["sC"] - .02, TM["sC"] + .2, 4), (TM["sD"] - .02, TM["sD"] + .2, 4), (TM["gulp"] - .02, TM["gulp"] + .25, 3),
                (TM["sG"] - .02, TM["sG"] + .2, 4), (TM["sI"] - .02, TM["sI"] + .2, 4)]

def whip_in(T, t0, dist=700, dur=.2):
    """Camera x offset for a whip-pan entrance (motion-blurred via MBLUR)."""
    return dist * (1 - ease_out(seg(T, t0, t0 + dur)))

def hook(c, T, t0=-0.3):
    """≤5-word hook, top third, popped across the loop seam, gone by 2.3 s."""
    a = 1 - seg(T, 2.0, 2.3)
    if a <= 0: return
    s = pop(T, t0, .3) if T < t0 + .3 else 1.0
    text(c, "BORN GREY?!", W / 2, 400, 160, fill=YEL, name="Bangers-Regular.ttf", scale=s, a=a, rot=-5)

def sparkles_around(c, T, cx, cy, rx, ry, n=10, seed=0, rate=1.6, size=34):
    r = rng(seed)
    for i in range(n):
        ph = (T * rate + r.random()) % 1; a = r.random() * 2 * math.pi
        x = cx + math.cos(a) * rx * (.6 + .5 * r.random()); y = cy + math.sin(a) * ry * (.6 + .5 * r.random())
        props.ep15_sparkle(c, x, y, size * math.sin(math.pi * ph), T, rot=i * 25)

# ---------------------------------------------------------------- A: cold open (also the loop shot for T<0)
def shot_A(c, T, pink=1.0, head_down=1.0, chick_dx=0.0, zoom_k=0.0):
    """A hot-pink adult filters upside down (head in the water, sweeping) right beside a fluffy grey chick that stares up at it.
    Mods (pink, head_down, chick_dx, zoom_k) are used by the closing shot and are neutral (1, 1, 0, 0) here."""
    props.ep15_lagoon_bg(c, T, PAL_A, horizon=900, blur=12)
    z = 1.0 + .04 * smooth(seg(T, 0, TM["L2"])) if T >= 0 else 1.0
    z -= .1 * zoom_k
    with camera(c, z, 560, 1000, 0, 0, 0):
        chars.ep15_flamingo(c, 800, 760, 1.25, T, pink=pink, base=chars.EP15_WHITE, head_down=head_down, sweep=1.0, facing=-1, seed=3, look=(1, .4))
        lk = (.6, -.9) if T < 0 or T < TM["where"] else (-.2, -.2)
        chars.ep15_chick(c, 215 + chick_dx, 1150, 1.05, T, look=lk, seed=1, wide=.3 * pulse(T, TM["where"], .6) if T >= 0 else 0, hop=0)
        props.ep15_water_fg(c, T, 1310, a=.7, ripple_x=800 - 300 * 1.25, ripple_t=.2)
        props.bubbles(c, T, (300, 1330, 600, 1480), n=8, seed=4, a=.4, rmax=10, speed=60)
    if T >= 0 and TM["where"] - .05 <= T < TM["L2"]:
        text(c, "?", 230, 760, 240, fill=PINK, name="Bangers-Regular.ttf", scale=pop(T, TM["where"] - .05, .25, out_t=TM["L2"] - .15), rot=-10)
    if T < 2.4: hook(c, T)

# ---------------------------------------------------------------- B: makeover stage: welcome + our star + BEFORE photo
def pic_bg(c, r, pal):
    hz = r.top() + r.height() * .6
    c.drawRect(skia.Rect.MakeLTRB(r.left(), r.top(), r.right(), hz), lin((0, r.top()), (0, hz), [pal["top"], pal["low"]]))
    c.drawRect(skia.Rect.MakeLTRB(r.left(), hz, r.right(), r.bottom()), lin((0, hz), (0, r.bottom()), [pal["water"], pal["water2"]]))

def chick_pic(c, r, T):
    pic_bg(c, r, PAL_B)
    chars.ep15_chick(c, r.centerX(), r.centerY() + r.height() * .12, r.width() / 620, 1.0, look=(.6, .3), seed=1)

def shot_B(c, T):
    t0 = TM["sB"]
    props.ep15_lagoon_bg(c, T, PAL_B, horizon=1000, blur=12, flock=.6)
    # spotlight beams sweeping (pink + turquoise)
    for k, (col, ph) in enumerate(((hexc("#ffd0e6"), 0), (hexc("#b0fff6"), 1.7))):
        a = math.radians(90 + 22 * math.sin(T * 1.6 + ph))
        x0 = 140 + 800 * k; p = skia.Path(); p.moveTo(x0, 150)
        for s_ in (-1, 1): p.lineTo(x0 + math.cos(a + s_ * .16) * 1900, 150 + math.sin(a + s_ * .16) * 1900)
        p.close(); c.drawPath(p, P(alpha(col, .22), blur=20))
    dx = whip_in(T, t0, -700)
    zs = 1.0 + .08 * ease_io(seg(T, TM["star"] - .1, TM["chick3"]))
    with camera(c, zs, 540, 1050, 0, dx, 0):
        props.ep15_nest(c, 540, 1240, 1.1, T)
        chars.ep15_chick(c, 540, 1000, 1.45, T, look=(.15, .25), seed=1, hop=1.0 if T < TM["L3"] else .3, wide=.3 * pulse(T, TM["chick3"], .5))
    # glitter on 'makeover': a swirl of sparkles around the star
    if T >= TM["makeover"] - .1:
        r = rng(15)
        for i in range(16):
            tt = TM["makeover"] - .1 + i * .05
            a = i * .9 + T * 1.5; rr = 330 + 60 * math.sin(i)
            props.ep15_sparkle(c, 540 + math.cos(a) * rr, 980 + math.sin(a) * rr * 1.1, 46, T, t0=tt, rot=i * 30)
    sparkles_around(c, T, 540, 1000, 360, 380, n=6, seed=2, size=26)
    # BEFORE photo on 'chick': camera flash, then the snapshot drops in and tilts
    tc = TM["chick3"]
    if T >= tc - .02:
        k = ease_out(seg(T, tc, tc + .35))
        props.ep15_photo(c, lerp(540, 300, k), lerp(980, 470, k), lerp(760, 330, k), lerp(0, -8, k), T,
                         draw_fn=lambda cc, rr: chick_pic(cc, rr, T), label="BEFORE", label_col=hexc("#7a7280"), flash_k=1 - seg(T, tc, tc + .3))
    flash(c, T, tc - .02, .16, peak=.8)

# ---------------------------------------------------------------- C: step one: dinner upside down (the grey youngster flips its head)
def shot_C(c, T):
    t0 = TM["sC"]
    props.ep15_lagoon_bg(c, T, PAL_C, horizon=880, blur=12, cam_x=T * 30)
    hd = ease_io(seg(T, TM["dinner"], TM["upside"] + .35))
    dx = whip_in(T, t0, 700)
    with camera(c, 1.05, 540, 960, 0, dx, 0):
        chars.ep15_flamingo(c, 470, 640, 1.1, T, pink=.06, head_down=hd, sweep=seg(T, TM["upside"] + .35, TM["upside"] + .6), seed=5,
                            look=(1, .3) if hd < .5 else (1, -.3))
        props.ep15_water_fg(c, T, 1150, a=.7, ripple_x=470 + 300 * 1.1 if hd > .9 else None)
        props.splash(c, T, TM["upside"] + .15, 470 + 300 * 1.1, 1150, scale=.7)
    # curved arrow shows the flip
    if TM["dinner"] - .05 <= T:
        k = seg(T, TM["dinner"] - .05, TM["upside"] + .2); a = 1 - seg(T, TM["L4e"] + .1, TM["L4e"] + .3)
        if a > 0:
            pts = [(700, 380), (900, 560), (930, 820), (860, 1030)]
            m = max(2, int(len(pts) * 8 * k)); sp = chars._ep15_bez(*pts, n=32)[:max(2, int(33 * k))]
            c.drawPath(smooth_path(sp, closed=False), P(alpha(hexc("#1d1424"), a), stroke=26))
            c.drawPath(smooth_path(sp, closed=False), P(alpha(WHITE, a), stroke=14))
            if k > .95:
                (x0, y0), (x1, y1) = sp[-3], sp[-1]; ang = math.atan2(y1 - y0, x1 - x0)
                hp = skia.Path(); hp.moveTo(x1 + math.cos(ang) * 30, y1 + math.sin(ang) * 30)
                hp.lineTo(x1 + math.cos(ang + 2.4) * 34, y1 + math.sin(ang + 2.4) * 34); hp.lineTo(x1 + math.cos(ang - 2.4) * 34, y1 + math.sin(ang - 2.4) * 34); hp.close()
                c.drawPath(hp, P(alpha(WHITE, a))); c.drawPath(hp, P(alpha(hexc("#1d1424"), a), stroke=6))

# ---------------------------------------------------------------- D: GULP-CAM inside the upside-down bill: sieve + piston tongue
PUMP_HZ = 2.0
def pump(T): return .5 - .5 * math.cos(2 * math.pi * PUMP_HZ * T)

def shot_D(c, T):
    t0 = TM["sD"]; gp = TM["gulp"]
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [hexc("#0e5f6e"), hexc("#14a3a8"), hexc("#0b4a5c")]))
    with blurred(c, 10):                                 # far layer: light shafts
        for i in range(5):
            x0 = 120 + i * 220 + 40 * math.sin(T * .7 + i)
            p = skia.Path(); p.moveTo(x0, 0); p.lineTo(x0 + 90, 0); p.lineTo(x0 - 60, H); p.lineTo(x0 - 160, H); p.close()
            c.drawPath(p, P(alpha(hexc("#bff8ff"), .08)))
    z = 1.0 + .05 * seg(T, t0, gp) + .05 * pulse(T, gp, .4)
    zin = 1 + 1.2 * (1 - ease_out(seg(T, t0, t0 + .3)))        # match cut: zoom in from the dipped head
    gulping = seg(T, gp - .15, gp + .1)
    pm = pump(T) if T < gp - .15 else lerp(pump(gp - .15), 1.0, gulping)
    cx, cy, s = 570, 900, .9
    with camera(c, z * zin, cx, cy, 0, *shake(T, gp, .35, 18)):
        # the head (upside down) on the left, skull + eye, so the bill reads as a bill
        hp = skia.Path.Circle(cx - 470 * s, cy + 60, 170)
        shaded(c, hp, hexc("#ff86b0"), rim=alpha(hexc("#fff3e8"), .8), rim_w=10, outline=hexc("#5a2a40"), ow=7)
        eye(c, cx - 430 * s, cy + 150, 34, T, look=(1, -.2), blink_seed=4, iris=hexc("#f0c020"))
        info = props.ep15_beak_cutaway(c, cx, cy, s, T, pump=pm, open_=.6)
        x0, y0, x1, y1 = info["gape"]
        # water particles: in at the open tip, out through the combs (top and bottom)
        r = rng(8)
        for i in range(36):
            ph = (T * .8 + r.random()) % 1; lane = r.random()
            if ph < .6:
                px = lerp(x1 + 120, x0 + 160 + 380 * lane, ph / .6); py = lerp(y0 + 20, y1 - 20, r.random())
            else:
                u = (ph - .6) / .4; px = x0 + 160 + 380 * lane; side = -1 if i % 2 else 1
                py = (y0 if side < 0 else y1) + side * (u * 160)
            c.drawCircle(px, py, 6 + 4 * r.random(), P(alpha(hexc("#d8fbff"), .75 * (1 - seg(ph, .85, 1)))))
        # out-arrows on 'out goes water'
        if TM["out6"] - .05 <= T < gp:
            for k_, (ax, side) in enumerate(((x0 + 260, -1), (x0 + 480, -1), (x0 + 370, 1))):
                yb = y0 if side < 0 else y1; a_ = pop(T, TM["out6"] - .05 + k_ * .07, .2)
                red_arrow(c, ax, yb + side * 20, ax, yb + side * 190, 1, 0, sw=14, color=alpha(WHITE, .9 * min(1, a_)))
        # shrimp and algae swim in and get trapped against the comb; GULP pushes them to the throat
        if T >= TM["in6"] - .1:
            for i in range(5):
                tin = TM["in6"] - .1 + i * .12
                u = ease_out(seg(T, tin, tin + .6)); g_ = ease_in(seg(T, gp - .1, gp + .25))
                tx = lerp(x1 + 200, x0 + 200 + 70 * i, u); tx = lerp(tx, x0 - 120, g_)
                ty = lerp(y0 + 30, y1 - 30, (i * .37) % 1) + 8 * math.sin(T * 5 + i)
                if g_ < .98:
                    if i % 2 == 0: chars.ep15_shrimp2(c, tx, ty, 120, T, rot=180, seed=i)
                    else: props.ep15_algae(c, tx, ty, 20, T, seed=i)
    props.gulpcam_frame(c, T)
    if TM["sieve"] - .08 <= T < TM["tongue"] + .1:
        red_ring(c, 470, 880, 150, T, TM["sieve"] - .08)
    if TM["tongue"] - .05 <= T < TM["out6"]:
        tx_, ty_ = info["tongue_tip"]
        red_arrow(c, tx_ + 120, ty_ + 260, tx_ + 20, ty_ + 50, T, TM["tongue"] - .05)
    props.sound_word(c, T, gp, "GULP!", W / 2, 1360, 250, color=YEL, t_out=TM["L7"] - .1, rot=-6)
    flash(c, T, gp, .16, peak=.45)

# ---------------------------------------------------------------- E: the secret ingredient: pigments, like carrots
def shot_E(c, T):
    t0 = TM["sE"]
    c.drawRect(skia.Rect.MakeWH(W, H), rad((540, 900), 1300, [hexc("#ffb59a"), hexc("#ff6f8f"), hexc("#7a2a5a")], [0, .55, 1]))
    with blurred(c, 12):
        for i in range(12):
            r = rng(i); x = (r.random() * W + T * 30) % W; y = r.random() * H
            c.drawCircle(x, y, 40 + 60 * r.random(), P(alpha(hexc("#ffd0b0"), .25)))
    dx = whip_in(T, t0, 700)
    zz = 1 + .05 * seg(T, t0, TM["L8"])
    with camera(c, zz, 540, 900, 0, dx, 0):
        gl = smooth(seg(T, TM["pigments"] - .2, TM["pigments"] + .3))
        sx, sy = 330, 820
        chars.ep15_shrimp2(c, sx, sy, 380, T, rot=0, seed=2, glow=gl)
        # pigment dots stream out of the shrimp and swirl up
        r = rng(21)
        if gl > 0:
            for i in range(40):
                ph = (T * .6 + r.random()) % 1; a = r.random() * 2 * math.pi
                px = sx + math.cos(a) * (60 + 380 * ph) * .8; py = sy + math.sin(a) * (40 + 300 * ph) - 200 * ph
                col = mixc(hexc("#ff9a3a"), hexc("#ff4f86"), r.random())
                c.drawCircle(px, py, (12 + 10 * r.random()) * gl * (1 - ph * .5), P(alpha(col, .9 * (1 - ph))))
                c.drawCircle(px, py, (16 + 8 * r.random()) * gl * (1 - ph * .5), P(alpha(col, .25 * (1 - ph)), blur=6))
        if T >= TM["carrots"] - .1:
            s_ = pop(T, TM["carrots"] - .1, .3)
            props.ep15_carrot(c, 820, 880, 1.0 * s_, T, rot=18)
            # '=' drawn as two bars (pigment in shrimp = pigment in carrots)
            for k in (-1, 1):
                rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(595, 870 + k * 32 - 13, 90 * s_, 26), 13, 13)
                c.drawRRect(rr, P(WHITE)); c.drawRRect(rr, P(hexc("#1d1424"), stroke=6))
    sparkles_around(c, T, 540, 880, 420, 420, n=6, seed=7, size=24)

# ---------------------------------------------------------------- F: feather by feather (time-lapse: years go by, the meter fills)
def pink_F(T):
    return ease_io(seg(T, TM["feather"] + .1, TM["years"] + .1))

def shot_F(c, T):
    t0 = TM["sF"]; k = pink_F(T)
    cyc = .5 - .5 * math.cos(2 * math.pi * 2 * seg(T, t0, TM["years"] + .1))     # two day/night-ish colour cycles = time passing
    pal = {kk: mixc(PAL_A[kk], PAL_C[kk], cyc) for kk in PAL_A}
    props.ep15_lagoon_bg(c, T, pal, horizon=920, blur=12, cam_x=T * 120)
    dx = whip_in(T, t0, 700)
    with camera(c, 1.0 + .05 * k, 520, 860, 0, dx, 0):
        chars.ep15_flamingo(c, 520, 800, 1.05, T, pink=k, base=chars.EP15_GREY, seed=7, look=(1, .2) if T < TM["years"] else (.3, .6),
                            wide=.4 * pulse(T, TM["years"], .5))
        props.ep15_water_fg(c, T, 1290, a=.65)
        # each feather that turns gets a sparkle
        r = rng(33)
        for i in range(18):
            th = r.random() * .9; tt = TM["feather"] + .1 + th * (TM["years"] - TM["feather"])
            props.ep15_sparkle(c, 520 + (r.random() - .5) * 330, 800 + (r.random() - .6) * 200, 30, T, t0=tt, rot=i * 20)
    props.ep15_meter(c, T=T, x=500, y=1420, w=620, val=k, a=smooth(seg(T, t0, t0 + .2)))
    if T >= TM["years"] - .05:
        text(c, "2-3 YEARS", W / 2, 1220, 150, fill=YEL, name="Bangers-Regular.ttf", scale=pop(T, TM["years"] - .05, .25), rot=-4)

# ---------------------------------------------------------------- G: plot twist: the parents fade into red crop milk
def parent_pink(T):
    if T < TM["fade"] - .1: return 1.0
    if T < TM["sH"]: return lerp(1.0, .45, ease_io(seg(T, TM["fade"] - .1, TM["sH"])))
    return lerp(.45, .1, ease_io(seg(T, TM["sH"], TM["white"] + .1)))

def shot_G(c, T):
    t0 = TM["sG"]; pk = parent_pink(T)
    props.ep15_lagoon_bg(c, T, PAL_D, horizon=1000, blur=12)
    dx = whip_in(T, t0, -700)
    feed = smooth(seg(T, TM["parents"], TM["L10"] + .2))
    shx, shy = shake(T, TM["twist"], .3, 14)
    with camera(c, 1.0 + .05 * seg(T, t0, TM["sH"]), 520, 980, 0, dx + shx, shy):
        props.ep15_nest(c, 300, 1360, .95, T)
        chars.ep15_chick(c, 300, 1140, 1.0, T, look=(.6, -.6), seed=1, beak_open=.5 * feed * (.5 + .5 * math.sin(T * 9)),
                         crop=.7 * seg(T, TM["red"], TM["sH"]))
        head = (lerp(80, 255, feed), lerp(-470, 250, feed), lerp(0, 95, feed))
        info = chars.ep15_flamingo(c, 740, 720, 1.0, T, pink=pk, base=chars.EP15_WHITE, head=head, facing=-1, seed=9,
                                   look=(1, .6), beak_open=.3 * feed, wide=.5 * pulse(T, TM["fade"], .6))
        bx, by = info["tip"]; TM["_tip"] = (bx, by)
        # pink drains from the parent's body into the bill, then drips as red milk into the chick's open beak
        if feed > .5:
            r = rng(41)
            for i in range(22):
                ph = (T * .7 + r.random()) % 1
                sx_, sy_ = 740 + (r.random() - .5) * 280, 720 + (r.random() - .5) * 150
                px = lerp(sx_, bx, ease_in(ph)); py = lerp(sy_, by, ease_in(ph)) - 120 * math.sin(math.pi * ph)
                c.drawCircle(px, py, 9 * (1 - .5 * ph), P(alpha(hexc("#ff5d8f"), .85 * (feed - .5) * 2)))
            if T >= TM["red"] - .15:
                for i in range(4):
                    ph = (T * 1.6 + i / 4) % 1
                    c.drawPath(skia.Path.Circle(bx, lerp(by, 1020, ph), 16), P(hexc("#e8394f")))
                    c.drawCircle(bx - 3, lerp(by, 1020, ph) - 4, 3, P(alpha(WHITE, .7)))
    if TM["milk"] - .08 <= T < TM["sH"]:
        z_ = 1.0 + .05 * seg(T, t0, TM["sH"]); bx, by = TM.get("_tip", (420, 960))
        rx, ry = 520 + (bx - 520) * z_, 980 + (by + 25 - 980) * z_
        red_ring(c, rx, ry, 95, T, TM["milk"] - .08)
        if T >= TM["milk"]:
            text(c, "CROP MILK", 330, 560, 96, fill=WHITE, scale=pop(T, TM["milk"], .22), rot=-4)
    props.ep15_meter(c, T=T, x=500, y=1440, w=620, val=pk, a=smooth(seg(T, TM["fade"] - .2, TM["fade"])))
    if T >= TM["twist"] - .08:
        a = 1 - seg(T, TM["parents"] + .6, TM["parents"] + .8)
        if a > 0: text(c, "PLOT TWIST!", 350, 560, 125, fill=YEL, name="Bangers-Regular.ttf", scale=pop(T, TM["twist"] - .08, .25), a=a, rot=-6)
    flash(c, T, TM["twist"] - .08, .14, peak=.4)

# ---------------------------------------------------------------- H: AFTER?! the parent is almost white (photo snap next to BEFORE)
def white_pic(c, r, T):
    pic_bg(c, r, PAL_E)
    chars.ep15_flamingo(c, r.centerX(), r.centerY() + r.height() * .02, r.width() / 1500, 1.0, pink=.1, base=chars.EP15_WHITE, wide=1, seed=9)

def shot_H(c, T):
    t0 = TM["sH"]; pk = parent_pink(T)
    props.ep15_lagoon_bg(c, T, PAL_E, horizon=1000, blur=12)
    with camera(c, 1.0 + .04 * seg(T, t0, TM["sI"]), 540, 1000, 0, 0, 0):
        chars.ep15_flamingo(c, 540, 1110, .8, T, pink=pk, base=chars.EP15_WHITE, seed=9, look=(.2, .8), wide=smooth(seg(T, TM["white"] - .1, TM["white"] + .1)))
        props.ep15_water_fg(c, T, 1480, a=.6)
    props.ep15_photo(c, 270, 470, 300, -8, T, draw_fn=lambda cc, rr: chick_pic(cc, rr, T), label="BEFORE", label_col=hexc("#7a7280"),
                     a=smooth(seg(T, t0, t0 + .15)))
    tw = TM["white"]
    if T >= tw - .05:
        k = ease_out(seg(T, tw - .05, tw + .25))
        props.ep15_photo(c, lerp(540, 790, k), lerp(900, 470, k), lerp(600, 300, k), lerp(0, 7, k), T, draw_fn=lambda cc, rr: white_pic(cc, rr, T),
                         label="AFTER?!", label_col=PINK, flash_k=1 - seg(T, tw, tw + .3))
    flash(c, T, tw - .05, .16, peak=.8)

# ---------------------------------------------------------------- I: they eat it back -> becomes shot A (loop)
def shot_I(c, T):
    t0 = TM["sI"]; END = TM["END"]
    hd = ease_io(seg(T, TM["eat"] - .2, TM["eat"] + .35))
    pk = lerp(.1, 1.0, ease_io(seg(T, TM["eat"] + .1, TM["after"] + .1)))
    cd = -420 * (1 - ease_out(seg(T, TM["worry"], TM["after"])))
    zk = 1 - ease_io(seg(T, t0, TM["loop"]))
    shot_A(c, T - END, pink=pk, head_down=hd, chick_dx=cd, zoom_k=zk)
    if pk < .99: sparkles_around(c, T, 700, 650, 260, 160, n=8, seed=12, size=30)
    props.ep15_meter(c, T=T, x=500, y=1440, w=620, val=pk, a=1 - seg(T, TM["after"] + .1, TM["loop"]))

SHEET_TIMES = None
def draw(c, T, ctx):
    END = TM["END"]
    if T >= TM["loop"]: shot_A(c, T - END); return
    if T < 0: shot_A(c, T); return
    if T < TM["sB"]: shot_A(c, T)
    elif T < TM["sC"]: shot_B(c, T)
    elif T < TM["sD"]: shot_C(c, T)
    elif T < TM["sE"]: shot_D(c, T)
    elif T < TM["sF"]: shot_E(c, T)
    elif T < TM["sG"]: shot_F(c, T)
    elif T < TM["sH"]: shot_G(c, T)
    elif T < TM["sI"]: shot_H(c, T)
    else: shot_I(c, T)
