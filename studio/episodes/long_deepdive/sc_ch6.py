"""Exhibit 6 (NEW), Burmese python: moonlit jungle -> swallowed whole, months between meals -> hard work: metabolism x40 ->
GULP-CAM: gut + heart +40% in 2 days -> shrink back -> lab twist: blood fats -> 3 fatty acids -> mouse hearts grow too -> back to the hall."""
from engine.lib import *
from engine import chars, props
from long_kit import *
import long_kit as K
MBLUR = []
LAB = dict(top=hexc("#0a1020"), mid=hexc("#16243e"), low=hexc("#05080f"))
XR = hexc("#1a0612")

def setup(TL): pass

def h_spine(x0, y0, L, amp, waves, T, n=48, speed=0.0, facing=1, ph=0.0):
    return [(x0 - facing * L * i / (n - 1), y0 + amp * min(1, i / (n - 1) * 3) * math.sin(2 * math.pi * (waves * i / (n - 1) - speed * T) + ph)) for i in range(n)]

def beat(T, bpm=60):
    ph = (T * bpm / 60) % 1
    return math.exp(-((ph - .1) / .06) ** 2) + .6 * math.exp(-((ph - .3) / .06) ** 2)

def heat_meter(c, x, y, T, k):
    """New prop: metabolism furnace meter, a tall rounded tube filling from cool blue to flame orange, with a flame on top."""
    h = 420; w = 90
    tube = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h, w, h), w / 2, w / 2)
    c.drawRRect(tube, P(alpha(hexc("#0a0a14"), .7)))
    c.save(); c.clipRRect(tube, True)
    fy = y - h * k
    c.drawRect(skia.Rect.MakeLTRB(x - w, fy, x + w, y), lin((0, y), (0, y - h), [hexc("#3a8aff"), hexc("#ffb03a"), hexc("#ff4a2a")]))
    c.restore()
    c.drawRRect(tube, P(skia.ColorWHITE, stroke=7))
    if k > .5:
        fl = blob(x, y - h - 40 - 10 * math.sin(T * 12), 40 * k, 70 * k, n=9, wob=.25, t=T * 4, seed=3)
        c.drawPath(fl, P(alpha(hexc("#ffb03a"), .9), blur=3)); c.drawPath(blob(x, y - h - 30, 20 * k, 36 * k, n=8, wob=.2, t=T * 5, seed=4), P(hexc("#fff0a0")))

def lab_bg(c, T):
    c.drawRect(skia.Rect.MakeWH(W, H), lin((0, 0), (0, H), [LAB["top"], LAB["mid"], LAB["low"]], [0, .55, 1]))
    with blurred(c, 10):
        for i in range(6): c.drawRect(skia.Rect.MakeXYWH(120 + i * 300, 120, 220, 520), P(alpha(hexc("#9ab8ff"), .05)))
        c.drawRect(skia.Rect.MakeXYWH(0, 640, W, 30), P(alpha(hexc("#9ab8ff"), .1)))
    c.drawRect(skia.Rect.MakeXYWH(0, 860, W, H - 860), lin((0, 860), (0, H), [hexc("#2a3450"), hexc("#0c1020")]))
    c.drawRect(skia.Rect.MakeXYWH(0, 852, W, 12), P(hexc("#7f8fb8")))

