"""Exhibit 5, black swallower (new 16:9 staging; EP14 helpers re-framed): back into the case from the cold open -> ruler + depth ->
jaws swing wide -> teeth fold -> GULP-CAM jaw-walk + balloon belly -> 2x length / 10x weight -> twist: gas floats it up -> 2007 case file."""
from engine.lib import *
from engine import chars, props
from long_kit import *
import long_kit as K
import sc_ch0
MBLUR = []
ABY = dict(top=hexc("#040716"), mid=hexc("#081032"), low=hexc("#020208"), glow=hexc("#5ff6ff"), glow2=hexc("#9a6bff"), ridge=hexc("#070a22"))
VIOL = dict(top=hexc("#0a0626"), mid=hexc("#1a0f4a"), low=hexc("#05030f"), glow=hexc("#b38cff"), glow2=hexc("#5ff6ff"), ridge=hexc("#0e0830"))
SURF = dict(top=hexc("#0a3a5a"), mid=hexc("#06304a"), low=hexc("#020a14"), glow=hexc("#9ae8ff"), glow2=hexc("#5f9bff"), ridge=hexc("#031522"))
CYAN = hexc("#5ff6ff")

def setup(TL): pass

def bites():
    return [wf("W5", "walks"), wf("W5", "meal"), wf("W5", "side"), wf("W5", "other"), TM["W6"], wf("W6", "inside") - .2]

def prey_k(T):
    k = .12
    for tb in bites(): k += .146 * ease_out(seg(T, tb - .05, tb + .3))
    return min(k, 1.0)

