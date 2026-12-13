"""Exhibit 4, giant anteater (new 16:9 staging; EP12 helpers re-framed): no teeth -> NEW smell trails 40x -> 2-ft tongue on a tape ->
150 flicks/min -> ants bite back, 1-minute clock -> nest left standing -> nest after nest 30,000 -> GULP-CAM grinding stomach."""
from engine.lib import *
from engine import chars, props
from long_kit import *
import long_kit as K
MBLUR = []

def setup(TL): pass

def scent(c, T, x0, y0, x1, y1, k, n=3, col=None):
    """New prop: wavy scent ribbons drifting from the nest (x0,y0) to the nose (x1,y1)."""
    col = col or hexc("#c8ff7a")
    for i in range(n):
        p = skia.Path(); m = 16
        for j in range(m + 1):
            u = j / m * k; x = lerp(x0, x1, u); y = lerp(y0, y1, u) + (30 + 12 * i) * math.sin(u * 9 + T * 3 + i * 2) - 40 * i + 40
            (p.moveTo if j == 0 else p.lineTo)(x, y)
        c.drawPath(p, P(alpha(col, .5 - .12 * i), stroke=10 - 2 * i, blur=2))

def tongue_line(c, T, tip, target, ext, ants=5, w=30, seed=0):
    K.legacy("ep012_anteater").tongue_to(c, T, tip, target, ext, ants=ants, w=w, seed=seed)

