"""EP16 Python heart: myth trial staged as a retro arcade game (TRUE / FALSE verdict). Shots are pure functions of T synced to word times.
Owner rule (8 Dec): NO narration captions. Only sparse labels / numbers / sound words (pixel arcade font drawn as squares)."""
from engine.lib import *
from engine import chars, props
import re

CAPTIONS = False
MBLUR = []
GRAIN = 0.045
VIGNETTE_STRENGTH = 0.58

NEON = props.EP16_NEON; GOLD = props.EP16_GOLD; RED = props.EP16_RED
# a new palette per scene (arcade neon green + jungle black + heart red)
PAL_A = dict(top=hexc("#020a06"), mid=hexc("#062a1a"), low=hexc("#010403"), far=hexc("#0b3a24"), near=hexc("#06200f"), floor=hexc("#03140c"), grid=NEON, star=hexc("#9affc8"))
PAL_B = dict(top=hexc("#05030e"), mid=hexc("#1a0a3a"), low=hexc("#020106"), far=hexc("#2a1050"), near=hexc("#160830"), floor=hexc("#0a0418"), grid=hexc("#c86bff"), star=hexc("#e0c0ff"))
PAL_D = dict(top=hexc("#0a0502"), mid=hexc("#3a1a06"), low=hexc("#040201"), far=hexc("#4a2408"), near=hexc("#2a1204"), floor=hexc("#140802"), grid=hexc("#ffb03a"), star=hexc("#ffe0a0"))
PAL_H = dict(top=hexc("#01040c"), mid=hexc("#0a1838"), low=hexc("#010208"), far=hexc("#10264a"), near=hexc("#08142c"), floor=hexc("#030818"), grid=hexc("#3ac8ff"), star=hexc("#c0e8ff"))
XR_A = hexc("#021a12"); XR_F = hexc("#2a0410"); XR_G = hexc("#12061e")

TM = {}

def setup(ctx):
    TL = ctx["TL"]; L = TL["lines"]; Wd = TL["words"]
    def wf(lid, pat, k=0):
        hits = [w["s"] for w in Wd if w["line"] == lid and re.search(pat, w["w"], re.I)]
        return hits[k] if len(hits) > k else L[lid]["s"]
    END = TL["end"]
    TM.update(END=END, **{k: v["s"] for k, v in L.items()}, **{k + "e": v["e"] for k, v in L.items()})
    TM["tf"] = wf("L1", "true"); TM["false"] = wf("L1", "false")
    TM["player"] = wf("L2", "player"); TM["python"] = wf("L2", "python"); TM["mission"] = wf("L2", "mission"); TM["meal"] = wf("L2", "meal")
    TM["chew"] = wf("L3", "chewing"); TM["down"] = wf("L3", "down"); TM["whole"] = wf("L3", "whole")
    TM["level"] = wf("L4", "level"); TM["power4"] = wf("L4", "power")
    TM["blasts"] = wf("L5", "blasts"); TM["forty5"] = wf("L5", "forty"); TM["normal"] = wf("L5", "normal")
    TM["pu1"] = wf("L6", "power"); TM["gut"] = wf("L6", "gut"); TM["bigger"] = wf("L6", "bigger")
    TM["pu2"] = wf("L7", "power"); TM["heart7"] = wf("L7", "heart"); TM["forty7"] = wf("L7", "forty"); TM["days"] = wf("L7", "days")
    TM["two7"] = wf("L7", r"^two", 1) if len([w for w in Wd if w["line"] == "L7" and re.search(r"^two", w["w"], re.I)]) > 1 else wf("L7", "days") - .25
    TM["wait"] = wf("L8", "wait"); TM["last"] = wf("L8", "last")
    TM["digested"] = wf("L9", "digested"); TM["shrinks"] = wf("L9", "shrinks")
    TM["months"] = wf("L10", "months"); TM["meal10"] = wf("L10", "meal")
    TM["next"] = wf("L11", "next"); TM["gulp"] = wf("L11", "gulp"); TM["verdict"] = wf("L11", "verdict"); TM["true"] = wf("L11", "true")
    TM["unlocked"] = wf("L12", "unlocked")
    TM["loop"] = TM["L12"] - 0.1          # closing shot IS shot A at negative time -> seamless loop
    g = TM["gulp"]
    MBLUR[:] = [(g - .22, g + .08, 4), (TM["down"] - .05, TM["down"] + .3, 3)]