def draw(c, T, cc, t_next):
    E14 = K.legacy("ep014_swallower")
    if T < TM["W2"] - .05:                                           # callback: back into case 5
        t0 = cc["vo"]; k = ease_io(seg(T, t0, TM["W2"] - .1))
        cx, cy = K.case_pos(4)
        f = ease_out(seg(T, t0, TM["W2"] - .9))
        with camera(c, lerp(1.4, 6.6, k), lerp(W / 2, cx, f), lerp(H / 2, cy + 17, f)):
            K.hall_bg(c, T, blur=8, cases=6, case_draw=lambda cc_, i: sc_ch0.abyss_case(cc_, T) if i == 4 else K.mini(K.EXHIBITS[i])(cc_, T))
        flashlight(c, T, lerp(W * .3, W / 2, k), H / 2, lerp(500, 900, k), a=.5)
    elif T < TM["W3"] - .05:                                         # who: smaller than a ruler, deep in the dark
        t0 = TM["W2"]; ru = wf("W2", "ruler"); dk = wf("W2", "dark")
        props.ep14_abyss_bg(c, T, ABY, blur=12)
        props.ep14_ruler(c, 560, 760, 760, T, k=ease_out(seg(T, ru - .2, ru + .4)), cm=30)
        chars.ep14_swallower(c, 1000, 560 + 10 * math.sin(T * 2), 1.6, T, look=(-.4, .5), swim=.8, seed=1)
        props.ep14_depth_gauge(c, 1640, 520, 1.0, T, seg(T, dk - .3, dk + .8))
        props.ep14_fg_specks(c, T, a=.45, seed=11)
        props.ep14_darkness(c, 900, 600, 820, .55)
    elif T < TM["W4"] - .05:                                         # jaws swing open incredibly wide
        t0 = TM["W3"]; wd = wf("W3", "wide")
        props.ep14_abyss_bg(c, T, VIOL, blur=12)
        jaw = ease_out(seg(T, wf("W3", "swing") - .1, wd + .3))
        with camera(c, lerp(1.25, 1.45, seg(T, t0, TM["W4"])), 1080, 520):
            chars.ep14_swallower(c, 900, 560, 1.5, T, jaw=jaw, look=(1, .3), mood="shock" if jaw > .5 else "sly", swim=.4, seed=1)
        props.sound_word(c, T, wd, "CREAK!", 560, 230, 150, color=CYAN, t_out=t_next - .2)
        props.ep14_fg_specks(c, T, a=.45, seed=12)
    elif T < TM["W5"] - .05:                                         # teeth fold back, then lock
        t0 = TM["W4"]; fo = wf("W4", "fold"); lk = wf("W4", "lock")
        props.ep14_abyss_bg(c, T, VIOL, blur=12)
        fold = ease_out(seg(T, fo - .1, fo + .4)) * (1 - ease_out(seg(T, lk - .1, lk + .2)))
        with camera(c, 1.9, 1180, 520):
            chars.ep14_swallower(c, 900, 560, 1.5, T, jaw=.85, teeth_fold=fold, look=(1, .3), mood="happy", swim=.3, seed=1)
        red_ring(c, W / 2 + 140, H / 2 + 10, 230, T, fo)
        K.tag(c, "LOCK", 1500, 220, 80, T, lk, col=YEL)
    elif T < TM["W7"] - .05:                                         # GULP-CAM: jaw-walk + balloon belly
        t0 = TM["W5"]; k = prey_k(T); g = TM["W6"]
        jaw = .35
        for tb in bites():
            u = seg(T, tb - .12, tb + .3)
            if 0 < u < 1: jaw = .35 + .55 * math.sin(math.pi * u)
        belly = clamp(.15 + .85 * (k - .12) / .88)
        x, y, s = 560, 470, 1.3
        E14.xray_bg(c, T, cam_x=k * 900)
        sx, sy = shake(T, g, .4, 20)
        with camera(c, 1.0, W / 2, H / 2, 0, sx, sy):
            Lp = 1180 * s; out = (1 - k) * Lp; mx, my = E14.to_screen(x, y, s, 0, 250, 40)
            if out > 20:
                pts = [(mx + out, my - 20 + 25 * math.sin(T * 4)), (mx + out * .5, my - 10 + 15 * math.sin(T * 4 + 1)), (mx - 30, my)]
                chars.ep14_mackerel(c, pts, E14.PREY_W * s, T, xray=True, seed=3, look=(1, 0))
            chars.ep14_swallower(c, x, y, s, T, jaw=jaw, belly=belly, meal=lambda c_, cx, cy, R: E14.coil_meal(min(1, k * 1.02), True, T)(c_, cx, cy, R),
                                 xray=True, swim=.5, look=(1, 0), seed=1)
        props.gulpcam_frame(c, T)
        props.sound_word(c, T, g, "GULP!", 1500, 260, 190, color=YEL, t_out=t_next - .2)
        flash(c, T, g, .15)
    elif T < TM["W8"] - .05:                                         # twice its length, ten times its weight
        t0 = TM["W7"]; tw = wf("W7", "twice"); te = wf("W7", "ten")
        props.ep14_abyss_bg(c, T, ABY, blur=12)
        E14.full_fish(c, 620, 520 + 10 * math.sin(T * 2), 1.05, T, mood="happy", look=(.4, .6), squint=.15)
        props.ep14_fg_specks(c, T, a=.45, seed=13)
        K.label(c, "2x LENGTH", 1420, 380, 110, T, tw, col=skia.ColorWHITE)
        K.label(c, "10x WEIGHT", 1420, 560, 110, T, te, col=YEL)
        if T > te: E14.weight_icon(c, 1420, 760, pop(T, te + .2, .25))
    elif T < TM["W10"] - .05:                                        # twist: too big -> rots -> gas -> floats up
        t0 = TM["W8"]; ga = wf("W9", "gas"); fl = wf("W9", "floats")
        up = ease_in(seg(T, fl - .3, TM["W10"]))
        props.ep14_abyss_bg(c, T, ABY, blur=12, light=up)
        with camera(c, 1.0, W / 2, H / 2 + 900 * up):
            E14.full_fish(c, 900, 600 - 1300 * up, 1.0, T, mood="sly" if T < ga else "shock", squint=.5 * seg(T, t0, ga), look=(0, -1),
                          bubbles=seg(T, ga - .2, ga + .8), dizzy=seg(T, ga, fl), rot=-20 * up)
        K.label(c, "?!", 520, 260, 200, T, t0 + .2, col=YEL, t_out=ga)
        red_arrow(c, 1500, 820, 1500, 260, T, fl)
    else:                                                            # 2007: the case file
        t0 = TM["W10"]; n1 = wf("W10", "nineteen"); n2 = wf("W10", "eighty")
        props.ep14_abyss_bg(c, T, VIOL, blur=14)
        def inside(cc_, *a):
            chars.ep14_swallower(cc_, 0, 0, .55, T, belly=1.0, meal=lambda c_, cx, cy, R: E14.coil_meal(1.0, True, T)(c_, cx, cy, R), seed=1)
        props.ep14_case_card(c, 620, 540, 1.0, T, a=seg(T, t0, t0 + .3), rot=-4, draw_inside=inside, stamp_k=seg(T, t0 + .3, t0 + .6), stamp="2007")
        for i, (L, lab, t_) in enumerate(((190, "19 cm", n1), (860, "86 cm", n2))):
            k = ease_out(seg(T, t_, t_ + .6)); y = 380 + i * 260
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(1120, y - 40, max(1, L * .85 * k), 80), 30, 30), P(alpha(CYAN if i == 0 else YEL, .9)))
            K.label(c, lab, 1120 + L * .85 * k + 130 if i == 0 else 1500, y + 30 if i == 0 else y - 80, 80, T, t_ + .3)