def draw(c, T, cc, t_next):
    E12 = K.legacy("ep012_anteater"); PA, PB, PC, PD, PE = E12.PAL_A, E12.PAL_B, E12.PAL_C, E12.PAL_D, E12.PAL_E
    if T < TM["A2"] - .05:                                          # the toothless champion strolls in
        t0 = cc["vo"]; k = seg(T, t0, TM["A2"])
        props.ep12_savanna_bg(c, T, PA, blur=11, cam_x=200 * k, horizon=760, mounds=False)
        ax = lerp(300, 820, ease_out(k))
        props.ep12_mound(c, 1560, 860, .9, T, col=PA["mound"], hole=0, seed=2)
        chars.ep12_anteater(c, ax, 900, .62, T, walk=1 - seg(T, TM["A2"] - .6, TM["A2"]), look=(1, .1), seed=2)
        tx, ty = chars.ep12_snout_tip(ax, 900, .62)
        props.tooth_no(c, tx - 40, ty - 210, 1.0, T, wf("A1", "teeth"))
    elif T < TM["A3"] - .05:                                        # NEW: the nose, 40x
        t0 = TM["A2"]; sn = wf("A2", "smell")
        props.ep12_savanna_bg(c, T, PC, blur=12, horizon=760, mounds=False)
        ax, ay, s = 560, 980, .85
        props.ep12_mound(c, 1620, 900, 1.0, T, col=PC["mound"], hole=1.0, ants=4, seed=3)
        chars.ep12_anteater(c, ax, ay, s, T, head_rot=-6 + 4 * math.sin(T * 9) * seg(T, sn - .3, sn), look=(1, .1), squint=.4, seed=3)
        tx, ty = chars.ep12_snout_tip(ax, ay, s, head_rot=-6)
        scent(c, T, 1560, 720, tx + 10, ty, ease_out(seg(T, t0 + .2, sn + .4)))
        red_ring(c, tx - 20, ty, 90, T, wf("A2", "nose"))
        K.label(c, "40x", 1240, 300, 170, T, wf("A2", "forty"), col=YEL)
    elif T < TM["A4"] - .05:                                        # tongue on a measuring tape: about 2 feet
        t0 = TM["A3"]; out = wf("A3", "tongue")
        props.ep12_savanna_bg(c, T, PD, blur=12, horizon=760, mounds=False)
        ax, ay, s = 380, 1000, .8
        chars.ep12_anteater(c, ax, ay, s, T, head_rot=0, look=(1, 0), squint=.2, seed=4)
        tip = chars.ep12_snout_tip(ax, ay, s)
        ext = ease_out(seg(T, out - .1, out + .7))
        props.ep12_tape(c, tip[0], tip[1] + 70, tip[0] + 900, tip[1] + 70, ext, T, cm=60)
        tongue_line(c, T, tip, (tip[0] + 900, tip[1]), ext, ants=0, w=30, seed=4)
        K.label(c, "2 FT", tip[0] + 450, tip[1] - 160, 120, T, wf("A3", "feet"), col=YEL)
        if T > wf("A3", "sticky") - .1: K.goo(c, tip[0] + 300, tip[1] + 10, tip[0] + 420, tip[1] + 90, T, seg(T, wf("A3", "sticky"), wf("A3", "sticky") + .3), seed=7)
    elif T < TM["A5"] - .05:                                        # in and out: up to 150 a minute
        t0 = TM["A4"]
        props.ep12_savanna_bg(c, T, PA, blur=12, horizon=760, mounds=False)
        ax, ay, s = 260, 1120, 1.05
        props.ep12_mound(c, 1180, 1060, 1.4, T, col=PA["mound"], hole=1.0, ants=6, seed=1, crumbs=.4)
        chars.ep12_anteater(c, ax, ay, s, T, head_rot=-16, look=(.9, -.3), squint=.15, seed=1)
        tip = chars.ep12_snout_tip(ax, ay, s, head_rot=-16)
        tongue_line(c, T, tip, (1250, 760), E12.flick(T), ants=6, w=40, seed=1)
        props.ep12_flick_meter(c, 1620, 320, 150, T, min(150, 150 * seg(T, t0, wf("A4", "fifty") + .2)), label="150")
    elif T < TM["A6"] - .05:                                        # the ants bite back: one minute per nest
        t0 = TM["A5"]; bite = wf("A5", "bite")
        props.ep12_savanna_bg(c, T, PB, blur=12, horizon=760, mounds=False)
        ax, ay, s = 520, 1060, .95
        props.ep12_mound(c, 1380, 1020, 1.2, T, col=PB["mound"], hole=1.0, ants=8, seed=2, angry=1.0)
        ouch = pulse(T, bite + .1, .5)
        chars.ep12_anteater(c, ax, ay, s, T, head_rot=-10 + 8 * ouch, ouch=ouch, look=(.9, -.2), squint=.6 * ouch, seed=2)
        tx, ty = chars.ep12_snout_tip(ax, ay, s, head_rot=-10)
        for i in range(4):
            chars.ep12_ant(c, tx - 40 - i * 55, ty + 20 * math.sin(i), .9, T, rot=10 * i, angry=1.0, bite=.5 + .5 * math.sin(T * 14 + i), seed=i)
        props.sound_word(c, T, bite, "OUCH!", 900, 260, 150, color=hexc("#ff6a3a"), t_out=wf("A5", "minute") - .1)
        props.ep12_clock(c, 1600, 330, 140, T, seg(T, wf("A5", "minute") - .3, TM["A6"]), label="1:00", hot=seg(T, TM["A6"] - .8, TM["A6"]))
    elif T < TM["A7"] - .05:                                        # it walks away and leaves the nest standing
        t0 = TM["A6"]; k = seg(T, t0, TM["A7"])
        props.ep12_savanna_bg(c, T, PE, blur=12, horizon=760, cam_x=-150 * k, mounds=False)
        props.ep12_mound(c, 1300, 980, 1.3, T, col=PE["mound"], hole=.3, ants=3, seed=4)
        chars.ep12_anteater(c, lerp(900, 160, ease_in(k)), 1020, .75, T, facing=-1, walk=1.0, look=(-1, .1), seed=5)
        red_ring(c, 1300, 820, 260, T, wf("A6", "standing"))
    elif T < TM["A8"] - .05:                                        # nest after nest: 30,000 a day
        t0 = TM["A7"]; k = seg(T, t0, TM["A8"]); tn = wf("A7", "thirty")
        cam = lerp(0, 2600, ease_io(k))
        props.ep12_savanna_bg(c, T, PC, blur=12, horizon=760, cam_x=cam * .3, mounds=False)
        c.save(); c.translate(-cam, 0)
        for i in range(6): props.ep12_mound(c, 700 + i * 700, 960, .9, T, col=PC["mound"], hole=.6, ants=2, seed=10 + i)
        ax = 300 + cam + 140 * math.sin(T * 2)
        chars.ep12_anteater(c, ax, 1000, .6, T, walk=1.0, look=(1, .2), seed=6)
        c.restore()
        props.ep12_scoreboard(c, W / 2, 230, .7, T, int(30000 * ease_in(seg(T, t0 + .2, tn + .4))), t_change=tn)
    else:                                                           # GULP-CAM: a muscular stomach does the chewing
        t0 = TM["A8"]; mu = wf("A8", "muscular"); g = wf("A8", "grinds")
        props.xray_bg(c, T, hexc("#140a24"))
        sq = .5 + .5 * math.sin(T * 6) if T > g - .2 else .2
        chars.ep12_anteater(c, 900, 960, 1.0, T, look=(1, .2), seed=1,
                            xray=lambda cc: props.ep12_stomach(cc, 0, 0, .5, T, squeeze=sq))
        props.gulpcam_frame(c, T)
        props.sound_word(c, T, mu - .2, "GULP!", 1450, 260, 170, color=YEL, t_out=g + .6)
        red_arrow(c, 1500, 560, 1080, 740, T, g)
        K.label(c, "30,000", W / 2, 230, 150, T, TM["A9"] + .1, col=YEL)
        props.tooth_no(c, 1600, 700, 1.1, T, wf("A9", "tooth"))