def draw(c, T, cc, t_next):
    if T < TM["Y3"] - .05:                                            # brand new: a python, swallowed whole, months without a meal
        t0 = cc["vo"]; k = seg(T, t0, TM["Y3"]); wh = wf("Y2", "whole"); mo = wf("Y2", "months")
        cam = 300 * k
        K.jungle_bg(c, T, cam_x=cam)
        bul = ease_out(seg(T, wh - .3, wh + .5))
        pts = h_spine(1600 - 200 * k, 760, 1400, 40, 1.3, T, speed=.15)
        chars.ep16_python(c, pts, 105, T, bulge_u=lerp(.15, .5, bul), bulge=.85 * bul, look=(1, .2), tongue=.6 * (math.sin(T * 6) > .4), seed=1)
        K.jungle_fg(c, T, cam_x=cam)
        K.tag(c, "NEW!", 360, 200, 90, T, wf("Y1", "new"), col=YEL, t_out=TM["Y2"])
        red_ring(c, pts[24][0], pts[24][1], 190, T, wh)
        if T > mo - .3: props.ep16_calendar(c, 1600, 320, .9, T, flip=(T - mo) * 1.5 % 1 if T > mo else 0, n0=1 + int(max(0, T - mo) * 1.5), a=seg(T, mo - .3, mo))
    elif T < TM["Y5"] - .05:                                          # hard work: metabolism x40
        t0 = TM["Y3"]; up = wf("Y4", "shoots"); fo = wf("Y4", "forty")
        K.jungle_bg(c, T, pal=dict(top=hexc("#1a0c04"), mid=hexc("#4a2408"), low=hexc("#0a0402"), moon=hexc("#ffd0a0"), leaf=hexc("#3a1e08"), floor=hexc("#20140a")))
        heat = seg(T, up - .2, fo + .3)
        pts = h_spine(1300, 760, 1150, 18, 1.0, T, speed=.02)
        chars.ep16_python(c, pts, 110, T, bulge_u=.5, bulge=.85, look=(1, .2), squint=.7, seed=1)
        for i in range(8):   # heat shimmer rising off the meal
            r_ = rng(i); u = (T * .4 + r_.random()) % 1; x = 600 + r_.random() * 400
            c.drawCircle(x + 20 * math.sin(T * 3 + i), 820 - 400 * u, 18 * (1 - u) + 4, P(alpha(hexc("#ffb060"), .3 * heat * (1 - u)), blur=8))
        heat_meter(c, 1560, 640, T, .1 + .9 * ease_out(heat))
        K.label(c, "40x", 1560, 180, 150, T, fo, col=YEL)
        flash(c, T, fo, .12, peak=.3)
    elif T < TM["Y7"] - .05:                                          # GULP-CAM: gut grows, heart +40% in 2 days, then everything shrinks back
        t0 = TM["Y5"]; ht = wf("Y5", "heart"); fo = wf("Y5", "forty"); sh = TM["Y6"]; back_ = wf("Y6", "shrinks")
        grow = ease_out(seg(T, ht - .2, fo + .4)) * (1 - ease_io(seg(T, back_ - .3, back_ + .9)))
        gut = 1 + .6 * ease_out(seg(T, t0, ht)) * (1 - ease_io(seg(T, back_ - .3, back_ + .9)))
        meal = 1 - seg(T, sh, back_)
        props.xray_bg(c, T, XR)
        pts = h_spine(1680, 540, 1500, 22, 1.0, T, speed=.02)
        chars.ep16_python(c, pts, 120, T, bulge_u=.55, bulge=.8 * meal, xray=1.0, xwin=(.08, .9), heart=1 + .4 * grow, beat=beat(T), heart_glow=grow,
                          gut=gut, gut_glow=seg(T, t0, ht), meal=meal, look=(1, .2), seed=1)
        props.gulpcam_frame(c, T)
        hx = pts[int(.22 * (len(pts) - 1))]
        red_ring(c, hx[0], hx[1], 130, T, ht)
        K.label(c, "+40%", hx[0], 230, 160, T, fo, col=YEL, t_out=back_)
        if T > wf("Y5", "two") - .2: K.tag(c, "2 DAYS", 1500, 860, 80, T, wf("Y5", "two"), t_out=back_)
        K.tag(c, "GUT", 900, 860, 70, T, wf("Y5", "gut"), col=hexc("#ff9fb0"), t_out=back_)
    elif T < TM["Y9"] - .05:                                          # the answer is in the blood: fats, three fatty acids
        t0 = TM["Y7"]; bl = wf("Y7", "blood"); fa = wf("Y8", "fats"); th = wf("Y8", "three"); gr = wf("Y8", "grow")
        lab_bg(c, T)
        fat = seg(T, fa - .2, fa + .8)
        K.vial(c, 640, 820, 1.4, T, fill=.8, fat=fat, glow=fat, seed=2)
        K.label(c, "?", 640, 200, 180, T, t0 + .1, col=YEL, t_out=bl)
        red_ring(c, 640, 600, 220, T, bl)
        if T > th - .2:   # three golden droplets fly to a heart, which grows
            hk = ease_out(seg(T, gr - .2, gr + .6))
            chars.ep16_heart(c, 1450, 520, 140 * (1 + .4 * hk), T, beat=beat(T, 70), glow=.4 + .6 * hk, mood=.5 + .5 * hk, flex=hk)
            for i in range(3):
                u = ease_io(seg(T, th + i * .2, th + .8 + i * .2)); x = lerp(700, 1350, u); y = lerp(500, 520 + (i - 1) * 60, u) - 160 * math.sin(math.pi * u)
                if u < 1: c.drawCircle(x, y, 26, P(hexc("#ffd86a"))); c.drawCircle(x, y, 26, P(INK, stroke=5))
            K.label(c, "3", 1000, 260, 150, T, th, col=YEL)
    else:                                                             # mice too -> a snake's dinner teaching us about hearts
        t0 = TM["Y9"]; mi = wf("Y9", "mice"); gr = wf("Y9", "grew"); te = TM["Y10"]
        if T < te - .05:
            lab_bg(c, T)
            hk = ease_out(seg(T, gr - .2, gr + .6))
            chars.long_mouse(c, 900, 900, 1.9, T, look=(.3, -.4), heart=seg(T, mi - .2, mi + .3), heart_k=.35 * hk, seed=3)
            K.vial(c, 1500, 880, .9, T, fill=.6, fat=1.0, seed=4)
            red_arrow(c, 860, 360, 940, 640, T, gr)
        else:   # back to the hall: the python's case glows, its heart beating
            k = ease_io(seg(T, te - .05, te + 1.2)); cx, cy = K.case_pos(5)
            with camera(c, lerp(4.2, 1.6, k), lerp(cx, W / 2 + 300, k), lerp(cy, H / 2 - 40, k)):
                K.hall_bg(c, T, blur=8, cases=6, case_draw=lambda cc_, i: K.mini(K.EXHIBITS[i])(cc_, T))
            props.sound_word(c, T, wf("Y10", "hearts"), "GULP!", 1500, 220, 150, color=YEL, t_out=t_next - .2)