def beat_at(T, bpm=96, ph=.6):
    """Heart squeeze pulse 0..1 (sharp systole)."""
    return max(0.0, math.sin(2 * math.pi * bpm / 60 * T + ph)) ** 3

def s_spine(T, y0=700, step=300, amp=320, s0=-.5, s1=2.6, n=64, sway=1.0, cx=540):
    """Serpentine spine (head first). Head at the top facing left; gentle travelling sway."""
    pts = []
    for i in range(n):
        s = s0 + (s1 - s0) * i / (n - 1)
        a = amp * (1 + .03 * sway * math.sin(T * 2.1 + s * 2))
        pts.append((cx + a * math.cos(math.pi * s + .06 * sway * math.sin(T * 1.7)), y0 + (s - s0) * step))
    return pts

def h_spine(x0, y0, L, amp, waves, T, n=48, speed=0.0, facing=1, ph=0.0):
    """Horizontal slither spine; head at x0 (facing +x if facing=1), body trailing behind."""
    pts = []
    for i in range(n):
        u = i / (n - 1)
        pts.append((x0 - facing * L * u, y0 + amp * min(1, u * 3) * math.sin(2 * math.pi * (waves * u - speed * T) + ph)))
    return pts

def hook(c, T, t0=-0.3):
    a = 1 - seg(T, 2.0, 2.3)
    props.ep16_pixel_text(c, "+40%?!", W / 2, 330, 22, col=GOLD, scale=pop(T, t0, .3) if T < t0 + .3 else 1.0, a=a)

def xr_backdrop(c, T, col, grid=NEON):
    c.drawRect(skia.Rect.MakeWH(W, H), rad((W / 2, 950), 1300, [shade(col, .25), col, hexc("#000000")], [0, .6, 1]))
    props.scanlines(c, a=.07, off=int(T * 60) % 8)
    r = rng(5)
    for i in range(26):   # floating pixel motes (fg particles)
        x = (r.uniform(0, W) + T * r.uniform(-30, 30)) % W; y = (r.uniform(0, H) - T * r.uniform(20, 70)) % H
        c.drawRect(skia.Rect.MakeXYWH(int(x / 6) * 6, int(y / 6) * 6, 8, 8), P(alpha(grid, .25 + .2 * math.sin(T * 3 + i))))

# ---------------------------------------------------------------- A: cold open (X-ray python, heart pumping bigger); also the loop shot for T<0
def shot_A(c, T):
    pre = TM["loop"] - TM["END"]
    grow = smooth(seg(T, pre, 1.6))                          # heart power-up across the seam: 1.0 -> 1.4
    heart = 1.0 + .4 * grow + .03 * math.sin(T * 3)
    xr = 1.0 if T >= pre + .35 else smooth(seg(T, pre, pre + .35))
    z = 1.16 + .05 * smooth(seg(T, pre, 2.5)) + .02 * beat_at(T)
    xr_backdrop(c, T, XR_A)
    with camera(c, z, 600, 980, 0, 0, 20):
        chars.ep16_python(c, s_spine(T), 108, T, bulge_u=.64, bulge=.6, xray=xr, heart=heart * 1.35, beat=beat_at(T),
                          heart_glow=.4 + .6 * grow, gut=1.0 + .25 * grow, meal=.8, look=(-.5, .4), seed=1)
    if T < 0 and T + TM["END"] >= TM["true"] - .05:   # the verdict stamp carries over the cut, then lifts away before the seam
        tt = T + TM["END"]; a = 1 - smooth(seg(T, -.75, -.4))
        with layer_alpha(c, a):
            c.save(); c.translate(0, -120 * smooth(seg(T, -.75, -.4)))
            props.ep16_stamp(c, W / 2, 620, tt, TM["true"] - .05, word="TRUE!", size=1.15)
            props.ep16_pixel_text(c, "+40%", W / 2, 860, 14, col=GOLD, scale=pop(tt, TM["true"] + .25, .25))
            c.restore()
    if T >= -0.3: hook(c, T)
    if T >= TM["tf"] - .1 and T >= 0:
        k = ease_out(seg(T, TM["tf"] - .1, TM["tf"] + .25)); out = smooth(seg(T, TM["L2"] - .2, TM["L2"]))
        with layer_alpha(c, 1 - out):
            c.save(); c.translate(0, 220 * (1 - k)); props.ep16_tf_buttons(c, 1310, T, x0=290, x1=770); c.restore()

# ---------------------------------------------------------------- B: PLAYER 1 start screen, python slithers in, the meal appears
def shot_B(c, T):
    t0 = TM["L2"]; k = seg(T, t0, TM["L3"])
    props.ep16_arcade_bg(c, T, PAL_A, blur=11, cam_x=300 * k, horizon=1060)
    coin_t = t0 - .05
    if T < TM["player"] + .3:   # coin drops into view and spins (coin chime)
        u = ease_in(seg(T, coin_t, TM["player"] + .2))
        props.ep16_coin(c, 540, lerp(180, 700, u), 70, T, spin=T * 14, a=1 - seg(T, TM["player"] + .1, TM["player"] + .3))
    props.ep16_pixel_text(c, "PLAYER 1", W / 2, 400, 16, col=GOLD, scale=pop(T, TM["player"], .25), a=.85 + .15 * ((T * 4) % 1 < .6))
    z = lerp(1.35, 1.5, smooth(k))
    hx = lerp(-80, 520, ease_out(seg(T, t0, TM["python"] + .4)))
    with camera(c, z, 640, 1170, 0, 0, 60):
        chars.ep16_python(c, h_spine(hx, 1230, 980, 55, 1.3, T, speed=.9), 92, T, look=(1, -.2), tongue=.6 * (math.sin(T * 6) > .3), seed=1)
        if T >= TM["mission"] - .2:
            ra = smooth(seg(T, TM["mission"] - .2, TM["mission"] + .15))
            c.save(); c.translate(930, 0); c.scale(-1, 1); c.translate(-930, 0)
            chars.ep16_rat(c, 930, 1180 - 30 * abs(math.sin(T * 7)) * (T < TM["meal"]), .78, T, look=(1, 0), a=ra, seed=3)
            c.restore()
    if T >= TM["meal"] - .1:    # target brackets on the meal (pixel corners, language-neutral)
        u = ease_out(seg(T, TM["meal"] - .1, TM["meal"] + .2)); rr = lerp(260, 170, u)
        cx, cy = W / 2 + (930 - 640) * z, H / 2 + 60 + (1180 - 1170) * z
        for sx_, sy_ in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            x_, y_ = cx + sx_ * rr, cy + sy_ * rr * .75
            c.drawLine(x_, y_, x_ - sx_ * 60, y_, P(alpha(RED, u), stroke=12, cap=skia.Paint.kSquare_Cap))
            c.drawLine(x_, y_, x_, y_ - sy_ * 60, P(alpha(RED, u), stroke=12, cap=skia.Paint.kSquare_Cap))
    dust(c, T, n=24, a=.25, color=NEON)

# ---------------------------------------------------------------- C: the swallow (no chewing), lump slides down
def shot_C(c, T):
    t0 = TM["L3"]; t1 = TM["L4"]
    props.ep16_arcade_bg(c, T, PAL_B, blur=13, horizon=1250)
    sw = smooth(seg(T, t0 - .05, TM["down"] + .25))           # rat slides into the mouth
    lump = ease_io(seg(T, TM["down"], t1 + .1))                 # lump travels down the body
    z = lerp(1.45, 1.0, ease_io(seg(T, TM["down"] - .1, t1 - .1)))
    sh = shake(T, TM["down"] + .05, .3, 14, seed=4)
    with camera(c, z, 520, 1000, 0, *sh):
        hx = 470
        spine = [(hx - 1500 * i / 47, 1000 + 70 * math.sin(i / 47 * 2 * math.pi * 1.1 + T * .8) * min(1, i / 8)) for i in range(48)]
        if sw < .98:
            rx = lerp(820, 560, sw)
            c.save(); c.translate(rx, 0); c.scale(-1, 1); c.translate(-rx, 0)
            chars.ep16_rat(c, rx, 1000, .9 * (1 - .25 * sw), T, look=(-1, 0), seed=3, tail=1)
            c.restore()
        chars.ep16_python(c, spine, 120, T, bulge_u=lerp(.06, .55, lump), bulge=.75 * smooth(seg(T, TM["down"] - .1, TM["down"] + .2)),
                          jaw=1.0 - smooth(seg(T, TM["down"] + .1, TM["down"] + .4)), look=(1, .2), squint=.25 * sw, seed=1)
    props.tooth_no(c, 800, 520, 1.3, T, TM["chew"] - .05) if T < TM["down"] + .2 else None
    speed_lines(c, T, 540, 1000, n=22, a=.35 * pulse(T, TM["down"], .45), color=hexc("#e0c0ff")) if T > TM["down"] else None

# ---------------------------------------------------------------- D: LEVEL 2: digesting = serious power, metabolism meter to x40
def shot_D(c, T):
    t0 = TM["L4"]; k = seg(T, t0, TM["L6"])
    props.ep16_arcade_bg(c, T, PAL_D, blur=12, cam_x=-120 * k, horizon=1150)
    m = .08 + .22 * smooth(seg(T, TM["power4"] - .2, TM["L5"])) + .7 * back(seg(T, TM["blasts"], TM["forty5"] + .1), 1.6)
    m = clamp(m + .02 * math.sin(T * 30) * (T > TM["blasts"]))
    hit = TM["forty5"]; sh = shake(T, hit, .35, 18, seed=6)
    z = lerp(1.0, 1.08, smooth(k))
    with camera(c, z, 520, 1100, 0, *sh):
        heat = clamp(m)
        for i in range(5):   # heat shimmer rising off the body
            yy = 1120 - ((T * 220 + i * 90) % 450); xx = 120 + i * 120
            c.drawPath(smooth_path([(xx, yy + 60), (xx + 18, yy + 30), (xx - 12, yy), (xx + 10, yy - 30)], closed=False),
                       P(alpha(hexc("#ffb03a"), .35 * heat), stroke=8, blur=2))
        chars.ep16_python(c, h_spine(600, 1320, 900, 55, 1.0, T, facing=1, speed=.12), 120, T, bulge_u=.5, bulge=.75,
                          look=(.6, -.6), squint=.15, seed=1)
        c.drawCircle(370, 1320, 120 * (1 + .1 * math.sin(T * 9)), P(alpha(hexc("#ff8a2a"), .35 * heat), blur=40))   # belly furnace glow
    props.ep16_pixel_text(c, "LEVEL 2", 380, 330, 15, col=hexc("#ffb03a"), scale=pop(T, TM["level"] - .05, .25, out_t=TM["blasts"] - .25))
    props.ep16_meter(c, 820, 1010, 470, m, T, a=ease_out(seg(T, t0 + .1, t0 + .4)))
    if T >= TM["forty5"] - .05:
        props.ep16_pixel_text(c, "x40", 360, 760, 26, col=RED, scale=pop(T, TM["forty5"] - .05, .28), rot=-5)
    flash(c, T, hit, .14, peak=.35)

# ---------------------------------------------------------------- E: POWER-UP 1: the gut grows (X-ray)
def shot_E(c, T):
    t0 = TM["L6"]
    xr_backdrop(c, T, hexc("#1a1004"), grid=GOLD)
    g = smooth(seg(T, TM["gut"] - .1, TM["bigger"] + .3))
    z = 1.1 + .06 * seg(T, t0, TM["L7"])
    sh = shake(T, TM["pu1"], .25, 10, seed=8)
    with camera(c, z, 560, 1000, 0, *sh):
        chars.ep16_python(c, s_spine(T, y0=660), 108, T, bulge_u=.64, bulge=.55 - .1 * g, xray=1.0, heart=1.35, beat=beat_at(T),
                          gut=1.0 + .75 * g + .05 * math.sin(T * 8) * g, gut_glow=g, meal=.8 - .3 * g, look=(-.5, .2), seed=1)
    props.ep16_pixel_text(c, "POWER-UP!", W / 2, 380, 14, col=GOLD, scale=pop(T, TM["pu1"] - .05, .25), a=.8 + .2 * ((T * 6) % 1 < .5))
    if T >= TM["gut"] - .05:   # label + pixel up-arrow by the gut
        s_ = pop(T, TM["gut"] - .05, .25)
        props.ep16_pixel_text(c, "GUT", 300, 1440, 14, col=hexc("#ffb060"), scale=s_)
        c.save(); c.translate(470, 1440 - 30 * math.sin(T * 8)); c.scale(s_, s_)
        ar = skia.Path(); ar.moveTo(0, -60); ar.lineTo(45, 0); ar.lineTo(18, 0); ar.lineTo(18, 50); ar.lineTo(-18, 50); ar.lineTo(-18, 0); ar.lineTo(-45, 0); ar.close()
        c.drawPath(ar, P(props.EP16_INK, stroke=14)); c.drawPath(ar, P(hexc("#ffb060"))); c.restore()
    props.ep16_tf_buttons(c, 0, T, a=0)

# ---------------------------------------------------------------- F: POWER-UP 2: the heart hero grows 40% in 2 days
HX, HY = 540, 960
def heart_r(T):
    g = smooth(seg(T, TM["heart7"] - .1, TM["forty7"] + .25))
    return 210 * (1 + .4 * g), g

def ribs_inside(c, T, col):
    for i in range(7):   # ribs arching behind (inside the snake)
        x = -200 + i * 240 + 40 * math.sin(T * .7)
        c.drawPath(smooth_path([(x, 140), (x + 120, 520), (x + 90, 1100), (x - 20, 1700)], closed=False), P(alpha(col, .22), stroke=34, blur=4))

def shot_F(c, T):
    t0 = TM["L7"]
    xr_backdrop(c, T, XR_F, grid=RED)
    ribs_inside(c, T, hexc("#ffb0c0"))
    r, g = heart_r(T)
    sh = shake(T, TM["forty7"], .3, 14, seed=9)
    z = 1.0 + .06 * seg(T, t0, TM["L8"])
    with camera(c, z, HX, HY, 0, *sh):
        chars.ep16_heart(c, HX, HY, r, T, beat=beat_at(T, 110), glow=.5 + .5 * g, face=True, look=(0, -.2), mood=.6 + .4 * g, flex=g)
    props.ep16_pixel_text(c, "POWER-UP!", W / 2, 300, 12, col=GOLD, scale=pop(T, TM["pu2"] - .05, .22, out_t=TM["forty7"] - .2))
    if T >= TM["heart7"] - .2:
        red_ring(c, HX, HY + 10, r * 1.18 * z, T, TM["heart7"] - .2, sw=14)
        red_arrow(c, 170, 470, HX - r * .95, HY - r * .75, T, TM["heart7"] - .1)
    if T >= TM["forty7"] - .05:
        props.ep16_pixel_text(c, "+40%", 700, 420, 22, col=GOLD, scale=pop(T, TM["forty7"] - .05, .28), rot=-5)
    if T >= TM["two7"] - .15:   # day counter DAY 1 -> DAY 2
        d = "DAY 2" if T >= TM["days"] - .05 else "DAY 1"
        props.ep16_pixel_text(c, d, W / 2, 1420, 14, col=NEON, scale=pop(T, TM["two7"] - .15, .2) * (1 + .12 * pulse(T, TM["days"] - .05, .25)))
    flash(c, T, TM["forty7"], .12, color=hexc("#ffd0d8"), peak=.35)

# ---------------------------------------------------------------- G: twist: power-ups don't last (glitch, heart deflates) -> everything shrinks
def shot_G(c, T):
    t0 = TM["L8"]
    gl = pulse(T, TM["wait"] - .05, .45) + .5 * pulse(T, TM["last"], .5)
    pal = mixc(XR_F, XR_G, smooth(seg(T, t0, TM["wait"] + .2)))
    xr_backdrop(c, T, pal, grid=hexc("#a070ff"))
    ribs_inside(c, T, hexc("#c0a0ff"))
    d = smooth(seg(T, TM["last"] - .1, TM["L9"] + .1))
    r = 210 * (1.4 - .28 * d)
    dx = 30 * gl * math.sin(T * 60)
    with camera(c, 1.04, HX, HY, 0, dx, 0):
        chars.ep16_heart(c, HX, HY, r, T, beat=beat_at(T, 80) * .6, glow=.5 * (1 - d), face=True, look=(-.4, .3) if T > TM["wait"] else (0, -.2),
                         mood=.6 - .9 * smooth(seg(T, TM["wait"], TM["wait"] + .3)), flex=(1 - smooth(seg(T, t0, TM["wait"]))))
    props.ep16_glitch(c, T, gl)
    if T >= TM["last"] - .1:
        props.ep16_pixel_text(c, "POWER DOWN", W / 2, 400, 12, col=hexc("#a070ff"), scale=pop(T, TM["last"] - .1, .22), a=.75 + .25 * ((T * 8) % 1 < .5))

def shot_G2(c, T):
    t0 = TM["L9"]
    xr_backdrop(c, T, XR_G, grid=hexc("#a070ff"))
    s_ = smooth(seg(T, TM["digested"], TM["shrinks"] + .45))
    sq = 1 - .06 * pulse(T, TM["shrinks"], .35)
    with camera(c, 1.08 * sq, 560, 1000, 0, 0, 0):
        chars.ep16_python(c, s_spine(T, y0=660), 108, T, bulge_u=.64, bulge=.35 * (1 - s_), xray=1.0, heart=1.35 * (1.4 - .4 * s_), beat=beat_at(T, 80),
                          heart_glow=.3 * (1 - s_), gut=1.75 - .75 * s_, gut_glow=.3 * (1 - s_), meal=.4 * (1 - s_), look=(-.3, .5), squint=.3 * s_, seed=1)
    if T >= TM["shrinks"] - .05:  # shrink arrows (pixel, pointing inwards)
        a = pop(T, TM["shrinks"] - .05, .25, out_t=TM["L10"] - .25)
        for x0, sgn in ((150, 1), (930, -1)):
            c.save(); c.translate(x0 + sgn * 20 * math.sin(T * 10), 1000); c.scale(a * sgn, a)
            ar = skia.Path(); ar.moveTo(50, 0); ar.lineTo(0, -45); ar.lineTo(0, -18); ar.lineTo(-50, -18); ar.lineTo(-50, 18); ar.lineTo(0, 18); ar.lineTo(0, 45); ar.close()
            c.drawPath(ar, P(props.EP16_INK, stroke=14)); c.drawPath(ar, P(hexc("#a070ff"))); c.restore()

# ---------------------------------------------------------------- H: months without a meal (sleepy coil, calendar flips)
def shot_H(c, T):
    t0, t1 = TM["L10"], TM["L11"]
    k = seg(T, t0, t1)
    props.ep16_arcade_bg(c, T, PAL_H, blur=12, horizon=1200)
    with camera(c, 1.05, 540, 1100, 0, 0, 0):
        chars.ep16_python(c, h_spine(700, 1230, 900, 45, 1.2, T, facing=1, speed=.05), 98, T, look=(0, .5), squint=.85, seed=1)
    for i in range(3):   # Zz (pixel)
        u = ((T - t0) * .8 + i / 3) % 1
        props.ep16_pixel_text(c, "Z", 760 + 60 * u + 20 * i, 1010 - 260 * u, 6 + 4 * u, col=hexc("#c0e8ff"), a=math.sin(math.pi * u), glow=False)
    fl = (T - TM["months"] + .3) * 2.6
    n0 = int(clamp(fl, 0, 2)) + 1
    props.ep16_calendar(c, 540, 600, .8, T, flip=clamp(fl - int(clamp(fl, 0, 2))) if fl < 2 else 0, n0=n0 if fl < 2 else 3,
                        a=ease_out(seg(T, t0 - .05, t0 + .25)))
    if T >= TM["months"]:
        props.ep16_pixel_text(c, "MONTHS", W / 2, 910, 11, col=GOLD, scale=pop(T, TM["months"], .22))

# ---------------------------------------------------------------- I: the next meal: GULP! -> TRUE stamp
def shot_I(c, T):
    t0, g = TM["L11"], TM["gulp"]
    props.ep16_arcade_bg(c, T, PAL_A, blur=11, horizon=1200)
    lunge = ease_in(seg(T, g - .25, g)); back_ = ease_out(seg(T, g + .05, g + .5))
    sh = shake(T, g, .35, 20, seed=11)
    z = lerp(1.0, 1.1, smooth(seg(T, t0, g))) - .05 * back_
    with camera(c, z, 540, 1150, 0, *sh):
        hx = 380 + 260 * lunge - 120 * back_
        ra = 1 - seg(T, g - .02, g + .02)
        if ra > 0:   # the next meal wanders in from the right
            rx = lerp(1250, 860, ease_out(seg(T, t0, TM["next"] + .6)))
            c.save(); c.translate(rx, 0); c.scale(-1, 1); c.translate(-rx, 0)
            chars.ep16_rat(c, rx, 1180 - 25 * abs(math.sin(T * 8)), .72, T, look=(-1, 0), seed=4, a=ra)
            c.restore()
        bul = smooth(seg(T, g, g + .3))
        chars.ep16_python(c, h_spine(hx, 1230, 980, 50 * (1 - lunge), 1.2, T, facing=1, speed=.3), 96, T, bulge_u=lerp(.08, .3, back_), bulge=.7 * bul,
                          jaw=.9 * lunge * (1 - smooth(seg(T, g, g + .12))), look=(1, 0), squint=0, seed=1)
    props.sound_word(c, T, g, "GULP!", W / 2, 520, 230, color=GOLD, t_out=TM["true"] - .25, rot=-6)
    flash(c, T, g, .14, peak=.35)
    props.ep16_tf_buttons(c, 1420, T, a=ease_out(seg(T, TM["verdict"] - .3, TM["verdict"])) , press="T", t_press=TM["true"] - .05, x0=290, x1=770, labels=False)
    if T >= TM["true"] - .05:
        props.ep16_stamp(c, W / 2, 620, T, TM["true"] - .05, word="TRUE!", size=1.15)
        props.ep16_pixel_text(c, "+40%", W / 2, 860, 14, col=GOLD, scale=pop(T, TM["true"] + .25, .25))
    flash(c, T, TM["true"] + .13, .12, color=hexc("#c8ffd8"), peak=.3)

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
    elif T < TM["L8"]: shot_F(c, T)
    elif T < TM["L9"]: shot_G(c, T)
    elif T < TM["L10"]: shot_G2(c, T)
    elif T < TM["L11"]: shot_H(c, T)
    else: shot_I(c, T)
